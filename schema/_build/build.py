"""Build schema.json, schema.md and schema.html from the CSV snapshot."""
from __future__ import annotations

import json
import math
import sys
from copy import deepcopy
from pathlib import Path

import pandas as pd

from .common import GENERATED_ON, LOW_CARD_THRESHOLD, SOURCE_URL, parse_list_literal
from .fks import CORE_FKS
from .glossary import CONVENTIONS, DATA_QUALITY_SUMMARY, DATASET, GLOSSARY, TYPE_SYSTEM
from .meta_core_a import CORE_META_A, CORE_ORDER
from .meta_core_b import CORE_META_B
from .meta_results import RESULT_ATTR_META, RESULT_COLUMN_ORDER, RESULT_GROUP_SPECS

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
OUT = ROOT / "schema"
CORE_META = {**CORE_META_A, **CORE_META_B}

CACHE: dict[str, pd.DataFrame] = {}


def load_csv(obj: str) -> pd.DataFrame:
    if obj not in CACHE:
        CACHE[obj] = pd.read_csv(
            DATA / obj, dtype=str, keep_default_na=False, na_values=[""], encoding="utf-8"
        )
    return CACHE[obj]


def is_number_text(v: str) -> bool:
    try:
        float(v)
        return True
    except Exception:
        return False


def all_numeric(series: pd.Series):
    vals = [str(x).strip() for x in series.dropna()]
    if not vals:
        return False, False
    if not all(is_number_text(x) for x in vals):
        return False, False
    integral = all(float(x).is_integer() for x in vals)
    return True, integral


def to_typed(raw, type_: str, tolerant: bool = True):
    if raw is None or (isinstance(raw, float) and math.isnan(raw)):
        return None
    s = str(raw)
    if type_ == "integer":
        f = float(s)
        return int(f) if f.is_integer() else f
    if type_ == "number":
        return float(s)
    if type_ == "boolean":
        return s.strip().lower() == "true"
    if type_ == "array":
        return parse_list_literal(s, tolerant=tolerant)[0]
    return s


def sort_typed(values, type_: str):
    if type_ == "array":
        return sorted(values, key=lambda x: str(x))
    if type_ in ("integer", "number"):
        return sorted(values)
    if type_ == "boolean":
        return sorted(values)
    return sorted(values, key=lambda x: str(x))


def reference_values(ref_obj: str, ref_cols: list[str]):
    df = load_csv(ref_obj)
    if len(ref_cols) == 1:
        return set(df[ref_cols[0]].dropna().astype(str))
    sub = df[ref_cols].dropna()
    return {tuple(str(x) for x in row) for row in sub.itertuples(index=False, name=None)}


def build_fk(source_obj: str, df: pd.DataFrame, spec: dict, idx: int) -> dict:
    src_cols = list(spec["columns"])
    ref_obj = spec["ref_object"]
    ref_cols = list(spec["ref_columns"])
    mode = spec.get("mode", "scalar")
    kind = spec.get("kind", "foreign_key")
    condition = spec.get("condition")
    sub = df.query(condition, engine="python") if condition else df
    ref = reference_values(ref_obj, ref_cols)
    unmatched = set()
    if mode == "list":
        col = src_cols[0]
        elems = []
        for raw in sub[col].dropna():
            items, _ = parse_list_literal(raw, tolerant=spec.get("tolerant", True))
            elems.extend(items)
        total_set = set(elems)
        matched_set = total_set & ref
        unmatched = total_set - ref
        total, matched = len(total_set), len(matched_set)
        unit = "distinct_list_elements"
        null_rows = int(sub[col].isna().sum())
    elif len(src_cols) == 1:
        col = src_cols[0]
        total_set = set(sub[col].dropna().astype(str))
        matched_set = total_set & ref
        unmatched = total_set - ref
        total, matched = len(total_set), len(matched_set)
        unit = "distinct_values"
        null_rows = int(sub[col].isna().sum())
    else:
        sub2 = sub[src_cols].dropna()
        tuples = [tuple(str(x) for x in row) for row in sub2.itertuples(index=False, name=None)]
        mt = [t for t in tuples if t in ref]
        unmatched = set(tuples) - ref
        total, matched = len(tuples), len(mt)
        unit = "rows"
        null_rows = int(sub[src_cols].isna().any(axis=1).sum())
    if total == 0:
        status = "empty"
    elif matched == total:
        status = "verified"
    elif matched == 0:
        status = "invalid"
    else:
        status = "partial"
    out = {
        "id": f"{source_obj}:{'+'.join(src_cols)}->{ref_obj}:{'+'.join(ref_cols)}" + (f"#{idx}" if condition else ""),
        "columns": src_cols,
        "references": {"object": ref_obj, "columns": ref_cols},
        "relationship": "many_to_many_elements" if mode == "list" else "many_to_one",
        "kind": kind,
    }
    if mode == "list":
        out["list_valued"] = True
    if condition:
        out["condition"] = condition
    out["status"] = status
    out["integrity"] = {
        "unit": unit,
        "matched": matched,
        "total": total,
        "unmatched": total - matched,
        "null_rows": null_rows,
    }
    if unmatched:
        out["unmatched_examples"] = [("|".join(u) if isinstance(u, tuple) else str(u)) for u in sorted(unmatched)[:10]]
    out["description"] = spec["description"]
    return out


def build_groups(df: pd.DataFrame, specs: list[tuple[list[str], str]]):
    groups, descs = {}, {}
    for cols, desc in specs:
        if not all(c in df.columns for c in cols):
            continue
        sub = df[cols].dropna()
        if sub.empty:
            continue
        lengths = sub.apply(lambda row: sum(len(str(v)) for v in row), axis=1)
        row = sub.loc[lengths.idxmin()]
        key = "|".join(cols)
        groups[key] = "|".join(str(v) for v in row.tolist())
        descs[key] = desc
    return groups, descs


def build_attr(name: str, pos: int, series: pd.Series, spec: dict, pk_cols: list[str], fk_cols: dict[str, str]):
    spec = dict(spec)
    type_ = spec.pop("type")
    desc = spec.pop("description")
    nonnull = series.dropna()
    null_count = int(series.isna().sum())
    total_nonnull = int(len(nonnull))
    distinct = set(nonnull.astype(str).tolist())
    attr = {"position": pos, "type": type_}
    for k in ("format", "unit"):
        if spec.get(k) is not None:
            attr[k] = spec[k]
    attr["nullable"] = null_count > 0
    attr["null_count"] = null_count
    attr["distinct_count"] = len(distinct)
    attr["unique"] = bool(total_nonnull > 0 and len(distinct) == total_nonnull)
    if name in pk_cols:
        attr["key_role"] = "primary_key" if len(pk_cols) == 1 else "primary_key_component"
    elif name in fk_cols:
        attr["key_role"] = fk_cols[name]
    else:
        attr["key_role"] = None
    if spec.get("complex"):
        attr["complex"] = True
    attr["value"] = to_typed(nonnull.iloc[0], type_) if total_nonnull else None
    if spec.get("items") is not None:
        attr["items"] = spec["items"]
    if spec.get("csv_storage") is not None:
        attr["csv_storage"] = spec["csv_storage"]
    # any unexpected keys?
    leftover = set(spec) - {"format", "unit", "complex", "items", "csv_storage"}
    if leftover:
        raise ValueError(f"Unknown attribute metadata keys for {name}: {leftover}")
    attr["description"] = desc
    return attr


def fk_role_map(fks: list[dict]):
    roles = {}
    for fk in fks:
        cols = fk["columns"]
        for c in cols:
            if len(cols) > 1:
                roles[c] = "foreign_key_component"
            else:
                roles.setdefault(c, "foreign_key")
    return roles


def low_cardinality(attrs: dict, df: pd.DataFrame):
    out = {}
    for name, meta in attrs.items():
        if 0 < meta["distinct_count"] <= LOW_CARD_THRESHOLD:
            raw_vals = sorted(set(df[name].dropna().astype(str).tolist()))
            vals = [to_typed(v, meta["type"]) for v in raw_vals]
            out[name] = sort_typed(vals, meta["type"])
    return out


def build_core_object(obj: str) -> dict:
    df = load_csv(obj)
    meta = CORE_META[obj]
    expected = set(meta["attrs"].keys())
    actual = set(df.columns.tolist())
    if expected != actual:
        raise ValueError(f"{obj}: metadata columns mismatch. missing={expected-actual}, extra={actual-expected}")
    pk = meta.get("pk") or []
    fk_specs = CORE_FKS.get(obj, [])
    fks = [build_fk(obj, df, spec, i) for i, spec in enumerate(fk_specs)]
    fk_roles = fk_role_map(fks)
    attrs = {}
    for i, col in enumerate(df.columns, start=1):
        attrs[col] = build_attr(col, i, df[col], meta["attrs"][col], pk, fk_roles)
    groups, group_descs = build_groups(df, meta.get("groups", []))
    return {
        "domain": "core",
        "description": meta["description"],
        "row_count": int(len(df)),
        "primary_key": pk if pk else None,
        "attributes": attrs,
        "column_groups": groups,
        "column_group_descriptions": group_descs,
        "low_cardinality_values": low_cardinality(attrs, df),
        "foreign_keys": fks,
        "notes": meta.get("notes", []),
    }


def result_fk_specs(obj: str, df: pd.DataFrame) -> list[dict]:
    specs = []
    disc = df["discipline_name"].dropna().iloc[0] if df["discipline_name"].notna().any() else "discipline"
    disc_code = df["discipline_code"].dropna().iloc[0] if df["discipline_code"].notna().any() else "code"
    specs.append({
        "columns": ["discipline_name"], "ref_object": "events.csv", "ref_columns": ["sport"],
        "description": f"Discipline display name (constant '{disc}') -> events.sport. Complete for this file.",
    })
    specs.append({
        "columns": ["discipline_code", "event_name"], "ref_object": "events.csv", "ref_columns": ["sport_code", "event"],
        "description": "Composite FK (discipline_code, event_name) -> events.(sport_code, event). Complete for all rows in this file.",
    })
    specs.append({
        "columns": ["participant_country_code"], "ref_object": "nocs.csv", "ref_columns": ["code"],
        "description": "Participant delegation NOC -> nocs.code. Complete for all distinct values in this file.",
    })
    if (df["participant_type"] == "Person").any():
        specs.append({
            "columns": ["participant_code"], "ref_object": "athletes.csv", "ref_columns": ["code"],
            "condition": "participant_type == 'Person'",
            "description": "Person participant_code -> athletes.code. See integrity: a few cycling rows are absent from athletes.csv.",
        })
    if (df["participant_type"] == "Team").any():
        specs.append({
            "columns": ["participant_code"], "ref_object": "teams.csv", "ref_columns": ["code"],
            "condition": "participant_type == 'Team'",
            "description": "Team participant_code -> teams.code. Complete for Team rows in this file.",
        })
    specs.append({
        "columns": ["venue"], "ref_object": "schedules.csv", "ref_columns": ["venue"],
        "kind": "lookup",
        "description": "Venue label -> schedules.venue (non-unique lookup). Every venue label in results exists in schedules.csv.",
    })
    specs.append({
        "columns": ["venue"], "ref_object": "venues.csv", "ref_columns": ["venue"],
        "description": "Venue label -> canonical venues.venue. Only the distinct labels that exist in venues.csv match; sub-venues/naming variants do not. Emitted only when at least one label matches.",
    })
    return specs


def resolve_result_spec(col: str, df: pd.DataFrame, venue_line: str) -> tuple[dict, dict]:
    """Return (attr_spec, extra) for a result column with dynamic types/descriptions."""
    spec = deepcopy(RESULT_ATTR_META[col])
    series = df[col]
    if col == "result":
        numeric, integral = all_numeric(series)
        if numeric:
            spec["type"] = "integer" if integral else "number"
            spec["format"] = "numeric-result"
            spec["description"] = (
                f"Raw numeric result stored as {spec['type']} in this file; interpretation depends on `result_type` "
                f"(values of result_type are listed in low-cardinality values). Null means no valid numeric result."
            )
        else:
            spec["type"] = "string"
            spec["format"] = "text-result"
            spec["description"] = (
                "Raw result stored as text in this file; interpretation depends on `result_type` "
                "(e.g. time strings such as '1:50:52.7', marks, or invalid-result reasons)."
            )
    elif col == "result_diff":
        numeric, integral = all_numeric(series)
        spec["type"] = ("integer" if integral else "number") if numeric else "string"
        spec["format"] = "numeric-delta" if numeric else "text-delta"
        spec["description"] = (
            "Numeric gap/difference relative to the winner/leader in this file. Null when not applicable."
            if numeric
            else "Signed text delta/gap relative to the winner/leader (e.g. '+0:09', '+0.287'); not a plain number. Null when not applicable."
        )
    elif col in ("rank", "start_order", "bib"):
        numeric, integral = all_numeric(series)
        if not numeric:
            spec["type"] = "string"
            spec["format"] = "text"
            spec["description"] = spec["description"].rstrip(".") + ". Stored as text in this file (contains non-numeric values)."
        elif not integral:
            spec["type"] = "number"
    elif col == "venue":
        spec["description"] = (
            "Venue label for the result row. In this file, "
            + venue_line
            + " All values exist in schedules.csv.venue; direct link to canonical venues.csv is partial/soft."
        )
    elif col == "discipline_name":
        val = series.dropna().iloc[0] if series.notna().any() else ""
        spec["description"] = spec["description"].rstrip(".") + f". Constant in this file: '{val}'."
    elif col == "discipline_code":
        val = series.dropna().iloc[0] if series.notna().any() else ""
        spec["description"] = spec["description"].rstrip(".") + f". Constant in this file: '{val}'."
    return spec, {}


def build_result_object(obj: str) -> dict:
    df = load_csv(obj)
    missing_meta = [c for c in df.columns if c not in RESULT_ATTR_META]
    if missing_meta:
        raise ValueError(f"{obj}: no result metadata for {missing_meta}")
    # venue coverage
    vtotal = int(df["venue"].nunique(dropna=True))
    m_venues = len(set(df["venue"].dropna()) & reference_values("venues.csv", ["venue"]))
    m_sched = len(set(df["venue"].dropna()) & reference_values("schedules.csv", ["venue"]))
    venue_line = f"{m_venues}/{vtotal} distinct venue labels match venues.csv.venue and {m_sched}/{vtotal} match schedules.csv.venue."
    # FKs
    fk_specs = result_fk_specs(obj, df)
    fks = []
    for i, spec in enumerate(fk_specs):
        fk = build_fk(obj, df, spec, i)
        if spec["ref_object"] == "venues.csv" and fk["integrity"]["matched"] == 0:
            continue
        fks.append(fk)
    fk_roles = fk_role_map(fks)
    attrs = {}
    for pos, col in enumerate(df.columns, start=1):
        spec, _ = resolve_result_spec(col, df, venue_line)
        attrs[col] = build_attr(col, pos, df[col], spec, [], fk_roles)
    groups, group_descs = build_groups(df, RESULT_GROUP_SPECS)
    disc = df["discipline_name"].dropna().iloc[0]
    disc_code = df["discipline_code"].dropna().iloc[0]
    n_events = int(df["event_name"].nunique(dropna=True))
    ptypes = df["participant_type"].value_counts()
    ptype_txt = ", ".join(f"{int(n)} {k}" for k, n in ptypes.items())
    description = (
        f"Result rows for {disc} ({disc_code}): {len(df)} rows, {n_events} event_name value(s), "
        f"participant rows: {ptype_txt}; {vtotal} venue label(s). One row is a competitor's entry/result "
        f"in an event stage. No declared primary key."
    )
    # notes
    notes = []
    notes.append("No primary key is declared; participants can have multiple rows across stages, rounds and events.")
    notes.append("Join events via (`discipline_code`, `event_name`) -> events.(`sport_code`, `event`). `event_code` and `stage_code` are opaque source codes with no dictionary table in this dataset.")
    if (df["participant_type"] == "Person").any() and (df["participant_type"] == "Team").any():
        notes.append("`participant_code` is polymorphic: Person rows -> athletes.csv.code; Team rows -> teams.csv.code.")
    elif (df["participant_type"] == "Person").any():
        notes.append("All rows are Person participants; `participant_code` -> athletes.csv.code.")
    else:
        notes.append("All rows are Team participants; `participant_code` -> teams.csv.code.")
    # orphans
    if (df["participant_type"] == "Person").any():
        per = df[df["participant_type"] == "Person"]
        ath_codes = reference_values("athletes.csv", ["code"])
        orph = per[~per["participant_code"].isin(ath_codes)]
        if len(orph):
            pairs = []
            seen = set()
            for _, r in orph.iterrows():
                key = (r["participant_code"], r["participant_name"])
                if key not in seen:
                    seen.add(key)
                    pairs.append(f"{r['participant_code']} ({r['participant_name']})")
            notes.append("Unresolved Person participant_code values (not in athletes.csv): " + "; ".join(pairs) + ".")
    notes.append(
        f"Venue coverage: {m_venues}/{vtotal} distinct labels match venues.csv.venue; {m_sched}/{vtotal} match schedules.csv.venue."
    )
    rtypes = sorted(df["result_type"].dropna().unique().tolist()) if "result_type" in df else []
    notes.append(
        f"`result` is stored as {attrs['result']['type']}; result_type values in this file: "
        + (", ".join(rtypes) if rtypes else "(column absent)")
        + "."
    )
    return {
        "domain": "results",
        "description": description,
        "row_count": int(len(df)),
        "primary_key": None,
        "attributes": attrs,
        "column_groups": groups,
        "column_group_descriptions": group_descs,
        "low_cardinality_values": low_cardinality(attrs, df),
        "foreign_keys": fks,
        "notes": notes,
    }


def result_objects() -> list[str]:
    return [p.relative_to(DATA).as_posix() for p in sorted((DATA / "results").glob("*.csv"))]


def build_schema() -> dict:
    objects = {}
    for obj in CORE_ORDER:
        objects[obj] = build_core_object(obj)
    for obj in result_objects():
        objects[obj] = build_result_object(obj)
    # object key order (results alphabetical) follows pathlib/glob sort; keep as built.
    all_fks = [fk for o in objects.values() for fk in o["foreign_keys"]]
    summary = {
        "object_count": len(objects),
        "core_object_count": sum(1 for o in objects.values() if o["domain"] == "core"),
        "result_object_count": sum(1 for o in objects.values() if o["domain"] == "results"),
        "total_rows": sum(o["row_count"] for o in objects.values()),
        "total_columns": sum(len(o["attributes"]) for o in objects.values()),
        "low_cardinality_attributes": sum(len(o["low_cardinality_values"]) for o in objects.values()),
        "fk_entries": len(all_fks),
        "fk_verified": sum(1 for f in all_fks if f["status"] == "verified"),
        "fk_partial": sum(1 for f in all_fks if f["status"] == "partial"),
        "fk_invalid": sum(1 for f in all_fks if f["status"] == "invalid"),
    }
    return {
        "schema_version": "1.0.0",
        "dataset": {**DATASET, "source_url": SOURCE_URL},
        "summary": summary,
        "conventions": CONVENTIONS,
        "type_system": [{"type": t, "meaning": m, "notes": n} for t, m, n in TYPE_SYSTEM],
        "glossary": GLOSSARY,
        "data_quality_summary": DATA_QUALITY_SUMMARY,
        "objects": objects,
    }


def render_html(schema: dict) -> str:
    """Inline CSS, schema JSON and JS into the single-file HTML template."""
    here = Path(__file__).resolve().parent
    template = (here / "template.html").read_text(encoding="utf-8")
    css = (here / "app.css").read_text(encoding="utf-8")
    js = "\n".join(
        (here / name).read_text(encoding="utf-8")
        for name in ("app_core.js", "app_ui.js")
    )
    payload = (
        json.dumps(schema, ensure_ascii=False)
        .replace("</", "<\\/")
        .replace("\u2028", "\\u2028")
        .replace("\u2029", "\\u2029")
    )
    if "</script" in js.lower():
        raise ValueError("app JS contains a closing script tag")
    html_doc = template.replace("__CSS__", css, 1)
    html_doc = html_doc.replace("__SCHEMA_JSON__", payload, 1)
    html_doc = html_doc.replace("__JS__", js, 1)
    for placeholder in ("__CSS__", "__SCHEMA_JSON__", "__JS__"):
        if placeholder in html_doc:
            raise ValueError(f"Unreplaced placeholder {placeholder} in template.html")
    return html_doc


def main():
    schema = build_schema()
    OUT.mkdir(parents=True, exist_ok=True)
    schema_text = json.dumps(schema, ensure_ascii=False, indent=2)
    (OUT / "schema.json").write_text(schema_text, encoding="utf-8")
    from .render_md import render_markdown
    md_text = render_markdown(schema)
    (OUT / "schema.md").write_text(md_text, encoding="utf-8")
    html_text = render_html(schema)
    (OUT / "schema.html").write_text(html_text, encoding="utf-8")
    print(json.dumps(schema["summary"], indent=2))
    print(f"Wrote {OUT / 'schema.json'} ({len(schema_text.encode('utf-8')):,} bytes)")
    print(f"Wrote {OUT / 'schema.md'} ({len(md_text.encode('utf-8')):,} bytes)")
    print(f"Wrote {OUT / 'schema.html'} ({len(html_text.encode('utf-8')):,} bytes)")


if __name__ == "__main__":
    main()

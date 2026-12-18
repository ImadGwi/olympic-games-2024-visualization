"""Render schema.md from the canonical schema dictionary."""
from __future__ import annotations

import json
import re

from .glossary import CONVENTIONS, DATASET, GLOSSARY, TYPE_SYSTEM


def md_cell(text) -> str:
    """Escape a value for a Markdown table cell."""
    s = "" if text is None else str(text)
    s = s.replace("\r", " ").replace("\n", " ")
    return s.replace("|", "\\|")


def code_span(value) -> str:
    s = "" if value is None else str(value)
    s = s.replace("\r", " ").replace("\n", " ").replace("`", "'")
    if s == "":
        return "`(empty)`"
    if s.strip() == "":
        s = s.replace(" ", "&nbsp;")
    return f"`{s}`"


def value_label(v) -> str:
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (list, dict)):
        return json.dumps(v, ensure_ascii=False)
    return str(v)


def slugify_obj(key: str) -> str:
    return "obj-" + re.sub(r"[^a-z0-9]+", "-", key.lower()).strip("-")


def render_fk_md(fk: dict) -> str:
    icols = " + ".join(f"`{c}`" for c in fk["columns"])
    ref = fk["references"]
    rcols = " + ".join(f"`{c}`" for c in ref["columns"])
    integ = fk["integrity"]
    unit = integ["unit"].replace("_", " ")
    return f"{icols} {md_cell(ref['object'])}.{rcols}".replace("`", "`")


def fk_table_rows(schema: dict):
    rows = []
    for obj_key, obj in schema["objects"].items():
        if not obj["foreign_keys"]:
            continue
        for fk in obj["foreign_keys"]:
            icols = " + ".join(f"`{c}`" for c in fk["columns"])
            ref = fk["references"]
            ref_obj = ref["object"]
            rcols = " + ".join(f"`{c}`" for c in ref["columns"])
            integ = fk["integrity"]
            unit = integ["unit"].replace("_", " ")
            status = fk["status"]
            integ_txt = f"{integ['matched']:,}/{integ['total']:,} {unit}"
            if integ["unmatched"]:
                integ_txt += f" ({integ['unmatched']:,} unmatched)"
            if integ["null_rows"]:
                integ_txt += f"; {integ['null_rows']:,} null rows"
            cond = f"`{fk['condition']}`" if fk.get("condition") else ""
            link = f"[{ref_obj}](#{slugify_obj(ref_obj)})"
            rows.append(
                f"| [{obj_key}](#{slugify_obj(obj_key)}) | {md_cell(icols)} | {link} | {md_cell(rcols)} | "
                f"{status} | {md_cell(integ_txt)} | {md_cell(cond)} |"
            )
    return rows


def render_markdown(schema: dict) -> str:
    L: list[str] = []
    W = L.append
    ds = schema["dataset"]
    sm = schema["summary"]

    W("# Paris 2024 Olympic Summer Games — Dataset Schema")
    W("")
    W(
        f"Canonical, machine-readable description of all **{sm['object_count']} CSV files** in the Paris 2024 "
        f"Olympic Summer Games dataset: {sm['core_object_count']} core files in `data/` and "
        f"{sm['result_object_count']} sport result files in `data/results/`."
    )
    W("")
    W(f"**Source:** [{ds['name']} — Kaggle]({ds['source_url']})  ")
    W(f"**Creator:** {ds['creator']}  ")
    W(f"**Source version:** dataset version {ds['dataset_version']}  ")
    W(f"**License:** {ds['license']}  ")
    W(f"**Generated:** {ds['generated_on'] or schema['dataset'].get('generated_on', '')} (deterministic build from the local `data/` snapshot)")
    W("")
    W("> Companion files: `schema.json` (canonical full schema, including low-cardinality values inside each object), "
      "`schema.md` (this document), and `schema.html` (self-contained interactive ER diagram + inspector, opens offline). "
      "Rebuild with `python schema/build_schema.py`.")
    W("")

    # ------------------------------------------------------------------ at a glance
    W("## Dataset at a glance")
    W("")
    W("| Property | Value |")
    W("|---|---|")
    W(f"| Dataset | {md_cell(ds['name'])} |")
    W(f"| Source URL | <{ds['source_url']}> |")
    W(f"| Creator | {md_cell(ds['creator'])} |")
    W(f"| Source version | {md_cell(ds['dataset_version'])} |")
    W(f"| License | {md_cell(ds['license'])} |")
    W(f"| Local root | `{ds['local_data_root']}` |")
    W(f"| CSV objects | {sm['object_count']} ({sm['core_object_count']} core + {sm['result_object_count']} results) |")
    W(f"| Total rows | {sm['total_rows']:,} |")
    W(f"| Total columns / attributes | {sm['total_columns']:,} |")
    W(f"| Declared primary keys | {sum(1 for o in schema['objects'].values() if o['primary_key'])} objects |")
    W(f"| Foreign-key entries | {sm['fk_entries']} ({sm['fk_verified']} verified, {sm['fk_partial']} partial, {sm['fk_invalid']} invalid) |")
    W(f"| Attributes with low-cardinality value list | {sm['low_cardinality_attributes']} (≤ 12 distinct non-null values) |")
    W("")

    # ------------------------------------------------------------------ conventions
    W("## How to read this schema")
    W("")
    W("Every CSV file is represented as one JSON object. The object name is the file path relative to `data/` "
      "with forward slashes (e.g. `athletes.csv`, `results/Swimming.csv`); attribute names are the exact CSV "
      "column headers, including spaces and source misspellings such as `Gold Medal` and `discription_other`.")
    W("")
    for k, v in schema["conventions"].items():
        if isinstance(v, dict):
            W(f"- **{k}**")
            for sk, sv in v.items():
                W(f"  - **{sk}**: {sv}")
        elif k == "types":
            W(f"- **{k}**")
            for sk, sv in v.items():
                W(f"  - **{sk}**: {sv}")
        else:
            W(f"- **{k}**: {v}")
    W("")
    W("### Per-attribute metadata")
    W("")
    W("| Field | Meaning |")
    W("|---|---|")
    W("| `position` | 1-based column position in the CSV. |")
    W("| `type` | Logical JSON type: `string`, `integer`, `number`, `boolean` or `array`. |")
    W("| `format` | Optional semantic format hint (e.g. `iso-datetime-offset`, `code`, `enum`, `numeric-result`, `polymorphic-id`). |")
    W("| `unit` | Optional unit for measurements (`cm`, `kg`). |")
    W("| `nullable` / `null_count` | Whether any cell is null, and the number of null/empty cells. |")
    W("| `distinct_count` | Count of distinct non-null values in the CSV snapshot. |")
    W("| `unique` | `true` when non-null values are all distinct (a unique nullable column is still flagged `nullable`). |")
    W("| `key_role` | `primary_key`, `primary_key_component`, `foreign_key`, `foreign_key_component` or `null`. |")
    W("| `complex` | Marks attributes that need special handling (composite keys, list literals, polymorphic IDs, sentinel values, mixed semantics). |")
    W("| `items` / `csv_storage` | For `array` attributes: element type and how the value is encoded in the CSV cell (Python-list literal, not JSON). |")
    W("| `value` | One real sample value converted to the logical type (illustration only — not a default, constraint or full domain). |")
    W("| `description` | Semantics, join behaviour and caveats. |")
    W("")
    W("### Low-cardinality attributes")
    W("")
    W("Attributes with **≤ 12 distinct non-null values** have all their distinct values listed: in `schema.json` under "
      "the object's `low_cardinality_values`, and in this document in a table directly below the object's JSON block. "
      "Values are sorted (numerically for numbers, lexically otherwise). Nulls are not listed as a value; see `null_count`.")
    W("")
    W("### Column groups")
    W("")
    W("`column_groups` maps a pipe-joined list of columns (`col_a|col_b|...`) that describe the same concept or "
      "alternate identifiers to a real sample row's pipe-joined values in the same order. `column_group_descriptions` "
      "explains each group. Group values are illustrative samples, not constraints.")
    W("")
    W("### Foreign-key representation")
    W("")
    W("Each entry in an object's `foreign_keys` array contains:")
    W("")
    W("- `id` — stable identifier, `source:cols->target:cols` (a `#n` suffix disambiguates conditional polymorphic edges).")
    W("- `columns` / `references.{object, columns}` — source column(s) and referenced object/column(s), matched in order for composite keys.")
    W("- `relationship` — `many_to_one` or, for list-valued columns, `many_to_many_elements`.")
    W("- `kind` — `foreign_key` (declared FK, possibly composite) or `lookup` (the referenced column is a non-unique lookup).")
    W("- `condition` — optional predicate selecting which source rows the relationship applies to (polymorphic participants or medallists).")
    W("- `list_valued` — `true` when the source cell is a list literal whose elements are checked individually.")
    W("- `status` — `verified` (every non-null source value matched), `partial` (some did not match), or `invalid` (none matched; not present in this snapshot).")
    W("- `integrity` — `{unit, matched, total, unmatched, null_rows}` computed from the CSV snapshot. `unit` is `distinct_values` "
      "for scalar keys, `rows` for composite keys (not every row is distinct, so `matched/total` are rows), or "
      "`distinct_list_elements` for list-valued keys.")
    W("- `unmatched_examples` — up to 10 source values that did not resolve (present only when `partial`).")
    W("- `description` — human explanation including any known exception.")
    W("")
    W("Edges point from the referencing (child) object to the referenced (parent) object. A partial FK is a real, "
      "useful relationship that has documented exceptions (sub-venues, federation codes, missing athletes); use a LEFT JOIN.")
    W("")

    # ------------------------------------------------------------------ types
    W("## Type system")
    W("")
    W("| Type | Meaning | Notes |")
    W("|---|---|---|")
    for t, meaning, notes in TYPE_SYSTEM:
        W(f"| `{md_cell(t)}` | {md_cell(meaning)} | {md_cell(notes)} |")
    W("")

    # ------------------------------------------------------------------ glossary
    W("## Glossary of coded values")
    W("")
    for gkey, g in schema["glossary"].items():
        W(f"### `{gkey}`")
        W("")
        W(g["description"])
        W("")
        vals = g.get("values") or {}
        if vals:
            W("| Code | Meaning |")
            W("|---|---|")
            for k, v in vals.items():
                W(f"| {md_cell(code_span(k))} | {md_cell(v)} |")
            W("")
        else:
            W("_No global table; per-file distinct values are listed with each result object below._")
            W("")

    # ------------------------------------------------------------------ data quality
    W("## Data-quality notes")
    W("")
    for note in schema["data_quality_summary"]:
        W(f"- {note}")
    W("")

    # ------------------------------------------------------------------ object index
    W("## Object index")
    W("")
    for domain, title in (("core", "Core files (`data/`)"), ("results", "Sport result files (`data/results/`)")):
        W(f"### {title}")
        W("")
        W("| Object | Rows | Cols | Primary key | Low-card attrs | FK entries (verified / partial) |")
        W("|---|---:|---:|---|---:|---|")
        for key, obj in schema["objects"].items():
            if obj["domain"] != domain:
                continue
            pk = ", ".join(f"`{c}`" for c in obj["primary_key"]) if obj["primary_key"] else "none"
            fks = obj["foreign_keys"]
            nv = sum(1 for f in fks if f["status"] == "verified")
            np = sum(1 for f in fks if f["status"] == "partial")
            fk_txt = f"{len(fks)} ({nv} / {np})" if fks else "0"
            W(
                f"| [{md_cell(key)}](#{slugify_obj(key)}) | {obj['row_count']:,} | {len(obj['attributes'])} | "
                f"{md_cell(pk)} | {len(obj['low_cardinality_values'])} | {fk_txt} |"
            )
        W("")

    # ------------------------------------------------------------------ objects
    W("## Objects")
    W("")
    for key, obj in schema["objects"].items():
        W(f'<a id="{slugify_obj(key)}"></a>')
        W("")
        W(f"### `{key}`")
        W("")
        W(obj["description"])
        W("")
        pk = " + ".join(f"`{c}`" for c in obj["primary_key"]) if obj["primary_key"] else "none declared"
        W(f"**Domain:** {obj['domain']} · **Rows:** {obj['row_count']:,} · **Attributes:** {len(obj['attributes'])} · "
          f"**Primary key:** {pk} · **Foreign keys:** {len(obj['foreign_keys'])}")
        W("")
        md_obj = {
            "file": key,
            "domain": obj["domain"],
            "description": obj["description"],
            "row_count": obj["row_count"],
            "primary_key": obj["primary_key"],
            "attributes": obj["attributes"],
            "column_groups": obj["column_groups"],
            "column_group_descriptions": obj["column_group_descriptions"],
            "foreign_keys": obj["foreign_keys"],
            "notes": obj["notes"],
        }
        block = json.dumps(md_obj, ensure_ascii=False, indent=2)
        if "```" in block:
            raise ValueError(f"JSON block for {key} contains triple backticks")
        W("```json")
        W(block)
        W("```")
        W("")
        W("**Low-cardinality values (≤ 12 distinct non-null values)**")
        W("")
        lcv = obj["low_cardinality_values"]
        if lcv:
            W("| Attribute | Type | Distinct | All distinct values |")
            W("|---|---|---:|---|")
            for col, vals in lcv.items():
                attr = obj["attributes"][col]
                rendered = ", ".join(code_span(value_label(v)) for v in vals)
                W(
                    f"| `{md_cell(col)}` | {md_cell(attr['type'])} | {len(vals)} | {rendered} |"
                )
            W("")
        else:
            W("No attribute has ≤ 12 distinct non-null values (or the attribute is constant-null).")
            W("")
        if obj["notes"]:
            W("**Notes**")
            W("")
            for n in obj["notes"]:
                W(f"- {n}")
            W("")

    # ------------------------------------------------------------------ FK appendix
    W("## Appendix: Foreign-key index")
    W("")
    W("All foreign-key and lookup entries, grouped in object order. Integrity is computed from the local snapshot; "
      "see each object's JSON above for descriptions and unmatched examples.")
    W("")
    W("| Source | Source columns | Target | Target columns | Status | Integrity | Condition |")
    W("|---|---|---|---|---|---|---|")
    L.extend(fk_table_rows(schema))
    W("")
    W("---")
    W("")
    W(f"_Generated by `schema/build_schema.py` on {ds['generated_on']}. Source: <{ds['source_url']}> (license {ds['license']})._")
    W("")
    return "\n".join(L)

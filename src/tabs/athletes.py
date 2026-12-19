# src/tabs/athletes.py
import html
import pandas as pd
import plotly.express as px
from src.data.constants import GENDER_COLORS
from src.data.load_data import get_data
from src.tabs.common import TEMPLATE, empty_fig


def search_choices(query: str, limit: int = 50):
    """Return [(label, athlete_code)] for the Dropdown. Never send all 11k names to the browser."""
    a = get_data()["athletes"]
    q = (query or "").strip()
    if len(q) < 2:
        return []
    m = a[a["name"].str.contains(q, case=False, na=False, regex=False)
          | a["display_name"].str.contains(q, case=False, na=False, regex=False)].head(limit)
    return [(f"{r.display_name} — {r.country_code} — {', '.join(r.sports)}", int(r.code)) for r in m.itertuples()]


def _initials_svg(name: str) -> str:
    ini = "".join(w[0] for w in name.replace("-", " ").split()[:2]).upper() or "?"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160"><rect width="160" height="160" rx="80" '
           f'fill="#0b3d91"/><text x="80" y="98" font-size="56" text-anchor="middle" fill="white" '
           f'font-family="Arial">{html.escape(ini)}</text></svg>')
    from urllib.parse import quote
    return "data:image/svg+xml;utf8," + quote(svg)


def _fmt(v, unit=""):
    return "n/a" if pd.isna(v) else f"{int(v)}{unit}"


def profile_card(code, photo_url=None) -> str:
    d = get_data()
    a = d["athletes"]
    row = a[a["code"] == code]
    if row.empty:
        return "<div class='card'>Select an athlete.</div>"
    r = row.iloc[0]
    med = d["medallists"]
    won = med[med["code_athlete"] == code][["medal", "event"]].drop_duplicates()
    medals_txt = ", ".join(f"{m} – {e}" for m, e in won.itertuples(index=False)) or "No medal"
    coach = r["coach"] if pd.notna(r["coach"]) else "n/a"
    coach = html.escape(str(coach).replace("<br>", " | "))              # coach text contains <br> tags!
    img = photo_url or _initials_svg(r["display_name"])
    esc = lambda x: html.escape(str(x))
    return f"""
<div class="card">
  <img src="{img}" alt="photo" width="160" height="160" style="border-radius:50%;object-fit:cover">
  <div>
    <h2>{esc(r['display_name'])}</h2>
    <p><b>NOC:</b> {esc(r['country'])} ({esc(r['country_code'])}) &nbsp; <b>Gender:</b> {esc(r['gender'])} &nbsp; <b>Age:</b> {_fmt(r['age'])}</p>
    <p><b>Height:</b> {_fmt(r['height'], ' cm')} &nbsp; <b>Weight:</b> {_fmt(r['weight'], ' kg')}</p>
    <p><b>Disciplines:</b> {esc(', '.join(r['sports']))}</p>
    <p><b>Coach:</b> {coach}</p>
    <p><b>Medals:</b> {esc(medals_txt)}</p>
  </div>
</div>"""


def age_violin(f):
    a = f.athletes.dropna(subset=["age"])
    if a.empty:
        return empty_fig()
    top = a["sport"].value_counts().head(12).index          # 45 violins are unreadable
    a = a[a["sport"].isin(top)]
    fig = px.violin(a, x="sport", y="age", color="gender", box=True, points=False, color_discrete_map=GENDER_COLORS,
                    template=TEMPLATE, title="Age distribution (12 biggest sports in the current selection)")
    fig.update_layout(title_font_size=14)
    fig.update_xaxes(title=None, tickangle=-35, tickfont=dict(size=10))
    return fig


def gender_chart(f):
    a = f.athletes
    if a.empty:
        return empty_fig()
    fig = px.pie(a, names="gender", hole=0.5, color="gender", color_discrete_map=GENDER_COLORS,
                 template=TEMPLATE, title="Gender distribution")
    return fig


def gender_by_continent(f):
    a = f.athletes
    if a.empty:
        return empty_fig()
    c = a.groupby(["continent", "gender"]).size().reset_index(name="athletes")
    return px.bar(c, x="continent", y="athletes", color="gender", barmode="group",
                  color_discrete_map=GENDER_COLORS, template=TEMPLATE, title="Gender by continent")

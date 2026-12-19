# src/tabs/overview.py
import plotly.express as px
from src.data.constants import MEDAL_COLORS, MEDAL_ORDER
from src.tabs.common import TEMPLATE, empty_fig, medal_table


def kpi_html(f) -> str:
    cards = [
        ("Athletes", f"{len(f.athletes):,}"),
        ("Countries", f"{f.athletes['country_code'].nunique():,}"),
        ("Sports", f"{len(set(s for l in f.athletes['sports'] for s in l)):,}"),
        ("Medals", f"{len(f.medals):,}"),
        ("Events", f"{len(f.events):,}"),
    ]
    html = "".join(f'<div class="kpi"><div class="kpi-v">{v}</div><div class="kpi-l">{k}</div></div>' for k, v in cards)
    return f'<div class="kpi-row">{html}</div>'


def donut(f):
    if f.medals.empty:
        return empty_fig()
    c = f.medals["medal"].value_counts().reindex(MEDAL_ORDER).dropna().reset_index()
    c.columns = ["medal", "count"]
    fig = px.pie(c, names="medal", values="count", hole=0.55, color="medal", color_discrete_map=MEDAL_COLORS,
                 category_orders={"medal": MEDAL_ORDER}, template=TEMPLATE, title="Medal distribution")
    fig.update_traces(textinfo="label+value+percent", sort=False)
    return fig


def top10_bar(f):
    t = medal_table(f.medals).head(10)
    if t.empty:
        return empty_fig()
    long = t.melt(id_vars=["country"], value_vars=MEDAL_ORDER, var_name="medal", value_name="count")
    fig = px.bar(long, y="country", x="count", color="medal", orientation="h", barmode="stack",
                 color_discrete_map=MEDAL_COLORS, category_orders={"medal": MEDAL_ORDER, "country": t["country"].tolist()},
                 template=TEMPLATE, title="Top 10 medal standings")
    fig.update_traces(hovertemplate="<b>%{y}</b><br>%{fullData.name}: %{x}<extra></extra>")
    fig.update_yaxes(title=None); fig.update_xaxes(title="Medals")
    return fig

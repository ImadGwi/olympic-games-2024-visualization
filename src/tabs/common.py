# src/tabs/common.py
import plotly.graph_objects as go
from src.data.constants import MEDAL_COLORS, MEDAL_ORDER

TEMPLATE = "plotly_white"


def empty_fig(msg="No data for the current filters"):
    fig = go.Figure()
    fig.add_annotation(text=msg, x=0.5, y=0.5, xref="paper", yref="paper", showarrow=False, font=dict(size=16))
    fig.update_xaxes(visible=False); fig.update_yaxes(visible=False)
    fig.update_layout(template=TEMPLATE, height=360)
    return fig


def medal_table(medals_df):
    """Country medal table from medals.csv rows (1 row = 1 medal). Olympic ranking: G, then S, then B."""
    if medals_df.empty:
        return medals_df.assign(Gold=[], Silver=[], Bronze=[], Total=[])
    t = (medals_df.groupby(["country_code", "country", "iso3", "continent", "medal"]).size()
         .unstack("medal", fill_value=0).reset_index())
    for m in MEDAL_ORDER:
        if m not in t:
            t[m] = 0
    t["Total"] = t[MEDAL_ORDER].sum(axis=1)
    return t.sort_values(["Gold", "Silver", "Bronze"], ascending=False).reset_index(drop=True)

# src/tabs/global_analysis.py
import plotly.express as px
from src.data.constants import MEDAL_COLORS, MEDAL_ORDER, NO_MAP_CODES
from src.tabs.common import TEMPLATE, empty_fig, medal_table


def choropleth(f):
    t = medal_table(f.medals)
    t = t[~t["country_code"].isin(NO_MAP_CODES)]            # AIN / EOR have no map polygon
    if t.empty:
        return empty_fig()
    fig = px.choropleth(t, locations="iso3", locationmode="ISO-3", color="Total", hover_name="country",
                        hover_data={"iso3": False, "Gold": True, "Silver": True, "Bronze": True, "Total": True},
                        color_continuous_scale="YlOrRd", template=TEMPLATE, title="Medals by country")
    fig.update_traces(hovertemplate="<b>%{hovertext}</b><br>Gold: %{customdata[1]}<br>Silver: %{customdata[2]}"
                                    "<br>Bronze: %{customdata[3]}<br>Total: %{z}<extra></extra>")
    fig.update_geos(showframe=False, showcoastlines=False, projection_type="natural earth", showcountries=True)
    fig.update_layout(margin=dict(l=0, r=0, t=50, b=0), height=520)
    return fig


def sunburst(f):
    if f.medals.empty:
        return empty_fig()
    fig = px.sunburst(f.medals, path=["continent", "country", "sport", "medal"],
                      color="medal", color_discrete_map={**MEDAL_COLORS, "(?)": "#d9d9d9"},
                      template=TEMPLATE, title="Continent → Country → Sport → Medal")
    fig.update_traces(maxdepth=3, insidetextorientation="radial",   # 1,044 leaves: keep 3 rings visible
                      hovertemplate="<b>%{label}</b><br>%{value:,} medals<extra></extra>")
    fig.update_layout(height=620, margin=dict(l=0, r=0, t=50, b=0))
    return fig


def grouped_bar_countries(f, n=10):
    t = medal_table(f.medals).head(n)
    if t.empty:
        return empty_fig()
    long = t.melt(id_vars="country", value_vars=MEDAL_ORDER, var_name="medal", value_name="count")
    fig = px.bar(long, x="country", y="count", color="medal", barmode="group", color_discrete_map=MEDAL_COLORS,
                 category_orders={"medal": MEDAL_ORDER, "country": t["country"].tolist()},
                 labels={"count": "Medals"}, template=TEMPLATE, title=f"Gold / Silver / Bronze — top {n} countries")
    fig.update_traces(hovertemplate="<b>%{x}</b><br>%{fullData.name}: %{y}<extra></extra>")
    fig.update_xaxes(title=None)
    return fig


def grouped_bar_continents(f):
    if f.medals.empty:
        return empty_fig()
    c = f.medals.groupby(["continent", "medal"]).size().reset_index(name="count")
    fig = px.bar(c, x="continent", y="count", color="medal", barmode="group", color_discrete_map=MEDAL_COLORS,
                 category_orders={"medal": MEDAL_ORDER}, labels={"count": "Medals"},
                 template=TEMPLATE, title="Medals by continent")
    fig.update_traces(hovertemplate="<b>%{x}</b><br>%{fullData.name}: %{y}<extra></extra>")
    fig.update_xaxes(title=None)
    return fig

# tests/test_figures_smoke.py
import itertools
import pytest
from src.data.filters import filter_data
from src.tabs import arena, athletes, global_analysis, overview

FIG_FUNCS = [overview.donut, overview.top10_bar, global_analysis.choropleth, global_analysis.sunburst,
             global_analysis.grouped_bar_countries, global_analysis.grouped_bar_continents, athletes.age_violin,
             athletes.gender_chart, athletes.gender_by_continent, arena.gantt, arena.venue_map]
FILTERS = [dict(), dict(countries=["FRA"]), dict(countries=["AIN"]), dict(sports=["Golf"]),
           dict(countries=["USA", "CHN"], sports=["Swimming"], medals=["Gold"]), dict(medals=[])]


@pytest.mark.parametrize("fn,kw", list(itertools.product(FIG_FUNCS, FILTERS)))
def test_every_figure_survives_every_filter(fn, kw):
    fig = fn(filter_data(**kw))
    assert fig is not None

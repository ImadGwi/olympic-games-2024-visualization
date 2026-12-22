# app.py
import gradio as gr

from src.data.constants import MEDAL_ORDER
from src.data.filters import filter_data
from src.data.load_data import get_data
from src.ml.model_loader import get_cached_model
from src.ml.monitoring import get_monitor
from src.tabs import arena, athletes, global_analysis, overview, predictor
from src.tabs.photos import get_photo_url

D = get_data()
COUNTRY_CHOICES = sorted(
    ((f"{r.country} ({r.country_code})", r.country_code)
     for r in D["athletes"][["country", "country_code"]].drop_duplicates().itertuples()))
SPORT_CHOICES = sorted(D["events"]["sport"].unique())
# Tab 5 choices come from the ML training snapshot (primary sport / athlete
# gender + NOC codes), not from the sidebar filters.
GENDER_CHOICES = sorted(D["athletes"]["gender"].dropna().unique())
PREDICT_SPORT_CHOICES = sorted(D["athletes"]["sport"].unique())
PREDICT_COUNTRY_CODES = sorted(D["athletes"]["country_code"].dropna().unique())
try:  # local bundle only at startup: never block Tabs 1-4 on W&B/network
    _MODEL_INFO_AT_START = get_cached_model(use_wandb=False)
except Exception:
    _MODEL_INFO_AT_START = None

CSS = """
.kpi-row{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:12px}
.kpi{min-width:0;border-radius:12px;padding:14px;background:var(--block-background-fill);border:1px solid var(--border-color-primary);text-align:center}
.kpi-v{font-size:2rem;font-weight:700}.kpi-l{opacity:.7}
.card{display:flex;gap:20px;align-items:center;flex-wrap:wrap;padding:16px;border-radius:12px;border:1px solid var(--border-color-primary)}
.card img{flex-shrink:0;border-radius:50%;object-fit:cover}
.tab-container button{font-size:13px !important;padding-left:10px !important;padding-right:10px !important}
@media (max-width:1100px){.kpi-row{grid-template-columns:repeat(auto-fit,minmax(110px,1fr))}.tab-container button{font-size:11.5px !important;padding-left:4px !important;padding-right:4px !important;letter-spacing:-.2px !important}.row > .block:has(.js-plotly-plot){flex-basis:100% !important}}
"""


def _f(countries, sports, medals):
    return filter_data(countries, sports, medals)


with gr.Blocks(title="Paris 2024 Olympics") as demo:
    gr.Markdown("# 🏅 Paris 2024 Olympics — Analytics & AI")
    with gr.Sidebar():
        gr.Markdown("### 🔍 Global filters")
        countries = gr.Dropdown(COUNTRY_CHOICES, multiselect=True, value=[], label="Country (NOC)", info="empty = all")
        sports = gr.Dropdown(SPORT_CHOICES, multiselect=True, value=[], label="Sport", info="empty = all")
        medals = gr.CheckboxGroup(MEDAL_ORDER, value=MEDAL_ORDER, label="Medal type")
        gr.Markdown(
            "<small>Country filter does not affect the schedule and venues "
            "(the data has no country there). Medal checkboxes only filter medal "
            "tables/charts, not athlete charts or event counts.</small>"
        )
    FILTERS = [countries, sports, medals]
    change_triggers = [c.change for c in FILTERS]

    with gr.Tabs():
        with gr.Tab("1 · Overview"):
            kpis = gr.HTML()
            gr.Markdown(
                "<small>Athletes includes all 11,113 athlete rows, including 189 alternate athletes. "
                "Unchecking every medal type empties the medal charts below; the other KPIs stay.</small>"
            )
            with gr.Row():
                donut_p = gr.Plot(); top10_p = gr.Plot()

            def upd_overview(c, s, m):
                f = _f(c, s, m); return overview.kpi_html(f), overview.donut(f), overview.top10_bar(f)
            gr.on(change_triggers + [demo.load], upd_overview, FILTERS, [kpis, donut_p, top10_p])

        with gr.Tab("2 · Global & Continental"):
            map_p = gr.Plot()
            gr.Markdown(
                "<small>Neutral athletes (AIN) and the Refugee team (EOR) have no map position; "
                "their medals appear in the other charts.</small>"
            )
            sun_p = gr.Plot()
            with gr.Row():
                gb1 = gr.Plot(); gb2 = gr.Plot()

            def upd_global(c, s, m):
                f = _f(c, s, m)
                return (global_analysis.choropleth(f), global_analysis.sunburst(f),
                        global_analysis.grouped_bar_countries(f), global_analysis.grouped_bar_continents(f))
            gr.on(change_triggers + [demo.load], upd_global, FILTERS, [map_p, sun_p, gb1, gb2])

        with gr.Tab("3 · Athletes"):
            gr.Markdown(
                "<small>Medal type checkboxes do not affect athlete charts. Search by surname or "
                "display name (at least 2 letters), then pick a match.</small>"
            )
            q = gr.Textbox(label="Search an athlete (type ≥ 2 letters)")
            pick = gr.Dropdown(choices=[], label="Matches", interactive=True)
            card = gr.HTML()
            violin_p = gr.Plot()
            with gr.Row():
                gender_p = gr.Plot(); gcont_p = gr.Plot()

            def on_query(text):
                ch = athletes.search_choices(text)
                return gr.Dropdown(choices=ch, value=ch[0][1] if ch else None)
            q.change(on_query, q, pick)

            def on_pick(code):
                if code is None:
                    return "<div class='card'>Search and select an athlete.</div>"
                code = int(code)
                a = D["athletes"]; r = a[a["code"] == code].iloc[0]
                url = get_photo_url(code, r["name"], r["country"], r["sports"])
                return athletes.profile_card(code, url)
            pick.change(on_pick, pick, card)

            def upd_ath(c, s, m):
                f = _f(c, s, m); return athletes.age_violin(f), athletes.gender_chart(f), athletes.gender_by_continent(f)
            gr.on(change_triggers + [demo.load], upd_ath, FILTERS, [violin_p, gender_p, gcont_p])

        with gr.Tab("4 · Arena & Schedule"):
            gr.Markdown(
                "<small>The country filter does not affect the schedule or venues (the data has no "
                "country there), nor do the medal checkboxes. Cancelled sessions are hidden and the "
                "Gantt is capped at the first 400 sessions to keep the browser responsive.</small>"
            )
            with gr.Row():
                g_sport = gr.Dropdown(["(all)"] + SPORT_CHOICES, value="(all)", label="Schedule: sport")
                g_day = gr.Dropdown(["(all)"] + sorted(D["schedule"]["day"].unique()), value="(all)", label="Schedule: day")
                region = gr.Radio(["paris", "france", "all"], value="paris", label="Map area")
            gantt_p = gr.Plot(); venue_p = gr.Plot()

            def upd_arena(c, s, m, gs, gd, rg):
                f = _f(c, s, m)
                return (arena.gantt(f, None if gs == "(all)" else gs, None if gd == "(all)" else gd),
                        arena.venue_map(f, rg))
            gr.on(change_triggers + [g_sport.change, g_day.change, region.change, demo.load], upd_arena,
                  FILTERS + [g_sport, g_day, region], [gantt_p, venue_p])

        with gr.Tab("5 · Paris 2024 classifier"):
            gr.Markdown(
                "<small>Retrospective Paris 2024 dataset classification of a hypothetical "
                "profile. This tab is independent of the sidebar filters. It does not "
                "estimate a future medal chance. Weight is not used (excluded from training).</small>"
            )
            with gr.Row():
                age_i = gr.Number(minimum=10, maximum=75, value=25,
                                  label="Age (years, at Paris 2024)",
                                  info="Leave blank only if unknown")
                height_i = gr.Number(minimum=130, maximum=230, value=None,
                                     label="Height (cm)",
                                     info="Leave blank if unknown - do not enter 0")
            with gr.Row():
                gender_i = gr.Dropdown(GENDER_CHOICES, value=None, label="Gender")
                sport_i = gr.Dropdown(PREDICT_SPORT_CHOICES, value=None,
                                      label="Sport (primary discipline)")
                country_i = gr.Dropdown(COUNTRY_CHOICES, value=None, label="Country (NOC)")
            classify_btn = gr.Button("Classify profile", variant="primary")
            classify_out = gr.Markdown(
                "Fill in a profile and choose **Classify profile**."
            )
            gr.Markdown(predictor.model_about_text(_MODEL_INFO_AT_START))

            def on_classify(age, height, gender, sport, country):
                return predictor.run_classification(
                    age, height, gender, sport, country,
                    load_model_info=lambda: get_cached_model(),
                    allowed_genders=GENDER_CHOICES,
                    allowed_sports=PREDICT_SPORT_CHOICES,
                    allowed_countries=PREDICT_COUNTRY_CODES,
                    monitor=get_monitor())
            classify_btn.click(on_classify,
                               [age_i, height_i, gender_i, sport_i, country_i],
                               classify_out)

if __name__ == "__main__":
    demo.launch(css=CSS, theme=gr.themes.Soft())

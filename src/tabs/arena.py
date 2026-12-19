# src/tabs/arena.py
import re

import pandas as pd
import plotly.express as px
from src.tabs.common import TEMPLATE, empty_fig


def gantt(f, sport=None, day=None, max_rows=400):
    s = f.schedule[f.schedule["status"] != "CANCELLED"].dropna(subset=["start"])
    if sport:
        s = s[s["sport"] == sport]
    if day:
        s = s[s["day"] == day]
    if s.empty:
        return empty_fig("No sessions for this selection")
    s = s.sort_values("start").head(max_rows)               # 3,895 bars freeze the browser
    event = s["event"].fillna(s["sport"]).astype(str)
    phase = s["phase"].fillna("").astype(str)
    # phases almost always already start with the event name; avoid repeating it in the label
    label = pd.Series([ph if ph.startswith(ev) else (ev + " — " + ph).rstrip(" —")
                       for ev, ph in zip(event, phase)], index=s.index)
    s = s.assign(label=label,
                 medal=s["is_medal_event"].map({True: "Medal event", False: "Other session"}))
    fig = px.timeline(s, x_start="start", x_end="end", y="sport" if not sport else "label", color="medal",
                      hover_name="label", hover_data={"venue": True, "start": "|%H:%M %d %b", "end": "|%H:%M", "medal": False},
                      color_discrete_map={"Medal event": "#D4AF37", "Other session": "#4a6fa5"}, template=TEMPLATE,
                      title="Competition schedule (Paris time)")
    fig.update_traces(hovertemplate="<b>%{hovertext}</b><br>%{base|%H:%M}–%{x|%H:%M} · %{base|%d %b}"
                                    "<br>%{customdata[0]}<extra></extra>")
    fig.update_yaxes(autorange="reversed", title=None, automargin=True, tickfont=dict(size=10))
    if sport:
        # long event labels otherwise crowd out the time axis on narrow screens: wrap the phase and abbreviate gender
        tickvals = list(dict.fromkeys(s["label"].tolist()))
        ticktext = []
        for label in tickvals:
            txt = re.sub(r"^(Women's|Men's) ", lambda m: "W " if m.group(1) == "Women's" else "M ", label)
            txt = txt.replace(" - ", "<br>")
            txt = re.sub(r" (Heats|Semifinals|Final|Quarterfinals|Repechage|Round \d+|Classification.*)$",
                         r"<br>\1", txt)
            ticktext.append(txt)
        fig.update_yaxes(tickmode="array", tickvals=tickvals, ticktext=ticktext)
    fig.update_xaxes(automargin=True)
    fig.update_layout(height=max(420, 24 * s["sport" if not sport else "label"].nunique() + 160),
                      margin=dict(l=10, r=20, t=60, b=40))
    return fig


def venue_map(f, region="paris"):
    v = f.venues
    if region != "all":
        v = v[v["region"] == region]
    if v.empty:
        return empty_fig("No venues for this selection")
    zoom = {"paris": 9.2, "france": 4.8, "all": 0.5}[region]   # 0.5 fits both Paris and Tahiti in the map
    # Plotly 7 does not auto-centre MapLibre on the data; use the centre of the visible markers' bbox.
    center = {"lat": float((v["lat"].min() + v["lat"].max()) / 2),
              "lon": float((v["lon"].min() + v["lon"].max()) / 2)}
    fig = px.scatter_map(v, lat="lat", lon="lon", hover_name="venue", size_max=18, zoom=zoom, center=center,
                         hover_data={"city": True, "sports_text": True, "lat": False, "lon": False},
                         color="region", map_style="open-street-map", title="Olympic venues")
    fig.update_traces(marker=dict(size=14),
                      hovertemplate="<b>%{hovertext}</b><br>%{customdata[0]}<br>%{customdata[1]}<extra></extra>")
    fig.update_layout(margin=dict(l=0, r=0, t=50, b=0), height=560, showlegend=False)
    return fig

"""Attribute metadata shared by all results/*.csv objects."""
from __future__ import annotations

from .common import A

RESULT_ATTR_META = {
    "date": A("string", "Timestamp when the result/phase was recorded, in Paris local time (ISO 8601 with +02:00 offset).", format="iso-datetime-offset", complex=True),
    "stage_code": A("string", "Opaque source stage identifier encoding event/stage/phase (e.g. 'SWMM100MBA------------HEAT000100--'). Not present in schedules.csv, so it is NOT a declared FK; use it only as a within-file stage key.", format="code", complex=True),
    "event_code": A("string", "Opaque source event code (e.g. 'SWMM100MBA'). It has no dictionary in this dataset and is not the same key as events.csv; resolve events via (`discipline_code`, `event_name`).", format="code", complex=True),
    "event_name": A("string", "Event name within this discipline. Part of the composite FK (`discipline_code`, `event_name`) -> events.csv.(`sport_code`, `event`).", complex=True),
    "event_stage": A("string", "Full stage label, usually event name plus stage/round (e.g. \"Men's 100m Backstroke - Heat 1\"). Display label, not a key.", complex=True),
    "stage": A("string", "Short stage/round label (e.g. 'Heat 1', 'Final', 'Round of 16'). Repeated across events; display only."),
    "gender": A("string", "Event gender/category code: M (men), W (women), X (mixed). Exact values for this file are listed below.", format="enum"),
    "discipline_name": A("string", "Sport/discipline display name; constant within a result file. FK -> events.csv.sport.", format="enum-like"),
    "discipline_code": A("string", "3-letter sport/discipline code; constant within a result file. Together with `event_name` forms the composite FK to events.csv.(sport_code, event).", format="code"),
    "venue": A("string", "Venue label for the result row. Coverage differs by file: all values exist in schedules.csv.venue, but only some (or none) exist verbatim in venues.csv.venue.", complex=True),
    "participant_code": A("string", "Participant identifier. POLYMORPHIC via `participant_type`: Person -> athletes.csv.code; Team -> teams.csv.code. Person codes are numeric-looking text; team codes are alphanumeric.", format="polymorphic-id", complex=True),
    "participant_name": A("string", "Participant display name: athlete name ('SURNAME Given') for Person rows, team/country or pair label for Team rows."),
    "participant_type": A("string", "Kind of competitor on the row: 'Person' (athlete) or 'Team' (team or pair). Determines the target table of `participant_code`.", format="enum"),
    "participant_country_code": A("string", "NOC/delegation code of the participant. FK -> nocs.csv.code.", format="code"),
    "participant_country": A("string", "Country display name corresponding to `participant_country_code`."),
    "rank": A("number", "Rank/placing within the stage (1 = first). Null when the competitor has no valid rank (e.g. DNF/DSQ or non-ranked round). Ties use the same rank."),
    "result": A("dynamic", "Raw result value. Interpretation depends on `result_type`: e.g. TIME is a duration string ('1:50:52.7'), POINTS/SCORE/WEIGHT are numeric, IRM-type rows carry an invalid-result reason. The exact storage type for this file is described below.", complex=True),
    "result_type": A("string", "How to read `result`: e.g. TIME (duration), POINTS, SCORE, DISTANCE, STROKES, PERCENT, WEIGHT, FAULT, RANK, NO_SCORE, IRM/RM or IRM_* (no valid mark). Exact values for this file are listed below.", format="enum", complex=True),
    "result_IRM": A("string", "Invalid Result Marker code explaining why there is no valid result (e.g. DNF = did not finish, DNS = did not start, DSQ = disqualified, LAP, RET, WD, Fall, NO_SCORE). Sport-specific; values actually used in this file are listed below.", format="enum", complex=True),
    "result_diff": A("mixed", "Gap/difference relative to the winner/leader. Stored as a number in some disciplines (seconds or points) or as a signed text delta in others (e.g. '+0.287', '+0:09'). Null when not applicable.", complex=True),
    "result_WLT": A("string", "Outcome of a head-to-head match/bout: W = win, L = loss, T = tie/draw (where present).", format="enum"),
    "qualification_mark": A("string", "Qualification/advancement marker assigned in this stage (e.g. Q, q, R, QF, SF, FA/FB, SA/B, Re). Codes are sport/stage-specific; exact values in this file are listed below.", format="enum", complex=True),
    "start_order": A("number", "Start order / lane / bout order within the stage. Nullable in some files."),
    "bib": A("number", "Bib/competition number worn by the participant. Nullable in some files."),
}

# Preferred column order in generated objects (only columns present in each file are used).
RESULT_COLUMN_ORDER = [
    "date", "stage_code", "event_code", "event_name", "event_stage", "stage",
    "gender", "discipline_name", "discipline_code", "venue", "participant_code",
    "participant_name", "participant_type", "participant_country_code",
    "participant_country", "rank", "result", "result_type", "result_IRM",
    "result_diff", "result_WLT", "qualification_mark", "start_order", "bib",
]

RESULT_GROUP_SPECS = [
    (["discipline_name", "discipline_code"], "Sport/discipline display name and its 3-letter code (constant within a result file)."),
    (["event_code", "event_name"], "Opaque source event code and the event display name for the same event within this discipline."),
    (["stage_code", "event_stage", "stage"], "Opaque stage code, full stage label and short stage label for the same stage."),
    (["participant_country_code", "participant_country"], "NOC code and country display name for the participant's delegation."),
    (["participant_code", "participant_name"], "Participant identifier and display name for the same competitor."),
]

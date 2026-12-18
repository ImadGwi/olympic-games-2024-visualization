"""Core-object metadata, part B (schedules, torch, medals)."""
from __future__ import annotations

from .common import A

CORE_META_B = {
    "schedules.csv": {
        "description": (
            "Day-by-day competition schedule (3,895 rows). Each row is one scheduled session/"
            "phase of an event at a venue, including ceremonies and cancelled sessions. There is "
            "no primary key. Events link by (`discipline_code`, `event`) to events.csv; venue "
            "links to venues.csv only partially because schedules uses 40 venue labels vs 35 canonical venues."
        ),
        "pk": None,
        "attrs": {
            "start_date": A("string", "Scheduled session start timestamp in Paris local time (ISO 8601 with +02:00 offset).", format="iso-datetime-offset", complex=True),
            "end_date": A("string", "Scheduled session end timestamp in Paris local time (ISO 8601 with +02:00 offset). Nullable (2 ceremony rows).", format="iso-datetime-offset", complex=True),
            "day": A("string", "Calendar day of the session (YYYY-MM-DD), convenient for day-level grouping.", format="iso-date"),
            "status": A("string", "Session status: FINISHED (3,824), CANCELLED (70), SCHEDULED (1).", format="enum"),
            "discipline": A("string", "Sport/discipline display name (47 distinct incl. 'Opening Ceremony' and 'Closing Ceremony'). Matches events.sport for 45 normal sports; ceremonies have no row in events.csv.", format="enum-like"),
            "discipline_code": A("string", "Sport/discipline code (46 distinct). FK -> events.sport_code for 45 codes; 'CER' (ceremonies) is not in events.csv.", format="code"),
            "event": A("string", "Event name (288 distinct, all present in events.csv as labels). Nullable (2 ceremony rows). Composite FK with `discipline_code` -> events.(sport_code, event): valid for 3,885 of 3,893 non-null rows; 8 Artistic Gymnastics qualification rows use generic 'Men'/'Women' labels that do not form an event pair in events.csv.", complex=True),
            "event_medal": A("integer", "Medal indicator/count for the session as published: 0 (3,398), 1 (329), 3 (168).", format="enum"),
            "phase": A("string", "Detailed phase/stage label within the event (e.g. \"Men's Group B\", 'Final'). Nullable (2 ceremony rows). Free text, not a code.", complex=True),
            "gender": A("string", "Session gender/category code: M (men), W (women), X (mixed), O (open). Nullable (2 ceremony rows).", format="enum"),
            "event_type": A("string", "Source event-format classification: ATH (individual, non-head-to-head), HATH (head-to-head individual), TEAM (team, non-head-to-head), HTEAM (head-to-head team), COUP (couple/pair, non-head-to-head), HCOUP (head-to-head couple/pair). Nullable (2 ceremony rows).", format="enum"),
            "venue": A("string", "Venue label (40 distinct). 23 of 40 distinct labels match venues.csv.venue; the other 17 are sub-venues or naming variants (e.g. La Concorde 1-4, South Paris Arena 1/4/6, Roland-Garros Stadium, Nautical St - Flat water). Nullable (2 ceremony rows).", complex=True),
            "venue_code": A("string", "Source venue code (40 distinct, e.g. STA, CPL, INV). Nullable (2 ceremony rows). 35 of 40 codes occur in schedules_preliminary.venue_code; not present in venues.csv.", format="code"),
            "location_description": A("string", "Human-readable venue/location label (91 distinct, finer-grained than venue; e.g. 'Grand Palais - Blue Piste'). Nullable (2 ceremony rows).", complex=True),
            "location_code": A("string", "Source code for the finer-grained location (91 distinct, e.g. FEB for Grand Palais - Blue Piste). Nullable (2 ceremony rows).", format="code"),
            "url": A("string", "Relative Olympics.com schedule/result path for the session (starts with '/en/paris-2024/...'). Nullable (85 rows).", format="relative-url"),
        },
        "groups": [
            (["discipline", "discipline_code"], "Sport/discipline name and code for the same sport."),
            (["venue", "venue_code"], "Venue display label and source venue code for the same venue."),
            (["location_description", "location_code"], "Finer-grained location description and its code for the same location."),
        ],
        "notes": [
            "No primary key / row id. Multiple sessions share event, venue and day.",
            "Two ceremony rows (Opening Ceremony and Closing Ceremony, discipline_code=CER) have no matching events.csv row and null event/venue/phase/gender/event_type fields.",
            "Eight Artistic Gymnastics qualification rows use event='Men' or 'Women'; those pairs do not exist in events.csv, although both labels do appear as events in other sports.",
            "Discipline-code FK integrity: 45/46 distinct codes match events.sport_code (CER is the exception). Composite (discipline_code,event) matches 3,885 of 3,893 non-null rows.",
            "Venue FK to venues.csv is partial: 23/40 distinct labels match; every schedule venue label is also present in the result files' venue vocabulary.",
        ],
    },

    "schedules_preliminary.csv": {
        "description": (
            "Preliminary/early schedule snapshot (2,298 rows, UTC timestamps) with estimated-time "
            "flags, medal flags, venue fields and head-to-head team matchups. It is not a row-by-row "
            "duplicate of schedules.csv. Venue information is split across `venue_code`/`description` "
            "and fallback `venue_code_other`/`discription_other`; the latter column name is misspelled in the source."
        ),
        "pk": None,
        "attrs": {
            "date_start_utc": A("string", "Scheduled start timestamp in UTC (ISO 8601 with Z suffix).", format="iso-datetime"),
            "date_end_utc": A("string", "Scheduled end timestamp in UTC (ISO 8601 with Z suffix).", format="iso-datetime"),
            "estimated": A("boolean", "Source flag: whether the scheduled time/date is estimated (True = 10 rows, False = 2,288)."),
            "estimated_start": A("boolean", "Source flag: whether the start time is estimated (True = 168 rows)."),
            "start_text": A("string", "Start time only as text (e.g. '09:00'); present in only 2 rows, otherwise null. Prefer date_start_utc.", format="time-text"),
            "medal": A("number", "Medal indicator/count as published: null (1,808), 1 (341), 3 (149). Stored as float because of nulls; treat as integer flag/count."),
            "venue_code": A("string", "Primary venue code (35 distinct, e.g. INV, BCY, STA). FK -> schedules.csv.venue_code (all 35 distinct values matched). Nullable (82 rows); when null the venue is in `venue_code_other`.", format="code"),
            "description": A("string", "Mixed-semantics text field: when `venue_code` is present it is the venue name (35 values, all matching schedules.venue); when `venue_code` is null it holds an event/session label (e.g. 'Marathon Race Walk Relay Mixed'). Do not treat as a venue column unconditionally.", complex=True),
            "venue_code_other": A("string", "Fallback venue code for rows where `venue_code` is null (10 distinct values). FK -> schedules.csv.venue_code (all 10 matched). Nullable (2,216 rows).", format="code", complex=True),
            "discription_other": A("string", "Fallback venue display name paired with `venue_code_other`. NOTE: column name is misspelled 'discription_other' in the source CSV; keep the exact spelling. All 10 non-null values match schedules.venue. Nullable (2,216 rows).", complex=True),
            "team_1_code": A("string", "NOC code of team 1 for head-to-head matchup rows (43 distinct). FK -> nocs.csv.code (all matched). Nullable (2,086 rows).", format="code"),
            "team_1": A("string", "Display name of team 1 paired with `team_1_code`. Nullable (2,086 rows)."),
            "team_2_code": A("string", "NOC code of team 2 for head-to-head matchup rows (43 distinct). FK -> nocs.csv.code (all matched). Nullable (2,086 rows).", format="code"),
            "team_2": A("string", "Display name of team 2 paired with `team_2_code`. Nullable (2,086 rows)."),
            "tag": A("string", "Sport/discipline slug (45 distinct). FK -> events.tag (all 45 matched). Preferred canonical sport key because `sport` has 3 non-canonical labels.", format="slug"),
            "sport": A("string", "Sport/discipline display label (45 distinct). 42 match events.sport; 3 non-canonical labels exist: 'Basketball 3x3' (canonical '3x3 Basketball'), 'Cycling Track ' (trailing space), 'Trampoline' (canonical 'Trampoline Gymnastics'). Use `tag`/`sport_code` for joins.", complex=True),
            "sport_code": A("string", "3-letter sport/discipline code (45 distinct). FK -> events.sport_code (all 45 matched).", format="code"),
            "sport_url": A("string", "Official Olympics.com URL for the sport; mirrored from events.sport_url.", format="uri"),
        },
        "groups": [
            (["venue_code_other", "discription_other"], "Fallback venue code and venue name for the same venue; note the source typo 'discription_other'."),
            (["team_1_code", "team_1"], "Team 1 NOC code and display name for the same team."),
            (["team_2_code", "team_2"], "Team 2 NOC code and display name for the same team."),
            (["tag", "sport", "sport_code", "sport_url"], "Canonical sport identifiers (slug, label, code, URL) for the same sport; note `sport` alone has 3 non-canonical labels."),
        ],
        "notes": [
            "No primary key. This is a preliminary schedule snapshot; do not assume it joins row-for-row to schedules.csv.",
            "`description` is mixed: venue name when venue_code is present, event/session label when venue_code is null. `discription_other` is a misspelled source column name.",
            "Timestamps are UTC (Z), unlike schedules.csv which uses Paris local time (+02:00).",
            "`sport` has 3 non-canonical values; join on `tag` or `sport_code` instead.",
            "`team_1_code`/`team_2_code` are populated for 212 matchup rows (2,298 - 2,086 null).",
        ],
    },

    "torch_route.csv": {
        "description": (
            "Olympic torch relay route stages: one row per stage/event (73 rows), with city, "
            "UTC start/end timestamps, a slug, official URL and an optional stage number. "
            "`tag` is a unique, non-null stage identifier and is used as the primary key."
        ),
        "pk": ["tag"],
        "attrs": {
            "title": A("string", "Stage title (e.g. 'Lighting Ceremony', 'Relay in Greece'); unique across the 73 rows."),
            "city": A("string", "City/location label for the stage. Nullable (1 row)."),
            "date_start": A("string", "Stage start timestamp in UTC (ISO 8601 with Z suffix).", format="iso-datetime"),
            "date_end": A("string", "Stage end timestamp in UTC (ISO 8601 with Z suffix).", format="iso-datetime"),
            "tag": A("string", "URL slug identifying the stage (e.g. 'lighting-ceremony'). Primary key; all 73 values unique and non-null.", format="slug"),
            "url": A("string", "Official Olympics.com torch-relay stage URL. Unique across rows.", format="uri"),
            "stage_number": A("integer", "Numeric relay stage number (1..68; stored as float in CSV only because 5 rows are null). Nullable (5 rows) for special ceremony/logistics stages."),
        },
        "groups": [
            (["title", "tag", "url"], "Three identifiers for the same torch-relay stage: title, slug and official URL."),
        ],
        "notes": [
            "Standalone table: no foreign keys to other dataset files.",
            "5 rows have null stage_number and 1 row has null city.",
        ],
    },

    "medallists.csv": {
        "description": (
            "Athlete-level medallist record (2,315 rows). Team events are expanded to one row "
            "per squad member, so `team`, `team_gender` and `code_team` are populated only for "
            "team/couple events. Includes 47 rows flagged is_medallist=False (team squad members "
            "not credited as medallists) — filter is_medallist=True for official medallist counts. "
            "There is no single-column primary key."
        ),
        "pk": None,
        "attrs": {
            "medal_date": A("string", "Date the medal was decided/awarded (YYYY-MM-DD).", format="iso-date"),
            "medal_type": A("string", "Medal colour label: 'Gold Medal', 'Silver Medal', 'Bronze Medal'.", format="enum"),
            "medal_code": A("number", "Numeric medal ordinal: 1 = Gold, 2 = Silver, 3 = Bronze. Nullable (1 row, TUNJUNG Gregoria Mariska, Bronze Medal). Stored as float because of the null.", format="enum"),
            "name": A("string", "Athlete display name for this medallist row, usually 'SURNAME Given'."),
            "gender": A("string", "Athlete gender: 'Male' or 'Female'.", format="enum"),
            "country_code": A("string", "NOC/delegation code of the athlete/team. FK -> nocs.csv.code (all 92 distinct values matched).", format="code"),
            "country": A("string", "Short country display name for `country_code`."),
            "country_long": A("string", "Long country display name for `country_code`."),
            "nationality_code": A("string", "NOC code of nationality; FK -> nocs.csv.code (all 92 distinct non-null values matched). Nullable (1 row).", format="code"),
            "nationality": A("string", "Short nationality display name. Nullable (1 row)."),
            "nationality_long": A("string", "Long nationality display name. Nullable (1 row)."),
            "team": A("string", "Team or pair display label for team/couple events (e.g. 'United States of America', \"LIU Hao / JI Bowen\"). Null for individual events (760 rows)."),
            "team_gender": A("string", "Team/category code for team/couple events: W, M, X, O. Null for individual events (760 rows).", format="enum"),
            "discipline": A("string", "Sport/discipline display name (45 distinct). FK -> events.sport (all 45 matched); part of composite FK with `event` to events.(sport,event).", format="enum-like"),
            "event": A("string", "Event name within the discipline (288 distinct). Composite FK (discipline, event) -> events.(sport, event) holds for all 2,315 rows.", complex=True),
            "event_type": A("string", "Event-format classification: ATH (individual), HATH (head-to-head individual), TEAM (team), HTEAM (head-to-head team), COUP (couple/pair), HCOUP (head-to-head couple/pair). Determines whether team fields are populated.", format="enum"),
            "url_event": A("string", "Relative Olympics.com results path for the event/medal match (starts with '/en/paris-2024/...'). Nullable (21 rows).", format="relative-url"),
            "birth_date": A("string", "Athlete date of birth (YYYY-MM-DD).", format="iso-date"),
            "code_athlete": A("string", "Athlete identifier (numeric-looking string). FK -> athletes.csv.code (all 2,054 distinct values matched).", format="numeric-id"),
            "code_team": A("string", "Team identifier for team/couple events. FK -> teams.csv.code (all 284 distinct non-null values matched). Null for individual events (760 rows, same rows where `team` is null).", format="code"),
            "is_medallist": A("boolean", "True for official medallists (2,268 rows); False for 47 team-squad rows that appear with a medal_type context but are not counted as medallists. Filter is_medallist = true for medal tallies."),
        },
        "groups": [
            (["name", "code_athlete"], "Display name and athlete code for the same athlete."),
            (["country_code", "country", "country_long"], "Three representations of the athlete's delegation country: NOC code, short name and long name."),
            (["nationality_code", "nationality", "nationality_long"], "Three representations of nationality: NOC code, short name and long name."),
            (["team", "code_team"], "Display label and team code for the same team/pair (present only for team/couple events)."),
        ],
        "notes": [
            "No primary key: a team event contributes one row per squad member. Row identity is a combination of athlete, event and medal context, not a single column.",
            "Filter `is_medallist = true` for the 2,268 official medallist rows; the 47 False rows are team-squad members (only in TEAM/HTEAM events).",
            "Team fields (`team`, `team_gender`, `code_team`) are null for all 760 individual-event rows; `code_team` is non-null exactly when `team` is non-null.",
            "`medal_code` is float because one Bronze row (TUNJUNG Gregoria Mariska) has null medal_code; `nationality_code`/`nationality`/`nationality_long` are also null on that row.",
            "`url_event` is a relative path with 21 nulls. `code_athlete` is numeric-looking text; keep it as a string to avoid type mismatches with other identifier columns.",
        ],
    },

    "medals.csv": {
        "description": (
            "Medal-winning competitor entries at one row per winning competitor (athlete or "
            "team/pair) per event (1,044 rows, 992 distinct competitor codes; an athlete/team "
            "can win several medals). `code` is POLYMORPHIC: athlete code for event_type "
            "ATH/HATH, team code for TEAM/HTEAM/COUP/HCOUP. Use `event_type` to choose the target "
            "table. There is no single-column primary key."
        ),
        "pk": None,
        "attrs": {
            "medal_type": A("string", "Medal colour label: 'Gold Medal', 'Silver Medal', 'Bronze Medal'.", format="enum"),
            "medal_code": A("number", "Numeric medal ordinal: 1 = Gold, 2 = Silver, 3 = Bronze. Nullable (1 row, same Tunjung bronze row as medallists.csv); stored as float because of the null.", format="enum"),
            "medal_date": A("string", "Date the medal was decided/awarded (YYYY-MM-DD).", format="iso-date"),
            "name": A("string", "Competitor display name: athlete name for individual events, team/pair label for team/couple events."),
            "gender": A("string", "Competitor/team gender code: M, W, X, O.", format="enum"),
            "discipline": A("string", "Sport/discipline display name (45 distinct). FK -> events.sport; part of composite FK with `event` to events.(sport,event).", format="enum-like"),
            "event": A("string", "Event name within the discipline (288 distinct). Composite FK (discipline, event) -> events.(sport, event) holds for all 1,044 rows.", complex=True),
            "event_type": A("string", "Event-format classification: ATH (individual), HATH (head-to-head individual), TEAM (team), HTEAM (head-to-head team), COUP (couple/pair), HCOUP (head-to-head couple/pair). Also tells whether `code` points to athletes.csv or teams.csv.", format="enum"),
            "url_event": A("string", "Relative Olympics.com results path for the event/medal match. Nullable (9 rows).", format="relative-url"),
            "code": A("string", "Polymorphic competitor identifier: athlete code (athletes.csv.code) when event_type is ATH/HATH; team or pair code (teams.csv.code) when event_type is TEAM/HTEAM/COUP/HCOUP. All 992 distinct codes resolve across the two targets under the event_type condition.", format="polymorphic-id", complex=True),
            "country_code": A("string", "NOC/delegation code of the competitor. FK -> nocs.csv.code (all 92 distinct values matched).", format="code"),
            "country": A("string", "Short country display name for `country_code`."),
            "country_long": A("string", "Long country display name for `country_code`."),
        },
        "groups": [
            (["name", "code"], "Display name and polymorphic competitor code for the same competitor."),
            (["country_code", "country", "country_long"], "Three representations of the competitor's delegation country: NOC code, short name and long name."),
        ],
        "notes": [
            "No primary key. 1,044 rows vs 992 distinct `code` values because one competitor can win several medals.",
            "`code` is polymorphic: resolve via event_type in (ATH, HATH) -> athletes.csv.code; event_type in (TEAM, HTEAM, COUP, HCOUP) -> teams.csv.code. Coverage is 100% in both branches (442 + 266 = 708 distinct athlete codes; 16 + 21 + 100 + 147 = 284 distinct team codes).",
            "`medals.csv` is competitor-level, whereas `medallists.csv` is athlete-level (team rows expanded to squad members). Counts are not interchangeable.",
            "One bronze row has null `medal_code` (Tunjung, Badminton Women's Singles); `url_event` is null for 9 rows.",
        ],
    },

    "medals_total.csv": {
        "description": (
            "Aggregated medal table by NOC: one row per medal-winning country (92 rows), with "
            "Gold/Silver/Bronze counts and Total. Primary key is `country_code`; the medal "
            "column names contain spaces and must be preserved exactly."
        ),
        "pk": ["country_code"],
        "attrs": {
            "country_code": A("string", "NOC/delegation code. Primary key (92 distinct, all non-null). FK -> nocs.csv.code (all matched).", format="code"),
            "country": A("string", "Short country display name for `country_code`."),
            "country_long": A("string", "Long country display name for `country_code`."),
            "Gold Medal": A("integer", "Number of gold medals won by the NOC (column name includes a space).", format="count"),
            "Silver Medal": A("integer", "Number of silver medals won by the NOC (column name includes a space).", format="count"),
            "Bronze Medal": A("integer", "Number of bronze medals won by the NOC (column name includes a space).", format="count"),
            "Total": A("integer", "Total medals for the NOC; equals Gold Medal + Silver Medal + Bronze Medal (column name is capitalised).", format="count"),
        },
        "groups": [
            (["country_code", "country", "country_long"], "Three representations of the NOC's country: NOC code, short name and long name."),
        ],
        "notes": [
            "One row per medal-winning NOC (92 rows), sorted by medal table order in the source.",
            "Column names 'Gold Medal', 'Silver Medal', 'Bronze Medal' contain spaces; quote them in SQL/pandas.",
        ],
    },
}

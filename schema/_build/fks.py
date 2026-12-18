"""Foreign-key / lookup relationship specifications."""
from __future__ import annotations

# A spec is a dict:
#   columns, ref_object, ref_columns,
#   mode: "scalar" (default) | "list"   (source cell is a Python-list literal)
#   kind: "foreign_key" (default) | "lookup" (target key is non-unique)
#   condition: optional pandas query selecting source rows
#   tolerant: bool (for list parsing; malformed bracket text is tolerated)
#   description: text shown in JSON / diagrams
#   include_if_zero: bool (default True; if False, only emit when matched > 0)
CORE_FKS = {
    "nocs.csv": [],
    "events.csv": [],
    "venues.csv": [
        {
            "columns": ["sports"], "ref_object": "events.csv", "ref_columns": ["sport"],
            "mode": "list", "tolerant": True,
            "description": "Element-wise soft FK: list of sport labels hosted at the venue -> events.sport. 43/45 distinct labels match; 2 non-canonical labels exist ('Cycling Track ', 'Trampoline').",
        },
    ],
    "athletes.csv": [
        {
            "columns": ["country_code"], "ref_object": "nocs.csv", "ref_columns": ["code"],
            "description": "Athlete's delegation NOC -> nocs.code. Complete: 206/206 distinct values matched.",
        },
        {
            "columns": ["nationality_code"], "ref_object": "nocs.csv", "ref_columns": ["code"],
            "description": "Athlete's nationality NOC -> nocs.code. Complete for non-null values: 197/197 distinct matched.",
        },
        {
            "columns": ["disciplines"], "ref_object": "events.csv", "ref_columns": ["sport"],
            "mode": "list", "tolerant": True,
            "description": "Element-wise FK: athlete's sport/discipline list -> events.sport. Complete after tolerant parsing of 3 malformed rows: 45/45 distinct sports matched.",
        },
    ],
    "coaches.csv": [
        {
            "columns": ["country_code"], "ref_object": "nocs.csv", "ref_columns": ["code"],
            "description": "Coach's delegation NOC -> nocs.code. Complete: 98/98 distinct matched.",
        },
        {
            "columns": ["disciplines"], "ref_object": "events.csv", "ref_columns": ["sport"],
            "description": "Coach's sport (scalar string, despite plural column name) -> events.sport. Complete: 12/12 distinct matched.",
        },
    ],
    "technical_officials.csv": [
        {
            "columns": ["organisation_code"], "ref_object": "nocs.csv", "ref_columns": ["code"],
            "description": "Official's organisation code -> nocs.code. PARTIAL: 93/107 distinct codes match; 14 are international federation codes not in nocs.csv (FIG, FIBA, FIVB, IHF, IJF, ISA, PBU, UCI, WR, WS, WT, WSK, WAQU, UWW).",
        },
        {
            "columns": ["disciplines"], "ref_object": "events.csv", "ref_columns": ["sport"],
            "mode": "list", "tolerant": True,
            "description": "Element-wise FK: official's sports list -> events.sport. Complete: 25/25 distinct matched.",
        },
    ],
    "teams.csv": [
        {
            "columns": ["country_code"], "ref_object": "nocs.csv", "ref_columns": ["code"],
            "description": "Team's delegation NOC -> nocs.code. Complete: 104/104 distinct matched.",
        },
        {
            "columns": ["discipline"], "ref_object": "events.csv", "ref_columns": ["sport"],
            "description": "Team's sport display name -> events.sport. Complete: 28/28 distinct matched.",
        },
        {
            "columns": ["disciplines_code"], "ref_object": "events.csv", "ref_columns": ["sport_code"],
            "description": "Team's sport code -> events.sport_code. Complete: 28/28 distinct matched.",
        },
        {
            "columns": ["disciplines_code", "events"], "ref_object": "events.csv", "ref_columns": ["sport_code", "event"],
            "description": "Composite FK (sport code, event name) -> events.(sport_code, event). Complete for all 1,377 non-null rows.",
        },
        {
            "columns": ["athletes_codes"], "ref_object": "athletes.csv", "ref_columns": ["code"],
            "mode": "list", "tolerant": True,
            "description": "Element-wise soft FK: list of roster athlete codes -> athletes.code. PARTIAL: 6,055/6,534 distinct codes matched; 479 codes are absent from athletes.csv.",
        },
        {
            "columns": ["coaches_codes"], "ref_object": "coaches.csv", "ref_columns": ["code"],
            "mode": "list", "tolerant": True,
            "description": "Element-wise soft FK: list of roster coach codes -> coaches.code. PARTIAL: 497/1,002 distinct codes matched; 505 codes are absent from coaches.csv.",
        },
    ],
    "schedules.csv": [
        {
            "columns": ["discipline_code"], "ref_object": "events.csv", "ref_columns": ["sport_code"],
            "description": "Schedule sport code -> events.sport_code. PARTIAL: 45/46 distinct codes matched; 'CER' (Opening/Closing ceremonies) is not an events.csv sport.",
        },
        {
            "columns": ["discipline_code", "event"], "ref_object": "events.csv", "ref_columns": ["sport_code", "event"],
            "description": "Composite FK (sport code, event name) -> events.(sport_code, event). PARTIAL: 3,885 of 3,893 non-null rows match; 8 Artistic Gymnastics qualification rows use generic 'Men'/'Women' event labels. 2 ceremony rows have null event.",
        },
        {
            "columns": ["venue"], "ref_object": "venues.csv", "ref_columns": ["venue"],
            "description": "Schedule venue label -> venues.venue. PARTIAL: 23/40 distinct labels (rows: see integrity) match venues.csv; 17 sub-venue/naming variants are absent.",
        },
    ],
    "schedules_preliminary.csv": [
        {
            "columns": ["tag"], "ref_object": "events.csv", "ref_columns": ["tag"],
            "kind": "lookup",
            "description": "Canonical sport slug -> events.tag (repeated sport lookup). Complete: 45/45 distinct matched.",
        },
        {
            "columns": ["sport_code"], "ref_object": "events.csv", "ref_columns": ["sport_code"],
            "kind": "lookup",
            "description": "Sport code -> events.sport_code (repeated sport lookup). Complete: 45/45 distinct matched.",
        },
        {
            "columns": ["sport"], "ref_object": "events.csv", "ref_columns": ["sport"],
            "description": "Sport display label -> events.sport. PARTIAL: 42/45 distinct labels match; 'Basketball 3x3', 'Cycling Track ' (trailing space) and 'Trampoline' are non-canonical.",
        },
        {
            "columns": ["venue_code"], "ref_object": "schedules.csv", "ref_columns": ["venue_code"],
            "kind": "lookup",
            "description": "Primary venue code -> schedules.venue_code (non-unique lookup). Complete for non-null values: 35/35 distinct matched; 82 null rows.",
        },
        {
            "columns": ["description"], "ref_object": "schedules.csv", "ref_columns": ["venue"],
            "condition": "venue_code.notna()",
            "description": "When `venue_code` is present, `description` is the venue name -> schedules.venue (non-unique lookup). Complete for all 35 such labels; when `venue_code` is null the column instead holds event/session labels and is not a venue.",
        },
        {
            "columns": ["discription_other"], "ref_object": "schedules.csv", "ref_columns": ["venue"],
            "kind": "lookup",
            "description": "Fallback venue display name (source column typo `discription_other`) -> schedules.venue. Complete for all 10 non-null distinct labels; null on 2,216 rows.",
        },
        {
            "columns": ["venue_code_other"], "ref_object": "schedules.csv", "ref_columns": ["venue_code"],
            "kind": "lookup",
            "description": "Fallback venue code -> schedules.venue_code (non-unique lookup). Complete for non-null values: 10/10 distinct matched; 2,216 null rows.",
        },
        {
            "columns": ["team_1_code"], "ref_object": "nocs.csv", "ref_columns": ["code"],
            "description": "Team 1 NOC code -> nocs.code. Complete: 43/43 distinct matched; populated on 212 matchup rows.",
        },
        {
            "columns": ["team_2_code"], "ref_object": "nocs.csv", "ref_columns": ["code"],
            "description": "Team 2 NOC code -> nocs.code. Complete: 43/43 distinct matched; populated on 212 matchup rows.",
        },
    ],
    "torch_route.csv": [],
    "medallists.csv": [
        {
            "columns": ["code_athlete"], "ref_object": "athletes.csv", "ref_columns": ["code"],
            "description": "Athlete identifier -> athletes.code. Complete: 2,054/2,054 distinct matched.",
        },
        {
            "columns": ["code_team"], "ref_object": "teams.csv", "ref_columns": ["code"],
            "description": "Team identifier for team/couple events -> teams.code. Complete for non-null values: 284/284 distinct matched; null on 760 individual-event rows.",
        },
        {
            "columns": ["country_code"], "ref_object": "nocs.csv", "ref_columns": ["code"],
            "description": "Athlete/team delegation NOC -> nocs.code. Complete: 92/92 distinct matched.",
        },
        {
            "columns": ["nationality_code"], "ref_object": "nocs.csv", "ref_columns": ["code"],
            "description": "Athlete nationality NOC -> nocs.code. Complete for non-null values: 92/92 distinct matched; 1 null.",
        },
        {
            "columns": ["discipline"], "ref_object": "events.csv", "ref_columns": ["sport"],
            "description": "Sport/discipline display name -> events.sport. Complete: 45/45 distinct matched.",
        },
        {
            "columns": ["discipline", "event"], "ref_object": "events.csv", "ref_columns": ["sport", "event"],
            "description": "Composite FK (sport, event name) -> events.(sport, event). Complete for all 2,315 rows.",
        },
    ],
    "medals.csv": [
        {
            "columns": ["code"], "ref_object": "athletes.csv", "ref_columns": ["code"],
            "condition": "event_type in ['ATH', 'HATH']",
            "description": "Polymorphic `code` -> athletes.code ONLY when event_type is ATH or HATH (individual events). Complete for that branch: 708/708 distinct codes matched.",
        },
        {
            "columns": ["code"], "ref_object": "teams.csv", "ref_columns": ["code"],
            "condition": "event_type in ['TEAM', 'HTEAM', 'COUP', 'HCOUP']",
            "description": "Polymorphic `code` -> teams.code ONLY when event_type is TEAM, HTEAM, COUP or HCOUP (team/couple events). Complete for that branch: 284/284 distinct codes matched.",
        },
        {
            "columns": ["country_code"], "ref_object": "nocs.csv", "ref_columns": ["code"],
            "description": "Competitor delegation NOC -> nocs.code. Complete: 92/92 distinct matched.",
        },
        {
            "columns": ["discipline"], "ref_object": "events.csv", "ref_columns": ["sport"],
            "description": "Sport/discipline display name -> events.sport. Complete: 45/45 distinct matched.",
        },
        {
            "columns": ["discipline", "event"], "ref_object": "events.csv", "ref_columns": ["sport", "event"],
            "description": "Composite FK (sport, event name) -> events.(sport, event). Complete for all 1,044 rows.",
        },
    ],
    "medals_total.csv": [
        {
            "columns": ["country_code"], "ref_object": "nocs.csv", "ref_columns": ["code"],
            "description": "NOC code -> nocs.code. Complete: 92/92 distinct matched.",
        },
    ],
}

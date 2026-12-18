"""Dataset-wide metadata and code glossaries."""

DATASET = {
    "name": "Paris 2024 Olympic Summer Games",
    "creator": "Petro Ivaniuk (Kaggle: piterfm)",
    "source_url": "https://www.kaggle.com/datasets/piterfm/paris-2024-olympic-summer-games?resource=download",
    "dataset_version": "27 (last updated 2024-08-27)",
    "license": "CC BY-NC-SA 4.0",
    "local_data_root": "data/",
    "generated_on": "2026-12-18",
}

CONVENTIONS = {
    "object_key": "Path of the CSV file relative to data/, with forward slashes and including the .csv extension (e.g. 'athletes.csv', 'results/Swimming.csv'). This is the exact file name and the object name.",
    "attribute_key": "Exact CSV column header, including spaces and source typos (e.g. 'Gold Medal', 'discription_other'). No renaming is applied.",
    "value": "One real sample value (mock/illustrative only) converted to the logical JSON type, so a reader can see the shape of the value. It is NOT a constraint, default or complete domain. For array attributes a parsed list is shown; csv_storage explains how the raw CSV cell encodes it.",
    "nullable": "True when at least one row has an empty/null cell.",
    "distinct_count": "Number of distinct non-null values in the file snapshot (nulls excluded).",
    "unique": "True when every non-null value is distinct and at least one non-null value exists (so an attribute can be unique and still nullable).",
    "key_role": "primary_key / primary_key_component / foreign_key / foreign_key_component. FKs are also listed in the object's foreign_keys array.",
    "column_groups": "Attributes in the same file that describe the same entity/concept (alternate identifiers or representations, e.g. code|name|long_name). The key is the pipe-joined column list; the value is a pipe-joined example row preserving that order. column_group_descriptions explains each group.",
    "low_cardinality_values": "Attributes with at most 12 distinct non-null values. In schema.md these values are printed in a table below the object's JSON block; in schema.json they are stored inside the object under low_cardinality_values.",
    "foreign_key_status": {
        "verified": "Every non-null source value matched the referenced key (100%).",
        "partial": "Some source values did not match the referenced key; exact counts and examples are recorded in integrity/unmatched_examples.",
        "invalid": "No source value matched (not expected for these files).",
    },
    "foreign_key_integrity": "Counts are computed from the actual CSV snapshot. Unit is distinct_values for scalar keys, rows for composite keys, or distinct_list_elements for list-valued keys.",
    "kind": "foreign_key = declarative FK/lookup relationship; lookup = parent key is a non-unique lookup column (e.g. results.venue -> schedules.venue). Composite keys list multiple columns in matching order.",
    "types": {
        "string": "Text, code, name, date/time as stored in CSV or identifier; see format.",
        "integer": "Whole number (JSON integer).",
        "number": "Numeric value that may have decimals (JSON number).",
        "boolean": "true/false.",
        "array": "String-encoded list in CSV; the logical value is a JSON array of strings. CSV storage is a Python-list literal with single/double quotes, NOT JSON; parse with ast.literal_eval or a tolerant parser.",
    },
}

TYPE_SYSTEM = [
    ("string", "Text, code, name, date, datetime, URL, slug or identifier.", "format adds iso-date, iso-datetime, iso-datetime-offset, code, slug, uri, relative-url, enum, free-text, numeric-id."),
    ("integer", "Whole number", "Counts, positions, numeric surrogate IDs, ranks."),
    ("number", "Integer or decimal number", "Heights, weights, measurements, results; nullability may have forced float storage in CSV."),
    ("boolean", "true / false", "Flags such as current, estimated, is_medallist."),
    ("array", "JSON array of strings (logical); stored in CSV as a Python-list literal string", "Near/within group from ast.literal_eval; 3 malformed cells in athletes.csv need tolerant parsing."),
]

GLOSSARY = {
    "event_type": {
        "description": "Event-format classification used by medals.csv, medallists.csv and schedules.csv. The H prefix denotes a head-to-head format (inferred from the distribution of sports; the exact codes are source values). It also determines whether medals.code points to an athlete or a team.",
        "values": {
            "ATH": "Individual athlete event, non-head-to-head (e.g. athletics, swimming). medals.code -> athletes.code.",
            "HATH": "Head-to-head individual event (e.g. fencing, judo, tennis, boxing). medals.code -> athletes.code.",
            "TEAM": "Team event, non-head-to-head (e.g. relay, rowing, artistic gymnastics team). medals.code -> teams.code.",
            "HTEAM": "Head-to-head team event (e.g. football, basketball, hockey, volleyball). medals.code -> teams.code.",
            "COUP": "Couple/pair event, non-head-to-head (e.g. artistic swimming duet, canoe double). medals.code -> teams.code.",
            "HCOUP": "Head-to-head couple/pair event (e.g. badminton/table tennis/tennis doubles, beach volleyball pairs). medals.code -> teams.code.",
        },
    },
    "gender_codes": {
        "description": "Compact codes used in most results/schedule/medal tables; athletes.csv spells gender out as Male/Female.",
        "values": {"M": "Men", "W": "Women", "X": "Mixed", "O": "Open (e.g. equestrian)"},
    },
    "nocs_note": {
        "description": "Status flag in nocs.csv (`note`), inferred from the code set and counts.",
        "values": {"P": "Participating NOC in Paris 2024 (206 rows)", "H": "Historical / non-current code kept for reference (15 rows)", "NP": "Not participating in Paris 2024 (3 rows: BLR, IOA, RUS)"},
    },
    "result_type": {
        "description": "Tells how to parse the `result` column. Prefixes IRM_/RM mean the row carries an invalid/no-mark code instead of a normal mark.",
        "values": {
            "TIME": "Duration string (e.g. '1:50:52.7' or '36:12.16')", "POINTS": "Numeric points", "SCORE": "Score (numeric or text)", "DISTANCE": "Distance value", "STROKES": "Golf strokes", "SETS": "Sets/games score", "WEIGHT": "Weight lifted", "PERCENT": "Percentage score", "FAULT": "Fault count/points", "RANK": "Ranking-only result", "NO_SCORE": "No valid score", "RM": "Result marker / no valid mark", "IRM": "Invalid Result Marker", "IRM_POINTS": "Invalid marker instead of points", "IRM_TIME": "Invalid marker instead of time", "IRM_RANK": "Invalid marker instead of rank",
        },
    },
    "result_WLT": {
        "description": "Match outcome in head-to-head/team sports.",
        "values": {"W": "Win", "L": "Loss", "T": "Tie/draw"},
    },
    "result_IRM_examples": {
        "description": "Invalid Result Marker codes appearing across results/*.csv. Meaning can be sport-specific; the code is the authoritative value. Common examples:",
        "values": {
            "DNF": "Did not finish", "DNS": "Did not start", "DSQ": "Disqualified", "DQ": "Disqualified", "DQB": "Disqualified (sport-specific reason)", "RET": "Retired", "WD": "Withdrawn", "WDR": "Withdrawn", "LAP": "Lapped/overtaken", "EL": "Eliminated", "RT": "Retired (equestrian context)", "W/O": "Walkover", "FS": "False start", "Fall": "Fall (sport climbing)", "NO_SCORE": "No score", "BFD": "Black-flag disqualification (sailing)", "UFD": "U-flag disqualification (sailing)", "OCS": "On course side (sailing start)", "DNC": "Did not compete", "SCP": "Scoring penalty (sailing)", "RDG": "Redress (sailing)", "NSC": "Not scored (sailing)", "DPI": "Disqualification points (sailing)", "OVL": "Overtaking penalty (athletics)", "REL": "Relegated (cycling)", "BUW": "Boat underweight (rowing)", "INJ": "Injury",
        },
    },
    "schedules_status": {
        "description": "Status of a scheduled session in schedules.csv.",
        "values": {"FINISHED": "Completed", "CANCELLED": "Cancelled", "SCHEDULED": "Still scheduled in the snapshot"},
    },
    "qualification_mark": {
        "description": "Qualification/advancement marker within a stage; codes are sport-specific and not a controlled vocabulary. Values used in a given result file are listed in that file's low-cardinality values table.",
        "values": {},
    },
}

DATA_QUALITY_SUMMARY = [
    "Composite event keys: events.csv has 329 rows but only 288 distinct event labels; use (sport_code, event) / (discipline, event), never event alone.",
    "No event_code in events.csv: result files use event_code/stage_code as opaque source codes with no dictionary; join results via (discipline_code, event_name) -> events.(sport_code, event).",
    "results.venue: 100% of venue labels in result files exist in schedules.csv.venue, but direct matching to the 35 canonical venues in venues.csv is partial (sub-venues and naming variants are missing).",
    "schedules.csv: 2 ceremony rows (discipline_code=CER) have no events.csv row and null event/venue fields; 8 Artistic Gymnastics qualification rows use 'Men'/'Women' event labels that do not form valid (discipline_code,event) pairs.",
    "teams.athletes_codes and teams.coaches_codes are soft FKs: 479 of 6,534 distinct athlete codes and 505 of 1,002 distinct coach codes are absent from athletes.csv/coaches.csv respectively.",
    "athletes.height and athletes.weight use 0.0 as a missing sentinel (6,032 and 10,792 zeros); convert 0 to null before analysis.",
    "athletes.disciplines/events are Python-list strings; 3 non-current rows contain malformed bracket text. athletes.events also contains 'Relay Only Athlete', absent from events.csv.",
    "medals.code is polymorphic: branch on event_type (ATH/HATH -> athletes.code; TEAM/HTEAM/COUP/HCOUP -> teams.code).",
    "medallists.csv contains 47 rows with is_medallist=False (team squad members); filter is_medallist=true for official medallist counts. medallists is athlete-level; medals is competitor-level.",
    "technical_officials.organisation_code includes 14 federation codes not in nocs.csv (93/107 match).",
    "Data are stored with source encoding artifacts (e.g. 'Trocad�ro', 'Ch�teau de Versailles', 'Chateauroux'); names are preserved verbatim in attributes and values.",
]

"""Core-object metadata, part A (dimensions, people, teams)."""
from __future__ import annotations

from .common import A

CORE_ORDER = [
    "nocs.csv", "events.csv", "venues.csv", "athletes.csv", "coaches.csv",
    "technical_officials.csv", "teams.csv", "schedules.csv",
    "schedules_preliminary.csv", "torch_route.csv", "medallists.csv",
    "medals.csv", "medals_total.csv",
]

CORE_META_A = {
    "nocs.csv": {
        "description": (
            "National Olympic Committees (NOCs) and related team codes. One row per code. "
            "It contains the 206 participating delegations plus historical (H) and "
            "non-participating (NP) codes, so it is the master lookup for every "
            "country/NOC code in the dataset. Use `code`, never the display name, for joins."
        ),
        "pk": ["code"],
        "attrs": {
            "code": A("string", "National Olympic Committee code (3-letter IOC/NOC code; a few historical codes are longer, e.g. BOC, EUN, OAR, ROC). Primary key and join key for all country/NOC codes.", format="code"),
            "country": A("string", "Short display name of the NOC/team. Not unique (COR and KOR both use 'Korea')."),
            "country_long": A("string", "Long display name of the NOC/team. Not unique (EOR and ROT both use 'Refugee Olympic Team')."),
            "tag": A("string", "URL-friendly slug derived from the country name (e.g. 'algeria'). Not unique: COR and KOR share 'korea'; not a join key.", format="slug"),
            "note": A("string", "Status of the code: P = participating NOC in Paris 2024 (206 rows), H = historical/defunct code included for reference (15 rows), NP = not participating in Paris 2024 (3 rows: BLR, IOA, RUS). Meaning inferred from the code set and row counts.", format="enum"),
        },
        "groups": [
            (["code", "country", "country_long", "tag"], "Four identifiers for the same NOC: code, short name, long name and URL slug."),
        ],
        "notes": [
            "224 rows: 206 P (participating), 15 H (historical), 3 NP (not participating). Not every row appears in Paris 2024 fact tables.",
            "Display names are not unique: `country` repeats for COR/KOR and `country_long` repeats for EOR/ROT. Join on `code` only.",
        ],
    },

    "events.csv": {
        "description": (
            "Event dictionary. Each row is one (sport/discipline, event) pair, so the same "
            "generic event label (e.g. 'Men', 'Men's Team') can appear under several sports. "
            "The primary key is the composite (`sport_code`, `event`). The table also carries "
            "a repeated sport lookup (45 sports) on every row; there is no `event_code` and no "
            "separate sport table in this dataset."
        ),
        "pk": ["sport_code", "event"],
        "attrs": {
            "event": A("string", "Event name within a sport/discipline (e.g. \"Men's Individual\", \"Mixed Team\"). Not globally unique; it is unique only together with `sport_code`/`sport`. Composite primary-key component.", complex=True),
            "tag": A("string", "URL slug for the sport/discipline (e.g. 'archery'). Repeated for every event of that sport; 1:1 with `sport` and `sport_code`. Lookup key.", format="slug"),
            "sport": A("string", "Sport/discipline display name (e.g. 'Archery'). Repeated for every event of that sport; 1:1 with `sport_code` and `tag`. Lookup key.", format="enum-like"),
            "sport_code": A("string", "3-letter sport/discipline code (e.g. 'ARC'). Repeated for every event of that sport; composite primary-key component and lookup key.", format="code"),
            "sport_url": A("string", "Official Olympics.com URL for the sport/discipline; repeated for every event of that sport.", format="uri"),
        },
        "groups": [
            (["tag", "sport", "sport_code", "sport_url"], "Four representations/lookup attributes of the same sport: slug, display name, code and official URL."),
        ],
        "notes": [
            "329 rows = 329 unique (`sport_code`, `event`) pairs, but only 288 unique `event` labels and 45 sports. Filtering `event` alone is ambiguous across sports.",
            "There is no `event_code` column here. Result files have `event_code`, but it has no dictionary in this dataset; join results via (`discipline_code`, `event_name`) -> (`sport_code`, `event`).",
            "One event label used in athletes.csv, 'Relay Only Athlete', is a placeholder and is not present here.",
        ],
    },

    "venues.csv": {
        "description": (
            "Canonical venue directory (35 Paris 2024 venues). One row per venue, with the "
            "sports hosted, operating dates, slug and official URL. Schedules and results use "
            "40 venue labels (including sub-venues and naming variants); only 23 of those 40 "
            "labels match this table exactly."
        ),
        "pk": ["venue"],
        "attrs": {
            "venue": A("string", "Canonical venue name (e.g. 'Aquatics Centre'). Primary key. Matches 23 of the 40 distinct `venue` labels used in schedules.csv; result files also use labels not present here (see schedules/result notes)."),
            "sports": A("array", "String-encoded Python list of sport/discipline names hosted at the venue. Element-wise this is a soft FK to events.sport: 43 of 45 distinct labels match; 'Cycling Track ' (trailing space, Saint-Quentin-en-Yvelines Velodrome) and 'Trampoline' (Bercy Arena; canonical name is 'Trampoline Gymnastics') are non-canonical.", complex=True, csv_storage="Python-list literal (single quotes) in a CSV cell, e.g. ['Artistic Swimming', 'Diving', 'Water Polo']", items={"type": "string"}),
            "date_start": A("string", "Venue operating start timestamp in UTC (ISO 8601, `Z` suffix). Nullable (1 row).", format="iso-datetime"),
            "date_end": A("string", "Venue operating end timestamp in UTC (ISO 8601, `Z` suffix). Nullable (1 row).", format="iso-datetime"),
            "tag": A("string", "URL slug for the venue (e.g. 'aquatics-centre'). Unique in this table; 1:1 with `venue`.", format="slug"),
            "url": A("string", "Official Olympics.com URL for the venue. Unique in this table; 1:1 with `venue`.", format="uri"),
        },
        "groups": [
            (["venue", "tag", "url"], "Three identifiers for the same venue: canonical name, URL slug and official URL."),
        ],
        "notes": [
            "1 row has null `date_start` and `date_end`.",
            "`sports` contains two non-canonical sport labels ('Cycling Track ', 'Trampoline'); normalize before joining to events.sport.",
            "12 of these 35 canonical venues do not occur in schedules.csv; 17 of the 40 distinct labels in schedules.csv are absent here (sub-venues such as 'La Concorde 1'-'4', 'South Paris Arena 1/4/6', 'Roland-Garros Stadium', etc.).",
        ],
    },

    "athletes.csv": {
        "description": (
            "Athlete master file: one row per athlete (code is the primary key) with "
            "delegation, nationality, physical profile, sport/event assignments, birth data "
            "and free-text biography fields. Text fields are biographical profiles, not "
            "normalized dimensions."
        ),
        "pk": ["code"],
        "attrs": {
            "code": A("integer", "Athlete identifier assigned by the source (integer). Primary key; referenced by results.participant_code (Person rows), medallists.code_athlete, medallists.code_athlete, medals.code (individual events) and teams.athletes_codes.", format="integer-id"),
            "current": A("boolean", "Whether the athlete is a current Paris 2024 athlete in the source snapshot (True = 11,110; False = 3 rows, which also hold malformed list literals)."),
            "name": A("string", "Full display name, usually 'SURNAME Given' (e.g. 'ALEKSANYAN Artur'). Display variant, not unique."),
            "name_short": A("string", "Short display name, usually 'SURNAME I' (e.g. 'ALEKSANYAN A'). Nullable (3 rows)."),
            "name_tv": A("string", "TV-style name, usually 'Given SURNAME' (e.g. 'Artur ALEKSANYAN'). Nullable (3 rows)."),
            "gender": A("string", "Gender label, spelled out: 'Male' or 'Female'.", format="enum"),
            "function": A("string", "Role in the delegation: 'Athlete' or 'Alternate Athlete'.", format="enum"),
            "country_code": A("string", "NOC/delegation code of the athlete. FK -> nocs.csv.code (all 206 distinct values matched).", format="code"),
            "country": A("string", "Short delegation/country display name corresponding to `country_code`."),
            "country_long": A("string", "Long delegation/country display name corresponding to `country_code`; may differ from `country` (e.g. China -> People's Republic of China)."),
            "nationality": A("string", "Short nationality display name. May differ from delegation country (`country`). Nullable (3 rows)."),
            "nationality_long": A("string", "Long nationality display name. Nullable (3 rows)."),
            "nationality_code": A("string", "NOC code of nationality; FK -> nocs.csv.code (all 197 distinct non-null values matched). Nullable (3 rows)."),
            "height": A("number", "Height in centimetres. 0.0 is used as a MISSING sentinel (6,032 zeros); real positive values range 140-222 cm. Treat 0 as null before analysis. Nullable (3 rows).", unit="cm", complex=True),
            "weight": A("number", "Weight in kilograms. 0.0 is used as a MISSING sentinel (10,792 zeros; only 316 positive values, 51-113 kg). Treat 0 as null before analysis. Nullable (5 rows).", unit="kg", complex=True),
            "disciplines": A("array", "String-encoded Python list of sport/discipline names for the athlete (e.g. ['Wrestling']). Element-wise FK -> events.sport (all 45 distinct values matched after tolerant parsing). Three non-current rows contain malformed bracket-only strings without quotes.", complex=True, csv_storage="Python-list literal (single quotes) in a CSV cell; 3 rows are malformed bracket text such as [Athletics].", items={"type": "string"}),
            "events": A("array", "String-encoded Python list of event names entered by the athlete (e.g. [\"Men's Greco-Roman 97kg\"]). Soft reference only: `events.event` is not unique without a sport, 3 rows are malformed bracket text, and the placeholder 'Relay Only Athlete' is not in events.csv.", complex=True, csv_storage="Python-list literal (single or double quotes) in a CSV cell; 3 rows are malformed bracket text.", items={"type": "string"}),
            "birth_date": A("string", "Date of birth (YYYY-MM-DD).", format="iso-date", complex=True),
            "birth_place": A("string", "City/place of birth as free text; not normalized. Nullable (2,386 rows)."),
            "birth_country": A("string", "Country of birth as a display name, not a code; spelling variants do not reliably match nocs.csv. Nullable (1,638 rows)."),
            "residence_place": A("string", "City/place of residence as free text. Nullable (4,309 rows)."),
            "residence_country": A("string", "Country of residence as a display name, not a code; spelling variants do not reliably match nocs.csv. Nullable (2,825 rows)."),
            "nickname": A("string", "Free-text nickname or anecdote. Nullable (8,147 rows).", format="free-text"),
            "hobbies": A("string", "Free-text hobbies. Nullable (6,906 rows).", format="free-text"),
            "occupation": A("string", "Free-text occupation(s). Nullable (1,529 rows).", format="free-text"),
            "education": A("string", "Free-text education profile. Nullable (5,575 rows).", format="free-text"),
            "family": A("string", "Free-text family information. Nullable (5,552 rows).", format="free-text"),
            "lang": A("string", "Languages spoken, free text. Nullable (508 rows).", format="free-text"),
            "coach": A("string", "Free-text coach name(s)/notes (not a FK to coaches.csv). Nullable (2,891 rows).", format="free-text"),
            "reason": A("string", "Free-text reason for taking up the sport. Nullable (5,267 rows).", format="free-text"),
            "hero": A("string", "Free-text sporting hero. Nullable (7,798 rows).", format="free-text"),
            "influence": A("string", "Free-text influences. Nullable (8,958 rows).", format="free-text"),
            "philosophy": A("string", "Free-text sporting philosophy/quote. Nullable (8,330 rows).", format="free-text"),
            "sporting_relatives": A("string", "Free-text sporting relatives. Nullable (8,595 rows).", format="free-text"),
            "ritual": A("string", "Free-text pre-competition rituals. Nullable (10,256 rows).", format="free-text"),
            "other_sports": A("string", "Free-text other sports practised. Nullable (10,053 rows).", format="free-text"),
        },
        "groups": [
            (["name", "name_short", "name_tv"], "Three display variants of the same athlete's name: full name, short name and TV-style name."),
            (["country_code", "country", "country_long"], "Three representations of the athlete's delegation country: NOC code, short name and long name."),
            (["nationality_code", "nationality", "nationality_long"], "Three representations of nationality: NOC code, short name and long name. Nationality may differ from delegation country."),
        ],
        "notes": [
            "Primary key is numeric `code`; 10 display names are duplicated across distinct athlete codes.",
            "`height` and `weight` use 0.0 for missing values. Do not average or plot raw zeros as real measurements.",
            "`disciplines` and `events` are Python-list literals stored as strings, not JSON. Parse with a tolerant parser; 3 rows (all `current=False`) are malformed bracket text.",
            "`events` is not declared as a FK: events.event is ambiguous without sport, and 'Relay Only Athlete' has no match in events.csv.",
            "`birth_country` / `residence_country` are country names with non-canonical variants (e.g. 'Centr Afric Re', 'Curaçao'); use `country_code` / `nationality_code` for joins.",
            "`coach` is free text, not a reference to coaches.csv.",
        ],
    },

    "coaches.csv": {
        "description": (
            "Coach master file: one row per coach (code is the primary key) with delegation, "
            "role, sport assignment and optional event category. Disciplines are stored as a "
            "single scalar sport name, despite the plural column name."
        ),
        "pk": ["code"],
        "attrs": {
            "code": A("integer", "Coach identifier assigned by the source. Primary key", format="integer-id"),
            "current": A("boolean", "Current coach flag; all 974 rows are True in this snapshot."),
            "name": A("string", "Coach full display name (e.g. 'PEDRERO Ofelia')."),
            "gender": A("string", "Coach gender label: 'Female' or 'Male'.", format="enum"),
            "function": A("string", "Coaching role: 'Coach', 'Assistant Coach', 'Head Coach', 'Goalkeeper Coach', '2nd Assistant Coach'.", format="enum"),
            "category": A("string", "Source category flag; constant 'C' for all rows.", format="enum"),
            "country_code": A("string", "NOC/delegation code of the coach. FK -> nocs.csv.code (all 98 distinct values matched).", format="code"),
            "country": A("string", "Short country display name corresponding to `country_code`."),
            "country_long": A("string", "Long country display name corresponding to `country_code`."),
            "disciplines": A("string", "Sport/discipline name (single scalar string, not a list, despite the plural name; e.g. 'Artistic Swimming'). FK -> events.sport (all 12 distinct values matched).", format="enum-like"),
            "events": A("string", "Event category/gender context of the coach assignment: 'Men', 'Women', 'Team' or 'Duet', not an event name. Nullable (556 rows); not a FK to events.csv.", format="enum"),
            "birth_date": A("string", "Date of birth (YYYY-MM-DD). Nullable (38 rows).", format="iso-date"),
        },
        "groups": [
            (["country_code", "country", "country_long"], "Three representations of the coach's delegation country: NOC code, short name and long name."),
        ],
        "notes": [
            "`disciplines` is a scalar sport name (12 distinct sports), not a list. `events` holds categories such as Men/Women/Team/Duet, not event names.",
            "Coach codes are their own identifier namespace (not athlete codes). teams.coaches_codes points here only partially.",
        ],
    },

    "technical_officials.csv": {
        "description": (
            "Technical officials (referees, judges, jury members, delegates, etc.). One row "
            "per official. Organisation can be a national NOC or an international federation "
            "(e.g. FIG, FIBA, World Athletics), so the organisation code is only a partial FK to nocs.csv."
        ),
        "pk": ["code"],
        "attrs": {
            "code": A("integer", "Technical official identifier assigned by the source. Primary key (not an athlete code).", format="integer-id"),
            "current": A("boolean", "Current official flag; all 1,021 rows are True."),
            "name": A("string", "Official full display name."),
            "gender": A("string", "Official gender label: 'Female' or 'Male'.", format="enum"),
            "function": A("string", "Official role (19 distinct values), e.g. 'Referee', 'Judge', 'Umpire', 'Jury Member', 'Technical Official', 'Medical Delegate', 'Judge A'-'Judge I'.", format="enum"),
            "category": A("string", "Source category flag; constant 'J' for all rows.", format="enum"),
            "organisation_code": A("string", "Code of the official's organisation: usually an NOC code (93 of 107 distinct values match nocs.csv.code), or a sport federation code (e.g. FIG, FIBA, FIVB, IHF, IJF, ISA, PBU, UCI, WR, WS, WT, WSK, WAQU, UWW, WR). Partial/soft FK to nocs.csv.code.", format="code"),
            "organisation": A("string", "Organisation short name (country short name or federation abbreviation)."),
            "organisation_long": A("string", "Organisation long name (country long name or federation full name)."),
            "disciplines": A("array", "String-encoded Python list of sports the official works in (e.g. ['Judo']). Element-wise FK -> events.sport (all 25 distinct values matched).", complex=True, csv_storage="Python-list literal (single quotes) in a CSV cell, e.g. ['Artistic Gymnastics', 'Rhythmic Gymnastics', 'Trampoline Gymnastics']", items={"type": "string"}),
            "birth_date": A("string", "Date of birth (YYYY-MM-DD). Almost always missing: nullable, only 19 non-null rows.", format="iso-date"),
        },
        "groups": [
            (["organisation_code", "organisation", "organisation_long"], "Three representations of the same organisation (NOC or federation): code, short name and long name."),
        ],
        "notes": [
            "14 of the 107 distinct `organisation_code` values are international federation codes rather than NOCs, so FK integrity to nocs.csv.code is 93/107 (86.9%).",
            "`birth_date` is null for 1,002 of 1,021 rows.",
        ],
    },

    "teams.csv": {
        "description": (
            "Teams and pairs that competed in team/couple events (1,698 rows, code PK). "
            "Stores the team label, gender category, delegation, sport and event, plus "
            "Python-list strings of athlete/coach names and codes. Athlete/coach code lists "
            "are only partially resolvable against athletes.csv / coaches.csv."
        ),
        "pk": ["code"],
        "attrs": {
            "code": A("string", "Team identifier; alphanumeric source code such as 'ARCMTEAM3---CHN01' or 'T000180168080'. Primary key. Referenced by results.participant_code (Team rows), medallists.code_team and medals.code (team events).", format="code"),
            "current": A("boolean", "Current team flag: 1,342 True, 356 False."),
            "team": A("string", "Team display label. Usually the country/team name, but for pairs can be athlete surnames (e.g. 'COWLEY R / MONTAG J'). Not unique."),
            "team_gender": A("string", "Team gender/category code: W (women), M (men), X (mixed), O (open).", format="enum"),
            "country_code": A("string", "NOC/delegation code. FK -> nocs.csv.code (all 104 distinct values matched).", format="code"),
            "country": A("string", "Short country display name for the delegation."),
            "country_long": A("string", "Long country display name for the delegation (e.g. China -> People's Republic of China)."),
            "discipline": A("string", "Sport/discipline display name (e.g. 'Swimming'). FK -> events.sport (all 28 distinct values matched).", format="enum-like"),
            "disciplines_code": A("string", "Sport/discipline code (singular concept despite plural column name; e.g. 'SWM'). FK -> events.sport_code and composite part of FK to events.(sport_code,event).", format="code"),
            "events": A("string", "Event name as a scalar string (e.g. \"Men's Team\"); nullable (321 rows). Composite FK (disciplines_code, events) -> events.(sport_code, event) is complete for all non-null rows. Some values are generic labels (Men, Women) rather than full event names.", complex=True),
            "athletes": A("array", "String-encoded Python list of athlete names as they appear in the team roster. Display only; not a FK. Nullable where the list is missing (3 rows).", complex=True, csv_storage="Python-list literal (single quotes) in a CSV cell, e.g. ['KAO Wenchao', 'LI Zhongyuan', 'WANG Yan']", items={"type": "string"}),
            "coaches": A("array", "String-encoded Python list of coach names; null for 1,452 rows. Display only; not a FK.", complex=True, csv_storage="Python-list literal (single quotes) in a CSV cell", items={"type": "string"}),
            "athletes_codes": A("array", "String-encoded Python list of athlete codes (e.g. ['1913366', '1913367', '1913369']). Element-wise partial FK -> athletes.csv.code: only 6,055 of 6,534 distinct codes (92.7%) resolve; 479 codes are absent from athletes.csv. Nullable (3 rows).", complex=True, csv_storage="Python-list literal (single quotes) in a CSV cell", items={"type": "string"}),
            "num_athletes": A("integer", "Count of athletes in the roster; consistent with list length where present. Nullable (3 rows)."),
            "coaches_codes": A("array", "String-encoded Python list of coach codes. Element-wise partial FK -> coaches.csv.code: only 497 of 1,002 distinct codes (49.6%) resolve; 505 codes are absent from coaches.csv. Nullable (1,452 rows).", complex=True, csv_storage="Python-list literal (single quotes) in a CSV cell", items={"type": "string"}),
            "num_coaches": A("integer", "Count of coaches in the roster. Nullable (1,452 rows)."),
        },
        "groups": [
            (["country_code", "country", "country_long"], "Three representations of the team's delegation country: NOC code, short name and long name."),
            (["discipline", "disciplines_code"], "Sport/discipline name and its code for the same sport."),
            (["athletes", "athletes_codes"], "Roster athlete names and their corresponding athlete codes (positionally aligned lists)."),
            (["coaches", "coaches_codes"], "Roster coach names and their corresponding coach codes (positionally aligned lists)."),
        ],
        "notes": [
            "Team roster code lists are incomplete against the person master tables: athletes_codes 6,055/6,534 distinct matched (479 missing); coaches_codes 497/1,002 distinct matched (505 missing). Treat these as soft FKs and LEFT JOIN.",
            "`team` is a label, not always a country: pairs use 'SURNAME A / SURNAME B'.",
            "356 teams have current=False; 321 teams have null events.",
            "`events` is scalar text, while `athletes`/`coaches`/`athletes_codes`/`coaches_codes` are Python-list literals.",
        ],
    },
}

# src/tabs/photos.py
"""Best-effort athlete photo via Wikidata (property P18). Never raises. URL cached in data/photo_cache.json."""
import json
from pathlib import Path
from urllib.parse import quote

import requests

CACHE = Path(__file__).resolve().parents[2] / "data" / "photo_cache.json"
API = "https://www.wikidata.org/w/api.php"
HEADERS = {"User-Agent": "ParisOlympicsGradioStudentProject/1.0 (university course project)"}  # Wikimedia requires a UA
_cache = json.loads(CACHE.read_text("utf-8")) if CACHE.exists() else {}


def _search_name(raw: str) -> str:
    """'ALEKSANYAN Artur' -> 'Artur Aleksanyan' (Wikidata labels are 'Given Surname')."""
    toks = str(raw).split()
    sur = [t for t in toks if t.isupper()]
    giv = [t for t in toks if not t.isupper()]
    return " ".join(giv + [t.capitalize() for t in sur]) if sur and giv else str(raw)


def _lookup(name, country, sports):
    try:
        r = requests.get(API, params={"action": "wbsearchentities", "search": _search_name(name), "language": "en",
                                      "format": "json", "type": "item", "limit": 5}, headers=HEADERS, timeout=5)
        r.raise_for_status()
        cands = r.json().get("search", [])
        if not cands:
            return None
        e = requests.get(API, params={"action": "wbgetentities", "ids": "|".join(c["id"] for c in cands),
                                      "format": "json", "props": "claims|descriptions"}, headers=HEADERS, timeout=5)
        e.raise_for_status()
        ents, scored = e.json().get("entities", {}), []
        hints = [country.lower()] + [s.lower() for s in sports]
        for c in cands:
            claims = ents.get(c["id"], {}).get("claims", {})
            if "P18" not in claims:
                continue
            desc = (ents[c["id"]].get("descriptions", {}).get("en", {}).get("value", "") or c.get("description", "")).lower()
            scored.append((sum(h in desc for h in hints if h), claims))
        if not scored:
            return None
        scored.sort(key=lambda t: t[0], reverse=True)
        if scored[0][0] == 0 and len(cands) > 1:        # no hint matched and name is ambiguous -> avoid a WRONG photo
            return None
        fn = scored[0][1]["P18"][0]["mainsnak"]["datavalue"]["value"]
        return f"https://commons.wikimedia.org/wiki/Special:FilePath/{quote(fn)}?width=300"
    except (requests.RequestException, KeyError, ValueError, IndexError):
        return None


def get_photo_url(code, name, country, sports):
    key = str(code)
    if key not in _cache:
        _cache[key] = _lookup(name, country, sports)
        try:
            CACHE.write_text(json.dumps(_cache, ensure_ascii=False), "utf-8")
        except OSError:
            pass
    return _cache[key]

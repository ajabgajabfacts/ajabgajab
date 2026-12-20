"""films.py — which long-form film the Shorts point to (stdlib only: make.py and tidy.py both use it)."""
import datetime as dt
import json
from pathlib import Path

# Shorts -> film funnel (2026-12-21). Long-form watch hours are what YPP needs (Ajab had 37 h in a year), and small
# Tamil channels got 230k-660k views on 10-24 min Ayyappa films this season. So every Short in a language with a film
# from the last FILM_DAYS links it at the top of its description and in its first comment (no extra quota). Only
# films from FILM_FROM on: the earlier long-forms were generic collections. tidy.py also comments the link once on
# the top Shorts of the season.
FILM_FROM = "2026-12-21"
FILM_DAYS = 60
FILM_CALL = {"ta": "முழு கதை, ஒரே வீடியோவில்", "te": "పూర్తి కథ, ఒకే వీడియోలో"}


def latest_film(lang, day=None):
    try:
        led = json.loads((Path(__file__).resolve().parent / "longform_ledger.json").read_text(encoding="utf-8"))
    except Exception:
        return None
    since = str((day or dt.date.today()) - dt.timedelta(days=FILM_DAYS))
    films = [r for r in led if r.get("lang") == lang and r.get("video_id") and r.get("title")
             and r.get("date", "") >= max(FILM_FROM, since)]
    return films[-1] if films else None

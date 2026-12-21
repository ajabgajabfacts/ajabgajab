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
# A Short whose story the film does not tell still links the newest film, but as "watch this too": a Sabarimala link
# under "the full story" on an Andal Short reads as a broken promise (2026-12-21, two films in one week).
FILM_ALSO = {"ta": "இதையும் பாருங்க", "te": "ఇది కూడా చూడండి"}
# Film collection -> the Shorts it is the full story for: festival events whose pools are all about the film's
# subject, or named keys where the event is broader than the film (Margazhi also tells Shiva temples and kolams).
# The film's own chapter keys always count. Moved here from tidy.py (PROMO_EVENTS) so make.py uses it too.
FILM_EVENTS = {"sabarimala": ("Ayyappa Mandala season", "Devotee miracles", "Mandala Pooja", "Makaravilakku",
                              "Thiruvabharanam procession", "Sabarimala season opens"),
               "murugan": ("Thai month: Murugan", "Thaipusam"), "nataraja": ("Arudra Darshan",)}
FILM_KEYS = {"margazhi": {"andal", "andal_garland", "andal_parrot", "andal_cloud_messenger", "andal_ramanuja_pots",
                          "andal_bride_srirangam", "tirumala_tiruppavai", "tiruppavai_thailand", "srivilliputhur_tower",
                          "periyalvar_pallandu", "araiyar_sevai"}}


def recent_films(lang, day=None):
    """This language's films from FILM_FROM and the last FILM_DAYS, oldest first."""
    try:
        led = json.loads((Path(__file__).resolve().parent / "longform_ledger.json").read_text(encoding="utf-8"))
    except Exception:
        return []
    day = day or dt.date.today()
    since = str(day - dt.timedelta(days=FILM_DAYS))
    return [r for r in led if r.get("lang") == lang and r.get("video_id") and r.get("title")
            and max(FILM_FROM, since) <= r.get("date", "") <= str(day)]


def latest_film(lang, day=None):
    films = recent_films(lang, day)
    return films[-1] if films else None


def topic_keys(film, lang):
    """The bank keys of the Shorts this film is the full story for."""
    keys = set(film.get("keys") or []) | FILM_KEYS.get(film.get("collection"), set())
    events = FILM_EVENTS.get(film.get("collection"), ())
    if events:
        try:
            import festivals
            keys |= {k for name, *_rest, langs in festivals.EVENTS if name in events for k in langs.get(lang, [])}
        except Exception as e:
            print(f"[films] festivals unreadable: {str(e)[:80]}")
    return keys


def film_for(lang, key, day=None):
    """(film, same_story) for a Short: the newest recent film that tells this story, else the newest film with
    same_story False, else (None, False)."""
    films = recent_films(lang, day)
    for f in reversed(films):
        if key in topic_keys(f, lang):
            return f, True
    return (films[-1], False) if films else (None, False)

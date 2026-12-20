"""tidy.py — retire Ajab's off-brand, low-view uploads (owner 2026-12-21: "remove low view shorts as well").

Ajab became a Tamil channel on 2026-12-20 (festivals.TAMIL_ONLY). Of its 209 public uploads, 57 were Tamil and 152
were in nine other languages, most with a few dozen views. A Tamil viewer who opens the channel page after a hit
saw Telugu, Kannada, Hindi and Gujarati titles, and a YPP reviewer would see a ten-language channel. So the non-Tamil
uploads under 1,000 lifetime views go PRIVATE. Private, not deleted: deletion is permanent, and private is one call
back (--restore). Kept public:
  - every Tamil upload, the weak ones too, because a season story can come back next season;
  - the 15 non-Tamil uploads at 1,000+ views (Mysore Palace 89k, the Dasara elephant 28k, ...), which still
    bring views.
The 137 targets were fixed on 2026-12-21 from a full audit (tidy_targets.json), so the rule can never drift onto
new videos. A target that has since passed keep_views is skipped.

Quota: videos.update costs 50 units. The Ajab project's 10,000 a day also carries 4-5 Shorts (1,600 upload + 400
captions + 50 playlist each). So this runs at the END of the Pacific quota day (tidy.yml, 07:20 UTC = 23:20 PST).
It counts what the day has already spent from the ledgers, reserves room for every slot still due before the reset,
and spends only what is left, at most MAX_PER_DAY. It stands down on the season's peak days and on film days. A
quotaExceeded error stops it and changes nothing else.

Each change is logged with the video's previous status in tidy_done.json.

    python katha/tidy.py --dry-run     # what today's run would do
    python katha/tidy.py               # tidy.yml
    python katha/tidy.py --restore     # make every video this changed public again
"""
import argparse, datetime as dt, json, os, sys
from pathlib import Path
from zoneinfo import ZoneInfo

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
TARGETS = HERE / "tidy_targets.json"
DONE = HERE / "tidy_done.json"
LEDGER = HERE / "ledger.json"
LONG_LEDGER = HERE / "longform_ledger.json"
PACIFIC = ZoneInfo("America/Los_Angeles")
UTC = dt.timezone.utc

MAX_PER_DAY = 25
DAILY_QUOTA = 10_000
PER_SHORT = 2_150          # upload 1,600 + captions 400 + playlists 50-100 + first comment 50
PER_LONG = 2_150
MARGIN = 600               # breakout and insights reads, a comment reply, rounding
SLOT_UTC = {0: (2, 35), 1: (6, 35), 2: (12, 35), 6: (13, 35), 3: (15, 5)}


def _load(p, default):
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else default


def _yt():
    from google.oauth2.credentials import Credentials
    from google.auth.transport.requests import Request
    from googleapiclient.discovery import build
    raw = os.environ.get("CHANNEL_CONFIG") or (HERE.parent / "CHANNEL_Ajab_Gajab_Facts_CONFIG.json").read_text()
    c = json.loads(raw)["credentials"]
    creds = Credentials.from_authorized_user_info(c)
    if not creds.valid:
        creds.refresh(Request())
    return build("youtube", "v3", credentials=creds, cache_discovery=False)


def _when(r):
    try:
        h, m = map(int, (r.get("utc") or "").split(":"))
        return dt.datetime.combine(dt.date.fromisoformat(r["date"]), dt.time(h, m), UTC)
    except Exception:
        return None


def budget(now=None):
    """(units this run may spend, explanation) for the Pacific quota day that contains `now`."""
    import festivals, longplan
    now = now or dt.datetime.now(UTC)
    pday = now.astimezone(PACIFIC).date()
    if pday in festivals.PEAK_DAYS or str(pday) in dict(longplan.EXTRA):
        return 0, f"Pacific day {pday} is a peak or film day: standing down"
    start = dt.datetime.combine(pday, dt.time(0, 0), PACIFIC).astimezone(UTC)
    end = start + dt.timedelta(days=1)
    import due
    led = [r for r in _load(LEDGER, []) if r.get("status") == "posted" and r.get("lang") != "en"]
    used, _n = due.quota_used(now, led, [r.get("date") for r in _load(LONG_LEDGER, [])])   # same count as the guard
    # Slots still due inside this quota day: their scheduled time is before the reset and they have not posted.
    # GitHub runs our crons up to ~6 h late, so any unposted slot from the previous 24 h is reserved too.
    posted = {(r.get("date"), r.get("slot")) for r in led}
    due_slots = []
    for d in (start.date() - dt.timedelta(days=1), start.date(), start.date() + dt.timedelta(days=1)):
        for slot, (h, m) in SLOT_UTC.items():
            when = dt.datetime.combine(d, dt.time(h, m), UTC)
            if slot == 6 and d not in festivals.PEAK_DAYS:
                continue
            if when < end and when > start - dt.timedelta(hours=24) and (str(d), slot) not in posted:
                due_slots.append((str(d), slot))
    left = DAILY_QUOTA - used - PER_SHORT * len(due_slots) - MARGIN
    why = (f"Pacific day {pday}: spent ~{used} on {_n} upload(s), {len(due_slots)} slot(s) still due "
           f"{due_slots}, margin {MARGIN} -> {max(0, left)} units free")
    return max(0, left), why


PROMO_N = 10                 # top season Shorts that get one comment linking the new film
# Film collection -> the seasons whose Shorts' viewers it is for. A Murugan film's link on an Ayyappa Short would read
# as that Short's "full story" (2026-12-21).
PROMO_EVENTS = {"sabarimala": ("Ayyappa Mandala season", "Devotee miracles", "Mandala Pooja", "Makaravilakku"),
                "murugan": ("Thai month: Murugan", "Thaipusam")}


def promo(yt, units, done, dry=False):
    """Once per new Tamil film (films.FILM_FROM on): one comment linking it on the season's PROMO_N most-viewed public
    Tamil Shorts, the viewers most likely to watch a long-form on the same story. 50 units a comment, from the same
    spare quota as the cleanup, first. Returns the units left."""
    import festivals, films
    film = films.latest_film("ta")
    if not film:
        return units
    done_ids = done.setdefault("promo", {}).setdefault(film["video_id"], [])
    if len(done_ids) >= PROMO_N:
        return units
    events = PROMO_EVENTS.get(film.get("collection"), ())
    season = {k for name, *_rest, langs in festivals.EVENTS if name in events for k in langs.get("ta", [])}
    season |= set(film.get("keys") or [])
    # A Short from the film's day on already links it in its description and first comment (make.py).
    led = [r for r in _load(LEDGER, []) if r.get("lang") == "ta" and r.get("video_id") and r.get("key") in season
           and r.get("date", "") < film.get("date", "")]
    ids = [r["video_id"] for r in led]
    views = {}
    for i in range(0, len(ids), 50):
        for it in yt.videos().list(part="statistics,status", id=",".join(ids[i:i + 50])).execute().get("items", []):
            if it["status"]["privacyStatus"] == "public":
                views[it["id"]] = int(it["statistics"].get("viewCount", 0))
        units -= 1
    top = [v for v in sorted(views, key=lambda v: -views[v]) if v not in done_ids][:PROMO_N - len(done_ids)]
    text = f"🎬 {films.FILM_CALL['ta']}: {film['title']}\n▶ https://youtu.be/{film['video_id']}"
    for v in top:
        if units < 52:
            break
        if dry:
            print(f"   would comment the film link on {v} ({views[v]} views)"); units -= 50; continue
        try:
            yt.commentThreads().insert(part="snippet", body={"snippet": {"videoId": v, "topLevelComment": {
                "snippet": {"textOriginal": text}}}}).execute()
        except Exception as e:
            print(f"[promo] {v}: {str(e)[:140]}")
            if "quota" in str(e).lower():
                return 0
            continue
        done_ids.append(v); units -= 50
        print(f"   film link commented on {v} ({views[v]} views)")
    return units


def run(dry=False):
    targets = _load(TARGETS, {}).get("videos", [])
    keep = _load(TARGETS, {}).get("keep_views", 1000)
    done = _load(DONE, {"changed": [], "skipped": []})
    seen = {x["id"] for x in done["changed"]} | {x["id"] for x in done["skipped"]}
    pending = [t for t in targets if t["id"] not in seen]
    units, why = budget()
    import films
    if units > 60 and films.latest_film("ta"):
        units = promo(_yt(), units, done, dry=dry)
        if not dry:
            DONE.write_text(json.dumps(done, ensure_ascii=False, indent=0), encoding="utf-8")
    if not pending:
        print(f"[tidy] all {len(targets)} targets handled; delete the tidy.yml cron when the film promos are done too")
        return
    n = min(MAX_PER_DAY, (units - 2) // 50, len(pending))
    print(f"[tidy] {len(pending)} of {len(targets)} still to do. {why}. This run: {max(0, n)}")
    if n <= 0 or dry:
        for t in pending[:max(0, n)]:
            print(f"   would make private {t['id']} {t['lang']} {t['views']}v {t['title'][:50]}")
        return
    from googleapiclient.errors import HttpError
    yt = _yt()
    batch = pending[:n]
    live = {it["id"]: it for it in yt.videos().list(part="status,statistics", id=",".join(t["id"] for t in batch)
                                                   ).execute().get("items", [])}
    now = dt.datetime.now(UTC).strftime("%Y-%m-%d %H:%M")
    changed = 0
    for t in batch:
        it = live.get(t["id"])
        if not it or it["status"]["privacyStatus"] != "public":
            done["skipped"].append(dict(id=t["id"], why="gone or not public", at=now)); continue
        views = int(it.get("statistics", {}).get("viewCount", 0))
        if views >= keep:
            done["skipped"].append(dict(id=t["id"], why=f"now {views} views", at=now)); continue
        status = dict(it["status"])
        body = {"id": t["id"], "status": dict(status, privacyStatus="private")}
        body["status"].pop("publishAt", None)
        try:
            yt.videos().update(part="status", body=body).execute()   # status is sent back whole: nothing else resets
        except HttpError as e:
            if "quota" in str(e).lower():
                print("[tidy] quota reached; stopping"); break
            print(f"[tidy] {t['id']}: {str(e)[:160]}"); continue
        done["changed"].append(dict(id=t["id"], lang=t["lang"], views=views, title=t["title"], prior=status, at=now))
        changed += 1
        print(f"   private: {t['id']} {t['lang']} {views}v {t['title'][:50]}")
    DONE.write_text(json.dumps(done, ensure_ascii=False, indent=0), encoding="utf-8")
    print(f"[tidy] made {changed} private; {len(pending) - len(batch)} left after today")


def restore():
    done = _load(DONE, {"changed": []})
    yt = _yt()
    for x in done["changed"]:
        body = {"id": x["id"], "status": dict(x["prior"])}
        body["status"].pop("publishAt", None)
        yt.videos().update(part="status", body=body).execute()
        print(f"   restored {x['id']} -> {x['prior'].get('privacyStatus')}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--restore", action="store_true")
    a = ap.parse_args()
    restore() if a.restore else run(dry=a.dry_run)

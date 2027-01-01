"""Which Shorts slot is due right now? Stdlib only, so the workflow can ask BEFORE
installing anything (the repo is private: Actions minutes are a budget).

    python katha/due.py      -> prints a slot number (0-3), or "none"

GitHub delays and drops scheduled runs (Quizora's notes: hours late; this repo's
06:35 slot on its first day never fired at all). So every trigger posts the
EARLIEST slot whose time has passed today and that is not in the ledger yet.
The slot crons and a 2-hourly backup cron therefore all converge on the same
plan, and a dropped trigger is made up at the next one.
"""
import datetime as dt, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

SLOT_UTC = {0: (2, 35), 1: (6, 35), 2: (12, 35), 3: (15, 5)}   # keep in sync with katha.yml
# Was 20 (01:30 IST, "dead hours"). Raised to 24 = no cutoff within the UTC day (05:29 IST at the latest),
# 2026-12-12, owner "do all": GitHub delivers these crons 4-11 h late and the cron-job.org jobs did not exist until 2026-12-23,
# so the 20:00 cutoff was what lost the evening Shorts. On 12-09 the runs at 21:34 and 21:45 UTC both found
# "none" and slots 2 and 3 never posted; Ajab made 22 of 28 slots in the week to 12-11. A Short posted in the
# small hours still reaches the feed in the morning; a Short never posted reaches no one.
LATEST_CATCHUP_H = 24


# YouTube quota guard (2026-12-21). Ajab's Cloud project has 10,000 units per Pacific day (the reset is 08:00 UTC in
# winter, 07:00 UTC in summer). A Short costs ~1,750 (upload 1,600 + playlist + first comment), 2,150 with its caption
# track, and make.captions_fit gives the track only to the first CAPTIONED_PER_DAY Shorts of the quota day. Before
# this, a slot that came due once the day's units were spent rendered in full and then failed at upload, at every
# trigger until the reset; and one late morning slot pushed the next quota day over too, so the morning slots posted
# 2-6 h late through December. Now a trigger with no room left stands down until the reset (stderr says so).
# CORRECTED 2027-01-01: an upload no longer costs 1,600. Since June 2026 YouTube counts uploads in their own bucket (100 a day)
# and the 10,000 units cover only the other calls (developers.google.com/youtube/v3/determine_quota_cost). Every failed run
# we have a log for was Gemini's quota, never YouTube's. So a Short costs its playlist entry + first comment, every Short can
# have its caption track, and the guard below now only trips if something goes badly wrong.
QUOTA = 10_000
PER_SHORT = 200                      # 100 for playlist + comment, 100 spare
PER_CAPTION = 400
PER_COVER = 60                       # our own cover picture (shortcover.py, 2026-12-23): 50 + a few status looks
PER_FILM = 750
CAPTIONED_PER_DAY = 8                # was 2 while an upload was thought to cost 1,600
MARGIN = 200                         # was 300 until the covers (4 x 60) were counted on their own


def quota_day(now):
    """(Pacific date, UTC start) of the YouTube quota day containing `now` (aware UTC datetime)."""
    from zoneinfo import ZoneInfo
    la = now.astimezone(ZoneInfo("America/Los_Angeles"))
    return la.date(), la.replace(hour=0, minute=0, second=0, microsecond=0).astimezone(dt.timezone.utc)


def shorts_in_quota_day(now, led):
    """Ajab Shorts (not WTR, which has its own project) uploaded in the quota day so far."""
    _, start = quota_day(now)
    n = 0
    for r in led:
        if r.get("status") != "posted" or r.get("lang") == "en" or not r.get("utc"):
            continue
        try:
            h, m = map(int, r["utc"].split(":"))
            t = dt.datetime.combine(dt.date.fromisoformat(r["date"]), dt.time(h, m), dt.timezone.utc)
        except Exception:
            continue
        n += start <= t <= now
    return n


def quota_used(now, led, film_dates=()):
    """(units used, Shorts uploaded) so far in the quota day containing `now`. A Short whose ledger entry predates the
    "captions" field (2026-12-21) counts as captioned."""
    pday, start = quota_day(now)
    used = n = 0
    for r in led:
        if r.get("status") != "posted" or r.get("lang") == "en" or not r.get("utc"):
            continue
        try:
            h, m = map(int, r["utc"].split(":"))
            t = dt.datetime.combine(dt.date.fromisoformat(r["date"]), dt.time(h, m), dt.timezone.utc)
        except Exception:
            continue
        if start <= t <= now:
            n += 1
            used += PER_SHORT + (PER_CAPTION if r.get("captions", True) else 0) + (PER_COVER if r.get("cover") else 0)
    used += PER_FILM * sum(1 for d in film_dates if d == str(pday))
    return used, n


def quota_room(now, led, film_dates=()):
    """(room for one more Short?, units used, Shorts so far) in the quota day containing `now`."""
    used, n = quota_used(now, led, film_dates)
    return QUOTA - MARGIN - used >= PER_SHORT, used, n


def due(now=None, ledger_path=Path(__file__).parent / "ledger.json"):
    now = now or dt.datetime.now(dt.timezone.utc)
    if now.hour >= LATEST_CATCHUP_H:
        return None
    today = str(now.date())
    led = json.loads(ledger_path.read_text(encoding="utf-8")) if ledger_path.exists() else []
    done = {r.get("slot") for r in led if r.get("date") == today and r.get("status") == "posted"}
    slots = dict(SLOT_UTC)
    # Festival days add an evening slot when a second festival language is waiting (festivals.py, stdlib only).
    import festivals
    before = {(r.get("key"), r.get("lang")) for r in led
              if r.get("status") in ("posted", "failed_check") and r.get("date", "") < today}
    if festivals.extra_slot_on(now.date(), before):
        slots[festivals.EXTRA_SLOT] = (13, 35)
    for slot, (h, m) in sorted(slots.items(), key=lambda x: x[1]):
        if (now.hour, now.minute) >= (h, m) and slot not in done:
            try:
                long_path = ledger_path.parent / "longform_ledger.json"
                films = [r.get("date") for r in json.loads(long_path.read_text(encoding="utf-8"))] if long_path.exists() else []
                ok, used, n = quota_room(now, led, films)
            except Exception as e:                   # never let the guard itself stop a post
                print(f"quota guard skipped: {e}", file=sys.stderr)
                return slot
            if not ok:
                print(f"slot {slot} is due but the YouTube quota day has ~{used} units used by {n} Shorts; "
                      f"waiting for the reset at midnight Pacific", file=sys.stderr)
                return None
            return slot
    return None


if __name__ == "__main__":
    s = due()
    print("none" if s is None else s)

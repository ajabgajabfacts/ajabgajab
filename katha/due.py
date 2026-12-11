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
# 2026-12-12, owner "do all": GitHub delivers these crons 4-11 h late and the cron-job.org jobs don't exist yet,
# so the 20:00 cutoff was what lost the evening Shorts. On 12-09 the runs at 21:34 and 21:45 UTC both found
# "none" and slots 2 and 3 never posted; Ajab made 22 of 28 slots in the week to 12-11. A Short posted in the
# small hours still reaches the feed in the morning; a Short never posted reaches no one.
LATEST_CATCHUP_H = 24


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
            return slot
    return None


if __name__ == "__main__":
    s = due()
    print("none" if s is None else s)

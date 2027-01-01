"""trends.py: stories picked because the audience is talking about them right now.

Owner 2026-11-14: "build the trend version for each channel ... post whats trending and are best bets". The
festival calendar (festivals.py) is fixed a month ahead and missed things like Kanda Sashti, the Tamil festival
that was No. 3 on Tamil Wikipedia on 11-13. The trend scout fills that gap. It is a daily Claude routine with web
search, run at about 00:20 UTC, that reads katha/trend_radar.json (radar.py) and researches each audience. It
then writes:
  - katha/bank_trend.json: one entry per pick, either a new story or an existing bank key told now
  - katha/prewritten/<lang>_<key>.json: the script, which Gemini checks when the push lands (prewrite.yml)

How it plugs in:
  - bank.py merges new trend stories into bank.S, so prewrite/backup/verify see them like any story.
  - make.pick: an active trend story for that language goes before festivals and everything else. Its script
    must be Gemini-verified first. If there is no script, Gemini writes one at post time with its usual check.
  - make.slot_lang: languages without a fixed slot that have an active trend story take the rotating slot 1,
    and slot 2 when no festival wants it. Kannada (slot 0), Telugu (slot 3) and English (WTR slots 4/5)
    pick their trend stories in their own slots.

Entry shape (new story):
  {"key": "tr_<slug>", "lang": "ta", "kind": "myth", "wiki": ["English Wikipedia title", ...],
   "art": ["Commons search", ...], "angle": "the one striking fact",
   "trend": {"why": "...", "signals": ["ta.wikipedia #3 Kanda Sashti Kavasam", ...], "until": "2026-11-16",
             "score": 9}, "added": "2026-11-14"}
Tamil (from 2026-12-31): the entry also needs "real": true (it is about a temple people can visit or a custom people keep
today) or "festival": "<the festival being kept that day>". Retold legends got a middle of 71 views against 255.
Tamil STOCK (2026-12-31): Tamil uses about four real-temple stories a day, so the scout also adds plain ones that are not
tied to a trend: the same entry with "stock": true, "real": true and no "trend". make.pick tells them after bank.REAL.
An existing bank story only needs key, lang (the language to tell it in), trend and added.

    python katha/trends.py status         # active picks, posted or not, and today's slot languages
    python katha/trends.py bank <lang>    # unposted bank stories in a language (to reuse one)
    python katha/trends.py validate       # shape check (the routine runs it before pushing)
    python katha/trends.py scorecard      # how past picks did vs everything else (the scout reads it daily)
"""
import datetime as dt, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FILE = HERE / "bank_trend.json"
FROM = dt.date(2026, 11, 14)
LANG_CODES = {"kn", "te", "ta", "hi", "ml", "mr", "bn", "gu", "or", "pa", "en"}
KINDS = {"myth", "saint", "history", "people", "sport", "folk", "wonder", "engineering", "nature", "food",
         "space", "science", "place", "mystery", "art"}
MAX_DAYS = 4                     # a trend window longer than this is a calendar entry, not a trend


def load():
    try:
        return json.loads(FILE.read_text(encoding="utf-8"))
    except Exception:
        return []


def active(day=None):
    day = str(day or dt.date.today())
    return [e for e in load() if e.get("added", "") <= day <= (e.get("trend") or {}).get("until", "")]


def keys_for(lang, day=None):
    """Active trend story keys for `lang`, best score first."""
    es = sorted((e for e in active(day) if e.get("lang") == lang), key=lambda e: -e["trend"].get("score", 0))
    return list(dict.fromkeys(e["key"] for e in es))


def allowed_ta(key, day=None):
    """The scout marked this Tamil pick as a real temple / living custom, or as today's festival (make.may_tell)."""
    return any(e["key"] == key and e.get("lang") == "ta" and (e.get("real") or e.get("festival")) for e in active(day))


def langs_for(day=None, done=frozenset()):
    """Languages with an active trend story not yet told (done = {(key, lang)}), best score first."""
    import festivals                                   # Ajab's Telugu + Tamil focus from 11-28 (festivals.FOCUS)
    es = sorted(active(day), key=lambda e: -e["trend"].get("score", 0))
    return list(dict.fromkeys(e["lang"] for e in es if (e["key"], e["lang"]) not in done
                              and festivals.in_focus(e["lang"], day or dt.date.today())))


def validate():
    import bank
    keys = {s["key"] for s in bank.S}
    bad = []
    seen = set()
    for i, e in enumerate(load()):
        k, tr = e.get("key", ""), e.get("trend") or {}
        where = f"#{i} {k or '?'}"
        if (k, e.get("lang")) in seen:
            bad.append(f"{where}: duplicate key+lang")
        seen.add((k, e.get("lang")))
        if e.get("lang") not in LANG_CODES:
            bad.append(f"{where}: lang must be one of {sorted(LANG_CODES)}")
        if k not in keys:
            bad.append(f"{where}: not in bank.S (a new story needs kind, wiki, art, angle)")
        new = k.startswith("tr_")
        if new:
            if e.get("kind") not in KINDS:
                bad.append(f"{where}: kind must be one of {sorted(KINDS)}")
            if not e.get("wiki") or not all(isinstance(w, str) for w in e["wiki"]):
                bad.append(f"{where}: wiki must list English Wikipedia titles")
            if len(e.get("art") or []) < 2:
                bad.append(f"{where}: art needs at least 2 Commons search phrases")
            if not e.get("angle"):
                bad.append(f"{where}: angle missing")
        if e.get("stock"):
            if not (new and e.get("lang") == "ta" and e.get("real") and not e.get("trend")):
                bad.append(f"{where}: a stock entry is a new tr_ story with lang ta, \"real\": true and no trend")
            try:
                dt.date.fromisoformat(e["added"])
            except Exception:
                bad.append(f"{where}: added must be YYYY-MM-DD")
            continue
        try:
            a, u = dt.date.fromisoformat(e["added"]), dt.date.fromisoformat(tr["until"])
            if not 0 <= (u - a).days <= MAX_DAYS:
                bad.append(f"{where}: until must be 0-{MAX_DAYS} days after added")
        except Exception:
            bad.append(f"{where}: added / trend.until must be YYYY-MM-DD")
        if e.get("lang") == "ta" and e.get("added", "") >= "2027-01-01" and not (e.get("real") or e.get("festival")) \
                and k not in bank.REAL:
            bad.append(f"{where}: Tamil needs \"real\": true (a temple you can visit or a custom people keep) or "
                       "\"festival\": \"<name>\"; a retold legend is not posted on an ordinary day")
        if e.get("lang") == "en" and e.get("added", "") >= "2027-01-01" and not e.get("place") and k not in bank.PLACES:
            bad.append(f"{where}: English needs \"place\": true (a famous or striking place, building, monument or relic); "
                       "anything else is not posted on Wait, That's Real? (bank.PLACES)")
        if not tr.get("why") or not tr.get("signals") or not isinstance(tr.get("score"), (int, float)):
            bad.append(f"{where}: trend needs why, signals and a numeric score")
    for b in bad:
        print("BAD", b)
    print("OK" if not bad else f"{len(bad)} problem(s)")
    return not bad


def status():
    import make
    today = dt.date.today()
    led = make.ledger()
    posted = {(r["key"], r["lang"]): r for r in led if r.get("status") == "posted"}
    for e in sorted(load(), key=lambda e: e.get("added", "")):
        if e.get("trend", {}).get("until", "") < str(today - dt.timedelta(days=3)):
            continue
        p = posted.get((e["key"], e["lang"]))
        pre = make.PREWRITTEN / f"{e['lang']}_{e['key']}.json"
        state = (f"POSTED {p['date']} slot {p.get('slot')} {p.get('video_id', '')}" if p else
                 ("script verified" if pre.exists() and make._verified(pre) else
                  "script waiting for Gemini" if pre.exists() else "no script yet"))
        print(f"{e['added']}..{e['trend']['until']}  {e['lang']} {e['key']:32} score {e['trend'].get('score')}  {state}")
    n = len(real_left())
    print(f"Tamil real-temple stories left: {n} (about {n // 4} ordinary days)" + ("  <- LOW, add stock" if n < 40 else ""))
    print("Tamil hits so far (57k, 39k, 23.7k, 11.3k) share one shape: a god most families worship (Amman, Murugan, Ayyappan, Shiva) and the WHY of "
          "something anyone can see there. For picks and stock take those first; a quiet fact about a little-known temple comes last. "
          "Leave out the Thiruparankundram hilltop and any miracle that only other channels tell.")
    print(f"""
WAIT, THAT'S REAL? RULE FROM 2026-12-31 (wins over anything your instructions say about "en" picks): an English pick must be about
a real place, building, monument, natural wonder or ancient object that people can picture, with "place": true in the entry. The
22 Shorts of that kind brought 34 of the channel's 63 subscribers (1.74 per 1,000 views, all others 0.6). Pick one only when that
place is in the news or being searched TODAY; people, animals, events, crimes and hoaxes never post. No such place today: pick
nothing for en, {len(make.places_left())} finished choices are waiting. Do not repeat a place from bank.PLACES.
Its script follows write.rules_for({{"place": True}}, "English"): the famous name in sentence 1 and in the title.
""")
    for day in (today, today + dt.timedelta(days=1)):
        print(f"{day} slot languages: " + ", ".join(f"{s}={make.slot_lang(s, day)}" for s in (0, 1, 2, 3))
              + "  (WTR slots 4/5 = en)")


def real_left():
    """Untold Tamil real-temple / living-custom stories, the festival ones included (bank.REAL + the scout's own)."""
    import bank, make
    done = {(r["key"], r["lang"]) for r in make.ledger() if r.get("status") in ("posted", "failed_check")}
    return [s["key"] for s in bank.S if s["real"] and (s["key"] in bank.REAL or s["lang"] == "ta") and (s["key"], "ta") not in done]


def _signal(e):
    """The kind of evidence a pick rested on, for the scorecard: the first that applies."""
    tr = e.get("trend") or {}
    sig = " | ".join(tr.get("signals") or []).lower()
    if tr.get("followup_of"):
        return "follow-up"
    if "competitor" in sig:
        return "competitor"
    if "wikipedia" in sig:
        return "wikipedia"
    if "google trends" in sig:
        return "google-trends"
    return "news/calendar"


def scorecard(days=21, min_age_h=36):
    """How the scout's own picks did against everything else posted in the same language (owner 2026-12-12:
    the scout never saw its results; over 11-27..12-11 its picks trailed the stories they displaced). Reads
    only repo files: views from insights.json (refreshed daily), dates from ledger.json, picks from this file."""
    import statistics, insights, make
    ins = insights.load()
    vids = {v["video_id"]: v for ch in (ins.get("channels") or {}).values() for v in ch.get("videos", [])}
    since = str(dt.date.today() - dt.timedelta(days=days))
    picks = [e for e in load() if e.get("trend")]
    rows = []
    for r in make.ledger():
        v = vids.get(r.get("video_id"))
        if r.get("status") != "posted" or not v or r.get("date", "") < since or v.get("age_h", 0) < min_age_h:
            continue
        hit = [e for e in picks if e["key"] == r["key"] and e["lang"] == r["lang"] and e.get("added", "") <= r["date"]]
        rows.append(dict(date=r["date"], lang=r["lang"], key=r["key"], views=v.get("yt", 0),
                         pick=hit[-1] if hit else None))
    med = lambda xs: f"{len(xs):>2} / median {int(statistics.median(xs)):>6,} / best {max(xs):>6,}" if xs else " 0"
    print(f"Scout scorecard: Shorts posted since {since}, at least {min_age_h} h old "
          f"(views: insights.json, updated {ins.get('updated', '?')})")
    print("lang | your picks                       | everything else in that language")
    for lang in sorted({r["lang"] for r in rows}):
        mine = [r["views"] for r in rows if r["lang"] == lang and r["pick"]]
        rest = [r["views"] for r in rows if r["lang"] == lang and not r["pick"]]
        print(f"{lang:4} | {med(mine):32} | {med(rest)}")
    print("By the evidence a pick rested on (all languages):")
    for s in ("follow-up", "competitor", "wikipedia", "google-trends", "news/calendar"):
        xs = [r["views"] for r in rows if r["pick"] and _signal(r["pick"]) == s]
        if xs:
            print(f"  {s:14} {med(xs)}")
    print("Each pick, newest first (date lang key score -> views, evidence):")
    for r in sorted((r for r in rows if r["pick"]), key=lambda r: r["date"], reverse=True):
        p = r["pick"]
        print(f"  {r['date']} {r['lang']} {r['key'][:30]:30} score {p['trend'].get('score')} -> {r['views']:>6,}  "
              f"({_signal(p)}) {p['trend'].get('why', '')[:70]}")


def bank_list(lang):
    import bank, make
    done = {(r["key"], r["lang"]) for r in make.ledger() if r.get("status") in ("posted", "failed_check")}
    for s in bank.S:
        if lang == "ta" and not s["real"]:
            continue                             # Tamil: real temples and living customs only (2026-12-31)
        if (s["lang"] in (lang, "all") or lang == "ta") and (s["key"], lang) not in done:
            print(f"{s['key']:28} {s['lang']:4} {s['kind']:12} {', '.join(s['wiki'])[:60]}  | {s.get('angle', '')[:80]}")


if __name__ == "__main__":
    sys.path.insert(0, str(HERE))
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    if cmd == "validate":
        sys.exit(0 if validate() else 1)
    elif cmd == "bank":
        bank_list(sys.argv[2])
    elif cmd == "scorecard":
        scorecard()
    else:
        status()

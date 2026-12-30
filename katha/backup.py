"""Emergency script bank, filled weekly by a Claude routine (owner, 2026-10-27).

make.py writes with Gemini. On a day it can't (free quota spent, outage) it moves one of these
into katha/prewritten/ and posts that instead of failing. The stories are reserved: make.pick()
and prewrite.py skip them, so a backup is only spent on such a day.

Needs only the standard library + requests, so the routine runs it without the render stack.

    python katha/backup.py status            # stock per language, target, what to write next
    python katha/backup.py source <key>      # the English Wikipedia text a script may use
    python katha/backup.py validate          # shape + word-count check of backup/ and prewritten/ files
"""
import datetime as dt, json, re, sys
from pathlib import Path
import requests

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bank, festivals
from langs import LANGS

DIR = HERE / "backup"
# What posts daily: Tamil (Tamil-only since 2026-12-20; this still asked for kn/te/hi until 12-31) and Wait, That's Real? (en).
TARGET = {"ta": 4, "en": 2}
KEYS = ("title", "hook_text", "kicker", "sentences", "cta", "description", "hashtags", "visuals", "claims_en")


def _taken():
    led = json.loads((HERE / "ledger.json").read_text(encoding="utf-8"))
    taken = {(r["key"], r["lang"]) for r in led if r.get("status") in ("posted", "failed_check")}
    for d in (HERE / "prewritten", DIR):
        for p in d.glob("*.json"):
            lang, key = p.stem.split("_", 1)
            taken.add((key, lang))
    return taken


def candidates(lang, n):
    """Next unused stories: the language's own regional ones first, then pan-Indian (not for en)."""
    taken = _taken()
    if lang == "ta":                 # real temples and living customs only (make.REAL_ONLY_FROM), weakest first: the
        #                              strongest are for ordinary days, a backup may sit here for weeks
        held = festivals.reserved(dt.date.today())
        return [s for k in reversed(bank.REAL) if (k, lang) not in taken and k not in held for s in bank.S if s["key"] == k][:n]
    regional = [s for s in bank.S if s["lang"] == lang and (s["key"], lang) not in taken]
    common = [s for s in bank.S if s["lang"] == "all" and (s["key"], lang) not in taken] if lang != "en" else []
    return (regional + common)[:n]


def status():
    have = {}
    for p in sorted(DIR.glob("*.json")):
        lang, key = p.stem.split("_", 1)
        have.setdefault(lang, []).append(key)
    for lang, want in TARGET.items():
        got = have.get(lang, [])
        need = max(0, want - len(got))
        nxt = [f"{s['key']} ({s['kind']}; angle: {s.get('angle') or '-'})" for s in candidates(lang, need)]
        print(f"{lang}: {len(got)}/{want} in stock {got}  write {need}: {nxt}")


# Wikimedia 429s a vague User-Agent (the routine's first real run, 2026-10-27); this is media.py's,
# which names the project and a contact as their policy asks. Same back-off as media._get_json.
UA = {"User-Agent": "AjabGajabStories/1.0 (https://github.com/ajabgajabfacts/ajabgajab; story research bot)"}


def _get_json(params, tries=5):
    import time
    for i in range(tries):
        try:
            r = requests.get("https://en.wikipedia.org/w/api.php", params=params, headers=UA, timeout=60)
            if r.status_code == 200:
                return r.json()
        except (requests.RequestException, ValueError):
            pass
        time.sleep(5 * (i + 1))
    raise SystemExit("Wikipedia did not answer after retries (rate limit or network policy)")


def source(key):
    e = next(s for s in bank.S if s["key"] == key)
    for t in e["wiki"]:
        title, _, focus = t.partition("#")          # "Title#phrase": the passage from that phrase (media.split_title)
        r = _get_json(dict(action="query", format="json", prop="extracts", explaintext=1, redirects=1, titles=title.strip()))
        p = list(r["query"]["pages"].values())[0]
        txt = re.sub(r"\n==+ (See also|References|External links|Notes|Further reading|Bibliography) ==+[\s\S]*", "",
                     p.get("extract", ""))
        if focus.strip() and focus.strip() in txt:
            i = txt.find(focus.strip()); txt = txt[txt.rfind("\n", 0, i) + 1:][:5000]
        print(f"### {p['title']}\n{txt[:14000]}\n")


def english_problems(s):
    """Wait, That's Real? rules a script can break without the fact check noticing (2026-12-23)."""
    import write
    out = []
    if " ".join(s["kicker"].upper().split()) not in {*write.SHOWS_EN, "TRUE STORY"}:
        out.append(f"kicker {s['kicker']!r} must be one of {', '.join(write.SHOWS_EN)} or TRUE STORY")
    if len(s.get("visuals") or []) < 8 and not s.get("photos"):
        out.append(f"{len(s.get('visuals') or [])} visuals, need 8-10 (one photo search per line, the hook first)")
    if re.search(r"[\u2600-\u27BF\U0001F300-\U0001FAFF]", s["title"]):
        out.append("English titles carry no emoji")
    names = [m for m in re.findall(r"(?<=[a-z,] )(?:[A-Z][a-zé'-]+ ){1,2}[A-Z][a-zé'-]+", s["sentences"][0])]
    if names:
        print(f"NOTE: hook names {names}. If every American does not know it, say the ROLE instead (write.LANG_RULES)")
    return out


def validate():
    """Every Claude-written file in backup/ and prewritten/ (the routine runs this before committing)."""
    bad = 0
    for p in sorted(DIR.glob("*.json")) + sorted((HERE / "prewritten").glob("*.json")):
        lang, key = p.stem.split("_", 1)
        try:
            d = json.loads(p.read_text(encoding="utf-8")); s = d["script"]
            missing = [k for k in KEYS if k not in s]
            # A festival day's long story (festivals.LONG_KEYS, 2026-12-22): 1.9x the words, 13-17 sentences.
            long_ = festivals.is_long(key, lang) and p.parent.name == "prewritten"
            w0, w1 = (int(x * (festivals.LONG_SCALE if long_ else 1)) for x in LANGS[lang].get("words", (85, 110)))
            s0, s1 = (13, 17) if long_ else (7, 9)
            n = len(" ".join(s["sentences"]).split())
            probs = ([f"missing {missing}"] if missing else []) + ([f"{n} words, need {w0}-{w1}"] if not w0 <= n <= w1 else []) \
                + ([] if s0 <= len(s["sentences"]) <= s1 else [f"{len(s['sentences'])} sentences, need {s0}-{s1}"]) \
                + ([] if any(x["key"] == key for x in bank.S) else ["key not in bank.py"]) \
                + ([] if d.get("check", {}).get("ok") else ["check.ok is not true"])
            if lang == "en" and str(d.get("written", "")) >= "2026-12-23T03":
                probs += english_problems(s)
        except Exception as ex:
            probs = [f"unreadable: {ex}"]
        print(f"{'OK ' if not probs else 'BAD'} {p.name} {probs}")
        bad += bool(probs)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    {"status": status, "validate": validate}.get(cmd, lambda: source(sys.argv[2]))()

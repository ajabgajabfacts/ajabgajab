"""compete.py — what is breaking out for OTHER channels right now, in our languages.

Built 2026-12-01 (owner: "go deep on ... competition checker and hope our trend scout is good enough to check
competitions and gauge next best bet"). Our own numbers say only the moment-timed regional stories ever broke out
(Mysore Palace 89k on Dasara day, ta Harivarasanam 6.6k in Mandala season), and ~97% of Ajab views come from the
Shorts feed, not search. So the useful competitor question is: which Shorts in Telugu / Tamil / English are the feed
pushing hard THIS WEEK, and about what? The trend scout (Claude routine, 00:20 UTC) reads katha/competitors.json and
weighs those topics against the Google/Wikipedia radar before it picks.

Per language: a few YouTube searches for Shorts published in the last 72 h (order=viewCount), filtered by the title's
script (relevanceLanguage is only a hint), then each result's views per hour and its channel's recent median. A Short
far above its own channel's median is the topic or format doing the work, not the channel's size; that ratio is the
signal, raw views are context.

    python katha/compete.py --print                      # uses $COMPETE_CONFIG (radar.yml: WTR's channel config)
    python katha/compete.py --config path/to/CONFIG.json --print

Quota: search.list is 100 units a query (QUERIES below = 14 queries = 1,400 units); videos/channels/playlistItems
are 1 unit each (~70 more). radar.yml passes WTR's config, whose Google project has room; Ajab's project is
nearly full with 4 uploads + captions a day, so never point this at CHANNEL_CONFIG.
"""
import datetime as dt, json, os, re, statistics, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "competitors.json"
HOURS = 72          # "breaking out now" = published in the last 3 days
TOP = 15            # Shorts kept per language
MEDIAN_OF = 20      # recent uploads per channel for its median

# Searches per language. Devotional/legend/temple for te and ta (what our breakouts and the Nov-28 scout point at),
# history/true-story for Wait, That's Real?. Change these when the channel's direction changes.
QUERIES = {
    "te": dict(region="IN", rel="te", q=["అయ్యప్ప స్వామి", "తెలుగు పురాణ కథ", "గుడి రహస్యం", "భక్తి కథ"]),
    "ta": dict(region="IN", rel="ta", q=["ஐயப்பன்", "ஆன்மீக கதை", "கோவில் அதிசயம்", "சிவன் கதை"]),
    "en": dict(region="US", rel="en", q=["true story history shorts", "history facts you didn't know", "unbelievable true story"]),
    # Quizora's lane (its scout reads this file from the public repo): English one-question quiz / trivia Shorts.
    "quiz": dict(region="US", rel="en", q=["quiz shorts", "trivia question shorts", "guess the answer quiz"]),
}
SCRIPT = {"te": re.compile(r"[ఀ-౿]"), "ta": re.compile(r"[஀-௿]"),
          "en": re.compile(r"^[\x00-\x7F -⁯←-⯿\U0001F000-\U0001FFFF -ÿ]*$")}
DUR = re.compile(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?")


def _secs(iso):
    m = DUR.fullmatch(iso or "")
    return sum(int(x or 0) * k for x, k in zip(m.groups(), (3600, 60, 1))) if m else 0


def client(config_path=None):
    raw = Path(config_path).read_text(encoding="utf-8") if config_path else os.environ.get("COMPETE_CONFIG")
    if not raw:
        raise SystemExit("compete.py: set COMPETE_CONFIG or pass --config")
    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build
    return build("youtube", "v3", credentials=Credentials.from_authorized_user_info(json.loads(raw)["credentials"]),
                 cache_discovery=False)


def _videos(yt, ids):
    out = []
    for i in range(0, len(ids), 50):
        r = yt.videos().list(part="snippet,statistics,contentDetails", id=",".join(ids[i:i + 50])).execute()
        out += r.get("items", [])
    return out


def _channel_medians(yt, cids):
    """Subscribers and median views of each channel's last MEDIAN_OF uploads (Shorts and long mixed: it is context)."""
    out = {}
    for i in range(0, len(cids), 50):
        r = yt.channels().list(part="statistics,contentDetails", id=",".join(cids[i:i + 50])).execute()
        for c in r.get("items", []):
            out[c["id"]] = dict(subs=int(c["statistics"].get("subscriberCount", 0) or 0),
                                uploads=c["contentDetails"]["relatedPlaylists"]["uploads"])
    for cid, c in out.items():
        try:
            items = yt.playlistItems().list(part="contentDetails", playlistId=c.pop("uploads"),
                                            maxResults=MEDIAN_OF).execute().get("items", [])
            vs = _videos(yt, [x["contentDetails"]["videoId"] for x in items])
            views = [int(v["statistics"].get("viewCount", 0)) for v in vs]
            c["median"] = int(statistics.median(views)) if views else 0
            c["n"] = len(views)
        except Exception as e:
            c["median"], c["n"], c["error"] = 0, 0, str(e)[:80]
    return out


def scan(yt, lang, now=None):
    now = now or dt.datetime.now(dt.timezone.utc)
    cfg = QUERIES[lang]
    since = (now - dt.timedelta(hours=HOURS)).strftime("%Y-%m-%dT%H:%M:%SZ")
    found = {}
    for q in cfg["q"]:
        r = yt.search().list(part="snippet", q=q, type="video", videoDuration="short", order="viewCount",
                             publishedAfter=since, regionCode=cfg["region"], relevanceLanguage=cfg["rel"],
                             maxResults=50).execute()
        for it in r.get("items", []):
            found.setdefault(it["id"]["videoId"], q)
    rows = []
    for v in _videos(yt, list(found)):
        title = v["snippet"]["title"]
        if lang in ("en", "quiz"):
            if not SCRIPT["en"].match(title) or re.search(r"[¿¡ñáéíóúãõç]", title, re.I):   # Spanish/Portuguese pass the Latin test
                continue
        elif not SCRIPT[lang].search(title):
            continue
        secs = _secs(v["contentDetails"].get("duration"))
        if not secs or secs > 180:               # Shorts only (up to 3 min)
            continue
        pub = dt.datetime.fromisoformat(v["snippet"]["publishedAt"].replace("Z", "+00:00"))
        age = max((now - pub).total_seconds() / 3600, 1)
        views = int(v["statistics"].get("viewCount", 0))
        rows.append(dict(id=v["id"], title=title, channel=v["snippet"]["channelTitle"], channel_id=v["snippet"]["channelId"],
                         views=views, age_h=round(age), per_hour=round(views / age), seconds=secs,
                         published=v["snippet"]["publishedAt"], query=found[v["id"]],
                         url=f"https://www.youtube.com/shorts/{v['id']}"))
    rows.sort(key=lambda x: -x["per_hour"])
    rows = rows[:TOP]
    meds = _channel_medians(yt, list(dict.fromkeys(r["channel_id"] for r in rows)))
    for r in rows:
        m = meds.get(r["channel_id"], {})
        r["channel_subs"], r["channel_median"] = m.get("subs", 0), m.get("median", 0)
        r["x_median"] = round(r["views"] / m["median"], 1) if m.get("median") else None
        r["outlier"] = bool(r["x_median"] and r["x_median"] >= 3 and r["views"] >= 10000)
    return rows


def collect(yt):
    data = dict(generated=dt.datetime.now(dt.timezone.utc).isoformat(timespec="minutes"), hours=HOURS, langs={}, errors=[])
    for lang in QUERIES:
        try:
            data["langs"][lang] = scan(yt, lang)
        except Exception as e:
            data["errors"].append(f"{lang}: {str(e)[:160]}")
    return data


def digest(d):
    lines = [f"competitors {d['generated']} (Shorts from the last {d['hours']} h)  errors: {d['errors'] or 'none'}"]
    for lang, rows in d["langs"].items():
        lines.append(f"== {lang}")
        for r in rows:
            x = f"x{r['x_median']}" if r["x_median"] is not None else "x?"
            lines.append(f"  {'*' if r['outlier'] else ' '} {r['views']:>9,} {r['age_h']:>3}h {r['per_hour']:>7,}/h {x:>7} "
                         f"{r['seconds']:>3}s  {r['channel'][:22]:22} {r['title'][:70]}")
    return "\n".join(lines)


if __name__ == "__main__":
    cfg = sys.argv[sys.argv.index("--config") + 1] if "--config" in sys.argv else None
    d = collect(client(cfg))
    OUT.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"[compete] wrote {OUT.name}: " + ", ".join(f"{k} {len(v)}" for k, v in d["langs"].items())
          + f", {len(d['errors'])} errors")
    if "--print" in sys.argv:
        print(digest(d))

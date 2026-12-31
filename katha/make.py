"""Ajab Gajab story Shorts: pick -> write -> fact-check -> images -> voice -> render -> upload.

    python katha/make.py --lang hi                  # next story, render + upload
    python katha/make.py --lang ta --key kannagi --no-upload   # local test render
    python katha/make.py --lang hi --dry            # script only, print it

Env (CI): GEMINI_API_KEY, GROQ_API_KEY, CHANNEL_CONFIG. Locally the key files are used.
"""
import argparse, datetime as dt, json, os, random, re, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bank, festivals, insights, media, render, safepic, trends, write
from langs import LANGS

LEDGER = HERE / "ledger.json"
PREWRITTEN = HERE / "prewritten"         # scripts written ahead with spare quota (prewrite.py)
BACKUP = HERE / "backup"                 # emergency scripts from the weekly Claude routine (backup.py)
MUSIC = HERE.parent / "music"
# Calm/cinematic beds only; the upbeat tracks fight a story voice.
MUSIC_OK = ["Dream Escape - The Tides.mp3", "Horizons - Alex Jones _ Xander Jones.mp3",
            "The Light - Alex Jones _ Xander Jones.mp3", "Rain Over Kyoto Station - The Mini Vandals.mp3"]


# Story Shorts use our own synthesised music (genmusic.py, copied from quizora/), the mood picked
# from the story's kind; the library tracks above are only the fallback. Owner approved the
# mystery / epic / devotional / wonder samples 2026-10-23.
MOOD_BY_KIND = {"myth": "devotional", "saint": "devotional", "history": "epic", "people": "epic", "sport": "epic",
                "folk": "mystery"}          # everything else (wonder, engineering, nature, food, space...) -> "wonder"


def story_music(e, seconds, work):
    try:
        import genmusic, zlib
        # A festival-day story always gets the devotional bed, whatever its kind (2026-12-22: kali, Pongal, Thanka Anki
        # would otherwise get "wonder", the irumudi "mystery").
        mood = "devotional" if e.get("festival") else MOOD_BY_KIND.get(e.get("kind"), "wonder")
        try:                                     # the ACE-Step library, once the owner has approved tracks (musiclib.py)
            import musiclib
            lib = musiclib.approved(mood)
            if lib:
                m = lib[zlib.crc32(e["key"].encode()) % len(lib)]
                print(f"[music] library {m.stem} ({mood})")
                return m
        except Exception as ex:
            print(f"[music] library skipped ({str(ex)[:80]})")
        p = genmusic.generate(Path(work) / "music.wav", seconds + 1, seed=zlib.crc32(e["key"].encode()), mood=mood)
        print(f"[music] genmusic {mood}")
        return p
    except Exception as ex:
        print(f"[music] genmusic failed ({ex}); library track")
        m = MUSIC / random.Random(e["key"]).choice(MUSIC_OK)
        return m if m.exists() else None


def ledger():
    return json.loads(LEDGER.read_text(encoding="utf-8")) if LEDGER.exists() else []


def redos(day=None):
    """(key, lang) of deleted Shorts to post again, oldest first, until the repost is in the ledger.
    A repost made today still counts, so a slot's language stays the same on a same-day retry.
    (2026-10-23: five 60-86 s Shorts whose captions drifted off the voice were deleted for reposting.)"""
    day = str(day or dt.date.today()); led = ledger()
    done = {(r["key"], r["lang"]) for r in led if r.get("status") == "posted" and r.get("date", "") < day}
    out = []
    for r in led:
        k = (r["key"], r["lang"])
        if r.get("status") == "redo" and k not in done and k not in out:
            out.append(k)
    return out


# Festival stories post only in the evening slots (2 = 18:05 IST, 3 = 20:35 IST): the Rajyotsava Short went up
# by hand at 15:29 IST and got 6 views in a day. A run with no slot (-1, manual) may still use them.
# Which slots a festival story may take now lives in festivals.EVENT_SLOTS / EVENING_SLOTS (2026-12-01).

# Odd/even-date A/B of the "v2" edit (owner 2026-12-01, render.v2_pace): odd dates of EDIT_AB render v2, even dates
# the current edit (v1). The ledger records which, so the analyst can compare like for like inside the seasons.
EDIT_AB = (dt.date(2026, 12, 1), dt.date(2026, 12, 31))


def edit_variant(day=None):
    v = os.environ.get("EDIT_VARIANT", "")
    if v in ("v1", "v2"):
        return v
    day = day or dt.date.today()
    return "v2" if EDIT_AB[0] <= day <= EDIT_AB[1] and day.day % 2 else "v1"


# 2.5D depth parallax A/B (owner 2026-12-21, "build test depth"; depth.py, render.Shot): half the stories by a hash of
# the key, so it splits independently of the odd/even-date edit A/B. The ledger records "depth". Verdict once ~40
# Tamil Shorts of each arm have 7 days of views (~01-10): keep it if the depth arm's median views and average view
# duration are not worse.
DEPTH_AB_FROM = dt.date(2026, 12, 21)


def depth_on(key, day=None):
    v = os.environ.get("DEPTH", "")
    if v in ("on", "off"):
        return v == "on"
    import zlib
    return (day or dt.date.today()) >= DEPTH_AB_FROM and zlib.crc32(f"depth:{key}".encode()) % 2 == 1
MIN_PHOTOS = 6          # a Tamil Short without artwork (ArtOut)


# Real photos or our own drawings? (2026-12-23.) Middle views per Short: Tamil 560 with photos (15 Shorts) against 104
# drawn (50), Telugu 420 (22) against 58 (38). Most photo Shorts are older than the drawings and the outage of
# 11-15..11-23 lies between, so that alone proves nothing; but on 12-21/22 four photo Shorts got 896-2,138 while the
# four drawn ones around them got 12-78. So from 12-23 Tamil stories are split in half by a hash of the key, recorded
# in the ledger as "pics_arm" (what was asked for) and "pics" (what was shown). md5, not crc32: crc32 of two prefixes
# differs by a constant for keys of the same length, so it would have tied this split to depth_on's.
# Verdict 2027-01-07 (~28 Shorts an arm): the better median takes every story it can.
PICS_AB_FROM = dt.date(2026, 12, 23)
# Called early on 2026-12-31, with 28 Shorts of 12-23..12-29 in the split: asked for photos, median 437 views (15);
# asked for drawings, 70 (13), p 0.03 on ranks; ordinary days only, as shown, 437 (7) against 61 (13), p 0.02. Of the week's three
# biggest Shorts (23.7k, 11.3k, 7.0k) the first two were photos. So every Tamil story now tries photos first and is drawn
# only when it has too few that fit (MIN_PHOTOS, PHOTO_COVER). Set to None to go back to the split.
PHOTOS_FIRST_FROM = dt.date(2026, 12, 31)
PHOTO_COVER = 0.5        # share of a story's lines that its photos must really show
# A real temple or a custom (e["real"]) needs less: its own photos ARE the story. The 12-31 test had four good photos of
# Samayapuram temple, fell short at 44% and was drawn as a glossy woman in a crown, the very look viewers call AI. A hint only,
# sorted by hand and half of them festival days: real-temple Shorts of 12-23..12-28 had a middle of ~2,140 views with photos
# (6) and ~230 drawn (8).
REAL_MIN_PHOTOS, REAL_COVER = 4, 0.25


IDOL = re.compile(r"\b(idol|statue|bronze|sculpture|murti|gopuram|temple tower)\b", re.I)


def idol_story(s):
    """Opens on a temple object: real photos show it right, while our drawings give an idol odd paint and limbs (12-23)."""
    return bool(IDOL.search(str(((s or {}).get("scenes") or [""])[0])))


def pics_arm(key, lang, day=None):
    v = os.environ.get("PICS", "")
    if v in ("photo", "drawn"):
        return v
    if lang != "ta" or (day or dt.date.today()) < PICS_AB_FROM:
        return "drawn"
    if PHOTOS_FIRST_FROM and (day or dt.date.today()) >= PHOTOS_FIRST_FROM:
        return "photo"
    import hashlib
    return "photo" if hashlib.md5(f"pics:{key}".encode()).digest()[0] % 2 else "drawn"


MIN_PHOTOS_EN = 6       # Wait, That's Real?: different photos a story needs (2026-12-23)
FEST_MIN_IMAGES = 6     # Rajyotsava had 4 usable images (25% of lines); the Mysore hits had plenty


def family_blocked(lang, day=None):
    """Keys whose plot-family (bank.FAMILIES) posted in this language within bank.FAMILY_DAYS."""
    day = day or dt.date.today()
    since = str(day - dt.timedelta(days=bank.FAMILY_DAYS))
    recent = {r["key"] for r in ledger() if r.get("lang") == lang and r.get("status") == "posted"
              and r.get("date", "") >= since}
    return {k for fam in bank.FAMILIES.values() if recent & set(fam) for k in fam}


# Emoji-first titles (owner 2026-12-22, competitor check): SRI MIRACLE, the Tamil devotional channel with a median
# of 805k views a Short, opens every title with an emoji ("😱 ... 🙏"); ours ended with one. Both writers (write.py and
# the Claude routine) still end the title with its emoji, so it is moved here, at upload, for Ajab only (WTR keeps its
# style). The ledger's title_style marks which titles had it, for the before/after comparison.
EMOJI_LEAD_FROM = dt.date(2026, 12, 22)
_EMO = re.compile(r"[\u2600-\u27BF\U0001F300-\U0001FAFF]\uFE0F?")


def fest_title(title, fest):
    """'<title> 🙏' -> '🔱 ஆருத்ரா தரிசனம் | <title> 🙏' (festival-day Shorts, 2026-12-22). The small Tamil channels that broke
    out on Vaikunta Ekadashi put the festival's name first ('வைகுண்ட ஏகாதசி சொர்க்கவாசல் ரகசியம்! | ...', 641k on
    2,160 subs); ours never named it. A title that already names the festival keeps its wording: just the emoji."""
    if fest["name"] in title:
        return f"{fest['emoji']} {title.strip()}"[:100]
    head = title.strip()
    lead = f"{fest['emoji']} {fest['name']} | "
    if len(lead) + len(head) > 100:                  # cut at a word, never mid-word
        head = head[:100 - len(lead)].rsplit(" ", 1)[0]
    return lead + head


def emoji_lead(title):
    """'<title> 🔥 | label' -> '🔥 <title> | label'; a devotional 🙏 or 🚩 stays at the end behind a leading 😱."""
    head, sep, tail = title.partition(" | ")
    head = head.strip()
    if not head or _EMO.match(head):
        return title
    m = _EMO.search(head[-2:])
    e = m.group(0) if m and head.endswith(m.group(0)) else ""
    body = head[:len(head) - len(e)].rstrip() if e else head
    new = f"😱 {body} {e}" if e in ("🙏", "🚩", "") else f"{e} {body}"
    return (new.rstrip() + sep + tail)[:100]


TREND_PER_DAY = 1        # trend-scout stories per channel per day (Ajab = every non-en language, WTR = en)


def _trends_today(lang, day):
    """Trend-scout stories already posted on `day` on lang's channel. A row counts when its (key, lang) is a
    bank_trend.json pick whose window covers that day, whichever path posted it."""
    d = str(day)
    picks = {(e["key"], e["lang"]) for e in trends.active(day)}
    return sum(1 for r in ledger() if r.get("date") == d and r.get("status") == "posted"
               and (r.get("lang") == "en") == (lang == "en") and (r.get("key"), r.get("lang")) in picks)


# Tamil on an ordinary day = a temple you can visit or a custom people keep (owner 2026-12-31, "go ahead with all the
# changes needed"). Tamil Shorts of 12-08..12-30: those had a middle of 255 views (39) and all 7 that passed 2,000; retold
# legends 71 (28), none past 2,000; on ordinary days alone 222 against 66. Festival days keep their own stories
# (festivals.day_keys). None = off. Verdict 2027-01-14 (analyst): ordinary-day median against the 222 above.
REAL_ONLY_FROM = dt.date(2026, 12, 31)
REAL_LOW = 16            # untold real stories (4 days) at which the run starts warning


def places_left(done=()):
    """Untold famous places for Wait, That's Real?, in the order to tell them: bank.PLACES, then the feed's and the scout's."""
    told = {r["key"] for r in ledger() if r.get("lang") == "en" and r.get("status") in ("posted", "failed_check")}
    told |= {k for k, l in done if l == "en"}
    return [k for k in bank.PLACES if k not in told] + [s["key"] for s in bank.S if s["place"] and s["lang"] == "en"
                                                      and s["key"] not in bank.PLACES and s["key"] not in told]


def may_tell(lang, key, day=None):
    """False for a Tamil legend outside its festival day, and for a WTR story that is not about a place (PLACES_FROM)."""
    day = day or dt.date.today()
    if places_only(lang, day):
        return any(s["key"] == key and s["place"] for s in bank.S) or key in festivals.keys_for(lang, day) \
            or not places_left()
    if lang != "ta" or not REAL_ONLY_FROM or day < REAL_ONLY_FROM:
        return True
    return key in bank.REAL or any(s["key"] == key and s["real"] for s in bank.S) \
        or key in festivals.day_keys(lang, day) or trends.allowed_ta(key, day)


# Wait, That's Real? on an ordinary day = a famous place or an ancient relic (owner 2026-12-31: "not gaining any followers"; the
# numbers are at bank.PLACES). A dated anniversary (festivals.py) keeps its own day, and those few are what the places are
# compared with. None = off. Verdict 2027-01-14 (analyst): subscribers per 1,000 views of the places against 0.39 (12-11..12-22).
PLACES_FROM = dt.date(2026, 12, 31)
PLACES_LOW = 12          # untold places (a week) at which the run starts warning


def places_only(lang, day=None):
    return lang == "en" and bool(PLACES_FROM) and (day or dt.date.today()) >= PLACES_FROM


def photo_poor(lang, key):
    return lang == "ta" and bool(REAL_ONLY_FROM) and dt.date.today() >= REAL_ONLY_FROM and key in bank.PHOTO_POOR


def ready_scripts(lang):
    """Finished scripts in the order to post them. Tamil follows bank.REAL (2026-12-31: file-name order put the one story
    without photos first) and English bank.PLACES; every other language keeps the file-name order."""
    ps = sorted(PREWRITTEN.glob(f"{lang}_*.json"))
    order = bank.REAL if lang == "ta" else bank.PLACES if places_only(lang) else []
    rank = {k: i for i, k in enumerate(order)}
    return sorted(ps, key=lambda p: rank.get(p.stem[len(lang) + 1:], len(rank)))


def corrections(lang):
    """Keys to post again before anything else: a Short taken down for a mistake (ledger row status "redo", first true,
    replaces = the old video). Open until the ledger holds a later post of the same story (2026-12-23, Meenakshi)."""
    led = ledger()
    return [r["key"] for i, r in enumerate(led) if r.get("status") == "redo" and r.get("first") and r.get("lang") == lang
            and not any(q.get("key") == r["key"] and q.get("lang") == lang and q.get("status") == "posted" for q in led[i + 1:])]


def pick(lang, force_key=None, exclude=(), day=None, slot=-1):
    if force_key:
        return next(s for s in bank.S if s["key"] == force_key)
    for k in corrections(lang):
        if k not in exclude and (PREWRITTEN / f"{lang}_{k}.json").exists():
            print(f"[correction] {lang}: {k}")
            return next(s for s in bank.S if s["key"] == k)
    done = {(r["key"], r["lang"]) for r in ledger() if r.get("status") in ("posted", "failed_check")}
    done |= {(k, lang) for k in exclude}
    done |= {(k, lang) for k in family_blocked(lang, day)}     # same plot as a recent Short (bank.FAMILIES)
    # A festival or season happening now goes first (festivals.py, 2026-11-01): the only breakouts we ever had
    # were festival-day and season stories (Mysore Palace 89k, Dasara elephant 28k on Jamboo Savari day, ta
    # Harivarasanam 8.9k, ta pathinettampadi_meaning 46k on 12-06).
    # 2026-12-12, owner "do all": this used to come AFTER the trend scout's picks. Over 11-27..12-11 (Shorts 36 h+
    # old) scout picks trailed the stories they displaced: ta median 68 vs 266 for season stories, te 40 vs 130,
    # WTR 463 vs 886 for normal picks, and the score-10 follow-ups to the 46k breakout got 13-203. So the season
    # lists (Ayyappa evenings, Devotee miracles / Margazhi mornings) now keep their slots, and a trend story only
    # fills a slot with no season story waiting, at most TREND_PER_DAY a day per channel (_trends_today).
    for k in festivals.keys_for(lang, day or dt.date.today(), slot=slot):   # evening slots, or EVENT_SLOTS
        # Gemini down (main() sets ALLOW_UNVERIFIED): a festival story with no script would fail all 3 retries,
        # because pick() keeps returning it. Skip to stories that have one (2026-12-04).
        if ALLOW_UNVERIFIED and not (PREWRITTEN / f"{lang}_{k}.json").exists():
            continue
        if (k, lang) not in done and may_tell(lang, k, day):
            s = next((s for s in bank.S if s["key"] == k), None)
            if s:
                print(f"[festival] {lang}: {k}")
                return s
    # What the audience is talking about today (trends.py, 2026-11-14: the daily Claude trend scout), now after
    # the season lists and capped (see above). A script the scout wrote must pass Gemini's check before it
    # posts; with no script, Gemini writes one now.
    n_tr = _trends_today(lang, day or dt.date.today())
    if n_tr >= TREND_PER_DAY:
        if trends.keys_for(lang, day or dt.date.today()):
            print(f"[trend] {lang}: {n_tr} trend story already posted today on this channel (cap {TREND_PER_DAY})")
    else:
        for k in trends.keys_for(lang, day or dt.date.today()):
            pre = PREWRITTEN / f"{lang}_{k}.json"
            s = next((s for s in bank.S if s["key"] == k), None)
            if s and (k, lang) not in done and may_tell(lang, k, day) and (not pre.exists() or ALLOW_UNVERIFIED or _verified(pre)) \
                    and not (ALLOW_UNVERIFIED and not pre.exists()):     # Gemini down: only a story with a script
                print(f"[trend] {lang}: {k}")
                return s
    # Backup stories are held for a day Gemini can't write; main() moves one into PREWRITTEN then.
    done |= {(p.stem[len(lang) + 1:], lang) for p in BACKUP.glob(f"{lang}_*.json")}
    for k, l in redos():
        if l == lang and (k, l) not in done:
            return next(s for s in bank.S if s["key"] == k)
    # A script written ahead (prewrite.py) goes next: it costs this run no text quota. One the Claude
    # routine wrote waits for Gemini's double-check ("verified"), unless Gemini is down (main()).
    for p in ready_scripts(lang):
        k = p.stem[len(lang) + 1:]
        s = next((s for s in bank.S if s["key"] == k), None)
        if s and (k, lang) not in done and (ALLOW_UNVERIFIED or _verified(p)) and may_tell(lang, k, day) \
                and (ALLOW_UNVERIFIED or not photo_poor(lang, k)):
            return s
    if ALLOW_UNVERIFIED:                         # Gemini down: any finished script beats an empty slot
        for p in ready_scripts(lang):
            s = next((s for s in bank.S if s["key"] == p.stem[len(lang) + 1:]), None)
            if s and (s["key"], lang) not in done:
                return s
    held = festivals.reserved(day or dt.date.today())        # saved for their festival's days
    done |= {(k, lang) for k in held}
    if lang == "ta" and REAL_ONLY_FROM and (day or dt.date.today()) >= REAL_ONLY_FROM:
        left = [k for k in bank.REAL if (k, lang) not in done]
        left += [s["key"] for s in bank.S if s["real"] and s["lang"] == "ta" and s["key"] not in bank.REAL
                 and (s["key"], lang) not in done]           # the trend scout's own, once their window has passed
        left.sort(key=lambda k: k in bank.PHOTO_POOR)        # stable: the scout's own go before the ones we must draw
        if len(left) < REAL_LOW:
            print(f"::warning::{len(left)} real-temple stories left for Tamil: add some to bank.py (REAL)")
        if left:
            print(f"[real] ta: {left[0]} ({len(left)} left)")
            return next(s for s in bank.S if s["key"] == left[0])
        print("::warning::no real-temple story left for Tamil: telling a legend instead")
    if places_only(lang, day):
        left = places_left(done)
        if len(left) < PLACES_LOW:
            print(f"::warning::{len(left)} famous-place stories left for Wait, That's Real?: add some to bank.py (PLACES)")
        if left:
            print(f"[places] en: {left[0]} ({len(left)} left)")
            return next(s for s in bank.S if s["key"] == left[0])
    regional = [s for s in bank.S if s["lang"] == lang and (s["key"], lang) not in done]
    if not regional and lang in NEIGHBOUR_STORIES and (day or dt.date.today()) >= festivals.TAMIL_ONLY:
        # Tamil's own stories first (the channel's identity); then the neighbours' (see NEIGHBOUR_STORIES)
        regional = [s for s in bank.S if s["key"] in NEIGHBOUR_STORIES[lang] and (s["key"], lang) not in done]
    # "all" means pan-Indian; English is a different channel with its own world stories.
    common = [s for s in bank.S if s["lang"] == "all" and (s["key"], lang) not in done] if lang != "en" else []
    if lang == "ta" and (day or dt.date.today()) >= festivals.TAMIL_ONLY:
        near = [s for s in bank.S if s["key"] in NEIGHBOUR_STORIES[lang] and (s["key"], lang) not in done]
        r2 = [s for s in regional if ta_theme(s)] or [s for s in near if ta_theme(s)]
        c2 = [s for s in common if ta_theme(s)]
        if r2 or c2:
            regional, common = r2, c2
    if hi_devotional(lang, slot, day):            # Hindi devotional week: myths and saints only (see HI_DEV)
        regional = [s for s in regional if s["kind"] in DEVOTIONAL_KINDS]
        common = [s for s in common if s["kind"] in DEVOTIONAL_KINDS]
    n = len([r for r in ledger() if r["lang"] == lang])
    # Regional first 2 of every 3 slots: their own place/saint/king is what this audience relates to.
    pool = regional if (regional and (n % 3 != 2 or not common)) else (common or regional)
    if not pool and lang != "en":
        # Last resort before a missed slot: any other region's untold story, told in this language.
        pool = [s for s in bank.S if s["lang"] not in ("en", "all", lang) and (s["key"], lang) not in done]
        print(f"[pick] {lang}: own, pan-Indian and neighbour stories all told; using another region's story. Add stories to bank.py")
    if not pool:
        raise SystemExit(f"bank exhausted for {lang}")
    # Story types that did well on our channel get picked more often (katha/insights.py); a kind
    # with no data yet stays at 1.0. English is its own channel, so it reads its own weights.
    kw = (insights.load().get("channels", {}).get("en" if lang == "en" else "ajab", {}) or {}).get("kind_weights") or {}
    return random.Random(f"{lang}{n}").choices(pool, [kw.get(s["kind"], {}).get("w", 1.0) for s in pool])[0]


def credits(sources, shots):
    lines = ["Source: " + ", ".join(f"Wikipedia - {s['title']} (CC BY-SA 4.0)" for s in sources)]
    commons = [c for c in shots if not c.get("ai")]
    if commons:
        lines.append("Images (Wikimedia Commons):")
        for c in commons:
            lines.append(f"- {c['file'][5:]} - {c['artist']} - {c['license']}")
    if any(c.get("ai") for c in shots):
        lines.append("Illustrations: AI-generated for this story (aiart.py).")
    return "\n".join(lines)


PLAYLISTS = HERE / "playlists.json"


# ── Mandala vow series (owner 2026-12-04, "anything else lacking ... which you can fix") ──────────────────────────
# Three of the 12-02 scan's top Tamil Shorts were a day-numbered vow series ("Ayyappan viratham food - Day 16/17/18":
# 361k, 601k, 147k; another channel's "Day 10" 330k). Devotees on the 41-day vow follow it a day at a time, which is
# a reason to come back and to subscribe. So every Ayyappa-season Short is labelled with the Mandala day: in the
# title, on the on-screen tag, and in the auto comment, which asks devotees to write the chant. After Mandala Pooja it
# counts down to Makaravilakku. Day 1 = 1 Vrischikam = 17 Nov 2026; Mandala Pooja 27 Dec = day 41 (Sabarimala opened
# on the evening of 16 Nov; Makaravilakku 14 Jan 2027).
MANDALA_DAY1, MANDALA_POOJA, MAKARAVILAKKU = dt.date(2026, 11, 17), dt.date(2026, 12, 27), dt.date(2027, 1, 14)
SEASON_EVENTS = ("Ayyappa Mandala season", "Mandala Pooja", "Thiruvabharanam procession", "Makaravilakku")
SERIES = {
    "ta": dict(day="மண்டல விரதம் நாள் {n}", kick="நாள் {n}/41", left="மகரவிளக்கு: இன்னும் {n} நாள்",
               kick_left="இன்னும் {n} நாள்", today="இன்று மகரவிளக்கு",
               chant="'சுவாமியே சரணம் ஐயப்பா' என்று கமெண்டில் எழுதுங்கள்",
               playlist="ஐயப்பன் கதைகள் | மண்டல விரதம் 41 நாள்"),
    "te": dict(day="మండల దీక్ష {n}వ రోజు", kick="{n}/41 రోజు", left="మకరవిళక్కుకు ఇంకా {n} రోజులు",
               kick_left="ఇంకా {n} రోజులు", today="ఈరోజు మకరవిళక్కు",
               chant="'స్వామియే శరణం అయ్యప్ప' అని కామెంట్‌లో రాయండి",
               playlist="అయ్యప్ప కథలు | మండల దీక్ష 41 రోజులు"),
}


# Numbered shows for the other Tamil stories (viewer review 2026-12-23: "why would I subscribe?"). The one numbered series
# we had won 4.7 subscribers per 1,000 views against the channel's 1.8. The number sits on the on-screen tag and in the
# comment, not in the title, and each show has its playlist. event -> (tag, playlist title, playlist text, comment ask).
MARGAZHI_DAY1 = dt.date(2026, 12, 16)              # Margazhi 1; Thai 1 is 15 Jan 2027, so 30 days
SHOWS = {
    "Margazhi / Dhanurmasam": ("மார்கழி {n}/30", "மார்கழி 30 நாள் கதைகள்", "Temple and Alvar stories for the 30 days of Margazhi.",
                               "உங்க ஊர்ல மார்கழி எப்படி இருக்கும்? கமெண்ட்ல சொல்லுங்க"),
    "Epic whys": ("புராணக் கேள்வி {n}", "புராணக் கேள்விகள் | ஏன் தெரியுமா?", "One question from the Ramayana, Mahabharata and Puranas at a time.",
                  "அடுத்து எந்தக் கேள்விக்குப் பதில் வேணும்? கமெண்ட்ல கேளுங்க"),
    "Pilgrim guides": ("கோயில் வழிகாட்டி {n}", "கோயில் வழிகாட்டி", "What pilgrims do at Tamil Nadu's great temples, and why.",
                       "அடுத்து எந்தக் கோயில் வேணும்? கமெண்ட்ல சொல்லுங்க"),
}


# Wait, That's Real?: seven numbered shows instead of a "TRUE STORY" tag on everything (2026-12-23), so a viewer who
# liked one has a playlist of more like it. The writer picks one (write.SHOWS_EN); the ledger's "show" keeps the count.
ASK_EN = {
    "SURVIVED IT": "Would you have made it? More survivors in the playlist on our channel.",
    "BIG MISTAKE": "Know a bigger mistake? Tell us, we might tell that story next.",
    "GOT AWAY WITH IT": "Clever or lucky? More like this in the playlist on our channel.",
    "ANIMAL LEGENDS": "Got an animal with a better story? Tell us below.",
    "STRANGE PLACE": "Would you go there? Tell us the strangest place near you.",
    "BUILT ANYWAY": "What should we tell next: a bridge, a tunnel or a tower?",
    "ODD TRADITION": "What is the oddest tradition where you live?",
}


def _show_en(kicker):
    import write
    k = " ".join((kicker or "").upper().split())
    if k not in write.SHOWS_EN:
        return None
    n = 1 + sum(1 for r in ledger() if r.get("lang") == "en" and r.get("status") == "posted" and r.get("show") == k)
    return dict(label=f"{k} #{n}", kicker=f"{k} #{n}", chant=ASK_EN[k], in_title=False, name=k,
                playlist=("en_show_" + k.lower().replace(" ", "_"), f"{k.title()} | Wait, That's Real?",
                          f"True stories: {write.SHOWS_EN[k]}. Fact-checked against Wikipedia, told with real photos."))


def show_label(key, lang, day=None, kicker=None):
    """The numbered show a Tamil story belongs to: {'kicker', 'label', 'chant', 'playlist', 'in_title': False}, else None."""
    day = day or dt.date.today()
    if lang == "en":
        return _show_en(kicker)
    if lang != "ta":
        return None
    for name, _, _, by in festivals.active(day):
        keys = by.get(lang, [])
        if name not in SHOWS or key not in keys:
            continue
        tag, pl, text, ask = SHOWS[name]
        n = ((day - MARGAZHI_DAY1).days + 1 if name.startswith("Margazhi") else
             1 + len({r["key"] for r in ledger() if r.get("lang") == lang and r.get("status") == "posted" and r["key"] in keys}))
        label = tag.format(n=n)
        return dict(label=label, kicker=label, chant=ask, in_title=False,
                    playlist=(f"{lang}_show_{name.split()[0].lower()}", pl, text + " In Tamil. Fact-checked against Wikipedia."))
    return None


def season_label(key, lang, day=None):
    """{'label', 'kicker'} for an Ayyappa-season story in a language with a series, else None."""
    day = day or dt.date.today()
    S = SERIES.get(lang)
    if not S or not any(name in SEASON_EVENTS and key in by.get(lang, []) for name, _, _, by in festivals.EVENTS):
        return None
    if MANDALA_DAY1 <= day <= MANDALA_POOJA:
        n = (day - MANDALA_DAY1).days + 1
        return dict(label=S["day"].format(n=n), kicker=S["kick"].format(n=n))
    if MANDALA_POOJA < day < MAKARAVILAKKU:
        n = (MAKARAVILAKKU - day).days
        return dict(label=S["left"].format(n=n), kicker=S["kick_left"].format(n=n))
    if day == MAKARAVILAKKU:
        return dict(label=S["today"], kicker=S["today"])
    return None


def _playlist(yt, cache, cache_key, title, description, lang):
    pid = cache.get(cache_key)
    if not pid:
        pl = yt.playlists().insert(part="snippet,status", body={
            "snippet": {"title": title, "description": description, "defaultLanguage": lang},
            "status": {"privacyStatus": "public"}}).execute()
        pid = cache[cache_key] = pl["id"]
        PLAYLISTS.write_text(json.dumps(cache, indent=1), encoding="utf-8")
        print(f"[playlist] created {title} ({pid})")
    return pid


def add_to_playlist(yt, vid, lang, season=False, show=None):
    """One playlist per language, so a viewer who likes one Tamil story can binge the rest; Ayyappa-season Shorts
    also go into that language's season playlist (2026-12-04). IDs are cached in playlists.json (tracked) so CI
    never mints duplicates."""
    from langs import LANGS
    cache = json.loads(PLAYLISTS.read_text(encoding="utf-8")) if PLAYLISTS.exists() else {}
    L = LANGS[lang]
    want = [(lang, f"{L['name']} Stories | {L['brand']}",
             f"{L.get('channel', ('Ajab Gajab',))[0]} stories in {L['name']}: myths, legends, real places, science and "
             "more. Fact-checked against Wikipedia.")]
    if season and lang in SERIES:
        want.insert(0, (f"{lang}_ayyappa", SERIES[lang]["playlist"],
                        f"Ayyappa stories for the 41-day Mandala vow, one a day, in {L['name']}. Fact-checked against Wikipedia."))
    if show:
        want.insert(0, tuple(show))                  # a numbered show's playlist (show_label)
    for cache_key, title, description in want:
        try:
            pid = _playlist(yt, cache, cache_key, title, description, lang)
            yt.playlistItems().insert(part="snippet", body={"snippet": {
                "playlistId": pid, "resourceId": {"kind": "youtube#video", "videoId": vid}}}).execute()
        except Exception as e:
            print("[playlist] failed:", str(e)[:150])


def upscale_4k(src):
    """2x lanczos upscale for the YouTube upload only (owner, 2026-10-23: Shorts in 4K too).

    YouTube serves 4K uploads with VP9/AV1 at a higher bitrate, so even 1080p viewers get a cleaner stream.
    Facebook keeps the 1080p file: Reels cap at 1080x1920. Anything already above 1080p, or any ffmpeg
    failure, returns the original path, so an upload is never lost to this step.
    """
    import subprocess
    from pathlib import Path
    src = Path(src)
    try:
        w, h = map(int, subprocess.check_output(
            ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
             "-of", "csv=p=0:s=x", str(src)], text=True).strip().split("x"))
        secs = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                              "-of", "csv=p=0", str(src)], text=True))
        # Shorts encode at medium in a few minutes on a 2-core runner; a 10-minute long-form at medium could
        # take most of the job, so long videos use veryfast at a lower CRF. Shorts get at most 10 minutes.
        # 2026-11-14: Shorts went medium -> veryfast. The 4K copy is identical to the eye (SSIM 0.999 vs medium)
        # and ~40% faster, and this repo is on pace for ~4,200 Actions minutes in November against 2,000 free.
        preset, crf, limit = ("veryfast", "16", 600) if secs <= 120 else ("veryfast", "15", 5400)
        if max(w, h) > 1920:
            return src
        dst = src.with_name(src.stem + "_4k.mp4")
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(src), "-vf", f"scale={w * 2}:{h * 2}:flags=lanczos",
                        "-c:v", "libx264", "-preset", preset, "-crf", crf, "-pix_fmt", "yuv420p",
                        "-c:a", "copy", "-movflags", "+faststart", str(dst)], check=True, timeout=limit)
        print(f"[4K] {w}x{h} -> {w * 2}x{h * 2}: {dst.name}")
        return dst
    except Exception as e:
        print(f"[4K] skipped ({e}); uploading the original")
        return src


def upload(mp4, meta, cfg_json, thumb=None):
    from google.oauth2.credentials import Credentials
    from google.auth.transport.requests import Request
    from googleapiclient.discovery import build
    from googleapiclient.http import MediaFileUpload
    if not meta.get("guarded"):                      # films (longform.py) get their last look here
        safepic.guard(mp4, checked=bool(meta.get("pics_checked")))
    c = json.loads(cfg_json)["credentials"]
    creds = Credentials.from_authorized_user_info(c)
    if not creds.valid:
        creds.refresh(Request())
    yt = build("youtube", "v3", credentials=creds, cache_discovery=False)
    body = {"snippet": {"title": meta["title"][:100], "description": meta["description"][:4900],
                        "tags": meta["tags"][:15], "categoryId": "24",
                        "defaultLanguage": meta["lang"], "defaultAudioLanguage": meta["lang"]},
            "status": {"privacyStatus": meta.get("privacy", "public"), "selfDeclaredMadeForKids": False,
                       "containsSyntheticMedia": bool(meta.get("synthetic"))}}
    req = yt.videos().insert(part="snippet,status", body=body,
                             media_body=MediaFileUpload(str(upscale_4k(mp4)), chunksize=-1, resumable=True, mimetype="video/mp4"))
    resp = None
    for attempt in range(5):
        try:
            while resp is None:
                _, resp = req.next_chunk()
            break
        except Exception as e:
            if attempt == 4:
                raise
            print("[upload] retry", str(e)[:100]); time.sleep(10 * (attempt + 1))
    vid = resp["id"]
    if thumb and safepic.ok_file(thumb):
        try:                                     # custom thumbnails need a phone-verified channel
            yt.thumbnails().set(videoId=vid, media_body=MediaFileUpload(str(thumb), mimetype="image/jpeg")).execute()
        except Exception as e:
            print("[upload] thumbnail failed:", str(e)[:150])
    add_to_playlist(yt, vid, meta["lang"], season=bool(meta.get("season")), show=meta.get("show"))
    if meta.get("comment"):
        try:
            yt.commentThreads().insert(part="snippet", body={"snippet": {"videoId": vid, "topLevelComment": {
                "snippet": {"textOriginal": meta["comment"]}}}}).execute()
        except Exception as e:
            print("[upload] comment failed:", str(e)[:120])
    meta["captioned"] = bool(meta.get("captions")) and captions_fit(meta)   # the ledger records it (due.py quota count)
    if meta["captioned"]:
        import ytcaptions
        ytcaptions.upload(yt, vid, meta["captions"], meta["lang"])
    # Our own cover, last: it has to wait until YouTube has processed the video (shortcover.py).
    if meta.get("cover") and Path(meta["cover"]).exists() and cover_fits(meta):
        import shortcover
        meta["covered"] = shortcover.set_cover(yt, vid, meta["cover"])
    return vid


def cover_fits(meta):
    """Room for the cover's ~60 quota units (due.PER_COVER) with one more Short still fitting afterwards. WTR (en) has
    its own Cloud project."""
    if meta["lang"] == "en":
        return True
    try:
        import due
        used, n = due.quota_used(dt.datetime.now(dt.timezone.utc), ledger())
        this = due.PER_SHORT + (due.PER_CAPTION if meta.get("captioned") else 0) + due.PER_COVER
        ok = due.QUOTA - due.MARGIN - used - this >= (due.PER_SHORT if n < 4 else 0)
        if not ok:
            print(f"[cover] skipped: ~{used} quota units used by {n} Shorts today")
        return ok
    except Exception as e:
        print(f"[cover] quota count failed ({e}); skipping the cover")
        return False


LONGFORM_ON = False     # Ajab long-forms stopped 2026-12-04 (owner): katha_long.yml has no schedule


from films import FILM_ALSO, FILM_CALL, film_for   # Shorts -> film funnel (films.py)


def captions_fit(meta):
    """Exact-script caption track (ytcaptions.py, 2026-11-01): 400 quota units on top of a 1600 upload.
    WTR (en) has its own Cloud project with room to spare. Ajab's project carries 4 Shorts a day, and on
    long-form days (longplan: Sunday hi, Wednesday te, plus EXTRA dates) the long-form too: 4 x 2,100 for
    captioned Shorts + 2,150 for the long-form would cross the 10,000 daily quota, and an over-quota caption
    call could make that day's LAST upload fail. So on those days only the long-form gets captions. The
    quota day is Pacific time."""
    if meta["lang"] == "en" or meta.get("long"):
        return True
    try:                                     # 2026-12-21: only the first due.CAPTIONED_PER_DAY Shorts of the quota day
        import due
        now = dt.datetime.now(dt.timezone.utc)
        if due.shorts_in_quota_day(now, ledger()) >= due.CAPTIONED_PER_DAY:
            print(f"[captions] skipped: {due.CAPTIONED_PER_DAY}+ Shorts already in this quota day (due.py quota guard)")
            return False
    except Exception as e:
        print(f"[captions] quota count failed ({e}); captioning")
    if festivals.extra_slot_on(dt.date.today(), _done_before(dt.date.today())):
        print("[captions] skipped: extra festival Short today on the Ajab quota")
        return False
    from zoneinfo import ZoneInfo
    import longplan
    day = dt.datetime.now(ZoneInfo("America/Los_Angeles")).date()
    # A one-off film date in longplan.EXTRA counts even while the weekly long-forms are off (2026-12-21).
    if (LONGFORM_ON and longplan.LONG_DAYS.get(day.weekday())) or str(day) in dict(longplan.EXTRA):
        print("[captions] skipped: long-form day on the Ajab quota")
        return False
    return True


# 4 slots a day on one channel. From 2026-10-20 (slot 3 onward): Telugu every evening (slot 3, 20:35 IST), Hindi once
# (slot 2), and the other eight languages rotating through slots 0 and 1, each every 4 days.
# Why: first two days, Hindi 3 posts all under 40 views; Kannappa in Telugu 1,370 in 18 h, Tamil 326.
# Before 10-20 it was Hindi on 0 and 2 with nine regional languages on 1 and 3 (kept for old dates).
REGIONAL = ["ta", "te", "bn", "mr", "kn", "ml", "gu", "or", "pa"]
EPOCH = dt.date(2026, 10, 19)
# kn twice: Mysore Palace (14.3k, 2026-10-21) is the channel record; ta and bn were next best of the rotation.
ROTATING = ["ta", "kn", "bn", "mr", "kn", "ml", "gu", "or", "pa"]
EPOCH2 = dt.date(2026, 10, 20)
KN_DAILY = dt.date(2026, 10, 26)
# Kannada-every-day ENDED 2026-11-28: 28 kn Shorts since the slot began, median 10 views (ta 398, gu 122, te ~250).
# The Mysore records were Dasara-day event spikes; the feed does not seed our everyday kn Shorts. Slot 0 now draws
# from the insights weights like slot 1, where kn keeps its (lowest) weight so it is still tested.
KN_OFF = dt.date(2026, 11, 28)
# From 2026-11-01 slot 2 is no longer Hindi every day (owner approved the content strategy 10-31): Hindi Shorts
# had the channel's lowest median (44 views, slot 2, 10-19..10-29) while the rotating regional languages ran
# ~100-580. Slot 2 now draws from the same weights as slot 1, with Hindi kept in at the lowest weight so it is
# still tested. Hindi long-form (katha_long.yml) is unchanged.
HI_OFF = dt.date(2026, 11, 1)
# Hindi devotional week (owner 2026-11-23: "yes go for hindi too"). The Hindi myth channels lead the whole niche
# (Dev Kathan Shorts: median ~600k views, Hindu IQ ~500k), and our Hindi was judged on the old look (temple photos,
# place mysteries). With AI character art, character-first stories and big captions, slot 2 is Hindi and devotional
# (myth/saint stories) every day of this window. A festival language still takes the evening slot on its day.
# Judge ~12-01: Hindi slot-2 views vs its old median (44) and vs the other slots in the same week.
HI_DEV = (dt.date(2026, 11, 23), dt.date(2026, 11, 30))
# Tamil in every slot (festivals.TAMIL_ONLY, 2026-12-21) uses four stories a day, and a simulation of pick() showed
# Tamil's own plus pan-Indian stories all told by 01-14, when pick() would stop with "bank exhausted". So, from that
# date, these temple, devotee and wonder stories from the neighbouring southern states join Tamil's regional pool:
# places Tamil viewers know and visit, Tirumala first among them. Left out on purpose: anything about the Kaveri
# (a live Tamil Nadu-Karnataka water dispute: krs_dam, talakaveri, shivanasamudra, ranganathittu), statehood and
# politics (rajyotsava_ekikarana, basavanna), film stars, Bengaluru civic landmarks, and plots Tamil already got
# under another key (kannappa = tr_kannappa_eye, tr_ambalappuzha_chess = tr_wheat_chessboard,
# sabarimala_pathinettam = pathinettampadi_meaning, tr_gokarna_atmalinga = gokarna_atmalinga, andal_garland = andal).
NEIGHBOUR_STORIES = {"ta": {
    # Andhra / Telangana
    "venkateswara_loan", "tirupati_hair", "tr_hathiram_dice", "vengamamba", "annamacharya", "tyagaraja_nidhi",
    "tr_kamakshi_sand_linga", "tr_tulasi_kalyanam", "ramadasu", "ahobilam", "simhachalam_chandanam", "yaganti",
    "lepakshi", "mahanandi", "vontimitta", "srisailam_karthika", "annavaram", "kotappakonda", "ramappa",
    "thousand_pillar", "belum_caves", "golconda_diamonds", "tenali_rama", "krishnadevaraya", "rudramadevi",
    "tr_anasuya_trimurti", "tr_yudhishthira_dog", "tr_pippalada_vendetta",
    # Kerala
    "padmanabhaswamy", "guruvayurappan", "tr_chembai_guruvayur", "adi_shankara", "parashurama_kerala",
    "mahabali_onam", "kodinhi", "neelakurinji", "vembanad_boat", "marthanda_varma",
    # Karnataka
    "gokarna_atmalinga", "tr_kanakana_kindi", "tr_kanaka_three_wishes", "chamundeshwari", "talakadu_curse",
    "purandara_dasa", "bengaluru_karaga", "hampi", "belur_temple", "halebidu", "somanathapura", "gommateshwara",
    "murudeshwar", "badami_caves", "pattadakal", "aihole", "gol_gumbaz", "st_marys_islands", "jog_falls",
    "mysore_palace", "mysore_dasara", "mysore_pak", "channapatna_toys", "yakshagana", "shakuntala_devi",
    "kittur_chennamma", "onake_obavva", "rani_abbakka", "pulakeshin",
}}
DEVOTIONAL_KINDS = ("myth", "saint")
# The Tamil channel is "the tower that tells stories": gods, saints and temples. A viewer who subscribed for that got
# toys, rainfall records and a food history in the open slots (viewer review, 2026-12-23). So those wait: myths, saints
# and these temple stories go first, and the rest of the bank is only the last resort before a missed slot.
TA_TEMPLES = {"ramappa", "padmanabhaswamy", "lepakshi", "belur_temple", "halebidu", "somanathapura", "pattadakal",
              "murudeshwar", "simhachalam_chandanam", "yaganti", "vontimitta", "srisailam_karthika", "thousand_pillar",
              "mahanandi", "kotappakonda", "bengaluru_karaga", "manu_needhi_cholan", "mysore_dasara", "hampi",
              "tr_chembai_guruvayur"}


def ta_theme(s):
    return s["kind"] in DEVOTIONAL_KINDS or s["key"] in TA_TEMPLES




def hi_devotional(lang, slot, day=None):
    day = day or dt.date.today()
    return lang == "hi" and slot == 2 and HI_DEV[0] <= day <= HI_DEV[1]


def _done_before(day):
    return {(r["key"], r["lang"]) for r in ledger()
            if r.get("status") in ("posted", "failed_check") and r.get("date", "") < str(day)}


def _focus_lang(slot, day):
    """Telugu + Tamil channel (festivals.FOCUS, owner 2026-11-28): 08:05 IST Tamil, 12:05 Telugu, 18:05 Tamil,
    20:35 Telugu (slot 3, above). The 18:05 evening slot goes to a Tamil or Kannada event or trend story when one
    is waiting, which is the only way Kannada still posts. Telugu events need no routing: pick() serves a
    language's trend stories first in any slot, and festival stories in its evening slot 3."""
    done = _done_before(day)                      # start-of-day view: every slot that day sees the same list
    want = [l for l in dict.fromkeys(festivals.evening_langs(day, done) + trends.langs_for(day, done))
            if l in ("ta", "kn")]
    if slot == 2 and want:
        return want[0]
    if slot == festivals.EXTRA_SLOT and len(want) > 1:
        return want[1]
    return {0: "ta", 1: "te", 2: "ta"}.get(slot, "ta")


def slot_lang(slot, day=None):
    day = day or dt.date.today()
    if day >= festivals.TAMIL_ONLY:              # Ajab is a Tamil channel (festivals.TAMIL_ONLY, owner 2026-12-21)
        return "ta"
    if day < EPOCH2:
        d = (day - EPOCH).days
        return "hi" if slot in (0, 2) else REGIONAL[(2 * d + (slot == 3)) % len(REGIONAL)]
    if slot == 3:
        return "te"
    if day >= festivals.FOCUS:
        return _focus_lang(slot, day)
    if slot == 2 and day < HI_OFF:
        return "hi"
    if slot == 2 and HI_DEV[0] <= day <= HI_DEV[1] and not festivals.evening_langs(day, _done_before(day)):
        return "hi"
    # From 2026-10-26 slot 0 is Kannada every day (owner): kn is the channel's record language
    # (Mysore Palace 70k, elephant 22k) but the weighted draw left it out 10-23..10-25.
    if slot == 0 and KN_DAILY <= day < KN_OFF:
        return "kn"
    # Trend languages (trends.py, 2026-11-14) without a fixed slot of their own take rotating slot 1, and slot 2
    # when no festival wants it. Start-of-day view, so every slot that day sees the same list.
    if slot in (1, 2) and day >= trends.FROM:
        own = ("kn", "te", "en") if day < KN_OFF else ("te", "en")   # languages with a fixed slot of their own
        tl = [l for l in trends.langs_for(day, _done_before(day)) if l not in own]
        if slot == 1 and tl:
            return tl[0]
        if slot == 2 and len(tl) > 1 and not (day >= HI_OFF and festivals.evening_langs(day, _done_before(day))):
            return tl[1]
    # Festival languages take the evening rotating slot (festivals.py): slot 2 gets the first language an
    # active event still has an untold story for, Kannada included (slot 0 is a morning slot). Telugu's
    # evening slot 3 picks its own events.
    if slot in (2, festivals.EXTRA_SLOT) and day >= HI_OFF:
        want = festivals.evening_langs(day, _done_before(day))   # start-of-day view: same list for every slot
        i = 0 if slot == 2 else 1
        if len(want) > i:
            return want[i]
    # Reposts of deleted Shorts in the rotating languages go first: slot 0 the oldest, slot 1 the next.
    rot = [l for k, l in redos(day) if l not in ("te", "hi", "en")]
    rot = list(dict.fromkeys(rot))
    if KN_DAILY <= day < KN_OFF:
        rot = [l for l in rot if l != "kn"]
        if len(rot) > slot - 1:
            return rot[slot - 1]                     # slot 1 the oldest repost, slot 2 the next
    elif len(rot) > slot:
        return rot[slot]
    # From 2026-10-23 the rotating slots follow katha/insights.py's language weights (our own
    # views, shrunk and clamped so every language keeps being tested). Seeded by the date, so a
    # retry the same day gets the same language; slot 1 never repeats slot 0's language.
    lw = (insights.load().get("channels", {}).get("ajab", {}) or {}).get("lang_weights") or {}
    if lw:
        w = {l: lw[l]["w"] for l in lw}
        if slot == 2:
            w.setdefault("hi", min(w.values()))
        for earlier in range(slot):                  # never repeat a language already posted earlier today
            w.pop(slot_lang(earlier, day), None)
        for l in festivals.evening_langs(day, _done_before(day))[:2]:   # ...or a festival posts this evening
            w.pop(l, None)
        if slot == 0 and day >= KN_OFF and day >= trends.FROM:      # ...or a trend story takes slot 1/2 later today
            for l in trends.langs_for(day, _done_before(day))[:2]:
                w.pop(l, None)
        for r in ledger():                           # ...including what actually posted (a festival may have
            if r.get("date") == str(day) and r.get("status") == "posted":   # taken that slot's language)
                w.pop(r.get("lang"), None)
        langs = sorted(w)
        return random.Random(f"{day}/{slot}").choices(langs, [w[l] for l in langs])[0]
    # No weights (insights.json stale, e.g. after the 11-15..11-23 Actions outage): fixed rotation, but never a
    # language an earlier slot already has today (12-01 drew kn for slots 0 and 1 on a stale file).
    taken = {slot_lang(earlier, day) for earlier in range(slot)}
    k = 2 * (day - EPOCH2).days + slot
    for i in range(len(ROTATING)):
        if ROTATING[(k + i) % len(ROTATING)] not in taken:
            return ROTATING[(k + i) % len(ROTATING)]
    return ROTATING[k % len(ROTATING)]


class StoryFailed(Exception):
    pass


ALLOW_UNVERIFIED = False


def _verified(p):
    try:
        return json.loads(p.read_text(encoding="utf-8")).get("verified", True)
    except Exception:
        return False


class ArtOut(Exception):
    """The day's free artwork is used up and this story has too few photos: tell another story now, keep this one."""


class GeminiDown(Exception):
    """The writer could not reach a model (quota, outage) - not the story's fault, so never retire it."""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", default="hi", help="language code, or 'auto' to use --slot's rotation")
    ap.add_argument("--slot", type=int, default=int(os.environ.get("KATHA_SLOT", "-1")))
    ap.add_argument("--key")
    ap.add_argument("--no-upload", action="store_true")
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--reuse", action="store_true", help="reuse script/images/voice already in the work dir")
    ap.add_argument("--out", default=str(HERE / "out"))
    a = ap.parse_args()
    if a.lang == "auto":
        if a.slot < 0:
            raise SystemExit("--lang auto needs --slot 0-3 (or KATHA_SLOT)")
        a.lang = slot_lang(a.slot)
    today = str(dt.date.today())
    if a.slot >= 0 and not a.no_upload and not os.environ.get("FORCE_POST") and any(
            r.get("date") == today and r.get("slot") == a.slot and r.get("status") == "posted" for r in ledger()):
        print(f"[katha] slot {a.slot} already posted today - nothing to do"); return
    L = LANGS[a.lang]
    waiting = []                                 # stories kept for a day with artwork (ArtOut)
    for attempt in range(6):                     # a story that fails its checks is retired; try the next one
        e = pick(a.lang, a.key, exclude=waiting, slot=a.slot)
        try:
            return produce(a, L, e, last=attempt >= 4)
        except ArtOut as err:
            print(f"[katha] {e['key']}/{a.lang} waits for a day with artwork: {err}")
            if a.key:
                raise SystemExit(1)
            waiting.append(e["key"])
        except GeminiDown as err:
            if a.key:
                raise
            global ALLOW_UNVERIFIED
            unverified = [p for p in PREWRITTEN.glob(f"{a.lang}_*.json") if not _verified(p)]
            spare = sorted(BACKUP.glob(f"{a.lang}_*.json"))
            if unverified and not ALLOW_UNVERIFIED:
                ALLOW_UNVERIFIED = True              # Claude's self-checked script beats no post
                print(f"[katha] Gemini can't write ({str(err)[:80]}) -> unverified Claude script")
            elif spare:
                ALLOW_UNVERIFIED = True              # a backup may not have had Gemini's check yet
                PREWRITTEN.mkdir(exist_ok=True)
                spare[0].rename(PREWRITTEN / spare[0].name)
                print(f"[katha] Gemini can't write ({str(err)[:80]}) -> backup script {spare[0].name}")
            else:
                raise
        except StoryFailed as err:
            print(f"[katha] {e['key']}/{a.lang} FAILED: {err}")
            if a.key or a.no_upload:
                raise SystemExit(1)
            led = ledger(); led.append(dict(key=e["key"], lang=a.lang, date=today, status="failed_check", why=str(err)[:200]))
            LEDGER.write_text(json.dumps(led, ensure_ascii=False, indent=1), encoding="utf-8")
    raise SystemExit("six stories in a row failed - see log")


def produce(a, L, e, last=False):
    print(f"[katha] {a.lang} / {e['key']} ({e['kind']})")
    work = Path(a.out) / f"{dt.date.today()}_{a.lang}_{e['key']}"; work.mkdir(parents=True, exist_ok=True)
    # Our best titles in this language so far, as style examples for the writer (katha/insights.py).
    ch = insights.load().get("channels", {}).get("en" if a.lang == "en" else "ajab", {}) or {}
    e = dict(e, proven=(ch.get("proven_titles") or {}).get(a.lang, []))
    # Festival day (festivals.festival_of, 2026-12-22): the name leads the title and fills the opening frame, and one
    # story a big day is written long (festivals.LONG_KEYS).
    fest = festivals.festival_of(e["key"], a.lang, dt.date.today())
    e = dict(e, festival=fest["event"] if fest else None, long=festivals.is_long(e["key"], a.lang))
    if e["long"]:
        print(f"[katha] long story ({festivals.LONG_SCALE}x words)")

    sources = media.wiki(e["wiki"])
    if not sources:
        raise StoryFailed("no source text")
    src = "\n\n".join(f"### {s['title']}\n{s['text']}" for s in sources)
    sj = work / "script.json"
    try:
        pre = PREWRITTEN / f"{a.lang}_{e['key']}.json"
        if a.reuse and sj.exists():
            d = json.loads(sj.read_text(encoding="utf-8")); s, chk = d["script"], d["check"]
        elif pre.exists():
            d = json.loads(pre.read_text(encoding="utf-8")); s, chk = d["script"], d["check"]
            print(f"[katha] prewritten script ({d.get('written')})")
        else:
            s, chk = write.write(e, a.lang, L, src)
    except RuntimeError as err:
        # Only a checker rejection is the story's fault. Before 2026-10-27 "all Gemini models/keys
        # exhausted" also landed here and retired good stories as failed_check.
        if not str(err).startswith("no script passed"):
            raise GeminiDown(err)
        raise StoryFailed(err)
    except Exception as err:                      # 429/5xx from the SDK
        raise GeminiDown(err)
    (work / "script.json").write_text(json.dumps(dict(script=s, check=chk), ensure_ascii=False, indent=1), encoding="utf-8")
    print("\n".join(s["sentences"]))
    rude = safepic.BAD_WORDS.search(" ".join([s["title"], s["hook_text"], s["description"]] + s["sentences"]))
    if rude:                                         # the first Meenakshi title counted her breasts (12-22)
        raise StoryFailed(f"the script says {rude.group(0)!r}: not for a family channel")
    if a.dry:
        return

    story_en = f"{e['key'].replace('_', ' ')} - " + "; ".join(s.get("claims_en", []))
    from PIL import Image
    import aiart
    sh = work / "shots.json"
    ready = HERE / "ready" / f"{a.lang}_{e['key']}"          # pictures already looked at and approved (2026-12-23)
    if a.reuse and sh.exists() or (ready / "shots.json").exists():
        d = work if a.reuse and sh.exists() else ready
        shots = json.loads((d / "shots.json").read_text(encoding="utf-8"))
        for i, c in enumerate(shots):
            c["img"] = Image.open(d / f"img_{i}.jpg").convert("RGB")
            c["checked"] = c.get("checked") or d == ready
        print(f"[katha] {len(shots)} pictures from {d.name}")
    else:
        # Illustrated character scenes first (aiart.py, owner 2026-11-23); Wikimedia when it is off or fails.
        # NOT for English (Wait, That's Real?), from 2026-11-28: its AI-illustrated Shorts 11-24..11-28 got 2-63 views
        # each (median ~20), while its real-photo Shorts that month ran 300-3,000 (median ~700; the one photo
        # fallback in that week got 1,124). AI drawings of real people (Lincoln, Galileo) read as fake to that
        # audience. Ajab's te/ta AI Shorts held their photo-era range, so Indian languages keep the illustrations.
        use_ai = aiart.enabled() and a.lang != "en"
        shots = found = None
        idol = idol_story(s) and os.environ.get("PICS") not in ("photo", "drawn")
        if a.lang == "ta" and (idol or pics_arm(e["key"], a.lang) == "photo"):
            found = media.images(e, s.get("visuals"), story_en, need=13, lines=s["sentences"], archive="ta")
            # Photos only when they show the story: the test render of 12-23 told a king and a priest with six views of one
            # tower (38% of the lines). An idol is drawn so badly that a few real photos of its temple still win.
            cov = media._coverage(found, len(s["sentences"]))
            need_n, need_cov = (REAL_MIN_PHOTOS, REAL_COVER) if e.get("real") else (MIN_PHOTOS, PHOTO_COVER)
            if idol:
                need_n, need_cov = 4, 0
            if e["key"] in festivals.keys_for(a.lang, dt.date.today()):
                need_n = max(need_n, FEST_MIN_IMAGES)            # fewer would fail the festival check below
            if len(found) >= need_n and cov >= need_cov:
                shots = found
            else:
                print(f"[katha] {len(found)} good photos showing {cov:.0%} of the lines: drawing it instead")
        if not shots and use_ai:
            shots = aiart.shots(s, e.get("kind"), a.lang, L["name"], story_en)
        if not shots and found:
            shots = found
        if not shots:
            en = a.lang == "en"
            shots = media.photos_by_line(s["photos"]) if en and s.get("photos") else []
            if len(shots) < MIN_PHOTOS_EN:
                shots = media.images(e, s.get("visuals"), story_en, need=13 if en else 8, lines=s["sentences"], archive=en)
        for i, c in enumerate(shots):
            c["img"].save(work / f"img_{i}.jpg", quality=92)
        sh.write_text(json.dumps([{k: v for k, v in c.items() if k != "img"} for c in shots], ensure_ascii=False, indent=1), encoding="utf-8")
    # Artwork gone for the day (12-22: the moustache Short ran 32 s on three photos). A story needs MIN_PHOTOS different
    # photos to go out without it, unless it is the last try for this slot.
    if a.lang != "en" and not any(c.get("ai") for c in shots) and aiart.EXHAUSTED[0] and len(shots) < (3 if last else MIN_PHOTOS):
        raise ArtOut(f"no artwork left today and only {len(shots)} photos")
    if len(shots) < 3:
        raise StoryFailed(f"only {len(shots)} usable images")
    # English shows a new photo at every cut (render.fresh_cuts): with fewer than MIN_PHOTOS_EN it is a slideshow of the
    # same picture. Wikimedia being busy is not the story's fault, so then it waits.
    if a.lang == "en" and len(shots) < (4 if last else MIN_PHOTOS_EN):
        raise (ArtOut if media.BUSY_BUDGET[0] <= 0 else StoryFailed)(f"only {len(shots)} different photos")
    if e["key"] in festivals.keys_for(a.lang, dt.date.today()) and len(shots) < FEST_MIN_IMAGES:
        raise StoryFailed(f"festival story with only {len(shots)} usable images (need {FEST_MIN_IMAGES})")

    text = " ".join(s["sentences"])
    voice = work / "voice.wav"
    for attempt in range(2):
        if a.reuse and voice.exists() and (work / "asr.json").exists():
            D = media.duration(voice); asr = json.loads((work / "asr.json").read_text(encoding="utf-8")); break
        D = media.narrate(text, voice, edge_voice=L.get("edge"))
        asr = media.asr(voice, L["whisper"])
        if asr:
            (work / "asr.json").write_text(json.dumps(asr, ensure_ascii=False), encoding="utf-8")
        sim = media.similarity(text, asr["text"]) if asr else None
        print(f"[voice] {D:.1f}s  asr-match={sim}")
        if sim is None or sim >= 0.55:
            break
    words = text.split()
    # Pause-anchored sentences first; Whisper word times drifted ~15 s on long hi/te narration.
    wt = media.sentence_word_times(s["sentences"], voice, D) or media.word_times(words, asr, D)
    total = D + 0.8
    season = season_label(e["key"], a.lang)
    if season and not fest:                          # Mandala vow series: same label everywhere, ledger included
        s = dict(s, kicker=season["kicker"], title=f"{s['title']} | {season['label']}"[:100])
        print(f"[season] {season['label']}")
    show = None if season or fest else show_label(e["key"], a.lang, kicker=s.get("kicker"))
    if a.lang == "en":
        s = dict(s, title=" ".join(_EMO.sub("", s["title"]).split()))      # English titles carry no emoji (write.TITLE_RULES)
    if show:
        s = dict(s, kicker=show["kicker"])
        print(f"[show] {show['label']}")
    if fest:
        s = dict(s, kicker=fest["name"], title=fest_title(s["title"], fest))
        print(f"[festival] title {s['title']}")
    elif a.lang != "en" and dt.date.today() >= EMOJI_LEAD_FROM:
        s = dict(s, title=emoji_lead(s["title"]))
    counts = [len(x.split()) for x in s["sentences"]]
    starts = [0.0] + [wt[sum(counts[:k])][0] for k in range(1, len(counts))]
    drawn = any(c.get("ai") for c in shots)
    # Never the same photo twice (v3): every English Short, and a Tamil one told in photos (pics_arm).
    fresh = a.lang == "en" or (a.lang == "ta" and not drawn and len(shots) >= MIN_PHOTOS)
    job = dict(L=L, sentences=s["sentences"], word_times=wt, hook_text=s["hook_text"], kicker=s["kicker"],
               # "Comment below" under a line that asks nothing is noise (viewer review, 2026-12-23)
               cta=s.get("cta") if "?" in s["sentences"][-1] else None, subscribe=L["sub"], shots=[c["img"] for c in shots], voice=voice,
               line_shots=media.line_plan(shots, len(s["sentences"])) if any(c.get("lines") for c in shots) else None,
               music=story_music(e, total, work), duration=total,
               endcard="wtr" if a.lang == "en" else "ajab",     # like + subscribe sign-off (owner, 2026-10-28)
               endcard_tag=festivals.coming_up(dt.date.today()) if a.lang == "ta" else None,
               edit="v3" if fresh else edit_variant(),     # v3 = never the same photo twice (2026-12-23)
               photo_plan=media.fresh_plan(shots, [y - x for x, y in zip(starts, starts[1:] + [total])]) if fresh else None,
               depth=depth_on(e["key"]), shot_scores=[c.get("score", 0) for c in shots],
               festival=fest["name"] if fest else None,
               cover=work / "cover.jpg",                        # shortcover.py, 2026-12-23
               shot_lines=[c.get("lines", []) for c in shots], shot_fx=[c.get("fx") for c in shots],
               hook_low=a.lang == "en")
    print(f"[render] edit {job['edit']}, depth {'on' if job['depth'] else 'off'}")
    t0 = time.time()
    mp4 = render.render(job, work / "short.mp4", work)
    print(f"[render] {mp4} in {time.time() - t0:.0f}s")
    try:                                             # nothing unsafe is ever posted (safepic.py, owner 2026-12-23)
        safepic.guard(mp4, checked=all(c.get("checked") for c in shots))
    except safepic.Unsafe as err:                    # new drawings may be fine another time; the same photos never will be
        raise (ArtOut if drawn else StoryFailed)(f"safety check: {err}")

    tags = [h.lstrip("#").strip() for h in s.get("hashtags", [])]
    desc = s["description"] + "\n\n🔔 " + L["sub"] + "\n\n" + " ".join("#" + t.replace(" ", "") for t in tags[:5]) + "\n\n" + credits(sources, shots)
    film, same_story = film_for(a.lang, e["key"])        # the film on this Short's own story first (films.py)
    call = FILM_CALL.get(a.lang, "Full story") if same_story else FILM_ALSO.get(a.lang, "Watch next")
    film_line = f"🎬 {call}: {film['title']}\n▶ https://youtu.be/{film['video_id']}" if film else ""
    if film_line:
        desc = film_line + "\n\n" + desc
    meta = dict(title=s["title"], description=desc, tags=tags + ["shorts", L.get("channel", (L["brand"] if a.lang == "ta" else "ajab gajab",))[0].lower(), L["name"]], lang=a.lang,
                comment=(f"{season['label']} 🙏\n{SERIES[a.lang]['chant']}\n\n" if season else
                         f"{show['label']}{' 🙏' if a.lang == 'ta' else ''}\n{'' if a.lang == 'en' and '?' in s['sentences'][-1] else show['chant']}".rstrip() + "\n\n" if show else "")
                        + s["sentences"][-1] + ("\n\n" + film_line if film_line else "") + "\n\n🔔 " + L["sub"],
                season=bool(season), show=show["playlist"] if show else None,
                synthetic=any(c.get("ai") for c in shots))      # YouTube's altered/synthetic disclosure for AI art
    import ytcaptions
    meta["captions"] = ytcaptions.sentence_cues(s["sentences"], wt); meta["guarded"] = True
    meta["cover"] = str(work / "cover.jpg")
    (work / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    if a.no_upload:
        return
    local = HERE.parent.parent / L["channel"][1] if L.get("channel") else HERE.parent / "CHANNEL_Ajab_Gajab_Facts_CONFIG.json"
    cfg = os.environ.get("CHANNEL_CONFIG") or local.read_text()
    vid = upload(mp4, meta, cfg)
    print(f"[upload] https://youtube.com/shorts/{vid}")
    # Same file to the Ajab Gajab Stories Facebook Page (katha/fb.py: slots 1 and 3 only, never raises).
    # The caption keeps the Wikimedia credits and drops YouTube's subscribe line.
    import fb
    fb.post_reel(mp4, s["title"] + "\n\n" + s["description"] + "\n\n"
                 + " ".join("#" + t.replace(" ", "") for t in tags[:5]) + "\n\n" + credits(sources, shots),
                 slot=a.slot, lang=a.lang)
    led = ledger()
    led.append(dict(key=e["key"], lang=a.lang, date=str(dt.date.today()), utc=dt.datetime.now(dt.timezone.utc).strftime("%H:%M"),
                    status="posted", video_id=vid, title=s["title"], seconds=round(total, 1),
                    slot=a.slot if a.slot >= 0 else None, edit=job["edit"], depth=job["depth"],
                    captions=meta.get("captioned", False),
                    cover=meta.get("covered", False),
                    title_style=("fest_lead" if fest else
                                 "emoji_lead" if s["title"][:1] and _EMO.match(s["title"]) else
                                 "emoji_end" if _EMO.search(s["title"]) else "plain"),
                    festival=fest["event"] if fest else None, long=e["long"] or None,
                    show=(show or {}).get("name"), photos=None if drawn else len(shots),
                    pics="drawn" if drawn else "photo", pics_arm=("idol" if idol_story(s) else pics_arm(e["key"], a.lang)) if a.lang == "ta" else None,
                    real=bool(e.get("real")) if a.lang == "ta" else None))
    LEDGER.write_text(json.dumps(led, ensure_ascii=False, indent=1), encoding="utf-8")
    (PREWRITTEN / f"{a.lang}_{e['key']}.json").unlink(missing_ok=True)
    (BACKUP / f"{a.lang}_{e['key']}.json").unlink(missing_ok=True)


if __name__ == "__main__":
    main()

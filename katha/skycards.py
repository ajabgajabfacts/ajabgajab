"""skycards.py: dated sky Shorts for Wait, That's Real?: "five nights to look up this month", about 25 seconds.

Why (2027-01-01): this channel's stories all stop at about 1,000 views and bring no subscribers. Of 507 English sky Shorts with a
date in them, posted 2026-12-08..29 and counted with their flops, a LIST of dates beat the same channel's usual Short on 65 of
81 channels (x2.2); on channels under 2,000 subscribers 21% of them passed 10,000 views. One event alone did less (x1.4), and
eclipse-only ones nothing. 16-30 seconds did best. The look and the words are ours, the photos are NASA's own (the ring eclipse is a CC0 one).

What keeps them honest: every event names the sites that print it, and check() works each one out again from the orbits (ephem):
a full moon, how close the Moon passes, an opposition, an eclipse. A card with one doubtful event is refused. No AI writes here.

    python katha/skycards.py --check                     works every event out again, draws nothing
    python katha/skycards.py --card january --no-upload  renders out/sky_<key>.mp4
    python katha/skycards.py                             posts the card that is due, once
"""
import argparse, asyncio, datetime as dt, json, math, os, subprocess, sys, tempfile, wave
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from chant import SR, FPS, _bell, _pcm, _say, room

LEDGER, PHOTOS = HERE / "sky_ledger.json", HERE / "sky_photos"
W, H = 1080, 1920
VOICE = "en-US-AndrewMultilingualNeural"                      # the channel's own fallback voice
PAGES = {
    "earthsky": "https://earthsky.org/astronomy-essentials/visible-planets-tonight-mars-jupiter-venus-saturn-mercury/",
    "earthsky_meteors": "https://earthsky.org/astronomy-essentials/earthskys-meteor-shower-guide/",
    "seasky": "https://www.seasky.org/astronomy/astronomy-calendar-2027.html",
    "tad_moon": "https://www.timeanddate.com/astronomy/moon/super-full-moon.html",
    "tad_eclipse": "https://www.timeanddate.com/eclipse/2027",
    "tad_meteors": "https://www.timeanddate.com/astronomy/meteor-shower/quadrantids.html",
    "nasa_eclipse": "https://eclipse.gsfc.nasa.gov/SEdecade/SEdecade2021.html",
    "nasa_meteors": "https://science.nasa.gov/solar-system/meteors-meteorites/quadrantids/",
}
# photo: (subject's place across and down, 0-1; its zoom)
PICS = {"meteor": (.60, .42, 1.0), "redmoon": (.445, .42, 1.0), "supermoon": (.50, .47, 1.0), "moon": (.49, .43, 1.25), "jupiter": (.40, .5, 1.0),
        "mars": (.5, .5, 1.1), "venus": (.5, .5, .92), "saturn": (.5, .5, 1.12), "total": (.5, .5, 1.05),
        "ring": (.612, .368, 2.6), "mercury": (.5, .5, .95)}


def E(day, name, when, line, say, pic, sky, *printed):
    return dict(day=day, name=name, when=when, line=line, say=say, pic=pic, sky=sky, printed=printed)


MOON22 = E("2027-01-22", "SUPERMOON", "ALL NIGHT", "the closest full Moon of 2027", "January twenty-second. The closest full Moon of the whole year.",
           "supermoon", ("full", 357700), "earthsky", "seasky", "tad_moon")
JUP23 = E("2027-01-23", "MOON MEETS JUPITER", "AFTER DARK", "the bright dot beside the Moon", "January twenty-third. See a bright dot beside the Moon? That's Jupiter.",
          "jupiter", ("near", "Jupiter", 1.6), "earthsky", "+ephem")
RING = E("2027-02-06", "RING OF FIRE", "CHILE & ARGENTINA", "the Sun becomes a ring", "February sixth. A ring of fire eclipse, over Chile and Argentina.",
         "ring", ("eclipse",), "nasa_eclipse", "tad_eclipse", "seasky")
JUPOP = E("2027-02-10", "JUPITER AT ITS BRIGHTEST", "ALL NIGHT", "binoculars show its moons", "February tenth. Jupiter at its brightest. Binoculars will show you its moons.",
          "jupiter", ("opposition", "Jupiter"), "seasky", "+ephem")
MARSOP = E("2027-02-19", "MARS AT ITS BRIGHTEST", "ALL NIGHT", "at its best for 2027", "February nineteenth. Mars, as close and bright as it gets this year.",
           "mars", ("opposition", "Mars"), "seasky", "+ephem")
CARDS = [
    dict(key="january", post="2027-01-01", last="2027-01-02", kicker="JANUARY 2027", head=("5 NIGHTS", "TO LOOK UP"), say="Five nights to look up this January.", pic="redmoon",
         title="5 Nights to Look Up in January 2027 🌕 Save These Dates #space #moon #shorts",
         events=[E("2027-01-03", "VENUS AT ITS BEST", "BEFORE SUNRISE", "look east, you can't miss it", "January third. Before sunrise, look east. That blazing light is Venus.",
                   "venus", ("elongation", "Venus"), "earthsky", "seasky"),
                 E("2027-01-04", "SHOOTING STARS", "BEFORE DAWN", "the Quadrantid meteors peak", "January fourth. Shooting stars before dawn, and hardly any Moon to spoil them.",
                   "meteor", ("dark", 25), "earthsky_meteors", "seasky", "tad_meteors", "nasa_meteors"),
                 E("2027-01-14", "MOON BY SATURN", "AFTER SUNSET", "the steady light near the Moon", "January fourteenth. The steady light near the Moon is Saturn.",
                   "saturn", ("near", "Saturn", 7), "earthsky", "+ephem"),
                 MOON22, JUP23]),
    dict(key="year", post="2027-01-06", last="2027-01-09", kicker="THE SKY IN 2027", head=("5 DATES", "TO SAVE"), say="Five dates to save for the sky in twenty twenty-seven.", pic="total",
         title="5 Sky Dates to Save in 2027 🌑 The Last One Is Huge #space #eclipse #shorts",
         events=[MOON22, RING, JUPOP, MARSOP,
                 E("2027-08-02", "TOTAL SOLAR ECLIPSE", "SPAIN TO EGYPT", "the longest left this century", "And August second. Day turns to night from Spain to Egypt. The longest total eclipse left this century.",
                   "total", ("eclipse",), "nasa_eclipse", "tad_eclipse")]),
    dict(key="three_nights", post="2027-01-19", last="2027-01-21", kicker="THIS WEEK", head=("3 NIGHTS", "IN A ROW"), say="Look up three nights in a row this week.", pic="redmoon",
         title="Look Up 3 Nights in a Row This Week 🌕 January 22, 23, 24 #moon #space #shorts",
         events=[MOON22, JUP23, E("2027-01-24", "MOON AND MARS", "LATE EVENING", "the orange dot near the Moon", "And January twenty-fourth. The orange dot near the Moon is Mars.",
                                  "mars", ("near", "Mars", 6.5), "earthsky", "+ephem")]),
    dict(key="february", post="2027-01-31", last="2027-02-02", kicker="FEBRUARY 2027", head=("5 DATES", "TO LOOK UP"), say="Five dates to look up this February.", pic="ring",
         title="5 Dates to Look Up in February 2027 🔴 Mars, Jupiter and a Ring of Fire #space #shorts",
         events=[E("2027-02-03", "SPOT MERCURY", "AFTER SUNSET", "low in the west", "February third. Right after sunset, low in the west, try to catch Mercury.",
                   "mercury", ("elongation", "Mercury"), "seasky", "+ephem"),
                 RING, JUPOP, MARSOP,
                 E("2027-02-20", "FULL SNOW MOON", "ALL NIGHT", "the last supermoon of the winter", "And February twentieth. A full Moon, and the last supermoon of the winter.",
                   "moon", ("full", 364000), "seasky", "tad_moon")]),
]


# ── the facts ───────────────────────────────────────────────────────────────
def _day(ev):
    return dt.date.fromisoformat(ev["day"])


def computed(ev):
    """What the orbits say about this event: None if they agree with the card, else the problem."""
    import ephem
    d = _day(ev); kind, *arg = ev["sky"]
    noon = ephem.Date(dt.datetime(d.year, d.month, d.day, 17))                  # noon in New York, the middle of our viewers' day
    span = [ephem.Date(noon + h / 24) for h in range(-96, 97)]
    sep = lambda a, b: math.degrees(ephem.separation((a.a_ra, a.a_dec), (b.a_ra, b.a_dec)))
    deep = lambda a, b: math.degrees(ephem.separation((a.g_ra, a.g_dec), (b.g_ra, b.g_dec)))
    if kind == "full":
        t = min(span, key=lambda t: -ephem.Moon(t).phase); km = ephem.Moon(t).earth_distance * ephem.meters_per_au / 1000
        return None if abs(t - noon) < .75 and km < arg[0] else f"full {t}, {km:.0f} km"
    if kind == "near":
        P = getattr(ephem, arg[0]); t = min(span, key=lambda t: sep(ephem.Moon(t), P(t))); s = sep(ephem.Moon(t), P(t))
        return None if abs(t - noon) < .75 and s < arg[1] else f"closest {t}, {s:.1f} degrees"
    if kind == "elongation":
        P = getattr(ephem, arg[0]); t = max(span, key=lambda t: abs(float(P(t).elong)))
        return None if abs(t - noon) < 1.3 else f"greatest {t}"
    if kind == "opposition":
        P = getattr(ephem, arg[0]); t = max(span, key=lambda t: abs(float(P(t).elong)))
        return None if abs(t - noon) < 1.3 else f"opposite the Sun {t}"
    if kind == "dark":
        p = ephem.Moon(ephem.Date(noon - 9 / 24)).phase                         # before dawn in America
        return None if p < arg[0] else f"Moon {p:.0f}% lit"
    if kind == "eclipse":                                       # seen from the Earth's centre, Moon and Sun within 1.5 degrees at new moon
        t = min(span, key=lambda t: deep(ephem.Moon(t), ephem.Sun(t))); s = deep(ephem.Moon(t), ephem.Sun(t))
        return None if abs(t - noon) < .75 and s < 1.5 else f"closest {t}, {s:.2f} degrees"
    return f"unknown kind {kind}"


def check(c):
    bad = []
    for ev in c["events"]:
        sites = {("ephem" if p == "+ephem" else PAGES[p].split("/")[2].removeprefix("www.")) for p in ev["printed"]}
        if len(sites) < 2:
            bad.append(f"{ev['name']}: fewer than two sources")
        why = computed(ev)
        if why:
            bad.append(f"{ev['day']} {ev['name']}: our own sum says {why}")
        month = ("January", "February", "March", "April", "May", "June", "July", "August")[_day(ev).month - 1]
        if month not in ev["say"] or ORD[_day(ev).day] not in ev["say"]:
            bad.append(f"{ev['name']}: the voice says another date")
        if not (PHOTOS / f"{ev['pic']}.jpg").exists():
            bad.append(f"no photo {ev['pic']}")
    days = [e["day"] for e in c["events"]]
    if days != sorted(days) or not c["post"] <= c["last"] < days[0]:
        bad.append("dates out of order, or it would post after the first event")
    return bad


ORD = {i: w for i, w in enumerate("x first second third fourth fifth sixth seventh eighth ninth tenth eleventh twelfth thirteenth fourteenth fifteenth sixteenth "
                                  "seventeenth eighteenth nineteenth twentieth twenty-first twenty-second twenty-third twenty-fourth twenty-fifth twenty-sixth "
                                  "twenty-seventh twenty-eighth twenty-ninth thirtieth thirty-first".split())}


def short(ev):
    return _day(ev).strftime("%b ").upper() + str(_day(ev).day)


# ── sound ───────────────────────────────────────────────────────────────────
def sound(c, work, seed):
    import genmusic
    lines = [(c["say"], "open")] + [(e["say"], i) for i, e in enumerate(c["events"])] + [("Screenshot this list, so you don't miss them.", "list")]

    async def go():
        gate = asyncio.Semaphore(3)                              # the free voice refuses too many at once

        async def one(i, t):
            async with gate:
                await _say(t, VOICE, "+14%", 0, work / f"s{i}.mp3")
        await asyncio.gather(*[one(i, t) for i, (t, _) in enumerate(lines)])
    asyncio.run(go())
    at, marks, parts = .15, [], []
    for i, (t, cue) in enumerate(lines):
        x = _pcm(work / f"s{i}.mp3"); marks.append((round(at, 2), cue)); parts.append((at, x)); at += len(x) / SR + .14
    secs = at + 1.5; n = int(secs * SR); mix = np.zeros((n, 2))

    def put(x, t, g=1.):
        i = int(t * SR); x = x[:max(0, n - i)]; mix[i:i + len(x)] += x[:, None] * g
    rng = np.random.default_rng(seed)
    for t, x in parts:
        put(x * (.5 / max(1e-3, np.sqrt(np.mean(x ** 2)) * 4)), t)
    for t, cue in marks[1:]:                                     # a soft whoosh into each new sky, and a bell on the list
        m = int(.34 * SR); w = np.convolve(rng.standard_normal(m), np.ones(40) / 40, "same") * np.hanning(m)
        put(w * .22, max(0, t - .26))
        if cue == "list":
            put(_bell(660, .08), t - .05)
    bed = Path(genmusic.generate(work / "bed.wav", secs + 1, seed=seed, mood="wonder"))
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(bed), "-t", f"{secs:.3f}", "-ar", str(SR), "-ac", "2", "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    b = np.frombuffer(raw, np.int16).reshape(-1, 2).astype(np.float64)[:n] / 32768
    mix[:len(b)] += b * (.030 / max(1e-4, np.sqrt(np.mean(b ** 2))))
    m = int(.5 * SR); mix[-m:] *= np.linspace(1, 0, m)[:, None]; mix /= max(1e-6, np.abs(mix).max() / .9)
    a, out = work / "raw.wav", work / "sky.wav"
    with wave.open(str(a), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(a), "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", str(SR), str(out)], check=True)
    return out, secs, marks, lines


# ── picture ─────────────────────────────────────────────────────────────────
def video(c, wav, secs, marks, out):
    import render
    from langs import LANGS
    L = LANGS["en"]; evs = c["events"]; n = len(evs); YEL = (255, 222, 40)

    def text(words, size, maxw, color=(255, 255, 255), stroke=8, glow=None):
        while size > 26 and render.font(L, size).getlength(words) > maxw:
            size -= 3
        return render.text_rgba(words.split(), render.font(L, size), maxw + 80, color=color, stroke=stroke, glow=glow)
    pics = {}

    def pic(name):
        if name not in pics:
            im = np.array(Image.open(PHOTOS / f"{name}.jpg").convert("RGB")); fx, fy, z = PICS[name]; h, w = im.shape[:2]
            s = max(W / w, H / h) * 1.02 if name in ("meteor", "redmoon") else W / w * 1.02 * z     # a globe on black sits whole in the frame
            pics[name] = (im, fx * w, fy * h, s)
        return pics[name]
    cuts = [(0., c["pic"])] + [(t - .12, evs[q]["pic"]) for t, q in marks if isinstance(q, int)] + [(marks[-1][0] - .12, c["pic"])]
    ends = [t for t, _ in cuts[1:]] + [secs]

    def shot(k, t):
        im, cx, cy, s0 = pic(cuts[k][1]); u = (t - cuts[k][0]) / max(.1, ends[k] - cuts[k][0]); s = s0 * (1 + .09 * u); h, w = im.shape[:2]
        x = float(np.clip(cx - W / 2 / s, 0, w - W / s)) if w * s > W else cx - W / 2 / s
        y = float(np.clip(cy - 880 / s, 0, h - H / s)) if h * s > H else cy - 880 / s
        return cv2.warpAffine(im, np.float32([[s, 0, -x * s], [0, s, -y * s]]), (W, H), flags=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    yy = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    dark = np.clip(.42 + yy / .30, 0, 1) * np.clip(.30 + (1 - yy) / .34, 0, 1)           # behind the words, top and bottom
    brand = render.pill(L["brand"], render.font(L, 32), (12, 16, 34), fg=(210, 224, 255), padx=26, pady=12)
    head = [text(c["kicker"], 74, 900, (255, 255, 255), 8), text(c["head"][0], 230, 980, YEL, 15), text(c["head"][1], 150, 980, (255, 255, 255), 12)]
    cards = []
    for i, e in enumerate(evs):
        cards.append(dict(day=text(short(e), 250, 980, YEL, 16), wk=render.pill(_day(e).strftime("%A").upper() + "  ·  " + e["when"], render.font(L, 46), (255, 255, 255), fg=(16, 20, 44), padx=30, pady=16),
                          name=text(e["name"], 128, 900, (255, 255, 255), 12), line=text(e["line"], 62, 880, (190, 226, 255), 7)))
    rows, hh = [], 176
    for e in evs:
        im = Image.new("RGBA", (900, hh - 18), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, 899, hh - 19), 26, fill=(10, 14, 36, 225), outline=(120, 150, 230, 255), width=3)
        d.text((150, (hh - 18) / 2), short(e), font=render.font(L, 76), fill=YEL, anchor="mm")
        size = 54
        while render.font(L, size).getlength(e["name"].title()) > 560:
            size -= 2
        d.text((306, (hh - 18) / 2 - 28), e["name"].title().replace("'S", "'s"), font=render.font(L, size), fill=(255, 255, 255), anchor="lm"); d.text((306, (hh - 18) / 2 + 34), e["when"].lower() if "&" not in e["when"] and " TO " not in e["when"] else e["when"].title().replace(" To ", " to "), font=render.font(L, 40), fill=(160, 196, 255), anchor="lm")
        rows.append(np.array(im))
    top = text("SCREENSHOT THIS", 120, 960, YEL, 12); sub = render.pill("Subscribe: next month's list comes here", render.font(L, 40), (255, 222, 40), padx=30, pady=16)
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-i", str(wav), "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
    ease = lambda x: 1 - (1 - min(1., max(0., x))) ** 3
    for q in range(int(secs * FPS)):
        t = q / FPS; k = max(i for i in range(len(cuts)) if t >= cuts[i][0]); ph = shot(k, t).astype(np.float32); u = t - cuts[k][0]
        if k and u < .18:
            ph = ph * (u / .18) + shot(k - 1, cuts[k][0]).astype(np.float32) * (1 - u / .18)
        last = k == n + 1
        fr = np.clip(ph * (dark if not last else .42), 0, 255).astype(np.uint8)
        render.blit(fr, brand, W / 2, 130)
        if k == 0:
            for im, y, g in zip(head, (255, 1290, 1480), (0, .02, .05)):           # all there on the first frame, with one small beat
                render.blit(fr, im, W / 2 - (20 if y > 1000 else 0), y, scale=1 + .05 * max(0., 1 - abs(t - .3 - g) / .16))
        elif not last:
            o = cards[k - 1]; a = ease(u / .28)
            render.blit(fr, o["day"], W / 2, 300, alpha=a, scale=1 + .12 * (1 - a)); render.blit(fr, o["wk"], W / 2, 462, alpha=ease((u - .08) / .28))
            render.blit(fr, o["name"], 520, 1340 + 40 * (1 - ease((u - .1) / .3)), alpha=ease((u - .1) / .3)); render.blit(fr, o["line"], 520, 1462, alpha=ease((u - .2) / .3))
            for i in range(n):
                x = int(520 + (i - (n - 1) / 2) * 54); cv2.circle(fr, (x, 1556), 15, (255, 222, 40) if i < k else (92, 104, 140), -1, cv2.LINE_AA)
        else:
            render.blit(fr, top, W / 2, 285, scale=1 + .02 * math.sin(t * 5)); y0 = 440 + (5 - n) * hh / 2
            for i, im in enumerate(rows):
                a = ease((u - .05 * i) / .22); render.blit(fr, im, 520 + 70 * (1 - a), y0 + hh * i + hh / 2, alpha=a)
            render.blit(fr, sub, 520, y0 + hh * n + 62, alpha=ease((u - .5) / .3))
        p.stdin.write(fr.tobytes())
    p.stdin.close()
    if p.wait():
        raise RuntimeError("ffmpeg failed")
    return sorted({x for _, x in cuts})


# ── posting ─────────────────────────────────────────────────────────────────
def ledger():
    return json.loads(LEDGER.read_text(encoding="utf-8")) if LEDGER.exists() else []


def describe(c, used):
    cred = json.loads((PHOTOS / "credits.json").read_text(encoding="utf-8"))
    sites = sorted({PAGES[p].split("/")[2].removeprefix("www.") for e in c["events"] for p in e["printed"] if p in PAGES})
    return ("\n".join(f"{_day(e).strftime('%A, %B ')}{_day(e).day}: {e['name'].title()} ({e['when'].lower()}), {e['line']}" for e in c["events"])
            + "\n\nDates are for North America; in Europe and Asia some fall a few hours later. Never look at the Sun without eclipse glasses."
            + "\n\nSave this, and subscribe for next month's list.\n\n"
            + "Checked against: " + ", ".join(sites) + ", and our own calculation.\nThe voice is computer-made. The photos are real, from earlier years:\n"
            + "\n".join(f"{cred[f + '.jpg']['title']}: {cred[f + '.jpg']['by']}" for f in used)
            + "\n\n#space #moon #nightsky #astronomy #shorts")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--card", choices=[c["key"] for c in CARDS]); ap.add_argument("--check", action="store_true")
    ap.add_argument("--no-upload", action="store_true"); ap.add_argument("--out", default=str(HERE / "out"))
    a = ap.parse_args()
    now = dt.datetime.now(dt.timezone.utc); today = str(now.date()); led = ledger()
    if a.check:
        bad = {c["key"]: check(c) for c in CARDS}
        for c in CARDS:
            print(f"[sky] {c['post']} {c['key']}: {bad[c['key']] or 'ok'} ({len(c['events'])} events)")
        sys.exit(any(bad.values()))
    if a.card:
        c = next(x for x in CARDS if x["key"] == a.card)
    else:
        done = {r["key"] for r in led}
        c = next((x for x in CARDS if x["post"] <= today <= x["last"] and x["key"] not in done), None)
        if not c or any(r["date"] == today for r in led):
            print(f"[sky] nothing to post ({today})"); return
        if not a.no_upload and not room(now):
            print("[sky] no YouTube quota left today"); return
    bad = check(c)
    if bad:
        print(f"::error::[sky] {c['key']} is not posted: {'; '.join(bad)}"); sys.exit(1)
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True); mp4 = out / f"sky_{c['key']}.mp4"
    with tempfile.TemporaryDirectory() as td:
        wav, secs, marks, lines = sound(c, Path(td), seed=40 + CARDS.index(c))
        used = video(c, wav, secs, marks, mp4)
    print(f"[sky] {mp4} {secs:.1f} s | {' / '.join(t for t, _ in lines)}")
    import safepic
    safepic.guard(mp4)                                       # nothing unsafe is ever posted (owner, 2026-12-23)
    desc = describe(c, used)
    if a.no_upload:
        print(c["title"] + "\n" + desc); return
    import make
    meta = dict(title=c["title"], description=desc, tags=["space", "night sky", "moon", "astronomy", "2027", "shorts"], lang="en", synthetic=False, guarded=True)
    vid = make.upload(mp4, meta, os.environ["CHANNEL_CONFIG"])
    led.append(dict(key=c["key"], date=today, utc=now.strftime("%H:%M"), video_id=vid, title=c["title"], seconds=round(secs, 1)))
    LEDGER.write_text(json.dumps(led, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"[sky] posted https://youtube.com/shorts/{vid}")


if __name__ == "__main__":
    main()

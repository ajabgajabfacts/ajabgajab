"""when.py: "when is it?" date cards for the Tamil channel: a festival's date, weekday and star time in about 10 seconds.

Why (owner approved 2027-01-01): of 237 Tamil festival-date Shorts posted in December 2026 by 138 channels, these beat the
same channel's usual Short on 32 of 43 channels (x1.8), and the ones of 12 s or less did best (x2.7, half passed 10,000 views).

What keeps them honest: when_events.py holds each date with the sites that print it, and check() refuses a card unless two
different sites agree and our own sky.py agrees on every tithi or star time. The card and the voice are both made from those
checked values, so they cannot say different things. No AI writes anything here.

    python katha/when.py --check                          checks every event, draws nothing
    python katha/when.py --event pongal_days --no-upload  renders out/when_<key>.mp4
    python katha/when.py                                  posts today's card, once
"""
import argparse, asyncio, datetime as dt, json, os, subprocess, sys, tempfile, wave
from pathlib import Path
from urllib.parse import parse_qs, urlparse

import cv2
import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import sky
from chant import SR, FPS, WOMEN, _bell, _pcm, _say, room
from when_events import EVENTS, PAGES, PICS

LEDGER = HERE / "when_ledger.json"
W, H = 1080, 1920
MONTH = {1: ("ஜனவரி", "ஜன"), 2: ("பிப்ரவரி", "பிப்"), 3: ("மார்ச்", "மார்"), 4: ("ஏப்ரல்", "ஏப்"), 5: ("மே", "மே"), 6: ("ஜூன்", "ஜூன்"),
         7: ("ஜூலை", "ஜூலை"), 8: ("ஆகஸ்ட்", "ஆக"), 9: ("செப்டம்பர்", "செப்"), 10: ("அக்டோபர்", "அக்"), 11: ("நவம்பர்", "நவ"), 12: ("டிசம்பர்", "டிச")}
DAY = ["திங்கள்", "செவ்வாய்", "புதன்", "வியாழன்", "வெள்ளி", "சனி", "ஞாயிறு"]
SAY_DAY = ["திங்கட்", "செவ்வாய்க்", "புதன்", "வியாழக்", "வெள்ளிக்", "சனிக்", "ஞாயிற்றுக்"]
ONES = ["", "ஒன்று", "இரண்டு", "மூன்று", "நான்கு", "ஐந்து", "ஆறு", "ஏழு", "எட்டு", "ஒன்பது", "பத்து", "பதினொன்று", "பன்னிரண்டு", "பதிமூன்று",
        "பதினான்கு", "பதினைந்து", "பதினாறு", "பதினேழு", "பதினெட்டு", "பத்தொன்பது"]
TENS = {2: ("இருபது", "இருபத்"), 3: ("முப்பது", "முப்பத்"), 4: ("நாற்பது", "நாற்பத்"), 5: ("ஐம்பது", "ஐம்பத்")}
JOIN = ["", "தொன்று", "திரண்டு", "து மூன்று", "து நான்கு", "தைந்து", "தாறு", "தேழு", "தெட்டு", "தொன்பது"]
QUICK = .46                                      # seconds a row stays lit on a "quick" card
NOTE = "திருக்கணித பஞ்சாங்கம் · கோயில் நேரம் மாறலாம்"


# ── the facts ───────────────────────────────────────────────────────────────
def _at(iso):
    return dt.datetime.fromisoformat(iso if "T" in iso else iso + "T12:00").replace(tzinfo=sky.IST)


def _who(page):
    """Whose page it is: the site, or the video for a YouTube source (each is somebody else's)."""
    u = urlparse(PAGES[page])
    return u.path if "youtube" in u.netloc else u.netloc.removeprefix("www.")


def facts(ev):
    vals = [r[1] for r in ev["rows"]] + [ev.get("leaf")]
    return [f for v in vals for f in (v if isinstance(v, tuple) else (v,)) if isinstance(f, dict)]


def check(ev):
    """What is wrong with this event's facts ([] = fit to show)."""
    bad = []
    for f in facts(ev):
        show = _at(f["show"])
        if len({_who(p) for p in f["printed"]}) < 2:
            bad.append(f"{f['show']}: fewer than two sources")
        for p, v in f["printed"].items():
            if ("T" in v) != ("T" in f["show"]) or abs((_at(v) - show).total_seconds()) > 300:
                bad.append(f"{f['show']}: {p} prints {v}")
        if f["sky"] and f["sky"][0] == "on":                     # a day, not a clock time: is the right star, tithi or sign up at that hour?
            for kind, value, hour in f["sky"][1]:
                got = sky.KINDS[kind][0](dt.datetime.fromisoformat(f"{f['show']}T{hour}").replace(tzinfo=sky.IST))
                if int(got) != value:
                    bad.append(f"{f['show']}: our own sky has {kind} {got:.2f} at {hour}, not {value}")
        elif f["sky"]:
            kind, value = f["sky"]
            off = abs((sky.sunrise(show.date()) - show).total_seconds()) / 60 if kind == "sunrise" else sky.off_by(kind, value, show)
            if off > 6:
                bad.append(f"{f['show']}: our own sum is {off:.0f} min away")
        elif ev.get("times") and "T" in f["show"]:
            bad.append(f"{f['show']}: a tithi or star time with no sky check")
    if not ev["post"] <= ev["last"] <= max(f["show"] for f in facts(ev))[:10]:
        bad.append("posting days are out of order")
    missing = [p for p in {ev["pic"], ev.get("pic2", ev["pic"])} | {r[2] for r in ev["rows"] if len(r) > 2 and r[2]} if not (HERE / PICS[p][0]).exists()]
    return bad + [f"no picture {p}" for p in missing]


def num(n):
    return ONES[n] if n < 20 else TENS[n // 10][0] if n % 10 == 0 else TENS[n // 10][1] + JOIN[n % 10]


def part(t):
    return ("நள்ளிரவு" if t.hour < 3 else "அதிகாலை" if t.hour < 6 else "காலை" if t.hour < 12 else "பிற்பகல்" if t.hour < 15
            else "மாலை" if t.hour < 19 else "இரவு")


def clock(t):
    return f"{part(t)} {(t.hour - 1) % 12 + 1}:{t.minute:02d}"


def spoken(t):                                   # 10:24 -> "காலை பத்து இருபத்து நான்கு"
    h, m = (t.hour - 1) % 12 + 1, t.minute                     # within 5 minutes of the hour it says "about": the card has the minute
    return f"{part(t)} " + (num(h) if m < 2 else f"சுமார் {num(h)}" if m <= 5 else f"{num(h)} {num(m)}")


def short_day(t):
    return f"{MONTH[t.month][1]} {t.day} {DAY[t.weekday()]}"


def say_day(t):
    return f"{MONTH[t.month][0]} {num(t.day)}, {SAY_DAY[t.weekday()]}கிழமை"


# ── sound ───────────────────────────────────────────────────────────────────
def script(ev):
    """[(words, cue)]. cue: 'open', 'leaf', 'rows', a row number, or 'end'."""
    out = [(ev["say"], "open")]
    if ev.get("quick"):
        out.append((ev["say2"], "end"))
    elif ev["card"] == "list":
        month = None
        for i, (_, f, _, called) in enumerate(ev["rows"]):
            t = _at(f["show"])
            out.append((f"{called}, {MONTH[t.month][0] + ' ' if t.month != month else ''}{num(t.day)}", i))     # the month once
            month = None if ev.get("months") else t.month     # ("eleven days, twelve" means nothing: there it is said each time)
    else:
        out.append((say_day(_at(ev["leaf"]["show"])) + "!", "leaf"))
        ts = [spoken(_at(f["show"])) for v in (r[1] for r in ev["rows"]) for f in (v if isinstance(v, tuple) else (v,)) if isinstance(f, dict)]
        out.append((ev["say2"].format(*[x + " மணிக்கு" if "தொடங்குது" in ev["say2"] else x + " மணி" for x in ts]), "rows"))
    return out


def sound(ev, work, seed):
    import musiclib
    lines = script(ev); rate = ("+28%" if len(lines) > 6 else "+18%") if ev["card"] == "list" else "+6%"

    async def go():
        await asyncio.gather(*[_say(t, WOMEN[0], rate, 2, work / f"s{i}.mp3") for i, (t, _) in enumerate(lines)])
    asyncio.run(go())
    at, marks, parts = .25, [], []
    for i, (t, cue) in enumerate(lines):
        x = _pcm(work / f"s{i}.mp3"); marks.append((round(at, 2), cue)); parts.append((at, x))
        at += len(x) / SR + (.30 if cue in ("open", "leaf") else .05)
    if ev.get("quick"):                                      # the rows light up by themselves, and the last line is said as they end
        n = len(ev["rows"]); last = .9 + QUICK * (n - 1); parts[1] = (max(at - len(parts[1][1]) / SR, last - 1.), parts[1][1])
        marks = [marks[0]] + [(round(.9 + QUICK * i, 2), i) for i in range(n)]; at = max(parts[1][0] + len(parts[1][1]) / SR, last + .3) - .6
    secs = at + (1.6 if ev["card"] == "list" else 2.2); n = int(secs * SR); mix = np.zeros((n, 2))

    def put(x, t, g=1.):
        i = int(t * SR); x = x[:max(0, n - i)]; mix[i:i + len(x)] += x[:, None] * g
    rng = np.random.default_rng(seed)
    for t, x in parts:
        put(x * (.5 / max(1e-3, np.sqrt(np.mean(x ** 2)) * 4)), t)
    for t, cue in marks:
        if cue in ("open", "leaf"):
            put(_bell(620 if cue == "open" else 780, .10), max(0, t - .1))
        if cue != "open":                                    # a page turning
            m = int(.16 * SR); put(np.diff(rng.standard_normal(m + 1)) * np.hanning(m) * .035, max(0, t - .12))
    bed = musiclib.bed(work / "bed.wav", secs + 1, seed)
    if bed:
        raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(bed), "-t", f"{secs:.3f}", "-ar", str(SR), "-ac", "2", "-f", "s16le", "-"],
                             capture_output=True, check=True).stdout
        b = np.frombuffer(raw, np.int16).reshape(-1, 2).astype(np.float64)[:n] / 32768
        mix[:len(b)] += b * (.030 / max(1e-4, np.sqrt(np.mean(b ** 2))))
    m = int(.5 * SR); mix[-m:] *= np.linspace(1, 0, m)[:, None]; mix /= max(1e-6, np.abs(mix).max() / .9)
    raw, out = work / "raw.wav", work / "when.wav"
    with wave.open(str(raw), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(raw), "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", str(SR), str(out)], check=True)
    return out, secs, marks, lines


# ── picture ─────────────────────────────────────────────────────────────────
def _text(L, words, size, maxw, color=(255, 255, 255), stroke=8, glow=None):
    """One line that fits: the size shrinks until it does."""
    import render
    while size > 26 and render.font(L, size).getlength(words) > maxw:
        size -= 3
    return render.text_rgba(words.split(), render.font(L, size), maxw + 60, color=color, stroke=stroke, glow=glow)


def _leaf(L, t):
    """A tear-off calendar sheet; t None = the question mark before the answer."""
    import render
    w, h = 480, 500; im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((6, 10, w - 1, h - 1), 34, fill=(0, 0, 0, 110)); d.rounded_rectangle((0, 0, w - 8, h - 10), 34, fill=(255, 249, 232, 255))
    d.rounded_rectangle((0, 0, w - 8, 130), 34, fill=(176, 18, 28, 255)); d.rectangle((0, 70, w - 8, 130), fill=(176, 18, 28, 255))
    for x in (110, w - 118):
        d.ellipse((x - 15, 12, x + 15, 42), fill=(70, 8, 12, 255))

    def mid(txt, size, y, fill, maxw=430):
        while render.font(L, size).getlength(txt) > maxw:
            size -= 3
        f = render.font(L, size); d.text(((w - 8) / 2, y), txt, font=f, fill=fill, anchor="mm")
    if t is None:
        mid("2027", 66, 88, (255, 236, 190)); mid("?", 300, 300, (176, 18, 28))
    else:
        mid(f"{MONTH[t.month][0]} {t.year}", 58, 88, (255, 236, 190)); mid(str(t.day), 250, 262, (150, 12, 22)); mid(DAY[t.weekday()], 74, 430, (40, 22, 14))
    return np.array(im)


def _garland():
    """Marigold strings across the top, drawn here."""
    im = Image.new("RGBA", (W + 80, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(im); step = (W + 80) / 4
    for s in range(4):
        for k in range(17):
            u = k / 16; x = s * step + u * step; y = 14 + 74 * 4 * u * (1 - u); r = 17
            c = ((255, 150, 10), (255, 196, 20))[k % 2]
            d.ellipse((x - r, y - r, x + r, y + r), fill=tuple(int(v * .72) for v in c) + (255,)); d.ellipse((x - r + 3, y - r + 2, x + r - 4, y + r - 5), fill=c + (255,))
        x = s * step
        for k in range(4):
            d.ellipse((x - 15, 20 + k * 30, x + 15, 50 + k * 30), fill=((214, 40, 20) if k == 3 else (255, 170, 14)) + (255,))
    return np.array(im)


def video(ev, wav, secs, marks, out):
    import render
    from langs import LANGS
    L = LANGS["ta"]; lst = ev["card"] == "list"; PH = ev.get("ph", 900) if lst else 1010
    used = {}

    def pic(name):
        if name not in used:
            f, fy = PICS[name]; im = render.grade(np.array(Image.open(HERE / f).convert("RGB"))); used[name] = (im, fy)
        return used[name]
    fade = np.ones((PH, 1, 1), np.float32); fade[-260:, 0, 0] = np.linspace(1, 0, 260) ** 1.2
    top = np.ones((PH, 1, 1), np.float32); top[:150, 0, 0] = np.linspace(.55, 1, 150)

    def ground(name):                                      # the lower half: the same picture, out of focus, in temple maroon
        im, _ = pic(name); s = cv2.GaussianBlur(cv2.resize(im, (108, 192)), (0, 0), 9).astype(np.float32).mean(2, keepdims=True) / 255
        y = np.linspace(1, .6, 192)[:, None, None]
        return cv2.resize((np.float32([[[120, 20, 24]]]) * (.62 + .8 * s) * y).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC)
    base = ground(ev["pic"])
    cuts = [(0., ev["pic"])]
    for t, cue in marks:
        if lst and isinstance(cue, int) and ev["rows"][cue][2]:
            cuts.append((t - .08, ev["rows"][cue][2]))
        elif cue == "rows":
            cuts.append((t - .08, ev["pic2"]))
    if lst:
        cuts.append((secs - 1.5, ev["pic"]))                # back to the opening picture, so it loops
    ends = [c[0] for c in cuts[1:]] + [secs]

    def shot(k, t):
        im, fy = pic(cuts[k][1]); h, w = im.shape[:2]; u = (t - cuts[k][0]) / max(.1, ends[k] - cuts[k][0])
        s = max(W / w, PH / h) * (1.02 + .07 * (u if k % 2 == 0 else 1 - u)); cw, ch = W / s, PH / s
        x, y = (w - cw) / 2, float(np.clip(h * fy - .44 * ch, -240 / s, h - ch))   # its subject clear of the name pill and the title
        return cv2.warpAffine(im, np.float32([[s, 0, -x * s], [0, s, -y * s]]), (W, PH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT_101).astype(np.float32)

    name = _text(L, ev["name"], 150, 980, (255, 224, 0), 13, (120, 20, 0)); ask = _text(L, ev["ask"], 78, 940, (255, 255, 255), 9)
    brand = render.pill(L["brand"], render.font(L, 30), (20, 14, 10), fg=(255, 236, 190), padx=26, pady=10); gar = _garland()
    cta = render.pill("சேமித்து வைங்க · குடும்பத்துக்கு அனுப்புங்க", render.font(L, 36), (255, 176, 0), padx=28)
    timed = any("T" in f["show"] for f in facts(ev)); text = ev.get("note") or (NOTE if timed else None)
    note = _text(L, text, 34, 880, (255, 226, 180), 4) if text else None
    ny, ay = (PH - 130, PH - 5) if lst else (PH - 120, PH + 15)
    if lst:
        rows, y0, n = [], PH + 62, len(ev["rows"]); hh = min(132, (1580 - y0 - (46 if note is not None else 0)) // n)
        def one_size(txts, mx):                                  # the same size in every row, or it looks like a ransom note
            size = int(hh * .54)
            while max(render.font(L, size).getlength(x) for x in txts) > mx:
                size -= 1
            return render.font(L, size)
        days = [short_day(_at(r[1]["show"])).rsplit(" ", 1) for r in ev["rows"]]; fl = one_size([r[0] for r in ev["rows"]], 430)
        fd, fw = one_size([d for d, _ in days], 178), one_size([w for _, w in days], 192)
        for (label, *_), day in zip(ev["rows"], days):
            two = []
            for on in (False, True):
                im = Image.new("RGBA", (880, hh - 10), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
                d.rounded_rectangle((0, 0, 879, hh - 11), 22, fill=(255, 176, 0, 255) if on else (255, 249, 232, 245))
                d.rounded_rectangle((470, 0, 879, hh - 11), 22, fill=(150, 12, 22, 255))
                d.text((24, (hh - 10) / 2), label, font=fl, fill=(40, 16, 8), anchor="lm")
                x = 675 - (fd.getlength(day[0]) + 16 + fw.getlength(day[1])) / 2     # the day is the answer: bigger than its weekday
                d.text((x, (hh - 10) / 2), day[0], font=fd, fill=(255, 224, 0), anchor="lm")
                d.text((x + fd.getlength(day[0]) + 16, (hh - 10) / 2 + 2), day[1], font=fw, fill=(255, 240, 200), anchor="lm"); two.append(np.array(im))
            rows.append(two)
    else:
        when = _at(ev["leaf"]["show"]); ask_leaf, day_leaf = _leaf(L, None), _leaf(L, when); tl = next(t for t, c in marks if c == "leaf"); tr = next(t for t, c in marks if c == "rows")
        side = [(_text(L, ev["head"], 54, 510, (255, 196, 60), 6), 1140)]; y = 1235
        for label, v in ev["rows"]:
            if isinstance(v, tuple):
                a, b = (_at(f["show"]) for f in v); line = f"{(a.hour - 1) % 12 + 1}:{a.minute:02d} – {(b.hour - 1) % 12 + 1}:{b.minute:02d}"
            else:
                line = v if isinstance(v, str) else clock(_at(v["show"]))
            if isinstance(v, dict):
                label = f"{label}: {short_day(_at(v['show']))}"
            side += [(_text(L, label, 46, 510, (255, 236, 200), 5), y), (_text(L, line, 78, 510, (255, 255, 255), 8), y + 72)]; y += 165
    mk = {c: t for t, c in marks}
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-i", str(wav), "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
    ease = lambda x: 1 - (1 - min(1., max(0., x))) ** 3
    for q in range(int(secs * FPS)):
        t = q / FPS; k = max(i for i in range(len(cuts)) if t >= cuts[i][0]); ph = shot(k, t)
        if k and t - cuts[k][0] < .2:
            a = (t - cuts[k][0]) / .2; ph = ph * a + shot(k - 1, cuts[k][0]) * (1 - a)
        fr = base.copy(); fr[:PH] = ph * top * fade + fr[:PH] * (1 - fade); fr = np.clip(fr, 0, 255).astype(np.uint8)
        render.blit(fr, gar, W / 2 + 9 * np.sin(t * 1.7), 85); render.blit(fr, brand, W / 2, 168)
        render.blit(fr, name, W / 2, ny, scale=1 + .015 * np.sin(t * 2.4)); render.blit(fr, ask, W / 2, ay)
        if lst:
            for i, two in enumerate(rows):
                pop = .05 * max(0., 1 - abs(t - .35 - .11 * i) / .14)     # a ripple; every date is there from the first frame
                on = mk[i] <= t < mk.get(i + 1, mk[i] + 1.1); y = y0 + hh * i + hh / 2
                render.blit(fr, two[on], 520, y, scale=1.03 if on else 1 + pop)
            if note is not None:
                render.blit(fr, note, 520, y0 + hh * n + 28)
        else:
            go = ease((t - tr + .25) / .45); cx, cy, sc = 540 - 300 * go, 1315 + 15 * go, 1 - .22 * go; f = (t - tl + .1) / .4
            if f <= 0:                                       # the question mark trembles until the sheet turns
                render.blit(fr, ask_leaf, cx + 5 * np.sin(t * 21) * (t > .5), cy, scale=sc)
            else:
                turn = abs(np.cos(np.pi * min(1, f))); card = ask_leaf if f < .5 else day_leaf; hgt = max(2, int(card.shape[0] * turn))
                pop = 1 + .09 * max(0., 1 - abs(t - tl - .35) / .2)
                render.blit(fr, cv2.resize(card, (card.shape[1], hgt)), cx, cy - (card.shape[0] - hgt) / 2 * sc, scale=sc * pop)
            for i, (im, y) in enumerate(side):
                u = ease((t - tr + .05 - .09 * i) / .35)
                if u > 0:
                    render.blit(fr, im, 704 + (1 - u) * 90, y, alpha=u)
            if note is not None and t > tr:
                render.blit(fr, note, 520, 1572, alpha=ease((t - tr - .4) / .4))
        u = ease((t - secs + 1.9) / .3)
        if u > 0:
            render.blit(fr, cta, W / 2, 262, alpha=u, scale=.9 + .1 * u)
        p.stdin.write(fr.tobytes())
    p.stdin.close()
    if p.wait():
        raise RuntimeError("ffmpeg failed")
    return sorted({PICS[n][0] for n in used})


# ── posting ─────────────────────────────────────────────────────────────────
def ledger():
    return json.loads(LEDGER.read_text(encoding="utf-8")) if LEDGER.exists() else []


def describe(ev, files):
    lines = []
    for r in ev["rows"]:
        v = r[1]
        if isinstance(v, tuple):
            a, b = (_at(f["show"]) for f in v); lines.append(f"{short_day(a)}: {clock(a)} – {clock(b)}")
        elif isinstance(v, dict):
            t = _at(v["show"]); lines.append(f"{r[0]}: {short_day(t)}" + (f", {clock(t)}" if "T" in v["show"] else ""))
        else:
            lines.append(f"{r[0]}: {v}")
    if ev.get("leaf"):
        lines.insert(0, f"{ev['name']}: {short_day(_at(ev['leaf']['show']))}, 2027"); lines.insert(1, ev["head"])
    cred = {}
    for d in ("chant_photos", "when_photos"):
        cred |= {f"{d}/{k}": c for k, c in json.loads((HERE / d / "credits.json").read_text(encoding="utf-8")).items()}
    sites = sorted({_who(p) for f in facts(ev) for p in f["printed"] if "youtube" not in PAGES[p]})
    timed = any("T" in f["show"] for f in facts(ev))
    return ("\n".join(lines) + (f"\n\n{ev['note']}." if ev.get("note") else "")
            + ("\n\nநேரங்கள் திருக்கணித பஞ்சாங்கப்படி (இந்திய நேரம்). வாக்கிய பஞ்சாங்கமும் உங்கள் கோயில் நேரமும் மாறலாம்; கோயிலில் கேட்டு உறுதி செய்யுங்கள்." if timed else "")
            + "\n\nசேமித்து வையுங்கள், குடும்பத்துக்கு அனுப்புங்கள் 🙏\n\n"
            + "Dates checked against: " + ", ".join(sites) + (", and our own calculation." if any(f["sky"] for f in facts(ev)) else ".")
            + "\nகுரல் கணினியில் உருவாக்கப்பட்டது. The voice is computer-made; the pictures are real photos and paintings.\n\n"
            + "Pictures (Wikimedia Commons, cropped and colour-graded):\n"
            + "\n".join(f"{cred[f]['title']} by {cred[f]['by']} ({cred[f]['licence']})" for f in files))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--event", choices=[e["key"] for e in EVENTS]); ap.add_argument("--check", action="store_true")
    ap.add_argument("--no-upload", action="store_true"); ap.add_argument("--out", default=str(HERE / "out"))
    ap.add_argument("--post", choices=[e["key"] for e in EVENTS], help="post this card now, even if another went up today (once only)")
    a = ap.parse_args()
    now = dt.datetime.now(dt.timezone.utc); ist = str(now.astimezone(sky.IST).date()); led = ledger()
    if a.check:
        bad = {e["key"]: check(e) for e in EVENTS}
        for e in EVENTS:
            print(f"[when] {e['post']} {e['key']}: {bad[e['key']] or 'ok'} ({len(facts(e))} facts)")
        sys.exit(any(bad.values()))
    if a.event:
        ev = next(e for e in EVENTS if e["key"] == a.event); a.no_upload = True          # --event only ever renders
    elif a.post:
        ev = next(e for e in EVENTS if e["key"] == a.post)
        if any(r["key"] == ev["key"] for r in led) or not ev["post"] <= ist <= ev["last"]:
            print(f"[when] {ev['key']}: already up, or not its days ({ist})"); return
        if not a.no_upload and not room(now):
            print("[when] no YouTube quota left today"); return
    else:
        done = {r["key"] for r in led}
        ev = next((e for e in EVENTS if e["post"] <= ist <= e["last"] and e["key"] not in done), None)
        if not ev or any(r["date"] == ist for r in led):
            print(f"[when] nothing to post ({ist})"); return
        if not a.no_upload and not room(now):
            print("[when] no YouTube quota left today"); return
    bad = check(ev)
    if bad:
        print(f"::error::[when] {ev['key']} is not posted: {'; '.join(bad)}"); sys.exit(1)
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True); mp4 = out / f"when_{ev['key']}.mp4"
    with tempfile.TemporaryDirectory() as td:
        wav, secs, marks, lines = sound(ev, Path(td), seed=EVENTS.index(ev))
        files = video(ev, wav, secs, marks, mp4)
    print(f"[when] {mp4} {secs:.1f} s | {' / '.join(t for t, _ in lines)}")
    import safepic
    safepic.guard(mp4)                                       # nothing unsafe is ever posted (owner, 2026-12-23)
    desc = describe(ev, files)
    if a.no_upload:
        print(ev["title"] + "\n" + desc); return
    import make
    meta = dict(title=ev["title"], description=desc, tags=ev["tags"], lang="ta", synthetic=True, guarded=True)
    vid = make.upload(mp4, meta, os.environ["CHANNEL_CONFIG"])
    led.append(dict(key=ev["key"], date=ist, utc=now.strftime("%H:%M"), utc_date=str(now.date()), video_id=vid, title=ev["title"], seconds=round(secs, 1)))
    LEDGER.write_text(json.dumps(led, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"[when] posted https://youtube.com/shorts/{vid}")


if __name__ == "__main__":
    main()

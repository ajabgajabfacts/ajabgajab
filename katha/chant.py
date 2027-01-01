"""chant.py: a short temple chant, "I say it, you answer", for the Tamil channel (owner approved 2027-01-01).

Why: over 150 small Tamil devotional channels (6,753 uploads, 12-05..12-31, flops included) Amman songs and chants beat the
same channel's other uploads on 17 of 18 channels (x3.8), Ayyappan on 15 of 23, and chants of 20 s or less beat 40-75 s ones
on 13 of 16 (x2.8).

What it is not: we do not post AI-sung hymns. Two free song models changed or garbled the Tamil words, which is not
acceptable for a prayer. Here free Tamil speech voices SAY short chants every temple crowd knows: one leads, sixteen
answer, over drums and a bell made in this file. The description says so, and the upload carries YouTube's synthetic label.
Nothing is sampled: no recording to claim, and the words are traditional.

    python katha/chant.py --god amman --no-upload     renders out/chant_<god>_<n>.mp4
    python katha/chant.py                             posts today's god, once
"""
import argparse, asyncio, datetime as dt, json, os, subprocess, sys, tempfile, wave
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
PHOTOS = HERE / "chant_photos"
LEDGER = HERE / "chant_ledger.json"
SR, FPS, BPM = 48000, 30, 92
LAST = dt.date(2027, 1, 17)              # a two-week test; the verdict decides whether it goes on
DAYS = {0: "shiva", 1: "murugan", 2: "ayyappan", 4: "amman", 5: "ayyappan"}      # Monday = 0: each god's own weekday

# Lead line, answer. Each set is one Short (first pair, second pair, first pair again, so it loops).
GODS = {
    "amman": dict(
        top="வெள்ளிக்கிழமை அம்மன் கோஷம்", tags=["Amman", "Mariamman", "Samayapuram", "அம்மன்", "சமயபுரம் மாரியம்மன்"],
        sets=[dict(pairs=[("ஓம் சக்தி!", "பராசக்தி!"), ("சமயபுரம் மாரியம்மா!", "சரணம் அம்மா!")],
                   title="ஓம் சக்தி பராசக்தி 🔱 சமயபுரம் மாரியம்மா சரணம் #amman"),
              dict(pairs=[("தாயே கருமாரி!", "சரணம் அம்மா!"), ("ஓம் சக்தி!", "பராசக்தி!")],
                   title="தாயே கருமாரி சரணம் அம்மா 🙏 வெள்ளிக்கிழமை அம்மன் கோஷம் #amman"),
              dict(pairs=[("அம்மா மகமாயி!", "காத்தருள்வாய்!"), ("ஓம் சக்தி!", "பராசக்தி!")],
                   title="அம்மா மகமாயி காத்தருள்வாய் 🔱 ஓம் சக்தி பராசக்தி #amman")]),
    "ayyappan": dict(
        top="சபரிமலை சரண கோஷம்", tags=["Ayyappan", "Sabarimala", "ஐயப்பன்", "சபரிமலை", "Saranam Ayyappa"],
        sets=[dict(pairs=[("சுவாமியே!", "சரணம் ஐயப்பா!"), ("சபரிமலை வாசா!", "சரணம் ஐயப்பா!")],
                   title="சுவாமியே சரணம் ஐயப்பா 🙏 சபரிமலை சரண கோஷம் #ayyappa"),
              dict(pairs=[("ஹரிஹர சுதனே!", "சரணம் ஐயப்பா!"), ("சுவாமியே!", "சரணம் ஐயப்பா!")],
                   title="ஹரிஹர சுதனே சரணம் ஐயப்பா 🔥 சபரிமலை கோஷம் #ayyappa"),
              dict(pairs=[("சுவாமி சரணம்!", "ஐயப்ப சரணம்!"), ("சுவாமியே!", "சரணம் ஐயப்பா!")],
                   title="சுவாமி சரணம் ஐயப்ப சரணம் 🙏 மகரஜோதி நேரம் #ayyappa")]),
    "murugan": dict(
        top="செவ்வாய்க்கிழமை முருகன் கோஷம்", tags=["Murugan", "Palani", "Tiruchendur", "முருகன்", "அரோகரா"],
        # Short words only: sixteen voices smear அரோகரா, and ஹரோ ஹரா (the same call) lands cleanly on two beats (checked 2027-01-01).
        sets=[dict(pairs=[("வேல் வேல்!", "வெற்றி வேல்!"), ("முருகனுக்கு!", "ஹரோ ஹரா!")],
                   title="வேல் வேல் வெற்றிவேல் 🦚 முருகனுக்கு ஹரோ ஹரா #murugan"),
              dict(pairs=[("முருகனுக்கு!", "ஹரோ ஹரா!"), ("வேல் வேல்!", "வெற்றி வேல்!")],     # not கந்தனுக்கு: it is heard as தண்டனைக்கு
                   title="முருகனுக்கு ஹரோ ஹரா 🦚 வேல் வேல் வெற்றிவேல் #murugan")]),
    "shiva": dict(
        top="திங்கட்கிழமை சிவ கோஷம்", tags=["Shiva", "Tiruvannamalai", "சிவன்", "அண்ணாமலையார்", "நமசிவாய"],
        sets=[dict(pairs=[("ஓம் நமசிவாய!", "சிவாய நம ஓம்!"), ("அண்ணாமலையாருக்கு!", "அரோகரா!")],
                   title="ஓம் நமசிவாய 🔱 அண்ணாமலையாருக்கு அரோகரா #shiva"),
              dict(pairs=[("தென்னாடுடைய சிவனே!", "போற்றி!"), ("எந்நாட்டவர்க்கும் இறைவா!", "போற்றி!")],
                   title="தென்னாடுடைய சிவனே போற்றி 🔱 எந்நாட்டவர்க்கும் இறைவா போற்றி #shiva")]),
}
WOMEN = ["ta-IN-PallaviNeural", "ta-SG-VenbaNeural", "ta-MY-KaniNeural", "ta-LK-SaranyaNeural"]
MEN = ["ta-IN-ValluvarNeural", "ta-SG-AnbuNeural", "ta-MY-SuryaNeural", "ta-LK-KumarNeural"]
CROWD = [(v, p) for v, ps in zip([x for pair in zip(WOMEN, MEN) for x in pair],
                                 ((-6, 7), (-5, 6), (4, 12), (-8, 2), (8, -3), (3, -7), (-2, 9), (6, -4))) for p in ps]


# ── sound ───────────────────────────────────────────────────────────────────
async def _say(text, voice, rate, pitch, out):
    import edge_tts
    for attempt in range(4):
        try:
            await edge_tts.Communicate(text, voice, rate=rate, pitch=f"{pitch:+d}Hz",
                                       proxy=os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")).save(str(out))
            if out.stat().st_size > 2000:
                return
        except Exception as e:
            if attempt == 3:
                raise RuntimeError(f"{voice}: {str(e)[:120]}")
        await asyncio.sleep(1.5 * (attempt + 1))


async def _voices(pairs, lead, work):
    gate = asyncio.Semaphore(6)

    async def one(*a):
        async with gate:
            await _say(*a)
    jobs = []
    for i, (call, answer) in enumerate(pairs):
        jobs.append(one(call, lead, "-8%", 6 if lead in WOMEN else 0, work / f"c{i}.mp3"))
        for w, word in enumerate(answer.replace("!", "").split()):       # word by word, so sixteen voices stay together
            jobs += [one(word + "!", v, "-8%", p, work / f"r{i}_{w}_{j}.mp3") for j, (v, p) in enumerate(CROWD)]
    await asyncio.gather(*jobs)


def _pcm(path, af=None):
    cmd = ["ffmpeg", "-loglevel", "error", "-i", str(path)] + (["-af", af] if af else [])
    raw = subprocess.run(cmd + ["-ar", str(SR), "-ac", "1", "-f", "s16le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float64) / 32768
    k = np.nonzero(np.abs(x) > .006)[0]                     # low bar: the soft p of "parasakthi" must survive the trim
    return x[max(0, k[0] - 1400):k[-1] + 2500] if len(k) else x


def _fit(path, secs, hold=.88):
    """The phrase in at most `secs`, same pitch. Never slowed more than 12%: a stretched word sounds wrong."""
    n = len(_pcm(path)) / SR
    return _pcm(path, f"atempo={min(1.6, max(hold, n / secs)):.4f}")


def _crowd(work, i, words, beat):
    """[(offset, [sixteen takes of the word])]: every voice says the word in the same time, and each word starts on a half beat.
    Whole phrases smeared: the voices drift apart inside "saranam ayyappa" and Whisper no longer heard the words."""
    out, at = [], 0.
    for w in range(words):
        fs = [work / f"r{i}_{w}_{j}.mp3" for j in range(len(CROWD))]
        secs = min(float(np.median([len(_pcm(f)) / SR for f in fs])), 3.4 * beat / words)
        out.append((at, [_fit(f, secs, hold=.75) for f in fs]))
        at = np.ceil((at + secs - .06) / (beat / 2)) * beat / 2
    return out


def _drum(rng, f, gain, d=.34):
    t = np.arange(int(d * SR)) / SR
    return gain * (np.sin(2 * np.pi * (f * t + 3.2 * (1 - np.exp(-t * 32)))) * np.exp(-t * 11) + .3 * rng.standard_normal(len(t)) * np.exp(-t * 70))


def _bell(f0, gain, d=2.4):
    t = np.arange(int(d * SR)) / SR
    return gain * sum(a * np.sin(2 * np.pi * f0 * r * t) * np.exp(-t * k) for r, a, k in ((1, 1, 1.5), (2, .5, 2.3), (2.76, .45, 3.1), (5.4, .18, 6)))


def _hall(x, rng, secs=1.1, wet=.14):
    """A stone hall: the sound folded with fading noise, so sixteen dry voices sit in one room."""
    n = int(secs * SR); t = np.arange(n) / SR
    ir = rng.standard_normal(n) * np.exp(-t * 5.2); ir[:int(.012 * SR)] = 0
    ir = np.convolve(ir, np.ones(9) / 9, "same"); ir /= np.sqrt((ir ** 2).sum())
    size = 1 << int(np.ceil(np.log2(len(x) + n)))
    return x + wet * np.fft.irfft(np.fft.rfft(x, size) * np.fft.rfft(ir, size), size)[:len(x)]


def sound(pairs, lead, work, seed=3):
    """(wav path, seconds, [(start, words, is_answer)])"""
    asyncio.run(_voices(pairs, lead, work))
    b = 60 / BPM; order = (0, 1, 0); rng = np.random.default_rng(seed)
    n = int((.35 + len(order) * 8 * b + 2.1) * SR)
    voice, band = np.zeros((n, 2)), np.zeros((n, 2)); marks = []

    def put(bus, x, t, g=1., pan=0.):
        i = max(0, int(t * SR)); x = x[:max(0, n - i)]
        bus[i:i + len(x), 0] += x * g * (1 - max(0, pan)); bus[i:i + len(x), 1] += x * g * (1 + min(0, pan))
    put(band, _bell(620, .20), .02)
    crowd = {i: _crowd(work, i, len(pairs[i][1].split()), b) for i in set(order)}
    for k, i in enumerate(order):
        s = .35 + k * 8 * b
        put(voice, _fit(work / f"c{i}.mp3", 3.5 * b), s, 1.0); marks.append((round(s, 2), pairs[i][0], False))
        for at, takes in crowd[i]:
            for x in takes:
                put(voice, x, s + 4 * b - .05 + at + float(rng.uniform(0, .03)), .21, pan=float(rng.uniform(-.75, .75)))
        marks.append((round(s + 4 * b - .05, 2), pairs[i][1], True))
        for q in range(8):
            first = q in (0, 4)                              # the word starts here: keep the drum out of its way
            put(band, _drum(rng, 74, .20 if first else .26), s + q * b + (.03 if first else 0))
            if q % 2:
                put(band, _drum(rng, 152, .17, .2), s + (q + .5) * b)
            if q in (3, 7):
                put(band, _drum(rng, 152, .13, .16), s + (q + .75) * b)
    for c in (0, 1):
        voice[:, c] = _hall(voice[:, c], rng)
    t = np.arange(n) / SR
    band += (sum(a * np.sin(2 * np.pi * f * t + p) for f, a, p in ((130.8, .5, 0), (196, .35, 1), (261.6, .22, 2)))
             * (.75 + .25 * np.sin(2 * np.pi * .35 * t)) * .035)[:, None]
    mix = voice + band; m = int(1.3 * SR); mix[-m:] *= np.linspace(1, 0, m)[:, None]
    mix /= max(1e-6, np.abs(mix).max() / .9)
    raw, out = work / "raw.wav", work / "chant.wav"
    with wave.open(str(raw), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(raw), "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", str(SR),
                    str(out)], check=True)
    return out, n / SR, marks


# ── picture ─────────────────────────────────────────────────────────────────
def photos(god, n):
    """Files for this god's Short: the god's own face first and last (it loops), the temple and the people between."""
    man = json.loads((PHOTOS / "credits.json").read_text(encoding="utf-8"))
    face = [f for f, c in man.items() if c["god"] == god and c["face"]]
    rest = [f for f, c in man.items() if c["god"] == god and not c["face"]]
    r = n * 2 % max(1, len(rest)); rest = rest[r:] + rest[:r]
    a = face[n % len(face)]
    b = face[(n + 1) % len(face)] if len(face) > 1 else rest[3]       # one face only: never the same picture twice in a row
    return [a, rest[0], rest[1], rest[2], b, a], man


def video(god, pairs, wav, secs, marks, files, out):
    import render
    from langs import LANGS
    L = LANGS["ta"]; W, H = 1080, 1920
    ims = [render.grade(np.array(Image.open(PHOTOS / f).convert("RGB"))) for f in files]
    man = json.loads((PHOTOS / "credits.json").read_text(encoding="utf-8")); down = [man[f].get("down", 0) for f in files]
    big, mid, small = render.font(L, 150), render.font(L, 62), render.font(L, 46)

    def words(t, answer):
        ws = t.replace("!", "").split()
        f = big
        for size in range(150, 54, -8):                       # long words shrink until the widest line fits
            f = render.font(L, size)
            if max(f.getlength(w) for w in ws) <= 900:
                break
        return render.text_rgba(ws, f, 960, color=(255, 224, 0) if answer else (255, 255, 255), stroke=12, glow=(120, 20, 0))
    cards = [(words(t, a), render.pill("நீங்க சொல்லுங்க!" if a else "நான் சொல்றேன்", small, (255, 120, 40) if a else (232, 185, 92)))
             for _, t, a in marks]
    top = render.text_rgba(GODS[god]["top"].split(), mid, 980, color=(255, 236, 190), stroke=8)
    brand = render.pill(L["brand"], render.font(L, 34), (20, 14, 10), fg=(255, 236, 190))
    shade = np.ones((H, 1, 1), np.float32)
    shade[:420, 0, 0] = np.linspace(.45, 1, 420)
    shade[1050:1700, 0, 0] = np.concatenate([np.linspace(1, .5, 250), np.full(400, .5)]); shade[1700:, 0, 0] = np.linspace(.5, .8, 220)
    cuts = [0.] + [m[0] for m in marks[1:]] + [secs]; b = 60 / BPM
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-i", str(wav), "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
    for q in range(int(secs * FPS)):
        t = q / FPS; k = max(i for i in range(len(marks)) if t >= cuts[i])
        u = (t - cuts[k]) / (cuts[k + 1] - cuts[k]); im = ims[k]; h, w = im.shape[:2]
        s = max(W / w, H / h) * (1 + .10 * (u if k % 2 == 0 else 1 - u)); cw, ch = W / s, H / s
        x, y = np.clip(w * .5 - cw / 2, 0, w - cw), np.clip(h * .42 - ch / 2, 0, h - ch)
        fr = cv2.warpAffine(im, np.float32([[s, 0, -x * s], [0, s, down[k] - y * s]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        fr = (fr * shade).astype(np.uint8).copy()
        render.blit(fr, brand, W / 2, 210); render.blit(fr, top, W / 2, 330)
        age = max(0., t - marks[k][0]); pop = 1 + .10 * max(0., 1 - age / .18); beat = 1 + .025 * max(0., 1 - ((t - .35) % b) / .2)
        render.blit(fr, cards[k][1], W / 2, 1165); render.blit(fr, cards[k][0], W / 2, 1400, scale=(pop if t >= .1 else 1) * beat)
        p.stdin.write(fr.tobytes())
    p.stdin.close()
    if p.wait():
        raise RuntimeError("ffmpeg failed")
    return out


# ── posting ─────────────────────────────────────────────────────────────────
def ledger():
    return json.loads(LEDGER.read_text(encoding="utf-8")) if LEDGER.exists() else []


def room(now):
    """Is there YouTube quota left? Uploads have their own limit of 100 a day (due.py), so this only stops a runaway."""
    import due
    led = json.loads((HERE / "ledger.json").read_text(encoding="utf-8"))
    ok, used, n = due.quota_room(now, led)
    print(f"[chant] quota day: ~{used} of {due.QUOTA} units used by {n} Shorts")
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--god", choices=list(GODS)); ap.add_argument("--set", type=int)
    ap.add_argument("--no-upload", action="store_true"); ap.add_argument("--out", default=str(HERE / "out"))
    a = ap.parse_args()
    now = dt.datetime.now(dt.timezone.utc); ist = (now + dt.timedelta(hours=5, minutes=30)).date()
    led = ledger(); god = a.god or DAYS.get(ist.weekday())
    if not a.no_upload:
        if not god or ist > LAST:
            print(f"[chant] nothing to post ({ist}, test ends {LAST})"); return
        if any(r["date"] == str(ist) for r in led):
            print("[chant] today's chant is already up"); return
        if not room(now):
            print("[chant] no YouTube quota left today"); return
    n = len([r for r in led if r["god"] == god]) if a.set is None else a.set
    G = GODS[god]; S = G["sets"][n % len(G["sets"])]
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True); mp4 = out / f"chant_{god}_{n}.mp4"
    with tempfile.TemporaryDirectory() as td:
        lead = (WOMEN if god in ("amman", "murugan") else MEN)[0]     # the man's voice garbles வெற்றிவேல் முருகனுக்கு (speech check 2027-01-01)
        wav, secs, marks = sound(S["pairs"], lead, Path(td), seed=3 + n)
        files, man = photos(god, n)
        video(god, S["pairs"], wav, secs, marks, files, mp4)
    print(f"[chant] {mp4} {secs:.1f} s {S['title']}")
    import safepic
    safepic.guard(mp4)
    if a.no_upload:
        return
    used = sorted({f"{man[f]['title']} by {man[f]['by']} ({man[f]['licence']})" for f in files})
    lines = "\n".join(f"{c} {r}" for c, r in S["pairs"])
    desc = (f"{lines}\n\nநாங்கள் சொல்ல, நீங்கள் சொல்லுங்கள் 🙏\n\n"
            "குரல்கள் கணினியில் உருவாக்கப்பட்டவை; மேளமும் மணியும் எங்கள் சொந்த ஒலி. படங்கள் உண்மையான கோயில் படங்கள்.\n"
            "The voices are computer-made; the drums and bell are our own. The pictures are real temple photos and paintings.\n\n"
            "Pictures (Wikimedia Commons, cropped and colour-graded):\n" + "\n".join(used))
    import make
    meta = dict(title=S["title"], description=desc, tags=G["tags"], lang="ta", synthetic=True, guarded=True, chant=True)
    vid = make.upload(mp4, meta, os.environ["CHANNEL_CONFIG"])
    led.append(dict(god=god, set=n % len(G["sets"]), date=str(ist), utc=now.strftime("%H:%M"), utc_date=str(now.date()), video_id=vid,
                    title=S["title"], seconds=round(secs, 1)))
    LEDGER.write_text(json.dumps(led, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"[chant] posted https://youtube.com/shorts/{vid}")


if __name__ == "__main__":
    main()

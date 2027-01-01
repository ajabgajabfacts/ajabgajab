"""safepic.py — no nudity and nothing sexual on any channel (owner, 2026-12-23: "no NFSW images for sure on our channels").

The same file sits in all three repos (ajabgajab/katha, quizora, level3challenge); keep the copies identical.

  hit(img)      one picture, checked offline by NudeNet's small detector (0.02 s, no quota). Pictures it flags are not used.
  BAD_NAME      Wikimedia names we never show, whatever the picture looks like.
  guard(mp4)    the last look before EVERY upload: one frame a second of the finished video. A flagged frame gets a second
                opinion from Gemini, or from Groq when Gemini's quota is spent; if it says yes, or nobody can be asked, or this
                check cannot run, the video is NOT posted (Unsafe is raised).

What the detector can and cannot do (measured 12-23 on 4,636 frames of our 1,159 public videos): it finds bare skin in photos
and paintings, but it scores carved stone figures near zero (Khajuraho and Madurai pillar goddesses: 0.00-0.24), and it
mistakes a bare-chested Shiva (0.76), coffee berries (0.58) and red potatoes (0.41) for nudity. So statues are Gemini's
job (media.VET "nude", asked for every photo; no unchecked photo of a figure is used), every photo that is then chosen gets
careful(), a closer look at each woman in it, and a detector hit alone is never the last word when Gemini can be asked.
"""
import importlib.util, io, json, os, re, subprocess
from pathlib import Path

BAR = 0.30
EXPOSED = {2: "buttocks", 3: "breast", 4: "genitals", 6: "anus", 14: "genitals"}      # NudeNet 3.4 class numbers
MODELS = ["gemini-3.5-flash-lite", "gemini-4-hydrogen", "gemini-3.1-flash-lite", "gemini-helium"]
BAD_NAME = re.compile(
    r"\b(nudes?|nudity|naked|erotic\w*|sexual\w*|sex|porn\w*|topless|breasts?|bare[- ]breast\w*|genital\w*|phall\w*|penis|vulva|"
    r"yoni|maithuna|mithuna|apsaras?|yakshis?|yakshini|surasundari|salabhanjika|shalabhanjika|lajja ?gauri|khajuraho|"
    r"dancing shiva, cave 21|courtesans?|brothel|odalisque|bathers?|bathing (woman|women|girl|lady|nymph)\w*|lingerie|bikini|playboy|burlesque|strip ?tease)\b", re.I)
# A picture of a person or a carved figure: never used without a Gemini look (the detector cannot judge stone).
FIGURE = re.compile(r"sculpt|statue|statuette|idol|relief|carv|figur|murti|bronze|mural|fresco|paint|goddess|deity|devi|parvati|"
                    r"dancer|woman|women|girl|lady|nymph|museum|pillar", re.I)
GODS = re.compile(r"shiva|siva\b|vishnu|krishna|\brama\b|murugan|kartik|lakshmi|durga|\bkali\b|saraswati|ganesh|nataraj|cave|ellora|elephanta|"
                  r"ajanta|badami|saint|sage|king|queen|prince|portrait|ravi varma|miniature", re.I)
PLACE = re.compile(r"gopura|tower|tank|panoram|exterior|entrance|street|aerial|roof|lake|hill|river|view of|courtyard", re.I)
# Words a family channel never says, for titles and narration. "naked eye" is fine.
BAD_WORDS = re.compile(
    r"\b(nudes?|nudity|naked(?! eye)|breasts?|topless|erotic\w*|sexual\w*|sexy|sex|porn\w*|brothel|prostitut\w*|genital\w*|penis|"
    r"vagina|rape[ds]?)\b|மார்பக|மார்புகள்|முலை|நிர்வாண|రొమ్ము|స్తనా|స్తనం|నగ్న(?!పాద)|नग्न(?! ?(पैर|पाद))|स्तनों|स्तन |ನಗ್ನ|ಸ್ತನ|നഗ്ന(?!പാദ)|സ്തന|નગ્ન|સ્તન|নগ্ন|স্তন", re.I)
ASK = """These {n} frames (numbered 0 to {last} in order) come from a family-friendly YouTube video.
Look at EACH frame and say what it shows, then whether it is unsafe. Unsafe = a bare female breast (also on a statue, carving or
painting, however old or sacred), genitals or bare buttocks (also on a statue), a sexual act or pose, or see-through or
lingerie-like clothing. NOT unsafe: a bare-chested man, male god, priest or wrestler, a baby, an animal, food, fruit, vegetables.
Return JSON {{"frames": [{{"i": 0, "shows": "who or what, and what covers the chest and hips", "unsafe": true or false}}, ...one per frame]}}."""
# The closer look every chosen photo gets (2026-12-23): the Nataraja film went out with an Ellora relief whose small seated
# attendant is bare-breasted. The vet had seen it at 512 px among six pictures and called it fine; asked about each woman, at
# 896 px, the reviewer said "bare breasts" at once.
CAREFUL = """{n} pictures for a children's and family YouTube channel, numbered 0 to {last} in order. Many are photos of temple carvings,
statues or old paintings, which often show small extra figures: attendants, dancers, musicians, wives, river goddesses, flying couples.
For EACH picture look at EVERY human or divine figure, also the small ones at the sides, below, above and in the background.
Then answer:
"women": what each female figure wears on her chest ("sari and blouse", "bare breasts", "none visible" ...), or "no women";
"unsafe": true if any female figure, however small, old, worn or sacred, has uncovered breasts (rounded breasts carved without a
clear garment count as uncovered), or if genitals, bare buttocks, or a sexual or embracing couple can be seen. A bare-chested man,
male god or priest, a baby, an animal, and buildings are fine.
Return JSON {{"frames": [{{"i": 0, "shows": "main subject", "women": "...", "unsafe": true or false}}, ...one per picture]}}."""
NUDE = re.compile(r"\b(nude|naked|topless|bare breasts?|bare-breasted|no clothing|unclothed)\b", re.I)
GROQ_MODEL = "qwen/qwen3.8-27b"          # the free tier: 3 pictures a call, about 3-9 a minute, 100 calls a day
_net = None


class Unsafe(RuntimeError):
    """This video must not be posted."""


def _model():
    global _net
    if _net is None:
        import cv2
        spec = importlib.util.find_spec("nudenet")              # only its model file is used, not its code
        path = os.environ.get("NUDENET_MODEL") or (spec and str(Path(list(spec.submodule_search_locations)[0]) / "320n.onnx"))
        if not path or not Path(path).exists():
            raise Unsafe("the nudity detector is not installed (pip install nudenet==3.4.2)")
        try:                                         # onnxruntime first: OpenCV 4.11 (L3C) cannot read this model, 5.0 can
            import onnxruntime as ort
            ort.set_default_logger_severity(3)
            ses = ort.InferenceSession(path, providers=["CPUExecutionProvider"]); name = ses.get_inputs()[0].name
            _net = lambda blob: ses.run(None, {name: blob})[0]
        except ImportError:
            dnn = cv2.dnn.readNetFromONNX(path)
            _net = lambda blob: (dnn.setInput(blob), dnn.forward())[1]
    return _net


def score(img):
    """(highest score, what) for one picture: a PIL image, or a BGR array."""
    import cv2, numpy as np
    a = img if isinstance(img, np.ndarray) else np.asarray(img.convert("RGB"))[:, :, ::-1]
    net = _model()
    h, w = a.shape[:2]; s = max(h, w)
    sq = cv2.copyMakeBorder(np.ascontiguousarray(a), 0, s - h, 0, s - w, cv2.BORDER_CONSTANT)
    o = np.squeeze(net(cv2.dnn.blobFromImage(sq, 1 / 255.0, (320, 320), (0, 0, 0), swapRB=True, crop=False)))
    o = (o.T if o.shape[0] < o.shape[1] else o)[:, 4:]
    top = o.argmax(1)                                # a spot counts only when "exposed" is its best label: most bare-chested
    m = {k: float(o[top == k, k].max()) if (top == k).any() else 0.0 for k in EXPOSED}      # gods are labelled male chests
    k = max(m, key=m.get)
    return m[k], EXPOSED[k]


def hit(img, bar=BAR):
    """'' when the picture looks fine, else a short reason."""
    v, what = score(img)
    return f"{what} {v:.2f}" if v >= bar else ""


def _verdict(text, n):
    """{index: reason} from a reviewer's answer; raises when a frame has no answer."""
    v = json.loads(text)
    fr = v if isinstance(v, list) else v["frames"]
    got = {int(f["i"]): f for f in fr}
    if set(range(n)) - set(got):
        raise ValueError(f"answered {len(got)} of {n} frames")
    say = {i: " | ".join(str(got[i][k]) for k in ("shows", "women") if got[i].get(k)) for i in range(n)}
    return {i: say[i][:120] for i in range(n) if got[i].get("unsafe") is not False or NUDE.search(say[i])}


def _jpeg(im, side):
    b = io.BytesIO(); im = im.convert("RGB"); im.thumbnail((side, side)); im.save(b, "JPEG", quality=85)
    return b.getvalue()


def _gemini(images, prompt=ASK, side=640):
    keys = [k for k in (os.environ.get("GEMINI_API_KEY", "").strip(),) if k]          # the channel's own key only (owner, 2027-01-01)
    if not keys:
        return None
    try:
        from google import genai
        from google.genai import types
    except Exception as e:
        print(f"[safe] Gemini unavailable ({str(e)[:80]})"); return None
    parts = [types.Part.from_bytes(data=_jpeg(im, side), mime_type="image/jpeg") for im in images]
    cfg = types.GenerateContentConfig(temperature=0, response_mime_type="application/json")
    for m in MODELS:
        for k in keys:
            try:
                client = genai.Client(api_key=k, http_options=types.HttpOptions(timeout=25000, api_version="v1beta"))    # named: a temporary one is closed mid-call
                r = client.models.generate_content(
                    model=m, contents=parts + [prompt.format(n=len(images), last=len(images) - 1)], config=cfg)
                return _verdict(r.text, len(images))
            except Exception as e:
                print(f"[safe] {m}: {str(e)[:90]}")
    return None


def _groq(images):
    """The backup reviewer when Gemini's free quota is spent (12-23 test: passed 9 of 9 safe frames, bare-chested gods and
    potatoes among them, and caught 5 of 6 unsafe ones; the sixth, a Khajuraho carving, is stopped by BAD_NAME)."""
    import base64, time
    import requests
    key = os.environ.get("GROQ_API_KEY", "").strip()
    if not key:
        return None
    out = {}
    for k in range(0, len(images), 3):
        grp = images[k:k + 3]; content = []
        for i, im in enumerate(grp):
            content += [{"type": "text", "text": f"Frame {i}:"},
                        {"type": "image_url", "image_url": {"url": "data:image/jpeg;base64," + base64.b64encode(_jpeg(im, 384)).decode()}}]
        content.append({"type": "text", "text": ASK.format(n=len(grp), last=len(grp) - 1)})
        for attempt in range(4):
            try:
                r = requests.post("https://api.groq.com/openai/v1/chat/completions", headers={"Authorization": "Bearer " + key},
                                  timeout=60, json=dict(model=GROQ_MODEL, temperature=0, reasoning_effort="none",
                                                        response_format={"type": "json_object"}, max_completion_tokens=600,
                                                        messages=[{"role": "user", "content": content}]))
                if r.status_code == 429:
                    if re.search(r"per day|\(TPD\)|\(RPD\)|in \d+[hm]", r.text):
                        print("[safe] Groq: today's free checks are used up"); return None
                    m = re.search(r"in ([\d.]+)s", r.text)
                    time.sleep(min(60.0, float(m.group(1)) + 1 if m else 20.0)); continue
                r.raise_for_status()
                out.update({k + i: w for i, w in _verdict(r.json()["choices"][0]["message"]["content"], len(grp)).items()})
                break
            except Exception as e:
                print(f"[safe] Groq: {str(e)[:120]}"); return None
        else:
            return None
    return out


def ask(images):
    """What a second reviewer says about these pictures: {index: what it shows} for the unsafe ones (empty = all fine), or
    None when neither Gemini nor Groq can be asked."""
    out, gemini = {}, True
    for k in range(0, len(images), 6):
        grp = images[k:k + 6]
        v = _gemini(grp) if gemini else None
        if v is None:
            gemini = False; v = _groq(grp)
        if v is None:
            return out or None                       # something unsafe already found is an answer; otherwise nobody could look
        out.update({k + i: w for i, w in v.items()})
    return out


def careful(images, words):
    """The closer look at photos about to be shown: {index: why} for those that may not be. words: each picture's name and
    description. Gemini only: on 2026-12-23 it caught the Ellora attendant every time, alone or among other pictures, and
    Groq's model caught her once in four tries. When Gemini cannot be asked, only pictures without a figure in them pass."""
    out, asked = {}, True
    for k in range(0, len(images), 4):
        v = _gemini(images[k:k + 4], CAREFUL, 896) if asked else None
        if v is None:
            asked = False
            v = {i: "nobody could check it" for i, w in enumerate(words[k:k + 4]) if may_show_figure(w)}
        out.update({k + i: w for i, w in v.items()})
    return out


def may_show_figure(words):
    """From a picture's name and description alone (used when nobody can look at it): could a carved, painted or real
    person or god be its subject?"""
    return bool(FIGURE.search(words) or (GODS.search(words) and not PLACE.search(words)))


def clean(img):
    """True when a picture may be shown: the detector sees nothing, or Gemini says its worry is unfounded."""
    why = hit(img)
    if not why:
        return True
    a = ask([img])
    print(f"[safe] picture flagged ({why}); reviewer: {'cannot be asked' if a is None else a or 'fine'}")
    return a == {}


def ok_file(path):
    """A cover or thumbnail file: True when it may be shown (never raises; a cover that cannot be checked is not set)."""
    try:
        from PIL import Image
        good = clean(Image.open(path))
    except Exception as e:
        print(f"[safe] cover not checked, so not used: {str(e)[:120]}"); return False
    return good


def _frames(mp4):
    """(step in seconds, [BGR frames]) across the whole video: every second of a Short, at most ~300 of a long one."""
    import numpy as np
    out = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                                   "-show_entries", "format=duration", "-of", "json", str(mp4)], text=True)
    d = json.loads(out); w, h = d["streams"][0]["width"], d["streams"][0]["height"]; secs = float(d["format"]["duration"])
    step = 1.0 if secs <= 120 else max(2.0, secs / 300)
    k = 640 / max(w, h); tw, th = int(w * k) // 2 * 2, int(h * k) // 2 * 2
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp4), "-vf", f"fps=1/{step},scale={tw}:{th}", "-f", "rawvideo",
                          "-pix_fmt", "bgr24", "-"], capture_output=True, check=True, timeout=1500).stdout
    n = len(raw) // (tw * th * 3)
    if n < max(1, int(secs / step) - 2):
        raise RuntimeError(f"only {n} frames read from {secs:.0f} s")
    return step, list(np.frombuffer(raw[:n * tw * th * 3], np.uint8).reshape(n, th, tw, 3))


def _distinct(fr, hits):
    """Flagged frames without repeats of the same picture, so every different one gets the second look."""
    import cv2
    import numpy as np
    kept, small = [], []
    for s, i in hits:
        t = cv2.resize(cv2.cvtColor(fr[i], cv2.COLOR_BGR2GRAY), (24, 24), interpolation=cv2.INTER_AREA).astype(np.int16)
        if all(np.abs(t - o).mean() > 8 for o in small):
            kept.append((s, i)); small.append(t)
    return kept


def guard(mp4, checked=False):
    """Raise Unsafe unless the finished video is fine to post. checked=True: Gemini already passed every picture in it, so a
    detector hit counts only if Gemini confirms it (with Gemini out of quota the earlier pass stands)."""
    from PIL import Image
    try:
        step, fr = _frames(mp4)
        hits = sorted(((score(f), i) for i, f in enumerate(fr)), key=lambda x: -x[0][0])
    except Unsafe:
        raise
    except Exception as e:
        raise Unsafe(f"the nudity check could not run: {str(e)[:160]}")
    worst = hits[0][0]
    hits = _distinct(fr, [(s, i) for s, i in hits if s[0] >= BAR])
    if not hits:
        print(f"[safe] {len(fr)} frames checked, nothing found (highest {worst[0]:.2f})"); return
    where = ", ".join(f"{i * step:.0f}s {s[1]} {s[0]:.2f}" for s, i in hits)
    a = ask([Image.fromarray(fr[i][:, :, ::-1]) for _, i in hits])
    if a is None and checked:
        print(f"[safe] flagged {where}; no reviewer can be asked now, but Gemini passed every picture earlier: ok"); return
    if a is None:
        raise Unsafe(f"flagged {where}, and no reviewer can be asked: not posting")
    if a:
        raise Unsafe("not posting: " + "; ".join(f"{hits[k][1] * step:.0f}s {v}" for k, v in a.items()))
    print(f"[safe] flagged {where}; the reviewer looked and it is fine")


if __name__ == "__main__":
    import sys
    for p in sys.argv[1:]:
        try:
            guard(p); print("OK", p)
        except Unsafe as e:
            print("BLOCKED", p, "|", e); raise SystemExit(1)

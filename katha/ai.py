"""Gemini access: the channel's own key, model fallback, JSON calls."""
import json, os, time
from pathlib import Path
from google import genai
from google.genai import types as gt

# Free tier = ~20 requests/day PER MODEL PER PROJECT for the flash models (found 2026-10-19:
# "GenerateRequestsPerDayPerProjectPerModel-FreeTier, limit 20"). Capacity therefore comes
# from spreading calls over several models, not from retrying one.
# gemini-4-hydrogen (2026-11-14): the one Gemini 4 model on the free tier (Carbon/Argon have no free quota). Its own
# 20/day per project adds capacity; second in each chain until a quality comparison says it should lead.
# 2027-01-01: 3.7-flash is now answered by 3.8 and 3.5-flash by 3.6 (Google routes them), so naming both only wasted a timeout.
# gemini-helium (free since 2026-12-18) replaces Hydrogen; both caught 12 of 12 planted errors in a Tamil + English fact test,
# as did openai/gpt-oss-120b on Groq: a different company's model, so the checker cannot share the writer's blind spots.
TEXT_MODELS = ["gemini-3.8-flash", "gemini-helium", "gemini-3.6-flash", "gemini-4-hydrogen", "gemini-3-flash-preview"]
# The checker starts on a different model family from the writer: more capacity, and a
# more independent second opinion.
CHECK_MODELS = ["gemini-4-hydrogen", "groq/openai/gpt-oss-120b", "gemini-3.6-flash", "gemini-helium", "gemini-3-flash-preview",
                "gemini-3.8-flash"]
VISION_MODELS = ["gemini-3.5-flash-lite", "gemini-4-hydrogen", "gemini-helium", "gemini-3.1-flash-lite"]   # hydrogen reads images (tested 11-14)
TTS_MODELS = ["gemini-3.8-flash-tts", "gemini-3.8-flash-lite-tts"]     # 3.1-flash-tts-preview shuts down 2027-01-30


def _keys():
    """One key: the channel's own (owner, 2027-01-01: every channel uses only its own Gemini key, tests use Level 3's).
    The workflow decides whose it is: GEMINI_API_KEY holds the Tamil key in Tamil jobs, WTR's in WTR jobs, Level 3's in tests.
    On the Mac nothing posts, so a run there is a test: Level 3's key file."""
    k = os.environ.get("GEMINI_API_KEY", "").strip()
    p = Path(__file__).resolve().parents[2] / "level3challenge/gemini_api_key.txt"
    if not k and p.exists():
        k = p.read_text().strip()
    return [k] if k else []


KEYS = _keys()


def use(lang):
    """For prewrite.py, the one job that serves both channels: English = Wait, That's Real? = its own key, the rest = Tamil's.
    Never falls back to the other channel's key. Without GEMINI_API_KEY_WTR set (any other job) nothing changes."""
    if "GEMINI_API_KEY_WTR" in os.environ:
        k = os.environ["GEMINI_API_KEY_WTR" if lang == "en" else "GEMINI_API_KEY"].strip()
        KEYS[:] = [k] if k else []


# The SDK has NO default timeout: an overloaded model (3.8-flash took 37 s to say "OK"
# on 2026-10-19) hung a long-form run for 25 min. Every call is bounded.
TIMEOUT_MS = {"text": 90_000, "vision": 45_000, "tts": 180_000}
_clients = {}
_spent = set()                                   # (key, model) whose daily quota is gone
_last_call = [0.0]
_slow = {}                                       # model -> timeouts so far in this process
MIN_GAP_S = 4.0                                  # stay under the per-minute limits too


def _client(ki, kind):
    if (KEYS[ki], kind) not in _clients:
        _clients[(KEYS[ki], kind)] = genai.Client(api_key=KEYS[ki], http_options=gt.HttpOptions(timeout=TIMEOUT_MS[kind], api_version="v1beta"))
    return _clients[(KEYS[ki], kind)]


def _pace():
    wait = _last_call[0] + MIN_GAP_S - time.time()
    if wait > 0:
        time.sleep(wait)
    _last_call[0] = time.time()


def _call(models, contents, config, kind="text"):
    """Each model on each key, in order.
    - per-DAY quota: remember (key, model) as spent and move on.
    - per-MINUTE quota: wait and retry the same pair (treating it as "move on" once cascaded
      through every model in seconds and skipped 48 stories).
    - timeout: next model. 5xx: brief backoff and retry."""
    last = None
    # A model that has already timed out twice goes to the back of the queue: on 12-21 and 12-22 the 10:00 prewrite
    # paid 90 s per call on a stuck model until the job was killed at 45 min, holding up the Shorts queue.
    for m in sorted(models, key=lambda m: _slow.get(m, 0) >= 2):
        if m.startswith("groq/"):
            r = _groq(m[5:], contents)
            if r:
                return r
            continue
        for ki in range(len(KEYS)):
            if (KEYS[ki], m) in _spent:
                continue
            for attempt in range(1, 5):
                _pace()
                try:
                    return _client(ki, kind).models.generate_content(model=m, contents=contents, config=config)
                except Exception as e:
                    last = e; s = str(e)
                    if "RESOURCE_EXHAUSTED" in s or "429" in s:
                        if "PerDay" in s:
                            _spent.add((KEYS[ki], m)); print(f"[ai] {m}: daily quota spent"); break
                        print(f"[ai] {m}: per-minute limit, waiting 35s"); time.sleep(35); continue
                    if "imeout" in s or "timed out" in s:
                        _slow[m] = _slow.get(m, 0) + 1; print(f"[ai] {m}: timeout"); break
                    if "503" in s or "500" in s:
                        time.sleep(6 * attempt); continue
                    break                                # 404/400: not usable, next
            else:
                continue
    if last is None:
        raise RuntimeError("all Gemini models exhausted for today")
    raise last


class _Text:
    def __init__(self, text):
        self.text = text


def _groq(model, contents):
    """One JSON answer from an open model on Groq's free tier (100 requests a day, 8,000 tokens a minute), or None. Text only."""
    import requests
    key = os.environ.get("GROQ_API_KEY", "").strip()
    if not key or any(not isinstance(c, str) for c in contents):
        return None
    for strict in (True, False):               # strict JSON mode answers 400 when its own JSON breaks: then ask once more without it
        body = dict(model=model, temperature=0.1, reasoning_effort="low", max_completion_tokens=3000,
                    messages=[{"role": "user", "content": "\n\n".join(contents) + "\n\nAnswer with one JSON object and nothing else."}])
        if strict:
            body["response_format"] = {"type": "json_object"}
        try:
            r = requests.post("https://api.groq.com/openai/v1/chat/completions", headers={"Authorization": "Bearer " + key}, timeout=60, json=body)
            if not r.ok:
                print(f"[ai] {model}: {r.status_code} {r.text[:160]}")
                if r.status_code == 400 and strict:
                    continue
                return None
            t = r.json()["choices"][0]["message"]["content"] or ""
            t = t[t.find("{"):t.rfind("}") + 1]
            json.loads(t)
            return _Text(t)
        except Exception as e:
            print(f"[ai] {model}: {str(e)[:100]}")
    return None


def json_call(prompt, models=TEXT_MODELS, parts=None, temperature=0.9):
    cfg = gt.GenerateContentConfig(response_mime_type="application/json", temperature=temperature)
    contents = (parts or []) + [prompt]
    r = _call(models, contents, cfg, kind="vision" if models is VISION_MODELS else "text")
    out = json.loads(r.text)
    if isinstance(out, list):                    # models sometimes wrap the object in a list
        out = next((x for x in out if isinstance(x, dict)), {})
    return out


def image_part(jpeg_bytes):
    return gt.Part.from_bytes(data=jpeg_bytes, mime_type="image/jpeg")


def tts(text, voice="Charon"):
    """WAV bytes. The TTS models read any style instruction aloud, so the text is sent bare."""
    cfg = gt.GenerateContentConfig(response_modalities=["AUDIO"], speech_config=gt.SpeechConfig(
        voice_config=gt.VoiceConfig(prebuilt_voice_config=gt.PrebuiltVoiceConfig(voice_name=voice))))
    r = _call(TTS_MODELS, [text], cfg, kind="tts")
    p = r.candidates[0].content.parts[0].inline_data
    if p.data[:4] == b"RIFF":
        return p.data
    import io, re, wave                                   # older models return raw PCM
    rate = int((re.search(r"rate=(\d+)", p.mime_type or "") or [0, 24000])[1])
    b = io.BytesIO()
    with wave.open(b, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(p.data)
    return b.getvalue()

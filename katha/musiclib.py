"""musiclib.py — our own devotional music library, made with ACE-Step 1.5 (2026-12-21, owner: "build music library").

Why: Shorts and the long-form use genmusic.py, a synth we wrote (soft pads and plucks), so no copyright match is ever
possible. It is safe but thin next to the Tamil devotional channels we compete with, whose beds are veena, flute,
nadaswaram and tanpura. ACE-Step 1.5 (MIT licence; its model card allows commercial use of what it makes) writes
real-sounding instrumentals from a text prompt. We call the public Hugging Face Space victor/ace-step-jam (MIT, the
ACE-Step 1.5 XL turbo model; the official ACE-Step Space failed to load its models on 12-21) through gradio_client.
Anonymous ZeroGPU use allows about five 2-minute tracks a day, so the library fills over a few days.

Nothing here reaches a video until the owner has listened: TRACKS marks each file approved=False, and make.py /
longform.py only ever take approved tracks (approved()). Listen in katha/music_lib/, then flip approved to True.

    python katha/musiclib.py            # make up to MAX_PER_RUN missing tracks from PLAN (music.yml runs this daily)
    python katha/musiclib.py --list
"""
import base64, json, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
LIB = HERE / "music_lib"
MANIFEST = LIB / "tracks.json"
SPACE = "victor/ace-step-jam"
MAX_PER_RUN = 5
SECONDS = 120

# name -> (mood, prompt). Moods match genmusic's story moods: devotional, epic, mystery, wonder.
PLAN = {
    "dawn_veena_mohanam": ("devotional", "Instrumental South Indian Carnatic temple devotional music, veena lead melody in raga Mohanam, soft tanpura drone, gentle mridangam, distant temple bells, peaceful dawn, slow and meditative, warm, spacious, 72 BPM, no vocals"),
    "margazhi_flute_hindolam": ("devotional", "Instrumental Carnatic bamboo flute (venu) melody in raga Hindolam, tanpura drone, soft ghatam, serene Margazhi dawn in a temple courtyard, slow and devotional, 70 BPM, no vocals"),
    "pilgrimage_epic_strings": ("epic", "Instrumental cinematic Indian devotional score, deep warm strings and soft choir pads with veena and temple bells, mountain pilgrimage at dusk, emotional slow build to a majestic swell, 70 BPM, no vocals"),
    "temple_festival_nadaswaram": ("epic", "Instrumental South Indian temple festival music, nadaswaram lead melody with thavil drums and cymbals, majestic joyful procession, bright and celebratory, 96 BPM, no vocals"),
    "night_lullaby_madhyamavati": ("devotional", "Instrumental gentle South Indian lullaby, solo veena in raga Madhyamavati with soft tanpura, night temple, tender and calm, very slow, 60 BPM, no vocals"),
    "ancient_temple_mystery": ("mystery", "Instrumental mysterious ancient Indian temple ambience, low drones, distant bells, sparse veena plucks, soft frame drum, suspenseful and curious, 68 BPM, no vocals"),
    "shiva_damaru_rising": ("epic", "Instrumental powerful Shiva devotional music, damaru and mridangam rhythms, deep drone, conch shell, rising intensity, ancient stone temple, 84 BPM, no vocals"),
    "murugan_heroic_devotion": ("epic", "Instrumental Tamil devotional music for a hill temple festival, nadaswaram and bamboo flute with mridangam and thavil, heroic yet devotional, festive, 90 BPM, no vocals"),
    "andal_longing_bhairavi": ("devotional", "Instrumental tender Carnatic devotional piece, violin and veena duet in raga Bhairavi, soft tanpura, longing and devotion, slow, 66 BPM, no vocals"),
    "chola_empire_grandeur": ("epic", "Instrumental epic South Indian historical score, nadaswaram fanfare, thavil war drums, sweeping strings, ancient empire grandeur, 88 BPM, no vocals"),
    "wonder_discovery_plucks": ("wonder", "Instrumental uplifting curious documentary music, plucked strings, bamboo flute and light percussion with South Indian colours, wonder and discovery, 92 BPM, no vocals"),
    "village_folk_parai": ("wonder", "Instrumental Tamil village folk music, parai drum and urumi melam with flute, earthy and lively, 100 BPM, no vocals"),
    "tanpura_meditation_bed": ("devotional", "Instrumental ambient meditation bed, tanpura drone with soft swells and faint temple bells, very sparse, calm and still, no drums, no vocals"),
    "reflective_piano_raga": ("wonder", "Instrumental gentle piano with Indian raga phrases and soft strings, reflective storytelling background, 76 BPM, no vocals"),
    "sunrise_conch_bells": ("devotional", "Instrumental sunrise at a South Indian temple, conch shell call, bells, distant nadaswaram, birdsong, slowly swelling strings and tanpura, hopeful, no vocals"),
    "dark_forest_suspense": ("mystery", "Instrumental dark forest suspense for an Indian legend, low strings ostinato, deep drums, eerie flute, tension building, 74 BPM, no vocals"),
}


def manifest():
    return json.loads(MANIFEST.read_text()) if MANIFEST.exists() else {}


def approved(mood=None):
    """Paths of tracks the owner has listened to and approved (optionally one mood). Empty until then."""
    m = manifest()
    return [LIB / f"{n}.mp3" for n, t in sorted(m.items())
            if t.get("approved") and (mood is None or t.get("mood") == mood) and (LIB / f"{n}.mp3").exists()]


def bed(out_wav, seconds, seed, moods=("devotional",)):
    """An approved-tracks bed at least `seconds` long: shuffled by seed, 4 s crossfades. None if none approved."""
    import random
    tracks = [t for m in moods for t in approved(m)]
    if not tracks:
        return None
    random.Random(seed).shuffle(tracks)
    seq, total = [], 0.0
    while total < seconds + 2:
        seq.append(tracks[len(seq) % len(tracks)]); total += SECONDS - 4
    if len(seq) == 1:
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(seq[0]), "-ar", "48000", "-ac", "2",
                        str(out_wav)], check=True)
        return out_wav
    args = sum([["-i", str(t)] for t in seq], [])
    chain, last = [], "[0:a]"
    for i in range(1, len(seq)):
        lab = f"[x{i}]"
        chain.append(f"{last}[{i}:a]acrossfade=d=4:c1=tri:c2=tri{lab}")
        last = lab
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *args, "-filter_complex", ";".join(chain), "-map", last,
                    "-ar", "48000", "-ac", "2", str(out_wav)], check=True)
    return out_wav


def _save(result, dst):
    wav = dst.with_suffix(".wav")
    if isinstance(result, str) and result.startswith("data:"):
        wav.write_bytes(base64.b64decode(result.split(",", 1)[1]))
    elif isinstance(result, str) and Path(result).exists():
        wav.write_bytes(Path(result).read_bytes())
    else:
        raise RuntimeError(f"unexpected result {str(result)[:120]}")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(wav), "-c:a", "libmp3lame", "-b:a", "192k", str(dst)],
                   check=True)
    wav.unlink()


def _loudness(p):
    out = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(p), "-af", "ebur128=framelog=quiet", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    for line in out.splitlines()[::-1]:
        if line.strip().startswith("I:"):
            return float(line.split()[1])
    return None


def run():
    from gradio_client import Client
    LIB.mkdir(exist_ok=True)
    m = manifest()
    todo = [n for n in PLAN if not (LIB / f"{n}.mp3").exists()]
    if not todo:
        print("[musiclib] library complete"); return 0
    import os
    c = Client(SPACE, token=os.environ.get("HF_TOKEN") or None, verbose=False)   # a free HF token raises the GPU quota
    made = 0
    for n in todo[:MAX_PER_RUN]:
        mood, prompt = PLAN[n]
        dst = LIB / f"{n}.mp3"
        t = time.time()
        try:
            r = c.predict(prompt, "[Instrumental]", float(SECONDS), 8, 7.0, -1, "", 0.8, api_name="/generate")
            _save(r, dst)
        except Exception as e:
            print(f"[musiclib] {n}: {type(e).__name__}: {str(e)[:300]}")
            if any(w in str(e).lower() for w in ("quota", "exceeded", "zerogpu", "limit")):
                break
            continue
        lufs = _loudness(dst)
        if lufs is None or lufs > -3:          # 12-21: a broken decode came out as full-scale noise (-0.2 LUFS)
            dst.unlink(); print(f"[musiclib] {n}: rejected, loudness {lufs}"); continue
        m[n] = dict(mood=mood, prompt=prompt, seconds=SECONDS, lufs=round(lufs, 1), model="ACE-Step 1.5 XL turbo",
                    space=SPACE, made=time.strftime("%Y-%m-%d"), approved=False)
        made += 1
        print(f"[musiclib] {n}: {time.time() - t:.0f}s, {lufs:.1f} LUFS")
    MANIFEST.write_text(json.dumps(m, indent=1, ensure_ascii=False))
    return made


if __name__ == "__main__":
    if "--list" in sys.argv:
        for n, t in manifest().items():
            print(f"{'OK ' if t.get('approved') else '-- '} {n:30} {t.get('mood'):10} {t.get('lufs')} LUFS")
    else:
        run()

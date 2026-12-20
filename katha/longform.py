"""Long-form story videos: 7 fact-checked chapters, ~8-10 min, landscape.

    python katha/longform.py --lang hi                       # next collection, render + upload
    python katha/longform.py --lang ta --collection mysteries --no-upload
    python katha/longform.py --lang hi --chapters 2 --no-upload   # quick local test

Each chapter is a deeper retelling (write.write(chapter=True)) through the same
checker, image vet and renderer as the Shorts. The intro only teases the chapter
titles - it may not introduce facts, because nothing checks it against a source.
Description carries YouTube chapter timestamps (watch-time) and every credit.
"""
import argparse, datetime as dt, json, os, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ai, aiart, bank, media, render, write
from langs import LANGS
from make import upload

from longcollections import COLLECTIONS, FRAME, LEDGER, ORDER, ledger, pick_collection   # noqa: F401


def segment(L, sentences, shots, hook, kicker, work, name, cta=None, line_shots=None):
    """Narrate + render one landscape segment; returns (mp4, seconds, caption cues from 0)."""
    text = " ".join(sentences)
    voice = work / f"{name}.wav"
    D = media.duration(voice) if voice.exists() else media.narrate(text, voice, edge_voice=L.get("edge"))
    asr = media.asr(voice, L["whisper"])
    wt = media.sentence_word_times(sentences, voice, D) or media.word_times(text.split(), asr, D)
    # No per-segment music since 2026-12-21: score() lays one continuous bed under the whole film, so the cuts
    # between chapters don't restart the music. (The library tracks this used to pick were never in the repo.)
    job = dict(L=L, sentences=sentences, word_times=wt, hook_text=hook, kicker=kicker, cta=cta,
               shots=shots, line_shots=line_shots, voice=voice, music=None,
               duration=D + 0.9, landscape=True)
    seg_dir = work / name; seg_dir.mkdir(exist_ok=True)
    out = render.render(job, work / f"{name}.mp4", seg_dir)
    import ytcaptions
    return out, media.duration(out), ytcaptions.sentence_cues(sentences, wt)


def narrate_all(L, items, work):
    """Voice every segment before rendering. If Gemini's free TTS runs out partway, re-voice ALL of them with
    edge-tts: a film that switches narrator mid-way sounds broken (director's cut, 2026-12-21)."""
    for name, sentences in items:
        media.narrate(" ".join(sentences), work / f"{name}.wav", edge_voice=L.get("edge"))
    if L.get("edge") and any((work / f"{name}.edge.mp3").exists() for name, _ in items) \
            and not all((work / f"{name}.edge.mp3").exists() for name, _ in items):
        print("[long] Gemini TTS ran out partway: re-voicing every segment with edge-tts for one consistent narrator")
        for name, sentences in items:
            media.narrate(" ".join(sentences), work / f"{name}.wav", edge_voice=L["edge"], force_edge=True)


def score(final, seconds, work, seed):
    """One continuous devotional bed under the whole film, ducked under the voice (genmusic, our own synthesis, no
    copyright claims). Before 2026-12-21 long-forms had no music at all: the library tracks segment() looks for are
    not in the repo, so CI rendered voice only. Any failure keeps the voice-only cut."""
    try:
        import genmusic, musiclib
        bed = musiclib.bed(work / "score.wav", seconds, seed, moods=("devotional", "epic"))   # approved tracks only
        if bed:
            print("[long] score from the approved music library")
        else:
            bed = genmusic.generate(work / "score.wav", seconds + 2, seed=seed, mood="devotional")
        out = work / "long_scored.mp4"
        fc = (f"[0:a]asplit=2[v1][v2];[1:a]aresample=48000,volume=0.20,afade=t=in:d=2.5,"
              f"afade=t=out:st={max(0.0, seconds - 4):.2f}:d=4[m];"
              f"[m][v2]sidechaincompress=threshold=0.025:ratio=7:attack=12:release=420[md];"
              f"[v1][md]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(final), "-i", str(bed), "-filter_complex", fc,
                        "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                        "-t", f"{seconds:.2f}", "-movflags", "+faststart", str(out)], check=True)
        print("[long] continuous devotional score mixed under the film")
        return out
    except Exception as ex:
        print(f"[long] score failed ({str(ex)[:100]}); voice-only cut")
        return final


def pick_shots(spec, chapters):
    """Pictures chosen by the script for the cold open / outro: [[chapter number, sentence index], ...]."""
    out = []
    for ci, li in spec or []:
        if 1 <= ci <= len(chapters):
            sh = next((x for x in chapters[ci - 1][2] if li in (x.get("lines") or [])), None)
            if sh is not None:
                out.append(sh["img"])
    return out


def thumbnail(img, text, L, kicker, out):
    from PIL import Image, ImageDraw
    import numpy as np  # noqa
    W, H = 1280, 720
    im = img.convert("RGB")
    s = max(W / im.width, H / im.height); im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1))
    im = im.crop(((im.width - W) // 2, (im.height - H) // 2, (im.width - W) // 2 + W, (im.height - H) // 2 + H))
    a = np.array(im).astype(np.float32)
    a = np.clip((a - 128) * 1.15 + 128, 0, 255)
    grad = np.clip(1.0 - np.linspace(0, 1, W)[None, :, None] * 1.4, 0, 1) * 0.75
    a = a * (1 - grad)
    im = Image.fromarray(a.astype("uint8")).convert("RGBA")
    f = render.font(L, 128)
    words = text.split()
    lines = render.wrap(words, f, 760)
    while len(lines) > 3:
        f = render.font(L, f.size - 12); lines = render.wrap(words, f, 760)
    if len(lines) >= 2 and len(lines[-1]) == 1 and len(words) >= 3:   # no orphan word on the last line
        half = (len(words) + 1) // 2
        lines = [words[:half], words[half:]]
        while max(f.getlength(" ".join(l)) for l in lines) > 1180:
            f = render.font(L, f.size - 8)
    d = ImageDraw.Draw(im)
    y = 120
    for i, ln in enumerate(lines):
        d.text((60, y), " ".join(ln), font=f, fill=(255, 176, 0, 255) if i == len(lines) - 1 else (255, 255, 255, 255),
               stroke_width=10, stroke_fill=(0, 0, 0, 255))
        y += int(f.size * 1.25)
    p = render.pill(kicker, render.font(L, 44), render.SAFFRON)
    im.alpha_composite(Image.fromarray(p), (60, 40))
    im.convert("RGB").save(out, "JPEG", quality=90)
    return out


def ts(sec):
    sec = int(sec)
    return f"{sec // 60}:{sec % 60:02d}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", default="hi")
    ap.add_argument("--collection")
    ap.add_argument("--chapters", type=int, default=None, help="default: the prewritten film's own count, else 7")
    ap.add_argument("--no-upload", action="store_true")
    ap.add_argument("--out", default=str(HERE / "out"))
    a = ap.parse_args()
    L = LANGS[a.lang]
    # Claude-written long-form for today (experiment from 2026-10-29, see longplan.py): its collection wins.
    # GitHub fires the long-form cron up to 26 h late (Wed 12-02 08:10 ran Thu 12-03 10:07): that run missed
    # te_2026-12-02.json, wrote every chapter live and died on Gemini's daily quota. So a late run takes the newest
    # script of the last 2 days that no long-form has used yet.
    today = dt.datetime.now(dt.timezone.utc).date()
    last = max((r["date"] for r in ledger() if r["lang"] == a.lang), default="")
    pre_p = next((p for p in (HERE / "prewritten_long" / f"{a.lang}_{today - dt.timedelta(days=d)}.json" for d in (0, 1, 2))
                  if p.exists() and p.stem[len(a.lang) + 1:] > last), None)
    pre = json.loads(pre_p.read_text(encoding="utf-8")) if pre_p and not a.collection else None
    if pre:
        print(f"[long] using Claude-written {pre_p.name}: {len(pre['chapters'])} chapters, {pre['collection']}")
    if a.chapters is None:
        a.chapters = len(pre["chapters"]) if pre else 7
    cid = pre["collection"] if pre else pick_collection(a.lang, a.collection)
    col = COLLECTIONS[cid]
    used = {k for r in ledger() if r["lang"] == a.lang for k in r["keys"]}
    cands = [s for s in col["pool"](a.lang) if s["key"] not in used] or col["pool"](a.lang)
    work = Path(a.out) / f"{dt.date.today()}_long_{a.lang}_{cid}"; work.mkdir(parents=True, exist_ok=True)
    print(f"[long] {a.lang} / {cid}: {len(cands)} candidates")

    chapters = []                                    # (entry, script, shots, sources)
    claude_n = 0
    if pre:
        by_key = {x["key"]: x for x in bank.S}
        order = [by_key[c["key"]] for c in pre["chapters"] if c["key"] in by_key]
        scripts = {c["key"]: c["script"] for c in pre["chapters"]}
        # A hand-made film may point a chapter at its own sources ("Title#phrase" passages) and art style.
        own = {c["key"]: c for c in pre["chapters"]}
        cands = order + [x for x in cands if x["key"] not in scripts]      # spares if a chapter fails
    for e in cands:
        if len(chapters) >= a.chapters:
            break
        try:
            mine = (own.get(e["key"]) if pre else None) or {}
            sources = media.wiki(mine.get("wiki") or e["wiki"])
            if not sources:
                continue
            src = "\n\n".join(f"### {x['title']}\n{x['text']}" for x in sources)
            s = None
            if pre and e["key"] in scripts:
                # One Gemini CHECK instead of the writer's rounds; a failing chapter is rewritten as before.
                w0, w1 = (int(x * 1.8) for x in L.get("words", (85, 110)))
                sc = scripts[e["key"]]
                c = ai.json_call(write.CHECK.format(lang_name=L["name"], w0=w0, w1=w1, source=src[:14000],
                                                    script="\n".join(sc["sentences"]), **write.CHAPTER,
                                                    claims="\n".join("- " + x for x in sc.get("claims_en", []))),
                                 models=ai.CHECK_MODELS, temperature=0.1)
                if c.get("ok"):
                    s = sc; claude_n += 1
                    print(f"[long] Claude chapter {e['key']} passed the check")
                else:
                    print(f"[long] Claude chapter {e['key']} failed the check, Gemini rewrites it: {c.get('problems', [])[:2]}")
            if s is None:
                s, _ = write.write(e, a.lang, L, src, chapter=True)
            # Every claim, not the first four: a chapter's later lines bring in things (the Lepakshi Nandi, claim 8)
            # whose photos the vet otherwise rejects as "not this story".
            story_en = f"{e['key'].replace('_', ' ')} - " + "; ".join(s.get("claims_en", []))
            # Illustrated scenes first (aiart.py, owner 2026-11-23: "clickbait images for long form too"), one per two
            # lines; Wikimedia when AI art is off or fails.
            shots = aiart.shots(s, mine.get("kind") or e.get("kind"), a.lang, L["name"], story_en, every=2, wide=True) \
                if aiart.enabled() else None
            if not shots:
                shots = media.images(e, s.get("visuals"), story_en, need=8, lines=s["sentences"])
            if len(shots) < 4:
                print(f"[long] skip {e['key']}: {len(shots)} images"); continue
            chapters.append((e, s, shots, sources))
            print(f"[long] chapter {len(chapters)}: {e['key']} ({len(' '.join(s['sentences']).split())} words)")
        except Exception as err:
            print(f"[long] skip {e['key']}: {str(err)[:150]}")
    if len(chapters) < min(3, a.chapters):
        raise SystemExit(f"only {len(chapters)} chapters passed")

    # The Claude frame teases its own chapter titles, so it only stands if every chapter is Claude's, in order.
    # A frame marked "stands_alone" names no chapter title, so it also survives a chapter Gemini had to rewrite.
    same_order = pre and [c[0]["key"] for c in chapters] == [c["key"] for c in pre["chapters"]][:len(chapters)]
    if pre and pre.get("frame") and same_order and (claude_n == len(chapters) or pre["frame"].get("stands_alone")):
        fr = pre["frame"]
    else:
        fr = ai.json_call(FRAME.format(lang_name=L["name"], audience=L["audience"], theme=col["theme"],
                                       chapters="\n".join(f"{i + 1}. {c[1]['title']}" for i, c in enumerate(chapters))))
    (work / "frame.json").write_text(json.dumps(fr, ensure_ascii=False, indent=1), encoding="utf-8")
    best = sorted([sh for c in chapters for sh in c[2]], key=lambda x: -x["score"])
    if any(sh.get("ai") for c in chapters for sh in c[2]):
        # The intro teases every chapter with its opening close-up (scene 1 of each chapter) instead of four
        # pictures from chapter 1.
        firsts = [c[2][0] for c in chapters]
        best = firsts + [sh for sh in best if all(sh is not f for f in firsts)]

    narrate_all(L, [("s00_intro", fr["intro"])] + [(f"s{i:02d}_{c[0]['key']}", c[1]["sentences"])
                                                   for i, c in enumerate(chapters, 1)] + [("s99_outro", fr["outro"])], work)
    parts, marks, t = [], [], 0.0
    intro_imgs = pick_shots(fr.get("intro_shots"), chapters) or [b["img"] for b in best[:4]]
    intro, d, cc = segment(L, fr["intro"], intro_imgs, fr["thumb_text"], fr["kicker"], work, "s00_intro")
    caps = list(cc)
    parts.append(intro); marks.append((0.0, fr.get("intro_label", "Intro"))); t += d
    for i, (e, s, shots, _) in enumerate(chapters, 1):
        kick = f"{fr.get('chapter_word', '')} {i}/{len(chapters)}".strip()
        mp4, d, cc = segment(L, s["sentences"], [x["img"] for x in shots], s["hook_text"], kick, work, f"s{i:02d}_{e['key']}",
                         line_shots=media.line_plan(shots, len(s["sentences"])) if any(x.get("lines") for x in shots) else None)
        caps += [(a + t, b + t, x) for a, b, x in cc]
        parts.append(mp4); marks.append((t, f"{i}. {s['title']}")); t += d
        print(f"[long] rendered chapter {i} ({d:.0f}s)")
    outro_imgs = pick_shots(fr.get("outro_shots"), chapters) or [b["img"] for b in best[4:8]] or [best[0]["img"]]
    outro, d, cc = segment(L, fr["outro"], outro_imgs, fr["thumb_text"],
                       fr["kicker"], work, "s99_outro", cta=fr.get("subscribe"))
    caps += [(a + t, b + t, x) for a, b, x in cc]
    parts.append(outro); marks.append((t, fr.get("outro_label", "Outro"))); t += d

    lst = work / "parts.txt"
    lst.write_text("".join(f"file '{p.resolve()}'\n" for p in parts))
    final = work / "long.mp4"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst),
                    "-c", "copy", "-movflags", "+faststart", str(final)], check=True)
    final = score(final, t, work, seed=sum(map(ord, cid)))
    # A picture made for the thumbnail (face right, room for the title left); else the best chapter picture.
    first = chapters[0]
    t_scene = fr.get("thumb_scene") or (first[2][0].get("scene") if first[2][0].get("ai") else None)
    t_img = aiart.thumbnail_image(t_scene, "myth" if fr.get("thumb_scene") else first[0].get("kind"), a.lang)
    thumb = thumbnail(t_img or best[0]["img"], fr["thumb_text"], L, fr["kicker"], work / "thumb.jpg")
    print(f"[long] {final} {t / 60:.1f} min")

    credit = ["Sources (Wikipedia, CC BY-SA 4.0): " + ", ".join(sorted({x["title"] for c in chapters for x in c[3]})),
              "Images (Wikimedia Commons):"]
    seen = set()
    any_ai = any(sh.get("ai") for c in chapters for sh in c[2])
    for c in chapters:
        for sh in c[2]:
            if sh["file"] not in seen and not sh.get("ai"):
                seen.add(sh["file"]); credit.append(f"- {sh['file'][5:]} - {sh['artist']} - {sh['license']}")
    if not seen:
        credit.pop()                                     # no Commons pictures: drop the empty heading
    if any_ai:
        credit.append("Illustrations: AI-generated for this video (aiart.py).")
    tags = [h.lstrip("#").strip() for h in fr.get("hashtags", [])]
    desc = (fr["description"] + "\n\n" + "\n".join(f"{ts(m[0])} {m[1]}" for m in marks) + "\n\n"
            + " ".join("#" + x.replace(" ", "") for x in tags[:6]) + "\n\n" + "\n".join(credit))
    meta = dict(title=fr["title"], description=desc, tags=tags + ["ajab gajab", "stories", L["name"]], lang=a.lang,
                comment=fr["outro"][0], captions=caps, long=True, synthetic=any_ai)
    (work / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    if a.no_upload:
        return
    cfg = os.environ.get("CHANNEL_CONFIG") or (HERE.parent / "CHANNEL_Ajab_Gajab_Facts_CONFIG.json").read_text()
    vid = upload(final, meta, cfg, thumb=thumb)
    print(f"[upload] https://youtube.com/watch?v={vid}")
    led = ledger()
    led.append(dict(date=str(dt.date.today()), lang=a.lang, collection=cid, keys=[c[0]["key"] for c in chapters],
                    video_id=vid, title=fr["title"], minutes=round(t / 60, 1),
                    by="claude" if pre and claude_n == len(chapters) else ("mixed" if claude_n else "gemini"),
                    claude_chapters=claude_n))
    LEDGER.write_text(json.dumps(led, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()

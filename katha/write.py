"""Script writer + independent fact/language checker."""
import re

import ai

WRITE = """You write viral YouTube {fmt} narration for {audience}.
Language: {lang_name} ONLY, in its native script. Names of people/places in native script too.

STORY SOURCE (English Wikipedia; the ONLY facts you may use):
<<<
{source}
>>>

Write a {lang_name} {fmt} about: {topic_hint}
{angle_line}{proven_line}
SPINE: build the whole story on the ONE most astonishing, specific fact in the source - a physical oddity, an
impossible-seeming feat, an unsolved question, a shocking twist. NOT generic praise, heritage-list status,
"beautiful architecture", district names, distances or administrative detail.
CHARACTER FIRST (owner, 2026-11-23: the story channels with 500k+ median views in this niche all do this): tell it
through ONE character the viewer can picture - a deity, saint, king, queen, builder, rebel, child or animal - who
wants something and runs into resistance: a clash, a dare, a test, a refusal, a bargain, a curse, a gamble. The
place or object is the setting, never the hero; a temple or monument story is told through the person who built,
defied, found, guarded or lost it. {hook_who}
{lang_rules}
HARD RULES
- {w0}-{w1} words total. {nsent} short spoken sentences. Every sentence must earn its place.
- STRUCTURE (an open loop, the answer withheld until it pays off):
  1. HOOK (sentence 1): the character in the middle of the single most astonishing true moment, under 12
     words. It SHOULD state the astonishing fact; what it withholds is the explanation (how / why / who), which
     is the reveal.
     No greeting, no "आज हम", no channel name, no "दोस्तों". Start mid-action.
  2. CONTEXT (1 sentence; 2 only if the story is lost without it): where/when/who, concrete names and numbers
     from the source, told as part of the action, never as a background lecture. (Our analytics, 2026-12-01: the
     middle is where our Shorts lose people. The top quarter keeps 0.62 of viewers at the halfway point, the
     bottom quarter 0.49.)
  3. ESCALATION (2-3 sentences): each adds a stranger detail or a wrong guess; never give away the answer.
  4. REVEAL (second-to-last sentence): the answer/twist, clearly stated - the moment the hook pays off.
  5. {ending_struct}
  Every sentence must follow logically from the one before; a viewer must never feel lost.
- CLEAN: no gore, blood, wounds, torture, corpses described, sexual content or cruelty in detail. Never mention breasts,
  nudity, seduction or sex, even when the source does: tell the story without that detail ("a strange mark"). Deaths and
  battles are stated plainly in a few words, never graphically. Suitable for a family audience.
- Mythology and legends are framed as what the scripture/legend says ("पुराणों के अनुसार", "मान्यता है"),
  never as historical fact. History and places: only what the source states as fact.
- Respectful toward every deity, faith, community and region. No claims about other religions.
  No miracle/medical/superstition claims stated as true. No politics. No living people.
- NEVER touch disputed religious sites or episodes of temple/mosque destruction, conversion or
  conflict between communities (e.g. Ayodhya, Gyanvapi, Mathura, invasions framed as faith vs faith).
  If the source goes there, leave that part out entirely and tell a different part of the story.
- Make it RELATABLE to this audience: where it fits naturally, connect to their region, festival,
  temple, food or saying - but only with facts the source supports.
- {ending_rule}
- {voice}
- SOUND LIKE A PERSON, NOT AN AI (owner, 2026-10-28: viewers were calling the channels "AI slop"). Tell it the way
  a sharp friend would across a table: plain words, one idea per sentence, sentence lengths that vary (a 3-word line
  next to a 15-word one). Specific nouns beat adjectives. One dry aside or reaction of your own is welcome.
  NEVER use these AI tells (or their equivalent in {lang_name}): "the twist", "here's the thing", "but here's where it
  gets", "little did they know", "what happened next", "you won't believe", "a testament to", "stands as",
  "to this day remains", "a mere", "delve", "unravel", "shrouded in mystery", "the real X? ...", "not just X, but Y",
  lists of three adjectives, a colon reveal ("The answer: ..."), an exclamation mark, or a moral at the end.

Return JSON:
{{"title": "{title_rule}",
 "hook_text": "on-screen hook, max 6 words, {lang_name}: the character and the shocking act, the punchiest words in the script",
 "kicker": "{kicker_rule}",
 "sentences": ["..."],
 "cta": "max 3 words in {lang_name} meaning 'comment below'",
 "description": "2 short lines in {lang_name}",
 "hashtags": ["5 hashtags without #, mix {lang_name} and English"],
 "visuals": ["3-6 English Wikimedia Commons search phrases, one per distinct thing your lines show (the specific pillar, painting, statue, hill or person), most specific first, each naming the place"],
 "claims_en": ["every factual claim in the script, in English, one per item"],
 "scenes": ["one English image prompt PER SENTENCE (same count and order as sentences) for an illustrated still: the character in that moment - who, doing what, the face and its emotion, the setting, the light, the camera framing. Scene 1 is an extreme close-up of the main character's face at the peak of emotion: this frame decides whether people stop scrolling. Deities in their traditional iconography, dignified and fully clothed. Period-accurate clothes and places. Never text, letters, logos, blood, gore or living people."]}}
{feedback}"""

# Titles by what our own Shorts did (2026-12-23, owner: "clickbait titles ... are must"; 83 en and 61 ta Shorts).
# en winners: "How a German Horse Fooled Scientists Into Thinking It Knew Math" 3,007, "Why a Desert Crater Has Been on
# Fire Since 1971" 1,586, "They Dynamited Jefferson Off Rushmore and Started Over" 1,418. en losers, all 6-42 views, are
# the shape this prompt used to ask for: an unknown name, then a teaser ("Jay Gould tried to corner America's gold. Then
# Grant moved 🤯"). ta winners end in a real question (தெரியுமா 57k, ஏன் 8.9k and 7.5k).
_TITLE = ("{lang_name} title, 40-60 chars: honest clickbait. One claim so strange people have to check it, and every "
          "word TRUE to the story. ")
TITLE_RULES = {
    "English": _TITLE + (
        "Start with How, Why, They, This or A/The + a ROLE anyone can picture (a horse, a tycoon, a blind boy, the Navy), "
        "then the impossible-sounding thing that really happened, in plain words with one concrete detail (a place, a "
        "number, a year, an everyday object). Models: 'How a German Horse Fooled Scientists Into Thinking It Knew Math', "
        "'Why a Desert Crater Has Been on Fire Since 1971', 'They Dynamited Jefferson Off Rushmore and Started Over'. "
        "Use a person's name only when most Americans know it. NEVER the shape '<unknown name> did X. Then Y...' and never "
        "a bare 'Why?' at the end. No vague words like secret or mystery, no ALL CAPS, no exclamation mark, no hashtags, "
        "NO emoji."),
    "Tamil": _TITLE + (
        "Name the god, king, saint, temple or town everyone in Tamil Nadu knows, state the shocking act or odd custom, and "
        "close on the real question the story answers (ஏன், யார், எது தெரியுமா, என்ன ஆச்சு). Spoken Tamil, not textbook. "
        "Never vague words like secret/mystery on their own, no exclamation mark, no hashtags. End with exactly ONE emoji "
        "that fits the feeling: 😱 🤯 🔥 ⚔️ 👑 🙏 🚩 (🚩 and 🙏 only for devotional stories)."),
}


def title_rule(lang_name):
    return TITLE_RULES.get(lang_name, TITLE_RULES["Tamil"].replace("everyone in Tamil Nadu knows", "every {lang_name} "
                           "speaker knows").replace(" (ஏன், யார், எது தெரியுமா, என்ன ஆச்சு). Spoken Tamil", ". Spoken "
                           "{lang_name}")).replace("{lang_name}", lang_name)


# English = Wait, That's Real?, for American adults who have never heard of the story (viewer review, 2026-12-23: "would I
# subscribe?" No: the videos opened on names nobody knows ("The Tuttle family...", "Stig Gavlen...") and showed the same
# three photos again and again). The other languages tell gods, saints and kings their audience does know.
HOOK_WHO = {"English": "In the hook call them by what they ARE, never by an unknown name (see ENGLISH below)."}
SHOWS_EN = {
    "SURVIVED IT": "someone lived through what should have killed them",
    "BIG MISTAKE": "one error, order or bright idea with absurd consequences",
    "GOT AWAY WITH IT": "a con, prank, heist, hoax, bluff or escape",
    "ANIMAL LEGENDS": "an animal that did a human's job, or outsmarted people",
    "STRANGE PLACE": "a place that should not exist, or a town with an impossible rule",
    "BUILT ANYWAY": "something everybody said could not be built, moved or fixed",
    "ODD TRADITION": "a custom that sounds made up and is still kept",
}
LANG_RULES = {"English": """ENGLISH (Wait, That's Real?; American adults, mostly men 35-65, who have never heard of this story):
  - HOOK: the impossible-sounding fact itself, so plain that a stranger can picture it and wants to argue with it. Say who by
    ROLE: "two astronauts", "a math teacher", "a Navy pilot", "a bear". A person's or a small town's name in the hook is a
    mistake unless every American knows it. Models: "Two astronauts told Mission Control they could see Santa." "A
    little girl called Santa and reached a military command center." "The Air Force dropped live beavers out of a plane."
  - Give at most TWO names in the whole script, each once, after the hook, and only if the story needs them.
  - Sentence 2 answers "when and where was this" in passing, and the story is already moving.
  - One line in the middle must raise the stakes or turn the story ("Then the phone rang again.").
  - LAST LINE: the detail people repeat to a friend, or a question with two honest answers. Not a summary.
  - American units (feet, miles, pounds) when the source gives them, and everyday words a 12-year-old knows.
  - PHOTOS decide whether this Short looks real: it is told entirely with real archive photos, a new one every 2-3
    seconds. Every line must name something that can be SEEN in a photo. "visuals" for English: 8-10 short searches (2-4
    words each), in story order, the first one showing the hook itself, then the people, the place, the objects and the
    period ("Gemini 6 launch", "Walter Schirra", "Mission Control 1965").
""",
              # 2026-12-31 (owner: "go ahead with all the changes needed"): the big Tamil Shorts of small channels open on a
              # plain everyday puzzle; ours opened on "according to Puranic tradition" and names nobody uses at home.
              "Tamil": """TAMIL (families in Tamil Nadu, watching between chores; they know the big gods and temples, not the texts).
  These rules win over every other rule here, "CHARACTER FIRST" and "start mid-action" included:
  - SENTENCE 1 IS A PLAIN QUESTION ending in "?", the way someone standing in that temple would ask the person next to
    them: at most 12 everyday spoken words, holding the odd fact itself. Model (never reuse it): "எல்லாப் பூவும் சாமிக்கு
    வைக்கிறோம், தாழம்பூ மட்டும் ஏன் வைக்கிறதில்ல?" The question needs no character when the story is about a place or a custom.
  - Before the answer NEVER use "புராணப்படி", "தல புராணம்", the name of a text, a date, a district, or a king or sage most
    families could not place. The only name in sentence 1 is a god, temple or town everybody knows.
  - A temple or a custom is told from TODAY: what a visitor sees, touches, brings or does there. At most two sentences of
    legend, told as belief in spoken words ("சொல்றாங்க", "நம்பிக்கை") at the point where it answers the question.
  - Everyday spoken Tamil from start to end, no textbook words. Say one thing once.
  - Scene 1 shows the very thing the question is about, close up.
"""}


# 2026-12-31 (bank.PLACES): the Shorts that won Wait, That's Real? its followers were about a place everybody can picture.
PLACE_RULES = """THIS STORY IS ABOUT A FAMOUS PLACE OR OBJECT, and it is the star. These rules win over the ones above and over "CHARACTER FIRST":
  - Say its famous name in sentence 1 AND in the title, with the odd fact in the same breath. Models (never reuse them): "The
    Eiffel Tower was only supposed to stand for twenty years." "Hoover Dam was finished two years early." A place most
    Americans have not heard of is called what it is ("a lake in Louisiana"), and its name comes in sentence 2.
  - At least five lines describe something you would SEE there: how big, what shape, what is on it, under it or beside it.
    People only move the story along, called by their role.
  - "visuals": every search names the place, the most famous view of it first, then the parts and the moments the lines describe.
  - End on what is still there to see today, if the source says so.
"""


def rules_for(entry, lang_name):
    """The channel's own rules for one story: LANG_RULES, and PLACE_RULES for a famous place on Wait, That's Real?."""
    return LANG_RULES.get(lang_name, "") + (PLACE_RULES if lang_name == "English" and entry.get("place") else "")


def question_first(sentences):
    """Tamil Shorts open on a question (LANG_RULES). One checker-style problem when they do not."""
    first = (sentences or [""])[0].strip().rstrip('"\u201d\u2019\'')
    return [] if first.endswith("?") else [f"Sentence 1 must be a plain spoken question ending in '?': {first}"]


def kicker_rule(lang_name):
    if lang_name == "English":
        return ("the show this story belongs to, EXACTLY one of: " + "; ".join(f"{k} ({v})" for k, v in SHOWS_EN.items())
                + "; or TRUE STORY if none fits").replace('"', "'")
    return f"1-2 word label in {lang_name}, e.g. the equivalent of MYSTERY / TRUE STORY / LEGEND"


CHECK = """You are a strict fact-checker and native {lang_name} editor.

SOURCE (English Wikipedia):
<<<
{source}
>>>

SCRIPT ({lang_name}):
{script}

CLAIMS (English, as the writer listed them):
{claims}

Check:
1. Every claim in the script is supported by the SOURCE. Legend/scripture content must be framed as legend.
   Numbers, names, dates and places must match the SOURCE exactly.
2. The script is natural, correct {lang_name} in native script (no wrong-script words, no grammar errors
   a native speaker would notice), {w0}-{w1} words, built on one astonishing specific fact (not generic praise), opens with a hook (no greeting), {ending_check}.
3. Structure: hook -> context -> escalation -> reveal -> {ending_name}. The hook is SUPPOSED to state the astonishing
   fact, or to ask it as a plain question; only the explanation (how/why/who) should wait for the reveal near the end. Do
   not flag a hook for stating the fact itself or for being a question. Rounded numbers marked "about/around/more than" that stay true to the source are fine; each sentence must follow logically. No graphic violence/gore/blood/sexual detail.
4. Nothing disrespectful to any faith/community, no politics, no living people, no medical/miracle claims as fact.
   REJECT anything touching disputed religious sites or temple/mosque destruction or inter-community conflict.
5. Title and hook are strong clickbait AND true to the story (reject a claim the SOURCE does not support).
6. Voice: reject ONLY if the script uses a stock AI phrase ("the twist", "here's the thing", "little did they know",
   "a testament to", "a mere", "shrouded in mystery", "not just X but Y", a colon reveal, an exclamation mark) or its
   {lang_name} equivalent; name the phrase and give a plain replacement. Do not reject for style otherwise.

Return JSON: {{"ok": true/false, "problems": ["specific problem + fix"], "fixed_sentences": [only if ok is false
and the problems are small wording issues: the corrected full sentence list, else []]}}"""


# Ending (2026-10-28): every Short closing on "Would you...?" was itself a template viewers spotted. The question
# must be one only THIS story could prompt; a dry closing line is allowed when it lands harder.
SHORT = dict(fmt="Shorts", nsent="7-9", ending_struct="ENDING (last sentence): a short question only THIS story could prompt, or a dry closing line that lands the reveal.",
             ending_rule='Last sentence = either a question only this story could prompt (never generic: no "Would you...?", "Had you heard?", "What do you think?") or one dry, specific closing line. Pick whichever is stronger.',
             ending_check="ends with a story-specific question or a dry closing line (never a generic question)", ending_name="ending")
# One longer festival-day Short (festivals.LONG_KEYS, 2026-12-22): ~60-75 s, the same Shorts ending.
LONG = dict(SHORT, fmt="longer Shorts (60-75 seconds)", nsent="13-17")
LONG_SCALE = 1.9                     # festivals.LONG_SCALE (write.py stays free of the festival calendar)
# A chapter of a long video: deeper, and it lands instead of asking (one question at the very end of the video).
CHAPTER = dict(fmt="long-video chapter", nsent="12-16", ending_struct="LANDING (last sentence): one line that lands the chapter with a sense of wonder - no question, no 'comment'.",
               ending_rule="Last sentence lands the chapter with a sense of wonder. No question, no call to comment or subscribe.",
               ending_check="ends by landing the chapter (no question needed)", ending_name="landing line")


# Deterministic backstop for the voice rule above, English only (the checker covers the other languages).
AI_TELLS = re.compile(r"\b(the twist|here'?s the thing|here'?s where it gets|little did (they|he|she) know|what happened next|"
                      r"you won'?t believe|a testament to|stands as a|a mere|delve|unravel|shrouded in mystery|"
                      r"would you have|had you heard|what do you think)\b|!|\bnot just\b.{1,40}\bbut\b", re.I)


def ai_tells(sentences):
    """Stock AI phrasings found in an English script, as checker-style problems."""
    out = []
    for x in sentences:
        m = AI_TELLS.search(x)
        if m:
            out.append(f'Remove the stock phrasing "{m.group(0)}" in: {x}')
    return out


def write(entry, lang, L, source, max_rounds=4, chapter=False):
    """Return (script dict, check dict) or raise if no version passes."""
    feedback = ""
    mode = CHAPTER if chapter else LONG if entry.get("long") else SHORT
    scale = 1.8 if chapter else LONG_SCALE if entry.get("long") else 1.0
    hint = entry["key"].replace("_", " ")
    for rnd in range(max_rounds):
        w0, w1 = (int(x * scale) for x in L.get("words", (85, 110)))
        voice = L.get("voice") or (f"Natural spoken {L['name']}, like a gripping storyteller at a chai stall. No English "
                                   f"words unless they are everyday in spoken {L['name']}.")
        s = ai.json_call(WRITE.format(audience=L["audience"], lang_name=L["name"], title_rule=title_rule(L["name"]), source=source[:14000], voice=voice,
                                      hook_who=("A temple or custom story may open without a character (see TAMIL below)." if lang == "ta" and not chapter else
                                                HOOK_WHO.get(L["name"], "Name that character in the hook and keep the camera on them.")),
                                      lang_rules="" if chapter and lang == "ta" else rules_for(entry, L["name"]), kicker_rule=kicker_rule(L["name"]),
                                      topic_hint=hint, w0=w0, w1=w1, feedback=feedback, **mode,
                                      angle_line=(f"ANGLE (this IS the spine; tell this moment, not the source's better-known episodes): "
                                                  f"{entry['angle']}") if entry.get("angle") else "",
                                      proven_line=("\nTITLES THAT GOT THE MOST VIEWS ON THIS CHANNEL (match their style and "
                                                   "curiosity gap, never copy their topic): " + " | ".join(entry["proven"]))
                                      if entry.get("proven") else ""))
        script = "\n".join(s["sentences"])
        c = ai.json_call(CHECK.format(lang_name=L["name"], w0=w0, w1=w1, source=source[:14000], script=script, **mode,
                                      claims="\n".join("- " + x for x in s.get("claims_en", []))),
                         models=ai.CHECK_MODELS, temperature=0.1)
        if lang == "en" and (tells := ai_tells(s["sentences"])):
            c = {"ok": False, "problems": c.get("problems", []) + tells, "fixed_sentences": []}
        if lang == "ta" and not chapter and (q := question_first(s["sentences"])):
            c = {"ok": False, "problems": c.get("problems", []) + q, "fixed_sentences": []}
        print(f"[write] round {rnd + 1}: {len(script.split())} words, ok={c.get('ok')} {c.get('problems', [])[:3]}")
        if c.get("ok"):
            return s, c
        if c.get("fixed_sentences") and rnd == max_rounds - 1:
            s["sentences"] = c["fixed_sentences"]
            c2 = ai.json_call(CHECK.format(lang_name=L["name"], w0=w0, w1=w1, **mode, source=source[:14000], script="\n".join(s["sentences"]),
                                           claims="\n".join("- " + x for x in s.get("claims_en", []))), models=ai.CHECK_MODELS, temperature=0.1)
            if c2.get("ok"):
                return s, c2
        feedback = ("\nYour previous draft:\n" + script + "\n\nA checker REJECTED it. EDIT that draft minimally to fix ALL "
                    "of these, changing nothing else:\n" + "\n".join("- " + p for p in c.get("problems", [])))
    raise RuntimeError(f"no script passed the check for {entry['key']}/{lang}")

"""Long-form collections, rotation and the intro/outro prompt (split out of longform.py on 2026-10-29).

Kept free of the render stack so the Claude routine can plan long-forms (longplan.py) with only bank.py.
"""
import json
from pathlib import Path

import bank

HERE = Path(__file__).resolve().parent
LEDGER = HERE / "longform_ledger.json"

# Collections. `pool(lang)` returns candidate stories in preference order; regional
# stories are welcome in any language in long-form (a Tamil viewer will watch 9
# minutes about Konark), but the language's own region goes first.
def _by(kinds=None, keys=None):
    def pool(lang):
        c = [s for s in bank.S if (keys and s["key"] in keys) or (kinds and s["kind"] in kinds)]
        return sorted(c, key=lambda s: (s["lang"] not in (lang,), s["lang"] != "all"))
    return pool

COLLECTIONS = {
    "mysteries": dict(theme="India's most mysterious and unbelievable places", pool=_by(kinds={"wonder", "folk"})),
    "mahabharata": dict(theme="untold stories of the Mahabharata", pool=_by(keys={
        "ekalavya", "karna_kavacha", "barbarika", "bhishma_vow", "abhimanyu", "ashwatthama", "gandhari", "yaksha_prashna",
        "draupadi_akshaya", "karna_after", "krishna_last_day", "samba_pestle", "ganesha_scribe"})),
    "gods": dict(theme="surprising stories of the gods and their families", pool=_by(keys={
        "ganesha_head", "ganesha_kartikeya_race", "riddhi_siddhi", "kartikeya_wives", "hanuman_sun", "hanuman_son",
        "shiva_ganga_jata", "alakshmi", "garuda_vishnu", "ravana_kailash", "vamana_bali", "samudra_manthan", "parashurama"})),
    "devotion": dict(theme="legends of devotion that moved the gods", pool=_by(keys={
        "gajendra_moksha", "dhruva", "prahlada_narasimha", "prahlad_after", "markandeya", "savitri_satyavan", "nachiketa",
        "sudama", "shabari", "jatayu", "kannappa", "meera", "tukaram", "kanhopatra", "andal", "narsinh_mehta"})),
    "marvels": dict(theme="India's mind-blowing engineering, science and space feats", pool=_by(kinds={"engineering", "space", "science"})),
    "wild": dict(theme="India's most incredible animals and natural wonders", pool=_by(kinds={"animal", "nature"})),
    "legends": dict(theme="real Indian legends - kings, queens, saints and sportspeople", pool=_by(kinds={"history", "saint", "sport", "people"})),
    "food": dict(theme="the surprising origins of India's favourite foods", pool=_by(kinds={"food"})),
    # 2026-12-21: one film in pilgrimage order (prewritten_long/ta_2026-12-21.json), not part of the rotation (ORDER).
    # Tamil long-form competitors with 2-6k subs reached 150k-850k views this season on single-topic Sabarimala
    # stories ("18 steps secret", "Makara Jyothi at 6:30"); our own Tamil Ayyappa Shorts hit 57k and 8.9k.
    "sabarimala": dict(theme="the whole Sabarimala pilgrimage, the story behind every ritual", pool=_by(keys={
        "ayyappa_tiger_milk", "ayyappa_vratham_41", "ayyappa_swami_vow", "irumudi_ghee", "pettathullal_erumely",
        "vavar_swami", "kallidamkunnu_pebble", "sabari_peedam", "malikappuram_wait", "pathinettampadi_meaning",
        "ayyappa_arrow_steps", "harivarasanam", "thiruvabharanam_pandalam", "makaravilakku"})),
    # 2027-01-15: the Thaipusam film (prewritten_long/ta_2027-01-15.json), Murugan's life in seven "why"s. Not a
    # six-abodes film: Thiruparankundram's article now carries the 2025-26 hilltop dispute (write.py: never touch
    # disputed religious sites).
    "murugan": dict(theme="Murugan's story, the why behind his six faces, peacock, hermit hill, elephant and kavadi",
                    pool=_by(keys={"murugan_six_faces", "tiruchendur_peacock", "murugan_fruit", "swamimalai_teacher",
                                   "tiruttani_365", "avvaiyar_naaval", "idumban_kavadi"})),
    # 2026-12-22: the Margazhi film (prewritten_long/ta_2026-12-22.json), Andal's life in eight chapters. Tamil Andal
    # long-forms drew 20k views in a day and 81k in a week this month (TubeAlfred search, 12-21); our Tiruppavai
    # Short 6.7k in 3 days. Its Shorts funnel is films.FILM_KEYS["margazhi"] (the Margazhi pool also tells Shiva).
    "margazhi": dict(theme="Andal's life, from the baby under the tulasi to the bride of Srirangam",
                     pool=_by(keys={"periyalvar_pallandu", "andal", "andal_garland", "tirumala_tiruppavai",
                                    "andal_cloud_messenger", "andal_bride_srirangam", "andal_ramanuja_pots",
                                    "andal_parrot"})),
    # 2026-12-23: the Arudra Darshan film (prewritten_long/ta_2026-12-23.json), the eve of 24 Dec: Nataraja from the
    # tiger-footed sage to the festival. A Tamil Chidambaram full story drew 182k views in 3 weeks (TubeAlfred, 12-21).
    # Its Shorts funnel is films.FILM_EVENTS["nataraja"] (the Arudra Darshan event pool).
    "nataraja": dict(theme="Nataraja's story, from the tiger-footed sage of Thillai to Arudra Darshan",
                     pool=_by(keys={"thillai_vyaghrapada", "chidambara_rahasyam", "chidambaram_dance_contest",
                                    "nataraja_apasmara", "nataraja_symbols", "manikkavacakar_horses",
                                    "uthirakosamangai_emerald", "arudra_darshan"})),
}
ORDER = ["mysteries", "gods", "marvels", "mahabharata", "wild", "devotion", "legends", "food"]

FRAME = """You write the opening and closing of a {lang_name} YouTube story video for {audience}.
Theme: {theme}. The chapters, in order (their {lang_name} titles):
{chapters}

Write in natural spoken {lang_name}, native script. Do NOT state any fact that is not in a chapter title:
the intro TEASES, it never informs.
Return JSON:
{{"title": "{lang_name} video title, max 70 chars, curiosity-driven, true to the chapters",
 "intro": ["3-4 short spoken sentences, 35-55 words total: a gripping hook for the whole video, teasing 2-3 chapters"],
 "outro": ["2 sentences: ask which story amazed them most (comment), then a short line to subscribe for more stories"],
 "thumb_text": "2-4 punchy words in {lang_name} for the thumbnail",
 "kicker": "1-2 word {lang_name} label for the series, like STORIES / MYSTERIES",
 "chapter_word": "the {lang_name} word for 'chapter'",
 "intro_label": "the {lang_name} word for 'introduction'",
 "outro_label": "the {lang_name} word for 'conclusion'",
 "subscribe": "max 3 words in {lang_name}: subscribe",
 "description": "3 lines in {lang_name} describing the video",
 "hashtags": ["6 hashtags without #, mix {lang_name} and English"]}}"""


def ledger():
    return json.loads(LEDGER.read_text(encoding="utf-8")) if LEDGER.exists() else []


def pick_collection(lang, force=None):
    if force:
        return force
    n = len([r for r in ledger() if r["lang"] == lang])
    return ORDER[n % len(ORDER)]

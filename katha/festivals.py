"""festivals.py — festival calendar (not calendar.py: that would shadow the stdlib module google-auth uses): Ajab posts each festival's stories in its region's language while the region is living it.

Owner 2026-11-01 ("go all in"), after the YPP analysis: our only breakouts ever were the Kannada Mysore Palace
(89k) and Dasara elephant (28k) Shorts, both posted on the Jamboo Savari day (Mysuru Dasara, 11-21 Oct 2026);
the next best Ajab Short is 1.9k, and ~600 Shorts on the other three channels never passed 4.4k. The bet: an
iconic place or story of a festival, in that region's language, in the days the whole region talks about it.
Measured as Shorts over 10,000 views per week; checkpoint 2026-11-30.

How it plugs in (make.py / prewrite.py):
  - make.pick(lang, day): an active event's unposted story for that language goes before anything else.
  - make.slot_lang: the rotating slots (1, 2) take the languages active events need, in the order listed
    here; slot 0 stays Kannada and slot 3 Telugu, and both pick their own events' stories.
  - prewrite.plan(): writes tomorrow's festival scripts a day ahead, ahead of any stock already written.
Each story is told once per language (the ledger), so a long window simply runs out and normal picks resume.

Dates: Drik Panchang / news (2026-11-01). Where sources disagree the window covers both days (Karthigai
Deepam 23/24 Nov; Vaikunta Ekadashi 20 Dec in most sources). Windows run from the day before to the day itself.
"""
import datetime as dt

D = dt.date
EVENTS = [
    # (name, first day, last day, {lang: [story keys, best first]}): the day before through the day itself,
    # because both Mysore hits went up ON the festival day (the feed picks a Short up within hours).
    ("Karnataka Rajyotsava", D(2026, 11, 1), D(2026, 11, 1), {"kn": ["rajyotsava_ekikarana"]}),
    # Diwali 2026: Naraka Chaturdashi 7 Nov, Lakshmi Puja 8 Nov, Bali Padyami / Govardhan 9-10 Nov.
    ("Naraka Chaturdashi", D(2026, 11, 6), D(2026, 11, 8), {
        "kn": ["narakasura"], "ta": ["narakasura"], "te": ["narakasura"], "mr": ["narakasura"]}),
    ("Diwali night", D(2026, 11, 7), D(2026, 11, 8), {
        "hi": ["diwali_ayodhya"], "bn": ["kali_puja"], "pa": ["bandi_chhor"]}),
    ("Bali Padyami / Annakut", D(2026, 11, 9), D(2026, 11, 10), {"kn": ["balipratipada"], "gu": ["govardhan"]}),
    ("Karthika Masam begins", D(2026, 11, 9), D(2026, 11, 11), {"te": ["srisailam_karthika"]}),
    ("Chhath", D(2026, 11, 13), D(2026, 11, 15), {"hi": ["chhath_deo"]}),
    ("Sabarimala season opens", D(2026, 11, 15), D(2026, 11, 17), {
        "ml": ["sabarimala_pathinettam", "ayyappan"], "ta": ["ayyappan"], "kn": ["ayyappan"]}),
    ("Karthigai Deepam / Karthika Pournami", D(2026, 11, 22), D(2026, 11, 24), {
        "ta": ["tiruvannamalai_deepam"], "te": ["pancharama"]}),
    ("Guru Nanak Jayanti", D(2026, 11, 23), D(2026, 11, 24), {"pa": ["guru_nanak"]}),
    # Ayyappa season for the Telugu + Tamil channel (owner 2026-11-28, see bank.py): a long window on purpose, so the
    # evening slots (ta 18:05, te 20:35 IST) tell one Ayyappa story a day. That concentrates the channel on the
    # biggest live devotional moment in both states, the Mysore-hit pattern.
    # Judge ~12-06: views of these Shorts vs the te/ta November medians (ta 398, te ~250).
    # 2026-12-01 (owner "yes"): ta harivarasanam hit 6.6k in 35 h, so the season now runs to the day before the
    # Thiruvabharanam event with 18 more stories (bank.py "part 2"). Shorter events that overlap it (Vaikunta
    # Ekadashi, Mandala Pooja) still go first: active() puts the shortest window first.
    # Order from the 12-01 competitor scan (katha/compete.py, Shorts from the last 72 h): te Vavar 469k (x25 its
    # channel median), ta "how Ayyappa was born" 190k, ta "why devotees wear black" 163k, so those go first.
    # REORDERED 2026-12-04 (owner "yes", see bank.py "Season pivot"): the week's top te/ta Shorts were about what
    # devotees do on the vow and why (833k, 350k) and about Ayyappa helping devotees (247k, 175k), not his own legend,
    # whose retellings fell 1,248 -> 330 -> 24 on our channel. So the vow stories and the help-the-devotee wonders go
    # first; legends after. Keys already posted stay in the list (pick() skips them; bank.FAMILIES blocks repeats).
    ("Ayyappa Mandala season", D(2026, 11, 29), D(2027, 1, 9), {
        "ta": ["ayyappa_swami_vow", "ayyappa_vratham_41", "pathinettampadi_meaning", "achankovil_snakebite",
               "sabarimala_forest_path", "pettathullal_erumely", "kallidamkunnu_pebble", "ayyappa_kadutha_legs",
               "karuppu_swami_steps", "kulathupuzha_fish", "aryankavu_wedding", "sastha_four_ages", "aiyanar_horses",
               "ayyappa_arrow_steps", "bhasmasura_mohini",
               "ayyappa_tiger_milk", "harivarasanam", "ayyappa_mahishi", "vavar_swami", "ayyappa_found_baby",
               "ayyappa_birth_boon", "malikappuram_wait", "pandalam_pandya", "ayyappa_forgave_minister"],
        "te": ["ayyappa_swami_vow", "ayyappa_vratham_41", "vavar_swami", "pathinettampadi_meaning",
               "achankovil_snakebite", "sabarimala_forest_path", "ayyappa_birth_boon", "pettathullal_erumely",
               "kallidamkunnu_pebble", "ayyappa_kadutha_legs", "karuppu_swami_steps", "kulathupuzha_fish",
               "aryankavu_wedding", "sastha_four_ages", "ayyappa_arrow_steps", "sabari_peedam", "bhasmasura_mohini",
               "ayyappa_tiger_milk", "harivarasanam", "malikappuram_wait", "ayyappa_mahishi", "ayyappa_found_baby",
               "pandalam_pandya", "ayyappa_forgave_minister"]}),
    # God helps an ordinary devotee (owner "yes" 2026-12-04; competitor hits 247k, 194k, 175k): the MORNING slots
    # (EVENT_SLOTS) until Margazhi takes them on 12-16. Sources and angles checked in bank.py.
    ("Devotee miracles", D(2026, 12, 4), D(2026, 12, 15), {
        "ta": ["pusalar_mind_temple", "nandanar_nandi", "sundarar_bond", "sambandar_milk"],
        "te": ["vengamamba", "pusalar_mind_temple", "sambandar_milk", "sundarar_bond"]}),
    ("Vaikunta Ekadashi", D(2026, 12, 19), D(2026, 12, 20), {
        "te": ["vaikunta_tirumala"], "ta": ["srirangam_vaikunta"]}),
    # Margazhi / Dhanurmasam (owner 2026-12-01): Dhanu Sankranti 16 Dec to 14 Jan (hindutone, 2026-27). MORNING slots
    # only (EVENT_SLOTS below): it is the dawn month, and the evenings belong to the Ayyappa season until 01-09.
    ("Margazhi / Dhanurmasam", D(2026, 12, 16), D(2027, 1, 14), {
        "ta": ["kolam_ants", "tirumala_tiruppavai", "tiruppavai_thailand", "andal_parrot", "srivilliputhur_tower",
               "andal_ramanuja_pots", "manikkavacakar_horses", "chidambara_rahasyam", "margazhi_gita",
               # Tamil-only top-up 2026-12-21 (bank.py)
               "madhurakavi_light", "athi_varadar_40yrs", "mudhal_alvars_rain", "parthasarathy_moustache",
               "tiruppan_shoulders", "sowriraja_hair",
               # REORDERED 2026-12-23: big temples first. YouTube Shorts demand (bank.py, Tamil "why" stories):
               # Rameswaram 163k median, temple secrets 40k, Sathuragiri 50k against 1.8k for Alvar stories. From
               # 12-25 Margazhi keeps only the 08:05 IST slot (slots_for), 17 free mornings, so the Alvars run last.
               "rameswaram_two_lingams", "kapaleeshwarar_peahen", "srivanchiyam_yama_first", "thazhambu_banned",
               "suchindram_musical_pillars", "sathuragiri_siddhars", "vaitheeswaran_doctor", "srirangam_faces_south",
               "darasuram_singing_steps", "oppiliappan_salt", "tirumalisai_bed", "andal_cloud_messenger",
               "tirumangai_toe_ring", "kulasekhara_lanka", "tiruvasagam_signed", "nammalvar_nine_garudas",
               "thondaradippodi_wakeup", "nathamuni_12000", "araiyar_sevai", "periyalvar_pallandu"],
        "te": ["tirumala_tiruppavai", "kolam_ants", "andal_garland", "tiruppavai_thailand", "andal_parrot",
               "andal_ramanuja_pots", "srivilliputhur_tower", "margazhi_gita"]}),
    # Arudra Darshan: Margazhi Thiruvathirai, 24 Dec 2026 (Thiruvathirai star from 04:53 that day; Chidambaram).
    ("Arudra Darshan", D(2026, 12, 23), D(2026, 12, 24), {
        # 2026-12-22 (owner "go ahead with all", festival-day push): the eve keeps the evening, the day itself (24th)
        # takes every slot (MAIN_DAYS) in this order: the emerald Nataraja on the eve, the kali sweet at breakfast,
        # then the dance contest, the long Chidambaram story in the evening (LONG_KEYS), the five halls last.
        "ta": ["uthirakosamangai_emerald", "thiruvathirai_kali", "chidambaram_dance_contest", "arudra_darshan",
               "pancha_sabhai", "chidambara_rahasyam", "nataraja_symbols", "thillai_vyaghrapada", "nataraja_apasmara"],
        "te": ["chidambaram_dance_contest"]}),
    # Pilgrim's guides (owner 2026-12-22, competitor check; bank.py "Pilgrim's guides"): one custom pilgrims follow at a
    # Tamil temple, one an evening (slot 2, 18:05 IST) once the Ayyappa season's own stories have run out. Girivalam
    # goes up on the day of the 24 Dec full moon (Margazhi pournami, from the night of the 23rd IST).
    ("Pournami girivalam", D(2026, 12, 23), D(2026, 12, 23), {"ta": ["girivalam_full_moon"]}),
    ("Pilgrim guides", D(2026, 12, 25), D(2027, 1, 9), {
        "ta": ["tiruchendur_sea_well", "palani_tonsure", "meenakshi_first", "tirunallar_shani"]}),
    # ayyappa_swami_vow moved into the season (competitor scan 12-01: ta "why Ayyappa devotees wear black" 163k in
    # 48 h), so Mandala Pooja day tells the irumudi and the ghee poured on the idol instead.
    # PEAK DAY (2026-12-04): every slot plus the extra one (EVENT_SLOTS, PEAK_DAYS). The season's doors close
    # after Mandala Pooja, so the open-days story leads.
    ("Mandala Pooja", D(2026, 12, 26), D(2026, 12, 27), {
        # 2026-12-22: six Sabarimala stories so both peak days open on Ayyappa (the golden robe arrives first, the
        # long open-days story at 18:05 IST); the season's last unposted story joins them.
        "ml": ["ayyappan"], "ta": ["thanka_anki", "aravana_name", "sabarimala_open_days", "neyyabhishekam",
                                   "sabari_peedam", "irumudi_ghee", "ayyappa_forgave_minister"],
        "te": ["sabarimala_open_days", "irumudi_ghee"]}),
    # Tamil Hanumath Jayanthi: Margazhi amavasya with Moolam star, 7 Jan 2027 (hindutone, bhaktibharat); Namakkal.
    ("Tamil Hanuman Jayanthi", D(2027, 1, 6), D(2027, 1, 7), {
        "ta": ["suchindram_hanuman", "namakkal_anjaneyar", "hanuman_sun", "hanuman_sindoor"]}),
    # Bhogi, the last day of Margazhi, when Goda (Andal) Kalyanam is held: 14 Jan 2027 in Tamil Nadu (Drik Panchang via
    # prokerala; the Sankranti moment is 21:14 IST on the 14th, after sunset, so Thai Pongal is Friday the 15th).
    # Was 12-13 Jan until 2026-12-22. Listed before Makaravilakku so it wins the shared 01-14 evening.
    ("Bhogi / Goda Kalyanam", D(2027, 1, 13), D(2027, 1, 14), {
        "ta": ["andal_bride_srirangam", "bhogi_kappu"], "te": ["bhogi_pallu", "andal_bride_srirangam"]}),
    ("Lohri", D(2027, 1, 12), D(2027, 1, 13), {"pa": ["lohri_dulla_bhatti"]}),
    # before Sankranti: only two rotating slots, and Kerala's Makaravilakku outranks gu/mr Sankranti
    ("Thiruvabharanam procession", D(2027, 1, 10), D(2027, 1, 11), {
        "ta": ["thiruvabharanam_pandalam"], "te": ["thiruvabharanam_pandalam"]}),
    ("Makaravilakku", D(2027, 1, 13), D(2027, 1, 14), {
        "ml": ["makaravilakku"], "ta": ["manimandapam_six_days", "makaravilakku"], "te": ["makaravilakku"]}),
    # Thai Pongal Friday 15 Jan 2027 (every slot, MAIN_DAYS), Mattu Pongal the 16th: five stories, so the 15th fills its
    # four slots and mattu_pongal, listed last, goes up on Mattu Pongal itself.
    ("Sankranti / Pongal", D(2027, 1, 14), D(2027, 1, 16), {
        "ta": ["pongal", "pongal_chola_inscription", "sankranti", "kanu_pidi", "mattu_pongal"], "te": ["sankranti"], "kn": ["sankranti"], "gu": ["sankranti"], "mr": ["sankranti"]}),
    # Thai, the month after Margazhi, is Murugan's month (2026-12-21, Tamil-only): his hill temples after Pongal, then
    # Thaipusam on Friday 22 Jan 2027 (prokerala, nationaltoday; Singapore's sunrise-star calendar says the 23rd).
    # The Thaipusam film goes up on 01-15 (longplan.EXTRA), so these follow it in the film's chapter order and each
    # links it (films.latest_film).
    ("Thai month: Murugan", D(2027, 1, 16), D(2027, 1, 20), {
        "ta": ["murugan_six_faces", "tiruchendur_peacock", "murugan_fruit", "swamimalai_teacher", "tiruttani_365",
               "avvaiyar_naaval"]}),
    ("Thaipusam", D(2027, 1, 21), D(2027, 1, 22), {
        # the two legends moved here from "Thai month" on 12-31: outside festival days Tamil tells real temples only
        "ta": ["thaipusam_vel", "batu_caves_vel", "idumban_kavadi", "thaipusam_world", "murugan_six_faces",
               "tiruchendur_peacock"]}),
    # Tamil "why" stories (owner 2026-12-23; bank.py has the demand numbers): the names people actually search for, one
    # question each, strongest first, at 12:05 and 20:35 IST until they run out. Margazhi keeps 08:05 and the pilgrim
    # guides 18:05, so the four slots of a day compare the kinds. Verdict ~2027-01-10: median vs the same days' others.
    ("Epic whys", D(2026, 12, 25), D(2027, 2, 28), {
        "ta": ["ravana_kailash", "karna_bhanumati_pearls", "ganesha_cursed_moon", "draupadi_untied_hair",
               "karuppasamy_outside_village", "floating_stones_nala", "kali_foot_shiva", "karna_kavacha",
               "dhanushkodi_1964", "radha_krishna_one_soul", "kundotharan_vaigai", "kumbhakarna", "vidura_broke_bow",
               "squirrel_rama_stripes", "shakuni_bone_dice", "ashwatthama", "bhringi_third_leg", "jatayu",
               "bhishma_vow", "mandodari_frog", "gandhari", "urmila_fourteen_year_sleep", "garuda_vishnu",
               "krishna_last_day"]}),
    ("Valluvar statue day", D(2027, 1, 1), D(2027, 1, 1), {"ta": ["thiruvalluvar_statue_tsunami"]}),   # unveiled 1-1-2000
    ("Velu Nachiyar's birthday", D(2027, 1, 3), D(2027, 1, 3), {"ta": ["velu_nachiyar"]}),
    # Late January to April 2027 (2026-12-23). Dates: drikpanchang, prokerala, hindu-blog; day windows only, so nothing
    # goes up early. CONFIRM the Madurai dates in March (Thirukalyanam 18 Apr, the Vaigai entry at the full moon, 20-21).
    ("Republic Day", D(2027, 1, 26), D(2027, 1, 26), {
        "ta": ["uthiramerur_pot_vote", "kuyili_ghee", "tiruppur_kumaran_flag", "maruthu_valari"]}),
    ("Thai Amavasai", D(2027, 2, 6), D(2027, 2, 6), {"ta": ["abhirami_pattar_new_moon", "sorimuthu_new_moon", "markandeya"]}),
    ("Ratha Saptami", D(2027, 2, 13), D(2027, 2, 13), {"ta": ["suryanar_nine_planets"]}),
    ("Masi Magam", D(2027, 2, 20), D(2027, 2, 20), {"ta": ["kumbakonam_pot", "mahamaham_nine_rivers"]}),
    ("Shivaratri season", D(2027, 2, 27), D(2027, 3, 5), {
        "ta": ["five_element_temples", "shiva_ganga_jata", "vedaranyam_door"]}),
    ("Maha Shivaratri", D(2027, 3, 6), D(2027, 3, 6), {
        "ta": ["shivaratri_stay_awake", "sivalaya_ottam_12", "brahma_lie_no_temple", "neelakantha_throat", "nataraja_changed_leg"]}),
    ("Mayana Kollai", D(2027, 3, 7), D(2027, 3, 7), {"ta": ["mayana_kollai"]}),
    ("Karadaiyan Nombu", D(2027, 3, 15), D(2027, 3, 15), {"ta": ["savitri_satyavan"]}),
    ("Panguni Uthiram", D(2027, 3, 22), D(2027, 3, 22), {"ta": ["ekambareswarar_mango", "kartikeya_wives"]}),
    ("Tamil New Year", D(2027, 4, 13), D(2027, 4, 14), {"ta": ["puthandu_first_sight"]}),      # the tray is laid on the eve
    ("Chithirai festival, Madurai", D(2027, 4, 20), D(2027, 4, 21), {"ta": ["kallazhagar_late_wedding"]}),
    # Wait, That's Real? (en, slots 4/5 via EVENT_SLOTS), 2026-12-22: US-holiday stories on their days (bank.py). 12-23 is a
    # Wednesday (one WTR slot), so the six cover 12-23..12-26 with NORAD on Christmas Eve, when the Santa tracker runs.
    ("Christmas (WTR)", D(2026, 12, 23), D(2026, 12, 26), {"en": [
        "gavle_goat", "norad_tracks_santa", "eggnog_riot", "jingle_bells_space", "rockefeller_tree", "trafalgar_tree"]}),
    ("New Year (WTR)", D(2027, 1, 1), D(2027, 1, 1), {"en": ["rose_parade"]}),
    # The four stories pictured on the channel banner that it had never told (2026-12-23), in both slots.
    ("Banner stories (WTR)", D(2026, 12, 26), D(2026, 12, 31), {"en": [
        "signalman_jack", "blondin_omelette", "barrel_niagara", "dazzle_ships"]}),
    # 2026-12-23 (bank.py "Wait, That's Real? top-up"): US days and anniversaries, each story on its own day.
    ("Blizzard anniversary (WTR)", D(2027, 1, 12), D(2027, 1, 12), {"en": ["schoolteacher_blizzard"]}),
    ("Hawaii alert anniversary (WTR)", D(2027, 1, 13), D(2027, 1, 13), {"en": ["hawaii_missile_alert"]}),
    ("Brink's anniversary (WTR)", D(2027, 1, 17), D(2027, 1, 17), {"en": ["brinks_halloween_masks"]}),
    ("Serum run anniversary (WTR)", D(2027, 1, 30), D(2027, 1, 30), {"en": ["togo_ran_the_farthest"]}),
    ("Mooninite anniversary (WTR)", D(2027, 1, 31), D(2027, 1, 31), {"en": ["2007_boston_mooninite_panic"]}),
    ("Groundhog Day (WTR)", D(2027, 2, 2), D(2027, 2, 2), {"en": ["groundhog_never_dies"]}),
    # Super Bowl LXI is Sunday 14 Feb 2027 (nfl.com), the same day as Valentine's; Presidents' Day is the 15th.
    ("Super Bowl (WTR)", D(2027, 2, 13), D(2027, 2, 13), {"en": ["super_bowl_one_erased", "heidi_game"]}),
    ("Valentine's Day (WTR)", D(2027, 2, 14), D(2027, 2, 14), {"en": ["vinegar_valentines"]}),
    ("Presidents' Day (WTR)", D(2027, 2, 15), D(2027, 2, 16), {"en": [
        "washington_teeth_not_wood", "resolute_desk_ghost_ship", "dying_president_twain"]}),
    ("Meat shower anniversary (WTR)", D(2027, 3, 3), D(2027, 3, 3), {"en": ["meat_fell_from_the_sky"]}),
    ("April Fools (WTR)", D(2027, 4, 1), D(2027, 4, 1), {"en": ["spaghetti_trees_bbc"]}),
    ("Titanic anniversary (WTR)", D(2027, 4, 14), D(2027, 4, 15), {"en": ["violet_jessop", "titanic_1943_film"]}),
    # Best first: animals and one person doing the impossible lead our own top Shorts. Evening slot only. ENDED 2026-12-30 (was
    # to 03-31): those views brought no subscribers; famous places take both slots instead (bank.PLACES, make.PLACES_FROM).
    ("WTR best bets", D(2026, 12, 27), D(2026, 12, 30), {"en": [
        "bear_became_corporal", "gta_was_a_police_game", "dog_walked_home_oregon", "magician_hacked_marconi",
        "homework_was_unsolvable", "bat_bomb_burned_base", "blind_boy_whistled_calls", "jack_won_an_elephant",
        "emperor_of_the_united_states", "tv_pirate_never_caught", "lawn_chair_balloons", "machine_signed_its_maker",
        "bank_heist_one_typo", "133_days_on_a_raft", "secret_flat_in_a_mall", "cia_cat_spy", "great_impostor_surgeon",
        "cuckoos_egg_75_cents", "ghost_army_rubber_tanks", "octopus_guarded_eggs", "bridge_insurance_never_sent",
        "nuclear_whistle_prison", "lipizzaner_horse_rescue", "pumpkin_on_the_tower", "captain_midnight_hbo",
        "jet_flew_without_pilot", "pigeon_guided_bomb", "movie_star_torpedo_radio", "wannacry_kill_switch",
        "glass_flowers_harvard", "ship_cat_three_wrecks", "love_letter_virus", "fake_dead_officer_fooled",
        "moon_bat_people_newspaper", "penny_you_cannot_own", "night_sky_powered_telegraph", "first_computer_virus_note",
        "girl_wrote_to_the_kremlin", "bell_ringing_since_1840", "luckiest_unluckiest_man", "wow_signal_72_seconds",
        "turing_was_the_computer"]}),
]


def active(day):
    """Events on `day`, shortest window first (stable), so a one- or two-day festival outranks a weeks-long season."""
    return sorted((e for e in EVENTS if e[1] <= day <= e[2]), key=lambda e: (e[2] - e[1]).days)


# Which Shorts slots an event's stories may take. Default: the evening slots (2 = 18:05 IST, 3 = 20:35, 6 = extra,
# -1 = a manual run); the Rajyotsava Short posted at 15:29 IST got 6 views. Margazhi is a dawn month and runs
# alongside the Ayyappa season, so it takes the morning slots instead (0 = ta 08:05 IST, 1 = te 12:05 IST).
EVENING_SLOTS = (2, 3, -1, 6)
ALL_SLOTS = (0, 1, 2, 3, -1, 6)
WTR_SLOTS = (4, 5, -1)
EVENT_SLOTS = {"Margazhi / Dhanurmasam": (0, 1, -1), "Devotee miracles": (0, 1, -1),
               # two evenings a day, so the six run 01-16..18 instead of all on 01-16 (2026-12-21)
               "Thai month: Murugan": (2, 3, -1),
               # the season's two peak days take every slot (2026-12-04)
               "Mandala Pooja": ALL_SLOTS, "Makaravilakku": ALL_SLOTS,
               # WTR's own slots (prewrite.EN_SLOT 4 evening, EN_SLOT2 5 midday)
               # (4, 5, -1) for every "(WTR)" event: see slots_for
               "WTR best bets": (4, -1),
               # one guide an evening, so they sit among the other evening Shorts they are judged against
               "Pournami girivalam": (2, -1), "Pilgrim guides": (2, -1),
               "Epic whys": (1, 3, -1), "Shivaratri season": (2, -1),
               # read in the morning: the Sun's own day, and a fast women prepare for
               "Ratha Saptami": (0, -1), "Karadaiyan Nombu": (0, 2, -1)}
# The two biggest days of the Ayyappa season, our Mysore-Dasara: the extra evening slot (6) opens on them too.
PEAK_DAYS = {dt.date(2026, 12, 26), dt.date(2026, 12, 27), dt.date(2027, 1, 13), dt.date(2027, 1, 14)}


# Festival days take EVERY slot (owner 2026-12-22, "go ahead with all", competitor check): the small Tamil channels
# that broke out that week (641k on 2,160 subs, 255k, 590k) all posted ON Vaikunta Ekadashi, with the festival's name
# first; our one Vaikunta Short (43 views) never named it. The eve stays in the evening slots.
MAIN_DAYS = {"Arudra Darshan": dt.date(2026, 12, 24), "Tamil Hanuman Jayanthi": dt.date(2027, 1, 7),
             "Sankranti / Pongal": dt.date(2027, 1, 15), "Thaipusam": dt.date(2027, 1, 22),
             "Republic Day": dt.date(2027, 1, 26), "Maha Shivaratri": dt.date(2027, 3, 6)}


# The eve only gets a teaser: windows open the day before, so without this the eve's evening slots used up the
# day's stories (Bhogi's two would have gone up on the 13th). Before the day, an event offers its first EVE_KEYS keys.
DAY_OF = dict(MAIN_DAYS, **{"Bhogi / Goda Kalyanam": dt.date(2027, 1, 14), "Makaravilakku": dt.date(2027, 1, 14)})
EVE_KEYS = {"Arudra Darshan": 1, "Makaravilakku": 1}


def slots_for(name, day):
    """The Shorts slots event `name` may fill on `day`."""
    if MAIN_DAYS.get(name) == day:
        return ALL_SLOTS
    if name == "Margazhi / Dhanurmasam" and day >= dt.date(2026, 12, 25):
        return (0, -1)              # 12:05 IST goes to the "why" stories (2026-12-23)
    return EVENT_SLOTS.get(name, WTR_SLOTS if name.endswith("(WTR)") else EVENING_SLOTS)


# The festival's Tamil name leads the title and fills the opening frame (make.py, render.py) for these day festivals,
# never for the month-long seasons. Emoji first, as in emoji_lead.
TA_NAMES = {"Vaikunta Ekadashi": ("வைகுண்ட ஏகாதசி", "🙏"), "Arudra Darshan": ("ஆருத்ரா தரிசனம்", "🔱"),
            "Pournami girivalam": ("பௌர்ணமி கிரிவலம்", "🌕"), "Mandala Pooja": ("மண்டல பூஜை", "🪔"),
            "Tamil Hanuman Jayanthi": ("அனுமன் ஜெயந்தி", "🚩"), "Thiruvabharanam procession": ("திருவாபரணம்", "✨"),
            "Bhogi / Goda Kalyanam": ("போகி", "🔥"), "Makaravilakku": ("மகரவிளக்கு", "🌟"),
            "Sankranti / Pongal": ("தைப்பொங்கல்", "🌾"), "Thaipusam": ("தைப்பூசம்", "🦚"),
            "Republic Day": ("குடியரசு தினம்", "🙏"), "Thai Amavasai": ("தை அமாவாசை", "🌑"),
            "Ratha Saptami": ("ரத சப்தமி", "🌞"), "Masi Magam": ("மாசி மகம்", "🌊"),
            "Maha Shivaratri": ("மகா சிவராத்திரி", "🔱"), "Mayana Kollai": ("மயானக் கொள்ளை", "🔥"),
            "Karadaiyan Nombu": ("காரடையான் நோன்பு", "🪔"), "Panguni Uthiram": ("பங்குனி உத்திரம்", "🌕"),
            "Tamil New Year": ("தமிழ்ப் புத்தாண்டு", "🌾"),
            "Chithirai festival, Madurai": ("சித்திரைத் திருவிழா", "🐎")}


TA_MONTHS = ("ஜனவரி", "பிப்ரவரி", "மார்ச்", "ஏப்ரல்", "மே", "ஜூன்", "ஜூலை", "ஆகஸ்ட்", "செப்டம்பர்", "அக்டோபர்", "நவம்பர்", "டிசம்பர்")
TA_DAILY = "தினமும் புதிய கோயில் கதைகள்"          # "new temple stories every day"


def coming_up(day, within=14):
    """The sign-off card's line for Tamil (viewer review, 2026-12-23): what is coming, a reason to come back that "please
    subscribe" never gave. 'டிசம்பர் 27: மண்டல பூஜை கதைகள்' = "December 27: Mandala Pooja stories". A date, not
    "tomorrow", because Shorts are watched for days after they go up. TA_DAILY when nothing big is near."""
    nxt = []
    for name, _, last, by_lang in EVENTS:
        if name in TA_NAMES and name not in ("Republic Day", "Pournami girivalam") and by_lang.get("ta"):
            d = DAY_OF.get(name, last)
            if 0 < (d - day).days <= within:
                nxt.append((d, TA_NAMES[name][0]))
    if not nxt:
        return TA_DAILY
    d, name = min(nxt, key=lambda x: x[0])
    return f"{TA_MONTHS[d.month - 1]} {d.day}: {name} கதைகள்"


def festival_of(key, lang, day):
    """{'event', 'name', 'emoji'} of the day festival that has `key` today (shortest window first), else None."""
    if lang != "ta":
        return None
    for name, _, _, by_lang in active(day):
        if name in TA_NAMES and key in by_lang.get(lang, []):
            n, emo = TA_NAMES[name]
            return dict(event=name, name=n, emoji=emo)
    return None


# One longer story on each big day (owner 2026-12-22): ~60-75 s instead of ~35 s, written 1.9x the usual words.
# The week's biggest small-channel Tamil Shorts ran 78-166 s; ours have all been ~35 s since 10-23. Ledger: long=True.
LONG_KEYS = {"arudra_darshan", "sabarimala_open_days", "namakkal_anjaneyar", "makaravilakku", "pongal", "idumban_kavadi"}
LONG_SCALE = 1.9


def is_long(key, lang):
    return lang == "ta" and key in LONG_KEYS


def keys_for(lang, day, slot=None):
    """Story keys active events want told in `lang` on `day`, in priority order. With `slot`, only events that
    post in that slot (slots_for); without it, every active event (planning, image checks)."""
    out = []
    for name, _, _, by_lang in active(day):
        if slot is not None and slot not in slots_for(name, day):
            continue
        ks = by_lang.get(lang, [])
        if DAY_OF.get(name) and day < DAY_OF[name]:
            ks = ks[:EVE_KEYS.get(name, 0)]
        out += [k for k in ks if k not in out]
    return out


# From 2026-11-28 (owner) Ajab is a Telugu + Tamil channel. Kannada stays only for a live Karnataka event: the
# Mysore records (89k, 28k) were Dasara-day Shorts, while everyday kn Shorts had a median of 10 views. The other
# languages sat at 10-120 views, and ten languages on one channel give the feed no single audience to learn.
# English is the separate Wait, That's Real? channel. Events and trend stories in any other language are ignored.
FOCUS = dt.date(2026, 11, 28)
FOCUS_LANGS = ("te", "ta", "kn", "en")
# From the 2026-12-20 UTC evening slot (owner, 12-21 Sydney: "make it tamil targetted only starting today") Ajab is a
# TAMIL channel: since 11-28 Tamil Shorts had 71,336 views (median 133) against Telugu's 3,932 (median 44), and every
# Ajab hit this season (57k Sabarimala, 8.9k Harivarasanam, 6.9k Andal) was Tamil. Every slot posts Tamil
# (make.slot_lang); Telugu and Kannada events and trend stories are ignored. "en" is the separate WTR channel.
TAMIL_ONLY = dt.date(2026, 12, 20)


def in_focus(lang, day):
    if isinstance(day, str):
        day = dt.date.fromisoformat(day)
    if day >= TAMIL_ONLY:
        return lang in ("ta", "en")
    return day < FOCUS or lang in FOCUS_LANGS


def langs_for(day):
    """Languages active events want today, in event order (for the rotating slots)."""
    out = []
    for _, _, _, by_lang in active(day):
        out += [l for l in by_lang if l not in out and in_focus(l, day)]
    return out


SEASON_DAYS = 4                      # an event this long or longer is a season, not a festival day


def day_keys(lang, day):
    """Keys of the short festivals on `day` (Pongal, Thaipusam...), not of the seasons (Ayyappa, Margazhi, Epic whys).
    make.may_tell: Tamil tells these as they are, and everything else only when it is a real temple or a living custom."""
    out = []
    for name, first, last, by_lang in active(day):
        if (last - first).days + 1 >= SEASON_DAYS:
            continue
        ks = by_lang.get(lang, [])
        if DAY_OF.get(name) and day < DAY_OF[name]:
            ks = ks[:EVE_KEYS.get(name, 0)]
        out += ks
    return out


def reserved(day):
    """Festival stories held back from ordinary picks until their festival (and released once it has passed)."""
    return {k for _, _, last, by_lang in EVENTS if last >= day for ks in by_lang.values() for k in ks}


EXTRA_SLOT = 6          # festival-only evening Short, 13:35 UTC = 19:05 IST (due.py, katha.yml)


def evening_langs(day, done):
    """Languages (not Telugu: slot 3 is its evening) that active events still have an untold story for,
    in event order. `done` = {(key, lang)} posted BEFORE `day`, so every slot that day sees the same list.
    Slot 2 takes the first; the extra slot the second."""
    return [l for l in langs_for(day) if l not in ("te", "en") and any((k, l) not in done for k in keys_for(l, day, slot=2))]


def extra_slot_on(day, done):
    """The extra festival Short runs on the season's peak days, or when a second language is waiting.
    Captions are skipped on these days (make.captions_fit). The Sun/Wed exclusion went with the long-forms
    (stopped 2026-12-04)."""
    return day in PEAK_DAYS or len(evening_langs(day, done)) >= 2

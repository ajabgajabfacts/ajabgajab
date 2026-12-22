"""Story bank. Every entry is grounded in its English Wikipedia article(s); the
script is written only from that text and a second model pass rejects anything
the source does not support.

  lang  "all" = pan-Indian story, told in every language
        a code = told only to that language's audience (their region, saint,
                 king, temple). Regional stories are what a viewer relates to,
                 and are preferred over pan-Indian ones 2:1 (see make.pick).
  kind  myth | history | saint | wonder | folk
  art   Wikimedia Commons searches for the visuals, most specific first.

Deliberately left out: living people, figures whose legacy is a live political
or communal fight, and anything that needs a claim about another faith.
Removed 2026-10-19: kashi_vishwanath - its source leads straight into the Gyanvapi
well/demolition history, a live communal and legal dispute.
"""

S = []
def add(key, lang, kind, wiki, art):
    S.append(dict(key=key, lang=lang, kind=kind, wiki=wiki, art=art))

# ── Pan-Indian (told in every language) ─────────────────────────────────────
add("gajendra_moksha", "all", "myth", ["Gajendra Moksha"], ["Gajendra Moksha painting", "Gajendra moksha"])
add("samudra_manthan", "all", "myth", ["Samudra Manthana"], ["Samudra manthan painting", "Churning of the ocean of milk"])
add("dhruva", "all", "myth", ["Dhruva"], ["Dhruva Vishnu painting", "Dhruva Bhagavata"])
add("prahlada_narasimha", "all", "myth", ["Prahlada", "Narasimha"], ["Narasimha Hiranyakashipu painting", "Prahlada painting"])
add("markandeya", "all", "myth", ["Markandeya"], ["Markandeya Shiva Yama painting", "Markandeya"])
add("savitri_satyavan", "all", "myth", ["Savitri and Satyavan"], ["Savitri Satyavan Raja Ravi Varma", "Savitri Yama painting"])
add("ekalavya", "all", "myth", ["Ekalavya"], ["Ekalavya Drona", "Ekalavya painting"])
add("karna_kavacha", "all", "myth", ["Karna"], ["Karna Indra kavacha", "Karna Mahabharata painting"])
add("barbarika", "all", "myth", ["Barbarika"], ["Barbarika", "Khatu Shyam"])
add("bhishma_vow", "all", "myth", ["Bhishma"], ["Bhishma pratigya Raja Ravi Varma", "Bhishma bed of arrows"])
add("abhimanyu", "all", "myth", ["Abhimanyu", "Chakravyuha"], ["Abhimanyu chakravyuha painting", "Abhimanyu Razmnama"])
add("hanuman_sun", "all", "myth", ["Hanuman"], ["Hanuman sun painting", "Hanuman flying painting"])
add("ravana_kailash", "all", "myth", ["Ravananugraha"], ["Ravana lifting Kailash", "Ravananugraha"])
add("ganesha_head", "all", "myth", ["Ganesha"], ["Birth of Ganesha painting", "Shiva Parvati Ganesha painting"])
add("ganesha_scribe", "all", "myth", ["Ganesha", "Vyasa"], ["Vyasa Ganesha Mahabharata", "Ganesha writing"])
add("ganesha_kartikeya_race", "all", "myth", ["Kartikeya", "Ganesha"], ["Ganesha Kartikeya painting", "Shiva family painting"])
add("vamana_bali", "all", "myth", ["Vamana", "Mahabali"], ["Vamana Bali painting", "Trivikrama"])
add("bhagiratha_ganga", "all", "myth", ["Bhagiratha", "Descent of the Ganges"], ["Descent of the Ganges Mahabalipuram", "Shiva Ganga painting"])
add("shakuntala", "all", "myth", ["Shakuntala"], ["Shakuntala Raja Ravi Varma", "Shakuntala painting"])
add("nala_damayanti", "all", "myth", ["Nala and Damayanti"], ["Nala Damayanti painting", "Damayanti Raja Ravi Varma"])
add("ashwatthama", "all", "myth", ["Ashwatthama"], ["Ashwatthama painting", "Ashvatthama Razmnama"])
add("gandhari", "all", "myth", ["Gandhari (Mahabharata)"], ["Gandhari painting", "Gandhari Mahabharata"])
add("yaksha_prashna", "all", "myth", ["Yaksha Prashna"], ["Yudhishthira Yaksha", "Yaksha prashna"])
add("sudama", "all", "myth", ["Sudama"], ["Krishna Sudama painting", "Sudama"])
add("kaliya", "all", "myth", ["Kaliya"], ["Kaliya daman painting", "Krishna Kaliya"])
add("govardhan", "all", "myth", ["Govardhan Hill"], ["Krishna lifting Govardhan painting", "Govardhan"])
add("jatayu", "all", "myth", ["Jatayu"], ["Jatayu Ravana Raja Ravi Varma", "Jatayu painting"])
add("shabari", "all", "myth", ["Shabari"], ["Shabari Rama painting", "Shabari"])
add("kumbhakarna", "all", "myth", ["Kumbhakarna"], ["Kumbhakarna painting", "Kumbhakarna"])
add("parashurama", "all", "myth", ["Parashurama"], ["Parashurama painting", "Parashurama"])
add("nachiketa", "all", "myth", ["Nachiketa"], ["Nachiketa Yama", "Katha Upanishad"])
add("ahilya", "all", "myth", ["Ahalya"], ["Ahalya Rama painting", "Ahalya"])
add("draupadi_akshaya", "all", "myth", ["Akshaya Patra"], ["Draupadi Krishna painting", "Draupadi"])

# ── Hindi belt ──────────────────────────────────────────────────────────────
add("lakshmibai", "hi", "history", ["Rani of Jhansi"], ["Rani of Jhansi painting", "Lakshmibai"])
add("tulsidas", "hi", "saint", ["Tulsidas"], ["Tulsidas painting", "Ramcharitmanas manuscript"])
add("kabir", "hi", "saint", ["Kabir"], ["Kabir painting", "Kabir weaving"])
add("meera", "hi", "saint", ["Meera"], ["Mirabai painting", "Meera bai"])
add("prithviraj_samyukta", "hi", "folk", ["Samyukta (Prithviraj Raso)"], ["Prithviraj Samyukta painting", "Prithviraj Chauhan"])
add("vikram_betal", "hi", "folk", ["Baital Pachisi"], ["Vikram Betal", "Vetala Panchavimshati"])
add("khajuraho", "hi", "wonder", ["Khajuraho Group of Monuments"], ["Kandariya Mahadeva Temple", "Khajuraho temple"])

# ── Marathi ─────────────────────────────────────────────────────────────────
add("shivaji_agra", "mr", "history", ["Shivaji"], ["Shivaji portrait", "Shivaji Maharaj painting"])
add("tanaji_sinhagad", "mr", "history", ["Tanaji Malusare", "Sinhagad"], ["Sinhagad fort", "Tanaji Malusare"])
add("tukaram", "mr", "saint", ["Tukaram"], ["Tukaram painting", "Sant Tukaram"])
add("dnyaneshwar", "mr", "saint", ["Dnyaneshwar"], ["Dnyaneshwar painting", "Sant Dnyaneshwar wall"])
add("vitthal_pandharpur", "mr", "myth", ["Vithoba", "Pundalik"], ["Vithoba painting", "Pandharpur Vitthal"])
add("ahilyabai", "mr", "history", ["Ahilyabai Holkar"], ["Ahilyabai Holkar painting", "Ahilyabai Holkar"])
add("ajanta_ellora", "mr", "wonder", ["Kailasa temple, Ellora"], ["Kailasa temple Ellora", "Ellora Caves"])

# ── Bengali ─────────────────────────────────────────────────────────────────
add("behula", "bn", "folk", ["Behula", "Manasamangal Kavya"], ["Behula Lakhindar", "Manasa goddess painting"])
add("mahishasura", "bn", "myth", ["Mahishasura Mardini", "Durga Puja"], ["Durga Mahishasura painting", "Kalighat painting Durga"])
add("chaitanya", "bn", "saint", ["Chaitanya Mahaprabhu"], ["Chaitanya Mahaprabhu painting", "Chaitanya sankirtan"])
add("ramakrishna_kali", "bn", "saint", ["Ramakrishna", "Dakshineswar Kali Temple"], ["Dakshineswar Kali Temple", "Ramakrishna Paramahamsa"])
add("rani_rashmoni", "bn", "history", ["Rani Rashmoni"], ["Rani Rashmoni", "Dakshineswar temple 19th century"])
add("gopal_bhar", "bn", "folk", ["Gopal Bhar", "Krishnachandra Roy"], ["Krishnanagar Rajbari", "Krishnachandra Roy"])
add("bishnupur", "bn", "wonder", ["Bishnupur, Bankura"], ["Bishnupur terracotta temple", "Rasmancha Bishnupur"])

# ── Tamil ───────────────────────────────────────────────────────────────────
add("kannagi", "ta", "folk", ["Kannagi", "Silappatikaram"], ["Kannagi statue Chennai", "Kannagi painting"])
add("raja_raja_temple", "ta", "wonder", ["Brihadisvara Temple, Thanjavur", "Rajaraja I"], ["Brihadeeswarar Temple Thanjavur", "Rajaraja Chola"])
add("murugan_fruit", "ta", "myth", ["Kartikeya", "Palani Murugan Temple"], ["Murugan painting", "Palani temple"])
add("andal", "ta", "saint", ["Andal"], ["Andal painting", "Srivilliputhur Andal temple"])
add("karikala_kallanai", "ta", "history", ["Kallanai", "Karikala Chola"], ["Kallanai dam", "Karikala Chola"])
add("thiruvalluvar", "ta", "saint", ["Valluvar"], ["Thiruvalluvar statue Kanyakumari", "Valluvar"])
add("meenakshi", "ta", "myth", ["Meenakshi", "Meenakshi Temple"], ["Meenakshi Amman Temple", "Meenakshi Sundareswarar wedding painting"])

# ── Telugu ──────────────────────────────────────────────────────────────────
add("venkateswara_loan", "te", "myth", ["Venkateswara", "Padmavati (goddess)"], ["Venkateswara painting", "Tirumala temple"])
add("kannappa", "te", "saint", ["Kannappa Nayanar", "Srikalahasti Temple"], ["Kannappa Nayanar", "Srikalahasti temple"])
add("annamacharya", "te", "saint", ["Annamacharya"], ["Annamacharya statue", "Annamayya"])
add("krishnadevaraya", "te", "history", ["Krishnadevaraya"], ["Krishnadevaraya statue", "Vijayanagara Hampi"])
add("tenali_rama", "te", "folk", ["Tenali Ramakrishna"], ["Tenali Ramakrishna", "Tenali Rama"])
add("rudramadevi", "te", "history", ["Rudrama Devi"], ["Rudrama Devi", "Warangal Fort"])
add("ramappa", "te", "wonder", ["Ramappa Temple"], ["Ramappa Temple", "Ramappa temple sculpture"])

# ── Kannada ─────────────────────────────────────────────────────────────────
add("chamundeshwari", "kn", "myth", ["Chamundeshwari Temple", "Mahishasura"], ["Chamundi Hills temple", "Chamundeshwari"])
add("kittur_chennamma", "kn", "history", ["Kittur Chennamma"], ["Kittur Chennamma statue", "Kittur fort"])
add("basavanna", "kn", "saint", ["Basava"], ["Basavanna statue", "Basaveshwara"])
# Karnataka Rajyotsava (1 Nov), first festival-calendar story (owner 2026-11-01). The angle keeps it on the
# unification itself: the Belagavi border question is a live dispute and stays out (bank rule).
add("rajyotsava_ekikarana", "kn", "history", ["Unification of Karnataka", "Karnataka Rajyotsava", "Aluru Venkata Rao"],
    ["Karnataka Rajyotsava", "Vidhana Soudha illuminated", "Kannada Bhuvaneshwari", "Vidhana Soudha"])
add("hampi", "kn", "wonder", ["Hampi", "Vittala Temple"], ["Vittala temple stone chariot", "Hampi ruins"])
add("gommateshwara", "kn", "wonder", ["Gommateshwara statue", "Bahubali"], ["Gommateshwara statue Shravanabelagola", "Bahubali statue"])
add("onake_obavva", "kn", "history", ["Onake Obavva", "Chitradurga Fort"], ["Chitradurga Fort", "Onake Obavva"])

# ── Malayalam ───────────────────────────────────────────────────────────────
add("mahabali_onam", "ml", "myth", ["Mahabali", "Onam"], ["Mahabali Onam", "Vamana Mahabali painting"])
add("parashurama_kerala", "ml", "myth", ["Parashurama", "Kerala"], ["Parashurama axe Kerala", "Parashurama painting"])
add("ayyappan", "ml", "myth", ["Ayyappan", "Sabarimala"], ["Ayyappan painting", "Sabarimala temple"])
add("guruvayurappan", "ml", "myth", ["Guruvayur Temple"], ["Guruvayur temple", "Guruvayurappan"])
add("adi_shankara", "ml", "saint", ["Adi Shankara"], ["Adi Shankara painting", "Kalady"])
add("marthanda_varma", "ml", "history", ["Marthanda Varma", "Battle of Colachel"], ["Marthanda Varma", "Padmanabhapuram Palace"])
add("padmanabhaswamy", "ml", "wonder", ["Padmanabhaswamy Temple"], ["Padmanabhaswamy Temple", "Anantha Padmanabha painting"])

# ── Gujarati ────────────────────────────────────────────────────────────────
add("dwarka", "gu", "myth", ["Dwarka", "Dwarakadhish Temple"], ["Dwarkadhish temple", "Dwarka Krishna painting"])
add("somnath", "gu", "wonder", ["Somnath temple"], ["Somnath temple", "Somnath"])
add("narsinh_mehta", "gu", "saint", ["Narsinh Mehta"], ["Narsinh Mehta", "Narsinh Mehta statue"])
add("rani_ki_vav", "gu", "wonder", ["Rani ki vav"], ["Rani ki vav", "Rani ki vav sculpture"])
add("modhera", "gu", "wonder", ["Modhera Sun Temple"], ["Modhera Sun Temple", "Modhera surya kund"])
add("jalaram", "gu", "saint", ["Jalaram Bapa"], ["Jalaram Bapa", "Virpur Jalaram temple"])

# ── Odia ────────────────────────────────────────────────────────────────────
add("jagannath_wood", "or", "myth", ["Jagannath", "Nabakalebara"], ["Jagannath Puri painting", "Jagannath Balabhadra Subhadra pattachitra"])
add("konark", "or", "wonder", ["Konark Sun Temple"], ["Konark Sun Temple wheel", "Konark Sun Temple"])
add("rath_yatra", "or", "myth", ["Ratha Yatra (Puri)"], ["Rath Yatra Puri", "Ratha Yatra chariot Puri"])
add("kharavela", "or", "history", ["Kharavela", "Hathigumpha inscription"], ["Hathigumpha inscription", "Udayagiri Khandagiri caves"])
add("jayadeva", "or", "saint", ["Jayadeva", "Gita Govinda"], ["Gita Govinda painting", "Jayadeva"])
add("kalinga_ashoka", "or", "history", ["Kalinga War", "Dhauli"], ["Dhauli Shanti Stupa", "Ashoka edicts Dhauli"])

# ── Punjabi (folk, deliberately not religious) ──────────────────────────────
add("heer_ranjha", "pa", "folk", ["Heer Ranjha"], ["Heer Ranjha painting", "Heer Ranjha"])
add("sohni_mahiwal", "pa", "folk", ["Sohni Mahiwal"], ["Sohni Mahiwal painting", "Sohni Mahiwal"])
add("mirza_sahiban", "pa", "folk", ["Mirza Sahiban"], ["Mirza Sahiban", "Mirza Sahiban painting"])
add("bhagat_puran", "pa", "folk", ["Puran Bhagat"], ["Puran Bhagat", "Puran Bhagat painting"])
add("dulla_bhatti", "pa", "folk", ["Dulla Bhatti", "Lohri"], ["Lohri bonfire", "Dulla Bhatti"])

# ── Ajab Gajab: real, verifiable "that can't be true" places and events ─────
# The scroll-stoppers. Each is told to the audience of its own region (and the
# pan-Indian ones in every language). Legends are framed AS legends.
add("roopkund", "all", "wonder", ["Roopkund"], ["Roopkund lake skeletons", "Roopkund"])
add("shani_shingnapur", "mr", "wonder", ["Shani Shingnapur"], ["Shani Shingnapur", "Shani Shingnapur temple"])
add("shetpal", "mr", "wonder", ["Shetphal"], ["Shetphal village", "Indian cobra"])
add("lonar", "mr", "wonder", ["Lonar Lake"], ["Lonar crater lake", "Lonar Lake"])
add("kuldhara", "hi", "folk", ["Kuldhara"], ["Kuldhara abandoned village", "Kuldhara"])
add("bhangarh", "hi", "folk", ["Bhangarh Fort"], ["Bhangarh Fort", "Bhangarh ruins"])
add("karni_mata", "hi", "wonder", ["Karni Mata Temple"], ["Karni Mata Temple rats", "Karni Mata temple Deshnoke"])
add("chand_baori", "hi", "wonder", ["Chand Baori"], ["Chand Baori stepwell", "Chand Baori"])
add("kongthong", "all", "wonder", ["Kongthong"], ["Kongthong village Meghalaya", "Meghalaya village"])
add("root_bridges", "all", "wonder", ["Living root bridge"], ["Living root bridge Meghalaya", "Double decker root bridge"])
add("loktak", "all", "wonder", ["Loktak Lake", "Keibul Lamjao National Park"], ["Loktak Lake phumdi", "Sangai deer"])
add("jatinga", "bn", "wonder", ["Jatinga"], ["Jatinga Assam", "Dima Hasao hills"])
add("majuli", "bn", "wonder", ["Majuli"], ["Majuli island", "Majuli satra"])
add("kodinhi", "ml", "wonder", ["Kodinhi"], ["Kodinhi village", "Malappuram"])
add("mattur", "kn", "wonder", ["Mattur"], ["Mattur village", "Shimoga Tunga river"])
add("lepakshi", "te", "wonder", ["Veerabhadra Temple, Lepakshi", "Lepakshi"], ["Lepakshi hanging pillar", "Lepakshi temple Nandi"])
add("belum_caves", "te", "wonder", ["Belum Caves"], ["Belum Caves", "Belum caves stalactites"])
add("kailasa_monolith", "all", "wonder", ["Kailasa temple, Ellora"], ["Kailasa temple Ellora aerial", "Kailasa temple Ellora"])
add("iron_pillar", "all", "wonder", ["Iron pillar of Delhi"], ["Iron pillar Delhi", "Qutb complex iron pillar"])
add("thanjavur_shadow", "ta", "wonder", ["Brihadisvara Temple, Thanjavur"], ["Brihadeeswarar vimana", "Thanjavur temple tower"])
add("chilika", "or", "wonder", ["Chilika Lake", "Irrawaddy dolphin"], ["Chilika Lake", "Irrawaddy dolphin Chilika"])
add("golden_temple_langar", "pa", "wonder", ["Langar (Sikhism)", "Golden Temple"], ["Golden Temple langar kitchen", "Harmandir Sahib"])
add("rani_ki_vav_lost", "gu", "wonder", ["Rani ki vav"], ["Rani ki vav steps", "Rani ki vav"])
add("dholavira", "gu", "history", ["Dholavira"], ["Dholavira ruins", "Dholavira signboard"])
add("sundarbans_tiger", "bn", "wonder", ["Sundarbans", "Bonbibi"], ["Sundarbans tiger", "Sundarbans mangrove"])

# ── Scout-driven (2026-10-19): what the measured winners are made of ────────
# Fact Show (51k subs, median 569k): a famous temple's "biggest secret".
# The Sacred Thread (43k, 470k) / Priyansh Shukla / hindufactt: the gods' families and "what happened next".
# Dharma_diaries (525k, 160k): "what happened AFTER" a famous episode.
# MARATHI SANATANI FACTS (589k, 361k): Vitthal/Pandharpur saints. Checker still rejects anything the
# source does not support, so popular temple myths (flag against the wind etc.) cannot slip in.
add("riddhi_siddhi", "all", "myth", ["Riddhi and Siddhi", "Ganesha"], ["Ganesha Riddhi Siddhi painting", "Ganesha with consorts"])
add("kartikeya_wives", "all", "myth", ["Devasena", "Valli (goddess)"], ["Murugan Valli Devasena painting", "Kartikeya consorts"])
add("prahlad_after", "all", "myth", ["Prahlada"], ["Prahlada Narasimha painting", "Narasimha blessing Prahlada"])
add("samba_pestle", "all", "myth", ["Samba (Krishna's son)", "Mausala Parva"], ["Samba Krishna son", "Dwarka submerged painting"])
add("garuda_vishnu", "all", "myth", ["Garuda"], ["Garuda Vishnu painting", "Garuda amrita"])
add("alakshmi", "all", "myth", ["Alakshmi"], ["Lakshmi painting Raja Ravi Varma", "Lakshmi lotus painting"])
add("hanuman_son", "all", "myth", ["Makardhwaja"], ["Makardhwaja Hanuman", "Hanuman painting"])
add("shiva_ganga_jata", "all", "myth", ["Ganga in Hinduism"], ["Shiva Ganga jata painting", "Descent of Ganga painting"])
add("karna_after", "all", "myth", ["Karna", "Vrishaketu"], ["Karna death painting Mahabharata", "Karna chariot wheel painting"])
add("krishna_last_day", "all", "myth", ["Death of Krishna", "Jara (hunter)"], ["Krishna Jara hunter painting", "Krishna under tree painting"])
add("jagannath_secret", "or", "myth", ["Jagannath Temple, Puri", "Nabakalebara"], ["Jagannath Temple Puri", "Jagannath pattachitra"])
add("kanhopatra", "mr", "saint", ["Kanhopatra"], ["Kanhopatra samadhi Pandharpur", "Vithoba Pandharpur"])
add("kali_dakshineswar", "bn", "myth", ["Dakshineswar Kali Temple", "Bhavatarini"], ["Dakshineswar Kali Temple", "Kali painting Kalighat"])
add("tirupati_hair", "te", "myth", ["Venkateswara Temple, Tirumala", "Neela Devi"], ["Tirumala temple gopuram", "Venkateswara painting"])
add("sabarimala_pathinettam", "ml", "myth", ["Sabarimala", "Ayyappan"], ["Sabarimala temple", "Ayyappan painting"])
add("palani_bhogar", "ta", "saint", ["Bogar", "Palani Murugan Temple"], ["Palani hill temple", "Bogar siddhar"])


# ── Angles: the one astonishing fact a story must be built on ───────────────
# Without one the writer drifts to safe filler (Lepakshi came back about murals and
# UNESCO lists instead of the hanging pillar). The checker still verifies it.
ANGLES = {
    "lepakshi": "the hanging pillar that does not fully rest on the floor",
    "konark": "the temple is built as a giant stone chariot and its carved wheels work as sundials",
    "iron_pillar": "a 1,600-year-old iron pillar that has barely rusted",
    "root_bridges": "bridges grown, not built, from living tree roots",
    "kongthong": "every villager has their own tune that works as their name",
    "kodinhi": "a village with an unusually high number of twins",
    "jatinga": "birds that fly towards lights on foggy nights",
    "shani_shingnapur": "a village whose houses traditionally have no doors",
    "mattur": "a village where people speak Sanskrit in daily life",
    "karni_mata": "a temple where thousands of rats are revered",
    "lonar": "a lake inside a crater made by a meteorite",
    "loktak": "floating islands and the world's only floating national park",
    "chand_baori": "a stepwell with thousands of steps going deep underground",
    "belum_caves": "one of the longest cave systems in the Indian subcontinent",
    "thanjavur_shadow": "how a 1,000-year-old granite tower this tall was built",
    "roopkund": "a Himalayan lake full of ancient human remains (no graphic detail)",
    "kailasa_monolith": "a whole temple carved top-down from a single rock",
    "rani_ki_vav": "a stepwell buried by floods for centuries and rediscovered",
    "kuldhara": "an entire village abandoned overnight - framed as legend vs what is known",
    "bhangarh": "the curse legend attached to the fort - framed as legend, with what the source says",
    "majuli": "one of the world's largest river islands, shrinking every year",
    "chilika": "Asia's largest brackish lagoon and its rare dolphins",
    "golden_temple_langar": "a free kitchen that feeds huge numbers of people every day",
    "rajyotsava_ekikarana": "Kannada lands split across several provinces became one state on 1 November 1956, and took the name Karnataka in 1973 (no border disputes)",
    "dholavira": "a 4,500-year-old city with advanced water management and a signboard",
    "sundarbans_tiger": "tigers that swim, and the forest goddess Bonbibi",
    "gommateshwara": "a 57-foot statue carved from a single rock over 1,000 years ago",
    "hampi": "the stone chariot and musical pillars of a lost capital",
    "ramappa": "a temple named after its sculptor, built with bricks light enough to float",
    "modhera": "a sun temple designed around sunlight on the equinox",
    "padmanabhaswamy": "the vaults and the treasure found inside",
}
for _s in S:
    _s["angle"] = ANGLES.get(_s["key"], "")

# ── Beyond history (2026-10-19, owner: "do not restrict ourselves to history") ─
# science | nature | animal | space | engineering | food | sport | record | people
# Same rules: Wikipedia-grounded, no living people, family-clean. `angle` is the spine.
def add2(key, lang, kind, wiki, art, angle):
    add(key, lang, kind, wiki, art); ANGLES[key] = angle; S[-1]["angle"] = angle

# Space & science (pan-Indian)
add2("chandrayaan3", "all", "space", ["Chandrayaan-3"], ["Chandrayaan-3 Vikram lander", "Chandrayaan-3 launch"], "the first landing near the Moon's south pole")
add2("mangalyaan", "all", "space", ["Mars Orbiter Mission"], ["Mars Orbiter Mission spacecraft", "Mars Orbiter Mission launch PSLV"], "reaching Mars on the first attempt, on a tiny budget")
add2("aryabhata_sat", "all", "space", ["Aryabhata (satellite)"], ["Aryabhata satellite", "Aryabhata satellite stamp"], "India's first satellite and how it got to space")
add2("ramanujan", "all", "people", ["Srinivasa Ramanujan"], ["Srinivasa Ramanujan", "Ramanujan Trinity College"], "a self-taught clerk whose letter stunned Cambridge")
add2("raman_effect", "all", "science", ["C. V. Raman", "Raman scattering"], ["C. V. Raman", "Raman spectroscopy"], "a Nobel Prize from a question about why the sea is blue")
add2("zero", "all", "science", ["0", "Brahmagupta"], ["Brahmagupta", "Bakhshali manuscript"], "how India gave the world zero as a number")
add2("bakhshali", "all", "science", ["Bakhshali manuscript"], ["Bakhshali manuscript", "Bakhshali manuscript zero"], "the oldest surviving written zero, found in a field")
add2("sushruta", "all", "science", ["Sushruta Samhita"], ["Sushruta statue", "Sushruta Samhita manuscript"], "an ancient text describing plastic surgery of the nose")
# Nature & animals
add2("mawsynram", "all", "nature", ["Mawsynram"], ["Mawsynram", "Meghalaya clouds"], "one of the wettest places on Earth")
add2("amur_falcon", "all", "animal", ["Amur falcon"], ["Amur falcon", "Amur falcon Nagaland"], "a tiny falcon that flies non-stop across an ocean to Africa")
add2("king_cobra", "all", "animal", ["King cobra"], ["King cobra", "King cobra Ophiophagus"], "the only snake that builds a nest")
add2("gir_lions", "gu", "animal", ["Asiatic lion", "Gir National Park"], ["Asiatic lion Gir", "Gir National Park lion"], "the last wild Asiatic lions on Earth live only in Gujarat")
add2("olive_ridley", "or", "animal", ["Olive ridley sea turtle", "Gahirmatha Marine Wildlife Sanctuary"], ["Olive ridley arribada", "Olive ridley sea turtle"], "hundreds of thousands of turtles arriving on one beach at once")
add2("nilgiri_tahr", "ta", "animal", ["Nilgiri tahr"], ["Nilgiri tahr", "Eravikulam Nilgiri tahr"], "Tamil Nadu's state animal that lives on sheer cliffs")
add2("neelakurinji", "ml", "nature", ["Strobilanthes kunthiana"], ["Neelakurinji", "Neelakurinji Munnar"], "a flower that blooms only once in twelve years")
add2("jog_falls", "kn", "nature", ["Jog Falls"], ["Jog Falls", "Jog Falls monsoon"], "one of India's highest plunge waterfalls")
add2("sundarbans_mangrove", "bn", "nature", ["Sundarbans"], ["Sundarbans mangrove", "Sundarbans Royal Bengal tiger"], "the largest mangrove forest in the world")
add2("kaziranga_rhino", "bn", "animal", ["Kaziranga National Park", "Indian rhinoceros"], ["Kaziranga rhinoceros", "Indian rhinoceros"], "two-thirds of the world's one-horned rhinos live in one park")
add2("blackbuck", "pa", "animal", ["Blackbuck"], ["Blackbuck", "Blackbuck running"], "one of the fastest animals on land")
add2("lonar_salt", "mr", "nature", ["Lonar Lake"], ["Lonar lake pink", "Lonar crater"], "the crater lake that turned pink overnight in 2020")
# Engineering & records
add2("pamban_bridge", "ta", "engineering", ["Pamban Bridge"], ["Pamban Bridge", "Pamban rail bridge"], "a sea bridge that lifts open for ships")
add2("chenab_bridge", "all", "engineering", ["Chenab Rail Bridge"], ["Chenab Rail Bridge", "Chenab bridge arch"], "the world's highest railway arch bridge")
add2("atal_tunnel", "all", "engineering", ["Atal Tunnel"], ["Atal Tunnel", "Atal Tunnel Rohtang"], "the world's longest highway tunnel above 10,000 feet")
add2("statue_unity", "gu", "engineering", ["Statue of Unity"], ["Statue of Unity", "Statue of Unity Narmada"], "the tallest statue in the world")
add2("howrah_bridge", "bn", "engineering", ["Howrah Bridge"], ["Howrah Bridge", "Howrah Bridge night"], "a giant bridge built without a single nut or bolt")
add2("dabbawala", "mr", "record", ["Dabbawala"], ["Mumbai dabbawala", "Dabbawala lunch boxes"], "a lunchbox delivery system with almost no mistakes")
add2("konkan_railway", "mr", "engineering", ["Konkan Railway"], ["Konkan Railway tunnel", "Konkan Railway bridge"], "a railway through 2,000 bridges and 90 tunnels")
add2("golconda_diamonds", "te", "history", ["Golconda", "Koh-i-Noor"], ["Golconda fort", "Golconda Fort clapping portico"], "the fort whose mines gave the world the Koh-i-Noor")
add2("charminar", "te", "engineering", ["Charminar"], ["Charminar", "Charminar night"], "why a 400-year-old monument was built in the middle of a city")
add2("mysore_palace", "kn", "engineering", ["Mysore Palace"], ["Mysore Palace illuminated", "Mysore Palace"], "a palace lit by nearly 100,000 bulbs")
# 2026-10-23: Mysore Palace (the 1897 fire during a royal wedding) hit 14.3k views, ~10x the next best.
# More of that shape: a landmark Kannada viewers know, plus a dramatic true event at it.
add2("mysore_dasara", "kn", "history", ["Mysore Dasara"], ["Mysore Dasara Jamboo Savari", "Mysore Dasara elephant"], "the elephant that carries a golden howdah through Mysore")
add2("shivanasamudra", "kn", "engineering", ["Shivanasamudra Falls"], ["Shivanasamudra Falls", "Shivanasamudra hydroelectric"], "the waterfall that powered one of Asia's first hydroelectric stations")
add2("krs_dam", "kn", "engineering", ["Krishna Raja Sagara", "M. Visvesvaraya"], ["Krishna Raja Sagara dam", "Brindavan Gardens"], "the dam built with Visvesvaraya's automatic gates")
add2("belur_temple", "kn", "wonder", ["Chennakeshava Temple, Belur"], ["Chennakeshava Temple Belur", "Belur temple carvings"], "a temple that took 103 years to finish")
add2("gol_gumbaz", "kn", "engineering", ["Gol Gumbaz"], ["Gol Gumbaz", "Gol Gumbaz whispering gallery"], "a dome where a whisper carries across the hall")
add2("badami_caves", "kn", "wonder", ["Badami cave temples"], ["Badami cave temples", "Badami cave temple carving"], "temples cut straight into a sandstone cliff 1,400 years ago")
add2("vembanad_boat", "ml", "sport", ["Nehru Trophy Boat Race", "Chundan vallam"], ["Snake boat race Kerala", "Nehru Trophy Boat Race"], "snake boats over 100 feet long rowed by 100 people")
# Food origins
add2("biryani", "all", "food", ["Biryani"], ["Hyderabadi biryani", "Biryani"], "how biryani travelled and changed across India")
add2("chai_india", "all", "food", ["Masala chai"], ["Masala chai", "Assam tea garden"], "chai only became India's drink in the 20th century")
add2("rasgulla", "or", "food", ["Rasgulla"], ["Rasgulla", "Pahala rasagola"], "the sweet that Odisha and Bengal both claim")
add2("mysore_pak", "kn", "food", ["Mysore pak"], ["Mysore pak", "Mysore pak sweet"], "a sweet invented in a palace kitchen")
# 2026-10-26: Kannada is slot 0 every day (make.KN_DAILY), so the kn bank needed depth. Same shape as
# Mysore Palace: a Karnataka place or person plus one striking true event. Each angle was found in its
# article's text before adding. Left out: Akka Mahadevi (Lingayat-religion dispute) and Kanaka Dasa's
# Udupi window (live caste dispute over the Kanakana Kindi).
add2("gokarna_atmalinga", "kn", "myth", ["Gokarna, Karnataka"], ["Mahabaleshwar Temple Gokarna", "Gokarna"], "Ravana carried Shiva's Atmalinga home to Lanka, and Ganesha tricked him into setting it down at Gokarna")
add2("talakadu_curse", "kn", "history", ["Talakadu"], ["Talakadu temple sand", "Talakadu"], "a temple town of over 30 temples, most now buried in sand, and the curse of Rani Alamelamma")
add2("purandara_dasa", "kn", "saint", ["Purandara Dasa"], ["Purandara Dasa", "Purandara Dasa statue"], "a rich jewel merchant who gave everything away and became the grandsire of Carnatic music")
add2("rani_abbakka", "kn", "history", ["Abbakka Chowta"], ["Abbakka", "Rani Abbakka", "Ullal"], "the Tulu queen of Ullal who fought the Portuguese, remembered as Abhaya Rani, the fearless queen")
add2("sangolli_rayanna", "kn", "history", ["Sangolli Rayanna", "Kittur Chennamma"], ["Sangolli Rayanna statue", "Sangolli Rayanna"], "Kittur's commander who kept fighting the British after Kittur fell, until he was hanged in 1831")
add2("halebidu", "kn", "wonder", ["Hoysaleswara Temple"], ["Hoysaleswara Temple Halebidu", "Halebidu carvings"], "a 12th-century soapstone temple whose friezes are a picture-book of life 900 years ago")
add2("somanathapura", "kn", "wonder", ["Chennakeshava Temple, Somanathapura"], ["Somanathapura temple", "Somanathapura Keshava temple"], "a temple on a star-shaped platform with three identical sanctums")
add2("pattadakal", "kn", "wonder", ["Pattadakal"], ["Pattadakal temples", "Virupaksha temple Pattadakal"], "north Indian and south Indian temple styles built side by side, and one temple that fuses both")
add2("aihole", "kn", "wonder", ["Aihole"], ["Durga temple Aihole", "Aihole temples"], "the village where builders experimented with 16 types of temples, the cradle of temple architecture")
add2("murudeshwar", "kn", "wonder", ["Murdeshwar"], ["Murudeshwar Shiva statue", "Murudeshwar temple"], "one of the world's tallest Shiva statues, on the Arabian Sea shore")
add2("st_marys_islands", "kn", "nature", ["St. Mary's Islands"], ["St. Mary's Island basalt columns", "St. Mary's Islands Udupi"], "islands of basalt columns formed over 90 million years ago, where Vasco da Gama landed in 1498")
add2("talakaveri", "kn", "myth", ["Talakaveri"], ["Talakaveri", "Bhagamandala"], "the spring on the Brahmagiri hills where the Kaveri river is born")
add2("ranganathittu", "kn", "animal", ["Ranganathittu Bird Sanctuary"], ["Ranganathittu Bird Sanctuary", "Ranganathittu birds"], "river islets that became a bird sanctuary after Salim Ali persuaded the king of Mysore")
add2("kempegowda", "kn", "history", ["Kempe Gowda I"], ["Kempe Gowda statue", "Kempegowda tower"], "the Vijayanagara governor who built Bengaluru's fort and town in 1537")
add2("lalbagh_glasshouse", "kn", "engineering", ["Lal Bagh"], ["Lalbagh Glass House", "Lalbagh"], "a glass house modelled on London's Crystal Palace, built with cast iron from Glasgow")
add2("vidhana_soudha", "kn", "engineering", ["Vidhana Soudha"], ["Vidhana Soudha", "Vidhana Soudha night"], "the largest state legislature building in India")
add2("mysore_sandal_soap", "kn", "history", ["Mysore Sandal Soap"], ["Mysore Sandal Soap", "Sandalwood"], "a king opened a soap factory in 1916 because the First World War left Mysore's sandalwood unsold")
add2("bull_temple", "kn", "folk", ["Dodda Basavana Gudi"], ["Dodda Basavana Gudi Nandi", "Bull Temple Bangalore"], "a giant Nandi in Bengaluru and the groundnut fair held for it every year")
add2("bengaluru_karaga", "kn", "folk", ["Bangalore Karaga"], ["Bengaluru Karaga", "Karaga festival"], "Bengaluru's old festival for Draupadi, worshipped as a form of Adishakti")
add2("channapatna_toys", "kn", "folk", ["Channapatna toys"], ["Channapatna toys", "Channapatna wooden toys"], "Karnataka's toy town, where toys are lacquered from ivory-wood")
add2("yakshagana", "kn", "folk", ["Yakshagana"], ["Yakshagana", "Yakshagana performer"], "a theatre of gods and demons performed through the whole night")
add2("kambala", "kn", "sport", ["Kambala"], ["Kambala buffalo race", "Kambala"], "buffalo races run through slushy paddy fields")
add2("mayurasharma", "kn", "history", ["Mayuravarma"], ["Talagunda inscription", "Kadamba dynasty"], "a scholar humiliated by a guard at Kanchi who left his studies and founded his own kingdom")
add2("pulakeshin", "kn", "history", ["Pulakeshin II"], ["Pulakeshin II", "Badami fort"], "the Chalukya king who stopped the mighty northern emperor Harsha")
add2("kuvempu", "kn", "people", ["Kuvempu"], ["Kuvempu", "Kuppali"], "the poet who won Kannada its first Jnanpith Award")
add2("dr_rajkumar", "kn", "people", ["Dr. Rajkumar"], ["Rajkumar actor", "Dr. Rajkumar"], "Kannada cinema's legend, whose last wish was that his eyes be donated")
add2("shakuntala_devi", "kn", "people", ["Shakuntala Devi"], ["Shakuntala Devi"], "the 'Human Computer' whose Guinness record was only certified 40 years later")
add2("vada_pav", "mr", "food", ["Vada pav"], ["Vada pav", "Vada pav Mumbai"], "the snack invented outside a Mumbai railway station")
add2("idli", "ta", "food", ["Idli"], ["Idli", "Idli sambar"], "where the idli really came from")
add2("hyderabadi_haleem", "te", "food", ["Haleem"], ["Hyderabadi haleem", "Haleem"], "the first Indian dish with a GI tag for a meat dish")
add2("langar_food", "pa", "food", ["Langar (Sikhism)"], ["Langar kitchen", "Langar Amritsar"], "a kitchen that feeds everyone for free, every day")
# Sport legends (deceased only)
add2("dhyan_chand", "all", "sport", ["Dhyan Chand"], ["Dhyan Chand", "Dhyan Chand statue"], "the hockey wizard whose stick was broken open to check for a magnet")
add2("milkha_singh", "pa", "sport", ["Milkha Singh"], ["Milkha Singh", "Milkha Singh 1960 Rome"], "the Flying Sikh and the race he lost by a fraction")
add2("kd_jadhav", "mr", "sport", ["Khashaba Dadasaheb Jadhav"], ["Khashaba Dadasaheb Jadhav", "Khashaba Jadhav statue"], "independent India's first individual Olympic medal")
add2("chuni_goswami", "bn", "sport", ["Chuni Goswami"], ["Chuni Goswami", "Mohun Bagan"], "a footballer who also played first-class cricket")
add2("kalam", "ta", "people", ["A. P. J. Abdul Kalam"], ["A. P. J. Abdul Kalam", "Kalam Rameswaram house"], "from selling newspapers in Rameswaram to President")
add2("tagore_anthems", "bn", "people", ["Rabindranath Tagore"], ["Rabindranath Tagore", "Tagore painting"], "one poet wrote the national anthems of two countries")
add2("satyajit_ray", "bn", "people", ["Satyajit Ray"], ["Satyajit Ray", "Pather Panchali"], "an honorary Oscar delivered to his hospital bed")
# Telugu devotees (2026-10-20): Kannappa in Telugu (mPah9AIzlXM) out-drew every other post; more of the same
# kind. Each angle was checked against its article before adding.
add2("ramadasu", "te", "saint", ["Bhadrachala Ramadasu"], ["Bhadrachalam temple", "Bhadrachala Ramadasu"], "he built the Bhadrachalam temple with tax money and was jailed until it was repaid; legend says Rama and Lakshmana paid it")
add2("simhachalam_chandanam", "te", "wonder", ["Varaha Lakshmi Narasimha temple, Simhachalam"], ["Simhachalam temple", "Simhachalam gopuram"], "a deity kept under sandalwood paste all year, seen in its true form for only 12 hours")
add2("pothana", "te", "saint", ["Pothana"], ["Bammera Pothana", "Pothana statue"], "the poet who refused to dedicate his Bhagavatam to the king and gave it to Rama")
add2("molla", "te", "saint", ["Atukuri Molla"], ["Atukuri Molla statue", "Molla Ramayanam"], "a potter's daughter who wrote a Telugu Ramayana and would not dedicate it to any king")
add2("tyagaraja_nidhi", "te", "saint", ["Tyagaraja"], ["Tyagaraja", "Thiruvaiyaru Tyagaraja"], "he turned down a king's wealth with a song asking 'does wealth bring happiness?'")
add2("vengamamba", "te", "saint", ["Tarigonda Vengamamba"], ["Tarigonda Vengamamba", "Tirumala Vengamamba annaprasadam"],
     "Venkateswara is told to have let Vengamamba into the Tirumala temple after closing hours to hear her songs; "
     "priests kept finding pearls in the sanctum, traced them to her nightly harati and exiled her to a cave 15 miles "
     "away, and the legend says the Lord made a secret passage from the cave to the temple so she could go on")

# ── Devotees and temples (2026-10-21) ────────────────────────────────────────
# The two breakout Shorts were a devotee story (Kannappa, Telugu, 1,370) and a temple
# with one striking custom (Karni Mata, Hindi, 1,266); the epic myths and "mystery"
# places flopped (Samudra Manthan 9, Ravana lifting Kailash 50, Bhangarh 39). Every
# angle below was checked against its Wikipedia text before adding. Legends and beliefs
# (Yaganti's Nandi, Banke Bihari's curtain) are told as what devotees believe, never as fact.
# Left out on purpose: Arasavalli (its article leads into a temple destruction) and
# Mantralayam/Dwaraka Tirumala/Sri Kurmam/Vemulawada (articles too thin to carry a story).
# Barbarika, Sudama and Shabari would fit here but are already pan-Indian entries above.
add2("sammakka_saralamma", "te", "folk", ["Sammakka Saralamma Jatara"], ["Medaram jatara", "Sammakka Saralamma"], "devotees offer jaggery equal to their own body weight to two tribal goddesses")
add2("ahobilam", "te", "myth", ["Ahobilam"], ["Ahobilam temple", "Ahobilam Narasimha"], "nine shrines of Narasimha on one hill, where he is said to have appeared from the pillar")
add2("siddhendra_yogi", "te", "saint", ["Kuchipudi"], ["Kuchipudi dance", "Kuchipudi village"], "an orphan named Siddhendra Yogi who shaped Kuchipudi, Andhra's classical dance")
add2("annavaram", "te", "myth", ["Satyanarayana Temple, Annavaram"], ["Annavaram temple", "Annavaram Satyanarayana"], "the god who told a devotee in a dream that he would appear on Ratnagiri hill")
add2("yaganti", "te", "wonder", ["Yaganti temple"], ["Yaganti temple", "Yaganti Nandi"], "a stone Nandi that devotees believe keeps growing, and the legend of why no crows come")
add2("pancharama", "te", "myth", ["Pancharama Kshetras"], ["Draksharamam temple", "Pancharama temple"], "Tarakasura's linga broke into five pieces, and each became a temple in Andhra")
add2("vontimitta", "te", "wonder", ["Kodandarama Temple, Vontimitta"], ["Vontimitta temple", "Kodandarama temple Vontimitta"], "a Rama temple where Hanuman is missing from the sanctum")
add2("mahanandi", "te", "engineering", ["Mahanandi"], ["Mahanandi temple", "Mahanandi pushkarini"], "a temple tank whose water is always kept exactly five feet deep")
add2("thousand_pillar", "te", "engineering", ["Thousand Pillar Temple"], ["Thousand Pillar Temple Hanamkonda", "Thousand pillar temple Nandi"], "Kakatiya builders laid its foundation on a bed of sand")
add2("kotappakonda", "te", "folk", ["Kotappakonda"], ["Kotappakonda temple", "Kotappakonda prabha"], "villages build giant Prabha towers for Shivaratri and over a million devotees come")
add2("surdas", "hi", "saint", ["Surdas"], ["Surdas painting", "Surdas"], "the blind poet whose songs describe the child Krishna")
add2("banke_bihari", "hi", "wonder", ["Banke Bihari Temple"], ["Banke Bihari temple Vrindavan", "Banke Bihari Vrindavan"], "the curtain is drawn in front of the deity every five minutes, and why devotees believe it must be")
add2("kedarnath", "hi", "wonder", ["Kedarnath Temple"], ["Kedarnath temple", "Kedarnath"], "a stone temple high in the Himalayas that stood through the 2013 floods")
add2("mahakaleshwar", "hi", "wonder", ["Mahakaleshwar Jyotirlinga"], ["Mahakaleshwar temple Ujjain", "Mahakaleshwar"], "the Jyotirlinga whose deity faces south")
add2("omkareshwar", "hi", "wonder", ["Omkareshwar Temple"], ["Omkareshwar temple", "Omkareshwar island"], "a Jyotirlinga on a Narmada island said to be shaped like the symbol Om")
add2("vaishno_devi", "hi", "wonder", ["Vaishno Devi Temple"], ["Vaishno Devi temple", "Vaishno Devi Trikuta"], "the cave shrine on Trikuta mountain that pilgrims climb to")
add2("tungnath", "hi", "wonder", ["Tungnath"], ["Tungnath temple", "Tungnath"], "the highest of the five Panch Kedar temples, among the highest Shiva temples in the world")
add2("badrinath", "hi", "wonder", ["Badrinath Temple"], ["Badrinath temple", "Badrinath Tapt Kund"], "hot sulphur springs bubbling just below a temple in the snowbound Himalayas")
add2("neelkanth", "hi", "myth", ["Neelkanth Mahadev Temple"], ["Neelkanth Mahadev temple", "Neelkanth Mahadev Rishikesh"], "the spot where Shiva is said to have drunk the poison from the churning of the ocean")

# ── English: Strange But True (the renamed Money Sorted channel, 2026-10-23) ──────
# Same shape as Ajab Gajab's record (Mysore Palace, 14.3k): a famous place plus one dramatic true event.
add2("pisa_tower", "en", "engineering", ["Leaning Tower of Pisa"], ["Leaning Tower of Pisa", "Pisa tower"], "it started leaning before it was even finished, and builders kept going for 200 years")
add2("big_ben_pennies", "en", "engineering", ["Big Ben"], ["Elizabeth Tower Big Ben", "Big Ben clock face"], "the great clock is kept on time by adding or removing old pennies")
add2("eiffel_temporary", "en", "engineering", ["Eiffel Tower"], ["Eiffel Tower construction", "Eiffel Tower 1889"], "the tower was only meant to stand for 20 years")
add2("eiffel_sold", "en", "history", ["Victor Lustig"], ["Eiffel Tower 1920s", "Victor Lustig"], "the con man who sold the Eiffel Tower for scrap")
add2("london_bridge_arizona", "en", "history", ["London Bridge (Lake Havasu City)"], ["London Bridge Lake Havasu", "London Bridge Arizona"], "London Bridge was sold, shipped and rebuilt in the Arizona desert")
add2("tower_bridge_bus", "en", "history", ["Tower Bridge"], ["Tower Bridge raised", "Tower Bridge London"], "a double-decker bus jumped the gap as the bridge began to open")
add2("alcatraz_escape", "en", "history", ["June 1962 Alcatraz escape attempt"], ["Alcatraz Island", "Alcatraz cell"], "three men left fake heads in their beds and vanished from Alcatraz")
add2("molasses_flood", "en", "history", ["Great Molasses Flood"], ["Great Molasses Flood", "Boston North End 1919"], "a wave of molasses rolled through the streets of Boston")
add2("empire_state_crash", "en", "history", ["1945 Empire State Building B-25 crash"], ["Empire State Building 1945 crash", "Empire State Building"], "a bomber flew into the Empire State Building in fog, and a lift operator survived a 75-storey fall")
add2("mona_lisa_theft", "en", "history", ["Mona Lisa"], ["Mona Lisa Louvre empty wall 1911", "Mona Lisa"], "the day the Mona Lisa vanished from the Louvre and nobody noticed for a day")
add2("winchester_house", "en", "wonder", ["Winchester Mystery House"], ["Winchester Mystery House", "Winchester House stairs"], "a mansion with stairs that lead into the ceiling, built non-stop for 38 years")
add2("statue_liberty", "en", "engineering", ["Statue of Liberty"], ["Statue of Liberty construction", "Statue of Liberty"], "the statue was once shiny copper-brown, and it turned green on its own")
add2("golden_gate_color", "en", "engineering", ["Golden Gate Bridge"], ["Golden Gate Bridge", "Golden Gate Bridge construction"], "its famous orange was only meant to be the primer")
add2("rushmore_room", "en", "wonder", ["Mount Rushmore"], ["Mount Rushmore", "Mount Rushmore construction"], "a hidden chamber behind the faces that was never finished")
add2("tower_ravens", "en", "folk", ["Ravens of the Tower of London"], ["Tower of London ravens", "Tower of London"], "the legend that the kingdom falls if the ravens ever leave")
add2("petra", "en", "wonder", ["Petra"], ["Petra Treasury", "Petra Jordan"], "a city carved into a cliff that the Western world forgot for centuries")
add2("stonehenge", "en", "wonder", ["Stonehenge"], ["Stonehenge", "Stonehenge bluestones"], "some of its stones were dragged about 150 miles from Wales")
add2("colosseum_flood", "en", "history", ["Colosseum"], ["Colosseum Rome", "Colosseum interior hypogeum"], "the arena was flooded to stage sea battles")
add2("neuschwanstein", "en", "history", ["Neuschwanstein Castle", "Ludwig II of Bavaria"], ["Neuschwanstein Castle", "Ludwig II of Bavaria"], "the fairy-tale castle whose king died mysteriously before it was finished")
add2("sydney_opera", "en", "engineering", ["Sydney Opera House", "Jørn Utzon"], ["Sydney Opera House", "Sydney Opera House construction"], "its architect quit and never saw the building finished")
add2("chichen_itza", "en", "wonder", ["Chichen Itza", "El Castillo, Chichen Itza"], ["El Castillo Chichen Itza", "Chichen Itza equinox serpent"], "on the equinox a shadow serpent slides down the pyramid")
add2("hoover_dam", "en", "engineering", ["Hoover Dam"], ["Hoover Dam", "Hoover Dam construction"], "the concrete would have taken over a century to cool on its own")
add2("darvaza", "en", "wonder", ["Darvaza gas crater"], ["Darvaza gas crater", "Door to Hell Turkmenistan"], "a crater set on fire on purpose that kept burning for decades")
add2("pompeii", "en", "history", ["Pompeii", "Eruption of Mount Vesuvius in 79 AD"], ["Pompeii ruins Vesuvius", "Pompeii"], "a whole Roman city buried in a day and found again 1,500 years later")
add2("machu_picchu", "en", "wonder", ["Machu Picchu"], ["Machu Picchu", "Machu Picchu terraces"], "the Inca city the Spanish conquerors never found")

# Wait, That's Real? 2026-10-31 (owner): 2 Shorts a day needs more stock. First block: place + human-twist
# stories in the shape of the channel's best (Petra goat, Eiffel lunch, Hoover Dam). Second block: Quizora's
# narrative story_bank.json candidates (screened 10-09 for a free lead image), moving with the true-story
# lane to WTR; anything Quizora already published is left out.
add2("tunguska", "en", "wonder", ["Tunguska event"], ["Tunguska event trees", "Tunguska 1908"], "something flattened 80 million trees in Siberia and left no crater")
add2("kowloon_city", "en", "history", ["Kowloon Walled City"], ["Kowloon Walled City", "Kowloon Walled City aerial"], "33,000 people lived in one city block with no laws and no sunlight")
add2("seed_vault", "en", "engineering", ["Svalbard Global Seed Vault"], ["Svalbard Global Seed Vault", "Svalbard"], "a doomsday vault in the Arctic holds a backup of the world's crops")
add2("centralia", "en", "wonder", ["Centralia, Pennsylvania", "Centralia mine fire"], ["Centralia Pennsylvania", "Centralia mine fire"], "a town has had a fire burning under it since 1962")
add2("paris_catacombs", "en", "history", ["Catacombs of Paris"], ["Catacombs of Paris", "Paris catacombs ossuary"], "six million people are buried in tunnels under Paris")
add2("hashima", "en", "history", ["Hashima Island"], ["Hashima Island", "Gunkanjima"], "the most crowded place on Earth was emptied in a single year")
add2("mary_celeste", "en", "history", ["Mary Celeste"], ["Mary Celeste", "Mary Celeste ship"], "a ship found sailing with no one on board and the food still there")
add2("halifax_explosion", "en", "history", ["Halifax Explosion"], ["Halifax Explosion", "Halifax 1917"], "two ships collided and made the biggest blast before the atomic bomb")
add2("roy_sullivan", "en", "history", ["Roy Sullivan"], ["Roy Sullivan", "Shenandoah National Park"], "a park ranger was hit by lightning seven times and survived them all")
add2("greyfriars_bobby", "en", "folk", ["Greyfriars Bobby"], ["Greyfriars Bobby", "Greyfriars Kirkyard"], "a little dog guarded his owner's grave in Edinburgh for 14 years")
add2("great_wall_rice", "en", "engineering", ["Great Wall of China"], ["Great Wall of China", "Great Wall Mutianyu"], "parts of the Great Wall are held together with sticky rice")
add2("terracotta_well", "en", "history", ["Terracotta Army"], ["Terracotta Army", "Terracotta Army pit"], "farmers digging a well found an underground army of 8,000 soldiers")
add2("lascaux_dog", "en", "history", ["Lascaux"], ["Lascaux cave painting", "Lascaux"], "teenagers chasing their dog fell into a cave full of 17,000-year-old paintings")
add2("dead_sea_scrolls", "en", "history", ["Dead Sea Scrolls", "Qumran Caves"], ["Qumran Caves", "Dead Sea Scrolls"], "a shepherd threw a stone into a cave and found 2,000-year-old scrolls")
add2("rosetta_stone", "en", "history", ["Rosetta Stone"], ["Rosetta Stone", "Rosetta Stone British Museum"], "soldiers rebuilding a fort found the stone that unlocked hieroglyphs")
add2("antikythera", "en", "engineering", ["Antikythera mechanism"], ["Antikythera mechanism", "Antikythera mechanism fragment"], "divers found a 2,000-year-old computer in a shipwreck")
add2("sagrada_familia", "en", "engineering", ["Sagrada Família"], ["Sagrada Familia", "Sagrada Familia construction"], "a church in Barcelona has been under construction for over 140 years")
add2("elmer_mccurdy", "en", "history", ["Elmer McCurdy"], ["Elmer McCurdy", "The Pike Long Beach"], "a TV crew found a real outlaw's body hanging in a funhouse")
add2("kola_borehole", "en", "engineering", ["Kola Superdeep Borehole"], ["Kola Superdeep Borehole", "Kola Superdeep Borehole cap"], "the deepest hole ever dug is now a rusty cap the size of a dinner plate")
add2("coral_castle", "en", "wonder", ["Coral Castle"], ["Coral Castle", "Coral Castle Florida"], "one small man moved tons of coral rock alone, at night, and never said how")
add2("flannan_isles", "en", "history", ["Flannan Isles Lighthouse"], ["Flannan Isles Lighthouse", "Flannan Isles"], "three lighthouse keepers vanished from a tiny island in 1900")
add2("sedlec_ossuary", "en", "wonder", ["Sedlec Ossuary"], ["Sedlec Ossuary", "Sedlec Ossuary chandelier"], "a chapel decorated with the bones of 40,000 people")
add2("great_stink", "en", "history", ["Great Stink"], ["Great Stink 1858", "Joseph Bazalgette"], "London smelled so bad that Parliament finally built the sewers")
add2("crown_jewels_blood", "en", "history", ["Thomas Blood"], ["Thomas Blood", "Crown Jewels Tower of London"], "a man stole the Crown Jewels, got caught, and the king pardoned him")
add2("roanoke", "en", "history", ["Roanoke Colony"], ["Roanoke Colony", "Croatoan"], "a whole colony vanished and left one word carved on a post")
add2("gimli_glider", "en", "engineering", ["Gimli Glider"], ["Gimli Glider", "Air Canada Flight 143"], "a jet ran out of fuel at 41,000 feet and glided to a racetrack")
add2("christmas_truce", "en", "history", ["Christmas truce"], ["Christmas truce 1914", "Christmas truce"], "enemy soldiers in World War I stopped fighting to play football")
# 2026-12-22: holiday stories for Wait, That's Real? (festivals.py "Christmas (WTR)" / "New Year (WTR)"). Its 60-day
# subscriber gainers were famous-place history mysteries, and Quizora's best converter was a Thanksgiving question (Macy's
# parade, 5 subs): timing worked there as it did for Ajab. christmas_truce went out on 11-26, a month early.
add2("gavle_goat", "en", "folk", ["Gävle goat"], ["Gävle goat", "Gävle Christmas goat", "Gavle goat burning"], "a Swedish town builds a giant straw Christmas goat every year, and it has been burned to the ground most years since 1966")
add2("norad_tracks_santa", "en", "history", ["NORAD Tracks Santa"], ["NORAD Tracks Santa", "NORAD Tracks Santa volunteers", "Harry Shoup"], "a 1955 newspaper ad for a Santa phone line put children through to a US air-defense center, and the officer on duty played along")
add2("eggnog_riot", "en", "history", ["Eggnog riot"], ["United States Military Academy 1820s", "West Point North Barracks", "Jefferson Davis portrait"], "West Point cadets smuggled whiskey in for their Christmas eggnog in 1826; the party became a riot and 20 were court-martialed")
add2("jingle_bells_space", "en", "history", ["Jingle Bells"], ["Gemini 6", "Gemini 6A Stafford Schirra", "Jingle Bells sheet music"], "two astronauts pranked Mission Control with a Santa sighting and played Jingle Bells on a smuggled harmonica, one of the first songs broadcast from space")
add2("rockefeller_tree", "en", "history", ["Rockefeller Center Christmas Tree"], ["Rockefeller Center Christmas Tree", "Rockefeller Center Christmas tree 1931", "Rockefeller Center"], "the famous Rockefeller Center tree began in 1931 with Depression-era construction workers decorating a small fir on the building site")
add2("trafalgar_tree", "en", "history", ["Trafalgar Square Christmas tree"], ["Trafalgar Square Christmas tree", "Trafalgar Square Christmas", "Trafalgar Square"], "Oslo has sent London a giant Christmas tree every year since 1947 to thank Britain for its help in World War II")
add2("rose_parade", "en", "history", ["Rose Parade"], ["Rose Parade", "Rose Parade float", "Tournament of Roses 1890s"], "the Rose Parade began in 1890 because new Californians wanted to show the snowed-in East their mild winter weather")
# from quizora/narrative/story_bank.json
add2("phineas_gage", "en", "history", ["Phineas Gage"], ["Phineas Gage", "Phineas Gage tamping iron"], "an iron rod went straight through his skull, and he walked to the doctor")
add2("mike_chicken", "en", "folk", ["Mike the Headless Chicken"], ["Mike the Headless Chicken", "Fruita Colorado"], "a chicken lived for 18 months without a head and went on tour")
add2("cadaver_synod", "en", "history", ["Cadaver Synod"], ["Cadaver Synod", "Pope Formosus"], "a pope dug up the pope before him and put the corpse on trial")
add2("ching_shih", "en", "history", ["Zheng Yi Sao"], ["Zheng Yi Sao", "Chinese junk ship"], "a pirate queen commanded 1,800 ships and retired rich")
add2("laughter_epidemic", "en", "history", ["Tanganyika laughter epidemic"], ["Kashasha Tanzania", "Lake Victoria Tanzania"], "a laughing fit spread so far it shut schools for months")
add2("anna_anderson", "en", "history", ["Anna Anderson"], ["Anna Anderson", "Grand Duchess Anastasia Nikolaevna"], "she claimed to be the lost Grand Duchess Anastasia for 60 years")
add2("year_without_summer", "en", "wonder", ["Year Without a Summer", "1815 eruption of Mount Tambora"], ["Mount Tambora", "Year Without a Summer"], "one volcano cancelled summer across the world in 1816")
add2("radium_girls", "en", "history", ["Radium Girls"], ["Radium Girls", "radium dial painters"], "factory girls were told to lick the glowing paint off their brushes")
add2("kaspar_hauser", "en", "history", ["Kaspar Hauser"], ["Kaspar Hauser", "Nuremberg old town"], "a teenager walked into Nuremberg who seemed to have lived his whole life in a cell")
add2("alexander_selkirk", "en", "history", ["Alexander Selkirk"], ["Robinson Crusoe Island", "Alexander Selkirk"], "the real Robinson Crusoe chose to be left on an island, and stayed four years")
add2("cottingley_fairies", "en", "history", ["Cottingley Fairies"], ["Cottingley Fairies", "Cottingley Beck"], "two girls fooled Sherlock Holmes's creator with paper fairies")
add2("clever_hans", "en", "folk", ["Clever Hans"], ["Clever Hans", "Clever Hans horse"], "a horse that could do maths, until someone asked the right question")
add2("timothy_dexter", "en", "history", ["Timothy Dexter"], ["Timothy Dexter", "Newburyport Massachusetts"], "every terrible idea he had made him richer")
add2("psalmanazar", "en", "history", ["George Psalmanazar"], ["George Psalmanazar", "Formosa map 18th century"], "a Frenchman convinced London he came from Formosa and invented its language")
add2("princess_caraboo", "en", "history", ["Princess Caraboo"], ["Princess Caraboo", "Almondsbury"], "a shoemaker's daughter posed as a princess from an island that didn't exist")
add2("nain_singh", "en", "history", ["Nain Singh"], ["Nain Singh Rawat", "Lhasa Potala"], "he mapped Tibet in secret by counting his own steps on prayer beads")
add2("ned_kelly", "en", "history", ["Ned Kelly"], ["Ned Kelly armour", "Glenrowan"], "an outlaw made armour from ploughs and walked into a gunfight")
add2("golden_stool", "en", "history", ["War of the Golden Stool"], ["Golden Stool Ashanti", "Kumasi"], "an empire went to war rather than let a governor sit on a stool")
add2("pelorus_jack", "en", "folk", ["Pelorus Jack"], ["Pelorus Jack", "French Pass New Zealand"], "a dolphin guided ships for 24 years and got its own law")
add2("lykov_family", "en", "history", ["Lykov family"], ["Lykov family", "Abakan River"], "geologists found a family that had lived 40 years in the Siberian wild without news of the world")
add2("karansebes", "en", "history", ["Battle of Karánsebes"], ["Karansebes", "Timis River"], "an army may have fought itself in the dark and lost")
add2("defenestrations", "en", "history", ["Defenestrations of Prague"], ["Defenestrations of Prague", "Prague Castle"], "Prague kept starting wars by throwing people out of windows")
add2("hemingway_crashes", "en", "history", ["Ernest Hemingway"], ["Ernest Hemingway 1950s", "Murchison Falls"], "two plane crashes in two days, then he read his own obituaries")

# ── Daily feed (feed.py, 2026-11-01) ─────────────────────────────────────────
# Wikipedia-grounded strange-but-true candidates for WTR, scored by Gemini and filtered (no living people,
# enough source text and Commons images). Merged as ordinary "en" entries; a hand-written key always wins.
import json as _json, pathlib as _pl
for _f in _json.loads((_pl.Path(__file__).with_name("bank_feed.json")).read_text(encoding="utf-8")) \
        if _pl.Path(__file__).with_name("bank_feed.json").exists() else []:
    if _f["key"] not in {_s["key"] for _s in S}:
        add2(_f["key"], "en", _f["kind"], _f["wiki"], _f["art"], _f["angle"])

# Trend scout stories (trends.py, 2026-11-14): new stories only (tr_ keys); a pick that reuses a bank story
# needs nothing added here. Any language, so lang comes from the entry.
for _f in _json.loads((_pl.Path(__file__).with_name("bank_trend.json")).read_text(encoding="utf-8")) \
        if _pl.Path(__file__).with_name("bank_trend.json").exists() else []:
    if str(_f.get("key", "")).startswith("tr_") and _f["key"] not in {_s["key"] for _s in S}:
        add2(_f["key"], _f["lang"], _f["kind"], _f["wiki"], _f["art"], _f["angle"])

# ── Festival calendar stories (festivals.py, owner 2026-11-01) ───────────────
# Told in the festival's region while it happens. Wikipedia-grounded like the rest; one line spine each.
add2("narakasura", "all", "myth", ["Narakasura", "Naraka Chaturdashi"], ["Narakasura painting", "Satyabhama Narakasura", "Naraka Chaturdashi effigy"],
     "in the South, Diwali begins at dawn with the story of Satyabhama and Krishna defeating Narakasura")
add2("balipratipada", "kn", "myth", ["Balipratipada", "Mahabali"], ["Vamana Bali painting", "Bali Padyami", "Mahabali"],
     "the day after Diwali, Karnataka welcomes back the demon king Bali, sent to the underworld but allowed one visit home")
add2("kali_puja", "bn", "myth", ["Kali Puja", "Kali"], ["Kali Puja pandal Kolkata", "Kali idol Kolkata", "Dakshineswar Kali Temple"],
     "while India worships Lakshmi on Diwali night, Bengal worships Kali")
add2("bandi_chhor", "pa", "history", ["Bandi Chhor Divas", "Guru Hargobind", "Gwalior Fort"], ["Golden Temple Diwali", "Gwalior Fort", "Golden Temple illuminated"],
     "Guru Hargobind would only leave Gwalior Fort if 52 imprisoned kings could leave with him, holding on to his cloak")
add2("diwali_ayodhya", "hi", "myth", ["Diwali", "Ayodhya"], ["Ayodhya diyas Saryu", "Diwali diyas", "Ram ki Paidi Ayodhya"],
     "why Ayodhya lit lamps on a moonless night: the city welcoming Rama home after fourteen years")
add2("chhath_deo", "hi", "wonder", ["Chhath", "Deo Surya Mandir"], ["Chhath Puja ghat", "Chhath Puja Patna", "Deo Sun Temple"],
     "the festival where millions stand in rivers to pray to the setting sun, and a sun temple said to face west")
add2("srisailam_karthika", "te", "wonder", ["Mallikarjuna Temple, Srisailam", "Srisailam"], ["Srisailam temple", "Mallikarjuna temple Srisailam", "Srisailam gopuram"],
     "a temple in the Nallamala forest that is both a Jyotirlinga and a Shakti Peetha")
add2("pancharama", "te", "myth", ["Pancharama Kshetras", "Draksharamam"], ["Draksharamam temple", "Pancharama temples", "Amararamam temple"],
     "one Shiva linga broken into five pieces became five temples across Andhra")
add2("tiruvannamalai_deepam", "ta", "wonder", ["Arunachalesvara Temple", "Karthika Deepam"], ["Tiruvannamalai Karthigai Deepam", "Arunachalesvara Temple", "Arunachala hill"],
     "once a year a giant flame is lit on top of the Arunachala hill and seen for miles")
add2("guru_nanak", "pa", "saint", ["Guru Nanak"], ["Guru Nanak painting", "Gurdwara Janam Asthan", "Guru Nanak Gurpurab"],
     "the money for a business deal that young Nanak spent feeding hungry holy men instead")
add2("vaikunta_tirumala", "te", "myth", ["Vaikuntha Ekadashi", "Venkateswara Temple, Tirumala"], ["Vaikunta Dwaram Tirumala", "Tirumala temple", "Tirumala gopuram night"],
     "the one day a year the northern gate to Vishnu's abode is opened at Tirumala")
add2("srirangam_vaikunta", "ta", "myth", ["Ranganathaswamy Temple, Srirangam", "Vaikuntha Ekadashi"], ["Srirangam Paramapada Vasal", "Srirangam temple gopuram", "Ranganathaswamy Temple Srirangam"],
     "the Paramapada Vasal, the gate of heaven at Srirangam, opens on just one day")
add2("lohri_dulla_bhatti", "pa", "folk", ["Lohri", "Dulla Bhatti"], ["Lohri bonfire", "Lohri Punjab", "Dulla Bhatti"],
     "why Punjab sings about an outlaw, Dulla Bhatti, around the Lohri bonfire")
add2("makaravilakku", "ml", "myth", ["Makaravilakku", "Sabarimala"], ["Makaravilakku Sabarimala", "Sabarimala temple", "Ponnambalamedu"],
     "the light that appears on a distant hill at Sabarimala on Makara Sankranti evening")
# Ayyappa season for Telugu + Tamil (owner 2026-11-28: "change something to go viral"). The Mandala vow runs
# ~Nov 17-Dec 27 and the season ends at Makaravilakku (Jan 14); millions of Ayyappa devotees in AP, Telangana
# and Tamil Nadu keep it, and Ayyappa Shorts channels in te/ta run 20k-60k medians right now (yt_scout 11-28).
# Sources checked 11-28: the en "Ayyappan", "Harivarasanam", "Vavar", "Pandalam" articles carry every angle.
# Never touch the women-entry dispute; frame legends as legend. ("Mahishi" on en.wiki is a Bihar village: don't use.)
add2("ayyappa_tiger_milk", "all", "myth", ["Ayyappan", "Pandalam"], ["Ayyappan riding tiger", "Ayyappa tiger painting", "Sabarimala Ayyappan"],
     "the queen faked an illness and demanded tiger's milk to get rid of the boy prince Manikantha, and he came back riding a tiger")
add2("harivarasanam", "all", "art", ["Harivarasanam", "Ayyappan"], ["Sabarimala temple night", "Ayyappan painting", "Sabarimala Sannidhanam"],
     "the lullaby sung every night to put Ayyappa to sleep, whose true composer is still disputed because temple offerings went unsigned")
add2("ayyappa_mahishi", "all", "myth", ["Ayyappan"], ["Ayyappan painting", "Ayyappan tiger", "Sabarimala Ayyappan"],
     "the demoness Mahishi asked the celibate warrior Manikantha to marry her, and his refusal ended an old curse")
add2("vavar_swami", "all", "folk", ["Vavar", "Ayyappan"], ["Vavar mosque Erumely", "Erumely Petta Thullal", "Ayyappan painting"],
     "the pirate Vavar lost to the young Ayyappa, became his trusted lieutenant, and pilgrims still pray at his shrine before the climb")
add2("ayyappa_found_baby", "all", "myth", ["Ayyappan", "Pandalam"], ["Pandalam Palace", "Pamba River Sabarimala", "Ayyappan painting"],
     "a childless king found a baby boy on the banks of the Pamba and raised him as his heir, Manikantha")
add2("ayyappa_swami_vow", "all", "folk", ["Ayyappan"], ["Sabarimala pilgrims irumudi", "Sabarimala pilgrims", "Ayyappan painting"],
     "for the weeks of the Sabarimala vow every pilgrim calls every other pilgrim 'swami', god, and every difference of rank is dropped")
add2("thiruvabharanam_pandalam", "all", "myth", ["Thiruvabharanam", "Pandalam"], ["Thiruvabharanam procession", "Pandalam Palace", "Valiyakoikkal Temple"],
     "every year Ayyappa's gold ornaments leave the Pandalam palace for Sabarimala three days before Makaravilakku, and the "
     "procession starts only when a brahminy kite, which devotees believe is Garuda, is seen circling above the temple; "
     "custom forbids the Pandalam king himself to go to Sabarimala, so he sends a family member on a palanquin")
# Ayyappa season, part 2 (2026-12-01): ta harivarasanam thedrN_JATE hit 6.6k in 35 h, the best Ajab Short since
# Dasara, while the first seven stories run out ~12-03. These 18 carry te/ta to the Thiruvabharanam/Makaravilakku
# events (festivals.py). Each angle was checked against the FIRST 14,000 chars of its wiki list (write.py's cut),
# so keep the article order. Same rules as above: no women-entry dispute, no Makaravilakku-flame claims, legend as legend.
add2("malikappuram_wait", "all", "myth", ["Maalikapurathamma", "Sabarimala Temple"], ["Malikappuram temple Sabarimala", "Sabarimala temple", "Sabarimala pilgrims"],
     "the freed Mahishi asked Ayyappa to marry her; he agreed only for a year when no first-time pilgrim (Kanni Ayyappan) comes, and every Makaravilakku her procession reaches Saramkuthi, sees their arrows, and turns back")
add2("karuppu_swami_steps", "all", "folk", ["Karuppannaswamy", "Sabarimala Temple"], ["Karuppasamy statue", "Karuppannaswamy temple", "Sabarimala temple"],
     "Karuppu Swami and Karuppai Amma, forest dwellers who helped Ayyappa defeat Udayan, have their shrine on the right side of Sabarimala's 18 steps; in Tamil villages Karuppasamy is the fierce guardian god")
add2("pandalam_pandya", "all", "history", ["Pandalam dynasty"], ["Pandalam Palace", "Valiyakoikkal Temple", "Pandalam"],
     "the king who found baby Manikanta by the Pamba came from a branch of the Pandya kings of Madurai who moved to Kerala, and an old verse calls Ayyappa the jewel of the Pandya line")
add2("ayyappa_arrow_steps", "all", "myth", ["Sabarimala Temple"], ["Pathinettampadi Sabarimala", "Sabarimala temple", "Ayyappan painting"],
     "Manikandan shot an arrow into the sky, it landed on the summit of Sabarimala, and he asked the king to build only 18 steps up to it; the king thought it impossible until Parashurama appeared to help")
add2("ayyappa_kadutha_legs", "all", "folk", ["Sabarimala Temple"], ["Sabarimala temple", "Sabarimala forest", "Ayyappan painting"],
     "Kochukadutha, a general in Ayyappa's army, kept fighting the Karimala battle after losing both legs, then chose to stay at Sabarimala and serve there")
add2("achankovil_snakebite", "all", "wonder", ["Achankovil Sastha Temple"], ["Achankovil temple", "Achankovil Sastha Temple", "Achankovil river"],
     "a Sastha temple that opens even at night for anyone bitten by a snake: they ring the temple bell, and the priests give sandalwood paste as prasadam and herbal medicine")
add2("kallidamkunnu_pebble", "all", "folk", ["Sabarimala Trek"], ["Sabarimala forest trek", "Sabarimala pilgrims", "Pamba River Sabarimala"],
     "on the forest trek to Sabarimala, pilgrims pick a pebble from the Azhutha river and drop it at Kallidamkunnu, where Mahishi's remains are believed to have been covered with stones")
add2("aryankavu_wedding", "all", "folk", ["Aryankavu Sastha Temple"], ["Aryankavu temple", "Aryankavu Sastha Temple", "Aryankavu"],
     "every December, during the Sabarimala pilgrimage, the Aryankavu temple holds a divine wedding of Sastha and Pushkala, with Kerala rites inside the temple and Tamil rites outside")
add2("ayyappa_birth_boon", "all", "myth", ["Sabarimala Temple"], ["Ayyappan painting", "Mohini painting", "Sabarimala Ayyappan"],
     "the demoness Mahishi won a boon that only a child born of Vishnu and Shiva could kill her, sure no such child could exist; then Vishnu took the form of Mohini, and Manikandan was born")
add2("ayyappa_forgave_minister", "all", "myth", ["Sabarimala Temple"], ["Ayyappan riding tiger", "Ayyappan painting", "Pandalam Palace"],
     "the prime minister plotted to send the boy Manikandan to his death for tiger's milk; when he came back with the gods as tigers and the king moved to punish the minister, Manikandan stopped him")
add2("sastha_four_ages", "all", "wonder", ["Kulathupuzha Sastha Temple", "Aryankavu Sastha Temple", "Achankovil Sastha Temple", "Ayyappan"], ["Sabarimala temple", "Aryankavu temple", "Achankovil temple"],
     "Kerala has five great Sastha temples, believed to be founded by Parashurama, and the same god is shown at a different stage of life in each: a child at Kulathupuzha, a teenager at Aryankavu, a married householder at Achankovil, a celibate yogi at Sabarimala")
add2("kulathupuzha_fish", "all", "wonder", ["Kulathupuzha Sastha Temple"], ["Kulathupuzha temple", "Kulathupuzha Sastha Temple", "Kulathupuzha river"],
     "at the temple of the child Sastha, a water nymph who desired him was allowed to live in the temple pond as a fish; its fish are called divine children, and no one may catch them")
add2("pathinettampadi_meaning", "all", "folk", ["Pathinettampadi"], ["Pathinettampadi Sabarimala", "Sabarimala 18 steps", "Sabarimala temple"],
     "each of Sabarimala's 18 steps stands for something to be crossed: the five senses, eight passions, three qualities, and knowledge and ignorance; a pilgrim who climbs them 18 times plants a coconut sapling and becomes a Guruswami")
add2("irumudi_ghee", "all", "folk", ["Sabarimala Temple"], ["Sabarimala pilgrims irumudi", "Irumudi kettu", "Sabarimala pilgrims"],
     "no pilgrim may climb Sabarimala's 18 steps without the two-part irumudi bundle on the head, and the ghee carried inside it is poured over Ayyappa's idol")
add2("bhasmasura_mohini", "all", "myth", ["Bhasmasura", "Mohini"], ["Mohini Bhasmasura painting", "Bhasmasura", "Mohini painting"],
     "Bhasmasura won the power to burn anyone to ashes by touching their head, and then went after Shiva himself; Vishnu became Mohini and led him into a dance in which he touched his own head")
add2("pettathullal_erumely", "all", "folk", ["Pettathullal", "Sabarimala Trek"], ["Erumely Petta Thullal", "Erumely Sree Dharmasastha Temple", "Sabarimala pilgrims"],
     "at Erumely, pilgrims smear their faces with colour and charcoal and dance with arrows and maces to celebrate Mahishi's death; first-timers must carry a wooden arrow, and devotees believe the eagle circling overhead is Vishnu come to watch")
add2("aiyanar_horses", "ta", "folk", ["Shasta (deity)", "Aiyanar"], ["Ayyanar horse statue", "Aiyanar temple", "Ayyanar statue Tamil Nadu"],
     "the giant horse and elephant statues outside Tamil villages belong to Aiyanar, the guardian of the village boundary, seen as the same god as Kerala's Ayyappan and named on hero stones from the 3rd century")
add2("sabari_peedam", "all", "myth", ["Sabarimala Temple", "Shabari"], ["Shabari Rama painting", "Sabarimala hills", "Shabari"],
     "Sabarimala means the hill of Shabari: the old devotee who tasted every berry so Rama would get only sweet ones, and the spot where Rama is believed to have given her moksha is called Sabari Peedam")
# Margazhi / Dhanurmasam season (owner 2026-12-01 "yes build the Margazhi season"): Dec 16 - Jan 14, the dawn
# month of Andal's Tiruppavai in Tamil Nadu and Dhanurmasam in Andhra/Telangana (Tirumala swaps its Suprabhatam
# for Tiruppavai). festivals.py serves these in the MORNING slots (ta 08:05, te 12:05) so the Ayyappa season keeps
# the evenings. "Title#phrase" in wiki = only the passage from that phrase (media.split_title), for facts that sit
# past write.py's 14,000-char cut. Every angle was checked against that cut. ta 'andal' (11-12) told the garland
# story, so andal_garland is te only.
add2("tirumala_tiruppavai", "all", "wonder", ["Venkateswara Temple, Tirumala#During Dhanurmasam", "Andal"], ["Tirumala Venkateswara temple", "Tirumala temple gopuram", "Andal painting"],
     "for one month a year Tirumala stops reciting its morning Suprabhatam and wakes the Lord with Tiruppavai, the Tamil verses of Andal, the only woman among the Alvars, one verse for each day")
add2("andal_garland", "te", "myth", ["Andal", "Srivilliputhur Andal Temple"], ["Andal painting", "Srivilliputhur Andal temple", "Andal Srivilliputhur"],
     "young Andal secretly wore the garland meant for Vishnu before it was offered; her father scolded her, but Vishnu appeared in his dream and asked only for the garland she had worn")
add2("andal_parrot", "all", "art", ["Andal"], ["Andal Srivilliputhur parrot", "Andal painting", "Srivilliputhur Andal temple"],
     "the parrot in Andal's left hand at Srivilliputhur is made fresh every day from leaves and flowers: a pomegranate flower for the beak, bamboo sticks for legs, a banana for the body, oleander petals for feathers")
add2("andal_ramanuja_pots", "all", "saint", ["Andal"], ["Andal painting", "Ramanuja", "Srivilliputhur Andal temple"],
     "in her poems the eighth-century girl-saint Andal promised Vishnu 1,000 pots of akkaravadisal if he married her, and that promise was fulfilled by Ramanuja in the 12th century")
add2("andal_bride_srirangam", "all", "myth", ["Andal", "Ranganathaswamy Temple, Srirangam"], ["Srirangam Ranganathaswamy temple", "Andal painting", "Srirangam gopuram"],
     "found as a baby under a tulasi plant, Andal grew up resolved to marry no one but Vishnu, and her father took her to Srirangam, where tradition says she was united with Ranganatha as his bride")
add2("srivilliputhur_tower", "all", "engineering", ["Srivilliputhur Andal Temple"], ["Srivilliputhur Andal temple gopuram", "Srivilliputhur temple tower", "Srivilliputhur"],
     "the 192-foot gateway tower at Srivilliputhur is believed to have been built by Periyalvar, Andal's father, with the prize money he won in religious debates at the court of the Pandya king in Madurai")
add2("tiruppavai_thailand", "all", "history", ["Tiruppavai", "Tiruvempavai"], ["Giant Swing Bangkok", "Sao Chingcha", "Andal painting"],
     "Thailand's Giant Swing ceremony was named Triyampavai-Tripavai after two Tamil Margazhi hymns, Tamil verses were recited there and at the Thai king's coronation, and the swing ceremony ran in Thai cities until 1935")
add2("kolam_ants", "all", "folk", ["Kolam"], ["Kolam rice flour", "Kolam Margazhi", "Muggulu"],
     "kolams were drawn in coarse rice flour so that ants would not have to walk far for a meal, and in Margazhi young women once covered the whole width of the road with a single kolam")
add2("margazhi_gita", "all", "myth", ["Dhanu (month)", "Margazhi"], ["Krishna Arjuna Gita painting", "Kolam Margazhi", "Vishnu temple"],
     "Krishna says in the Gita 'among months I am Margashirsha', and this month is kept so wholly for God that weddings and property purchases are put off until it ends")
add2("namakkal_anjaneyar", "ta", "myth", ["Namakkal Anjaneyar Temple"], ["Namakkal Anjaneyar", "Namakkal Anjaneyar temple", "Namakkal"],
     "Hanuman handed Lakshmi a saligrama to hold until he came back, it grew into a hill before he returned, and at Namakkal an 18-foot Hanuman carved from one stone stands with no roof above him, facing Narasimha 130 metres away")
add2("chidambaram_dance_contest", "all", "myth", ["Nataraja Temple, Chidambaram#once Shiva and his consort Parvati", "Thiruvathira"], ["Nataraja Chidambaram", "Nataraja bronze", "Chidambaram temple gopuram"],
     "Shiva and Parvati held a dance contest; when the judges kept siding with Parvati, Shiva lifted his leg to his ear to pick up and wear his earring, a feat she could not perform, and Vishnu declared him the winner")
add2("chidambara_rahasyam", "ta", "wonder", ["Nataraja Temple, Chidambaram#The main sanctum also encloses Chidambara Rahasya", "Thiruvathira"], ["Chidambaram temple", "Nataraja Chidambaram", "Chidambaram golden roof"],
     "inside Chidambaram's sanctum a secret, the Chidambara Rahasya, a chakra adorned with golden bilva leaves, stays hidden and is shown only at the six daily pujas; it stands for the vastness and formlessness of space")
add2("manikkavacakar_horses", "ta", "saint", ["Manikkavacakar"], ["Manikkavacakar", "Tirupperunthurai temple", "Manikkavasagar"],
     "sent with the Pandya king's fortune to buy horses for his cavalry, the minister Manikkavacakar met an ascetic who was Shiva himself and spent it all building a temple at Tirupperunturai; his Tiruvempavai is sung every Margazhi")
add2("bhogi_pallu", "te", "folk", ["Bhogi"], ["Bhogi bonfire", "Bhogi pallu", "Sankranti Andhra Pradesh"],
     "at Bhogi dawn, Telugu homes burn old wooden furniture they no longer need in a bonfire, and in the evening regi pallu, flowers and coins are poured over the children")
add2("pongal", "ta", "food", ["Pongal (festival)"], ["Pongal festival Tamil Nadu", "Pongal pot boiling", "Mattu Pongal cattle"],
     "a harvest festival named after the moment the rice pot boils over")
add2("sankranti", "all", "folk", ["Makar Sankranti"], ["Makar Sankranti kites", "Sankranti rangoli", "Gangireddu"],
     "the one Hindu festival fixed to the sun, not the moon, which is why its date barely moves")


# ── Season pivot, 2026-12-04 (owner "yes") ────────────────────────────────────────────────────────────────────────
# The week's biggest te/ta Shorts (compete.py, 12-02) were NOT retellings of Ayyappa's own legend, which is what we
# posted (tiger's milk 1,248 -> 330 -> 24). They were (1) what devotees do on the 41-day vow and why: "3 mistakes you
# must not make at Sabarimala" 833k, "the names a devotee gets each year" 350k (x128), and (2) a god helping an
# ordinary devotee: "Ayyappan saves a boy lost in the forest" 247k (x77), "Ayyappan harvests paddy for a poor
# devotee" 175k, "Shiva in a handful of rice" 194k. Every angle below was checked against the source text the writer
# gets (first 14,000 chars, or 5,000 from the "#phrase").
# (1) The vow, for the Ayyappa season's evening slots (festivals.py):
add2("ayyappa_vratham_41", "all", "folk", ["Sabarimala Temple#The duration of the pilgrimage"],
     ["Sabarimala pilgrims black dress", "Ayyappa devotees", "Sabarimala pilgrims"],
     "for the 41 days before the climb every Ayyappa devotee lives by a vow: only plain black or blue clothes, hair "
     "and nails left to grow untrimmed, vegetarian food, no alcohol, no swearing, no anger, a bath twice a day, and "
     "the rule to see everything and everyone around them as Ayyappa")
add2("sabarimala_open_days", "all", "wonder", ["Sabarimala Temple"],
     ["Sabarimala temple", "Sabarimala pilgrims crowd", "Sabarimala sannidhanam"],
     "one of the largest pilgrimages in the world, 10 to 15 million devotees a year, goes to a temple that opens only "
     "for the Mandala Pooja season (about 15 November to 26 December), Makaravilakku on 14 January, 14 April and the "
     "first five days of each Malayalam month")
add2("sabarimala_forest_path", "all", "folk", ["Sabarimala Temple#Millions of devotees still take"],
     ["Sabarimala forest trek", "Erumely", "Pamba river Sabarimala"],
     "millions of pilgrims still walk the old forest path of about 61 km from Erumely, over the Karimala and down to "
     "the Pamba river, the path Ayyappa himself is believed to have taken, and many also visit the Erumely mosque of "
     "Vavar, the Muslim saint who by tradition was Ayyappa's devotee")
# (2) God helps a devotee, for the morning slots until Margazhi takes them on 12-16:
add2("pusalar_mind_temple", "all", "saint", ["Pusalar"],
     ["Hridayaleeswarar Temple Thiruninravur", "Kailasanathar Temple Kanchipuram", "Pusalar Nayanar"],
     "Pusalar, a poor temple priest, had no money for a temple, so he built one for Shiva in his mind, stone by stone; "
     "the Pallava king picked the same day to consecrate his grand temple in Kanchipuram, and Shiva told the king in a "
     "dream to postpone, because He was going to Pusalar's consecration; the king came and found no temple at all")
add2("nandanar_nandi", "ta", "saint", ["Nandanar"],
     ["Sivalokanathar Temple Tirupunkur", "Tirupunkur Nandi", "Nandanar"],
     "Nandanar, born poor, a leather maker who crafted drums and a devotee of Shiva, could only stand outside temples "
     "and sing; at Tirupunkur he stood outside and the huge stone Nandi blocked his view of Shiva, so Shiva ordered Nandi "
     "to move a little aside, and the bull still appears in the moved position. Tell only the Tirupunkur story; leave "
     "out Chidambaram and the fire")
add2("sundarar_bond", "all", "saint", ["Sundarar"],
     ["Sundarar", "Tiruvennainallur temple", "Tevaram palm leaf"],
     "as Sundarar's wedding party reached the Shiva temple, an old man stopped it with a palm-leaf document saying "
     "Sundarar was bonded to serve him; a court of elders found it genuine, the old man vanished into the Shiva shrine, "
     "and Sundarar cancelled his wedding to serve Shiva")
add2("sambandar_milk", "all", "saint", ["Sambandar"],
     ["Sambandar", "Sirkazhi temple", "Tevaram"],
     "when Sambandar was three his parents took him to the Shiva temple, where Shiva and Parvati appeared before the "
     "child; his father saw drops of milk on the boy's mouth and asked who had fed him, and the boy pointed to the sky "
     "and answered with a song, the first verse of the Tevaram")


# ── Tamil-only top-up, 2026-12-21 (owner: "make it tamil targetted only starting today") ─────────────────────────────
# Ajab posts Tamil in every slot from the 12-20 evening (festivals.TAMIL_ONLY), so the Tamil season lists, built for
# one Tamil slot a day, would have run dry on 12-22. Every Ajab hit this season was a Tamil devotional "hidden why"
# about something the viewer already knows: the tree planted after 18 climbs (57k), the Harivarasanam credit (8.9k),
# Tirumala's Suprabhatam giving way to Andal (6.9k). So these are the same shape: a famous Tamil temple, saint or
# custom, and the one surprising fact behind it. Each angle was checked 2026-12-21 against the text write.py gets
# (the first 14,000 chars of the joined sources, or the 5,000 from a "#phrase").
# Margazhi mornings: the Alvars and Nayanmars whose hymns are sung this month, and Vaishnava temple secrets.
add2("madhurakavi_light", "ta", "saint", ["Madhurakavi Alvar", "Nammalvar"],
     ["Nammalvar", "Alwarthirunagari temple", "Madhurakavi Alvar"],
     "on pilgrimage in Ayodhya, Madhurakavi saw a light shining in the southern sky and followed it all the way to "
     "Alwarthirunagari, where a sixteen-year-old boy had sat silent under a tamarind tree since birth; he asked the boy "
     "a riddle, and Nammalvar spoke his first words")
add2("athi_varadar_40yrs", "ta", "wonder", ["Varadharaja Perumal Temple, Kanchipuram"],
     ["Varadharaja Perumal Temple Kanchipuram", "Athi Varadar", "Kanchipuram Varadharaja temple tank"],
     "at Kanchipuram's Varadharaja temple the original idol, carved from the wood of the atti (fig) tree, is kept "
     "under water in a secret chamber of the temple tank; it is brought out for worship only once every 40 years, for "
     "48 days, and then immersed again for the next 40 years")
add2("mudhal_alvars_rain", "ta", "saint", ["Poigai Alvar"],
     ["Thirukoilur Ulagalantha Perumal temple", "Poigai Alvar", "Mudhal Alvars"],
     "in a sudden storm at Thirukovilur three saints squeezed into a dark shelter with room for one, then felt a "
     "fourth person push in; a flash of lightning showed them it was Vishnu, and to keep seeing his face Poigai sang "
     "a hundred songs imagining the earth as a lamp of ghee with the sun as its wick")
add2("parthasarathy_moustache", "ta", "wonder", ["Parthasarathy Temple, Chennai"],
     ["Parthasarathy Temple Chennai", "Parthasarathy temple Triplicane gopuram", "Krishna Arjuna chariot painting"],
     "Chennai's Parthasarathy temple is the only place where the presiding deity has a moustache, and the marks on "
     "the image's face are believed to be wounds from Bhishma's arrows, taken while Krishna drove Arjuna's chariot "
     "without carrying any weapon")
add2("tiruppan_shoulders", "ta", "saint", ["Tiruppan Alvar"],
     ["Srirangam Ranganathaswamy temple", "Tiruppan Alvar", "Kaveri river Srirangam"],
     "a sage's stone hit a singer from the Panar community, lost in song by the Kaveri, and drew blood; back in the "
     "temple the sage found blood flowing from the forehead of Ranganatha's image, and that night Vishnu told him to "
     "carry the singer into Srirangam on his own shoulders")
add2("sowriraja_hair", "ta", "myth", ["Neelamegha Perumal Temple"],
     ["Sowriraja Perumal temple Thirukannapuram", "Thirukannapuram temple", "Neelamegha Perumal temple"],
     "a king found a hair in the temple garland and the priest Rangabhatta said it was the god's own; when the "
     "angry king came to check, Vishnu appeared wearing a sowri, a wig, to save his devotee, and at Thirukannapuram "
     "he is still called Sowriraja Perumal")
add2("tirumalisai_bed", "ta", "myth", ["Tirumalisai Alvar", "Yathothkari Perumal Temple"],
     ["Yathothkari Perumal Temple", "Tiruvekka temple Kanchipuram", "Vishnu Adisesha painting"],
     "when the Pallava king banished his disciple from Kanchipuram, the saint Tirumalisai told the god in the temple "
     "to roll up his serpent bed and follow them, and Vishnu did; the god there is still called Sonna Vannam Seitha "
     "Perumal, the Lord who did as he was told")
add2("tirumangai_toe_ring", "ta", "saint", ["Thirumangai Alvar"],
     ["Thirumangai Alvar", "Thirumangai Alvar statue", "Srirangam temple walls"],
     "a chieftain who had promised to feed a thousand people every day ran out of money and turned highway robber; "
     "he robbed a wedding party but could not pull off the groom's toe ring, and the groom turned out to be Vishnu, "
     "who taught him Om Namo Narayanaya and made the robber a saint")
add2("oppiliappan_salt", "ta", "myth", ["Oppiliappan Temple"],
     ["Oppiliappan temple", "Oppiliappan Kovil gopuram", "Tulasi plant"],
     "Vishnu came as an old man to marry sage Markandeya's young daughter, who was found as a baby under a tulasi "
     "plant; told that she could not even cook with the right amount of salt, he said he would take her saltless food "
     "as his best, and to this day the temple's food offering is cooked without salt")
add2("thondaradippodi_wakeup", "ta", "saint", ["Thondaradippodi Alvar"],
     ["Srirangam Ranganathaswamy temple", "Srirangam gopuram dawn", "Thondaradippodi Alvar"],
     "Srirangam wakes Ranganatha at dawn with ten verses by Vipra Narayana, who worshipped even the dust of devotees' "
     "feet and so was called Thondaradippodi; he planted a flower garden for the Lord, and when Thirumangai built the "
     "temple walls he left that garden untouched though it stood in the wall's path")
add2("kulasekhara_lanka", "ta", "saint", ["Kulasekhara Alvar"],
     ["Kulasekhara Alvar", "Srirangam Ranganathaswamy temple", "Rama Ravana painting"],
     "a Chera king was so lost in the Ramayana that when he heard how Ravana carried off Sita, he ordered his army to "
     "march on Lanka; later he gave up his throne, gave all his wealth to Srirangam and married his daughter to its god")
add2("andal_cloud_messenger", "ta", "art", ["Nachiyar Tirumoli"],
     ["Andal painting", "Srivilliputhur Andal temple", "Tirumala hills clouds"],
     "in her Nachiyar Tirumoli, Andal begs Vishnu not to knock down the sand castle she built on the Vaippar river, "
     "asks a cuckoo to sing for him, sends the clouds of Srivilliputhur as her messengers to Vishnu at Tirupati, and "
     "in Vaaranam Aayiram dreams her own wedding to him")
add2("tiruvasagam_signed", "ta", "saint", ["Thiruvasagam"],
     ["Nataraja Chidambaram", "Manikkavacakar", "Palm leaf manuscript Tamil"],
     "Tiruvasagam is held to be the only work written down and signed by Shiva himself: a stranger wrote the hymns "
     "as Manikkavacakar sang them and vanished, and the palm-leaf manuscript was found inside the locked sanctum of "
     "Chidambaram's Nataraja, bearing the god's signature")
add2("nathamuni_12000", "ta", "saint", ["Nathamuni"],
     ["Sarangapani Temple Kumbakonam", "Alwarthirunagari temple", "Nathamuni"],
     "at Kumbakonam Nathamuni heard ten verses of Nammalvar and learned that the rest of his 1,292 were lost; he "
     "recited Madhurakavi's hymn 12,000 times under the tamarind tree at Alwarthirunagari, and Nammalvar appeared and "
     "gave him all 4,000 verses of the Divya Prabandham")
add2("araiyar_sevai", "ta", "art", ["Araiyar Sevai", "Nathamuni"],
     ["Araiyar Sevai", "Srirangam Ranganathaswamy temple", "Srivilliputhur Andal temple"],
     "Araiyar Sevai, the Alvars' hymns sung and acted out by men of a few hereditary families who play lovelorn "
     "milkmaids longing for Krishna, survives only in a handful of temples such as Srirangam, Alwarthirunagari and "
     "Srivilliputhur, and only at three festivals, Pongal among them")
add2("periyalvar_pallandu", "ta", "saint", ["Periyalvar"],
     ["Periyalvar", "Srivilliputhur Andal temple", "Madurai temple elephant procession"],
     "when the gardener Vishnuchittar won the Pandya king's prize and was paraded through Madurai on an elephant, "
     "Vishnu appeared in the sky; instead of asking anything for himself, the saint sang Pallandu, wishing God himself "
     "a long life, and the song still opens Sri Vaishnava worship")
# Arudra Darshan (24 Dec 2026): the emerald Nataraja is uncovered the day before.
add2("uthirakosamangai_emerald", "ta", "wonder", ["Uthirakosamangai"],
     ["Uthirakosamangai temple", "Mangalanathar temple Uthirakosamangai", "Nataraja bronze"],
     "at Uthirakosamangai a six-foot Nataraja carved from emerald stays covered in sandal paste all year and is "
     "uncovered for devotees only for Arudra; no drums are played in worship there, because even small vibrations "
     "could damage the image")
# 2026-12-21: the rest of the Chidambaram Nataraja film for Arudra (prewritten_long/ta_2026-12-23.json). Passages
# ("Title#phrase") keep each fact inside write.py's 14,000-char source window.
add2("thillai_vyaghrapada", "ta", "myth",
     ["Nataraja Temple, Chidambaram#The Chidambaram temple legend is contained", "Vyaghrapada",
      "Patanjali#The name Patanjali is formed"],
     ["Vyaghrapada", "Patanjali statue", "Chidambaram temple"],
     "two sages, one given a tiger's feet to pick flowers before the bees and one born half serpent into Anasuya's "
     "cupped hands, waited in the Thillai mangrove forest to see Shiva dance again; his dance of bliss there is how "
     "the Chidambaram temple began")
add2("nataraja_apasmara", "ta", "myth", ["Apasmara", "Nataraja#He is surrounded by a ring of flames"],
     ["Nataraja bronze", "Apasmara", "Dakshinamurti"],
     "the dwarf under Nataraja's right foot is ignorance and ego, and Shiva never kills him: souls need that "
     "forgetting to live each new life, so he is held down forever by the dance while the raised left foot "
     "points to release")
add2("nataraja_symbols", "ta", "myth",
     ["Nataraja Temple, Chidambaram#The temple sanctum contains a silver sculpture", "Nataraja#His legs are bent",
      "Nataraja#In 2004, a 2 meter statue"],
     ["Nataraja bronze", "CERN Shiva statue", "Nataraja Chidambaram"],
     "a two-metre dancing Shiva stands at CERN in Geneva; every part of the Nataraja form, the drum, the fire, the "
     "hand that says do not fear, the arm hiding the heart, the ring of flames, carries a meaning")
add2("arudra_darshan", "ta", "folk",
     ["Nataraja Temple, Chidambaram#A whole year for men is said to be", "Thiruvathira"],
     ["Arudra Darshan Chidambaram", "Chidambaram temple car", "Thiruvathirai kali"],
     "a whole year of ours is one day of the gods, so Margazhi Thiruvathirai is their first puja; at Chidambaram "
     "Nataraja is bathed from 3 AM, rides the chariot and dances back into the golden hall")
# Festival-day push (owner 2026-12-22, "go ahead with all"): enough sourced stories for every slot of the big days
# (festivals.MAIN_DAYS). Each angle checked against its Wikipedia text the same day; Pancha Sabhai leaves the copper
# hall's town out because its two sources disagree (Chepparai / Tirunelveli).
add2("thiruvathirai_kali", "ta", "food", ["Thiruvathira"],
     ["Thiruvathirai kali", "Arudra Darshan Chidambaram", "Nataraja bronze"],
     "why Tamil homes cook kali on Thiruvathirai: a sweet of rice, jaggery, moong dal, coconut, cardamom and ghee, "
     "offered to Nataraja as naivedyam on the day that celebrates his cosmic dance, believed to appear as a "
     "golden-red flame, Arudhra")
add2("pancha_sabhai", "ta", "myth", ["Pancha Sabhai", "Thiruvathira"],
     ["Nataraja Chidambaram", "Kanaka Sabha Chidambaram", "Meenakshi temple Madurai"],
     "Nataraja is believed to have danced in five halls, all in Tamil Nadu, each a different dance: the Ananda "
     "Tandava in the golden hall at Chidambaram, the Sandhya Tandava in the silver hall at Madurai Meenakshi, the "
     "Kali Tandava in the ruby hall at Tiruvalangadu, the Tripura Tandava in the hall of paintings at Courtallam, "
     "and the Muni Tandava in a copper hall")
add2("thanka_anki", "ta", "wonder", ["Aranmula Parthasarathy Temple"],
     ["Aranmula Parthasarathy Temple", "Sabarimala temple", "Ayyappan"],
     "Thanka Anki, the golden attire of Ayyappa given by the king of Travancore, is kept all year in the Aranmula "
     "Parthasarathy temple and carried to Sabarimala for the Mandala season in late December; Aranmula is also a "
     "stop on the procession of Ayyappa's jewels")
add2("neyyabhishekam", "ta", "folk", ["Sabarimala Temple#Ayyappan's half-brother Kannimoola"],
     ["Sabarimala temple", "Sabarimala pilgrims irumudi", "Sabarimala pilgrims"],
     "what the Neyyabhishekam means: the ghee each pilgrim carries to Sabarimala on the head is poured over "
     "Ayyappa's idol as the merging of the soul (jeevatma) with the divine (paramatma), and part of the broken "
     "coconut goes into the temple's fire, the Azhi")
add2("suchindram_hanuman", "ta", "wonder", ["Thanumalayan Temple"],
     ["Suchindram Hanuman", "Thanumalayan Temple Suchindram", "Suchindram temple gopuram"],
     "at Suchindram's Thanumalayan temple a 22-foot Hanuman carved from a single granite block was buried in 1740 "
     "and forgotten, then rediscovered in 1930 and restored so devotees could see him again")
add2("mattu_pongal", "ta", "folk", ["Mattu Pongal"],
     ["Mattu Pongal cattle", "Pongal festival Tamil Nadu", "Tamil Nadu bullock"],
     "Mattu means bull: the day after Thai Pongal honours the cattle, above all the bulls that plough the fields, and "
     "landlord and labourer, rich and poor, old and young eat together, sharing the harvest even with animals and birds")
add2("thaipusam_vel", "ta", "myth", ["Thaipusam"],
     ["Thaipusam Palani", "Murugan vel", "Kavadi Thaipusam"],
     "Thaipusam marks Murugan's victory over the demon Surapadman with the vel, the divine spear his mother Parvati "
     "gave him; devotees fast and keep clean beforehand, then carry the kavadi and pots of milk as offerings")
# Gap fill, same day: Pongal, Thaipusam and Hanuman Jayanthi had fewer stories than slots. Each angle checked against
# its Wikipedia text on 2026-12-22. Nanganallur's Hanuman left out: its article is mostly a management dispute.
add2("hanuman_sindoor", "ta", "myth", ["Hanuman Jayanti#Hanuman is worshipped as a deity"],
     ["Hanuman sindoor", "Hanuman idol vermilion", "Hanuman painting"],
     "why Hanuman's idol is covered in sindoor: he saw Sita putting vermilion on her forehead and asked why; she said "
     "it would ensure a long life for her husband Rama, so Hanuman smeared his whole body with it to make Rama "
     "immortal, and devotees still take the vermilion from his idol for their own foreheads")
add2("pongal_chola_inscription", "ta", "history", ["Pongal (festival)#The festival is mentioned in an inscription"],
     ["Pongal festival Tamil Nadu", "Chola inscription temple", "Pongal pot boiling"],
     "Pongal is written in stone: an inscription at the Veeraraghava Swamy temple, credited to the Chola king "
     "Kulottunga I (1070-1122 CE), grants the temple land to pay for its yearly Pongal festivities, Chola and "
     "Vijayanagara temple inscriptions record pongal recipes close to today's, and the ninth-century Tiruvempavai "
     "of Manikkavacakar describes the festival")
add2("kanu_pidi", "ta", "folk", ["Pongal (festival)#Kanu Pidi is a tradition"],
     ["Pongal festival Tamil Nadu", "Turmeric plant", "House crow India"],
     "Kanu Pidi on Mattu Pongal: women and young girls lay a turmeric leaf outside the house, feed pongal and other "
     "food to the birds, above all the crows, and pray for their brothers' well-being, and brothers give gifts to "
     "their married sisters as a sign of their love")
add2("batu_caves_vel", "ta", "wonder", ["Batu Caves"],
     ["Batu Caves", "Batu Caves Murugan statue", "Batu Caves Thaipusam"],
     "a Tamil trader, K. Thamboosamy, saw that a cave entrance near Kuala Lumpur looked like Murugan's vel and built "
     "a temple inside it, finished in 1891; Thaipusam has been held at Batu Caves since 1892, pilgrims climb 272 "
     "concrete steps built in 1940, and a 42.7-metre gold-painted Murugan unveiled in January 2006 stands beside "
     "them, the tallest statue in Malaysia")
add2("thaipusam_world", "ta", "wonder", ["Thaipusam#While the festival originated in India"],
     ["Thaipusam Singapore", "Thaipusam Mauritius", "Thaipusam Malaysia"],
     "Thaipusam began in Tamil Nadu but is kept on a much larger scale in some countries abroad: it is a national "
     "holiday in Mauritius and a holiday in seven parts of Malaysia, Singapore's devotees carry milk pots from "
     "Sri Srinivasa Perumal Temple to Sri Thendayuthapani Temple, and in Medan, Indonesia, thousands follow a "
     "hundred-year-old chariot")
# Mandala Pooja, the season's peak (26-27 Dec): held back for it.
add2("aravana_name", "all", "food", ["Sabarimala Temple#The prasadam at Sabarimala"],
     ["Sabarimala Aravana", "Sabarimala temple", "Sabarimala prasadam"],
     "the name of Sabarimala's prasadam Aravana holds its recipe: ara from ari (rice), va from vellam, na from neyy "
     "(ghee); the other prasadam, Appam, is rice, banana and ghee, and the temple board has the Central Food "
     "Technological Research Institute in Mysuru advise on their quality")
# Makaravilakku (14 Jan): the hall that opens six days a year.
add2("manimandapam_six_days", "all", "wonder", ["Sabarimala Temple#The Manimandapam is the place"],
     ["Sabarimala Sannidhanam", "Sabarimala temple", "Makaravilakku Sabarimala"],
     "the Manimandapam at Sabarimala stands where Ayyappa's arrow landed, the spot he chose as his abode; its walls "
     "carry brass plates of his story, and it is open to devotees for only six days a year, during Makara Vilakku")
# Bhogi (13 Jan), the Tamil telling.
add2("bhogi_kappu", "ta", "folk", ["Bhogi"],
     ["Bhogi bonfire Tamil Nadu", "Bhogi festival", "Neem leaves"],
     "at Bhogi dawn, on the last day of Margazhi, homes burn old wooden furniture in a bonfire to close the year's "
     "accounts, and in the Kongu region people tie neem, avaram and poolappu leaves along roofs and walls: kaappu "
     "kattu, protection")
# Thai month: Murugan (15-20 Jan) and Thaipusam (22 Jan 2027, prokerala / nationaltoday).
add2("swamimalai_teacher", "ta", "myth", ["Swaminatha Swamy Temple"],
     ["Swamimalai temple", "Swaminatha Swamy Temple Swamimalai", "Murugan painting"],
     "at Swamimalai the boy Murugan explained the meaning of Om to his own father Shiva, so he is called the teacher "
     "of God; his shrine stands on top of the hill with Shiva's below, and its sixty steps are named after the sixty "
     "Tamil years")
add2("tiruttani_365", "ta", "wonder", ["Subramaniya Swamy Temple, Tiruttani"],
     ["Tiruttani Murugan temple", "Thiruthani temple steps", "Murugan Valli painting"],
     "Tiruttani's 365 steps stand for the days of the year; Murugan came here to cool his anger after killing "
     "Surapadman and married Valli here, and in this temple he holds a thunderbolt instead of his vel and rides an "
     "elephant instead of a peacock")
add2("avvaiyar_naaval", "ta", "myth", ["Murugan Temple, Pazhamudircholai"],
     ["Pazhamudircholai temple", "Avvaiyar", "Jamun tree fruit"],
     "the boy sitting in a naaval tree who shook down fruit to test the poet Avvaiyar was Murugan in disguise, and the "
     "scattered fruit named the place: Pazhamudircholai, the orchard where the fruit fell")
add2("idumban_kavadi", "ta", "folk", ["Idumban", "Kavadi Aattam"],
     ["Kavadi Thaipusam", "Palani Murugan Temple", "Idumban temple Palani"],
     "the kavadi Murugan devotees carry began with Idumban, who carried two hills for sage Agastya on a pole across "
     "his shoulders, set them down near Palani to rest, and could not lift them again because a youth, Murugan, "
     "claimed them as his own")
# 2026-12-21: chapters 1-2 of the Thaipusam film (prewritten_long/ta_2027-01-15.json), then Shorts on 01-16..18.
add2("murugan_six_faces", "ta", "myth", ["Kartikeya#According to the Skanda Purana, six divine sparks"],
     ["Shanmukha painting", "Murugan six faces", "Saravana Poigai"],
     "Murugan has six faces because, in the Kanda Puranam, he was born as six babies: a spark from each of Shiva's "
     "heads was carried by Vayu, then Agni, into the Ganges and on to Saravana lake, where the six boys were raised by "
     "the Krittikas and joined into one by Parvati, hence Arumukha, Saravanabhava and Kartikeya")
add2("tiruchendur_peacock", "ta", "myth", ["Subramaniya Swamy Temple, Tiruchendur"],
     ["Tiruchendur Murugan Temple", "Soorasamharam Tiruchendur", "Peacock India"],
     "Murugan's peacock and rooster were once his enemy: in the last battle at Tiruchendur, Surapadman fled into the "
     "sea as a mango tree spreading across the three worlds, and the vel split it into a peacock, his mount, and a "
     "rooster, his banner; the victory is re-enacted there every year as Surasamharam")
# More Tamil temple secrets (same check), for the Margazhi mornings and the general pool.
add2("srirangam_faces_south", "ta", "myth", ["Ranganathaswamy Temple, Srirangam"],
     ["Srirangam Ranganathaswamy temple", "Srirangam vimana golden", "Ranganatha reclining"],
     "Srirangam's reclining Ranganatha faces south, towards Lanka: Vibhishana was carrying the shrine home from Ayodhya "
     "when it refused to move from the island, so he left it with a local king on the condition that it face south "
     "forever, blessing Lanka")
add2("rameswaram_two_lingams", "ta", "myth", ["Ramanathaswamy Temple"],
     ["Ramanathaswamy Temple Rameswaram corridor", "Rameswaram temple", "Rameswaram temple gopuram"],
     "Rameswaram's sanctum holds two lingams, one Rama made from sand and one Hanuman brought from Kailash; Rama asked "
     "that Hanuman's be worshipped first and it still is, its 22 theerthams stand for Rama's 22 arrows, and it has the "
     "longest corridor of any Hindu temple in India")
add2("suchindram_musical_pillars", "ta", "wonder", ["Thanumalayan Temple"],
     ["Suchindram temple", "Thanumalayan Temple Suchindram", "Suchindram musical pillars"],
     "at Suchindram four 18-foot pillars, each carved out of a single stone, sound different musical notes when struck; "
     "the god's name Sthanumalayan holds all three gods, Stanu (Shiva), Mal (Vishnu) and Ayan (Brahma), and the "
     "temple's biggest festival is in Margazhi")
add2("kapaleeshwarar_peahen", "ta", "myth", ["Kapaleeshwarar Temple"],
     ["Kapaleeshwarar Temple Mylapore", "Mylapore temple tank", "Peacock India"],
     "Mylapore is named after a peahen: Parvati worshipped Shiva there in the form of a peahen, mayil, and in the same "
     "temple the boy saint Sambandar is said to have brought back to life Angam Poompavai, a girl who had died of a "
     "snakebite")
add2("thazhambu_banned", "ta", "myth", ["Uthirakosamangai#As per Hindu legend, Vishnu and Brahma contested"],
     ["Thazhambu flower", "Uthirakosamangai temple", "Lingodbhava Shiva"],
     "when Brahma lied that he had found the top of Shiva's endless flame, the thazhambu flower backed his lie, so "
     "Shiva banned it from his worship; Uthirakosamangai is one of the few Shiva temples where thazhambu is still offered")
add2("nammalvar_nine_garudas", "ta", "saint", ["Nammalvar#The Garuda Sevai utsavam"],
     ["Nava Tirupathi Garuda Sevai", "Alwarthirunagari temple", "Nammalvar"],
     "every Vaikasi the festival images of nine Vishnu temples ride their Garuda mounts through the paddy fields to "
     "Alwarthirunagari, because Nammalvar sang of all nine without moving from his tamarind tree; when his favourite "
     "pair leave, the saint's image waits, saddened, until they turn back")
add2("vaitheeswaran_doctor", "ta", "myth", ["Vaitheeswaran Koil"],
     ["Vaitheeswaran Koil", "Vaitheeswaran temple gopuram", "Palm leaf manuscript"],
     "at Vaitheeswaran Koil Shiva is the doctor: he is believed to have cured the planet Mars of leprosy, which makes it "
     "the Navagraha temple for Mars, and the village is known for Naadi astrology, palm leaves said to hold everyone's "
     "lives as foreseen by ancient sages")
add2("darasuram_singing_steps", "ta", "wonder", ["Airavatesvara Temple"],
     ["Airavatesvara Temple Darasuram", "Darasuram temple steps", "Airavatesvara temple chariot"],
     "at Darasuram's Airavatesvara temple, built by the Cholas, the carved steps by the altar are made so that they "
     "give out musical notes, and they are called the singing steps")
add2("manu_needhi_cholan", "ta", "folk", ["Thyagaraja Temple, Tiruvarur"],
     ["Manu Needhi Cholan Tiruvarur", "Thiruvarur temple", "Thiruvarur temple chariot"],
     "Tiruvarur is remembered as the capital of the legendary Chola king Manu Needhi Cholan, who killed his own wicked "
     "son to give justice to a cow, and a sculpture on the temple's north-eastern wall still shows the stone chariot, "
     "the king, the cow and his son under the chariot")
add2("mahamaham_nine_rivers", "ta", "folk", ["Mahamaham"],
     ["Mahamaham tank Kumbakonam", "Mahamaham festival", "Kumbakonam temple"],
     "once every twelve years, at Kumbakonam's Mahamaham, nine river goddesses from the Ganga to the Kaveri are believed "
     "to meet in one tank to worship Shiva and wash their own waters clean, so one dip there counts as a bath in all of "
     "them; the last was on 22 February 2016")
# Any evening: Tamil Nadu's Saturn temple.
add2("tirunallar_shani", "ta", "myth", ["Tirunallar Dharbaranyeswarar Temple"],
     ["Tirunallar temple", "Thirunallar Saneeswaran temple", "Nala theertham"],
     "people troubled by Saturn come to Tirunallar to bathe with oil in the Nala tank and wear black, because King "
     "Nala, struck by Saturn on a day he skipped his cleansing, freed himself here and asked Shiva to protect every "
     "devotee afflicted by Shani who comes to the temple")

# Pilgrim's guides (owner 2026-12-22, "yes, go ahead"): the competitor check found SRI MIRACLE (513k subs, median 805k
# views a Short) mixing "what you must know before you go to <temple>" pieces in with its legends (Tiruchendur 198k).
# Each tells ONE custom pilgrims follow at a Tamil temple and the source's reason for it, so it is still a story with
# a reveal; the title opens with who it is for. festivals.py "Pilgrim guides" posts one an evening; judge their
# views against the evening Shorts around them (analyst, ~01-05).
GUIDE_TITLE = ("TITLE for this one (a pilgrim's guide): open with who it is for and keep the specific custom, in the "
               "style of '<place> போறவங்க கட்டாயம் தெரிஞ்சுக்க வேண்டியது'; every word still true to the source")
add2("girivalam_full_moon", "ta", "wonder", ["Girivalam", "Arunachalesvara Temple"],
     ["Arunachala hill Tiruvannamalai", "Girivalam Tiruvannamalai", "Arunachalesvara Temple gopuram"],
     "what everyone walking girivalam at Tiruvannamalai should know: on full-moon nights pilgrims walk the 14 km path "
     "around the Annamalai hill barefoot and clockwise, always keeping the hill on their right, and the legend the "
     "source gives says the walk atones for sins and fulfils wishes. " + GUIDE_TITLE)
add2("tiruchendur_sea_well", "ta", "wonder", ["Subramaniya Swamy Temple, Tiruchendur"],
     ["Tiruchendur temple seashore", "Tiruchendur Murugan temple", "Tiruchendur beach devotees"],
     "what every devotee going to Tiruchendur should know: they bathe in the sea first and then cleanse again with water "
     "from Nali Kinaru, a sacred well fed by a freshwater spring 100 m from the temple on the seashore; the temple "
     "stands where, by the Kanda Puranam, Murugan fought Surapadman, who fled into the sea as a mango tree. Lead with "
     "the fresh water beside the salt sea. " + GUIDE_TITLE)
add2("palani_tonsure", "ta", "myth", ["Palani Murugan Temple"],
     ["Palani hill temple", "Palani Murugan temple steps", "Palani Dandayudhapani"],
     "why so many devotees shave their heads at Palani: they keep a vow and give up their hair in imitation of the form "
     "Murugan took when he gave up everything and came to Palani, as the source's legend tells it; the temple's "
     "Panchamritam of five ingredients is a listed Geographical Indication. " + GUIDE_TITLE)
add2("meenakshi_first", "ta", "myth", ["Meenakshi Temple"],
     ["Meenakshi Amman Temple Madurai", "Meenakshi Temple gopuram", "Meenakshi Sundareswarar wedding painting"],
     "what devotees in Madurai do that visitors often miss: most worship at Meenakshi's shrine before Shiva's, because "
     "by tradition she was born in Madurai and Shiva came to her city as an outsider, the groom; tell it through "
     "Meenakshi, the princess of Madurai. " + GUIDE_TITLE)


# Same-plot families (2026-12-04). Tamil got the tiger's-milk plot 3 times in 5 days under three keys
# (ayyappa_tiger_milk 11-28: 1,248 views, ayyappan 11-29: 330, ayyappa_found_baby 12-02: 24), and Mahishi twice
# (11-30, 12-03): these angles sit on the same episode of the same article and the writer drifts to it.
# make.pick skips a story while another member of its family posted in the same language in the last FAMILY_DAYS.
FAMILIES = {
    "manikandan_tiger_milk": ["ayyappan", "ayyappa_tiger_milk", "ayyappa_found_baby", "ayyappa_forgave_minister",
                              "pandalam_pandya"],
    "mahishi": ["ayyappa_mahishi", "ayyappa_birth_boon", "malikappuram_wait"],
    "shabari_berries": ["tr_sabari_hill", "sabari_peedam"],
    "periyalvar_prize": ["srivilliputhur_tower", "periyalvar_pallandu"],     # 2026-12-21: both tell his debate prize
    "murugan_gives_up_all": ["palani_tonsure", "murugan_fruit"],     # 2026-12-22: both turn on the fruit contest
    "meenakshi_born": ["meenakshi", "meenakshi_first"],
}
FAMILY_DAYS = 14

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
add2("alcatraz_escape", "en", "history", ["June 1962 Alcatraz escape attempt", "Alcatraz Island"], ["Alcatraz Island", "Alcatraz cell"], "three men left fake heads in their beds and vanished from Alcatraz")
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
add2("norad_tracks_santa", "en", "history", ["NORAD Tracks Santa"], ["NORAD Tracks Santa", "NORAD Tracks Santa volunteers", "Harry Shoup"], "in 1955 a little girl dialed a store's Santa line one digit wrong and got a US air-defense center")
add2("eggnog_riot", "en", "history", ["Eggnog riot"], ["United States Military Academy 1820s", "West Point North Barracks", "Jefferson Davis portrait"], "West Point cadets smuggled whiskey in for their Christmas eggnog in 1826; the party became a riot and 20 were court-martialed")
add2("jingle_bells_space", "en", "history", ["Gemini 6A#the crew of Gemini 6A had a surprise", "Jingle Bells#First song in space"], ["Gemini 6", "Gemini 6A Stafford Schirra", "Jingle Bells sheet music"], "two astronauts pranked Mission Control with a strange object in orbit and played Jingle Bells on a smuggled harmonica, one of the first songs broadcast from space")
add2("rockefeller_tree", "en", "history", ["Rockefeller Center Christmas Tree"], ["Rockefeller Center Christmas Tree", "Rockefeller Center Christmas tree 1931", "Rockefeller Center"], "the famous Rockefeller Center tree began in 1931 with Depression-era construction workers decorating a small fir on the building site")
add2("trafalgar_tree", "en", "history", ["Trafalgar Square Christmas tree", "Ian Fleming#best known for his postwar"], ["Trafalgar Square Christmas tree", "Trafalgar Square Christmas", "Trafalgar Square"], "the first one was cut down by Norwegian commandos on a 1942 raid, and the man who would create James Bond helped put it up")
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
        S[-1]["place"] = bool(_f.get("place"))    # a famous place or relic (feed.py, 2026-12-31; see PLACES)

# Trend scout stories (trends.py, 2026-11-14): new stories only (tr_ keys); a pick that reuses a bank story
# needs nothing added here. Any language, so lang comes from the entry.
for _f in _json.loads((_pl.Path(__file__).with_name("bank_trend.json")).read_text(encoding="utf-8")) \
        if _pl.Path(__file__).with_name("bank_trend.json").exists() else []:
    if str(_f.get("key", "")).startswith("tr_") and _f["key"] not in {_s["key"] for _s in S}:
        add2(_f["key"], _f["lang"], _f["kind"], _f["wiki"], _f["art"],
             _f["angle"] + (_REAL if _f["lang"] == "ta" and _f.get("real") else ""))
        S[-1]["real"] = bool(_f.get("real"))      # a real temple or living custom (Tamil needs it, see REAL)
        S[-1]["place"] = bool(_f.get("place"))    # a famous place or relic (English needs it, see PLACES)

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


# ── Wait, That's Real? top-up (owner 2026-12-23: "scout if we need any additional topics", "gta6, cybersec incidents etc.",
# "scout through reddit as well") ──────────────────────────────────────────────────────────────────────────────────
# Where they come from: r/todayilearned's most-upvoted posts of the month (10k-47k votes each), the hacker stories that
# get millions on YouTube (one person doing the impossible; dry news explainers got under 250 views), and US dates in
# January-April. Every fact in an angle was read in the Wikipedia article on 2026-12-23. A living person who is only
# part of the story stays unnamed ("a satellite engineer"). festivals.py plays them: "WTR best bets" one an evening,
# best first (the midday slot keeps the ordinary picks, so the two can be compared), dated ones on their day.
_UNNAMED = " Do not name this person: say who they are instead."
# Hackers and machines
add2("magician_hacked_marconi", "en", "people", ["Nevil Maskelyne (magician)", "Guglielmo Marconi"],
     ["Nevil Maskelyne magician", "Guglielmo Marconi wireless", "Marconi wireless telegraph 1903"],
     "in 1903 a stage magician hacked Marconi's public demonstration of wireless telegraphy and broadcast his own message "
     "into it, to make the claim of 'secure and private communication' look foolish; tell it through the magician")
add2("blind_boy_whistled_calls", "en", "people", ["Joybubbles"],
     ["Vintage telephone operator", "Rotary dial telephone", "Telephone exchange 1950s"],
     "a boy born blind, in love with telephones from age four, had perfect pitch and could whistle the exact 2600 hertz "
     "tone the phone network used as an operator signal; keep to the telephones and the whistle, leave out the rest of his life")
add2("nuclear_whistle_prison", "en", "people", ["Kevin Mitnick"],
     ["Payphone 1990s", "Kevin Mitnick", "Prison cell corridor"],
     "a hacker spent eight months in solitary because, by his own account, officials convinced a judge he could start a "
     "nuclear war by whistling into a pay phone; the twist is that he later ran his own security firm")
add2("cuckoos_egg_75_cents", "en", "people", ["The Cuckoo's Egg (book)"],
     ["Lawrence Berkeley National Laboratory", "Computer terminal 1980s", "Mainframe computer room 1980s"],
     "in 1986 an astronomer working at a California lab was asked to explain a 75-cent hole in the computer bill; he borrowed "
     "fifty terminals from colleagues' desks over a long weekend to watch the phone lines and ended up catching a hacker who "
     "sold US military secrets to the KGB." + _UNNAMED)
add2("love_letter_virus", "en", "wonder", ["ILOVEYOU"],
     ["Computer email 2000", "Office computer Windows 2000", "Floppy disk computer virus"],
     "on 4 May 2000 a love letter arrived in inboxes and infected tens of millions of computers, about 10 percent of the "
     "machines online; the student who made it walked free because his country had no law against hacking." + _UNNAMED)
add2("wannacry_kill_switch", "en", "wonder", ["WannaCry ransomware attack"],
     ["WannaCry ransomware", "Hospital computer", "Server room"],
     "an attack that locked more than 300,000 computers in 150 countries, hospitals among them, stopped within hours because "
     "a researcher registered one gibberish web address hidden in its code." + _UNNAMED)
add2("first_computer_virus_note", "en", "science", ["Creeper and Reaper"],
     ["PDP-10 computer", "Teleprinter terminal", "ARPANET computer room"],
     "in 1971 a program moved from computer to computer by itself and printed 'I'M THE CREEPER : CATCH ME IF YOU CAN'; the "
     "first antivirus program, Reaper, was written to hunt it down. Tell it as a chase between the two")
add2("bank_heist_one_typo", "en", "wonder", ["Bangladesh Bank robbery"],
     ["Federal Reserve Bank of New York", "Bangladesh Bank building", "Bank vault door"],
     "hackers sent thirty-five orders to take nearly a billion dollars from one country's account at the New York Fed; one "
     "misspelled word raised suspicion and thirty of them, 850 million dollars, were blocked")
add2("tv_pirate_never_caught", "en", "wonder", ["Max Headroom signal hijackings"],
     ["Chicago skyline 1980s", "Television static", "Television broadcast antenna Chicago"],
     "one night in November 1987 someone in a rubber mask broke into two Chicago TV stations two hours apart; the "
     "government investigated and nobody has ever been identified. Keep it clean: the mask, the buzzing sound, the 90 "
     "seconds, the hunt; do not describe what was said or done on screen")
add2("captain_midnight_hbo", "en", "people", ["Captain Midnight broadcast signal intrusion"],
     ["Satellite dish 1980s", "Satellite uplink dish", "Television set 1986"],
     "in 1986 a satellite engineer angry about a 12.95-dollar monthly fee jammed HBO across the eastern half of America for "
     "four and a half minutes in the middle of a film and signed the message Captain Midnight." + _UNNAMED)
add2("gta_was_a_police_game", "en", "wonder", ["Grand Theft Auto (video game)"],
     ["Computer game 1997", "Police car chase", "Dundee Scotland city"],
     "the first Grand Theft Auto was meant to be a game called Race 'n' Chase where you played the police officer; testers "
     "found it dull, people overseeing it tried to stop it several times, and only when the player became the criminal did it work. Name nobody")
add2("machine_signed_its_maker", "en", "wonder", ["Maillardet's automaton"],
     ["Maillardet automaton", "Franklin Institute Philadelphia", "Automaton drawing machine"],
     "a broken brass machine that had been in a fire reached a Philadelphia museum in 1928, and the family had the wrong "
     "inventor's name; once repaired it began to draw and write, and in the border of its last poem it wrote who made it")
add2("turing_was_the_computer", "en", "science", ["Turochamp"],
     ["Alan Turing", "Chess board 1950s", "Ferranti Mark 1 computer"],
     "Alan Turing wrote a chess program before any computer could run it, so in 1952 he played the computer himself, working "
     "out each move by hand on paper for up to half an hour; it lost in 29 moves")
# Animals
# On the channel's banner (2026-12-23): each has striking real photos. festivals.py "Banner stories (WTR)".
add2("signalman_jack", "en", "animal", ["Jack (baboon)"],
     ["Jack baboon signalman", "Uitenhage railway station", "Chacma baboon"],
     "a South African signalman who had lost his legs trained a baboon to work the railway signals; the railway tested the "
     "baboon and put him on the payroll for twenty cents a day and half a bottle of beer a week")
add2("blondin_omelette", "en", "people", ["Charles Blondin"],
     ["Charles Blondin tightrope", "Niagara Gorge 1859", "Niagara Suspension Bridge"],
     "an acrobat crossed the Niagara Gorge on a rope again and again, blindfolded, in a sack, with his manager on his back, and "
     "once sat down halfway to cook and eat an omelette. Leave out the deaths in Dublin")
add2("barrel_niagara", "en", "people", ["Annie Edson Taylor"],
     ["Annie Edson Taylor", "Annie Taylor barrel Niagara", "Horseshoe Falls 1901"],
     "a broke schoolteacher rode a barrel over Niagara Falls on her 63rd birthday, telling people she was 42, after testing the "
     "barrel with a cat that lived")
add2("dazzle_ships", "en", "history", ["Dazzle camouflage"],
     ["Dazzle camouflage ship 1918", "Dazzle ships painting", "Norman Wilkinson camouflage"],
     "in World War I navies painted warships in loud zebra stripes and zigzags, not to hide them but so a submarine could not "
     "tell which way they were going")
add2("bear_became_corporal", "en", "animal", ["Wojtek (bear)"],
     ["Wojtek bear soldier", "Wojtek bear statue Edinburgh", "Battle of Monte Cassino 1944"],
     "Polish soldiers raised a bear cub that learned to salute, and at Monte Cassino he is said to have carried ammunition "
     "crates like the men; he was promoted from private to corporal and retired to Edinburgh Zoo")
add2("dog_walked_home_oregon", "en", "animal", ["Bobbie the Wonder Dog"],
     ["Bobbie the Wonder Dog", "Silverton Oregon mural", "Scotch collie dog 1920s"],
     "a family from Oregon lost their dog Bobbie on a trip to Indiana in August 1923 and had to drive home without him; six "
     "months later he walked into town, having crossed rivers and the Rocky Mountain divide in winter")
add2("jack_won_an_elephant", "en", "animal", ["Alaska Zoo"],
     ["Alaska Zoo", "Asian elephant snow", "Anchorage Alaska 1960s"],
     "a grocer in Alaska won a toilet-paper contest whose prize was '3,000 dollars or a baby elephant', and he chose the "
     "elephant; she had to live in the only heated horse stalls in town, and a zoo was built around her")
add2("pigeon_guided_bomb", "en", "animal", ["Project Pigeon"],
     ["Project Pigeon", "B. F. Skinner", "Pigeon laboratory"],
     "in World War II the US paid a scientist 25,000 dollars to train pigeons to steer bombs by pecking at a picture of the "
     "target; he complained that 'no one would take us seriously'. Keep it light: the pigeons never flew a real mission")
add2("bat_bomb_burned_base", "en", "animal", ["Bat bomb"],
     ["Bat bomb", "Mexican free-tailed bat Carlsbad", "Carlsbad Army Airfield"],
     "a dentist wrote to the White House with a plan to fit bats with tiny fire bombs, and the army tried it; in May 1943 "
     "some armed bats escaped, roosted under a fuel tank and burned down the army's own base")
add2("cia_cat_spy", "en", "animal", ["Acoustic Kitty"],
     ["Cat park bench", "CIA headquarters 1960s", "Soviet embassy Washington"],
     "in the 1960s the CIA put a microphone in a cat's ear and a radio at its neck to spy on Soviet diplomats, for about 20 "
     "million dollars by one former officer's account; one says a taxi hit it on its first mission, another says the cat could not be "
     "trained, the equipment was taken out and it lived a long life. Tell both versions and end on the happy one")
add2("ship_cat_three_wrecks", "en", "animal", ["Unsinkable Sam"],
     ["Unsinkable Sam cat", "HMS Ark Royal 1941", "German battleship Bismarck"],
     "wartime newspapers told of a black cat pulled from the sea on a plank after the carrier Ark Royal went down, said to "
     "have survived the Bismarck too; it must be told as the story sailors told, because there is no firm proof of the earlier wrecks")
add2("octopus_guarded_eggs", "en", "animal", ["Graneledone boreopacifica"],
     ["Graneledone octopus", "Deep sea octopus eggs", "Monterey Canyon deep sea"],
     "researchers kept finding the same deep-sea octopus on the same rock guarding the same eggs, for 53 months, longer than "
     "any animal known; most octopuses live only a year or two and there is no sign mothers eat again")
add2("lipizzaner_horse_rescue", "en", "animal", ["Operation Cowboy"],
     ["Lipizzaner horses", "Spanish Riding School Vienna", "M24 Chaffee tank"],
     "in the last days of World War II American soldiers and German soldiers fought on the same side to save the white "
     "Lipizzaner horses of Vienna; it is one of only two times that happened")
# People and wonders
add2("emperor_of_the_united_states", "en", "folk", ["Emperor Norton"],
     ["Emperor Norton", "Emperor Norton banknote", "San Francisco 1870s"],
     "a businessman ruined by a rice deal declared himself Emperor of the United States in 1859, and San Francisco played "
     "along: shops took the money he printed, he rode ferries and trains free, and he ordered a bridge that was later built")
add2("133_days_on_a_raft", "en", "people", ["Poon Lim"],
     ["Poon Lim", "Wooden life raft ocean", "South Atlantic Ocean"],
     "a ship's steward survived 133 days alone on a wooden raft; he braided his fishing line double, used seabirds as "
     "bait, caught a shark with his hands wrapped in canvas and made a skirt from a sack. End with the king's medal")
add2("homework_was_unsolvable", "en", "people", ["George Dantzig"],
     ["Blackboard equations", "George Dantzig", "University lecture hall 1930s"],
     "a student came late to class, copied two problems off the blackboard and handed them in days later, sorry they were "
     "overdue; they were not homework but two unsolved problems in statistics, and he had solved them both")
add2("great_impostor_surgeon", "en", "people", ["Ferdinand Waldo Demara"],
     ["HMCS Cayuga", "Naval surgeon 1951", "Benedictine monk"],
     "one man worked as a monk, a sheriff's deputy, a prison warden's assistant and a teacher, all under borrowed names, and "
     "ended up as the surgeon on a warship in the Korean War with no medical degree; his motive, he said, was 'pure rascality'")
add2("lawn_chair_balloons", "en", "people", ["Lawnchair Larry flight"],
     ["Cluster balloons flight", "Weather balloon", "Long Beach Airport"],
     "a truck driver whose eyesight kept him from being a pilot tied 42 weather balloons to a lawn chair in 1982, shot far "
     "higher than he planned, was spotted by two airliners and came down in power lines unhurt. End on the landing, nothing later")
add2("movie_star_torpedo_radio", "en", "people", ["Hedy Lamarr"],
     ["Hedy Lamarr", "Hedy Lamarr patent", "Player piano roll"],
     "a Hollywood star with no formal training invented a radio system that jumps between frequencies so enemies could not "
     "jam torpedoes, with a composer who borrowed the idea from player pianos; the Navy turned it down. Keep to the invention")
add2("bridge_insurance_never_sent", "en", "wonder", ["Tacoma Narrows Bridge (1940)"],
     ["Tacoma Narrows Bridge collapse", "Tacoma Narrows Bridge 1940", "Galloping Gertie bridge"],
     "a bridge that bounced so much in the wind that its builders nicknamed it Galloping Gertie tore itself apart in 1940; "
     "then the state found that an insurance agent had kept the premium money for an 800,000-dollar policy instead of paying "
     "it in. The agent is the twist")
add2("night_sky_powered_telegraph", "en", "wonder", ["Carrington Event"],
     ["Aurora borealis", "Telegraph operator 1850s", "Solar flare drawing Carrington 1859"],
     "in September 1859 a solar storm lit the sky so brightly that miners in the Rockies got up and made breakfast, and two "
     "telegraph operators unplugged their batteries and talked for about two hours on the storm's current alone")
add2("fake_dead_officer_fooled", "en", "wonder", ["Operation Mincemeat"],
     ["Operation Mincemeat", "Royal Marines officer 1943", "HMS Seraph submarine"],
     "British spies invented an officer who never existed, gave him a fiancee, love letters and a receipt for an engagement "
     "ring, and let the enemy find his briefcase of false letters; the message to Churchill read 'Mincemeat swallowed rod, "
     "line and sinker'. Respectful and not graphic about the body")
add2("ghost_army_rubber_tanks", "en", "wonder", ["Ghost Army"],
     ["Ghost Army inflatable tank", "Inflatable tank World War II", "Ghost Army insignia"],
     "the US Army recruited artists from art schools and advertising agencies, gave them inflatable tanks and sound trucks and "
     "sent them to fool the German army more than twenty times; it stayed secret for over fifty years")
add2("moon_bat_people_newspaper", "en", "folk", ["Great Moon Hoax"],
     ["Great Moon Hoax", "Great Moon Hoax lithograph", "The Sun newspaper New York 1835"],
     "in 1835 a New York newspaper reported that a giant telescope had seen unicorns, tail-less beavers that walk upright and "
     "bat-winged people building temples on the Moon; it was never retracted")
add2("glass_flowers_harvard", "en", "wonder", ["Glass Flowers"],
     ["Glass Flowers Harvard", "Blaschka glass models", "Harvard Museum of Natural History"],
     "a professor needed plants that would never wilt for his students, so a father and son near Dresden made them out of "
     "glass, from 1887 to 1936: 4,400 models so real that visitors think they are picked flowers")
add2("bell_ringing_since_1840", "en", "wonder", ["Oxford Electric Bell"],
     ["Oxford Electric Bell", "Clarendon Laboratory Oxford", "Zamboni pile"],
     "a bell at Oxford has rung almost without stopping since 1840 on the same battery, about ten billion times, and nobody "
     "knows exactly what is inside the battery. Give it a character: the professor who bought it")
add2("pumpkin_on_the_tower", "en", "folk", ["Cornell University pumpkin prank"],
     ["McGraw Tower Cornell", "Cornell University clock tower", "Pumpkin"],
     "one October morning in 1997 a pumpkin sat on the spike of a university clock tower in New York; it stayed until March, a "
     "webcam watched it, a crane knocked it off, and how it got there is still a mystery")
add2("secret_flat_in_a_mall", "en", "wonder", ["Providence Place"],
     ["Providence Place Mall", "Shopping mall parking garage", "Shopping mall interior"],
     "eight artists built a furnished apartment in a hidden space inside a Rhode Island shopping mall in 2003 and used it "
     "for about four years before security found it; it had no running water, so they used the mall's bathrooms. Name nobody")
add2("penny_you_cannot_own", "en", "wonder", ["1974 aluminum cent"],
     ["1974 aluminum cent", "United States Mint Philadelphia", "Lincoln cent"],
     "the US Mint struck 1.5 million pennies out of aluminum, handed some to members of Congress, then changed its mind and "
     "asked for them back; a few never came home, and one turned up in 2014. Name nobody")
add2("jet_flew_without_pilot", "en", "wonder", ["1989 Belgium MiG-23 crash"],
     ["MiG-23 fighter", "F-15 Eagle Soesterberg", "MiG-23 cockpit"],
     "in 1989 a Soviet pilot lost power on take-off and ejected, and the engine came back; the jet flew on alone across "
     "Poland, East Germany and West Germany for over an hour with two American F-15s beside an empty cockpit. It killed one "
     "person when it fell, so tell the end gently")
add2("girl_wrote_to_the_kremlin", "en", "people", ["Samantha Smith"],
     ["Samantha Smith Artek", "Yuri Andropov", "Artek camp Crimea"],
     "a ten-year-old from Maine wrote to the leader of the Soviet Union to ask about war, and he answered and invited her "
     "over; she came back saying the Russians were 'just like us'. End there")
add2("wow_signal_72_seconds", "en", "space", ["Wow! signal"],
     ["Wow signal printout", "Big Ear radio telescope", "Radio telescope Ohio"],
     "in 1977 an Ohio telescope picked up a 72-second radio signal so strange that the astronomer circled it and wrote 'Wow!' on the "
     "printout; it has never come back and nobody has explained it")
add2("luckiest_unluckiest_man", "en", "folk", ["Frano Selak"],
     ["Jablanica canyon train", "Croatia lottery", "Old steam train Bosnia"],
     "a Croatian music teacher said he had cheated death again and again in trains, a plane and cars, and then he really won the lottery; "
     "reporters who checked found no record of the plane crash. The reveal is that the win is the part that checks out")
# On their day (festivals.py)
add2("mammoth_cheese_jefferson", "en", "folk", ["Cheshire Mammoth Cheese"],
     ["Cheshire Mammoth Cheese", "Thomas Jefferson portrait", "White House 1800s"],
     "a Massachusetts town used the milk of every cow it had to make one giant cheese and delivered it to President Jefferson on "
     "New Year's Day 1802")
add2("schoolteacher_blizzard", "en", "people", ["Schoolhouse Blizzard"],
     ["Schoolhouse Blizzard 1888", "One-room schoolhouse Nebraska", "Prairie blizzard"],
     "12 January 1888 began so warm on the Great Plains that people went out without coats, then a blizzard hit during school; a Nebraska "
     "teacher, Minnie Freeman, led thirteen children safely through it. Respectful: 235 people died that day")
add2("hawaii_missile_alert", "en", "wonder", ["2018 Hawaii false missile alert"],
     ["Hawaii missile alert phone", "Honolulu Waikiki", "Emergency alert phone"],
     "on 13 January 2018 every phone in Hawaii said a missile was coming and 'THIS IS NOT A DRILL'; it took 38 minutes for "
     "the second message to say it was a mistake. Tell it through people sheltering; name nobody and no politics")
add2("brinks_halloween_masks", "en", "wonder", ["Great Brink's Robbery"],
     ["Great Brink's Robbery", "Brink's armored truck 1950", "North End Boston"],
     "on 17 January 1950 robbers in Halloween masks and rubber soles used copied keys to walk into Brink's in Boston and "
     "left with 2.7 million dollars; it was called the perfect crime until one of them talked days before the time limit ran out")
add2("togo_ran_the_farthest", "en", "animal", ["1925 serum run to Nome", "Togo (dog)"],
     ["Togo sled dog", "Leonhard Seppala", "Balto statue Central Park"],
     "twenty mushers and about 150 dogs carried medicine across Alaska to save the town of Nome in the winter of 1925; Balto got the "
     "statue, but another dog, Togo, ran the farthest and the most dangerous part")
add2("groundhog_never_dies", "en", "folk", ["Punxsutawney Phil"],
     ["Punxsutawney Phil", "Groundhog Day Gobbler's Knob", "Groundhog"],
     "the club that runs Groundhog Day says there has only ever been one Phil, kept alive since the 1800s by a sip of "
     "'elixir of life', and his forecasts are right only 35 to 41 percent of the time")
add2("super_bowl_one_erased", "en", "wonder", ["Super Bowl I"],
     ["Super Bowl I 1967", "Los Angeles Memorial Coliseum 1967", "Quadruplex videotape"],
     "51 million people watched the first Super Bowl and both networks wiped the tapes to save money; decades later the best "
     "surviving copy, missing the halftime show, was found in an attic in Pennsylvania. Name nobody")
add2("vinegar_valentines", "en", "folk", ["Vinegar valentines"],
     ["Vinegar valentine card", "Victorian valentine card", "Victorian postman"],
     "for a century people mailed Valentine cards with insulting poems to people they disliked, without signing them, and in the "
     "early days the person who got the insult had to pay the postage")
add2("washington_teeth_not_wood", "en", "wonder", ["George Washington's teeth"],
     ["George Washington dentures", "George Washington portrait", "Mount Vernon"],
     "George Washington took the oath as president with one real tooth left, and his false teeth were never wood: they were "
     "ivory, metal springs, animal teeth and human teeth, some bought from the people he enslaved. Say that part plainly and respectfully")
add2("resolute_desk_ghost_ship", "en", "wonder", ["Resolute desk"],
     ["Resolute desk", "HMS Resolute", "Oval Office desk"],
     "the desk American presidents sit at was once a ship: abandoned in the Arctic ice, found drifting by an American "
     "whaler who sailed her home for Christmas 1855, given back to Britain, and sent to the White House as a desk by "
     "Queen Victoria. No living president")
add2("dying_president_twain", "en", "people", ["Personal Memoirs of U. S. Grant"],
     ["Ulysses S. Grant writing memoirs", "Mark Twain", "Ulysses S. Grant Mount McGregor"],
     "Ulysses Grant, broke after a swindler took everything and dying of cancer, raced to finish his life story so his "
     "wife would not be poor; Mark Twain published it and it earned her more than 450,000 dollars")
add2("meat_fell_from_the_sky", "en", "wonder", ["Kentucky meat shower"],
     ["Kentucky meat shower", "Turkey vulture", "Kentucky farm 1870s"],
     "on 3 March 1876 a farmer's wife in Kentucky was making soap on her porch when chunks of red meat fell out of a sky; two "
     "men tasted it. The locals' explanation, vultures, is the reveal; keep it light and not gross")
add2("spaghetti_trees_bbc", "en", "folk", ["Spaghetti-tree hoax"],
     ["Spaghetti tree hoax", "BBC Panorama 1957", "Spaghetti drying"],
     "on 1 April 1957 the BBC's most serious news programme showed a Swiss family picking spaghetti from trees, and viewers "
     "called to ask how to grow their own")


# ── Tamil "why" stories (owner 2026-12-23: "scout if we need any additional topics", "do as much deep research as you want") ──
# How they were chosen: 150 Tamil topics searched on YouTube Shorts, 25-39 results each, ranked by the MEDIAN views of
# what comes up (one viral outlier can't fool a median). Strong: Rameswaram 163k, Meenakshi temple 156k, Ravana 151k,
# Draupadi 122k, Thanjavur 113k, Karna 69k, Karuppasamy 67k, Sathuragiri 50k, Velu Nachiyar 41k, Shakuni 37k, Bhishma 33k,
# Dhanushkodi 30k, Vidura 24k. Weak: Alvars 1.8k, Nayanmars 1.5k, Pandyas 2.2k, Siddhars 2.5k, i.e. most of what our
# Margazhi mornings were telling. The titles that travelled furthest ask one plain WHY about a name everybody knows
# ("why did Ganesha curse the moon" 20M). Every fact below was read in the Wikipedia article on 2026-12-23; a legend the
# article marks as a later or folk telling keeps that label in its angle.
_WHY = (" TITLE for this one: the plain question people ask (ஏன்), with the best-known name first; the narration must "
        "answer exactly that question.")
_ROOT = "Thiruvilaiyadal Puranam"

# The pan-Indian stories below had no angle, so the writer retold a whole life in 35 seconds. One question each now.
for _k, _w, _a in [
    ("ravana_kailash", ["Ravana#Ravananugraha", "Nandi (Hinduism)#Nandi cursed Ravana"],
     "why Ravana sang to Shiva for a thousand years: he tried to lift Mount Kailash, Shiva pressed it down and trapped him, "
     "and he made a veena from his own head, hands and tendons and sang until Shiva blessed him; Nandi had already cursed "
     "him that a monkey would burn his kingdom, and Hanuman did" + _WHY),
    ("karna_kavacha", ["Karna#Surya meets Karna"],
     "why Karna gave away the armour he was born with, although his own father the Sun god came first and warned him that "
     "the Brahmin who would beg for it was Indra in disguise" + _WHY),
    ("kumbhakarna", ["Kumbhakarna"],
     "why Kumbhakarna slept six months at a time: the goddess of speech entered his mouth as he asked for his boon, and "
     "one wrong word gave him sleep instead of a throne; a thousand elephants had to walk over him to wake him" + _WHY),
    ("ashwatthama", ["Ashwatthama"],
     "why Krishna cursed Ashwatthama to wander the earth alone for three thousand years, and the gem he was born with on "
     "his forehead" + _WHY),
    ("bhishma_vow", ["Bhishma"],
     "why Bhishma lay on a bed of arrows for fifty-one days and did not die: his father's boon let him choose the hour of "
     "his death, and he waited for the sun to turn north" + _WHY),
    ("gandhari", ["Gandhari (Mahabharata)#thirty-six years"],
     "why Gandhari, who had tied a cloth over her own eyes for life, cursed Krishna, and told him what would happen "
     "thirty-six years later; Krishna accepted it" + _WHY),
    ("jatayu", ["Jatayu"],
     "why Rama himself performed the last rites of a bird: old Jatayu fought Ravana alone to save Sita and stayed alive "
     "just long enough to tell Rama which way they went" + _WHY),
    ("savitri_satyavan", ["Savitri and Satyavan"],
     "how Savitri won her husband back from Yama with words alone, walking behind the god of death and choosing her boons; "
     "Tamil women remember her on the day of Karadaiyan Nonbu"),
    ("markandeya", ["Markandeya", "Amritaghateswarar-Abirami Temple, Thirukkadaiyur"],
     "why couples go to Thirukkadaiyur when they turn sixty: it is where Shiva is believed to have saved young Markandeya "
     "from Yama himself" + _WHY),
]:
    ANGLES[_k] = _a
    _s = next(s for s in S if s["key"] == _k)
    _s["angle"], _s["wiki"] = _a, _w

# Ganesha, Shiva, Krishna, Rama
add2("ganesha_cursed_moon", "ta", "myth", ["Chandra#laughed at Ganesha"],
     ["Ganesha painting Ravi Varma", "Ganesha rat painting", "Chandra moon god painting"],
     "why nobody should look at the moon on Vinayaka Chaturthi: Ganesha fell off his little mount after a feast, the moon "
     "laughed, and Ganesha broke off his own tusk, threw it at him and cursed him never to stay whole" + _WHY)
add2("kali_foot_shiva", "ta", "myth", ["Raktabīja", "Kali#stepped on her husband's chest"],
     ["Kali standing on Shiva painting", "Kali Ravi Varma press", "Kalighat painting Kali"],
     "why Kali has her foot on Shiva's chest and her tongue out: after killing the demon whose every drop of blood became "
     "another demon she could not stop, so Shiva lay down in her path. Keep the battle bloodless on screen and in words" + _WHY)
add2("radha_krishna_one_soul", "ta", "myth", ["Radha#why he can't marry her"],
     ["Radha Krishna painting", "Radha Krishna Kangra painting", "Radha Ravi Varma"],
     "why Krishna did not marry Radha: when she asked him, he said marriage joins two souls and they were one soul already; "
     "some texts say Brahma himself married them in secret in the Bhandirvan forest (say it is some texts)" + _WHY)
add2("floating_stones_nala", "ta", "myth", ["Nala (Ramayana)"],
     ["Rama Varuna Ravi Varma", "Monkeys and Bears Build a Bridge to Lanka", "Adam's Bridge", "Hanuman painting"],
     "why the stones of Rama's bridge floated: the monkey Nala used to throw the sages' idols into the river as a naughty "
     "child, so they decreed that nothing he threw would ever sink; the stones floated apart until Rama's name was written "
     "on them. Tell only the legend: no geology and no present-day debate about the bridge" + _WHY)
add2("squirrel_rama_stripes", "ta", "myth", ["Indian palm squirrel"],
     ["Indian palm squirrel", "Monkeys and Bears Build a Bridge to Lanka", "Funambulus palmarum"],
     "why the squirrel in every Tamil yard has three stripes: a little squirrel rolled in the sand and shook it off at the "
     "end of Rama's bridge, grain by grain, and Rama stroked its back" + _WHY)
add2("bhringi_third_leg", "ta", "myth", ["Ardhanarishvara#Bhringi", "Tiruchengode"],
     ["Ardhanarishvara painting", "Ardhanarishvara Chola bronze", "Bhringi sculpture", "Tiruchengode temple"],
     "why Shiva is half Parvati: the sage Bhringi would only walk around Shiva and ignored her, so she joined Shiva's body, "
     "and he turned into a beetle to circle only the male half; he is the saint with three legs, and Tiruchengode has the "
     "temple of the half-and-half god" + _WHY)
add2("kundotharan_vaigai", "ta", "myth", [_ROOT + "#The insatiable Kundotharan", _ROOT + "#produced the river Vaigai"],
     ["Meenakshi Sundareswarar wedding painting", "Vaigai river Madurai", "Meenakshi Amman Temple"],
     "at Meenakshi's own wedding one hungry dwarf, Kundotharan, ate the whole feast and then drank every well dry, so Shiva "
     "called the river: that is how the legend says Madurai got the Vaigai" + _WHY)
add2("urmila_fourteen_year_sleep", "ta", "myth", ["Urmila#Exile and Urmila Nidra"],
     ["Lakshmana Urmila painting", "Rama Sita Lakshmana exile painting", "Ramayana painting Ayodhya palace"],
     "why Urmila slept for fourteen years: Lakshmana had to stay awake to guard Rama and Sita, so his wife took his share "
     "of sleep as well as her own" + _WHY)
add2("mandodari_frog", "ta", "myth", ["Mandodari#frog for twelve years"],
     ["Mandodari painting", "Ravana Mandodari painting", "Ravana Ravi Varma press"],
     "Ravana's queen Mandodari had once lived twelve years as a frog in a well under a curse, and grew up to be the one "
     "person in Lanka who told Ravana to send Sita back. Say only that Parvati was angry with her, no more" + _WHY)
# Mahabharata
add2("karna_bhanumati_pearls", "ta", "folk", ["Wives of Duryodhana#Tamil folktale"],
     ["Karna Mahabharata painting", "Duryodhana painting", "Indian dice game painting", "pearl necklace India"],
     "a Tamil folktale: Karna, playing dice with Duryodhana's wife, pulled at her shawl and scattered her pearls just as "
     "Duryodhana walked in, and he only asked: shall I pick them up, or string them too? That trust is why Karna never "
     "left him. Keep it clean: the pearls scatter, nothing else" + _WHY)
add2("draupadi_untied_hair", "ta", "myth", ["Draupadi#vows of untied hair", "Wives of Duryodhana#disheveled hair"],
     ["Draupadi painting Ravi Varma", "Draupadi Raja Ravi Varma", "Draupadi vastraharan painting"],
     "why Draupadi left her hair untied for years after the dice game: the vow told in the old play Venisamhara. No gore: "
     "say she would tie it only when Dushasana had been punished" + _WHY)
add2("vidura_broke_bow", "ta", "myth", ["Vidura"],
     ["Vidura Dhritarashtra", "Vidura Mahabharata", "Duryodhana painting"],
     "why Vidura broke his own bow before the great war: Duryodhana insulted his mother in open court, he resigned on the "
     "spot and never fought; some tellings say it was Vishnu's own bow and with it the Kauravas could not have lost" + _WHY)
add2("shakuni_bone_dice", "ta", "folk", ["Shakuni#Some versions of the tale", "Shakuni"],
     ["Shakuni Mahabharata", "Duryodhana painting", "Draupadi Raja Ravi Varma", "Pachisi"],
     "why Shakuni's dice never lost: a later folk version says he carved them from his own family's bones, and that he was "
     "avenging them on the house he pretended to help; say plainly that the old epic itself tells it differently" + _WHY)
# Tamil land: guardians, hills, temples
add2("karuppasamy_outside_village", "ta", "folk", ["Karuppannaswamy"],
     ["Karuppasamy statue", "Ayyanar horse", "Ayyanar temple horse statues Tamil Nadu"],
     "why Karuppasamy's temple stands outside the village with no tower, only a giant with wide eyes and a sickle blade: "
     "he guards the village and its justice, and at his festivals the oracle speaks standing on top of the blade" + _WHY)
add2("sathuragiri_siddhars", "ta", "folk", ["Sathuragiri"],
     ["Sathuragiri hills", "Sundara Mahalingam temple Sathuragiri", "Western Ghats Srivilliputhur"],
     "why locals tell you to be polite to every stranger you meet on Sathuragiri: the Siddhars are believed to walk that "
     "hill unseen even today. It is a belief: tell it as one" + _WHY)
add2("srivanchiyam_yama_first", "ta", "wonder", ["Srivanchiyam"],
     ["Srivanchiyam temple", "Yama painting", "Yama buffalo sculpture", "Tamil Nadu Shiva temple gopuram"],
     "the Tamil temple where you greet Yama, the god of death, before Shiva, where the doors stay open during an eclipse, "
     "and even when someone in the village has died" + _WHY)
add2("dhanushkodi_1964", "ta", "history", ["1964 Rameswaram cyclone", "Dhanushkodi"],
     ["Dhanushkodi church ruins", "Dhanushkodi", "Dhanushkodi railway ruins", "Pamban Bridge"],
     "Dhanushkodi was a busy railway town until one December night in 1964; the sea took it and it was declared unfit to "
     "live in, and forty years later the sea drew back for a moment and showed the drowned town again. Respectful: real "
     "people died, so no horror words and no exact death toll (the sources disagree)")
add2("thiruvalluvar_statue_tsunami", "ta", "wonder", ["Thiruvalluvar Statue"],
     ["Thiruvalluvar Statue Kanyakumari", "Thiruvalluvar statue Vivekananda rock", "Kanyakumari sunrise statue"],
     "why the Thiruvalluvar statue at Kanyakumari, unveiled on 1 January 2000, stood untouched when the 2004 tsunami hit "
     "it, and why it is exactly 133 feet with its pedestal: one for each chapter of the Kural. No politicians" + _WHY)
# Tamil freedom fighters (Republic Day; Velu Nachiyar on her birthday, 3 January)
add2("velu_nachiyar", "ta", "history", ["Velu Nachiyar"],
     ["Velu Nachiyar", "Velu Nachiyar statue Sivaganga", "Sivaganga palace"],
     "Rani Velu Nachiyar of Sivaganga lost her husband and her kingdom to the East India Company, spent eight years "
     "planning, and took it back: the first Indian queen to go to war with the Company" + _WHY)
add2("kuyili_ghee", "ta", "history", ["Kuyili", "Velu Nachiyar"],
     ["Kuyili Sivaganga", "Velu Nachiyar", "Sivaganga palace", "oil lamp flame India"],
     "Kuyili, commander in Velu Nachiyar's army, who by local oral tradition destroyed the Company's armoury at the cost of "
     "her own life; a village still worships her. Say it is told in folk songs, and say gently that she gave her life: "
     "never describe how")
add2("maruthu_valari", "ta", "history", ["Maruthu Pandiyar", "Valari"],
     ["Marudhu Pandiyar", "Sivaganga palace", "Kalayarkoil", "Marudhu brothers Sivaganga"],
     "the Tamil boomerang, the valari, and the two Marudhu brothers of Sivaganga who were masters of it and fought the East "
     "India Company until 1801. Say they gave their lives, not how")
add2("uthiramerur_pot_vote", "ta", "history", ["Uthiramerur#Two later inscriptions"],
     ["Uthiramerur inscription", "Vaikunta Perumal Temple Uthiramerur", "palm leaf manuscript Tamil"],
     "a Tamil village chose its council 1,100 years ago by dropping names on palm leaves into a pot and letting a small boy "
     "draw them; anyone who had not shown his accounts, or whose relatives had not, was barred. Leave caste out: use only "
     "the pot, the boy, the accounts, the one-year term")
add2("tiruppur_kumaran_flag", "ta", "history", ["Tiruppur Kumaran"],
     ["Tiruppur Kumaran", "Indian National Congress flag 1931"],
     "why Kumaran of Tiruppur is called Kodi Kaatha Kumaran: he fell on a march in January 1932 and never let the banned "
     "flag out of his hand" + _WHY)
# Festival days, January to April 2027 (dates in festivals.py)
add2("abhirami_pattar_new_moon", "ta", "saint", ["Abhirami Pattar"],
     ["Abhirami Pattar", "Thirukkadaiyur temple", "full moon night temple India"],
     "Thai Amavasai: Abhirami Pattar told the king it was a full moon on a new-moon day, and was given until nightfall for "
     "the moon to rise or burn; he sang to the goddess Abhirami, and that song is still sung")
add2("suryanar_nine_planets", "ta", "myth", ["Suryanar Kovil"],
     ["Navagraha sculpture", "Surya chariot painting"],
     "the one Tamil temple that belongs to the Sun and all nine planets: they healed a sage without Brahma's leave, were "
     "cursed with his illness themselves, and Shiva gave them this place" + _WHY)
add2("kumbakonam_pot", "ta", "myth", ["Adi Kumbeswarar Temple, Kumbakonam"],
     ["Adi Kumbeswarar Temple", "Mahamaham tank Kumbakonam", "Kumbakonam temple tank"],
     "why Kumbakonam is named after a pot: when the old world ended, Brahma's pot with the seed of all life floated to that "
     "spot, and Shiva's arrow broke it open; its nectar is believed to have filled two tanks there" + _WHY)
add2("brahma_lie_no_temple", "ta", "myth", ["Lingodbhava"],
     ["Lingodbhava sculpture", "Lingodbhava Airavatesvara", "Brahma painting", "Brahma Vishnu Shiva painting"],
     "why Brahma has almost no temples: Shiva stood as an endless pillar of light, Vishnu dug down and admitted he had lost, "
     "Brahma flew up and lied that he had seen the top" + _WHY)
add2("neelakantha_throat", "ta", "myth", ["Halahala", "Maha Shivaratri#gulped the Halahala"],
     ["Shiva drinking poison painting", "Samudra manthan painting", "Neelakantha Shiva painting"],
     "why Shiva's throat is blue: he drank the poison that was killing gods and demons alike, and his wife gripped his neck "
     "with both hands so it could go no further; this is one of the things remembered on Maha Shivaratri night" + _WHY)
add2("shivaratri_stay_awake", "ta", "myth", ["Maha Shivaratri"],
     ["Maha Shivaratri temple night", "Shivaratri lamps temple", "Shiva Parvati marriage painting"],
     "why devotees stay awake all night on Maha Shivaratri: in one tradition it is the night Shiva and Parvati married, in "
     "another the night of his great dance; what they do through the four parts of that night" + _WHY)
add2("vedaranyam_door", "ta", "saint", ["Vedaranyam#gates of the temple", "Vedaranyeswarar Temple"],
     ["Vedaranyeswarar Temple", "Appar saint sculpture", "Sambandar Chola bronze", "temple door India"],
     "the temple door that the Vedas themselves had locked: at Vedaranyam the old saint Appar had to sing to open it and "
     "the child saint Sambandar sang to close it" + _WHY)
add2("five_element_temples", "ta", "wonder", ["Pancha Bhuta Sthalam"],
     ["Ekambareswarar Temple Kanchipuram", "Jambukeswarar Temple", "Arunachaleswarar Temple", "Srikalahasti temple",
      "Nataraja temple Chidambaram"],
     "five temples where Shiva is worshipped as earth, water, fire, air and space, and what a visitor sees in each: at "
     "Chidambaram, space itself")
add2("nataraja_changed_leg", "ta", "myth", [_ROOT + "#alters his attitude in the Silver Temple", "Meenakshi Temple"],
     ["Nataraja bronze Chola", "Meenakshi Amman Temple", "Meenakshi temple hall pillars"],
     "why the dancing Shiva in Madurai lifts the other leg: a Pandya king learning to dance found out how much it hurts, and "
     "begged the god to change feet and rest" + _WHY)
add2("mayana_kollai", "ta", "myth", ["Mayana Kollai", "Angala Devi#fifth head of Brahma"],
     ["Angalamman temple Melmalayanur", "Mayana Kollai festival", "Bhairava skull bowl sculpture", "Kali Ravi Varma press"],
     "why the goddess is carried to the cremation ground the day after Shivaratri: Brahma's head clung to Shiva's hand and "
     "ate everything he was given, so Parvati as Angalamman laid out food on the burning ground and freed him. No animal "
     "sacrifice, no blood" + _WHY)
add2("ekambareswarar_mango", "ta", "myth", ["Ekambareswarar Temple (Kanchipuram)"],
     ["Ekambareswarar Temple Kanchipuram", "Ekambareswarar mango tree", "Kamakshi painting"],
     "Panguni Uthiram, the day of divine weddings: Parvati made a Shiva of sand under a mango tree, the river rose to wash "
     "it away and she held it in her arms, and Shiva himself came out and married her")
add2("puthandu_first_sight", "ta", "history", ["Puthandu"],
     ["Vishu kani", "Ugadi pachadi"],
     "why Tamil families lay out a tray with a mirror, gold and three fruits the night before Puthandu and look at it "
     "before anything else" + _WHY)
add2("kallazhagar_late_wedding", "ta", "myth", ["Kallalagar Temple"],
     ["Kallalagar Vaigai river festival", "Kallalagar golden horse", "Chithirai festival Madurai", "Alagar Koyil"],
     "why Kallazhagar turns back in the middle of the Vaigai: he sets out for his sister Meenakshi's wedding, steps into the "
     "river, and hears that it is already over" + _WHY)

# Real temples and living customs (owner 2026-12-31: "go ahead with all the changes needed"). Our Tamil Shorts of
# 12-08..12-30: about a temple you can visit or a custom people keep, middle 255 views (39 Shorts) and all 7 that passed
# 2,000; retold legends, middle 71 (28), none past 2,000 (ordinary days only: 222 against 66). Every fact below was read in
# the article named. On ordinary days make.pick takes only REAL stories for Tamil (make.REAL_ONLY_FROM). Each angle is one
# question a visitor would ask out loud.
_REAL = (" Open on this question as a visitor would ask it out loud; the narration answers exactly that question. What people "
         "believe is told as belief.")


def real(key, wiki, art, angle, kind="wonder"):
    add2(key, "ta", kind, wiki, art, angle + _REAL)


real("kal_garuda_weight", ["Thirunarayur Nambi Temple#Kal Garuda, an image", "Thirunarayur Nambi Temple#Kal Garuda"],
     ["Nachiyar Kovil", "Nachiyar Koil temple", "Thirunarayur Nambi Temple", "Garuda sevai procession"],
     "why the stone Garuda at Nachiyar Koil needs 4 people to lift it in the shrine and 128 at the main gate: it is believed "
     "to get heavier at every gate it passes, 4, 8, 16, 32, 64, then 128")
real("samayapuram_no_bath", ["Mariamman Temple, Samayapuram"],
     ["Samayapuram Mariamman Temple", "Mariamman temple Tamil Nadu", "Mariamman idol", "neem leaves offering temple"],
     "why the main idol of Samayapuram Mariamman is never bathed like other gods: it is made of sand, clay and herbs, so the "
     "holy bath is given to a small stone statue in front of it", "folk")
# 2027-01-01: Amman is what Tamil Shorts viewers watch most (Amman uploads beat the same channel's others on 17 of 18 small
# channels), and we had one Amman story left.
real("vekkali_no_roof", ["Vekkali Amman Temple"],
     ["Vekkali Amman Temple", "Vekkali Amman Woraiyur", "Woraiyur temple", "Amman temple Tiruchirappalli"],
     "why Vekkali Amman of Woraiyur, Tiruchirappalli, has no roof over the sanctum: a roof was built at different times, and "
     "people believe the goddess's power burnt it each time; the Cholas are said to have worshipped the goddess before going to war", "folk")
real("masani_chilli_justice", ["Masani Amman"],
     ["Masani Amman Temple", "Masani Amman Anaimalai", "Anaimalai temple", "red chillies offering temple"],
     "why devotees at Masani Amman temple, Anaimalai, grind red chillies and put them on a stone: it is the Neethi Kall, the "
     "stone of justice, and the goddess there lies down in the sanctum instead of sitting or standing", "folk")
real("bannari_drum_ban", ["Bannari Mariamman Temple"],
     ["Bannari Amman Temple", "Bannari Mariamman Temple", "Mariamman festival Tamil Nadu", "Kundam fire walking festival"],
     "the story told at Bannari Amman temple near Sathyamangalam about a British officer who tried to stop the drums and dancing at "
     "the festival, saw two maidens with snakes around their necks in a vision, and took the order back", "folk")
real("alagar_karuppu_door", ["Kallalagar Temple#18 granite steps", "Kallalagar Temple"],
     ["Kallalagar temple Alagar Koyil", "Alagar Koyil gopuram", "Karuppasamy statue", "Alagar hills Madurai"],
     "why one door at Alagar Koyil stays shut all year: the guardian Karuppuswamy is worshipped as the 18 steps behind it, it "
     "opens once a year in Aadi, and even the temple's own festival god may not walk through", "folk")
real("kanchi_gate_of_death", ["Kailasanathar Temple, Kanchipuram#Circumambulatory passage"],
     ["Kailasanathar Temple Kanchipuram", "Kanchi Kailasanathar temple passage", "Kailasanathar temple Kanchipuram sculpture"],
     "why people crawl through a narrow opening at one of the oldest temples in Kanchipuram: they go in by the Gate of Death and come "
     "out by the Gate of Birth, as if born again")
real("pillaiyar_suzhi", ["Pillaiyar Suḻi"],
     ["Pillaiyar suzhi", "palm leaf manuscript Tamil", "Ganesha statue Tamil Nadu", "Tamil handwriting"],
     "why Tamil people write a small curl (Pillaiyar Suzhi) at the top of the page before anything else, even in an exam: it "
     "stands for Pillaiyar, and one explanation is that it tested whether a palm leaf was good enough to write on", "folk")
real("madapuram_cut_coin", ["Madapuram"],
     ["Madapuram Kali temple", "Bhadrakali statue Tamil Nadu", "terracotta horse Aiyanar temple", "Indian coins"],
     "why people come to the Madapuram Kali in wet clothes and cut a coin in two: they treat the goddess as a court of justice "
     "and state their complaint to her; she stands under the open sky with a 30-foot horse over her instead of a roof", "folk")
real("tirunageswaram_blue_milk", ["Tirunageswaram Naganathar Temple#turning to blue colour", "Tirunageswaram Naganathar Temple"],
     ["Tirunageswaram Naganathar Temple", "Rahu statue Navagraha", "milk abhishekam", "Navagraha shrine"],
     "why crowds watch the milk at Tirunageswaram: poured over the image of Rahu during Rahu Kalam it is said to turn blue, and "
     "devotees consider it a miracle")
real("srirangam_never_out", ["Ranganathaswamy Temple, Srirangam#Padi Thandadha", "Ranganathaswamy Temple, Srirangam#Serthi Sevai"],
     ["Srirangam Ranganathaswamy temple", "Srirangam gopuram", "Srirangam temple hall pillars", "Srirangam temple procession"],
     "why Srirangam's goddess Ranganayaki never steps out of her shrine: she is called the wife who never crosses her doorstep, "
     "and she and Ranganatha are seen together on one day a year, Panguni Uthiram. Do not mention his other brides or any "
     "invasion", "folk")
real("chennimalai_bulls", ["Chennimalai#temple bulls"],
     ["Chennimalai Murugan temple", "Chennimalai", "temple bull Tamil Nadu", "Murugan temple hill steps"],
     "who climbs 1,320 steps every single day at the Murugan temple of Chennimalai: the temple's own bulls, which carry the holy "
     "water up from a well at the foot of the hill", "animal")
real("full_circle_shiva", ["Parikrama#gomukhi", "Parikrama"],
     ["Shiva temple Tamil Nadu", "gomukhi Shiva temple", "Shiva lingam abhishekam", "Indian temple corridor pillars"],
     "why you do not walk a full circle around Shiva: at the outlet where the water of the holy bath flows out, people stop, "
     "turn around and walk back the other way", "folk")
real("nithya_kalyanam", ["Nithyakalyana Perumal temple"],
     ["Nithyakalyana Perumal temple Thiruvidandai", "Varaha sculpture", "Hindu wedding garland", "Tamil wedding"],
     "which god gets married every single day of the year: at Thiruvidandai near Chennai Vishnu is believed to marry one of 360 "
     "maidens a day, so people whose own wedding is delayed go there")
real("tiruvarur_feet", ["Thyagaraja Temple, Tiruvarur#feet of Thyagaraja", "Thyagaraja Temple, Tiruvarur#standing Nandi"],
     ["Thyagaraja Temple Tiruvarur", "Tiruvarur temple gopuram", "Kamalalayam tank Tiruvarur", "Nandi statue"],
     "what the temple at Tiruvarur keeps hidden under flowers: the feet of Thyagaraja are shown only twice a year; and here "
     "Nandi stands instead of sitting")
real("nagercoil_thatched", ["Nagaraja Temple, Nagercoil#thatched"],
     ["Nagaraja Temple Nagercoil", "Nagaraja temple Nagercoil entrance", "naga stones temple", "thatched hut Tamil Nadu"],
     "why a famous temple keeps a mud hut with a thatched roof as its holiest room: Nagercoil's snake god still sits on a sand "
     "floor, visitors are given a little of that sand, and fresh river sand is laid every year")
real("butterball_seven_elephants", ["Krishna's Butterball"],
     ["Krishna's Butterball Mahabalipuram", "Krishna's Butter Ball Mamallapuram", "Thanjavur dancing doll"],
     "why the giant round rock on a slope at Mamallapuram does not roll down: about 250 tonnes, and in 1908 seven elephants could "
     "not move it; Raja Raja Chola is said to have had the never-falling Thanjavur doll made after it")
real("rameswaram_22_wells", ["Ramanathaswamy Temple#22 arrows", "Ramanathaswamy Temple#Rama's quiver"],
     ["Ramanathaswamy Temple Rameswaram", "Rameswaram temple corridor", "Rameswaram theertham well", "Rameswaram Agni theertham"],
     "why pilgrims at Rameswaram bathe at 22 places inside one temple: the 22 wells and ponds stand for the 22 arrows in Rama's "
     "quiver", "folk")
real("koothanur_saraswathi", ["Koothanur Maha Saraswathi Temple"],
     ["Koothanur Saraswathi temple", "Saraswati statue Tamil Nadu", "Saraswati veena painting", "palm leaf manuscript Tamil"],
     "where in Tamil Nadu is the one temple that belongs to Saraswathi: temples for the goddess of learning are very rare, and "
     "Koothanur is the only one in the state with her as the main deity; Ottakoothar and Kambar sang of it")
real("srirangam_tower_400", ["Ranganathaswamy Temple, Srirangam#remained incomplete for over 400 years", "Gopuram#1987"],
     ["Srirangam Rajagopuram", "Srirangam gopuram", "Ranganathaswamy Temple Srirangam aerial", "Srirangam temple tower"],
     "why Srirangam's great tower stood unfinished for over 400 years: its base was built around 1500, and it was completed only "
     "in 1987, when a head of the Ahobila Matha collected donations; it is 73 metres tall", "history")
real("nellaiappar_96_notes", ["Nellaiappar Temple#musical notes"],
     ["Nellaiappar Temple Tirunelveli", "Nellaiappar temple musical pillars", "Nellaiappar temple hall"],
     "how a stone pillar can play music: in Tirunelveli's Nellaiappar temple two giant pillars, each cut from a single stone with 48 "
     "small pillars, give out musical notes when struck")
real("punnainallur_oil", ["Punnainallur Mariamman Temple"],
     ["Punnainallur Mariamman temple Thanjavur", "Mariamman temple Tamil Nadu", "ant hill temple", "Mariamman idol"],
     "why the Mariamman of Punnainallur near Thanjavur is anointed with oil only once in five years: her image is made of sand "
     "over an ant-hill", "folk")
real("thirukoshtiyur_secret", ["Sowmya Narayana Perumal temple#climbed up", "Sowmya Narayana Perumal temple"],
     ["Sowmya Narayana Perumal temple Thirukoshtiyur", "Thirukoshtiyur temple", "Ramanuja statue", "Ramanuja painting"],
     "what Ramanuja shouted from the top of the temple at Thirukoshtiyur: the sacred verse his teacher had told him never to "
     "reveal; the teacher was pleased by his spirit and gave him a new name, Emperumanar. No mention of caste", "saint")
real("tirupati_laddu_1715", ["Tirupati laddu"],
     ["Tirupati laddu", "Tirumala Venkateswara temple", "Tirumala temple queue", "laddu sweet"],
     "since when has Tirupati given a laddu: the offering began on 2 August 1715 as a loose sweet called Manoharam, it became "
     "round only in 1940, and about 620 people now work on it", "food")
real("temple_bell_why", ["Ghanta"],
     ["temple bell India", "Hindu temple bell", "temple entrance bell Tamil Nadu"],
     "why people ring the bell when they walk into a temple: the sound is believed to welcome the god, and it is said to pull the "
     "mind away from whatever it was thinking", "folk")
real("nageswaran_sun_rays", ["Nageswaraswamy Temple#first three days"],
     ["Nageswaraswamy Temple Kumbakonam", "Kumbakonam Nageswaran temple", "sun rays temple", "Kumbakonam temple gopuram"],
     "on which days of the year the sun itself enters a Kumbakonam temple: only in the first three days of Chithirai do its rays "
     "fall straight on the base of the god in the sanctum")
real("kanchi_two_lizards", ["Varadharaja Perumal Temple, Kanchipuram#lizards"],
     ["Varadharaja Perumal Temple Kanchipuram", "Kanchipuram golden lizard", "Varadharaja Perumal temple pillars"],
     "why there are a gold lizard and a silver lizard on the ceiling of Kanchipuram's Varadaraja temple: one legend says a sage's "
     "disciples were cursed to become lizards", "folk")
real("tiruvottiyur_armour", ["Thyagaraja Temple, Tiruvottiyur#armour"],
     ["Thyagaraja Temple Tiruvottiyur", "Tiruvottiyur temple", "Shiva lingam armour", "Chennai temple gopuram"],
     "why the god at Tiruvottiyur in Chennai wears armour all year: underneath is a mound of mud, and it is uncovered for devotees "
     "at the full moon of Karthigai")
real("toe_ring_silver", ["Toe ring#respected"],
     ["toe ring India", "Indian toe ring silver", "bride feet India mehndi"],
     "why the metti on a married woman's toe is silver and not gold: gold is held in such respect that many Hindus do not wear it "
     "below the waist", "folk")
real("thirukalukundram_birds", ["Vedagiriswarar Temple"],
     ["Vedagiriswarar temple Thirukazhukundram", "Thirukazhukundram", "Egyptian vulture", "Thirukalukundram hill temple"],
     "who came to lunch at the hill temple of Thirukalukundram: a pair of birds, most likely Egyptian vultures, believed to have "
     "come for centuries before noon to be fed rice, wheat, ghee and sugar by the priests", "animal")
real("ayiram_kali_five_years", ["Aayiram Kaliamman Temple"],
     ["Aayiram Kaliamman temple", "Kali statue Tamil Nadu", "wooden Kali idol", "Karaikal temple"],
     "why the Aayiram Kaliamman of Tirumalairayanpattinam gets her special pooja only once in five years: a palm leaf found with "
     "her idol on the beach asked for 1,000 items every day, which nobody could manage. No mention of any caste", "folk")
real("sarangapani_two_doors", ["Sarangapani Temple#Vaasal"],
     ["Sarangapani Temple Kumbakonam", "Sarangapani temple chariot stone", "Kumbakonam temple gopuram"],
     "why the temple of Sarangapani in Kumbakonam changes its door every six months: from 15 January to 15 July people enter by the "
     "Uttarayana door and for the other half of the year by the Dakshinayana door")
real("thayumanavar_mother", ["Thayumanaswami Temple, Rockfort"],
     ["Thayumanaswami Temple Rockfort", "Rockfort Tiruchirappalli", "Rockfort temple Trichy", "Kaveri river Tiruchirappalli"],
     "why Shiva is called the one who became a mother on Trichy's Rockfort: legend says a flood in the Kaveri kept a pregnant "
     "woman's mother away, so he came in the mother's shape and looked after her", "myth")
real("rudraksha_blue_fruit", ["Rudraksha"],
     ["Rudraksha fruit", "Rudraksha beads", "Elaeocarpus ganitrus", "Rudraksha mala"],
     "what a rudraksha really is: the stone of a bright blue fruit, which is why they are sometimes called blueberry beads; the "
     "ridges are counted as faces", "nature")
real("navagraha_look_away", ["Navagraha#no two grahas facing each other"],
     ["Navagraha shrine Tamil Nadu", "Navagraha statues", "Navagraha temple", "Shani statue"],
     "have you noticed that the nine planets in a temple never look at each other: each has its own direction, colour and mount, "
     "and no two are placed face to face", "folk")
real("ucchi_pillaiyar_why_hill", ["Ucchi Pillayar Temple, Rockfort#Vibhishana"],
     ["Ucchi Pillayar Temple Rockfort", "Rockfort Tiruchirappalli", "Ganesha statue Tamil Nadu", "Srirangam from Rockfort"],
     "why Pillaiyar sits right at the top of Trichy's Rockfort: legend says he was the boy who put down the Ranganatha idol that "
     "Vibhishana was carrying to Lanka, then ran up this hill to get away", "myth")
real("kumkum_from_turmeric", ["Kumkuma"],
     ["Kumkuma powder", "turmeric powder", "kumkum market India", "turmeric root"],
     "how yellow turmeric turns into red kumkum: the dried powder is mixed with a little slaked lime and changes colour", "folk")
real("vadapalani_hut", ["Vadapalani Andavar Temple"],
     ["Vadapalani Murugan temple", "Vadapalani Andavar Temple Chennai", "Murugan painting", "Palani temple steps"],
     "how one picture became Chennai's Vadapalani temple: a devotee who could not afford a painting of Murugan was given it by the "
     "shopkeeper, who said Murugan had come in his dream, and he worshipped it in a thatched hut on this spot. Leave out every "
     "offering of a body part", "folk")
real("tiruvarur_chariot", ["Thyagaraja Temple, Tiruvarur#chariot festival"],
     ["Tiruvarur temple car", "Tiruvarur chariot festival", "Thyagaraja Temple Tiruvarur", "temple car Tamil Nadu"],
     "how big is the temple chariot of Tiruvarur, the largest of its kind in Asia: 96 feet tall and 300 tonnes, and it is still "
     "pulled around the temple's four streets each year")
real("thirucherai_five", ["Saranathan Temple#five consorts"],
     ["Saranathan temple Thirucherai", "Vishnu Bhudevi Sridevi bronze", "Thirucherai temple"],
     "at which temple Vishnu is seen with five consorts: Thirucherai near Kumbakonam, the only one of the 108 Divya Desams; and why "
     "Brahma is said to have made a pot from this village's sand")
real("akhilandeshwari_earrings", ["Jambukeswarar Temple, Thiruvanaikaval#ear-rings", "Jambukeswarar Temple, Thiruvanaikaval#ear rings"],
     ["Jambukeswarar Temple Thiruvanaikaval", "Thiruvanaikaval temple gopuram", "Akhilandeshwari", "Adi Shankara painting"],
     "why the goddess of Thiruvanaikaval wears special earrings: she is believed to have been in deep anger, so Adi Shankara gave her "
     "earrings with the Sri Chakra and placed her son Pillaiyar right opposite her", "myth")
real("shaligram_sea_stone", ["Shaligram"],
     ["Shaligram stone", "Ammonite fossil Nepal", "Kali Gandaki river", "Shaligram shila worship"],
     "how a sea creature came to be worshipped as Vishnu: the saligramam is an ammonite fossil from an ancient sea, picked up in a "
     "river in the Himalayas", "science")
real("ramaswamy_three_rounds", ["Ramaswamy Temple, Kumbakonam"],
     ["Ramaswamy Temple Kumbakonam", "Ramaswamy temple Kumbakonam pillars", "Ramayana painting temple"],
     "how you can read the whole Ramayana by walking: at Kumbakonam's Ramaswamy temple it is painted along the walls in three "
     "parts, one for each round you walk", "art")
real("yathothkari_left", ["Yathothkari Perumal Temple"],
     ["Yathothkari Perumal Temple Kanchipuram", "Ranganatha reclining sculpture", "Kanchipuram temple gopuram"],
     "why Vishnu lies on his left hand in one Kanchipuram temple when elsewhere he lies on his right: legend says he got up and "
     "left with his devotee when the king threw the man out, and came back", "myth")
real("attukal_pongala", ["Attukal Temple"],
     ["Attukal Pongala", "Attukal temple Thiruvananthapuram", "Pongala pots women Kerala", "Kannagi statue"],
     "why millions of women light a stove on the streets of one city on the same day: Attukal Pongala, a Guinness record, at a "
     "temple linked with Kannagi", "folk")
real("tiruchengode_snake", ["Ardhanareeswarar Temple#60 ft long snake", "Ardhanareeswarar Temple"],
     ["Tiruchengode temple", "Ardhanareeswarar Temple Tiruchengode", "Tiruchengode hill snake", "Ardhanarishvara sculpture"],
     "why there is a 60-foot snake on the hill at Tiruchengode: the hill is called Nagamalai after it, and the temple above is for "
     "the god who is half Shiva, half Parvati")
real("valampuri_conch", ["Shankha#Valampuri"],
     ["Valampuri shankha", "Dakshinavarta shankha", "Turbinella pyrum shell", "conch blowing temple"],
     "why a valampuri conch is so prized: almost every conch coils one way, and the one that coils the other way is very rare and "
     "is associated with Vishnu", "nature")
real("mannargudi_butter", ["Rajagopalaswamy Temple, Mannargudi#Vennai Thazhi", "Rajagopalaswamy Temple, Mannargudi#Haridra"],
     ["Rajagopalaswamy temple Mannargudi", "Mannargudi temple tank", "Krishna butter sculpture", "Mannargudi temple gopuram"],
     "why the devotees at Mannargudi put fresh butter on their god: in the Vennai Thazhi procession Rajagopalan goes out as the "
     "butter thief Krishna, and only here do people offer it onto him themselves", "folk")
real("marundeeswarar_milk", ["Marundeeswarar Temple"],
     ["Marundeeswarar Temple Thiruvanmiyur", "Thiruvanmiyur temple", "Chennai temple tank", "Shiva lingam milk abhishekam"],
     "why the Shiva of Chennai's Thiruvanmiyur is bathed only in pure cow's milk: the holy cow Kamadhenu is said to have poured her "
     "milk on him here. No claim that he cures anything")
real("kolli_hills_fish", ["Kolli Hills#fish", "Kolli Hills"],
     ["Kolli Hills", "Kolli Hills Arapaleeswarar temple", "Agaya Gangai waterfalls", "fish feeding temple river"],
     "why nobody catches the fish in the river by the Shiva temple on Kolli Hills: legend says fish that were already being cooked "
     "came back to life, so devotees feed them instead", "animal")
real("hasanamba_once", ["Hasanamba Temple"],
     ["Hasanamba Temple Hassan", "Hassan Karnataka temple", "ghee lamp temple"],
     "which temple opens once a year: at Hasanamba in Karnataka the goddess is left with a lamp, flowers and rice until the next "
     "Deepavali, and devotees believe the lamp is still burning when the door opens")
real("ettumanoor_elephants", ["Ettumanoor Mahadevar Temple#Ezhara"],
     ["Ettumanoor Mahadeva temple", "Ezhara Ponnana", "Kerala temple festival elephant"],
     "what 'seven and a half elephants' means at Ettumanoor in Kerala: seven golden elephants two feet high and one half that size, "
     "kept in the vault and shown once a year")
real("padmanabha_three_doors", ["Padmanabhaswamy Temple#three doors"],
     ["Padmanabhaswamy temple Thiruvananthapuram", "Padmanabhaswamy temple gopuram", "Vishnu reclining Ananta painting"],
     "why you see the god of Thiruvananthapuram through three separate doors: his face side, his middle and his feet each have a door "
     "of their own")
real("mannarasala_snakes", ["Mannarasala Temple"],
     ["Mannarasala temple", "Mannarasala Nagaraja temple snake idols", "naga stones Kerala"],
     "where 100,000 stone snakes stand among the trees: Mannarasala in Kerala, because couples who are blessed with a child come "
     "back with a new snake image")
real("kottiyoor_across_river", ["Kottiyoor Temple"],
     ["Kottiyoor temple", "Kottiyoor Vysakha Mahotsavam", "Kerala forest river temple"],
     "why a temple in Kerala shuts for 27 days while its twin across the river opens: at Kottiyoor the other one is only a temporary "
     "hut in the forest, used for that festival alone")
real("srikalahasti_eclipse", ["Srikalahasteeswara temple#remains open during"],
     ["Srikalahasti temple", "Srikalahasti temple gopuram", "solar eclipse India", "Rahu Ketu sculpture"],
     "which temple stays open when every other one closes for an eclipse: Srikalahasti, where people pray about Rahu and Ketu, the "
     "two said to cause eclipses")
real("tulabhara_scales", ["Tulabhara"],
     ["Tulabharam Guruvayur", "Tulabhara", "temple weighing scale Kerala", "Krishna tulabhara painting"],
     "why people sit on a giant weighing scale in a temple: they give the god their own weight in something, as Rajaraja Chola did in "
     "a Tamil temple about a thousand years ago", "folk")
real("sivalaya_ottam_12", ["Sivalaya Ottam"],
     ["Sivalaya Ottam", "Thirparappu Mahadeva temple", "Kanyakumari district temple", "saffron pilgrims running India"],
     "why thousands run from temple to temple on Shivaratri in Kanyakumari district: twelve Shiva temples in one day, a palm-leaf fan "
     "in hand, chanting Vishnu's names, Govinda, Gopala, all the way", "folk")
real("sorimuthu_new_moon", ["Sorimuthu Ayyanar Temple"],
     ["Sorimuthu Aiyyanar Temple", "Karaiyar Dam", "Papanasam Tirunelveli forest", "Aiyanar statue"],
     "why two lakh people camp in a jungle on the new-moon day of Thai: they come to the Sorimuthu Ayyanar temple in the forest "
     "above Papanasam, some pitching their tents a month early", "folk")

# What make.pick may use for Tamil on an ordinary day, best guess of the strongest first (own famous temples and everyday
# customs, then the neighbours' temples Tamil families travel to). Festival-day stories keep their day.
# Reordered 2027-01-01: our hits (Samayapuram 39k in 16 h, the 18 steps 57k) are the gods everyone worships plus the "why" of a
# custom people see; saints, epic characters and little-known temples lost. This month's searches say the same (middle views:
# Tiruvannamalai 22k, Srirangam 13k; a 461-subscriber channel got 53k with "365 steps of Tiruttani, why").
REAL = [k for k in """
    samayapuram_no_bath vekkali_no_roof masani_chilli_justice punnainallur_oil bannari_drum_ban tiruttani_365 tirupati_hair srirangam_never_out rameswaram_22_wells
    meenakshi_first kanchi_gate_of_death temple_bell_why tirupati_laddu_1715 navagraha_look_away srirangam_faces_south
    swamimalai_teacher alagar_karuppu_door chennimalai_bulls five_element_temples srirangam_tower_400
    kumkum_from_turmeric akhilandeshwari_earrings vadapalani_hut vaitheeswaran_doctor ucchi_pillaiyar_why_hill
    kanchi_two_lizards toe_ring_silver thayumanavar_mother kal_garuda_weight pillaiyar_suzhi tirunageswaram_blue_milk
    full_circle_shiva madapuram_cut_coin oppiliappan_salt tiruvarur_feet nithya_kalyanam butterball_seven_elephants
    nagercoil_thatched suchindram_musical_pillars sathuragiri_siddhars koothanur_saraswathi sarangapani_two_doors
    tiruvottiyur_armour thirukalukundram_birds rudraksha_blue_fruit nageswaran_sun_rays thirukoshtiyur_secret
    ayiram_kali_five_years tiruvarur_chariot simhachalam_chandanam thirucherai_five nellaiappar_96_notes
    attukal_pongala shaligram_sea_stone nammalvar_nine_garudas mannargudi_butter ramaswamy_three_rounds
    venkateswara_loan tiruchengode_snake padmanabha_three_doors yathothkari_left valampuri_conch hasanamba_once
    marundeeswarar_milk lepakshi thondaradippodi_wakeup kolli_hills_fish ettumanoor_elephants darasuram_singing_steps
    srikalahasti_eclipse mannarasala_snakes araiyar_sevai tulabhara_scales kottiyoor_across_river yaganti
    tr_chembai_guruvayur manu_needhi_cholan padmanabhaswamy tr_kanakana_kindi vontimitta mahanandi kotappakonda
    murudeshwar annavaram ahobilam bengaluru_karaga hampi tr_tulasi_kalyanam ramappa belur_temple thousand_pillar
    srisailam_karthika guruvayurappan halebidu somanathapura vedaranyam_door sivalaya_ottam_12 sorimuthu_new_moon""".split()]
# Real places with hardly any usable photo (counted 2026-12-31 in their articles and Commons categories: 6 or fewer; for
# kal_garuda_weight the safety check turned down the procession photo). They would be drawn, and photos had a middle of 1,128
# views against 96 drawn, so make.pick tells them last. Their finished scripts cover a day Gemini is down.
PHOTO_POOR = {"kal_garuda_weight", "pillaiyar_suzhi", "sivalaya_ottam_12", "koothanur_saraswathi", "ayiram_kali_five_years",
              "mannarasala_snakes", "madapuram_cut_coin"}
REAL = [k for k in REAL if k not in PHOTO_POOR] + [k for k in REAL if k in PHOTO_POOR]

# ── Wait, That's Real?: famous places and relics first (owner 2026-12-31: "not gaining any followers ... we need to sort these
# things out") ──────────────────────────────────────────────────────────────────────────────────────────────────────────────
# Its followers came from these: 22 Shorts on famous places and ancient relics brought 34 of its 63 subscribers, 1.74 per 1,000
# views (Hashima 5, Chichen Itza 4, Stonehenge 4, Hoover Dam 3, the burning crater 3), against 0.6 for the 59 others. From
# mid-November to 12-30 it told ONE, and new subscribers fell from 1.57 per 1,000 views to none. An unknown person has few
# photos, so those Shorts filled up with a stock cat, a random street and a cartoon caveman; a famous place has hundreds.
# Every fact below was read in the article on 12-31; "#phrase" is where it sits, so the writer and the checker both see it.
add2("niagara_turned_off", "en", "wonder", ["Niagara Falls#In June 1969"], ["American Falls 1969 dewatered", "American Falls Niagara"],
     "in 1969 engineers dammed the river and switched off the American side of Niagara Falls for months")
add2("lake_drained_into_mine", "en", "wonder", ["Lake Peigneur"], ["Lake Peigneur", "Jefferson Island Louisiana", "salt mine interior"],
     "an oil rig drilled into a salt mine under a Louisiana lake, and the whole lake drained down the hole, barges and all; the canal ran backward to refill it")
add2("boeing_fake_town", "en", "wonder", ["Boeing Plant 2", "Boeing B-17 Flying Fortress"], ["Boeing Plant 2 camouflage", "Boeing Plant 2 roof", "Boeing Plant 2 B-17 assembly"],
     "in World War II the US Army built a fake town of plywood houses and streets on the roof of a bomber factory to hide it from the air")
add2("easter_island_bodies", "en", "wonder", ["Moai", "Rano Raraku"], ["Moai Rano Raraku", "Ahu Tongariki", "Moai excavated body"],
     "the famous Easter Island heads have whole bodies, buried up to the shoulders, with carvings the soil protected")
add2("house_wall_hidden_city", "en", "wonder", ["Derinkuyu underground city"], ["Derinkuyu underground city", "Derinkuyu tunnel", "Cappadocia"],
     "in 1963 someone renovating a house in Turkey knocked through a wall and found an underground city that could hold 20,000 people")
add2("titanic_secret_mission", "en", "wonder", ["Wreck of the Titanic#In 1984 the Navy sent Ballard", "Titanic"], ["Titanic wreck bow", "RMS Titanic 1912", "USS Scorpion submarine", "Robert Ballard"],
     "the man who found the Titanic was really there for the US Navy, mapping two sunken nuclear submarines, and had twelve days left over to look for the ship")
add2("nessie_toy_submarine", "en", "folk", ["Loch Ness Monster#Spurling", "Loch Ness"], ["Loch Ness", "Urquhart Castle Loch Ness", "Loch Ness Monster model"],
     "the most famous photo of the Loch Ness Monster was a toy submarine, made to get revenge on a newspaper")
add2("sailing_stones", "en", "wonder", ["Sailing stones"], ["Racetrack Playa sailing stone", "Racetrack Playa Death Valley"],
     "rocks in Death Valley slide across the desert floor by themselves and leave long tracks; the answer was only filmed in the winter of 2013")
add2("sphinx_nose", "en", "wonder", ["Great Sphinx of Giza#Examination of the Sphinx's face"], ["Great Sphinx of Giza face", "Great Sphinx of Giza", "Sphinx Giza 1850s photograph"],
     "Napoleon's cannons did not break the Sphinx's nose: chisel marks show someone pried it off, and drawings printed in 1755, long before his army came, already show it gone")
add2("white_house_gutted", "en", "wonder", ["White House Reconstruction"], ["White House reconstruction 1950", "White House interior 1950 steel", "Harry Truman White House balcony"],
     "a piano leg went through the White House floor in 1948, and engineers found the building was about to collapse, so its whole inside was torn out")
add2("empire_state_airships", "en", "engineering", ["Empire State Building#The spire of the Empire State Building was originally"], ["Empire State Building spire", "Empire State Building 1931", "airship over New York"],
     "the spire of the Empire State Building was meant to be a docking mast where airship passengers would step off above the street")
add2("berlin_wall_wrong_answer", "en", "history", ["Günter Schabowski#Accordingly, he read the note", "Berlin Wall"], ["Fall of the Berlin Wall 1989", "Berlin Wall Brandenburg Gate 1989", "Günter Schabowski press conference"],
     "the Berlin Wall opened that night because an official at a live press conference had not been told when the new rule began, and guessed 'immediately'")
add2("washington_monument_two_colors", "en", "engineering", ["Washington Monument#Construction continued until 1854"], ["Washington Monument", "Washington Monument unfinished 1860", "Washington Monument marble color"],
     "the Washington Monument changes colour partway up because it stood as an unfinished stump for more than twenty years")
add2("hollywood_sign_ad", "en", "wonder", ["Hollywood Sign"], ["Hollywoodland sign", "Hollywood Sign", "Hollywood Sign 1978"],
     "the Hollywood Sign was an advert for houses that read HOLLYWOODLAND and was meant to stand for a year and a half")
add2("log_floating_upright", "en", "wonder", ["Old Man of the Lake", "Crater Lake"], ["Old Man of the Lake Crater Lake", "Crater Lake Oregon", "Wizard Island Crater Lake"],
     "a 30-foot tree trunk has floated standing straight up in Oregon's Crater Lake since at least 1896")
add2("taj_mahal_disguised", "en", "wonder", ["Taj Mahal#In 1942, the government erected scaffolding"], ["Taj Mahal", "Taj Mahal scaffolding 1942", "Taj Mahal dome"],
     "in 1942 the Taj Mahal was hidden under scaffolding to fool enemy bombers, and it was done again in 1965 and 1971")
add2("golden_gate_flattened", "en", "wonder", ["Golden Gate Bridge#As part of the fiftieth anniversary"], ["Golden Gate Bridge", "Golden Gate Bridge 1987 anniversary", "Golden Gate Bridge crowd"],
     "on its 50th birthday about 300,000 people crowded onto the Golden Gate Bridge at once and its curved middle went flat")
add2("abu_simbel_moved", "en", "engineering", ["Abu Simbel"], ["Abu Simbel temple", "Abu Simbel relocation 1967", "Abu Simbel colossi"],
     "a 3,000-year-old Egyptian temple with giant statues was moved whole to higher ground in the 1960s so a new lake would not drown it")
add2("liberty_bell_hidden", "en", "history", ["Liberty Bell#On September 11, 1777"], ["Liberty Bell", "Zion Reformed Church Allentown", "Independence Hall Philadelphia"],
     "in 1777 the Liberty Bell was rushed out of Philadelphia in a guarded wagon train and hidden under a church floor for nine months")
add2("devils_tower_stranded", "en", "wonder", ["Devils Tower#In 1941, George Hopkins"], ["Devils Tower Wyoming", "Devils Tower summit", "Devils Tower climbers"],
     "in 1941 a man parachuted onto the top of Devils Tower on a bet, his rope was no use, and he was stuck up there for six days")
add2("parthenon_gunpowder", "en", "wonder", ["Parthenon#The Ottomans fortified the Acropolis"], ["Parthenon", "Parthenon 1687 explosion engraving", "Acropolis of Athens"],
     "the Parthenon is a ruin because it was being used to store gunpowder in 1687 when a mortar round hit it")
add2("fly_geyser_accident", "en", "wonder", ["Fly Geyser"], ["Fly Geyser Nevada", "Fly Geyser"],
     "Nevada's rainbow-coloured geyser is not natural: a company drilled a well there in 1964 and the seal failed")
add2("bulb_burning_since_1901", "en", "wonder", ["Centennial Light"], ["Centennial Light Livermore", "Livermore fire station light bulb"],
     "a light bulb in a California fire station has been burning since 1901 and has only been off a few brief times")
add2("great_pyramid_was_white", "en", "wonder", ["Great Pyramid of Giza"], ["Great Pyramid of Giza", "Great Pyramid casing stones", "Giza pyramids"],
     "the Great Pyramid was once smooth and white and about 26 feet taller, and nothing people built was taller for more than 3,700 years")
add2("meteora_nets", "en", "wonder", ["Meteora#Access to the monasteries was originally"], ["Meteora monastery", "Meteora Greece net winch", "Holy Trinity Monastery Meteora"],
     "monks lived on top of rock towers in Greece and were hauled up in nets, and the story goes the ropes were changed only when the Lord let them break")
add2("salt_mine_chapels", "en", "wonder", ["Wieliczka Salt Mine"], ["Wieliczka Salt Mine chapel", "St. Kinga's Chapel Wieliczka", "Wieliczka salt sculpture"],
     "deep in a Polish salt mine the miners carved whole chapels, statues and all, out of the salt")
add2("tower_of_london_polar_bear", "en", "wonder", ["Tower of London#In 1252, the sheriffs"], ["Tower of London", "Tower of London menagerie", "Matthew Paris elephant"],
     "the Tower of London once kept a polar bear that went fishing in the Thames, and later visitors could pay with a cat or dog for the lions")
add2("panama_canal_swimmer", "en", "wonder", ["Panama Canal#The lowest toll ever paid", "Richard Halliburton"], ["Panama Canal locks", "Richard Halliburton", "Panama Canal 1928"],
     "a man swam the whole Panama Canal in 1928 and had to pay the toll like a ship: 36 cents")
add2("blood_falls", "en", "wonder", ["Blood Falls"], ["Blood Falls Antarctica", "Taylor Glacier Blood Falls"],
     "a glacier in Antarctica pours out what looks like blood; it is ancient salt water full of iron")
add2("salt_flat_mirror", "en", "wonder", ["Salar de Uyuni"], ["Salar de Uyuni reflection", "Salar de Uyuni"],
     "after rain the world's biggest salt flat turns into a mirror 80 miles across, so flat that satellites are checked against it")
add2("hanging_temple", "en", "wonder", ["Hanging Temple"], ["Hanging Temple Hengshan", "Xuankong Temple"],
     "a temple in China has clung to a cliff face 246 feet up for more than 1,500 years, on beams pushed into holes in the rock")
add2("trevi_fountain_coins", "en", "wonder", ["Trevi Fountain"], ["Trevi Fountain", "Trevi Fountain coins"],
     "tourists throw about 3,000 euros a day into the Trevi Fountain, and it goes to charity")
add2("leshan_giant_buddha", "en", "wonder", ["Leshan Giant Buddha"], ["Leshan Giant Buddha", "Leshan Giant Buddha feet"],
     "a monk had a 233-foot Buddha carved into a cliff to calm a dangerous river, and it took about ninety years")
add2("brooklyn_bridge_elephants", "en", "history", ["Brooklyn Bridge#Barnum's most famous attractions"], ["Brooklyn Bridge", "Brooklyn Bridge 1883", "Jumbo elephant Barnum"],
     "people were afraid the new Brooklyn Bridge would fall, so P. T. Barnum marched 21 elephants across it")

# The order make.pick tells them in (both daily slots; dated anniversaries in festivals.py still take their own day). The
# strongest and best photographed first, and no two alike in a row. All counted on 12-31: 14 or more photos in the place's own
# Commons category. lake_drained_into_mine (2) and bulb_burning_since_1901 (6) have too few, so they are not in it.
# boeing_fake_town is last: no free photo of the rooftop town exists, and its test Short talked about it over bombers.
PLACES = """
    niagara_turned_off alcatraz_escape easter_island_bodies house_wall_hidden_city sphinx_nose
    hollywood_sign_ad colosseum_flood white_house_gutted sailing_stones pisa_tower titanic_secret_mission
    kowloon_city empire_state_airships devils_tower_stranded taj_mahal_disguised winchester_house golden_gate_flattened
    abu_simbel_moved berlin_wall_wrong_answer log_floating_upright neuschwanstein washington_monument_two_colors sedlec_ossuary
    nessie_toy_submarine great_pyramid_was_white crazy_horse_memorial fly_geyser_accident tower_of_london_polar_bear
    bridge_insurance_never_sent dead_sea_scrolls meteora_nets the_greenbrier parthenon_gunpowder coral_castle liberty_bell_hidden
    seed_vault salt_mine_chapels mona_lisa_theft buzludzha_monument xin_zhui sagrada_familia blood_falls
    chicago_river hanging_temple tower_bridge_bus whittier_alaska panama_canal_swimmer bunkers_in_albania brooklyn_bridge_elephants
    ferdinand_cheval vinicunca trevi_fountain_coins kola_borehole salt_flat_mirror baarle_nassau leshan_giant_buddha tower_ravens
    spite_house gare_montparnasse rai_stones cuyahoga_river boeing_fake_town""".split()

for _s in S:
    _s["real"] = _s["key"] in REAL or bool(_s.get("real"))
    _s["place"] = _s["key"] in PLACES or bool(_s.get("place"))
# The photos a story cannot be told without, looked at by eye (media.hand_picked). The search left out the dry falls on 12-31.
MUST_SHOW = {
    "niagara_turned_off": [
        "1969 Drained American Falls of Niagara River During Preservation Work (PICT0302).jpg",
        "Dewatered American Falls (1969) (Niagara Falls, northwest of Buffalo, New York State, USA) (19936707609).jpg",
        "American Falls, November 2009 - panoramio.jpg"],
    "alcatraz_escape": [
        "Dummy head made by Frank Morris to facilitate his escape from Alcatraz in 1962.jpg",
        "Escape Alcatraz Cell.jpg", "Alcatraz cell vent.JPG", "Escape Passage.jpg", "Alcatraz Island (6870486514).jpg",
        "Alcatraz, Wikiexp 62.jpg"],
    "easter_island_bodies": [                            # the 1914 dig itself, bodies and back carvings included
        "Ahu Tongariki.jpg", "Rano Raraku Moai body.jpg", "Unfertiger Moai.jpg",
        "View of the back of a moai, excavated, standing upright in the ground, with design markings; Rano Raraku, Oc,G.T.1479"
        ", Mana Expedition to Easter Island, British Museum.jpg",
        "Close up view of the back of a moai excavated but still standing upright in the ground; a man is standing in the "
        "excavated gap beside the scultpure for scale; Rano Raraku, Oc,G.T.1476, Mana Expedition to Easter Island, British Museum.jpg",
        "View of a moai being excavated by five Polynesian and South American men, Rano Raraku, Oc,G.T.1645, Mana Expedition to "
        "Easter Island, British Museum.jpg"],
}
for _s in S:
    if _s["key"] in MUST_SHOW:
        _s["photos"] = MUST_SHOW[_s["key"]]
_missing = set(REAL) - {s["key"] for s in S}
assert not _missing, f"bank.REAL names stories that do not exist: {_missing}"
_missing = set(PLACES) - {s["key"] for s in S if s["lang"] == "en"}
assert not _missing, f"bank.PLACES names stories that do not exist: {_missing}"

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
    "halahala": ["samudra_manthan", "neelakantha_throat"],     # 2026-12-23
    "valluvar_statue": ["thiruvalluvar", "thiruvalluvar_statue_tsunami"],
    "sivaganga": ["velu_nachiyar", "kuyili_ghee"],
    # 2026-12-31, the real-temple stories: the same wonder or the same temple twice in a fortnight reads as a repeat
    "music_stone": ["suchindram_musical_pillars", "nellaiappar_96_notes", "darasuram_singing_steps"],
    "mariamman_sand": ["samayapuram_no_bath", "punnainallur_oil"],
    "srirangam": ["srirangam_never_out", "srirangam_tower_400", "srirangam_faces_south"],
    "vishnu_left_kanchi": ["yathothkari_left", "tirumalisai_bed"],
    "tiruvarur": ["tiruvarur_feet", "tiruvarur_chariot", "manu_needhi_cholan"],
    "rockfort": ["thayumanavar_mother", "ucchi_pillaiyar_why_hill"],
    "tirupati": ["tirupati_laddu_1715", "tirupati_hair", "venkateswara_loan", "tr_hathiram_dice"],
    "padmanabha": ["padmanabhaswamy", "padmanabha_three_doors"],
}
FAMILY_DAYS = 14

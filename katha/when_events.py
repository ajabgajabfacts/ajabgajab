"""The festival dates and times katha/when.py may show (Tamil channel). Collected and checked 2027-01-01.

Rules (owner approved on this condition, 2027-01-01): every date and time here is printed by at least two different sites, the
sites agree to within 5 minutes, and every tithi or star time also comes out of our own sky.py to within 6 minutes.
when.check() enforces all three before anything is drawn, and the picture and the voice are both made from these values.

Left out on purpose: the second ekadasi of Thai (18 or 19 January) and Masi Magam (20 or 21 February), because the sites differ;
a clock time for Makara Jyothi, because none is announced. Tamil Nadu has
two almanacs: the times are Thirukanitha, the Vakya almanac can differ by hours, and the card says so.
"""
PAGES = {
    "yt_fast1": "https://www.youtube.com/shorts/h5W2kJwJXHg", "yt_fast2": "https://www.youtube.com/shorts/E137tTkIm7w",
    "deva": "https://deva.bloomsynth.com/blog/thaipusam/", "guide": "https://templedarshanguide.com/thaipusam-2027-date/",
    "namma_poosam": "https://nammacalendar.com/en/festival/thaipusam/",
    "giri_guide": "https://tiruvannamalaiguide.com/girivalam-january-2027/", "giri_life": "https://arunachala.life/en/girivalam-dates/january-2027",
    "giri_shiva": "https://www.arunachalashiva.com/pournami-calendar.html",
    "amav_drik": "https://www.drikpanchang.com/tamil/amavasai/thai/thai-amavasai-date-time.html?year=2027&geoname-id=1264527",
    "amav_dharma": "https://dharmayana.in/festivals/thai-amavasya",
    "amav_temples": "https://templesinindiainfo.com/2027-thai-amavasai-pooja-dates-and-puja-timings/",
    "tv9": "https://www.tv9tamilnews.com/religion/best-time-to-prepare-pongal-on-thai-pongal-2027-130923.html",
    "deva_pongal": "https://deva.bloomsynth.com/blog/thai-pongal/", "trikala": "https://trikalavision.com/vazhthu/pongal/",
    "aanmeegam": "https://aanmeegam.co.in/events/karthigai/",
    "deva_hanuman": "https://deva.bloomsynth.com/blog/hanumath-jayanthi/", "bhakti": "https://www.bhaktibharat.com/en/festival/hanuman-jayanti-tamil",
    "makara": "https://templetimingsnow.com/sabarimala-makaravilakku-2027/", "makara2": "https://sassbharath.org/pages/makaravilakku-festival",
    "prok_jan": "https://www.prokerala.com/general/calendar/tamilcalendar.php?year=2027&mon=january&sb=1",
    "prok_feb": "https://www.prokerala.com/general/calendar/tamilcalendar.php?year=2027&mon=february&sb=1",
    "namma_jan": "https://nammacalendar.com/en/tamil-calendar/2027/january/", "namma_feb": "https://nammacalendar.com/en/tamil-calendar/2027/february/",
    "prok_mar": "https://www.prokerala.com/general/calendar/tamilcalendar.php?year=2027&mon=march&sb=1", "namma_mar": "https://nammacalendar.com/en/tamil-calendar/2027/march/",
    "prok_apr": "https://www.prokerala.com/general/calendar/tamilcalendar.php?year=2027&mon=april&sb=1", "namma_apr": "https://nammacalendar.com/en/tamil-calendar/2027/april/",
    "prok_may": "https://www.prokerala.com/general/calendar/tamilcalendar.php?year=2027&mon=may&sb=1", "namma_may": "https://nammacalendar.com/en/tamil-calendar/2027/may/",
    "prok_aug": "https://www.prokerala.com/general/calendar/tamilcalendar.php?year=2027&mon=august&sb=1", "namma_aug": "https://nammacalendar.com/en/tamil-calendar/2027/august/",
    "prok_sep": "https://www.prokerala.com/general/calendar/tamilcalendar.php?year=2027&mon=september&sb=1", "namma_sep": "https://nammacalendar.com/en/tamil-calendar/2027/september/",
    "prok_oct": "https://www.prokerala.com/general/calendar/tamilcalendar.php?year=2027&mon=october&sb=1", "namma_oct": "https://nammacalendar.com/en/tamil-calendar/2027/october/",
    "prok_nov": "https://www.prokerala.com/general/calendar/tamilcalendar.php?year=2027&mon=november&sb=1", "namma_nov": "https://nammacalendar.com/en/tamil-calendar/2027/november/",
    "prok_dec": "https://www.prokerala.com/general/calendar/tamilcalendar.php?year=2027&mon=december&sb=1", "namma_dec": "https://nammacalendar.com/en/tamil-calendar/2027/december/",
    "livech": "https://www.livechennai.com/hindu_festival_2027.asp",
    "tn_list": "https://www.dtnext.in/news/tamilnadu/tamil-nadu-announces-2027-public-holidays-7-long-weekend-opportunities-on-the-calendar",
}


def F(show, sky=None, **printed):
    """show = what the card says. printed = page name -> what that page prints ("" = the same)."""
    return dict(show=show, sky=sky, printed={k: v or show for k, v in printed.items()})


J, B = "2027-01-", "2027-02-"
JAN = dict(prok_jan="", namma_jan="")
FEB = dict(prok_feb="", namma_feb="")
THAIPUSAM = F(J + "22", deva="", guide="", namma_poosam="")
EKADASI, PRADOSHAM, HANUMAN = F(J + "03", **JAN), F(J + "05", **JAN), F(J + "07", deva_hanuman="", bhakti="", namma_jan="")
BHOGI, PONGAL, MATTU, KAANUM = F(J + "14", **JAN), F(J + "15", tv9="", deva_pongal="", **JAN), F(J + "16", **JAN), F(J + "17", **JAN)
KRITHIGAI, PRADOSHAM2 = F(J + "18", aanmeegam="", **JAN), F(J + "20", **JAN)
EKADASI3, PRADOSHAM3, AMAVASAI = F(B + "02", **FEB), F(B + "03", **FEB), F(B + "06", amav_drik="", amav_dharma="", **FEB)
MAKARA = F(J + "14", makara="", makara2="", **JAN)
POOSAM_ON = F(J + "22T10:24", ("star", 7), deva="", guide="", prok_jan=J + "22T10:25")
POOSAM_OFF = F(J + "23T07:31", ("star", 8), deva="", guide="", prok_jan="")

# The year's twelve big festivals, collected 2027-01-01: two almanacs and a Chennai calendar print every date, the Tamil Nadu holiday
# list prints the six that are holidays, and "on" makes our own sky.py agree: at that hour of that day the star (0 = Aswini), tithi
# (14 = pournami, 29 = amavasai) or Sun's sign (0 = Mesha) must be the one that makes the day.
# Kerala's calendar has Panguni Uthiram a day earlier; Tamil Nadu's is the 22nd, when the star is up from sunrise to evening.
def Y(date, m, *on, tn=False):
    return F("2027-" + date, ("on", on), **{f"prok_{m}": "", f"namma_{m}": "", "livech": ""}, **({"tn_list": ""} if tn else {}))


YEAR = dict(
    pongal=Y("01-15", "jan", ("sun", 9, "07:00"), tn=True), poosam=Y("01-22", "jan", ("star", 7, "18:00"), ("sun", 9, "18:00"), tn=True),
    shivaratri=Y("03-06", "mar", ("tithi", 28, "23:59")), uthiram=Y("03-22", "mar", ("star", 11, "06:30"), ("star", 11, "18:00"), ("sun", 11, "12:00")),
    puthandu=Y("04-14", "apr", ("sun", 0, "18:00"), ("sun", 11, "06:00"), tn=True), visakam=Y("05-20", "may", ("star", 15, "12:00"), ("sun", 1, "12:00")),
    perukku=Y("08-03", "aug", ("sun", 3, "12:00")), vinayagar=Y("09-04", "sep", ("tithi", 3, "12:00"), ("sun", 4, "12:00"), tn=True),
    ayudha=Y("10-08", "oct", ("tithi", 8, "12:00"), ("tithi", 8, "18:00"), tn=True), deepavali=Y("10-28", "oct", ("tithi", 28, "05:30"), ("sun", 6, "05:30"), tn=True),
    soora=Y("11-04", "nov", ("tithi", 5, "17:30"), ("sun", 6, "17:30")), deepam=Y("12-11", "dec", ("star", 2, "18:15"), ("sun", 7, "18:15")))

# picture name -> (file, how far down the face or subject sits: 0 top, 1 bottom)
PICS = {
    "murugan": ("chant_photos/murugan_0.jpg", .36), "murugan2": ("chant_photos/murugan_1.jpg", .40), "kavadi": ("chant_photos/murugan_6.jpg", .50),
    "palani": ("chant_photos/murugan_3.jpg", .50), "tiruchendur": ("chant_photos/murugan_5.jpg", .56), "ayyappan": ("chant_photos/ayyappan_0.jpg", .32),
    "steps": ("chant_photos/ayyappan_1.jpg", .58), "nataraja": ("chant_photos/shiva_0.jpg", .36), "annamalai": ("chant_photos/shiva_2.jpg", .45),
    "chariot": ("chant_photos/shiva_3.jpg", .46), "vishnu": ("when_photos/vishnu.jpg", .22), "anjaneyar": ("when_photos/hanuman_idol.jpg", .20),
    "hanuman": ("when_photos/hanuman_paint.jpg", .34), "pot": ("when_photos/pot_leaf.jpg", .50), "overflow": ("when_photos/pot_over.jpg", .50),
    "stove": ("when_photos/pot_stove.jpg", .58), "bhogi": ("when_photos/bhogi.jpg", .56),
    "kolam": ("when_photos/pongal_kolam2.jpg", .45), "rames": ("when_photos/rames_night.jpg", .46),
    "sea": ("when_photos/rames_sea.jpg", .50), "gopuram": ("chant_photos/shiva_5.jpg", .40), "deepam": ("chant_photos/shiva_6.jpg", .45),
}
M, P, SH = ["முருகன்", "தைப்பூசம் 2027", "thaipusam 2027", "Murugan", "பழனி"], ["பொங்கல் 2027", "pongal 2027", "தைப்பொங்கல்", "Thai Pongal"], ["சிவன்", "திருவண்ணாமலை"]

# One event = one Short. post = the day it goes up (India), last = the last day it still makes sense.
# rows: (label on the card, fact or (from, to), picture, what the voice calls it). "list" cards show every row; "date" cards flip a
# calendar leaf to `leaf` and then show the rows' times.
EVENTS = [
    dict(key="thaipusam_fast", post=J + "01", last=J + "02", card="list", name="தைப்பூச விரதம்", ask="எப்போது தொடங்க வேண்டும்?",
         say="தைப்பூச விரதம், எப்போது தொடங்க வேண்டும்?", pic="murugan",
         rows=[("21 நாள் விரதம்", F(J + "02", deva="", namma_poosam=""), "kavadi", "இருபத்தோரு நாள் விரதம்"),
               ("11 நாள் விரதம்", F(J + "12", namma_poosam="", yt_fast1="", yt_fast2=""), "palani", "பதினோரு நாள்"),
               ("6 நாள் விரதம்", F(J + "17", yt_fast1="", yt_fast2=""), "tiruchendur", "ஆறு நாள்"),
               ("தைப்பூசம்", THAIPUSAM, "murugan2", "தைப்பூசம்")],
         note="தைப்பூச நாளையும் சேர்த்து எண்ணியது", months=True,
         title="தைப்பூச விரதம் 2027 எப்போது தொடங்க வேண்டும்? 🦚 21, 11, 6 நாள் #murugan", tags=M + ["தைப்பூச விரதம்", "21 நாள் விரதம்"]),
    dict(key="january_days", post=J + "02", last=J + "04", card="list", name="ஜனவரி 2027", ask="முக்கிய விரத நாட்கள்",
         say="ஜனவரி மாத முக்கிய விரத நாட்கள்!", pic="murugan2",
         rows=[("ஏகாதசி", EKADASI, "vishnu", "ஏகாதசி"), ("பிரதோஷம்", PRADOSHAM, "nataraja", "பிரதோஷம்"), ("அனுமன் ஜெயந்தி", HANUMAN, "anjaneyar", "அனுமன் ஜெயந்தி"),
               ("மகரஜோதி", MAKARA, "ayyappan", "மகர ஜோதி"), ("தைப்பொங்கல்", PONGAL, "pot", "பொங்கல்"),
               ("தை கிருத்திகை", KRITHIGAI, "tiruchendur", "கிருத்திகை"), ("தைப்பூசம்", THAIPUSAM, "murugan", "தைப்பூசம்")],
         title="ஜனவரி 2027 முக்கிய விரத நாட்கள் 🙏 பிரதோஷம், பொங்கல், தைப்பூசம் எப்போது?", tags=["விரத நாட்கள் 2027", "ஜனவரி 2027", "பிரதோஷம்", "tamil calendar 2027"] + M[:2]),
    dict(key="pongal_days", post=J + "04", last=J + "12", card="list", name="பொங்கல் 2027", ask="எந்த நாள் எந்த பொங்கல்?",
         say="பொங்கல் எப்போது?", pic="pot",
         rows=[("போகி", BHOGI, "bhogi", "போகி"), ("தைப்பொங்கல்", PONGAL, "overflow", "தைப்பொங்கல்"), ("மாட்டுப் பொங்கல்", MATTU, "stove", "மாட்டுப் பொங்கல்"),
               ("காணும் பொங்கல்", KAANUM, "kolam", "காணும் பொங்கல்")],
         title="பொங்கல் 2027 எப்போது? 🌾 போகி, மாட்டுப் பொங்கல், காணும் பொங்கல் தேதிகள் #pongal", tags=P + ["போகி", "மாட்டுப் பொங்கல்", "காணும் பொங்கல்"]),
    dict(key="hanuman_jayanthi", post=J + "06", last=J + "07", card="date", name="அனுமன் ஜெயந்தி", ask="2027 எப்போது?",
         say="அனுமன் ஜெயந்தி எப்போது?", pic="anjaneyar", pic2="hanuman", leaf=HANUMAN, head="மார்கழி அமாவாசை",
         rows=[("தொடக்கம்", F(J + "06T23:14", ("tithi", 29), bhakti=J + "06T23:13", prok_jan="")), ("முடிவு", F(J + "08T01:54", ("tithi", 30), bhakti=J + "08T01:53", prok_jan=""))],
         say2="அமாவாசை திதி, {0} தொடங்குது", times=True,
         title="அனுமன் ஜெயந்தி 2027 எப்போது? 🙏 அமாவாசை திதி நேரம் #hanuman", tags=["அனுமன் ஜெயந்தி", "ஆஞ்சநேயர்", "hanuman jayanthi 2027", "நாமக்கல் ஆஞ்சநேயர்"]),
    dict(key="thaipusam_date", post=J + "08", last=J + "19", card="date", name="தைப்பூசம்", ask="2027 எப்போது?",
         say="தைப்பூசம் எப்போது?", pic="murugan", pic2="kavadi", leaf=THAIPUSAM, head="பூச நட்சத்திரம்",
         rows=[("தொடக்கம்", POOSAM_ON), ("முடிவு", POOSAM_OFF)], say2="பூச நட்சத்திரம், {0} தொடங்குது", times=True,
         title="தைப்பூசம் 2027 எப்போது? 🦚 தேதி, பூச நட்சத்திர நேரம் #thaipusam", tags=M + ["பூச நட்சத்திரம்", "காவடி"]),
    dict(key="thai_month", post=J + "10", last=J + "16", card="list", name="தை மாதம் 2027", ask="முக்கிய விரத நாட்கள்",
         say="தை மாத முக்கிய விரத நாட்கள்!", pic="murugan",
         rows=[("தைப்பொங்கல்", PONGAL, "pot", "பொங்கல்"), ("தை கிருத்திகை", KRITHIGAI, "tiruchendur", "கிருத்திகை"), ("பிரதோஷம்", PRADOSHAM2, "nataraja", "பிரதோஷம்"),
               ("தைப்பூசம்", THAIPUSAM, "murugan2", "தைப்பூசம்"), ("ஏகாதசி", EKADASI3, "vishnu", "ஏகாதசி"), ("பிரதோஷம்", PRADOSHAM3, "chariot", "பிரதோஷம்"),
               ("தை அமாவாசை", AMAVASAI, "rames", "தை அமாவாசை")],
         title="தை மாதம் 2027 முக்கிய விரத நாட்கள் 🙏 கிருத்திகை, தைப்பூசம், தை அமாவாசை", tags=["தை மாதம் 2027", "விரத நாட்கள்", "தை கிருத்திகை", "தை அமாவாசை 2027"] + M[:2]),
    dict(key="makara_jyothi", post=J + "12", last=J + "14", card="date", name="மகரஜோதி", ask="2027 எப்போது?",
         say="சபரிமலை மகர ஜோதி எப்போது?", pic="ayyappan", pic2="steps", leaf=MAKARA, head="சபரிமலை மகரவிளக்கு",
         rows=[("ஜோதி தரிசனம்", "மாலை நேரம்")], say2="சுவாமியே சரணம் ஐயப்பா!", note="சரியான நேரத்தை கோயில் அறிவிக்கும்",
         title="மகரஜோதி 2027 எப்போது? 🔥 சபரிமலை மகரவிளக்கு தேதி #ayyappa", tags=["மகரஜோதி 2027", "சபரிமலை", "makara jyothi 2027", "ஐயப்பன்", "மகரவிளக்கு"]),
    dict(key="pongal_time", post=J + "14", last=J + "15", card="date", name="பொங்கல் வைக்க", ask="நல்ல நேரம் எது?",
         say="பொங்கல் வைக்க நல்ல நேரம் எது?", pic="pot", pic2="overflow", leaf=PONGAL, head="நல்ல நேரம் (சென்னை)",
         rows=[("காலை", (F(J + "15T06:35", ("sunrise", 0), tv9="", deva_pongal=""), F(J + "15T08:01", tv9="", deva_pongal=""))),
               ("அல்லது", (F(J + "15T09:30", tv9="", trikala=""), F(J + "15T10:30", tv9="", trikala="")))],
         say2="{0} முதல் {1} வரை", note="சூரிய உதயம் ஊருக்கு ஊர் சில நிமிடம் மாறும்",
         title="பொங்கல் வைக்க நல்ல நேரம் 2027 🌾 எத்தனை மணிக்கு? #pongal", tags=P + ["பொங்கல் வைக்க நல்ல நேரம்", "pongal vaikka nalla neram 2027"]),
    dict(key="thai_krithigai", post=J + "17", last=J + "18", card="date", name="தை கிருத்திகை", ask="2027 எப்போது?",
         say="தை கிருத்திகை எப்போது?", pic="murugan2", pic2="tiruchendur", leaf=KRITHIGAI, head="கிருத்திகை நட்சத்திரம்",
         rows=[("தொடக்கம்", F(J + "17T22:42", ("star", 2), aanmeegam="", prok_jan="")), ("முடிவு", F(J + "18T21:05", ("star", 3), aanmeegam=J + "18T21:06", prok_jan=""))],
         say2="கிருத்திகை நட்சத்திரம், {1} வரை", times=True,
         title="தை கிருத்திகை 2027 எப்போது? 🦚 நட்சத்திர நேரம் #murugan", tags=["தை கிருத்திகை", "கிருத்திகை விரதம்", "thai krithigai 2027"] + M[:1]),
    dict(key="thai_girivalam", post=J + "20", last=J + "21", card="date", name="தை கிரிவலம்", ask="எப்போது செல்லலாம்?",
         say="தை மாத கிரிவலம் எப்போது?", pic="nataraja", pic2="annamalai", leaf=F(J + "21", giri_guide="", giri_life="", giri_shiva=""), head="பௌர்ணமி திதி",
         rows=[("தொடக்கம்", F(J + "21T21:30", ("tithi", 14), giri_guide="", giri_life=J + "21T21:29", giri_shiva=J + "21T21:31")),
               ("முடிவு", F(J + "22T17:47", ("tithi", 15), giri_guide="", giri_life=J + "22T17:46", giri_shiva=J + "22T17:48"))],
         say2="பௌர்ணமி, {0} தொடங்குது", times=True,
         title="தை பௌர்ணமி கிரிவலம் 2027 எப்போது? 🔱 திருவண்ணாமலை நேரம் #tiruvannamalai", tags=SH + ["கிரிவலம் 2027", "தை பௌர்ணமி", "girivalam january 2027"]),
    dict(key="thaipusam_star", post=J + "21", last=J + "22", card="date", name="தைப்பூசம்", ask="பூச நேரம் எப்போது?",
         say="தைப்பூசம், பூச நட்சத்திரம் எப்போது?", pic="murugan2", pic2="palani", leaf=THAIPUSAM, head="பூச நட்சத்திரம்",
         rows=[("தொடக்கம்", POOSAM_ON), ("முடிவு", POOSAM_OFF)], say2="{0} தொடங்குது", times=True,
         title="தைப்பூசம் 2027 பூச நட்சத்திர நேரம் எப்போது? 🦚 வெற்றிவேல் #thaipusam", tags=M + ["பூச நட்சத்திரம்"]),
    dict(key="thai_amavasai", post=B + "05", last=B + "06", card="date", name="தை அமாவாசை", ask="2027 எப்போது?",
         say="தை அமாவாசை எப்போது?", pic="rames", pic2="sea", leaf=AMAVASAI, head="அமாவாசை திதி",
         rows=[("தொடக்கம்", F(B + "05T19:05", ("tithi", 29), amav_drik="", amav_dharma="", amav_temples=B + "05T19:04")),
               ("முடிவு", F(B + "06T21:25", ("tithi", 30), amav_drik="", amav_dharma=B + "06T21:26", amav_temples=""))],
         say2="அமாவாசை திதி, {0} தொடங்குது", times=True,
         title="தை அமாவாசை 2027 எப்போது? 🙏 திதி நேரம் #amavasai", tags=["தை அமாவாசை 2027", "ராமேஸ்வரம்", "thai amavasai 2027", "தர்ப்பணம்"]),
    # The whole year on one card (owner's yes 2027-01-01, posts once). Last in the list, so a dated card always goes first on its own day.
    # quick = the voice says two lines and the rows light up by themselves: of 2027 lists on other Tamil channels the 6-9 s ones did best.
    dict(key="year_2027", post=J + "01", last=J + "10", card="list", quick=True, ph=640, name="2027 பண்டிகைகள்", ask="எந்த நாள்? எந்த கிழமை?",
         say="இரண்டாயிரத்து இருபத்தேழு, முக்கிய பண்டிகை நாட்கள்!", say2="சேமித்து வைங்க, குடும்பத்துக்கு அனுப்புங்க!", pic="murugan",
         rows=[("தைப்பொங்கல்", YEAR["pongal"], "overflow"), ("தைப்பூசம்", YEAR["poosam"], "kavadi"), ("மகா சிவராத்திரி", YEAR["shivaratri"], "nataraja"),
               ("பங்குனி உத்திரம்", YEAR["uthiram"], "palani"), ("தமிழ் புத்தாண்டு", YEAR["puthandu"], "kolam"), ("வைகாசி விசாகம்", YEAR["visakam"], "tiruchendur"),
               ("ஆடிப்பெருக்கு", YEAR["perukku"], None), ("விநாயகர் சதுர்த்தி", YEAR["vinayagar"], "gopuram"), ("ஆயுத பூஜை", YEAR["ayudha"], None),
               ("தீபாவளி", YEAR["deepavali"], None), ("சூரசம்ஹாரம்", YEAR["soora"], "murugan2"), ("கார்த்திகை தீபம்", YEAR["deepam"], "deepam")],
         note="சில கோயில்களில் தேதி மாறலாம்",
         title="2027 முக்கிய பண்டிகை நாட்கள் 🙏 தைப்பூசம், தீபாவளி, கார்த்திகை தீபம் எப்போது?",
         tags=["2027 பண்டிகை நாட்கள்", "tamil festival calendar 2027", "தீபாவளி 2027", "பொங்கல் 2027", "தைப்பூசம் 2027", "கார்த்திகை தீபம் 2027", "tamil calendar 2027"]),
]

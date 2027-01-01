"""Tithi, star (nakshatra), sankranti and sunrise, worked out from the Sun and the Moon. Stdlib only.

Why (2026-27, katha/when.py): a wrong festival time is worse than none, so every tithi or star time a Short shows must
also come out of this, within a few minutes, besides being printed by two sources. Meeus' series for the Moon's and Sun's
longitude; checked 2027-01-01 against published times: Thaipusam's star 10:25 (published 10:24), January's full moon
17:47 (17:46-17:48), Thai Amavasai 19:06-21:26 (19:05-21:25).

This is the Thirukanitha (observed-sky) reckoning. The Vakya almanac many temples use differs, sometimes by hours: when.py
shows a time only with the words "திருக்கணித பஞ்சாங்கம்" beside it.
"""
import datetime as dt
import math

R = math.radians
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
_J2000 = dt.datetime(2000, 1, 1, 12, tzinfo=dt.timezone.utc)
# (D, M, M', F, coefficient of sin in 1e-6 degrees)
_MOON = [(0,0,1,0,6288774),(2,0,-1,0,1274027),(2,0,0,0,658314),(0,0,2,0,213618),(0,1,0,0,-185116),(0,0,0,2,-114332),
         (2,0,-2,0,58793),(2,-1,-1,0,57066),(2,0,1,0,53322),(2,-1,0,0,45758),(0,1,-1,0,-40923),(1,0,0,0,-34720),
         (0,1,1,0,-30383),(2,0,0,-2,15327),(0,0,1,2,-12528),(0,0,1,-2,10980),(4,0,-1,0,10675),(0,0,3,0,10034),
         (4,0,-2,0,8548),(2,1,-1,0,-7888),(2,1,0,0,-6766),(1,0,-1,0,-5163),(1,1,0,0,4987),(2,-1,1,0,4036),
         (2,0,2,0,3994),(4,0,0,0,3861),(2,0,-3,0,3665),(0,1,-2,0,-2689),(2,0,-1,2,-2602),(2,-1,-2,0,2390),
         (1,0,1,0,-2348),(2,-2,0,0,2236),(0,1,2,0,-2120),(0,2,0,0,-2069),(2,-2,-1,0,2048),(2,0,1,-2,-1773),
         (2,0,0,2,-1595),(4,-1,-1,0,1215),(0,0,2,2,-1110),(3,0,-1,0,-892),(2,1,1,0,-810),(4,-1,-2,0,759),
         (0,2,-1,0,-713),(2,2,-1,0,-700),(2,1,-2,0,691),(2,-1,0,-2,596),(4,0,1,0,549),(0,0,4,0,537),
         (4,-1,0,0,520),(1,0,-2,0,-487),(2,1,0,-2,-399),(0,0,2,-2,-381),(1,1,1,0,351),(3,0,-2,0,-340),
         (4,0,-3,0,330),(2,-1,2,0,327),(0,2,1,0,-323),(1,1,-1,0,299),(2,0,3,0,294)]


def _T(t):                                     # Julian centuries, with today's ~70 s between clock and orbit time
    return ((t - _J2000).total_seconds() + 69.5) / 86400 / 36525


def sun(t):
    T = _T(t); M = R(357.5291092 + 35999.0502909 * T)
    return (280.46646 + 36000.76983 * T + .0003032 * T * T + (1.914602 - .004817 * T) * math.sin(M)
            + (.019993 - .000101 * T) * math.sin(2 * M) + .000289 * math.sin(3 * M) - .00569) % 360


def moon(t):
    T = _T(t); L = 218.3164477 + 481267.88123421 * T - .0015786 * T * T
    D = R(297.8501921 + 445267.1114034 * T - .0018819 * T * T); M = R(357.5291092 + 35999.0502909 * T)
    m = R(134.9633964 + 477198.8675055 * T + .0087414 * T * T); F = R(93.272095 + 483202.0175233 * T - .0036539 * T * T)
    E = 1 - .002516 * T
    s = sum(c * E ** abs(b) * math.sin(a * D + b * M + e * m + f * F) for a, b, e, f, c in _MOON)
    s += 3958 * math.sin(R(119.75 + 131.849 * T)) + 1962 * math.sin(R(L) - F) + 318 * math.sin(R(53.09 + 479264.29 * T))
    return (L + s / 1e6) % 360


def _ayanamsa(t):                              # Lahiri (Chitrapaksha), the one Indian almanacs use
    return 23.85675 + _T(t) * 1.39689


def tithi(t):                                  # 0-30: 14-15 = pournami, 29-30 = amavasai
    return ((moon(t) - sun(t)) % 360) / 12


def star(t):                                   # 0-27: 2-3 = Karthigai, 7-8 = Poosam, 18-19 = Moolam
    return ((moon(t) - _ayanamsa(t)) % 360) / (360 / 27)


def sun_sign(t):                               # 0-12: 9 = enters Makara (Thai month)
    return ((sun(t) - _ayanamsa(t)) % 360) / 30


KINDS = {"tithi": (tithi, 30), "star": (star, 27), "sun": (sun_sign, 12)}


def off_by(kind, value, when):
    """Minutes between `when` (an aware datetime) and the moment the sky reaches `value`, looked for a day either side."""
    f, mod = KINDS[kind]
    g = lambda t: ((f(t) - value + mod / 2) % mod) - mod / 2
    t, end = when - dt.timedelta(days=1), when + dt.timedelta(days=1)
    while t < end:
        u = t + dt.timedelta(hours=2)
        if g(t) < 0 <= g(u) and g(u) - g(t) < mod / 4:
            lo, hi = t, u
            for _ in range(22):
                mid = lo + (hi - lo) / 2
                lo, hi = (mid, hi) if g(mid) < 0 else (lo, mid)
            return abs((hi - when).total_seconds()) / 60
        t = u
    return float("inf")


def sunrise(day, lat=13.0827, lon=80.2707):
    """Sunrise (IST) on a date; Chennai unless told otherwise. Upper edge of the Sun, usual air bending (-0.833 degrees)."""
    t = dt.datetime(day.year, day.month, day.day, 1, tzinfo=dt.timezone.utc)
    for _ in range(4):
        T, L = _T(t), R(sun(t)); eps = R(23.4393 - .0130 * T)
        dec = math.asin(math.sin(eps) * math.sin(L)); ra = math.degrees(math.atan2(math.cos(eps) * math.sin(L), math.cos(L)))
        ha = math.degrees(math.acos((math.sin(R(-.833)) - math.sin(R(lat)) * math.sin(dec)) / (math.cos(R(lat)) * math.cos(dec))))
        days = (t - _J2000).total_seconds() / 86400
        now = (280.46062 + 360.98564737 * days + lon - ra + 180) % 360 - 180       # the Sun's hour angle at t
        t += dt.timedelta(days=(-ha - now) / 360.98564737)
    return t.astimezone(IST)

"""Cinematic vertical renderer (1080x1920, 30 fps).

Look: painted/photographed art in slow Ken Burns motion over a blurred, graded
backdrop (landscape art sits in a gold-framed card), vignette,
a punch-in hook title, word-by-word highlighted captions, a pulsing comment CTA,
and a music bed ducked under the narration. (The synthetic white-noise whoosh on
every cut was dropped 2026-10-23: the owner heard it as a weird static hiss.)

Layout keeps clear of the Shorts UI: nothing important above y=140, below
y=1600, or right of x=960 between y=900 and 1700 (the action buttons).
"""
import math, random, subprocess, time, unicodedata
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS = 1080, 1920, 30
SAFFRON = (255, 176, 0)
GOLD = (232, 185, 92)
YELLOW = (255, 224, 0)    # the word being spoken (2026-11-23 caption restyle)
# Shorts captions, 2026-11-23 (owner: "improvise captions"). The channels with 500k+ median views in this niche
# (Dev Kathan, The AI Historian) show 1-3 big words mid-screen. Ours were 6 words at the bottom edge (y=1530),
# small next to the art. Now: 1.2x the language's caption size, at most 3 words / ~70% of its char cap per chunk,
# centred in the lower middle, spoken word in bright yellow, thicker outline and a soft shadow for busy art.
CAP_SCALE, CAP_MAXN, CAP_CHARS = 1.2, 3, 0.7
CARD_CY = 975          # landscape art centre; spans ~400-1550
HOOK_Y, CAP_Y, CTA_Y = 300, 1290, 1405
BRAND_X, BRAND_Y, CAP_X, CAP_W, HOOK_W = 60, 178, 520, 860, 900
LANDSCAPE = False


def set_canvas(landscape):
    """Shorts (1080x1920, clear of the Shorts UI) or long-form (1920x1080)."""
    global W, H, CARD_CY, HOOK_Y, CAP_Y, CTA_Y, BRAND_X, BRAND_Y, CAP_X, CAP_W, HOOK_W, LANDSCAPE
    LANDSCAPE = landscape
    if landscape:
        W, H = 1920, 1080
        HOOK_Y, CAP_Y, CTA_Y = 200, 945, 830
        BRAND_X, BRAND_Y, CAP_X, CAP_W, HOOK_W = 70, 70, 960, 1500, 1600
    else:
        W, H = 1080, 1920
        CARD_CY = 975
        HOOK_Y, CAP_Y, CTA_Y = 300, 1290, 1405
        BRAND_X, BRAND_Y, CAP_X, CAP_W, HOOK_W = 60, 178, 520, 860, 900
FONTS = Path(__file__).parent / "fonts"


# ── text ────────────────────────────────────────────────────────────────────
def font(L, size):
    f = ImageFont.truetype(str(FONTS / L["font"]), size, layout_engine=ImageFont.Layout.RAQM)
    if L.get("wght"):
        try:
            axes = f.get_variation_axes()
            f.set_variation_by_axes([L["wght"] if a.get("name", b"") in (b"Weight", "Weight") else a["default"] for a in axes])
        except Exception:
            pass
    return f


def clean(text):
    """Drop emoji and other symbols: the Indic fonts have no glyph for them and draw a box.
    ZWJ/ZWNJ stay - Telugu and Kannada need them to join conjuncts."""
    return "".join(ch for ch in text if unicodedata.category(ch) not in ("So", "Sk", "Cs", "Co")
                   and ch not in "\ufe0e\ufe0f").strip()


def wrap(words, f, maxw):
    lines, cur = [], []
    for w in words:
        t = " ".join(cur + [w])
        if cur and f.getlength(t) > maxw:
            lines.append(cur); cur = [w]
        else:
            cur.append(w)
    if cur:
        lines.append(cur)
    if len(lines) == 2:                                   # even the two lines: no lone word on line 2
        ws = lines[0] + lines[1]
        lines = min(([ws[:i], ws[i:]] for i in range(1, len(ws))),
                    key=lambda p: max(f.getlength(" ".join(p[0])), f.getlength(" ".join(p[1]))))
    return lines


def text_rgba(words, f, maxw, color=(255, 255, 255), hi=None, hi_color=SAFFRON, stroke=9,
              glow=None, line_colors=None, align="center", lead=1.08):
    """RGBA image of wrapped words; word index `hi` drawn in hi_color."""
    words = [clean(w) for w in words]                  # keep the count: `hi` indexes into it
    lines = wrap(words, f, maxw)
    asc, desc = f.getmetrics()
    lh = int((asc + desc) * lead)
    sp = f.getlength(" ")
    widths = [sum(f.getlength(w) for w in ln) + sp * (len(ln) - 1) for ln in lines]
    pad = stroke + 30
    iw, ih = int(max(widths)) + 2 * pad, lh * len(lines) + 2 * pad + max(0, asc + desc - lh)
    im = Image.new("RGBA", (iw, ih), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    k = 0
    for li, ln in enumerate(lines):
        x = pad + ((iw - 2 * pad - widths[li]) / 2 if align == "center" else 0)
        y = pad + li * lh
        for w in ln:
            c = hi_color if k == hi else (line_colors[li % len(line_colors)] if line_colors else color)
            d.text((x, y), w, font=f, fill=c + (255,), stroke_width=stroke, stroke_fill=(0, 0, 0, 255))
            x += f.getlength(w) + sp; k += 1
    if glow:
        a = im.split()[3].filter(ImageFilter.GaussianBlur(18))
        g = Image.new("RGBA", im.size, glow + (0,)); g.putalpha(a.point(lambda v: int(v * 0.85)))
        g.alpha_composite(im); im = g
    return np.array(im)


def pill(text, f, bg, fg=(20, 12, 0), padx=34, pady=14):
    text = clean(text)
    l, t, r, b = f.getbbox(text)
    w, h = int(r - l) + 2 * padx, int(b - t) + 2 * pady
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius=h // 2, fill=bg + (240,))
    d.text((padx - l, pady - t), text, font=f, fill=fg + (255,))
    return np.array(im)


def blit(frame, rgba, cx, cy, alpha=1.0, scale=1.0):
    if scale != 1.0:
        rgba = cv2.resize(rgba, None, fx=scale, fy=scale, interpolation=cv2.INTER_LINEAR)
    h, w = rgba.shape[:2]
    x0, y0 = int(cx - w / 2), int(cy - h / 2)
    fx0, fy0, fx1, fy1 = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if fx1 <= fx0 or fy1 <= fy0:
        return
    src = rgba[fy0 - y0:fy1 - y0, fx0 - x0:fx1 - x0]
    a = (src[:, :, 3:4].astype(np.float32) / 255.0) * alpha
    roi = frame[fy0:fy1, fx0:fx1].astype(np.float32)
    frame[fy0:fy1, fx0:fx1] = (roi * (1 - a) + src[:, :, :3].astype(np.float32) * a).astype(np.uint8)


# ── images ──────────────────────────────────────────────────────────────────
def grade(rgb):
    x = rgb.astype(np.float32) / 255.0
    x = np.clip((x - 0.5) * 1.12 + 0.5, 0, 1)                          # contrast
    hsv = cv2.cvtColor((x * 255).astype(np.uint8), cv2.COLOR_RGB2HSV).astype(np.float32)
    hsv[:, :, 1] = np.clip(hsv[:, :, 1] * 1.18, 0, 255)                # saturation
    x = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2RGB).astype(np.float32)
    x[:, :, 0] *= 1.04; x[:, :, 2] *= 0.95                             # warm
    return np.clip(x, 0, 255).astype(np.uint8)


def cover(rgb, w, h, extra=1.0):
    ih, iw = rgb.shape[:2]
    s = max(w / iw, h / ih) * extra
    return cv2.resize(rgb, (int(iw * s + 1), int(ih * s + 1)),
                      interpolation=cv2.INTER_AREA if s <= 1 else cv2.INTER_LANCZOS4)


# ── v2 edit (owner 2026-12-01, odd/even-date A/B: make.edit_variant) ───────────
# Frame by frame our Shorts held one still picture for the first 3 s and changed picture every ~4 s with soft
# crossfades; the te/ta hits that week moved in the first second (cuts every 1.4-4.6 s, or a moving camera).
# v2 uses editing, not effects (the owner found the old embers and punch-zooms weird, 10-23):
#   1. open on the most striking picture of the first line, and cut straight to a second picture at HOOK_CUT;
#   2. any shot longer than DETAIL_MIN cuts straight to a close-up of the same picture every ~DETAIL_EVERY s;
#   3. a landscape photo tall enough fills the screen and pans across instead of sitting between blurred bars.
HOOK_CUT = 1.2
DETAIL_EVERY = 2.6
DETAIL_MIN = 3.4
FILL_MIN_H = 760          # a landscape photo shorter than this would be enlarged too far to fill the screen
PAN_PX = 360              # how far a filled landscape photo travels across one shot
CROPS = {"detail": 0.66, "medium": 0.82}


def focal(rgb):
    """(x, y) as fractions: the most detailed area, a stand-in for faces (no face models in this OpenCV build).
    Weighted to the upper middle, where painted faces and photo subjects usually sit."""
    g = cv2.cvtColor(cv2.resize(rgb, (96, int(96 * rgb.shape[0] / rgb.shape[1]) or 1)), cv2.COLOR_RGB2GRAY).astype(np.float32)
    m = np.abs(cv2.Sobel(g, cv2.CV_32F, 1, 0)) + np.abs(cv2.Sobel(g, cv2.CV_32F, 0, 1))
    m = cv2.GaussianBlur(m, (0, 0), 6)
    hh, ww = m.shape
    yy, xx = np.mgrid[0:hh, 0:ww].astype(np.float32)
    m *= np.exp(-(((xx / ww - 0.5) / 0.35) ** 2 + ((yy / hh - 0.4) / 0.4) ** 2))
    y, x = np.unravel_index(int(np.argmax(m)), m.shape)
    return float(x) / ww, float(y) / hh


def crop_frame(rgb, kind, fx=None):
    """A screen-shaped (W:H) crop of `rgb` around its focal point; `kind` picks the tightness (CROPS)."""
    frac = CROPS[kind]
    ih, iw = rgb.shape[:2]
    ch = frac * ih; cw = ch * W / H
    if cw > iw * frac:
        cw = iw * frac; ch = cw * H / W
    cx, cy = focal(rgb)
    cx = cx if fx is None else fx
    x0 = int(min(max(cx * iw - cw / 2, 0), iw - cw)); y0 = int(min(max(cy * ih - ch / 2, 0), ih - ch))
    return rgb[y0:y0 + int(ch), x0:x0 + int(cw)]


def v2_pace(seg, specs, scores, lines, plan):
    """seg: [(start, end)] per shot; specs: [(image index, crop kind or None, hard cut in)]. Returns both, re-cut."""
    n_img = len(scores)
    sc = lambda k: scores[k] if 0 <= k < n_img else 0
    line0 = [k for k in (plan[0] if plan else []) if k < n_img]
    loose = [k for k in range(n_img) if not lines[k]]
    first = specs[0][0]
    opener = max(line0 + loose or [first], key=sc)
    if line0 and sc(opener) < sc(line0[0]) + 2:            # a filler only wins the open if it is clearly more striking
        opener = max(line0, key=sc)
    a0, b0 = seg[0]
    out_seg, out = [], []
    if b0 - a0 >= HOOK_CUT + 1.0:
        second = next((k for k in sorted(line0, key=sc, reverse=True) if k != opener), None)
        if second is None and first != opener:
            second = first
        out_seg += [(a0, a0 + HOOK_CUT), (a0 + HOOK_CUT, b0)]
        out += [(opener, None, False), (second, None, True) if second is not None else (opener, "detail", True)]
    else:
        out_seg.append((a0, b0)); out.append((opener, None, False))
    for (a, b), (k, c, h) in zip(seg[1:], specs[1:]):
        n = max(2, round((b - a) / DETAIL_EVERY)) if b - a >= DETAIL_MIN else 1
        for q in range(n):
            out_seg.append((a + (b - a) * q / n, a + (b - a) * (q + 1) / n))
            out.append((k, c, h) if q == 0 else (k, "detail" if q % 2 else "medium", True))
    return out_seg, out


FRESH_EVERY = 2.6


def fresh_cuts(bounds, plan):
    """English (2026-12-23): straight cuts, a photo the viewer has not seen yet at each one while a line has any (plan =
    media.fresh_plan); a line with none, or a long one, moves to a close-up of the photo on screen instead of going back
    to an old one. bounds: line starts plus the end. Returns (seg, specs) like v2_pace."""
    seg, specs, last, zoom = [], [], None, 0
    for k, (a, b) in enumerate(zip(bounds, bounds[1:])):
        pics = list(plan[k])
        starts = [a]
        if k == 0 and b - a >= HOOK_CUT + 1.0:         # the hook moves in the first second and a bit
            starts.append(a + HOOK_CUT)
        rest = max(1, round((b - starts[-1]) / FRESH_EVERY))
        while rest + len(starts) - 1 < len(pics) and (b - starts[-1]) / (rest + 1) >= 1.5:
            rest += 1
        s0 = starts[-1]
        starts += [s0 + (b - s0) * q / rest for q in range(1, rest)]
        n = len(starts)
        for q, t0 in enumerate(starts):
            want = pics[min(len(pics) - 1, q * len(pics) // n)] if pics else last
            if want != last:
                last, zoom = want, 0
                specs.append((want, None, True))
            else:
                zoom += 1
                specs.append((want, ("detail", "medium", None)[(zoom - 1) % 3], True))
            seg.append((t0, starts[q + 1] if q + 1 < n else b))
    return seg, specs


# 2.5D parallax (depth.py; A/B from 2026-12-21, make.depth_on): with a depth map, near things travel further than far
# things as the camera drifts, and grow a little faster on a push-in. Small on purpose: past ~6% of the width the
# stretching at object edges starts to show.
DEPTH_PX = 60          # near-vs-far travel across one shot, in output pixels (~5.5% of a 1080-wide frame)
DEPTH_DOLLY = 0.035    # on a push-in the nearest things grow this much more than the farthest
DEPTH_MARGIN = 1.03    # a touch of extra zoom so the warp never samples past the picture's edge
_GRIDS = {}


class Shot:
    """One image prepared for motion. mode 'cover' fills the screen; 'card' frames landscape art."""

    def __init__(self, pil_img, seed, crop=None, fill=False, depth=False, fx=None):
        """fx: where the subject is across the picture (0 left, 1 right), for a wide photo that fills a tall screen."""
        rgb = grade(np.array(pil_img.convert("RGB")))
        self.fx = None if crop else fx
        if crop:
            rgb = crop_frame(rgb, crop, fx)
        ih, iw = rgb.shape[:2]
        self.rng = random.Random(seed)
        self.pan = False
        if LANDSCAPE:
            self.mode = "cover" if iw / ih >= 1.25 else "pillar"
        else:
            self.mode = "cover" if ih / iw >= 1.15 else "card"
            if self.mode == "card" and fill and ih >= FILL_MIN_H:      # v2: fill the screen, pan across
                self.mode, self.pan = "cover", True
        bg = cover(rgb, W, H, 1.1)
        y0, x0 = (bg.shape[0] - H) // 2, (bg.shape[1] - W) // 2
        bg = cv2.GaussianBlur(bg[y0:y0 + H, x0:x0 + W], (0, 0), 38)
        self.bg = (bg.astype(np.float32) * 0.55).astype(np.uint8)
        if self.mode == "cover":
            self.big = cover(rgb, W, H, 1.0)
        elif self.mode == "pillar":
            # Tall art on a wide canvas: a full-height column with feathered sides.
            ch = H; cw = int(min(W * 0.62, max(W * 0.45, H * iw / ih * 1.25)))
            self.cw, self.ch = cw, ch
            self.big = cover(rgb, cw, ch, 1.0)
            fe = 140
            ramp = np.ones(cw, np.float32)
            ramp[:fe] = np.linspace(0, 1, fe) ** 1.6; ramp[-fe:] = np.linspace(1, 0, fe) ** 1.6
            self.mask = np.repeat(ramp[None, :], ch, axis=0)[:, :, None]
        else:
            # Full-bleed width with feathered top/bottom edges: fills the screen without
            # cropping a landscape painting down to a sliver.
            cw = W; ch = int(min(1400, max(1150, W * ih / iw * 1.45)))
            self.cw, self.ch = cw, ch
            self.big = cover(rgb, cw, ch, 1.0)
            fe = 110
            ramp = np.ones(ch, np.float32)
            ramp[:fe] = np.linspace(0, 1, fe) ** 1.6; ramp[-fe:] = np.linspace(1, 0, fe) ** 1.6
            self.mask = np.repeat(ramp[:, None], cw, axis=1)[:, :, None]
        self.zin = self.rng.random() < 0.6
        self.dx, self.dy = self.rng.uniform(-1, 1), self.rng.uniform(-1, 1)
        if self.pan:
            self.dx, self.dy = (1.0 if self.rng.random() < 0.5 else -1.0), 0.0
        self.dmap = None
        if depth:
            try:
                import depth as depth_model
                self.dmap = depth_model.estimate(self.big)
                n = math.hypot(self.dx, self.dy)       # parallax runs along the drift; a near-still shot slides sideways
                self.px, self.py = (self.dx / n, self.dy / n) if n > 0.3 else ((1.0 if self.dx >= 0 else -1.0), 0.0)
            except Exception as e:
                print(f"[depth] flat move for this shot ({type(e).__name__}: {str(e)[:80]})")
                self.dmap = None

    def _kb(self, src, ow, oh, p):
        # A slow, steady drift only. The punch-zoom at each cut and the floating embers were cut
        # 2026-10-23: the owner found them weird.
        z = (1.0 + 0.08 * p) if self.zin else (1.08 - 0.08 * p)
        sh, sw = src.shape[:2]
        s = max(ow / sw, oh / sh) * z * (DEPTH_MARGIN if self.dmap is not None else 1.0)
        ex, ey = sw * s - ow, sh * s - oh
        if self.pan:                                   # v2: a steady pan across a wide photo, not a jump
            travel = min(ex * 0.8, PAN_PX if self.fx is None else PAN_PX * 0.5)
            mid = -ex / 2 if self.fx is None else ow / 2 - self.fx * sw * s
            mid = min(-travel / 2, max(-ex + travel / 2, mid))
            tx = mid + self.dx * travel * (p - 0.5)
        else:
            tx = -ex / 2 + self.dx * ex / 2 * (p - 0.5)
        ty = -ey / 2 + self.dy * ey / 2 * (p - 0.5)
        if self.dmap is not None:
            return self._parallax(src, ow, oh, p, s, tx, ty)
        M = np.float32([[s, 0, tx], [0, s, ty]])
        return cv2.warpAffine(src, M, (ow, oh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

    def _parallax(self, src, ow, oh, p, s, tx, ty):
        """The same zoom and drift as warpAffine, as a per-pixel map, plus depth: output (x, y) samples the source at
        ((x - tx) / s, (y - ty) / s), shifted along the drift by how near that pixel is."""
        g = _GRIDS.get((ow, oh))
        if g is None:
            g = _GRIDS[(ow, oh)] = np.meshgrid(np.arange(ow, dtype=np.float32), np.arange(oh, dtype=np.float32))
        xs = (g[0] - np.float32(tx)) / np.float32(s)
        ys = (g[1] - np.float32(ty)) / np.float32(s)
        d = cv2.remap(self.dmap, xs, ys, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT) - np.float32(0.5)
        q = np.float32((p - 0.5) * DEPTH_PX / s)
        xs -= np.float32(self.px) * q * d
        ys -= np.float32(self.py) * q * d
        k = DEPTH_DOLLY * (p if self.zin else 1.0 - p)
        if k > 0:
            f = np.float32(k) * (d + np.float32(0.5))
            xs -= (xs - np.float32((ow / 2 - tx) / s)) * f
            ys -= (ys - np.float32((oh / 2 - ty) / s)) * f
        return cv2.remap(src, xs, ys, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

    def draw(self, p):
        if self.mode == "cover":
            return self._kb(self.big, W, H, p)
        f = self.bg.copy()
        card = self._kb(self.big, self.cw, self.ch, p)
        if self.mode == "pillar":
            x0 = W // 2 - self.cw // 2
            roi = f[:, x0:x0 + self.cw].astype(np.float32)
            f[:, x0:x0 + self.cw] = (roi * (1 - self.mask) + card * self.mask).astype(np.uint8)
            return f
        y0 = CARD_CY - self.ch // 2
        roi = f[y0:y0 + self.ch].astype(np.float32)
        f[y0:y0 + self.ch] = (roi * (1 - self.mask) + card * self.mask).astype(np.uint8)
        return f


# ── effects ─────────────────────────────────────────────────────────────────
def vignette():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.58)) ** 2)
    v = np.clip(1.15 - 0.55 * d ** 2, 0.35, 1.0)
    # darker bands top and bottom so text always reads
    v *= np.clip(0.55 + yy / 500, 0, 1) * np.clip(0.6 + (H - yy) / 700, 0, 1)
    return v[:, :, None]


class Embers:
    def __init__(self, n=46, seed=7):
        r = random.Random(seed)
        self.p = [[r.uniform(0, W), r.uniform(0, H), r.uniform(18, 60), r.uniform(0, 6.28), r.uniform(6, 22), r.uniform(0.25, 0.8)]
                  for _ in range(n)]
        self.spr = {}

    def sprite(self, s):
        s = int(s)
        if s not in self.spr:
            yy, xx = np.mgrid[0:s * 2, 0:s * 2].astype(np.float32)
            g = np.exp(-(((xx - s) ** 2 + (yy - s) ** 2) / (2 * (s / 3) ** 2)))
            self.spr[s] = (g[:, :, None] * np.array([255, 190, 90], np.float32)[None, None, :])
        return self.spr[s]

    def draw(self, f, t):
        for x, y, v, ph, s, a in self.p:
            yy = (y - v * t) % (H + 100) - 50
            xx = x + 22 * math.sin(ph + t * 0.8)
            sp = self.sprite(s) * a * (0.6 + 0.4 * math.sin(ph * 3 + t * 2.2))
            x0, y0 = int(xx - s), int(yy - s)
            h, w = sp.shape[:2]
            fx0, fy0, fx1, fy1 = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
            if fx1 > fx0 and fy1 > fy0:
                roi = f[fy0:fy1, fx0:fx1].astype(np.float32) + sp[fy0 - y0:fy1 - y0, fx0 - x0:fx1 - x0]
                f[fy0:fy1, fx0:fx1] = np.clip(roi, 0, 255).astype(np.uint8)


# ── main render ─────────────────────────────────────────────────────────────
def chunks(sentences, maxn=6, maxc=30):
    """Word-index groups that never cross a sentence and break at commas when possible."""
    out, k = [], 0
    for sent in sentences:
        ws = sent.split(); idx = list(range(k, k + len(ws))); k += len(ws)
        n = max(1, -(-len(ws) // maxn))
        while True:                                       # balanced split, respecting the char cap
            size = -(-len(ws) // n)
            parts = [idx[i:i + size] for i in range(0, len(idx), size)]
            if all(sum(len(ws[j - idx[0]]) + 1 for j in pt) <= maxc + 6 for pt in parts) or n >= len(ws):
                break
            n += 1
        out += parts
    return out


def cover_image(job, shot, out):
    """The Short's own cover (shortcover.py, 2026-12-23): the opening picture, bright and clean, with the hook in the
    biggest type that fits. It is seen about 180 px wide on a phone, so no brand line, no kicker and no caption."""
    L = job["L"]
    fr = shot.draw(0.0).astype(np.float32)
    fr = np.clip((fr - 128) * 1.08 + 134, 0, 255)                     # a touch more light and contrast than the video
    yy = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    fr *= 1 - 0.62 * np.clip((yy - 0.44) / 0.30, 0, 1)                 # dark floor under the words
    fr = fr.astype(np.uint8)
    words, maxw = job["hook_text"].split(), W - 90
    size = 190
    while size > 84:
        f = font(L, size); ln = wrap(words, f, maxw)
        if len(ln) <= 3 and max(f.getlength(" ".join(x)) for x in ln) <= maxw:
            break
        size -= 6
    cols = [(255, 255, 255), (255, 214, 64), (255, 255, 255)]
    h = text_rgba(words, font(L, size), maxw, stroke=max(12, size // 10), glow=(0, 0, 0),
                  line_colors=(cols if len(ln) != 2 else [cols[0], cols[1]]) + cols[:1] * 6,
                  lead=0.80 if job["hook_text"].isascii() else 1.0)
    blit(fr, h, W / 2, min(1290, H - 330 - h.shape[0] / 2))           # clear of the title and view count at the foot
    if job.get("festival"):
        fw, fs = job["festival"].split(), 190
        while fs > 90 and font(L, fs).getlength(" ".join(fw)) > maxw:
            fs -= 6
        g = text_rgba(fw, font(L, fs), W + 200, color=(255, 214, 64), stroke=16, glow=(255, 70, 0))
        blit(fr, g, W / 2, 250)
    Image.fromarray(fr).save(out, quality=92)
    return out


def render(job, out_mp4, work):
    """job: L, sentences, word_times (per word over all sentences), sentence_word_counts, hook_text,
    kicker, cta, subscribe, shots (PIL images), voice wav, music path, duration.
    endcard: "ajab" / "wtr" adds endcard.DUR seconds of like + subscribe sign-off after the last line (Shorts only)."""
    set_canvas(bool(job.get("landscape")))
    L = job["L"]
    D = job["duration"]
    ec = job.get("endcard") if not LANDSCAPE else None
    if ec:
        import endcard
        if ec == "ajab":
            def fitted(text, size, room=590):       # the card has ~600 px beside the picture; the new name is long
                while size > 26 and font(L, size).getlength(text) > room:
                    size -= 2
                return font(L, size)
            tag = job.get("endcard_tag") or L["sub"]
            ec_frames = endcard.frames(ec, W, H, tag=tag, tag_font=fitted(tag, 34), name=L["brand"], name_font=fitted(L["brand"], 60))
        else:
            ec_frames = endcard.frames(ec, W, H, tag=job.get("endcard_tag"))
        job = dict(job, subscribe=None)          # the card asks for the subscribe; no second pill
    words = [w for s in job["sentences"] for w in s.split()]
    wt = job["word_times"]
    sent_ranges, k = [], 0
    for s in job["sentences"]:
        n = len(s.split()); sent_ranges.append((k, k + n)); k += n
    s_start = [wt[a][0] for a, b in sent_ranges]
    hook_end = min(max(wt[sent_ranges[0][1] - 1][1], 1.6), 3.4)
    last_start = s_start[-1]

    # Cuts at sentence starts; long sentences split; never shorter than 1.8s.
    cuts = [0.0]
    for t in s_start[1:] + [D]:
        while t - cuts[-1] > 5.2:
            cuts.append(cuts[-1] + 4.2)
        if t - cuts[-1] >= 1.8 and t < D - 0.5:
            cuts.append(t)
    imgs = job["shots"]
    plan = job.get("line_shots")
    if plan and len(plan) == len(job["sentences"]):
        # Each cut shows an image of the line being spoken (media.line_plan, 2026-10-31). A second cut inside a
        # long line takes that line's next image if it has one. Neighbouring cuts on the same picture become
        # one steadier shot, but not past 9 s: then it cuts to the same picture with a fresh camera move.
        # Cuts are rebuilt per line: the fixed 4.2 s steps above could run past the next line's start and then
        # drop its cut as too close (the Barbarika test showed line 4's picture 4 s into line 5).
        bounds = [0.0] + s_start[1:] + [D]
        cuts = []
        for a, b in zip(bounds, bounds[1:]):
            parts = max(1, math.ceil((b - a) / 5.2))
            cuts += [a + (b - a) * q / parts for q in range(parts)]
        seen_in, pick = {}, []
        for c in cuts:
            si = max([i for i, a in enumerate(s_start) if a <= c + 0.05] or [0])
            j = seen_in.get(si, 0); seen_in[si] = j + 1
            opts = [k for k in plan[si] if k < len(imgs)] or [0]
            pick.append(opts[j % len(opts)])
        kc, kp = [cuts[0]], [pick[0]]
        for c, k in zip(cuts[1:], pick[1:]):
            if k == kp[-1] and c - kc[-1] < 9.0:
                continue
            kc.append(c); kp.append(k)
        cuts = kc
        idx = kp
    else:
        # Fewer images than shots repeated a picture (Roopkund showed its lake three times). Merge the
        # shortest neighbouring pair while it stays under 6.5s; only then fall back to repeating.
        while len(cuts) > len(imgs):
            ends = cuts[1:] + [D]
            pairs = [(ends[i + 1] - cuts[i], i) for i in range(len(cuts) - 1)]
            span, i = min(pairs)
            if span > 6.5:
                break
            del cuts[i + 1]
        idx = [i % len(imgs) for i in range(len(cuts))]
    seg = list(zip(cuts, cuts[1:] + [D]))
    specs = [(k, None, False) for k in idx]
    v2 = job.get("edit") in ("v2", "v3") and not LANDSCAPE
    if job.get("photo_plan") and not LANDSCAPE:
        seg, specs = fresh_cuts([0.0] + s_start[1:] + [D], job["photo_plan"])
        print(f"[render] {len(seg)} cuts, {len({k for k, _, _ in specs})} different photos")
    elif v2:
        seg, specs = v2_pace(seg, specs, job.get("shot_scores") or [0] * len(imgs),
                             job.get("shot_lines") or [[] for _ in imgs], plan)
    t_shots = time.time()
    fxs = job.get("shot_fx") or [None] * len(imgs)
    shots = [Shot(imgs[k], seed=i, crop=c, fill=v2, depth=bool(job.get("depth")) and not LANDSCAPE, fx=fxs[k])
             for i, (k, c, _) in enumerate(specs)]
    if job.get("depth"):
        print(f"[depth] {sum(sh.dmap is not None for sh in shots)}/{len(shots)} shots with parallax "
              f"({time.time() - t_shots:.0f}s)")
    hard = [h for _, _, h in specs]
    if job.get("cover") and not LANDSCAPE:
        try:
            cover_image(job, shots[0], job["cover"])
        except Exception as e:                                       # never cost a day's Short its cover's bug
            print(f"[cover] not drawn: {e}")

    cap_size, cap_chars = L.get("cap", (84, 30))
    f_brand = font(L, 40); f_kick = font(L, 40); f_hook = font(L, 100); f_cta = font(L, 48)
    f_cap = font(L, 70 if LANDSCAPE else int(cap_size * CAP_SCALE))
    brand = text_rgba([L["brand"]], f_brand, 900, color=(255, 236, 200), stroke=5)
    kicker = pill(job["kicker"], f_kick, SAFFRON)
    bs = 40                                      # name + tag share one row and must both stay on screen
    while not LANDSCAPE and BRAND_X + brand.shape[1] + kicker.shape[1] > W - 40 and bs > 28:
        bs -= 2
        brand = text_rgba([L["brand"]], font(L, bs), 900, color=(255, 236, 200), stroke=5)
        kicker = pill(job["kicker"], font(L, bs), SAFFRON)
    hw = job["hook_text"].split()
    hs = 100
    while hs > 60 and len(wrap(hw, f_hook, HOOK_W)) > 2:     # the hook gets two lines, never three
        hs -= 8; f_hook = font(L, hs)
    while hs > 44 and len(wrap(hw, f_hook, HOOK_W)) > 3:     # five long Tamil words made four lines and crashed (12-23)
        hs -= 4; f_hook = font(L, hs)
    hook = text_rgba(hw, f_hook, HOOK_W, stroke=12, glow=(255, 120, 0),
                     line_colors=[(255, 255, 255), SAFFRON, (255, 255, 255)])
    # text_rgba pads stroke+30 px on every side; the visible top must clear the brand pill (~35 px below BRAND_Y)
    hook_y = max(HOOK_Y, BRAND_Y + 60 - 42 + hook.shape[0] / 2)
    if job.get("hook_low") and not LANDSCAPE:     # English photos have the face up there; the cover's words sit low too
        hook_y = CAP_Y - 30
    # Festival day (make.py fest_title, 2026-12-22): the festival's name, poster-size in gold, heads the opening frame
    # and the hook moves under it. The Tamil Vaikunta Ekadashi breakouts (255k on 16.6k subs) opened on the festival's
    # name in huge text. One line: the size steps down until it fits.
    fest = None
    if job.get("festival"):
        fw, fs = job["festival"].split(), 150
        while fs > 80 and len(wrap(fw, font(L, fs), HOOK_W)) > 1:
            fs -= 10
        fest = text_rgba(fw, font(L, fs), HOOK_W + 60, color=(255, 214, 64), stroke=14, glow=(255, 70, 0))
        fest_y = BRAND_Y + 60 - 44 + fest.shape[0] / 2
        hook_y = max(hook_y, fest_y + fest.shape[0] / 2 - 44 - 42 + 6 + hook.shape[0] / 2)
    cta = pill(job["cta"], f_cta, (255, 255, 255), fg=(10, 10, 10)) if job.get("cta") else None
    sub = None
    if job.get("subscribe"):
        fs = 48                                   # stay clear of the Shorts button column on the right
        while (sub := pill(job["subscribe"], font(L, fs), SAFFRON)).shape[1] > 800 and fs > 32:
            fs -= 4
    sub_start = max(last_start, D - 1.8)         # the subscribe ask owns the last 1.8s, above the comment pill
    caps = chunks(job["sentences"], maxn=9 if LANDSCAPE else CAP_MAXN,
                  maxc=48 if LANDSCAPE else max(12, int(cap_chars * CAP_CHARS)))

    cap_fonts = {}

    def cap_font(ws):
        """The caption font, stepped down until this caption's longest word fits. wrap() breaks between words, so one
        long Tamil word (உட்கார்ந்திருக்காரு) ran off both edges of the phone (viewer review, 2026-12-23)."""
        size = f_cap.size
        while size > 56 and max(cap_fonts.setdefault(size, font(L, size)).getlength(clean(w)) for w in ws) > CAP_W:
            size -= 4
        return cap_fonts.setdefault(size, font(L, size))

    def cap_img(ws, hi=None):
        if LANDSCAPE:
            return text_rgba(ws, f_cap, CAP_W, hi=hi)
        return text_rgba(ws, cap_font(ws), CAP_W, hi=hi, hi_color=YELLOW, stroke=13, glow=(0, 0, 0))
    cap_of_word = {}
    for ci, c in enumerate(caps):
        for wi in c:
            cap_of_word[wi] = ci
    cap_start = [wt[c[0]][0] for c in caps]
    # The CTA used a fixed y and covered two-line captions (Tamil). Stack the pills against the
    # tallest caption the last sentence will show; text_rgba pads stroke+30 px around the ink.
    last_h = max(cap_img([words[i] for i in c]).shape[0] for c in caps if c[0] >= sent_ranges[-1][0])
    cta_y = sub_y = None
    pills = [p for p in (cta, sub) if p is not None]
    below = CAP_Y + last_h / 2 - 43 + 16                   # Shorts: under the mid-screen caption, off the art's faces
    if not LANDSCAPE and below + sum(p.shape[0] + 14 for p in pills) <= 1600:
        y = below
        if cta is not None:
            cta_y = y + cta.shape[0] / 2; y += cta.shape[0] + 14
        if sub is not None:
            sub_y = y + sub.shape[0] / 2
    else:
        y = CAP_Y - last_h / 2 + 39 - 14
        if cta is not None:
            cta_y = y - cta.shape[0] / 2; y -= cta.shape[0] + 14
        if sub is not None:
            sub_y = y - sub.shape[0] / 2
    cache = {}

    vig = vignette()
    vid = Path(work) / "video.mp4"
    ff = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium",
                           "-crf", "19", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(vid)], stdin=subprocess.PIPE)
    nfr = int(D * FPS)
    XF = 0.28
    fr = None
    for fi in range(nfr):
        t = fi / FPS
        si = max(i for i, (a, b) in enumerate(seg) if a <= t)
        a, b = seg[si]
        fr = shots[si].draw((t - a) / max(b - a, 0.1))
        if si + 1 < len(seg) and t > b - XF and not hard[si + 1]:         # crossfade into next shot (v2 cuts are straight)
            nxt = shots[si + 1].draw(0.0)
            m = (t - (b - XF)) / XF
            fr = cv2.addWeighted(fr, 1 - m, nxt, m, 0)
        fr = (fr.astype(np.float32) * vig).astype(np.uint8)

        blit(fr, brand, BRAND_X + brand.shape[1] / 2 - 10, BRAND_Y)
        if fest is None or t >= hook_end + 0.25:      # the banner says it while it is up
            blit(fr, kicker, BRAND_X + brand.shape[1] + kicker.shape[1] / 2, BRAND_Y)

        if fest is not None and t < hook_end + 0.25:
            # Frame 0 is already the full poster (the feed's still); then a slow breath, and out with the hook.
            sc = 1.0 + 0.02 * math.sin(t * 4)
            blit(fr, fest, W / 2, fest_y, alpha=1 - max(0.0, (t - hook_end) / 0.25), scale=sc)
        if t < hook_end + 0.25:
            p = t / 0.22
            sc = 1.35 - 0.35 * min(1, p) if p < 1 else 1.0 + 0.012 * math.sin(t * 9)
            al = min(1.0, p * 1.4) * (1 - max(0.0, (t - hook_end) / 0.25))
            blit(fr, hook, W / 2, hook_y, alpha=al, scale=sc)
        else:
            wi = next((i for i, (s0, s1) in enumerate(wt) if s0 <= t < s1), None)
            if wi is None:
                ci = max([i for i, s in enumerate(cap_start) if s <= t] or [0])
                hi = -1
            else:
                ci = cap_of_word[wi]; hi = caps[ci].index(wi)
            if ci > 0 or cap_start[0] >= hook_end - 0.05 or t >= cap_start[0]:
                key = (ci, hi)
                if key not in cache:
                    cache[key] = cap_img([words[i] for i in caps[ci]], hi=hi)
                # A short fade in, no pop-in scale (owner, 2026-10-23).
                fade = min(1.0, (t - cap_start[ci]) / 0.10) if t >= cap_start[ci] else 1.0
                blit(fr, cache[key], CAP_X, CAP_Y, alpha=min(1, 0.5 + fade))
        if cta is not None and t >= last_start:
            blit(fr, cta, CAP_X, cta_y, scale=1.0 + 0.05 * math.sin((t - last_start) * 7))
        if sub is not None and t >= sub_start:
            p = min(1.0, (t - sub_start) / 0.18)
            blit(fr, sub, CAP_X, sub_y, alpha=p, scale=1.3 - 0.3 * p if p < 1 else 1.0 + 0.04 * math.sin(t * 7))
        ff.stdin.write(fr.tobytes())
    if ec:
        base = endcard.held(fr)
        for o in ec_frames:
            ff.stdin.write(endcard.over(base, o).tobytes())
    ff.stdin.close(); ff.wait()

    music = job.get("music")
    inputs = ["-i", str(vid), "-i", str(job["voice"])]
    T = D + (endcard.DUR if ec else 0)
    if music:
        inputs += ["-stream_loop", "-1", "-i", str(music)]
        fc = (f"[1:a]apad,asplit=2[v1][v2];[2:a]aresample=48000,volume=0.30,afade=t=in:d=0.8,afade=t=out:st={D - 1.6:.2f}:d=1.6[m];"
              f"[m][v2]sidechaincompress=threshold=0.025:ratio=7:attack=12:release=380[md];"
              f"[v1][md]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
    else:
        fc = "[1:a]apad,loudnorm=I=-14:TP=-1.5:LRA=11[a]"
    if ec:
        # The sting goes in AFTER loudnorm: the bed has faded out by D, so nothing quiet is left for it to pump up.
        sting = Path(work) / "sting.wav"
        endcard.write_wav(sting, endcard.sting(ec))
        inputs += ["-i", str(sting)]
        si = 3 if music else 2
        fc = (fc[:-3] + f"[n];[{si}:a]aresample=48000,adelay={int(D * 1000)}|{int(D * 1000)},volume=0.55[s];"
              f"[n][s]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.89[a]")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *inputs, "-filter_complex", fc, "-map", "0:v", "-map", "[a]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", f"{T:.2f}", str(out_mp4)], check=True)
    return out_mp4

#!/usr/bin/env python3
"""Generate premium README visuals for CurrenSee.

Reads the raw device captures from ``screenshots/raw/`` and produces:

* ``screenshots/banner.jpg``            - hero banner
* ``screenshots/core_experience.jpg``   - onboarding / login / home
* ``screenshots/currency_tools.jpg``    - converter / currency list / rate info
* ``screenshots/alerts_insights.jpg``   - PDF report / rate alerts / notifications
* ``screenshots/news_community.jpg``    - news / reviews / help & support
* ``screenshots/themes.jpg``            - profile light vs dark mode
* ``screenshots/palette.jpg``           - brand colour palette card

Usage:
    python scripts/generate_readme_assets.py

Requirements:
    pip install pillow numpy
"""

from __future__ import annotations

import tempfile
import urllib.request
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "screenshots" / "raw"
OUT = ROOT / "screenshots"

# ---------------------------------------------------------------------------
# Palette & layout tokens
# ---------------------------------------------------------------------------
GOLD = (199, 167, 41)        # #C7A729  brand primary
GOLD_LIGHT = (212, 184, 74)  # #D4B84A
GOLD_DEEP = (168, 134, 26)   # #A8861A
WHITE = (246, 243, 236)
SOFT_WHITE = (203, 198, 186)
MUTED = (168, 162, 150)
DIM = (132, 127, 118)
GREEN = (88, 219, 142)

CANVAS_W = 1600
CANVAS_H = 1140
MARGIN = 80

PHONE_BEZEL = 13
PHONE_RADIUS = 54
PHONE_SCREEN_RADIUS = 42
PHONE_PAD = 5  # transparent breathing room for side buttons
ASPECT = 714 / 1446

# ---------------------------------------------------------------------------
# Fonts (Manrope variable font, cached to temp; graceful system fallback)
# ---------------------------------------------------------------------------
FONT_URL = (
    "https://raw.githubusercontent.com/google/fonts/main/ofl/manrope/"
    "Manrope%5Bwght%5D.ttf"
)
FONT_DIR = Path(tempfile.gettempdir()) / "currensee_readme_fonts"
FONT_PATH = FONT_DIR / "Manrope.ttf"
FALLBACK_FONTS = {
    "regular": Path("C:/Windows/Fonts/segoeui.ttf"),
    "medium": Path("C:/Windows/Fonts/seguisb.ttf"),
    "bold": Path("C:/Windows/Fonts/segoeuib.ttf"),
}


def ensure_font() -> None:
    if FONT_PATH.exists():
        return
    try:
        FONT_DIR.mkdir(parents=True, exist_ok=True)
        urllib.request.urlretrieve(FONT_URL, FONT_PATH)
    except Exception as exc:  # pragma: no cover - offline fallback
        print(f"[warn] Could not download Manrope ({exc}); using system fonts.")


@lru_cache(maxsize=None)
def font(size: int, weight: int = 600) -> ImageFont.FreeTypeFont:
    if FONT_PATH.exists():
        face = ImageFont.truetype(str(FONT_PATH), size)
        try:
            face.set_variation_by_axes([max(200, min(800, weight))])
        except Exception:
            pass
        return face
    key = "bold" if weight >= 700 else "medium" if weight >= 550 else "regular"
    return ImageFont.truetype(str(FALLBACK_FONTS[key]), size)


# ---------------------------------------------------------------------------
# Drawing helpers
# ---------------------------------------------------------------------------
def text_w(text: str, face: ImageFont.FreeTypeFont, tracking: float = 0.0) -> float:
    if tracking == 0:
        return face.getlength(text)
    return sum(face.getlength(ch) for ch in text) + tracking * max(0, len(text) - 1)


def draw_text(draw: ImageDraw.ImageDraw, xy, text, face, fill, tracking: float = 0.0):
    x, y = xy
    if tracking == 0:
        draw.text((x, y), text, font=face, fill=fill, anchor="la")
        return x + face.getlength(text)
    cx = float(x)
    for ch in text:
        draw.text((cx, y), ch, font=face, fill=fill, anchor="la")
        cx += face.getlength(ch) + tracking
    return cx - tracking


def draw_segments(draw, xy, segments, face, tracking: float = 0.0):
    x, y = xy
    for text, fill in segments:
        x = draw_text(draw, (x, y), text, face, fill, tracking) + tracking
    return x


def rounded_layer(w, h, radius, fill=None, outline=None, width=1.0, ss=4):
    """Anti-aliased rounded rectangle as a transparent RGBA layer."""
    layer = Image.new("RGBA", (max(1, int(w * ss)), max(1, int(h * ss))), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.rounded_rectangle(
        [0, 0, int(w * ss) - 1, int(h * ss) - 1],
        radius=radius * ss,
        fill=fill,
        outline=outline,
        width=max(1, int(round(width * ss))) if outline else 0,
    )
    return layer.resize((int(w), int(h)), Image.LANCZOS)


def add_glow(canvas: Image.Image, cx, cy, rx, ry, color, alpha: int) -> None:
    w, h = canvas.size
    scale = 4
    sw, sh = max(1, w // scale), max(1, h // scale)
    layer = Image.new("RGBA", (sw, sh), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse(
        [(cx - rx) / scale, (cy - ry) / scale, (cx + rx) / scale, (cy + ry) / scale],
        fill=(*color, alpha),
    )
    layer = layer.filter(ImageFilter.GaussianBlur(min(rx, ry) / scale * 0.5))
    layer = layer.resize((w, h), Image.BICUBIC)
    canvas.alpha_composite(layer)


def add_shadow(canvas, box, radius, blur=30, offset=(0, 16), alpha=160) -> None:
    x0, y0, x1, y1 = box
    pad = int(blur * 2.5) + 8
    bw, bh = int(x1 - x0), int(y1 - y0)
    layer = Image.new("RGBA", (bw + pad * 2, bh + pad * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.rounded_rectangle([pad, pad, pad + bw, pad + bh], radius=radius, fill=(0, 0, 0, alpha))
    layer = layer.filter(ImageFilter.GaussianBlur(blur))
    canvas.alpha_composite(layer, (int(x0 - pad + offset[0]), int(y0 - pad + offset[1])))


def draw_ellipse_ring(canvas, cx, cy, rx, ry, color, width=1.2) -> None:
    ss = 2
    w, h = canvas.size
    layer = Image.new("RGBA", (w * ss, h * ss), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse(
        [(cx - rx) * ss, (cy - ry) * ss, (cx + rx) * ss, (cy + ry) * ss],
        outline=color,
        width=max(1, int(round(width * ss))),
    )
    layer = layer.resize((w, h), Image.LANCZOS)
    canvas.alpha_composite(layer)


def make_background(w, h, glows, dots=True, noise=True) -> Image.Image:
    top = np.array([10, 10, 13], dtype=np.float32)
    bottom = np.array([17, 15, 17], dtype=np.float32)
    t = np.linspace(0, 1, h, dtype=np.float32)[:, None, None]
    arr = top + (bottom - top) * t
    arr = np.repeat(arr, w, axis=1)
    if noise:
        rng = np.random.default_rng(7)
        grain = rng.normal(0, 1.35, (h, w, 1)).astype(np.float32)
        arr = arr + grain
    arr = np.clip(arr, 0, 255).astype(np.uint8)
    bg = Image.fromarray(arr, "RGB").convert("RGBA")

    for glow in glows:
        add_glow(bg, *glow)

    if dots:
        layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        spacing, r = 42, 1.25
        for y in range(21, h, spacing):
            for x in range(21, w, spacing):
                d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 13))
        bg.alpha_composite(layer)
    return bg


def brand_mark(size: int) -> Image.Image:
    """Small rounded gold mark with two exchange arrows."""
    ss = 4
    s = size * ss
    layer = Image.new("RGBA", (s, s), (0, 0, 0, 0))

    yy, xx = np.mgrid[0:s, 0:s]
    t = ((xx + yy) / (2 * (s - 1))).astype(np.float32)
    c0 = np.array([218, 190, 84], dtype=np.float32)
    c1 = np.array([152, 118, 20], dtype=np.float32)
    grad = c0 + (c1 - c0) * t[..., None]
    grad_img = Image.fromarray(grad.astype(np.uint8), "RGB").convert("RGBA")

    mask = Image.new("L", (s, s), 0)
    ImageDraw.Draw(mask).rounded_rectangle(
        [0, 0, s - 1, s - 1], radius=round(size * 0.28 * ss), fill=255
    )
    layer.paste(grad_img, (0, 0), mask)

    d = ImageDraw.Draw(layer)
    k = size * ss / 36.0

    def p(x, y):
        return (x * k, y * k)

    lw = max(2, round(3.1 * k))
    white = (255, 255, 255, 246)

    # top arrow (points right)
    d.line([p(9.2, 14), p(25.2, 14)], fill=white, width=lw)
    d.polygon([p(27.4, 14), p(21.4, 9.2), p(21.4, 18.8)], fill=white)
    # bottom arrow (points left)
    d.line([p(26.8, 22), p(10.8, 22)], fill=white, width=lw)
    d.polygon([p(8.6, 22), p(14.6, 17.2), p(14.6, 26.8)], fill=white)

    return layer.resize((size, size), Image.LANCZOS)


# ---------------------------------------------------------------------------
# Phone mockup renderer
# ---------------------------------------------------------------------------
def phone_outer_size(screen_w: int) -> tuple[int, int]:
    screen_h = round(screen_w / ASPECT)
    return screen_w + 2 * PHONE_BEZEL, screen_h + 2 * PHONE_BEZEL


def render_phone(path: Path, screen_w: int) -> Image.Image:
    ss = 2
    sw = screen_w * ss
    sh = round(sw / ASPECT)
    bezel = PHONE_BEZEL * ss
    ow, oh = sw + 2 * bezel, sh + 2 * bezel
    r_out = PHONE_RADIUS * ss
    r_scr = PHONE_SCREEN_RADIUS * ss
    pad = PHONE_PAD * ss
    cw, ch = ow + 2 * pad, oh + 2 * pad

    # Metallic dark frame gradient
    top_px = np.array([50, 50, 55], dtype=np.float32)
    bot_px = np.array([16, 16, 19], dtype=np.float32)
    t = np.linspace(0, 1, oh, dtype=np.float32)[:, None, None]
    grad = Image.fromarray(
        np.repeat(top_px + (bot_px - top_px) * t, ow, axis=1).astype(np.uint8),
        "RGB",
    ).convert("RGBA")

    frame_mask = Image.new("L", (ow, oh), 0)
    ImageDraw.Draw(frame_mask).rounded_rectangle(
        [0, 0, ow - 1, oh - 1], radius=r_out, fill=255
    )
    body = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    body.paste(grad, (pad, pad), frame_mask)

    d = ImageDraw.Draw(body)
    button_fill = (44, 44, 49, 255)
    # Right power button
    y1 = pad + round(oh * 0.225)
    y2 = y1 + round(oh * 0.13)
    d.rounded_rectangle([pad + ow - 3 * ss, y1, pad + ow + 3 * ss, y2], radius=2 * ss, fill=button_fill)
    # Left volume buttons
    for frac in (0.195, 0.305):
        y1 = pad + round(oh * frac)
        y2 = y1 + round(oh * 0.075)
        d.rounded_rectangle([pad - 3 * ss, y1, pad + 3 * ss, y2], radius=2 * ss, fill=button_fill)

    # Thin gold rim + inner top highlight
    rim = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    rd = ImageDraw.Draw(rim)
    rd.rounded_rectangle(
        [pad + 1, pad + 1, pad + ow - 2, pad + oh - 2],
        radius=r_out - 1,
        outline=(199, 167, 41, 155),
        width=max(2, int(1.6 * ss)),
    )
    rd.rounded_rectangle(
        [pad + 4 * ss, pad + 4 * ss, pad + ow - 4 * ss, pad + oh - 4 * ss],
        radius=r_out - 4 * ss,
        outline=(255, 255, 255, 16),
        width=max(1, ss),
    )
    body = Image.alpha_composite(body, rim)

    # Screen
    screen = Image.open(path).convert("RGB").resize((sw, sh), Image.LANCZOS).convert("RGBA")
    smask = Image.new("L", (sw, sh), 0)
    ImageDraw.Draw(smask).rounded_rectangle([0, 0, sw - 1, sh - 1], radius=r_scr, fill=255)
    body.paste(screen, (pad + bezel, pad + bezel), smask)

    # Subtle dark ring around the display for depth
    ring = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    ImageDraw.Draw(ring).rounded_rectangle(
        [pad + bezel - 2, pad + bezel - 2, pad + bezel + sw + 1, pad + bezel + sh + 1],
        radius=r_scr + 2,
        outline=(0, 0, 0, 190),
        width=3,
    )
    body = Image.alpha_composite(body, ring)

    return body.resize((cw // ss, ch // ss), Image.LANCZOS)


def paste_phone(canvas: Image.Image, phone: Image.Image, x0: int, y0: int) -> None:
    canvas.alpha_composite(phone, (x0 - PHONE_PAD, y0 - PHONE_PAD))


def draw_caption(canvas: Image.Image, cx: int, top: int, label: str) -> None:
    face = font(21, 650)
    tw = face.getlength(label)
    dot, gap, pad_x, h = 7, 11, 22, 46
    w = round(pad_x * 2 + dot + gap + tw)
    x0 = round(cx - w / 2)
    add_shadow(canvas, (x0, top, x0 + w, top + h), radius=h // 2, blur=18, offset=(0, 8), alpha=110)
    pill = rounded_layer(
        w, h, h // 2, fill=(255, 255, 255, 14), outline=(199, 167, 41, 112), width=1.3
    )
    canvas.alpha_composite(pill, (x0, top))
    d = ImageDraw.Draw(canvas)
    cy = top + h / 2
    d.ellipse([x0 + pad_x, cy - dot / 2, x0 + pad_x + dot, cy + dot / 2], fill=GOLD)
    d.text((x0 + pad_x + dot + gap, cy - 1), label, font=face, fill=WHITE, anchor="lm")


# ---------------------------------------------------------------------------
# Showcase composites
# ---------------------------------------------------------------------------
def draw_showcase_header(canvas: Image.Image, eyebrow: str, title_segments, subtitle: str) -> None:
    d = ImageDraw.Draw(canvas)
    top = 62

    line = rounded_layer(30, 4, 2, fill=(*GOLD, 255))
    canvas.alpha_composite(line, (MARGIN, top + 9))
    draw_text(d, (MARGIN + 44, top), eyebrow, font(18, 800), GOLD, tracking=3.0)

    f_title = font(54, 800)
    draw_segments(d, (MARGIN, top + 38), title_segments, f_title)

    d.text((MARGIN, top + 118), subtitle, font=font(25, 500), fill=MUTED, anchor="la")

    # Brand lockup, top right
    mark = brand_mark(34)
    f_brand = font(26, 750)
    bw = f_brand.getlength("CurrenSee")
    total = 34 + 11 + bw
    bx = CANVAS_W - MARGIN - total
    by = top + 1
    canvas.alpha_composite(mark, (round(bx), by))
    d.text((bx + 45, by + 17), "CurrenSee", font=f_brand, fill=(238, 234, 224), anchor="lm")


SHOWCASES = [
    {
        "out": "core_experience.jpg",
        "eyebrow": "CORE EXPERIENCE",
        "title": [("Welcome to ", WHITE), ("CurrenSee", GOLD_LIGHT)],
        "subtitle": "Onboarding, authentication and your home dashboard",
        "phones": [
            ("01_onboarding.jpg", "Onboarding"),
            ("02_login.jpg", "Login"),
            ("03_home.jpg", "Home Dashboard"),
        ],
    },
    {
        "out": "currency_tools.jpg",
        "eyebrow": "CURRENCY TOOLS",
        "title": [("Convert & ", WHITE), ("explore", GOLD_LIGHT), (" rates", WHITE)],
        "subtitle": "Real-time converter, 339+ currency list and 30-day trend insights",
        "phones": [
            ("04_converter.jpg", "Currency Converter"),
            ("05_currency_list.jpg", "Currency List (339+)"),
            ("06_exchange_rate_info.jpg", "Exchange Rate Info"),
        ],
    },
    {
        "out": "alerts_insights.jpg",
        "eyebrow": "ALERTS & INSIGHTS",
        "title": [("Never miss a ", WHITE), ("rate move", GOLD_LIGHT)],
        "subtitle": "PDF rate history reports, automated 15-minute alerts and live notifications",
        "phones": [
            ("07_pdf_report.jpg", "Rate History PDF"),
            ("08_rate_alerts.jpg", "Rate Alerts"),
            ("09_notifications.jpg", "Notifications"),
        ],
    },
    {
        "out": "news_community.jpg",
        "eyebrow": "NEWS & COMMUNITY",
        "title": [("Stay informed, ", WHITE), ("stay connected", GOLD_LIGHT)],
        "subtitle": "Currency news, community reviews and the help center",
        "phones": [
            ("10_news_trends.jpg", "News & Market Trends"),
            ("11_reviews.jpg", "User Reviews"),
            ("12_help_support.jpg", "Help & Support"),
        ],
    },
    {
        "out": "themes.jpg",
        "eyebrow": "LIGHT & DARK MODE",
        "title": [("Beautiful in ", WHITE), ("every theme", GOLD_LIGHT)],
        "subtitle": "The same polished experience in Light and Dark mode",
        "phones": [
            ("13_profile_light.jpg", "Profile — Light Mode"),
            ("14_profile_dark.jpg", "Profile — Dark Mode"),
        ],
    },
]


def build_showcase(spec: dict) -> None:
    w, h = CANVAS_W, CANVAS_H
    bg = make_background(
        w,
        h,
        glows=[
            (800, 540, 660, 480, GOLD_DEEP, 26),
            (160, 130, 420, 300, GOLD, 12),
            (1540, 1000, 430, 320, GOLD_DEEP, 18),
        ],
    )
    draw_showcase_header(bg, spec["eyebrow"], spec["title"], spec["subtitle"])

    screen_w = 360
    ow, oh = phone_outer_size(screen_w)
    phones = spec["phones"]
    x0s = [120, 607, 1094] if len(phones) == 3 else [327, 887]
    y0 = 254

    for x0 in x0s:
        add_glow(bg, x0 + ow // 2, y0 + oh // 2, ow * 0.74, oh * 0.56, GOLD, 22)

    for x0, (filename, caption) in zip(x0s, phones):
        add_shadow(bg, (x0, y0 + 10, x0 + ow, y0 + oh), radius=PHONE_RADIUS, blur=40, offset=(0, 24), alpha=185)
        phone = render_phone(RAW / filename, screen_w)
        paste_phone(bg, phone, x0, y0)
        draw_caption(bg, x0 + ow // 2, 1032, caption)

    save_jpg(bg, OUT / spec["out"])


# ---------------------------------------------------------------------------
# Hero banner
# ---------------------------------------------------------------------------
def build_banner() -> None:
    w, h = 1600, 840
    bg = make_background(
        w,
        h,
        glows=[
            (1262, 410, 400, 430, GOLD, 64),
            (1262, 420, 690, 640, GOLD_DEEP, 26),
            (120, 80, 420, 300, GOLD, 13),
            (1540, 820, 380, 300, GOLD_DEEP, 22),
        ],
    )

    # Decorative orbit rings behind the phone
    draw_ellipse_ring(bg, 1262, 410, 335, 360, (199, 167, 41, 46), 1.2)
    draw_ellipse_ring(bg, 1262, 410, 408, 438, (199, 167, 41, 28), 1.2)

    d = ImageDraw.Draw(bg)
    line = rounded_layer(30, 4, 2, fill=(*GOLD, 255))
    bg.alpha_composite(line, (96, 116))
    draw_text(d, (140, 107), "CURRENCY CONVERTER & RATE ALERTS", font(18, 800), GOLD, tracking=3.0)

    # Headline
    draw_segments(d, (90, 140), [("Curren", WHITE), ("See", GOLD_LIGHT)], font(128, 800))

    # Tagline
    tag_font = font(28, 500)
    d.text(
        (96, 348),
        "Live exchange rates, instant conversion and smart",
        font=tag_font,
        fill=SOFT_WHITE,
        anchor="la",
    )
    d.text(
        (96, 392),
        "rate alerts — wrapped in a crafted gold theme.",
        font=tag_font,
        fill=SOFT_WHITE,
        anchor="la",
    )

    # Feature pills
    pill_font = font(20, 650)
    pills = ["339+ Currencies", "15-min Alerts", "PDF Reports", "Light & Dark"]
    x, y, ph = 96, 464, 48
    for label in pills:
        pw = round(20 + 7 + 10 + pill_font.getlength(label) + 22)
        layer = rounded_layer(
            pw, ph, ph // 2, fill=(255, 255, 255, 12), outline=(199, 167, 41, 112), width=1.3
        )
        bg.alpha_composite(layer, (x, y))
        d = ImageDraw.Draw(bg)
        cy = y + ph / 2
        d.ellipse([x + 20, cy - 3.5, x + 27, cy + 3.5], fill=GOLD)
        d.text((x + 37, cy - 1), label, font=pill_font, fill=(240, 235, 222), anchor="lm")
        x += pw + 14

    # Divider
    div = Image.new("RGBA", (690, 1), (0, 0, 0, 0))
    ImageDraw.Draw(div).line([(0, 0), (690, 0)], fill=(255, 255, 255, 28), width=1)
    bg.alpha_composite(div, (96, 556))

    # Stats row
    stats = [
        ("339+", "Currencies"),
        ("15 min", "Rate alert checks"),
        ("30 days", "Rate history"),
    ]
    f_num, f_lab = font(40, 800), font(18, 600)
    for (num, lab), sx in zip(stats, [96, 330, 574]):
        d.text((sx, 580), num, font=f_num, fill=WHITE, anchor="la")
        d.text((sx, 636), lab, font=f_lab, fill=DIM, anchor="la")

    # Tech line
    draw_text(
        d,
        (96, 732),
        "BUILT WITH  FLUTTER  ·  FIREBASE  ·  ANDROID",
        font(16, 700),
        (132, 127, 118),
        tracking=2.2,
    )

    # Main phone
    screen_w = 332
    ow, oh = phone_outer_size(screen_w)
    px0 = 1262 - ow // 2
    py0 = 74
    add_shadow(bg, (px0, py0 + 8, px0 + ow, py0 + oh), radius=PHONE_RADIUS, blur=44, offset=(0, 26), alpha=205)
    paste_phone(bg, render_phone(RAW / "03_home.jpg", screen_w), px0, py0)

    # Floating card: live conversion
    cx, cy, cw, chh = 812, 140, 292, 112
    add_shadow(bg, (cx, cy, cx + cw, cy + chh), radius=24, blur=26, offset=(0, 14), alpha=150)
    bg.alpha_composite(
        rounded_layer(cw, chh, 24, fill=(23, 23, 27, 246), outline=(255, 255, 255, 32), width=1.2),
        (cx, cy),
    )
    d = ImageDraw.Draw(bg)
    d.text((cx + 24, cy + 17), "USD  →  PKR", font=font(19, 650), fill=(164, 159, 148), anchor="la")
    d.text((cx + 24, cy + 42), "276.13", font=font(40, 800), fill=WHITE, anchor="la")
    pct = "+0.42%"
    f_pct = font(18, 700)
    pw = round(f_pct.getlength(pct) + 24)
    phh = 32
    px, py = cx + cw - 22 - pw, cy + 58
    bg.alpha_composite(
        rounded_layer(pw, phh, phh // 2, fill=(52, 211, 153, 28), outline=(52, 211, 153, 72), width=1.1),
        (px, py),
    )
    d.text((px + pw / 2, py + phh / 2 - 1), pct, font=f_pct, fill=GREEN, anchor="mm")

    # Floating card: automated alerts
    ax, ay, aw, ah = 752, 596, 356, 92
    add_shadow(bg, (ax, ay, ax + aw, ay + ah), radius=24, blur=26, offset=(0, 14), alpha=150)
    bg.alpha_composite(
        rounded_layer(aw, ah, 24, fill=(23, 23, 27, 246), outline=(255, 255, 255, 32), width=1.2),
        (ax, ay),
    )
    badge = rounded_layer(54, 54, 17, fill=(*GOLD, 255))
    bg.alpha_composite(badge, (ax + 20, ay + (ah - 54) // 2))
    d = ImageDraw.Draw(bg)
    d.text((ax + 47, ay + ah // 2 - 1), "15m", font=font(18, 800), fill=(24, 20, 8), anchor="mm")
    d.text((ax + 92, ay + 17), "Auto Rate Alerts", font=font(22, 750), fill=WHITE, anchor="la")
    d.text((ax + 92, ay + 50), "6 currencies · every 15 min", font=font(16, 550), fill=DIM, anchor="la")

    save_jpg(bg, OUT / "banner.jpg")


# ---------------------------------------------------------------------------
# Design system palette card
# ---------------------------------------------------------------------------
def build_palette() -> None:
    w, h = 1600, 560
    bg = make_background(
        w,
        h,
        glows=[
            (800, 330, 720, 340, GOLD_DEEP, 24),
            (1520, 60, 360, 240, GOLD, 12),
        ],
    )
    d = ImageDraw.Draw(bg)
    top = 54
    line = rounded_layer(30, 4, 2, fill=(*GOLD, 255))
    bg.alpha_composite(line, (MARGIN, top + 9))
    draw_text(d, (MARGIN + 44, top), "DESIGN SYSTEM", font(18, 800), GOLD, tracking=3.0)

    draw_segments(
        d, (MARGIN, top + 36), [("A palette in ", WHITE), ("gold", GOLD_LIGHT)], font(50, 800)
    )
    d.text(
        (MARGIN, top + 112),
        "Brand colors defined in lib/Constants/Constants.dart",
        font=font(24, 500),
        fill=MUTED,
        anchor="la",
    )

    mark = brand_mark(34)
    f_brand = font(26, 750)
    bw = f_brand.getlength("CurrenSee")
    bx = w - MARGIN - (34 + 11 + bw)
    by = top + 1
    bg.alpha_composite(mark, (round(bx), by))
    d.text((bx + 45, by + 17), "CurrenSee", font=f_brand, fill=(238, 234, 224), anchor="lm")

    swatches = [
        ("gold", "Primary Gold", "#C7A729", (199, 167, 41)),
        ("goldDark", "Gold Dark", "#B8941F", (184, 148, 31)),
        ("goldLight", "Gold Light", "#D4B84A", (212, 184, 74)),
        ("lightBg", "Light Background", "#F5F0E8", (245, 240, 232)),
        ("darkBg", "Dark Background", "#0D0D0D", (13, 13, 13)),
        ("darkCard", "Dark Card", "#1E1E1E", (30, 30, 30)),
    ]
    gap = 18
    card_w = (w - 2 * MARGIN - gap * (len(swatches) - 1)) // len(swatches)
    card_h, y = 228, 244

    for i, (token, label, hex_value, color) in enumerate(swatches):
        x = MARGIN + i * (card_w + gap)
        add_shadow(bg, (x, y, x + card_w, y + card_h), radius=22, blur=20, offset=(0, 10), alpha=115)
        card = rounded_layer(
            card_w, card_h, 22, fill=(22, 22, 26, 246), outline=(255, 255, 255, 26), width=1.2
        )
        bg.alpha_composite(card, (x, y))
        block = rounded_layer(
            card_w - 20, 112, 14, fill=(*color, 255), outline=(255, 255, 255, 38), width=1.1
        )
        bg.alpha_composite(block, (x + 10, y + 10))
        d = ImageDraw.Draw(bg)
        d.text((x + 18, y + 134), label, font=font(19, 750), fill=WHITE, anchor="la")
        d.text((x + 18, y + 163), hex_value, font=font(17, 650), fill=GOLD_LIGHT, anchor="la")
        d.text((x + 18, y + 190), token, font=font(15, 550), fill=DIM, anchor="la")

    save_jpg(bg, OUT / "palette.jpg")


def save_jpg(img: Image.Image, path: Path, quality: int = 93) -> None:
    img.convert("RGB").save(
        path, "JPEG", quality=quality, subsampling=0, optimize=True, progressive=True
    )
    print(f"  wrote {path.relative_to(ROOT)}  ({path.stat().st_size / 1024:.0f} KB)")


def main() -> None:
    ensure_font()
    if not RAW.is_dir():
        raise SystemExit(f"Raw screenshots folder not found: {RAW}")
    print("Generating banner…")
    build_banner()
    for spec in SHOWCASES:
        print(f"Generating {spec['out']}…")
        build_showcase(spec)
    print("Generating palette…")
    build_palette()
    print("Done.")


if __name__ == "__main__":
    main()

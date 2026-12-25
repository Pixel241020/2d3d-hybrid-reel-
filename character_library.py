#!/usr/bin/env python3
"""Reusable Low-Poly Character & Expression Pose Library Loader.

Baked into `hybrid-2d3d-reel-animation` so every Reel can seamlessly load any of
the 6 default low-poly characters' turnaround views (`front`, `side`, `back`,
`seated`) OR expression poses (`wave`, `laugh`, `shock`, `angry`, `think`, `run`),
strip the neutral `#D9D9D9` studio backdrop via border-connected floodfill
(preserving white shirts & silver hair!), remove studio floor strips, apply
scene-matched 2.5D ambient tint + directional light-wrap, and ground them with
contact AO + directional cast shadows.
"""

from __future__ import annotations

from collections import deque
from pathlib import Path
from typing import Literal

from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter

SKILL_ROOT = Path(__file__).resolve().parent.parent
CHAR_DIR = SKILL_ROOT / "assets" / "characters"
EXPR_DIR = SKILL_ROOT / "assets" / "expressions"

CHARACTER_IDS = (
    "indian_man_white_shirt",
    "indian_woman_kurta",
    "indian_boy_kid",
    "indian_uncle_glasses",
    "indian_grandmother_saree",
    "city_officer_guard",
)

TURNAROUND_FILES = {
    "indian_man_white_shirt": "indian_man_white_shirt.png",
    "indian_woman_kurta": "indian_woman_kurta.jpg",
    "indian_boy_kid": "indian_boy_kid.jpg",
    "indian_uncle_glasses": "indian_uncle_glasses.jpg",
    "indian_grandmother_saree": "indian_grandmother_saree.jpg",
    "city_officer_guard": "city_officer_guard.jpg",
}

POSE_GRID: dict[str, tuple[int, int]] = {
    "wave": (0, 0),
    "laugh": (0, 1),
    "shock": (0, 2),
    "angry": (1, 0),
    "think": (1, 1),
    "run": (1, 2),
}

# Tighter tolerances preserve white shirts and silver hair on floodfill.
_CHAR_TOL: dict[str, float] = {
    "indian_man_white_shirt": 12.0,
    "indian_woman_kurta": 22.0,
    "indian_boy_kid": 22.0,
    "indian_uncle_glasses": 21.0,
    "indian_grandmother_saree": 12.0,
    "city_officer_guard": 21.0,
}

_TURNAROUND_RANGES: dict[str, list[tuple[float, float]]] = {
    "indian_man_white_shirt": [(0.02, 0.275), (0.278, 0.505), (0.520, 0.748), (0.750, 0.990)],
    "indian_woman_kurta": [(0.025, 0.258), (0.259, 0.478), (0.492, 0.718), (0.722, 0.985)],
    "indian_boy_kid": [(0.025, 0.258), (0.268, 0.480), (0.492, 0.718), (0.722, 0.985)],
    "indian_uncle_glasses": [(0.025, 0.258), (0.268, 0.478), (0.492, 0.712), (0.716, 0.985)],
    "indian_grandmother_saree": [(0.025, 0.258), (0.260, 0.478), (0.492, 0.718), (0.722, 0.985)],
    "city_officer_guard": [(0.025, 0.258), (0.262, 0.492), (0.494, 0.718), (0.722, 0.985)],
}


def _estimate_bg(img: Image.Image) -> tuple[int, int, int]:
    px = img.load()
    w, h = img.size
    samples = [
        px[x, y][:3]
        for y in (4, 10, h - 10, h - 4)
        for x in range(8, w - 8, max(1, w // 20))
    ]
    rs = sorted(c[0] for c in samples)
    gs = sorted(c[1] for c in samples)
    bs = sorted(c[2] for c in samples)
    mid = len(samples) // 2
    return (rs[mid], gs[mid], bs[mid])


def _dist(a: tuple[int, int, int], b: tuple[int, int, int]) -> float:
    return ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2) ** 0.5


def cutout_studio_bg(panel: Image.Image, tol: float = 18.0, strip_floor: bool = True) -> Image.Image:
    """Remove neutral `#D9D9D9` studio backdrop via border-connected floodfill
    plus optional bottom-floor shadow strip cleanup."""
    rgba = panel.convert("RGBA")
    bg = _estimate_bg(panel.convert("RGB"))
    w, h = rgba.size
    px = rgba.load()
    vis = bytearray(w * h)
    q: deque[tuple[int, int]] = deque()

    def is_bg(rgb: tuple[int, int, int]) -> bool:
        r, g, b = rgb
        chroma = max(r, g, b) - min(r, g, b)
        return chroma <= 12 and _dist(rgb, bg) <= tol

    def push(x: int, y: int) -> None:
        if x < 0 or x >= w or y < 0 or y >= h:
            return
        idx = y * w + x
        if vis[idx]:
            return
        if is_bg(px[x, y][:3]):
            vis[idx] = 1
            q.append((x, y))

    for x in range(w):
        push(x, 0)
        push(x, h - 1)
    for y in range(h):
        push(0, y)
        push(w - 1, y)

    while q:
        cx, cy = q.popleft()
        r, g, b, _ = px[cx, cy]
        px[cx, cy] = (r, g, b, 0)
        push(cx - 1, cy)
        push(cx + 1, cy)
        push(cx, cy - 1)
        push(cx, cy + 1)

    if strip_floor:
        y_start = int(h * 0.82)
        fvis = bytearray(w * h)
        fq: deque[tuple[int, int]] = deque()

        def is_floor(r: int, g: int, b: int, a: int) -> bool:
            if a == 0:
                return False
            chroma = max(r, g, b) - min(r, g, b)
            lum = 0.299 * r + 0.587 * g + 0.114 * b
            return chroma <= 12 and 100 <= lum <= 232

        def fpush(x: int, y: int) -> None:
            if x < 0 or x >= w or y < y_start or y >= h:
                return
            idx = y * w + x
            if fvis[idx]:
                return
            r, g, b, a = px[x, y]
            if a == 0 or is_floor(r, g, b, a):
                fvis[idx] = 1
                fq.append((x, y))

        for y in range(y_start, h):
            fpush(0, y)
            fpush(w - 1, y)
        for x in range(w):
            fpush(x, y_start)
            fpush(x, h - 1)

        while fq:
            cx, cy = fq.popleft()
            r, g, b, a = px[cx, cy]
            if a > 0 and is_floor(r, g, b, a):
                px[cx, cy] = (r, g, b, 0)
            fpush(cx - 1, cy)
            fpush(cx + 1, cy)
            fpush(cx, cy - 1)
            fpush(cx, cy + 1)

    # Soft 0.55px edge feather preserving solid interior
    alpha = rgba.split()[3]
    alpha_soft = alpha.filter(ImageFilter.GaussianBlur(radius=0.55))
    ap, sp = alpha.load(), alpha_soft.load()
    for y in range(h):
        for x in range(w):
            if ap[x, y] == 255 and sp[x, y] > 210:
                sp[x, y] = 255
    rgba.putalpha(alpha_soft)

    bbox = rgba.split()[3].point(lambda v: 255 if v > 40 else 0).getbbox()
    if bbox:
        rgba = rgba.crop((max(0, bbox[0] - 5), max(0, bbox[1] - 5), min(w, bbox[2] + 5), min(h, bbox[3] + 5)))
    return rgba


def load_turnaround_sprite(
    char_id: str,
    view: Literal["front", "side", "back", "seated", "side_left"] = "front",
) -> Image.Image:
    """Load and cut out a turnaround view for any saved cast member."""
    src = CHAR_DIR / TURNAROUND_FILES[char_id]
    im = Image.open(src).convert("RGB")
    if im.width > 1400:
        im = im.resize((1400, int(im.height * 1400 / im.width)), Image.Resampling.LANCZOS)
    v_idx = {"front": 0, "side": 1, "side_left": 1, "back": 2, "seated": 3}[view]
    fx0, fx1 = _TURNAROUND_RANGES[char_id][v_idx]
    panel = im.crop((int(im.width * fx0), 0, int(im.width * fx1), im.height))
    spr = cutout_studio_bg(panel, tol=_CHAR_TOL.get(char_id, 18.0))
    return spr.transpose(Image.Transpose.FLIP_LEFT_RIGHT) if view == "side_left" else spr


def load_expression_sprite(
    char_id: str,
    pose: Literal["wave", "laugh", "shock", "angry", "think", "run"] = "wave",
    flip_x: bool = False,
) -> Image.Image:
    """Load and cut out one of the 6 full-body expression poses from `assets/expressions/`."""
    src = EXPR_DIR / f"{char_id}_expressions.jpg"
    im = Image.open(src).convert("RGB")
    row, col = POSE_GRID[pose]
    cw, ch = im.width / 3.0, im.height / 2.0
    panel = im.crop((int(col * cw), int(row * ch), int((col + 1) * cw), int((row + 1) * ch)))
    spr = cutout_studio_bg(panel, tol=_CHAR_TOL.get(char_id, 18.0))
    return spr.transpose(Image.Transpose.FLIP_LEFT_RIGHT) if flip_x else spr


def blend_sprite_for_scene(
    spr: Image.Image,
    ambient_rgb: tuple[int, int, int] = (252, 236, 214),
    rim_rgb: tuple[int, int, int] = (255, 224, 158),
    rim_side: Literal["left", "right"] = "left",
    rim_strength: float = 0.30,
    ambient_mix: float = 0.16,
) -> Image.Image:
    """Match a low-poly cutout sprite to a sunlit golden-hour, overcast, or night scene."""
    rgba = spr.convert("RGBA")
    w, h = rgba.size
    r, g, b, a = rgba.split()
    ar, ag, ab = ambient_rgb
    keep = 1.0 - ambient_mix
    r = r.point(lambda v: int(v * keep + (v * ar / 255.0) * ambient_mix))
    g = g.point(lambda v: int(v * keep + (v * ag / 255.0) * ambient_mix))
    b = b.point(lambda v: int(v * keep + (v * ab / 255.0) * ambient_mix))
    tinted = Image.merge("RGBA", (r, g, b, a))

    wrap = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    wd = ImageDraw.Draw(wrap)
    span = max(1, int(w * 0.46))
    for i in range(span):
        t = 1.0 - i / span
        alpha = int((t ** 2.1) * 90 * rim_strength)
        x = i if rim_side == "left" else w - 1 - i
        wd.line([(x, 0), (x, h)], fill=(*rim_rgb, alpha))
    wrap.putalpha(ImageChops.multiply(wrap.split()[3], a))
    comp = Image.alpha_composite(tinted, wrap)

    rgb = ImageEnhance.Color(comp.convert("RGB")).enhance(1.05)
    rgb = ImageEnhance.Contrast(rgb).enhance(1.03)
    out = rgb.convert("RGBA")
    out.putalpha(a)
    return out


def paste_grounded_character(
    canvas: Image.Image,
    spr: Image.Image,
    foot_x: float,
    foot_y: float,
    target_h: float,
    sx: float = 1.0,
    sy: float = 1.0,
    tilt_deg: float = 0.0,
    lift: float = 0.0,
    sun_dx: float = 0.55,
    shadow_rgb: tuple[int, int, int] = (54, 34, 24),
) -> Image.Image:
    """Paste a character sprite with tight contact AO + feathered directional shadow."""
    scale = target_h / max(1, spr.height)
    nw = max(4, int(spr.width * scale * sx))
    nh = max(4, int(spr.height * scale * sy))
    rspr = spr.resize((nw, nh), Image.Resampling.LANCZOS)

    lift_f = max(0.28, 1.0 - lift / 260.0)
    sh = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    w_ref = nw / max(0.5, sx)

    sh_rx = w_ref * 0.62 * (0.85 + 0.15 * lift_f)
    sh_ry = max(8.0, w_ref * 0.16 * lift_f)
    sh_cx = foot_x + w_ref * sun_dx * 0.36 + lift * 0.14
    sh_cy = foot_y + sh_ry * 0.28
    sd.ellipse([sh_cx - sh_rx, sh_cy - sh_ry, sh_cx + sh_rx, sh_cy + sh_ry], fill=(*shadow_rgb, int(68 * lift_f)))

    ao_rx = w_ref * 0.42 * lift_f
    ao_ry = max(5.0, w_ref * 0.105 * lift_f)
    sd.ellipse([foot_x - ao_rx, foot_y - ao_ry * 0.7, foot_x + ao_rx, foot_y + ao_ry * 0.9], fill=(*shadow_rgb, int(115 * lift_f)))
    sh = sh.filter(ImageFilter.GaussianBlur(radius=4.5 + lift * 0.025))
    out = Image.alpha_composite(canvas, sh)

    if abs(tilt_deg) > 0.2:
        rspr = rspr.rotate(tilt_deg, resample=Image.Resampling.BICUBIC, expand=True)
    out.paste(rspr, (int(foot_x - rspr.width / 2), int(foot_y - lift - rspr.height + 6)), rspr)
    return out

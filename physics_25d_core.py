#!/usr/bin/env python3
"""Reusable 2.5D Blending & Real Physics Core for Hybrid 2D-on-3D Reels.

Provides drop-in primitives matching the unified v3 pipeline:
- Spring1D: Mass-spring-damper 1D oscillator for camera recoil, squash/stretch,
  head lag, coat sway, and spring-damped UI/Polaroid reveals.
- ClayParticle / ShockRing / DustPuff: Ballistic debris with gravity, drag,
  spin, ground restitution bounce, friction, ripples, and velocity-stretched sparks.
- PhysicsWorld: Fixed-timestep simulator managing camera rig, character secondary
  motion, recoil hop, hanging pendulum props, hit-stop freezes, and impact bursts.
- 2.5D Compositing Helpers: apply_25d_lighting, make_ground_shadow, draw_contact_ao,
  make_mist_strip, make_fg_foliage_layer, draw_physics_fx.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

from PIL import Image, ImageChops, ImageDraw, ImageFilter


class Spring1D:
    """Mass-spring-damper 1D oscillator: x'' = -k*(x - target) - c*x'."""

    def __init__(self, value: float = 0.0, stiffness: float = 180.0, damping: float = 16.0):
        self.x = value
        self.v = 0.0
        self.target = value
        self.k = stiffness
        self.c = damping

    def impulse(self, dv: float) -> None:
        self.v += dv

    def step(self, dt: float) -> float:
        a = -self.k * (self.x - self.target) - self.c * self.v
        self.v += a * dt
        self.x += self.v * dt
        return self.x


@dataclass
class ClayParticle:
    x: float
    y: float
    vx: float
    vy: float
    angle: float
    omega: float
    radius: float
    ground_y: float
    age: float = 0.0
    life: float = 1.6
    bounces: int = 0
    kind: str = "clay"  # "clay", "spark", "water"
    color: tuple[int, int, int] = (98, 66, 44)


@dataclass
class ShockRing:
    x: float
    y: float
    r: float
    max_r: float
    age: float
    life: float
    color: tuple[int, int, int]
    width: int = 7
    squashed_y: float = 0.35


@dataclass
class DustPuff:
    x: float
    y: float
    vx: float
    vy: float
    r: float
    grow: float
    age: float
    life: float
    color: tuple[int, int, int]


class PhysicsWorld:
    """Fixed-timestep physics coordinator for 2.5D animated Reel shots."""

    def __init__(self, seed: int = 19, gravity: float = 2050.0):
        self.rng = random.Random(seed)
        self.gravity = gravity

        # Camera mass-spring-damper rig
        self.cam_x = Spring1D(0.0, stiffness=260.0, damping=18.0)
        self.cam_y = Spring1D(0.0, stiffness=260.0, damping=18.0)
        self.cam_zoom = Spring1D(0.0, stiffness=180.0, damping=14.0)
        self.cam_roll = Spring1D(0.0, stiffness=210.0, damping=15.0)

        # Character squash-and-stretch & secondary follow-through
        self.body_sx = Spring1D(1.0, stiffness=340.0, damping=19.0)
        self.body_sy = Spring1D(1.0, stiffness=340.0, damping=19.0)
        self.head_lag_deg = Spring1D(0.0, stiffness=190.0, damping=12.0)
        self.coat_sway = Spring1D(0.0, stiffness=120.0, damping=9.0)

        # Recoil hop kinematics
        self.hop_y = 0.0
        self.hop_vy = 0.0
        self.hop_active = False

        # Pendulum prop (hanging lantern / sign)
        self.pendulum_theta = 0.08
        self.pendulum_omega = 0.0

        # Active FX pools & impact timers
        self.particles: list[ClayParticle] = []
        self.rings: list[ShockRing] = []
        self.puffs: list[DustPuff] = []
        self.hitstop_timer = 0.0
        self.flash_timer = 0.0

    def trigger_ground_impact(
        self,
        x: float,
        y: float,
        ground_y: float = 1270.0,
        power: float = 1.0,
        hitstop: float = 0.075,
        debris_color: tuple[int, int, int] = (96, 66, 46),
        water_spray: bool = True,
    ) -> None:
        self.hitstop_timer = hitstop
        self.cam_y.impulse(280.0 * power)
        self.cam_x.impulse(self.rng.uniform(-140.0, 140.0) * power)
        self.cam_zoom.impulse(0.32 * power)
        self.cam_roll.impulse(self.rng.uniform(-9.0, 9.0) * power)

        self.body_sx.x = 1.15
        self.body_sy.x = 0.85
        self.head_lag_deg.impulse(195.0 * power)
        self.coat_sway.impulse(240.0 * power)

        self.rings.append(ShockRing(x, y + 10, 18, 175 * power, 0.0, 0.36, (218, 176, 128), width=7, squashed_y=0.34))
        for _ in range(9):
            self.puffs.append(DustPuff(
                x + self.rng.uniform(-24, 24), y + self.rng.uniform(-10, 10),
                self.rng.uniform(-190, 110), self.rng.uniform(-110, -25),
                self.rng.uniform(14, 28), 75.0, 0.0, self.rng.uniform(0.45, 0.72),
                (min(255, debris_color[0] + 50), min(255, debris_color[1] + 48), min(255, debris_color[2] + 42)),
            ))

        for _ in range(22):
            ang = self.rng.uniform(math.radians(195), math.radians(338))
            spd = self.rng.uniform(340, 860) * power
            cv = self.rng.randint(-14, 16)
            self.particles.append(ClayParticle(
                x=x + self.rng.uniform(-18, 20), y=y + self.rng.uniform(-12, 8),
                vx=math.cos(ang) * spd - 90, vy=math.sin(ang) * spd - 160,
                angle=self.rng.uniform(0, math.tau), omega=self.rng.uniform(-16, 16),
                radius=self.rng.uniform(7, 17), ground_y=ground_y + self.rng.uniform(-35, 85),
                life=self.rng.uniform(0.95, 1.45), kind="clay",
                color=(max(30, debris_color[0] + cv), max(25, debris_color[1] + cv), max(20, debris_color[2] + cv)),
            ))

        if water_spray:
            for _ in range(14):
                ang = self.rng.uniform(math.radians(200), math.radians(345))
                spd = self.rng.uniform(420, 960) * power
                self.particles.append(ClayParticle(
                    x=x + self.rng.uniform(-12, 12), y=y - 6,
                    vx=math.cos(ang) * spd, vy=math.sin(ang) * spd - 120,
                    angle=0.0, omega=0.0, radius=self.rng.uniform(3.5, 6.5),
                    ground_y=ground_y + self.rng.uniform(-25, 65),
                    life=self.rng.uniform(0.65, 1.05), kind="water", color=(188, 206, 224),
                ))

    def trigger_recoil_spark(
        self,
        x: float,
        y: float,
        ground_y: float = 1295.0,
        hop_vy: float = -560.0,
        hitstop: float = 0.12,
    ) -> None:
        self.hitstop_timer = hitstop
        self.flash_timer = 0.24
        self.cam_y.impulse(-420.0)
        self.cam_x.impulse(290.0)
        self.cam_zoom.impulse(0.62)
        self.cam_roll.impulse(-22.0)

        self.hop_active = True
        self.hop_vy = hop_vy
        self.body_sx.x = 0.86
        self.body_sy.x = 1.18
        self.head_lag_deg.impulse(-320.0)
        self.coat_sway.impulse(-360.0)

        self.rings.append(ShockRing(x, y, 12, 230, 0.0, 0.28, (255, 250, 220), width=11, squashed_y=1.0))
        self.rings.append(ShockRing(x, y, 20, 310, 0.0, 0.42, (255, 198, 92), width=6, squashed_y=1.0))
        for _ in range(30):
            ang = self.rng.uniform(0, math.tau)
            spd = self.rng.uniform(480, 1180)
            self.particles.append(ClayParticle(
                x=x, y=y, vx=math.cos(ang) * spd, vy=math.sin(ang) * spd - 220,
                angle=0.0, omega=0.0, radius=self.rng.uniform(3.5, 7.5),
                ground_y=ground_y + self.rng.uniform(-20, 40),
                life=self.rng.uniform(0.32, 0.65), kind="spark",
                color=(255, self.rng.randint(200, 248), self.rng.randint(92, 185)),
            ))

    def step(self, t: float, dt: float) -> None:
        self.hitstop_timer = max(0.0, self.hitstop_timer - dt)
        self.flash_timer = max(0.0, self.flash_timer - dt)

        for sp in (self.cam_x, self.cam_y, self.cam_zoom, self.cam_roll, self.body_sx, self.body_sy, self.head_lag_deg, self.coat_sway):
            sp.step(dt)

        if self.hop_active:
            self.hop_vy += (self.gravity * 1.1) * dt
            self.hop_y += self.hop_vy * dt
            if self.hop_y >= 0.0:
                self.hop_y = 0.0
                self.hop_vy = 0.0
                self.hop_active = False
                self.body_sx.x = 1.16
                self.body_sy.x = 0.85
                self.cam_y.impulse(170.0)
                self.coat_sway.impulse(180.0)

        wind_torque = 0.55 * math.sin(t * 2.1) + 0.25 * math.sin(t * 5.3)
        alpha = -14.5 * math.sin(self.pendulum_theta) - 0.85 * self.pendulum_omega + wind_torque
        self.pendulum_omega += alpha * dt
        self.pendulum_theta += self.pendulum_omega * dt

        if self.hitstop_timer > 0.0:
            return

        alive_p: list[ClayParticle] = []
        for p in self.particles:
            p.age += dt
            if p.age >= p.life:
                continue
            drag = 0.992 if p.kind == "clay" else (0.975 if p.kind == "spark" else 0.988)
            p.vx *= drag
            p.vy = p.vy * drag + (self.gravity * (0.65 if p.kind == "spark" else 1.0)) * dt
            p.x += p.vx * dt
            p.y += p.vy * dt
            p.angle += p.omega * dt
            if p.y + p.radius >= p.ground_y:
                p.y = p.ground_y - p.radius
                if abs(p.vy) > 95 and p.bounces < 2:
                    rest = 0.30 if p.kind == "clay" else (0.48 if p.kind == "spark" else 0.18)
                    p.vy = -p.vy * rest
                    p.vx *= 0.62
                    p.omega *= 0.55
                    p.bounces += 1
                    if p.kind in ("clay", "water") and p.bounces == 1 and p.radius >= 6.0:
                        self.rings.append(ShockRing(p.x, p.ground_y, 5, 38, 0.0, 0.32, (192, 210, 228), width=3, squashed_y=0.30))
                else:
                    p.vy = 0.0
                    p.vx *= 0.80
                    p.omega *= 0.60
            alive_p.append(p)
        self.particles = alive_p

        alive_r: list[ShockRing] = []
        for r in self.rings:
            r.age += dt
            if r.age < r.life:
                ease = 1.0 - (1.0 - r.age / r.life) ** 3
                r.r = r.max_r * ease
                alive_r.append(r)
        self.rings = alive_r

        alive_d: list[DustPuff] = []
        for d in self.puffs:
            d.age += dt
            if d.age < d.life:
                d.x += d.vx * dt
                d.y += d.vy * dt
                d.vx *= 0.94
                d.vy *= 0.94
                d.r += d.grow * dt
                alive_d.append(d)
        self.puffs = alive_d


def apply_25d_lighting(
    sprite: Image.Image,
    ambient_rgb: tuple[float, float, float] = (0.86, 0.89, 0.96),
    key_rgb: tuple[int, int, int] = (255, 198, 108),
    warm_wrap: float = 0.45,
    from_right: bool = True,
    ground_stain_rgb: tuple[int, int, int] | None = (72, 50, 36),
) -> Image.Image:
    """Apply ambient multiply, feathered key-light wrap, rim bloom, boot stain & 0.42px soft edge."""
    sw, sh = sprite.size
    r, g, b, a = sprite.split()
    lit = Image.merge("RGBA", (
        r.point(lambda p: int(p * ambient_rgb[0])),
        g.point(lambda p: int(p * ambient_rgb[1])),
        b.point(lambda p: min(255, int(p * ambient_rgb[2]))),
        a,
    ))

    if warm_wrap > 0.02:
        grad = Image.new("L", (sw, 1), 0)
        gp = grad.load()
        for x in range(sw):
            nx = x / max(1, sw - 1)
            u = max(0.0, ((nx - 0.34) / 0.66) if from_right else ((0.66 - nx) / 0.66))
            gp[x, 0] = int((u ** 1.6) * 255 * warm_wrap)
        wrap_mask = ImageChops.multiply(grad.resize((sw, sh), Image.BILINEAR), a)
        warm = Image.new("RGBA", (sw, sh), (*key_rgb, 0))
        warm.putalpha(wrap_mask.point(lambda p: int(p * 0.50)))
        lit = Image.alpha_composite(lit, warm)

        shift = -max(4, int(sw * 0.015)) if from_right else max(4, int(sw * 0.015))
        edge = ImageChops.subtract(a, ImageChops.offset(a, shift, 0)).filter(ImageFilter.GaussianBlur(radius=max(2.0, sw * 0.011)))
        rim = Image.new("RGBA", (sw, sh), (min(255, key_rgb[0]), min(255, key_rgb[1] + 16), min(255, key_rgb[2] + 20), 0))
        rim.putalpha(edge.point(lambda p: int(p * min(1.0, warm_wrap * 1.4))))
        lit = Image.alpha_composite(lit, rim)

    if ground_stain_rgb is not None:
        mgrad = Image.new("L", (1, sh), 0)
        mp = mgrad.load()
        for y in range(sh):
            frac = y / max(1, sh - 1)
            if frac > 0.83:
                mp[0, y] = int(((frac - 0.83) / 0.17) * 120)
        stain = Image.new("RGBA", (sw, sh), (*ground_stain_rgb, 0))
        stain.putalpha(ImageChops.multiply(mgrad.resize((sw, sh), Image.BILINEAR), a))
        lit = Image.alpha_composite(lit, stain)

    return lit.filter(ImageFilter.GaussianBlur(radius=0.42))


def make_ground_shadow(sprite: Image.Image, shear_x: float = -1.0, scale_y: float = 0.22, opacity: float = 0.46) -> Image.Image:
    sw, sh = sprite.size
    alpha = sprite.split()[3]
    pad = int(abs(shear_x) * sh * scale_y) + 70
    sh_h = max(1, int(sh * scale_y))
    squashed = alpha.resize((sw, sh_h), Image.BILINEAR).transpose(Image.FLIP_TOP_BOTTOM)
    sheared = squashed.transform((sw + pad, sh_h), Image.AFFINE, (1, -shear_x, -max(0, -shear_x * sh_h), 0, 1, 0), resample=Image.BILINEAR)
    canvas = Image.new("RGBA", (sw + pad * 2, sh_h + 60), (0, 0, 0, 0))
    dark = Image.new("RGBA", sheared.size, (18, 22, 34, 0))
    dark.putalpha(sheared.point(lambda p: int(p * opacity)))
    dark = dark.filter(ImageFilter.GaussianBlur(radius=9))
    canvas.paste(dark, (pad // 2, 24), mask=dark)
    return canvas


def draw_contact_ao(canvas: Image.Image, cx: int, cy: int, rx: int, ry: int, alpha: int = 190) -> None:
    ov = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    ImageDraw.Draw(ov).ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(16, 18, 26, alpha))
    canvas.alpha_composite(ov.filter(ImageFilter.GaussianBlur(radius=max(6, ry // 2))))


def make_mist_strip(width: int = 1720, height: int = 260, seed: int = 21) -> Image.Image:
    mist = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    d = ImageDraw.Draw(mist)
    rng = random.Random(seed)
    for _ in range(24):
        px, py = rng.uniform(60, width - 60), rng.uniform(95, height - 55)
        rx, ry = rng.uniform(120, 250), rng.uniform(32, 62)
        d.ellipse([px - rx, py - ry, px + rx, py + ry], fill=(168, 194, 218, rng.randint(10, 24)))
    return mist.filter(ImageFilter.GaussianBlur(radius=30))


def make_fg_foliage_layer(width: int = 1320, height: int = 1920) -> Image.Image:
    fg = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    d = ImageDraw.Draw(fg)
    col = (24, 34, 42, 235)
    for cx, cy, rx, ry in [(40, 1830, 165, 130), (165, 1890, 125, 110), (-10, 1710, 95, 95),
                           (width - 50, 1845, 170, 135), (width - 180, 1900, 130, 105), (width + 10, 1720, 95, 90)]:
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=col)
    return fg.filter(ImageFilter.GaussianBlur(radius=14))


def draw_physics_fx(canvas: Image.Image, phys: PhysicsWorld) -> None:
    ov = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)

    for pf in phys.puffs:
        fade = max(0.0, 1.0 - pf.age / pf.life)
        a = int(115 * fade * fade)
        d.ellipse([pf.x - pf.r, pf.y - pf.r * 0.72, pf.x + pf.r, pf.y + pf.r * 0.72],
                  fill=(pf.color[0], pf.color[1], pf.color[2], a))

    for r in phys.rings:
        fade = max(0.0, 1.0 - r.age / r.life)
        a = int(235 * fade)
        ry = r.r * r.squashed_y
        d.ellipse([r.x - r.r, r.y - ry, r.x + r.r, r.y + ry],
                  outline=(r.color[0], r.color[1], r.color[2], a), width=max(1, int(r.width * fade)))

    for p in phys.particles:
        fade = max(0.0, min(1.0, (p.life - p.age) / 0.25))
        a = int(245 * fade)
        if p.kind == "clay":
            pts = [
                (p.x + math.cos(p.angle + k * (math.tau / 5.0)) * p.radius * (0.78 + 0.28 * ((k % 2) * 2 - 1) * 0.5),
                 p.y + math.sin(p.angle + k * (math.tau / 5.0)) * p.radius * (0.78 + 0.28 * ((k % 2) * 2 - 1) * 0.5))
                for k in range(5)
            ]
            d.polygon(pts, fill=(p.color[0], p.color[1], p.color[2], a), outline=(32, 24, 20, a))
        elif p.kind == "spark":
            d.line([(p.x - p.vx * 0.032, p.y - p.vy * 0.032), (p.x, p.y)],
                   fill=(p.color[0], p.color[1], p.color[2], a), width=max(2, int(p.radius)))
            d.ellipse([p.x - p.radius * 0.65, p.y - p.radius * 0.65, p.x + p.radius * 0.65, p.y + p.radius * 0.65],
                      fill=(255, 255, 240, a))
        else:
            d.line([(p.x - p.vx * 0.018, p.y - p.vy * 0.018), (p.x, p.y)],
                   fill=(p.color[0], p.color[1], p.color[2], int(185 * fade)), width=3)

    canvas.alpha_composite(ov)

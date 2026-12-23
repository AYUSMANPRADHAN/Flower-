from __future__ import annotations

import math
import os
from pathlib import Path

import numpy as np
import pygame


WIDTH, HEIGHT = 1080, 1920
BACKGROUND = (0, 0, 0)
SEED = 17
VIEW_WIDTH = 1.0

FRAME_WIDTH = 720.0
CAMERA_CENTER = (360.0, 712.0)
DENSITY = 1.35

CHAR_SIZE = 6.75
LINE_HEIGHT = 0.90
BOLD = True
CELL_SAMPLES = (3, 5)
CELL_FILL = 0.70
BRIGHTNESS = 1.25
VIVID = 1.08
SHARPNESS = 0.80
GLOW_TINT = 0.28
EDGE_CONTRAST, EDGE_SHARE = 0.07, 0.26
EDGE_FILL = 0.35
EDGE_LIGHT = 1.12
DARKEST_LETTER = 0.030
FONT_NAMES = "consolas,jetbrainsmono,couriernew,dejavusansmono,menlo,monospace"
HUD_SIZE, HUD_MARGIN = 26, 56
USERNAME = "diamondart.dev"
HUD_COLOR = (225, 225, 230)
HUD_DIM = (120, 112, 150)

KNOT = (356.0, 930.0, 0.0)
SPIKES = 84
SPIKE_SPREAD, SPIKE_FLARE, SPIKE_UPRIGHT = 0.95, 0.95, 0.40
SPIKE_OUT = (235.0, 0.42)
SPIKE_LENGTH = (0.62, 1.06)
SPIKE_DEPTH = 0.65
SPIKE_ARCH = 10.0
RIM_PASS, STEM_ROOM = 1.02, 0.78
HEAD_SHARE = 0.88
WHORL_GAP, WHORL_SPACING = 12.0, 1.30
WHORL_FLORETS = 6
WHORL_RADIUS = (7.2, 3.0)
WHORL_LIFT = 0.45
FLORET_SIZE = (3.9, 2.4)
STEM_RADIUS = 1.4
FOOT_DROP, FOOT_SPREAD = (172.0, 204.0), 0.10

CONE_HEIGHT, CONE_TILT = 315.0, 0.30
CONE_RADIUS = (22.0, 262.0)
CONE_FLARE = 0.85
CONE_SKEW = (0.14, 0.4)
RIM_CORNERS, RIM_DEPTH = 6, 0.30
SKIRT, SKIRT_FLARE, SKIRT_CUT = 0.27, 1.5, 0.60
CREASES, CREASE_DEPTH = 12, 0.09

TWINE_TURNS, TWINE_BAND, TWINE_RADIUS = 4, 14.0, 1.7
TWINE_KNOT = (10.0, 4.0, 5.0)
BOW_RINGS = (
    ((0, 0, 0), (-12, -14, 4), (-28, -12, 6), (-27, 2, 6), (-12, 5, 3), (0, 0, 0)),
    ((0, 0, 0), (10, -12, 4), (24, -10, 4), (24, 3, 3), (10, 4, 2), (0, 0, 0)),
)
TWINE_TAILS = (
    ((0, 0, 0), (4, 14, 2), (12, 30, 2), (18, 42, 2)),
    ((0, 0, 0), (22, 26, 0), (60, 78, -4), (120, 140, -8), (200, 186, -10), (262, 196, -12)),
)
TAG_SIZE, TAG_HOLE, TAG_CHAMFER = (42.0, 104.0), 9.0, 9.0
TAG_ANGLE, TAG_YAW = 0.38454, 0.18  # etiketin ipte asılı durduğu açı (radyan)

SWAY, SWAY_LAG = 7.0, 0.006
SWAY_BEND = 2.855993  # başakların rüzgârla eğildiği yön (radyan)
SWAY_FROM, SWAY_FULL, SWAY_DIP = 640.0, 330.0, 0.20
WAVE_SHIFT = 0.727273  # yıldız, koku ve parıltı dalgalarının dizideki yeri
SCENT = 120
SCENT_RISE, SCENT_DRIFT, SCENT_CURL = (130.0, 280.0), 30.0, (8.0, 22.0)
SCENT_SIZE, SCENT_LIGHT = (1.0, 2.5), 1.6
STARS, STAR_LIGHT = 150, 0.38
SMOKE_LIGHT, SMOKE_LINES, SMOKE_REACH = 0.55, (2, 6), 0.16
SMOKE_CLOUDS = (((360.0, 430.0), (250.0, 190.0), 1.0), ((356.0, 780.0), (170.0, 200.0), 0.6))
SMOKE_ANGLE = 4.569589  # sisin kıvrımlarının döndüğü açı (radyan)
HALO_LIGHT = 0.10
SPARKLES = 36
SPARKLE_REACH = (10.0, 26.0)
SPARKLE_WIDTH = 1.0
SPARKLE_RATE = (3, 7)
SPARKLE_LIGHT = 2.6
SPARKLE_SHARPNESS = 7.0

LIGHT = (-0.42, -0.66, 0.62)
KEY_LIGHT, DIFFUSE_WRAP = 1.45, 0.25
KEY_COLOR = (222, 214, 255)
AMBIENT, AMBIENT_COLOR = 0.26, (120, 110, 210)
RIM_LIGHT, RIM_POWER, RIM_COLOR = 0.85, 2.2, (150, 130, 255)
NOOK_RADIUS, NOOK_DEPTH, NOOK_DARK = 7.0, 40.0, 0.72
NOOK_FLOOR = -260.0

FLORET_DEEP, FLORET_BODY, FLORET_LILAC = (64, 42, 168), (124, 88, 232), (206, 162, 255)
FLORET_GLOW, FLORET_LIP = 0.10, 0.30
STEM_COLOR, FOOT_COLOR, STEM_HEAD = (82, 106, 104), (64, 82, 108), (100, 88, 150)
STEM_INSIDE = 0.50
FILM_COLOR, FILM_SHINE = (118, 116, 255), (222, 222, 255)
FILM_ALPHA, FILM_EDGE_ALPHA, FILM_SPEC_ALPHA, FILM_OPAQUE = 0.28, 0.35, 0.40, 0.85
FILM_AMBIENT, FILM_DIFFUSE, FILM_SHEEN = 0.20, 0.28, 0.30
FILM_SPEC, FILM_SHARP, FILM_EDGE = 1.10, 22.0, 0.55
TWINE_COLOR, TAG_COLOR = (118, 120, 236), (170, 174, 236)
GLOW_COLOR = (196, 146, 255)
SCENT_COLOR = (206, 176, 255)
SMOKE_VIOLET, SMOKE_BLUE, HALO_COLOR = (104, 72, 186), (66, 78, 152), (84, 58, 170)
STAR_COLOR = (190, 196, 255)
SPARKLE_COLOR = (244, 238, 255)

LIGHT_RANGE = 3.0
BLOOM_SCALE = 4
BLOOM_RADII = (2, 6, 18)
BLOOM_GAINS = (0.20, 0.20, 0.18)
BLOOM_THRESHOLD = 0.40
BLOOM_CEILING = 1.0
BLOOM_TINT = (0.80, 0.66, 1.0)

NONE_M, SMOKE_M, STAR_M, STEM_M, FLORET_M, WRAP_M, TWINE_M, TAG_M, SCENT_M, SPARK_M = range(10)
WORDS = {
    SMOKE_M: "mist",
    STAR_M: "\u00b7.",
    STEM_M: "stem",
    FLORET_M: "lavender",
    WRAP_M: "cellophane",
    TWINE_M: "twine",
    TAG_M: "bloomwithgrace",
    SCENT_M: "\u00b7*",
    SPARK_M: "*+\u00b7",
}
EDGE_CHARS = "/\\|_-=()[]<>^v~'`\",.:;+*LJTYV7rjilcoxzbdpq"
LUMA = np.array([0.30, 0.59, 0.11], np.float32)
NORMAL, ALBEDO = slice(0, 3), slice(3, 6)
GLOSS, GLOW, DEPTH, NOOK = 6, 7, 8, 9
CHANNELS = 10
TAU = 2 * math.pi
GOLDEN = math.pi * (3 - math.sqrt(5))
SEGMENT = 120


def tone(color) -> np.ndarray:
    return np.array(color, np.float32) / 255.0


def smoothstep(low, high, value):
    t = np.clip((np.asarray(value, np.float32) - low) / (high - low), 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


def mix(first, second, amount) -> np.ndarray:
    return first + (second - first) * np.asarray(amount, np.float32)[..., None]


def unit(vector) -> np.ndarray:
    vector = np.asarray(vector, np.float32)
    return vector / np.maximum(np.linalg.norm(vector, axis=-1, keepdims=True), 1e-6)


def triangle(value):
    return 1 - np.abs(2 * (value % 1.0) - 1)


def spline(points, t: np.ndarray) -> np.ndarray:
    points = np.asarray(points, np.float32)
    padded = np.concatenate([2 * points[:1] - points[1:2], points, 2 * points[-1:] - points[-2:-1]])
    place = np.clip(t, 0.0, 1.0) * (len(points) - 1)
    index = np.minimum(place.astype(np.int64), len(points) - 2)
    f = (place - index).astype(np.float32).reshape(-1, *[1] * (points.ndim - 1))
    a, b, c, d = (padded[index + k] for k in range(4))
    return 0.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3)


def arc_resample(points, step: float):
    dense = spline(points, np.linspace(0, 1, SEGMENT * (len(points) - 1) + 1))
    length = np.concatenate([[0.0], np.cumsum(np.linalg.norm(np.diff(dense, axis=0), axis=1))])
    s = np.linspace(0, length[-1], max(2, math.ceil(length[-1] / step) + 1))
    line = np.stack([np.interp(s, length, dense[:, i]) for i in range(3)], -1).astype(np.float32)
    return line, s, length


def value_noise(x, y, seed: int) -> np.ndarray:
    table = np.random.default_rng(seed).random((64, 64)).astype(np.float32)
    column, row = np.floor(x).astype(np.int64), np.floor(y).astype(np.int64)
    fx, fy = x - column, y - row
    fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    corner = lambda i, j: table[(row + j) % 64, (column + i) % 64]
    return (corner(0, 0) * (1 - fx) + corner(1, 0) * fx) * (1 - fy) + (corner(0, 1) * (1 - fx) + corner(1, 1) * fx) * fy


def fbm(x, y, octaves: int, seed: int) -> np.ndarray:
    total = sum(value_noise(x * 2 ** i, y * 2 ** i, seed + i) * 0.5 ** i for i in range(octaves))
    return total / sum(0.5 ** i for i in range(octaves))


def box_blur(image: np.ndarray, radius: int, axis: int) -> np.ndarray:
    pad = [(0, 0)] * image.ndim
    pad[axis] = (radius + 1, radius)
    total = np.cumsum(np.pad(image, pad), axis=axis, dtype=np.float32)
    size, width = image.shape[axis], 2 * radius + 1
    high = np.take(total, np.arange(width, width + size), axis=axis)
    return ((high - np.take(total, np.arange(size), axis=axis)) / width).astype(np.float32)


def soft_blur(image: np.ndarray, radius: int) -> np.ndarray:
    for _ in range(3):
        image = box_blur(box_blur(image, radius, 0), radius, 1)
    return image


def surface_normals(place: np.ndarray) -> np.ndarray:
    down, across = np.gradient(place, axis=-3), np.gradient(place, axis=-2)
    normal = unit(np.cross(down, across))
    return normal * np.where(normal[..., 2:] < 0, -1, 1)


def tube(line: np.ndarray, radius: float, density: float) -> tuple[np.ndarray, np.ndarray]:
    v = np.linspace(-1, 1, max(4, math.ceil(2 * radius * density) + 2), dtype=np.float32)
    along = unit(np.gradient(line, axis=0))
    side = unit(np.cross(along, np.array([0, 0, 1], np.float32)))
    front = np.cross(side, along)
    front = front * np.where(front[:, 2:] < 0, -1, 1)
    normal = side[:, None] * v[None, :, None] + front[:, None] * np.sqrt(1 - v ** 2)[None, :, None]
    return (line[:, None] + normal * radius).astype(np.float32), normal.astype(np.float32)


class Cloud:
    def __init__(self):
        self.parts = []

    def add(self, place, kind: int, normal, color, gloss=0.0, glow=0.0) -> None:
        if place.size:
            self.parts.append((place, kind, normal, color, gloss, glow))

    def flatten(self, scene: Scene) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        places = [part[0].reshape(-1, 3) for part in self.parts]
        pixel, owner = scene.project(np.concatenate(places))
        traits = np.empty((len(owner), CHANNELS), np.float32)
        kinds = np.empty(len(owner), np.uint8)
        start = 0
        for (place, kind, normal, color, gloss, glow), flat in zip(self.parts, places):
            chosen = np.flatnonzero((owner >= start) & (owner < start + len(flat)))
            index = np.unravel_index(owner[chosen] - start, place.shape[:-1])
            start += len(flat)
            if not len(chosen):
                continue
            shape = place.shape[:-1]
            traits[chosen, NORMAL] = np.broadcast_to(np.asarray(normal, np.float32), place.shape)[index]
            traits[chosen, ALBEDO] = np.broadcast_to(np.asarray(color, np.float32), place.shape)[index]
            traits[chosen, DEPTH] = place[..., 2][index]
            traits[chosen, NOOK] = 1.0
            for channel, value in ((GLOSS, gloss), (GLOW, glow)):
                traits[chosen, channel] = np.broadcast_to(np.asarray(value, np.float32), shape)[index]
            kinds[chosen] = kind
        return pixel, traits, kinds


class Mist:
    def __init__(self, x: np.ndarray, y: np.ndarray):
        u, w = x / FRAME_WIDTH + 3, y / FRAME_WIDTH + 3
        first, second = fbm(u * 1.6, w * 1.6, 4, 21), fbm(u * 1.6 + 5.2, w * 1.6 + 1.3, 4, 23)
        self.wide = fbm(u * 1.5 + 1.4 * first, w * 1.1 + 1.2 * second, 4, 25)
        self.thin = fbm(u * 2.2 + 1.6 * second, w * 1.2 - 0.8 * first + 2, 4, 29)
        self.drift = fbm(u * 2, w * 2, 3, 31) - 0.5, fbm(u * 2 + 3.3, w * 2, 3, 37) - 0.5
        self.aura = np.zeros(x.shape, np.float32)
        for (left, top), (wide, tall), weight in SMOKE_CLOUDS:
            far = np.maximum(np.hypot(x - left, (y - top) * wide / tall) - wide, 0)
            self.aura += weight * np.exp(-far ** 2 / (2 * (SMOKE_REACH * FRAME_WIDTH) ** 2))
        self.aura = np.clip(self.aura, 0, 1.2)
        self.color = mix(tone(SMOKE_VIOLET), tone(SMOKE_BLUE), smoothstep(0.38, 0.62, fbm(u * 1.8 + 9, w * 1.8, 3, 43)))

    def light(self) -> np.ndarray:
        # Sis iki katmandır: geniş bir perde ve onun içinde ince, parlak kıvrımlar.
        c, s = math.cos(SMOKE_ANGLE), math.sin(SMOKE_ANGLE)
        along, across = self.drift
        veil = 0.5 + 0.5 * np.cos(TAU * SMOKE_LINES[0] * self.wide + 1.6 * (along * c + across * s) - SMOKE_ANGLE)
        wisp = (0.5 + 0.5 * np.cos(TAU * SMOKE_LINES[1] * self.thin + 1.4 * (across * c - along * s) - 2 * SMOKE_ANGLE)) ** 5
        strength = SMOKE_LIGHT * self.aura ** 1.6 * (0.12 + 0.55 * veil ** 2 + 0.40 * wisp * veil)
        light = self.color * strength[..., None] + HALO_LIGHT * self.aura[..., None] ** 2 * tone(HALO_COLOR)
        return light.astype(np.float32)


class Scene:
    def __init__(self, width: int, height: int):
        self.width, self.height = width, height
        self.k = width / (FRAME_WIDTH * VIEW_WIDTH)
        self.shift = np.array([width / 2, height / 2], np.float32) - np.array(CAMERA_CENTER, np.float32) * self.k
        self.density = self.k * DENSITY
        self.owner = np.zeros(width * height, np.int64)
        self.knot = np.array(KNOT, np.float32)
        self.axis = np.array([0, -math.cos(CONE_TILT), math.sin(CONE_TILT)], np.float32)
        self.depth_way = np.array([0, math.sin(CONE_TILT), math.cos(CONE_TILT)], np.float32)
        self.light = unit(LIGHT)
        self.half = unit(self.light + np.array([0, 0, 1], np.float32))
        self._build_spikes(np.random.default_rng((SEED, 1)))
        self._build_florets(np.random.default_rng((SEED, 2)))
        self._build_film(np.random.default_rng((SEED, 3)))
        self._build_twine()
        self._build_specks(np.random.default_rng((SEED, 4)))
        rows, cols = math.ceil(height / CELL_SAMPLES[1]), math.ceil(width / CELL_SAMPLES[0])
        x = (((np.arange(cols) + 0.5) * CELL_SAMPLES[0] - self.shift[0]) / self.k).astype(np.float32)
        y = (((np.arange(rows) + 0.5) * CELL_SAMPLES[1] - self.shift[1]) / self.k).astype(np.float32)
        self.mist = Mist(*np.meshgrid(x, y))

    def project(self, place: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        # Her pikselde kameraya en yakın nokta kalır (derinliğe göre sıralanıp üst üste yazılır).
        spot = np.floor(place[:, :2] * self.k + self.shift).astype(np.int32)
        inside = np.flatnonzero((spot >= 0).all(axis=1) & (spot[:, 0] < self.width) & (spot[:, 1] < self.height))
        depth = ((place[inside, 2] + 400) * 60).clip(0, 65535).astype(np.uint16)
        order = inside[np.argsort(depth, kind="stable")]
        pixel = spot[order, 1].astype(np.int64) * self.width + spot[order, 0]
        self.owner[pixel] = order
        keep = self.owner[pixel] == order
        return pixel[keep], order[keep]

    def _cone_radius(self, angle):
        return CONE_RADIUS[1] * (1 + CONE_SKEW[0] * np.cos(angle - CONE_SKEW[1]))

    def _build_spikes(self, rng: np.random.Generator) -> None:
        # Başaklar altın açıyla dağılır; her sap düğümden çıkıp külahın ağzından dışarı kıvrılır.
        order = (np.arange(SPIKES) + 0.5) / SPIKES
        theta = SPIKE_SPREAD * np.sqrt(order) * rng.uniform(0.94, 1.04, SPIKES)
        turn = np.arange(SPIKES) * GOLDEN + rng.normal(0, 0.12, SPIKES)
        step = 0.8 / self.density
        self.lines, self.heads = [], []
        places, normals, colors = [], [], []
        for i in range(SPIKES):
            th, ph = float(theta[i]), float(turn[i])
            side = math.cos(ph) * np.array([1, 0, 0], np.float32) + math.sin(ph) * self.depth_way
            share = math.sin(th) / math.sin(SPIKE_SPREAD)
            knot = self.knot + (rng.normal(0, 3.5), 0, rng.normal(0, 3.5))
            rim = self.knot + self.axis * CONE_HEIGHT * RIM_PASS + side * float(self._cone_radius(ph)) * STEM_ROOM * share
            lean = th * SPIKE_FLARE * (1 - SPIKE_UPRIGHT * math.sin(ph) ** 2)
            out = np.array([math.sin(lean) * math.cos(ph), -math.cos(lean), SPIKE_DEPTH * math.sin(lean) * math.sin(ph)])
            length = SPIKE_OUT[0] * (1 - SPIKE_OUT[1] * math.sin(lean) ** 2) * rng.uniform(*SPIKE_LENGTH)
            tip = rim + out * length
            bend = rim + out * length * 0.5 - (0, SPIKE_ARCH * math.sin(lean) ** 2, 0)
            middle = 0.5 * (knot + rim) - side * 0.12 * float(np.linalg.norm(rim - knot)) * share
            foot = np.array([KNOT[0] + FOOT_SPREAD * (tip[0] - KNOT[0]) + rng.normal(0, 5),
                             KNOT[1] + rng.uniform(*FOOT_DROP), -0.12 * tip[2] + rng.normal(0, 5)])
            low = knot + 0.5 * (foot - knot)
            line, s, length_at = arc_resample([foot, low, knot, middle, rim, bend, tip], step)
            at_knot = length_at[2 * SEGMENT]
            along = ((s - at_knot) / (s[-1] - at_knot)).astype(np.float32)
            head = HEAD_SHARE * length
            self.lines.append((line, s, along))
            self.heads.append(head)
            place, normal = tube(line, STEM_RADIUS, self.density)
            head_start = 1 - head / (s[-1] - at_knot)
            color = mix(tone(FOOT_COLOR), tone(STEM_COLOR), smoothstep(-0.12, 0.10, along))
            color = mix(color, tone(STEM_HEAD), smoothstep(head_start - 0.05, head_start + 0.15, along))
            inside = smoothstep(0.02, 0.25, along) * (1 - smoothstep(head_start - 0.30, head_start, along))
            color = color * (1 - (1 - STEM_INSIDE) * inside)[:, None]
            count = place.shape[1]
            places.append(place.reshape(-1, 3))
            normals.append(normal.reshape(-1, 3))
            colors.append(np.repeat(color, count, axis=0))
        self.stem_place, self.stem_normal = np.concatenate(places), np.concatenate(normals)
        self.stem_color = np.concatenate(colors)

    def _build_florets(self, rng: np.random.Generator) -> None:
        # Başak başı, sapın etrafında halkalar (whorl) hâlinde dizilmiş küçük çiçek kürelerinden oluşur.
        centers, sizes, colors, alongs = [], [], [], []
        for i, ((line, s, along), head) in enumerate(zip(self.lines, self.heads)):
            count = max(5, round(head / WHORL_GAP))
            share = (np.arange(count) / (count - 1)) ** WHORL_SPACING
            spots = s[-1] - 1.5 - head * share
            spot = np.stack([np.interp(spots, s, line[:, c]) for c in range(3)], -1)
            ahead = np.stack([np.interp(spots + 1.5, s, line[:, c]) for c in range(3)], -1)
            way = unit(ahead - spot)
            refer = np.where(np.abs(way[:, 2:]) > 0.8, np.array([1, 0, 0], np.float32), np.array([0, 0, 1], np.float32))
            first = unit(np.cross(way, refer))
            second = np.cross(way, first)
            angle = TAU * np.arange(WHORL_FLORETS)[None] / WHORL_FLORETS + 0.55 * np.arange(count)[:, None]
            angle = angle + rng.normal(0, 0.25, angle.shape)
            radius = (WHORL_RADIUS[1] + (WHORL_RADIUS[0] - WHORL_RADIUS[1]) * share ** 0.7)[:, None]
            center = (spot[:, None] + radius[..., None] * (np.cos(angle)[..., None] * first[:, None] + np.sin(angle)[..., None] * second[:, None])
                      + way[:, None] * radius[..., None] * WHORL_LIFT)
            size = (FLORET_SIZE[1] + (FLORET_SIZE[0] - FLORET_SIZE[1]) * share ** 0.6)[:, None] * rng.uniform(0.85, 1.15, angle.shape)
            body = mix(tone(FLORET_DEEP), tone(FLORET_BODY), rng.random(angle.shape) ** 0.8)
            color = mix(body, tone(FLORET_LILAC), 0.55 * smoothstep(0.55, 0.0, share)[:, None] * rng.uniform(0.6, 1.0, angle.shape))
            centers.append(np.concatenate([center.reshape(-1, 3), line[-1:] + way[:1] * 1.2]))
            sizes.append(np.concatenate([size.ravel(), [FLORET_SIZE[1] * 0.9]]))
            colors.append(np.concatenate([color.reshape(-1, 3), tone(FLORET_LILAC)[None] * 0.9]))
            alongs.append(np.concatenate([np.repeat(np.interp(spots, s, along), WHORL_FLORETS), [1.0]]))
        self.floret_center = np.concatenate(centers).astype(np.float32)
        self.floret_size = np.concatenate(sizes).astype(np.float32)
        self.floret_color = np.concatenate(colors).astype(np.float32)
        self.floret_along = np.concatenate(alongs).astype(np.float32)
        total = math.ceil(4 * math.pi * (FLORET_SIZE[0] * self.density) ** 2) + 12
        i = np.arange(total) + 0.5
        z = 1 - 2 * i / total
        ring = np.sqrt(1 - z ** 2)
        shell = np.stack([ring * np.cos(i * GOLDEN), ring * np.sin(i * GOLDEN), z], -1)
        self.template = shell[shell[:, 2] > -0.3].astype(np.float32)
        self.template_shade = (1 - FLORET_LIP + FLORET_LIP * 2 * np.clip(-self.template[:, 1], 0, 1)).astype(np.float32)

    def _cone_point(self, u: np.ndarray, angle: np.ndarray, radius: np.ndarray) -> np.ndarray:
        side = np.cos(angle)[..., None] * np.array([1, 0, 0], np.float32) + np.sin(angle)[..., None] * self.depth_way
        return self.knot + self.axis * (CONE_HEIGHT * u)[..., None] + radius[..., None] * side

    def _build_film(self, rng: np.random.Generator) -> None:
        # Selofan, kırışıklıklar eklenmiş eğik bir külahtır; ağzı köşeli, altı etek gibi açılır.
        cols = math.ceil(TAU * CONE_RADIUS[1] * 1.15 * self.density * 1.1)
        rows = math.ceil(CONE_HEIGHT * (1 + SKIRT) * self.density * 1.25)
        angle = np.linspace(0, TAU, cols, endpoint=False, dtype=np.float32)[None]
        u = np.linspace(-SKIRT, 1.0, rows, dtype=np.float32)[:, None]
        rim = self._cone_radius(angle)
        above = CONE_RADIUS[0] + (rim - CONE_RADIUS[0]) * np.maximum(u, 0) ** CONE_FLARE
   

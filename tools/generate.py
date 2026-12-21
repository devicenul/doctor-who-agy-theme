#!/usr/bin/env python3
"""Theme & animated SVG wallpaper strip generator for the Doctor Who UI plugin.

Stdlib-only Python 3. Run via:
    python3 -B tools/generate.py [--mode=auto|core|stretch]

Writes next to tools/:
  - themes/doctor-who-dark.json
  - themes/doctor-who-light.json
  - assets/tardis-strip-dark.svg
  - assets/tardis-strip-light.svg
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

# Allow running from any cwd: `python3 -B /path/to/tools/generate.py`
TOOLS_DIR = Path(__file__).resolve().parent
PLUGIN_DIR = TOOLS_DIR.parent
if str(PLUGIN_DIR) not in sys.path:
    sys.path.insert(0, str(PLUGIN_DIR))

from tools import rig  # noqa: E402
from tools import sprites as sprite_pkg  # noqa: E402

SPRITE = rig.SPRITE
BASELINE = rig.BASELINE
INSET = rig.INSET
ENTRY = rig.ENTRY
GAP = rig.GAP
CYCLE = rig.CYCLE

BUDGET_BYTES = 400 * 1024
HARD_CAP_BYTES = 512 * 1024

# Hand-shuffled Phase 1 + Phase 2 + Phase 3 (with stretch) visit sequence (34 visits):
# - L/R sides strictly alternate across all 34 visits (including wrap 33 -> 0)
# - Every visit is unique; zero back-to-back antagonists anywhere in the loop
# - Exact 50/50 L/R balance: 18 protagonists (9 L, 9 R), 16 antagonists (8 L, 8 R)
SEQ_STRETCH: list[tuple[str, str]] = [
    ("L", "daleks"),         # 0   E(L)  Daleks (gold + red, out-of-sync domes)
    ("R", "doc01"),          # 1   P(R)  1st Doctor (cane tap)
    ("L", "cybermen"),       # 2   E(L)  Cybermen
    ("R", "k9_sarah"),       # 3   P(R)  K9 + Sarah Jane + 4th Doctor's scarf
    ("L", "master_column"),  # 4   E(L)  Master (Delgado + ionic column on R)
    ("R", "doc02"),          # 5   P(R)  2nd Doctor (recorder)
    ("L", "davros"),         # 6   E(L)  Davros flanked by 2 Daleks
    ("R", "doc04"),          # 7   P(R)  4th Doctor (scarf + jelly baby toss)
    ("L", "doc03_bessie"),   # 8   P(L)  3rd Doctor + Bessie (upright "WHO 1" on mirrored L!)
    ("R", "sontarans"),      # 9   E(R)  Sontarans
    ("L", "doc05"),          # 10  P(L)  5th Doctor (behind opaque L TARDIS, hat tip)
    ("R", "ice_warrior"),    # 11  E(R)  Ice Warriors (mid-march pause + sonic rings)
    ("L", "doc06"),          # 12  P(L)  6th Doctor (patchwork coat + mirror glint)
    ("R", "master_clock"),   # 13  E(R)  Master (Ainley + grandfather clock on L)
    ("L", "doc07"),          # 14  P(L)  7th Doctor (umbrella multi-turn twirl)
    ("R", "angel"),          # 15  E(R)  Weeping Angel
    ("L", "doc08"),          # 16  P(L)  8th Doctor (green velvet + pocket watch glint)
    ("R", "silurians"),      # 17  E(R)  Silurians
    ("L", "doc_war"),        # 18  P(L)  War Doctor (kneel + glowing Moment box)
    ("R", "vashta"),         # 19  E(R)  Vashta Nerada (orange suit + 2 shadows + skull flash)
    ("L", "doc09"),          # 20  P(L)  9th Doctor (banana)
    ("R", "ood"),            # 21  E(R)  Ood (white -> red eye & orb snap)
    ("L", "doc10"),          # 22  P(L)  10th Doctor (3D glasses + red Converse)
    ("R", "silence"),        # 23  E(R)  [STRETCH] The Silence (mid-strip flicker + tallies + lightning)
    ("L", "doc11"),          # 24  P(L)  11th Doctor (fez fiddle + tassel flick)
    ("R", "doc12"),          # 25  P(R)  12th Doctor (electric guitar riff)
    ("L", "missy"),          # 26  E(L)  Missy (floats down under umbrella + cheeky wave)
    ("R", "doc13"),          # 27  P(R)  13th Doctor (crouch + orange sonic sparks)
    ("L", "adipose"),        # 28  E(L)  Adipose (5-7 bouncing, waving, floating blobs)
    ("R", "doc14"),          # 29  P(R)  14th Doctor (navy tartan + cyan hard-light shield)
    ("L", "zygon"),          # 30  E(L)  [STRETCH] Zygon (UNIT decoy -> orange morph -> crimson Zygon)
    ("R", "doc_fugitive"),   # 31  P(R)  Fugitive Doctor (braids + gold collar + silver rifle)
    ("L", "master_maiden"),  # 32  E(L)  Master (Delgado + iron maiden on R)
    ("R", "doc15"),          # 33  P(R)  15th Doctor (tan leather + dance groove + music notes)
]

# Core Phase 1 + Phase 2 + Phase 3 sequence without stretch visits (32 visits, even L/R alternation)
SEQ_CORE: list[tuple[str, str]] = [
    ("L", "daleks"),         # 0   E(L)
    ("R", "doc01"),          # 1   P(R)
    ("L", "cybermen"),       # 2   E(L)
    ("R", "k9_sarah"),       # 3   P(R)
    ("L", "master_column"),  # 4   E(L)
    ("R", "doc02"),          # 5   P(R)
    ("L", "davros"),         # 6   E(L)
    ("R", "doc04"),          # 7   P(R)
    ("L", "doc03_bessie"),   # 8   P(L)
    ("R", "sontarans"),      # 9   E(R)
    ("L", "doc05"),          # 10  P(L)
    ("R", "ice_warrior"),    # 11  E(R)
    ("L", "doc06"),          # 12  P(L)
    ("R", "master_clock"),   # 13  E(R)
    ("L", "doc07"),          # 14  P(L)
    ("R", "angel"),          # 15  E(R)
    ("L", "doc08"),          # 16  P(L)
    ("R", "silurians"),      # 17  E(R)
    ("L", "doc_war"),        # 18  P(L)
    ("R", "vashta"),         # 19  E(R)
    ("L", "doc09"),          # 20  P(L)
    ("R", "ood"),            # 21  E(R)
    ("L", "doc10"),          # 22  P(L)
    ("R", "doc11"),          # 23  P(R)
    ("L", "missy"),          # 24  E(L)
    ("R", "doc12"),          # 25  P(R)
    ("L", "adipose"),        # 26  E(L)
    ("R", "doc13"),          # 27  P(R)
    ("L", "doc14"),          # 28  P(L)
    ("R", "doc_fugitive"),   # 29  P(R)
    ("L", "master_maiden"),  # 30  E(L)
    ("R", "doc15"),          # 31  P(R)
]

STANDARD_DOCTORS = frozenset({
    "doc01", "doc02", "doc04", "doc06", "doc07", "doc08",
    "doc_war", "doc09", "doc10", "doc11", "doc12", "doc13",
    "doc14", "doc15", "doc_fugitive",
})

THEMES: dict[str, dict[str, Any]] = {
    "dark": {
        "label": "Doctor Who",
        "mode": "dark",
        "seeds": {
            "background": "#0b1426",
            "foreground": "#e6ebf5",
            "primary": "#2f64c4",
            "primaryForeground": "#ffffff",
            "codeForeground": "#f2c14e",
            "sidebar": "#08101f",
            "card": "#132140",
            "homeGlow": "#3b74d655",
            "border": "#7fa6ff26",
            "cardBorder": "#7fa6ff33",
            "link": "#8dbaff",
            "success": "#5fd38a",
            "warning": "#f2c14e",
            "error": "#ff7b72",
        },
        "syntax": {
            "comment": "#8392b3",
            "keyword": "#8dbaff",
            "string": "#f2c14e",
            "function": "#9fe0ff",
            "className": "#c7a8ff",
            "number": "#ff9e64",
            "constant": "#ff9e64",
            "builtin": "#66d9ff",
            "tag": "#ff7b72",
            "deleted": "#ff7b72",
            "attrValue": "#9be7a8",
            "regex": "#9be7a8",
            "inserted": "#9be7a8",
        },
        "wallpapers": {
            "chatColumn": {
                "src": "assets/tardis-strip-dark.svg",
                "rendering": "auto",
                "opacity": 1,
            }
        },
    },
    "light": {
        "label": "Doctor Who",
        "mode": "light",
        "seeds": {
            "background": "#f5f2ea",
            "foreground": "#14213d",
            "primary": "#123f8f",
            "primaryForeground": "#ffffff",
            "codeForeground": "#7a4f00",
            "sidebar": "#ebe5d6",
            "card": "#fffdf7",
            "homeGlow": "#5e9cff40",
            "border": "#123f8f22",
            "cardBorder": "#123f8f2e",
            "link": "#1d4fb0",
            "success": "#1e7a44",
            "warning": "#8a5a00",
            "error": "#b3261e",
        },
        "syntax": {
            "comment": "#6b7489",
            "keyword": "#123f8f",
            "string": "#7a4f00",
            "function": "#0f6a8f",
            "builtin": "#0f6a8f",
            "className": "#6a3fb5",
            "number": "#a8461a",
            "tag": "#b3261e",
            "attrValue": "#1e7a44",
        },
        "wallpapers": {
            "chatColumn": {
                "src": "assets/tardis-strip-light.svg",
                "rendering": "auto",
                "opacity": 1,
            }
        },
    },
}


# ---------------------------------------------------------------------------
# WCAG Contrast Audit
# ---------------------------------------------------------------------------

def _hex_to_rgb(h: str) -> tuple[int, int, int]:
    s = h.lstrip("#")
    return int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16)


def _rel_lum(hex_color: str) -> float:
    r, g, b = _hex_to_rgb(hex_color)
    chans = []
    for v in (r, g, b):
        c = v / 255.0
        chans.append(c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * chans[0] + 0.7152 * chans[1] + 0.0722 * chans[2]


def contrast_ratio(fg: str, bg: str) -> float:
    l1, l2 = _rel_lum(fg), _rel_lum(bg)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def print_wcag_report() -> bool:
    print("WCAG Contrast Check:")
    all_ok = True
    for mode, theme in THEMES.items():
        seeds = theme["seeds"]
        syntax = theme["syntax"]
        bg = seeds["background"]
        card = seeds["card"]
        checks: list[tuple[str, str, str, float]] = [
            ("foreground / background", seeds["foreground"], bg, 4.5),
            ("foreground / card", seeds["foreground"], card, 4.5),
            ("primaryForeground / primary", seeds["primaryForeground"], seeds["primary"], 4.5),
        ]
        for key, col in [
            ("link", seeds["link"]),
            ("success", seeds["success"]),
            ("warning", seeds["warning"]),
            ("error", seeds["error"]),
            ("codeForeground", seeds["codeForeground"]),
            ("syntax.comment", syntax["comment"]),
        ]:
            checks.append((f"{key} / background", col, bg, 3.0))
            checks.append((f"{key} / card", col, card, 3.0))

        print(f"  [{mode}]")
        for label, fg_hex, bg_hex, thresh in checks:
            ratio = contrast_ratio(fg_hex, bg_hex)
            status = "PASS" if ratio >= thresh else "LOW"
            if status != "PASS":
                all_ok = False
            print(f"    {status:4s}  {ratio:5.2f}:1 (>= {thresh:.1f})  {label} ({fg_hex} on {bg_hex})")
    return all_ok


# ---------------------------------------------------------------------------
# Keyframe & Motion Builders (parameterized by total_s)
# ---------------------------------------------------------------------------

def _kf_from_times(name: str, frames: list[tuple[float, str]], total_s: float) -> str:
    pct_frames = [((t / total_s) * 100.0, decl) for t, decl in frames]
    return rig._emit_keyframes(name, pct_frames)


def _tardis_vis_css(
    kf_name: str, cls_name: str, total_s: float, mat_start: float = 0.0, demat_start: float = 12.2
) -> str:
    m = mat_start
    d = demat_start
    frames: list[tuple[float, str]] = []
    if m > 0.0:
        frames.append((0.0, "opacity:0"))
    frames.extend([
        (m, "opacity:0"),
        (m + 0.35, "opacity:0.6"),
        (m + 0.65, "opacity:0.12"),
        (m + 1.05, "opacity:0.85"),
        (m + 1.45, "opacity:0.35"),
        (m + 2.0, "opacity:1"),
        (d, "opacity:1"),
        (d + 0.4, "opacity:0.35"),
        (d + 0.8, "opacity:0.85"),
        (d + 1.2, "opacity:0.12"),
        (d + 1.6, "opacity:0.6"),
        (d + 2.0, "opacity:0"),
        (total_s, "opacity:0"),
    ])
    dur = rig.fmt(total_s, 3)
    return "\n".join([
        _kf_from_times(kf_name, frames, total_s),
        f".{cls_name}{{animation:{kf_name} {dur}s linear var(--d,0s) infinite both}}",
    ])


def _fade_envelope_css(
    kf_name: str,
    cls_name: str,
    total_s: float,
    t_in_0: float,
    t_in_1: float,
    t_out_0: float,
    t_out_1: float,
) -> str:
    frames: list[tuple[float, str]] = [(0.0, "opacity:0")]
    if t_in_0 > 0.0:
        frames.append((t_in_0, "opacity:0"))
    frames.append((t_in_1, "opacity:1"))
    frames.append((t_out_0, "opacity:1"))
    frames.append((t_out_1, "opacity:0"))
    frames.append((total_s, "opacity:0"))
    dur = rig.fmt(total_s, 3)
    return "\n".join([
        _kf_from_times(kf_name, frames, total_s),
        f".{cls_name}{{animation:{kf_name} {dur}s linear var(--d,0s) infinite both}}",
    ])


def _side_x_expr(side: str, frac: float, offset_px: float = 0.0) -> str:
    stop_px = INSET + GAP + offset_px
    start_px = ENTRY + offset_px
    pct_rem = (1.0 - frac) * 100.0
    px_part = (1.0 - frac) * start_px + frac * stop_px
    if side == "L":
        if abs(pct_rem) < 1e-4:
            return f"translateX({rig.px(px_part)})"
        sign = "+" if px_part >= 0 else "-"
        return f"translateX(calc({rig.fmt(pct_rem, 2)}% {sign} {rig.px(abs(px_part))}))"
    else:
        if abs(pct_rem) < 1e-4:
            return f"translateX({rig.px(-px_part)})"
        sign = "-" if px_part >= 0 else "+"
        return f"translateX(calc({rig.fmt(-pct_rem, 2)}% {sign} {rig.px(abs(px_part))}))"


def _side_room_expr(side: str, room_pct: float, edge_px: float) -> str:
    if side == "L":
        if abs(room_pct) < 1e-4:
            return f"translateX({rig.px(edge_px)})"
        sign = "+" if edge_px >= 0 else "-"
        return f"translateX(calc({rig.fmt(room_pct, 2)}% {sign} {rig.px(abs(edge_px))}))"
    else:
        if abs(room_pct) < 1e-4:
            return f"translateX({rig.px(-edge_px)})"
        sign = "-" if edge_px >= 0 else "+"
        return f"translateX(calc({rig.fmt(-room_pct, 2)}% {sign} {rig.px(abs(edge_px))}))"


def _enemy_march_css(
    side: str,
    kf_name: str,
    cls_name: str,
    total_s: float,
    pause: tuple[float, float, float] | None = None,
    t_end: float = 12.4,
) -> str:
    """Horizontal enemy march with optional mid-march pause=(t_p0, t_p1, frac)."""
    x_start = _side_x_expr(side, 0.0)
    x_end = _side_x_expr(side, 1.0)
    frames: list[tuple[float, str]] = [
        (0.0, f"transform:{x_start}"),
        (2.0, f"transform:{x_start}"),
    ]
    if pause is not None:
        t_p0, t_p1, frac = pause
        x_mid = _side_x_expr(side, frac)
        frames.append((t_p0, f"transform:{x_mid}"))
        frames.append((t_p1, f"transform:{x_mid}"))
    frames.extend([
        (t_end, f"transform:{x_end}"),
        (16.1, f"transform:{x_end}"),
        (16.25, f"transform:{x_start}"),
        (total_s, f"transform:{x_start}"),
    ])
    dur = rig.fmt(total_s, 3)
    return "\n".join([
        _kf_from_times(kf_name, frames, total_s),
        f".{cls_name}{{transform-box:view-box;animation:{kf_name} {dur}s linear var(--d,0s) infinite both}}",
    ])


ANGEL_JUMPS: list[tuple[float, float, str]] = [
    (2.4, 0.08, "weep"),
    (4.1, 0.24, "attack"),
    (5.3, 0.39, "weep"),
    (7.2, 0.57, "attack"),
    (8.4, 0.72, "weep"),
    (10.3, 0.86, "attack"),
    (11.4, 0.94, "weep"),
    (12.1, 1.00, "attack"),
]


def _angel_jump_css(side: str, kf_name: str, cls_name: str, total_s: float) -> str:
    x_init = _side_x_expr(side, ANGEL_JUMPS[0][1])
    frames: list[tuple[float, str]] = [(0.0, f"transform:{x_init}")]
    for t, frac, _ in ANGEL_JUMPS:
        frames.append((t, f"transform:{_side_x_expr(side, frac)}"))
    frames.append((16.15, f"transform:{_side_x_expr(side, 1.0)}"))
    frames.append((total_s, f"transform:{x_init}"))
    dur = rig.fmt(total_s, 3)
    return "\n".join([
        _kf_from_times(kf_name, frames, total_s),
        f".{cls_name}{{transform-box:view-box;animation:{kf_name} {dur}s steps(1,end) var(--d,0s) infinite both}}",
    ])


def _k9_friendly_css(side: str, uid: str, total_s: float) -> tuple[str, dict[str, str]]:
    dur = rig.fmt(total_s, 3)
    css_parts: list[str] = []
    classes: dict[str, str] = {}

    k9_in = _side_room_expr(side, 0.0, INSET - 16)
    k9_out = _side_room_expr(side, 16.0, INSET)
    sj_start = _side_x_expr(side, 0.0)
    sj_meet = _side_room_expr(side, 16.0, INSET + 38)
    sj_in = _side_room_expr(side, 0.0, INSET - 14)

    k9_mv_cls = f"mv-{uid}-k9"
    k9_mv_kf = f"k-{k9_mv_cls}"
    css_parts.append(_kf_from_times(k9_mv_kf, [
        (0.0, f"transform:{k9_in}"),
        (2.0, f"transform:{k9_in}"),
        (4.2, f"transform:{k9_out}"),
        (9.0, f"transform:{k9_out}"),
        (11.8, f"transform:{k9_in}"),
        (total_s, f"transform:{k9_in}"),
    ], total_s))
    css_parts.append(f".{k9_mv_cls}{{transform-box:view-box;animation:{k9_mv_kf} {dur}s ease-in-out var(--d,0s) infinite both}}")
    classes["k9_mv"] = k9_mv_cls

    sx_out = -SPRITE if side == "L" else SPRITE
    sx_in = SPRITE if side == "L" else -SPRITE
    k9_flip_cls = f"fl-{uid}-k9"
    k9_flip_kf = f"k-{k9_flip_cls}"
    css_parts.append(_kf_from_times(k9_flip_kf, [
        (0.0, f"transform:scale({rig.fmt(sx_out, 3)},{rig.fmt(SPRITE, 3)})"),
        (8.75, f"transform:scale({rig.fmt(sx_out, 3)},{rig.fmt(SPRITE, 3)})"),
        (8.95, f"transform:scale({rig.fmt(sx_in, 3)},{rig.fmt(SPRITE, 3)})"),
        (12.2, f"transform:scale({rig.fmt(sx_in, 3)},{rig.fmt(SPRITE, 3)})"),
        (total_s, f"transform:scale({rig.fmt(sx_out, 3)},{rig.fmt(SPRITE, 3)})"),
    ], total_s))
    css_parts.append(f".{k9_flip_cls}{{transform-box:view-box;transform-origin:0 0;animation:{k9_flip_kf} {dur}s linear var(--d,0s) infinite both}}")
    classes["k9_flip"] = k9_flip_cls

    k9_vis_cls = f"vs-{uid}-k9"
    css_parts.append(_fade_envelope_css(f"k-{k9_vis_cls}", k9_vis_cls, total_s, 1.95, 2.15, 11.75, 12.05))
    classes["k9_vis"] = k9_vis_cls

    sj_mv_cls = f"mv-{uid}-sj"
    sj_mv_kf = f"k-{sj_mv_cls}"
    css_parts.append(_kf_from_times(sj_mv_kf, [
        (0.0, f"transform:{sj_start}"),
        (3.2, f"transform:{sj_start}"),
        (8.2, f"transform:{sj_meet}"),
        (9.2, f"transform:{sj_meet}"),
        (12.2, f"transform:{sj_in}"),
        (12.45, f"transform:{sj_in}"),
        (12.6, f"transform:{sj_start}"),
        (total_s, f"transform:{sj_start}"),
    ], total_s))
    css_parts.append(f".{sj_mv_cls}{{transform-box:view-box;animation:{sj_mv_kf} {dur}s linear var(--d,0s) infinite both}}")
    classes["sj_mv"] = sj_mv_cls

    sj_vis_cls = f"vs-{uid}-sj"
    css_parts.append(_fade_envelope_css(f"k-{sj_vis_cls}", sj_vis_cls, total_s, 3.1, 3.3, 11.85, 12.2))
    classes["sj_vis"] = sj_vis_cls

    return "\n".join(css_parts), classes


def _cameo_walk_css(
    side: str,
    uid: str,
    total_s: float,
    t_out_0: float = 2.1,
    t_out_1: float = 4.3,
    t_turn: float = 9.95,
    t_in_0: float = 10.1,
    t_in_1: float = 12.2,
    dist_px: float = 42.0,
) -> tuple[str, dict[str, str]]:
    dur = rig.fmt(total_s, 3)
    css_parts: list[str] = []
    classes: dict[str, str] = {}

    x_door = _side_room_expr(side, 0.0, INSET)
    x_act = _side_room_expr(side, 0.0, INSET + dist_px)

    mv_cls = f"mv-{uid}"
    mv_kf = f"k-{mv_cls}"
    css_parts.append(_kf_from_times(mv_kf, [
        (0.0, f"transform:{x_door}"),
        (t_out_0, f"transform:{x_door}"),
        (t_out_1, f"transform:{x_act}"),
        (t_in_0, f"transform:{x_act}"),
        (t_in_1, f"transform:{x_door}"),
        (total_s, f"transform:{x_door}"),
    ], total_s))
    css_parts.append(f".{mv_cls}{{transform-box:view-box;animation:{mv_kf} {dur}s linear var(--d,0s) infinite both}}")
    classes["mv"] = mv_cls

    sx_out = -SPRITE if side == "L" else SPRITE
    sx_in = SPRITE if side == "L" else -SPRITE
    fl_cls = f"fl-{uid}"
    fl_kf = f"k-{fl_cls}"
    css_parts.append(_kf_from_times(fl_kf, [
        (0.0, f"transform:scale({rig.fmt(sx_out, 3)},{rig.fmt(SPRITE, 3)})"),
        (t_turn - 0.1, f"transform:scale({rig.fmt(sx_out, 3)},{rig.fmt(SPRITE, 3)})"),
        (t_turn + 0.1, f"transform:scale({rig.fmt(sx_in, 3)},{rig.fmt(SPRITE, 3)})"),
        (t_in_1 + 0.3, f"transform:scale({rig.fmt(sx_in, 3)},{rig.fmt(SPRITE, 3)})"),
        (total_s, f"transform:scale({rig.fmt(sx_out, 3)},{rig.fmt(SPRITE, 3)})"),
    ], total_s))
    css_parts.append(f".{fl_cls}{{transform-box:view-box;transform-origin:0 0;animation:{fl_kf} {dur}s linear var(--d,0s) infinite both}}")
    classes["fl"] = fl_cls

    vis_cls = f"vs-{uid}"
    css_parts.append(_fade_envelope_css(f"k-{vis_cls}", vis_cls, total_s, t_out_0 - 0.15, t_out_0 + 0.15, t_in_1 - 0.35, t_in_1))
    classes["vis"] = vis_cls

    return "\n".join(css_parts), classes


def _bessie_css(side: str, uid: str, total_s: float) -> tuple[str, dict[str, str]]:
    dur = rig.fmt(total_s, 3)
    css_parts: list[str] = []
    classes: dict[str, str] = {}

    car_park = _side_room_expr(side, 0.0, INSET + 66)
    car_launch = _side_room_expr(side, 12.0, INSET + 66)
    car_off = _side_room_expr(side, 100.0, 90.0)

    car_mv = f"mv-{uid}-car"
    css_parts.append(_kf_from_times(f"k-{car_mv}", [
        (0.0, f"transform:{car_park}"),
        (5.4, f"transform:{car_park}"),
        (6.6, f"transform:{car_launch}"),
        (12.2, f"transform:{car_off}"),
        (12.45, f"transform:{car_off}"),
        (12.6, f"transform:{car_park}"),
        (total_s, f"transform:{car_park}"),
    ], total_s))
    css_parts.append(f".{car_mv}{{transform-box:view-box;animation:k-{car_mv} {dur}s linear var(--d,0s) infinite both}}")
    classes["car_mv"] = car_mv

    car_vis = f"vs-{uid}-car"
    css_parts.append(_fade_envelope_css(f"k-{car_vis}", car_vis, total_s, 0.7, 1.9, 11.95, 12.25))
    classes["car_vis"] = car_vis

    dx_door = -66.0 if side == "L" else 66.0
    doc_mv = f"mv-{uid}-d3"
    css_parts.append(_kf_from_times(f"k-{doc_mv}", [
        (0.0, f"transform:translateX({rig.px(dx_door)})"),
        (2.2, f"transform:translateX({rig.px(dx_door)})"),
        (4.4, "transform:translateX(0)"),
        (12.45, "transform:translateX(0)"),
        (12.6, f"transform:translateX({rig.px(dx_door)})"),
        (total_s, f"transform:translateX({rig.px(dx_door)})"),
    ], total_s))
    css_parts.append(f".{doc_mv}{{transform-box:view-box;animation:k-{doc_mv} {dur}s linear var(--d,0s) infinite both}}")
    classes["doc_mv"] = doc_mv

    doc_vis = f"vs-{uid}-d3"
    css_parts.append(_fade_envelope_css(f"k-{doc_vis}", doc_vis, total_s, 2.1, 2.35, 11.95, 12.25))
    classes["doc_vis"] = doc_vis

    return "\n".join(css_parts), classes


def _missy_float_css(uid: str, total_s: float) -> tuple[str, dict[str, str]]:
    """Missy floats down from top under umbrella (2.2..5.2s), lands (5.2..9.6s), floats back up (9.6..12.6s)."""
    dur = rig.fmt(total_s, 3)
    css_parts: list[str] = []
    classes: dict[str, str] = {}

    mv_cls = f"mv-{uid}-ms"
    css_parts.append(_kf_from_times(f"k-{mv_cls}", [
        (0.0, "transform:translate(0,-230px)"),
        (2.2, "transform:translate(0,-230px)"),
        (3.2, "transform:translate(-8px,-155px)"),
        (4.2, "transform:translate(6px,-75px)"),
        (5.2, "transform:translate(0,0)"),
        (9.6, "transform:translate(0,0)"),
        (10.6, "transform:translate(7px,-75px)"),
        (11.6, "transform:translate(-7px,-155px)"),
        (12.6, "transform:translate(0,-235px)"),
        (total_s, "transform:translate(0,-230px)"),
    ], total_s))
    css_parts.append(f".{mv_cls}{{transform-box:view-box;animation:k-{mv_cls} {dur}s linear var(--d,0s) infinite both}}")
    classes["mv"] = mv_cls

    vis_cls = f"vs-{uid}-ms"
    css_parts.append(_fade_envelope_css(f"k-{vis_cls}", vis_cls, total_s, 2.15, 2.55, 11.95, 12.6))
    classes["vis"] = vis_cls
    return "\n".join(css_parts), classes


def _master_beam_css(uid: str, side: str, total_s: float) -> tuple[str, dict[str, str]]:
    dur = rig.fmt(total_s, 3)
    css_parts: list[str] = []
    classes: dict[str, str] = {}

    bm_vis = f"vs-{uid}-bm"
    css_parts.append(_kf_from_times(f"k-{bm_vis}", [
        (0.0, "opacity:0"),
        (5.05, "opacity:0"),
        (5.15, "opacity:1"),
        (5.6, "opacity:0.72"),
        (6.0, "opacity:1"),
        (6.45, "opacity:0.75"),
        (6.9, "opacity:1"),
        (7.55, "opacity:0.95"),
        (7.7, "opacity:0"),
        (total_s, "opacity:0"),
    ], total_s))
    css_parts.append(f".{bm_vis}{{animation:k-{bm_vis} {dur}s linear var(--d,0s) infinite both}}")
    classes["beam_vis"] = bm_vis

    dash_dir = 32 if side == "L" else -32
    bm_dash = f"bd-{uid}"
    css_parts.append(rig._emit_keyframes(f"k-{bm_dash}", [
        (0.0, "stroke-dashoffset:0"),
        (100.0, f"stroke-dashoffset:{dash_dir}"),
    ]))
    css_parts.append(f".{bm_dash}{{animation:k-{bm_dash} 0.36s linear var(--d,0s) infinite}}")
    classes["beam_dash"] = bm_dash

    sp_vis = f"vs-{uid}-sp"
    css_parts.append(_fade_envelope_css(f"k-{sp_vis}", sp_vis, total_s, 5.1, 5.22, 7.62, 7.82))
    classes["spark_vis"] = sp_vis

    return "\n".join(css_parts), classes


# ---------------------------------------------------------------------------
# Fallbacks
# ---------------------------------------------------------------------------

def _default_scarf_svg(c: dict[str, str], length: float = 520.0) -> str:
    stripes = [
        c.get("k9_scarf_burg", "#7b2236"),
        c.get("k9_scarf_mustard", "#d4a024"),
        c.get("k9_scarf_olive", "#4e6234"),
        c.get("k9_scarf_brown", "#593724"),
        c.get("k9_scarf_camel", "#c49a6c"),
    ]
    seg_w = 13.0
    n = int(math.ceil(length / seg_w))
    rects = [
        f'<rect x="{rig.fmt(-((i + 1) * seg_w))}" y="-7" width="{rig.fmt(seg_w + 0.4)}" height="5.4" fill="{stripes[i % len(stripes)]}"/>'
        for i in range(n)
    ]
    return f'<g>{"".join(rects)}</g>'


def _default_sparks_svg(c: dict[str, str]) -> str:
    col = c.get("master_beam", "#ff4778")
    return (
        f'<g><circle cx="0" cy="0" r="8" fill="{col}" opacity="0.7"/>'
        f'<circle cx="0" cy="0" r="4" fill="#ffffff"/>'
        f'<path d="M-12,-4L12,4M-8,-12L8,12M-10,10L10,-10" stroke="#ffe066" stroke-width="2" stroke-linecap="round"/></g>'
    )


# ---------------------------------------------------------------------------
# Visit Builders
# ---------------------------------------------------------------------------

def _build_visit(
    idx: int,
    side: str,
    kind: str,
    mode: str,
    c: dict[str, str],
    sprites: dict[str, Any],
    total_s: float,
) -> tuple[str, list[str]]:
    uid = f"v{idx}"
    mirrored_tardis = side == "R"
    mirrored_enemy = side == "R"
    css_rules: list[str] = []

    tardis_mod = sprites["tardis"]
    t_svg, t_css = tardis_mod.draw(
        c,
        f"{uid}t",
        delay=0,
        mode=mode,
        mirrored=mirrored_tardis,
        total_s=total_s,
    )
    if t_css:
        css_rules.append(t_css)

    tardis_demat = (
        12.4 if kind in ("k9_sarah", "doc03_bessie")
        else (12.3 if kind in STANDARD_DOCTORS or kind == "missy" else 12.2)
    )
    t_vis_cls = f"tv-{uid}"
    css_rules.append(_tardis_vis_css(f"k-{t_vis_cls}", t_vis_cls, total_s, mat_start=0.0, demat_start=tardis_demat))

    t_x = INSET if side == "L" else -INSET
    t_sx = -SPRITE if mirrored_tardis else SPRITE
    tardis_group = (
        f'<g class="{t_vis_cls}">'
        f'<g transform="translate({rig.fmt(t_x)},0) scale({rig.fmt(t_sx, 3)},{rig.fmt(SPRITE, 3)})">'
        f"{t_svg}"
        f"</g></g>"
    )

    anchor_x = "0" if side == "L" else "100%"
    d_sec = rig.fmt(idx * CYCLE, 3)

    # --- 1. Friendly: K9 + Sarah Jane + 4th Doctor's scarf ---
    if kind == "k9_sarah":
        k9_mod = sprites["k9"]
        sj_mod = sprites["sarah_jane"]

        f_css, f_cls = _k9_friendly_css(side, uid, total_s)
        css_rules.append(f_css)

        k9_svg, k9_css = k9_mod.draw(c, f"{uid}k", delay=0, mode=mode, total_s=total_s)
        if k9_css:
            css_rules.append(k9_css)

        scarf_len = 520.0
        if hasattr(k9_mod, "draw_scarf"):
            scarf_raw = k9_mod.draw_scarf(c, f"{uid}sc", length=scarf_len, mode=mode)
            if isinstance(scarf_raw, tuple):
                scarf_svg, sc_css = scarf_raw
                if sc_css:
                    css_rules.append(sc_css)
            else:
                scarf_svg = str(scarf_raw)
        else:
            scarf_svg = _default_scarf_svg(c, length=scarf_len)

        if side == "L":
            scarf_tf = (
                f"translate(-11,0) scale({rig.fmt(SPRITE, 3)},{rig.fmt(SPRITE, 3)}) "
                f"translate({rig.fmt(-scarf_len)},0) scale(-1,1)"
            )
        else:
            scarf_tf = (
                f"translate(11,0) scale({rig.fmt(SPRITE, 3)},{rig.fmt(SPRITE, 3)}) "
                f"translate({rig.fmt(scarf_len)},0)"
            )
        clip_id = "cdl" if side == "L" else "cdr"

        sj_walk = [(3.2, 8.2), (9.2, 12.2)]
        sj_svg, sj_css = sj_mod.draw(
            c,
            f"{uid}s",
            delay=0,
            mode=mode,
            mirrored=mirrored_enemy,
            total_s=total_s,
            walk_intervals=sj_walk,
        )
        if sj_css:
            css_rules.append(sj_css)
        sj_sx = -SPRITE if mirrored_enemy else SPRITE

        actors_svg = (
            f'<g clip-path="url(#{clip_id})">'
            f'<g class="{f_cls["k9_vis"]}"><g class="{f_cls["k9_mv"]}">'
            f'<g transform="{scarf_tf}">{scarf_svg}</g>'
            f'<g class="{f_cls["k9_flip"]}">{k9_svg}</g>'
            f"</g></g>"
            f'<g class="{f_cls["sj_vis"]}"><g class="{f_cls["sj_mv"]}">'
            f'<g transform="scale({rig.fmt(sj_sx, 3)},{rig.fmt(SPRITE, 3)})">{sj_svg}</g>'
            f"</g></g>"
            f"</g>"
        )
        return (
            f'<svg x="{anchor_x}" y="0" width="100%" overflow="visible">'
            f'<g style="--d:{d_sec}s">{tardis_group}{actors_svg}</g>'
            f"</svg>",
            css_rules,
        )

    # --- 2. Standard Doctor Cameos (All 15 walking Doctors) ---
    if kind in STANDARD_DOCTORS:
        doc_mod = sprites[kind]
        c_css, c_cls = _cameo_walk_css(side, uid, total_s)
        css_rules.append(c_css)

        doc_walk = [(2.1, 4.3), (10.1, 12.2)]
        doc_svg, doc_css = doc_mod.draw(
            c,
            f"{uid}d",
            delay=0,
            mode=mode,
            mirrored=(side == "L"),
            total_s=total_s,
            walk_intervals=doc_walk,
        )
        if doc_css:
            css_rules.append(doc_css)

        actors_svg = (
            f'<g class="{c_cls["vis"]}"><g class="{c_cls["mv"]}">'
            f'<g class="{c_cls["fl"]}">{doc_svg}</g>'
            f"</g></g>"
        )
        return (
            f'<svg x="{anchor_x}" y="0" width="100%" overflow="visible">'
            f'<g style="--d:{d_sec}s">{tardis_group}{actors_svg}</g>'
            f"</svg>",
            css_rules,
        )

    # --- 3. Third Doctor + Bessie ---
    if kind == "doc03_bessie":
        d3_mod = sprites["doc03"]
        bes_mod = sprites["bessie"]

        b_css, b_cls = _bessie_css(side, uid, total_s)
        css_rules.append(b_css)

        mirrored_out = side == "L"
        sx_out = -SPRITE if mirrored_out else SPRITE

        drive_iv = [(5.4, 12.2)]
        if hasattr(bes_mod, "draw_layers"):
            b_back, b_front, bes_css = bes_mod.draw_layers(
                c,
                f"{uid}b",
                delay=0,
                mode=mode,
                mirrored=mirrored_out,
                total_s=total_s,
                drive_intervals=drive_iv,
            )
        else:
            b_all, bes_css = bes_mod.draw(
                c,
                f"{uid}b",
                delay=0,
                mode=mode,
                mirrored=mirrored_out,
                total_s=total_s,
                drive_intervals=drive_iv,
            )
            b_back, b_front = "", b_all
        if bes_css:
            css_rules.append(bes_css)

        d3_svg, d3_css = d3_mod.draw(
            c,
            f"{uid}d3",
            delay=0,
            mode=mode,
            mirrored=mirrored_out,
            total_s=total_s,
            walk_intervals=[(2.2, 4.4)],
        )
        if d3_css:
            css_rules.append(d3_css)

        actors_svg = (
            f'<g class="{b_cls["car_vis"]}"><g class="{b_cls["car_mv"]}">'
            f'<g transform="scale({rig.fmt(sx_out, 3)},{rig.fmt(SPRITE, 3)})">{b_back}</g>'
            f'<g class="{b_cls["doc_vis"]}"><g class="{b_cls["doc_mv"]}">'
            f'<g transform="scale({rig.fmt(sx_out, 3)},{rig.fmt(SPRITE, 3)})">{d3_svg}</g>'
            f"</g></g>"
            f'<g transform="scale({rig.fmt(sx_out, 3)},{rig.fmt(SPRITE, 3)})">{b_front}</g>'
            f"</g></g>"
        )
        return (
            f'<svg x="{anchor_x}" y="0" width="100%" overflow="visible">'
            f'<g style="--d:{d_sec}s">{tardis_group}{actors_svg}</g>'
            f"</svg>",
            css_rules,
        )

    # --- 4. Fifth Doctor leaning out BEHIND opaque TARDIS ---
    if kind == "doc05":
        d5_mod = sprites["doc05"]
        mirrored_out = side == "L"
        sx_out = -SPRITE if mirrored_out else SPRITE

        d5_svg, d5_css = d5_mod.draw(
            c,
            f"{uid}d5",
            delay=0,
            mode=mode,
            mirrored=mirrored_out,
            total_s=total_s,
        )
        if d5_css:
            css_rules.append(d5_css)

        d5_vis = f"vs-{uid}-d5"
        css_rules.append(_fade_envelope_css(f"k-{d5_vis}", d5_vis, total_s, 2.2, 2.4, 10.2, 10.5))

        d5_group = (
            f'<g class="{d5_vis}">'
            f'<g transform="translate({rig.fmt(t_x)},0) scale({rig.fmt(sx_out, 3)},{rig.fmt(SPRITE, 3)})">'
            f"{d5_svg}"
            f"</g></g>"
        )
        return (
            f'<svg x="{anchor_x}" y="0" width="100%" overflow="visible">'
            f'<g style="--d:{d_sec}s">{d5_group}{tardis_group}</g>'
            f"</svg>",
            css_rules,
        )

    # --- 5. The Master + Disguised TARDIS + Width-Independent Beam & Sparks ---
    if kind.startswith("master_"):
        disguise_map = {
            "master_column": ("delgado", "column"),
            "master_clock": ("ainley", "clock"),
            "master_maiden": ("delgado", "maiden"),
        }
        variant, disguise = disguise_map[kind]
        m_mod = sprites["master"]
        opp_side = "R" if side == "L" else "L"
        opp_anchor = "0" if opp_side == "L" else "100%"

        if hasattr(m_mod, "draw_disguise"):
            dis_svg, dis_css = m_mod.draw_disguise(
                c,
                f"{uid}dis",
                disguise,
                delay=0,
                mode=mode,
                mirrored=(opp_side == "R"),
                total_s=total_s,
            )
        else:
            dis_svg, dis_css = tardis_mod.draw(c, f"{uid}dis", delay=0, mode=mode, mirrored=(opp_side == "R"), total_s=total_s)
        if dis_css:
            css_rules.append(dis_css)

        dis_vis = f"dv-{uid}"
        css_rules.append(_tardis_vis_css(f"k-{dis_vis}", dis_vis, total_s, mat_start=0.3, demat_start=12.4))
        dis_x = INSET if opp_side == "L" else -INSET
        dis_sx = -SPRITE if opp_side == "R" else SPRITE
        disguise_group = (
            f'<g class="{dis_vis}">'
            f'<g transform="translate({rig.fmt(dis_x)},0) scale({rig.fmt(dis_sx, 3)},{rig.fmt(SPRITE, 3)})">'
            f"{dis_svg}"
            f"</g></g>"
        )

        m_css_mv, m_cls = _cameo_walk_css(
            opp_side,
            f"{uid}m",
            total_s,
            t_out_0=2.5,
            t_out_1=4.5,
            t_turn=10.05,
            t_in_0=10.2,
            t_in_1=12.1,
            dist_px=42.0,
        )
        css_rules.append(m_css_mv)

        m_svg, m_css = m_mod.draw(
            c,
            f"{uid}m",
            delay=0,
            mode=mode,
            variant=variant,
            mirrored=(opp_side == "L"),
            total_s=total_s,
            walk_intervals=[(2.5, 4.5), (10.2, 12.1)],
        )
        if m_css:
            css_rules.append(m_css)

        master_group = (
            f'<g class="{m_cls["vis"]}"><g class="{m_cls["mv"]}">'
            f'<g class="{m_cls["fl"]}">{m_svg}</g>'
            f"</g></g>"
        )

        bm_css, bm_cls = _master_beam_css(uid, side, total_s)
        css_rules.append(bm_css)

        beam_shift = -98 if side == "L" else -60
        beam_glow = c.get("master_beam", "#ff4778" if mode == "dark" else "#d9164d")
        beam_core = c.get("master_spark", "#ffe47a" if mode == "dark" else "#e69512")
        beam_svg = (
            f'<svg x="0" y="0" width="100%" overflow="visible">'
            f'<g class="{bm_cls["beam_vis"]}"><g transform="translate({beam_shift},0)">'
            f'<line x1="158" y1="-26.4" x2="100%" y2="-26.4" stroke="{beam_glow}" stroke-width="4.6" stroke-linecap="round" opacity="0.5"/>'
            f'<line x1="158" y1="-26.4" x2="100%" y2="-26.4" stroke="{beam_glow}" stroke-width="2.0" stroke-linecap="round"/>'
            f'<line class="{bm_cls["beam_dash"]}" x1="158" y1="-26.4" x2="100%" y2="-26.4" stroke="{beam_core}" stroke-width="1.2" stroke-dasharray="6 10" stroke-linecap="round"/>'
            f"</g></g></svg>"
        )

        if hasattr(m_mod, "draw_sparks"):
            sp_svg, sp_css = m_mod.draw_sparks(c, f"{uid}sp", delay=0, mode=mode, total_s=total_s)
            if sp_css:
                css_rules.append(sp_css)
        else:
            sp_svg = _default_sparks_svg(c)

        sp_x = 60 if side == "L" else -60
        sp_sx = SPRITE if side == "L" else -SPRITE
        sparks_group = (
            f'<g class="{bm_cls["spark_vis"]}">'
            f'<g transform="translate({sp_x},-26.4) scale({rig.fmt(sp_sx, 3)},{rig.fmt(SPRITE, 3)})">'
            f"{sp_svg}"
            f"</g></g>"
        )

        return (
            f'<g style="--d:{d_sec}s">'
            f'<svg x="{anchor_x}" y="0" width="100%" overflow="visible">{tardis_group}{sparks_group}</svg>'
            f'<svg x="{opp_anchor}" y="0" width="100%" overflow="visible">{disguise_group}{master_group}</svg>'
            f"{beam_svg}"
            f"</g>",
            css_rules,
        )

    # --- 6. Missy floating down under open umbrella ---
    if kind == "missy":
        ms_mod = sprites["missy"]
        ms_css_mv, ms_cls = _missy_float_css(uid, total_s)
        css_rules.append(ms_css_mv)

        ms_svg, ms_css = ms_mod.draw(
            c,
            f"{uid}ms",
            delay=0,
            mode=mode,
            mirrored=mirrored_enemy,
            total_s=total_s,
        )
        if ms_css:
            css_rules.append(ms_css)

        ms_x = INSET + 82 if side == "L" else -(INSET + 82)
        sx = -SPRITE if mirrored_enemy else SPRITE
        actors_svg = (
            f'<g class="{ms_cls["vis"]}">'
            f'<g transform="translate({rig.fmt(ms_x)},0)">'
            f'<g class="{ms_cls["mv"]}">'
            f'<g transform="scale({rig.fmt(sx, 3)},{rig.fmt(SPRITE, 3)})">{ms_svg}</g>'
            f"</g></g></g>"
        )
        return (
            f'<svg x="{anchor_x}" y="0" width="100%" overflow="visible">'
            f'<g style="--d:{d_sec}s">{tardis_group}{actors_svg}</g>'
            f"</svg>",
            css_rules,
        )

    # --- 7. STRETCH: The Silence standing mid-strip ---
    if kind == "silence":
        sil_mod = sprites["silence"]
        sil_svg, sil_css = sil_mod.draw(
            c,
            f"{uid}sl",
            delay=0,
            mode=mode,
            mirrored=mirrored_enemy,
            total_s=total_s,
        )
        if sil_css:
            css_rules.append(sil_css)

        vis_cls = f"vs-{uid}"
        css_rules.append(_fade_envelope_css(f"k-{vis_cls}", vis_cls, total_s, 2.2, 2.4, 14.8, 16.0))
        sx = -SPRITE if mirrored_enemy else SPRITE
        silence_group = (
            f'<svg x="50%" y="0" width="100%" overflow="visible">'
            f'<g class="{vis_cls}">'
            f'<g transform="scale({rig.fmt(sx, 3)},{rig.fmt(SPRITE, 3)})">{sil_svg}</g>'
            f"</g></svg>"
        )
        return (
            f'<g style="--d:{d_sec}s">'
            f'<svg x="{anchor_x}" y="0" width="100%" overflow="visible">{tardis_group}</svg>'
            f"{silence_group}"
            f"</g>",
            css_rules,
        )

    # --- 8. Weeping Angel ---
    if kind == "angel":
        ang_mod = sprites["weeping_angel"]
        action_seq = [(t, pose) for t, _, pose in ANGEL_JUMPS]
        ang_svg, ang_css = ang_mod.draw(
            c,
            f"{uid}a",
            delay=0,
            mode=mode,
            mirrored=mirrored_enemy,
            total_s=total_s,
            action_seq=action_seq,
        )
        if ang_css:
            css_rules.append(ang_css)

        mv_cls = f"mv-{uid}"
        vis_cls = f"vs-{uid}"
        css_rules.append(_angel_jump_css(side, f"k-{mv_cls}", mv_cls, total_s))
        css_rules.append(_fade_envelope_css(f"k-{vis_cls}", vis_cls, total_s, 2.30, 2.40, 14.5, 16.0))
        sx = -SPRITE if mirrored_enemy else SPRITE
        actors_svg = (
            f'<g class="{vis_cls}"><g class="{mv_cls}">'
            f'<g transform="scale({rig.fmt(sx, 3)},{rig.fmt(SPRITE, 3)})">{ang_svg}</g>'
            f"</g></g>"
        )
        return (
            f'<svg x="{anchor_x}" y="0" width="100%" overflow="visible">'
            f'<g style="--d:{d_sec}s">{tardis_group}{actors_svg}</g>'
            f"</svg>",
            css_rules,
        )

    # --- 9. Enemy Squad March (Daleks, Cybermen, Sontarans, Silurians, Davros, Vashta, Adipose, Ice Warriors, Ood, Zygon) ---
    mv_cls = f"mv-{uid}"
    vis_cls = f"vs-{uid}"

    pause_cfg: tuple[float, float, float] | None = None
    walk_iv: list[tuple[float, float]] = [(2.0, 12.4)]
    march_end = 12.4

    if kind == "ice_warrior":
        pause_cfg = (6.2, 8.8, 0.52)
        walk_iv = [(2.0, 6.2), (8.8, 12.4)]
    elif kind == "zygon":
        pause_cfg = (6.8, 8.2, 0.52)
        walk_iv = [(2.0, 6.8), (8.2, 12.4)]
    elif kind == "adipose":
        march_end = 12.2
        walk_iv = [(2.0, 12.2)]

    css_rules.append(_enemy_march_css(side, f"k-{mv_cls}", mv_cls, total_s, pause=pause_cfg, t_end=march_end))
    css_rules.append(_fade_envelope_css(f"k-{vis_cls}", vis_cls, total_s, 1.9, 2.1, 14.5, 16.0))

    sx = -SPRITE if mirrored_enemy else SPRITE
    trail_dir = 1.0 if side == "L" else -1.0

    squad_specs: list[tuple[str, float, dict[str, Any]]]
    if kind == "daleks":
        squad_specs = [
            ("dalek", 0.0, {"variant": "gold", "phase": 0.0}),
            ("dalek", 44.0, {"variant": "red", "phase": 0.45, "delay": 0.35}),
        ]
    elif kind == "davros":
        squad_specs = [
            ("dalek", -34.0, {"variant": "gold", "phase": 0.15}),
            ("davros", 8.0, {}),
            ("dalek", 50.0, {"variant": "red", "phase": 0.65, "delay": 0.4}),
        ]
    elif kind == "cybermen":
        squad_specs = [
            ("cyberman", 0.0, {"phase": 0.0}),
            ("cyberman", 36.0, {"phase": 0.0}),
        ]
    elif kind == "sontarans":
        squad_specs = [
            ("sontaran", 0.0, {"phase": 0.0}),
            ("sontaran", 38.0, {"phase": 0.5}),
        ]
    elif kind == "silurians":
        squad_specs = [
            ("silurian", 0.0, {"phase": 0.0}),
            ("silurian", 40.0, {"phase": 0.5}),
        ]
    elif kind == "vashta":
        squad_specs = [("vashta", 0.0, {"phase": 0.0})]
    elif kind == "adipose":
        squad_specs = [("adipose", 10.0, {})]
    elif kind == "ice_warrior":
        squad_specs = [
            ("ice_warrior", 0.0, {"phase": 0.0}),
            ("ice_warrior", 42.0, {"phase": 0.5}),
        ]
    elif kind == "ood":
        squad_specs = [
            ("ood", 0.0, {"phase": 0.0}),
            ("ood", 36.0, {"phase": 0.5}),
        ]
    elif kind == "zygon":
        squad_specs = [("zygon", 0.0, {"phase": 0.0})]
    else:
        raise ValueError(f"Unknown visit kind: {kind!r}")

    members_svg: list[str] = []
    for m_i, (sname, offset, extra) in enumerate(squad_specs):
        mod = sprites[sname]
        m_uid = f"{uid}m{m_i}"
        kw = dict(extra)
        m_delay = kw.pop("delay", 0)
        m_svg, m_css = mod.draw(
            c,
            m_uid,
            delay=m_delay,
            mode=mode,
            mirrored=mirrored_enemy,
            total_s=total_s,
            walk_intervals=walk_iv,
            **kw,
        )
        if m_css:
            css_rules.append(m_css)
        dx = offset * trail_dir
        if abs(dx) > 1e-3:
            members_svg.append(
                f'<g transform="translate({rig.fmt(dx)},0) scale({rig.fmt(sx, 3)},{rig.fmt(SPRITE, 3)})">{m_svg}</g>'
            )
        else:
            members_svg.append(
                f'<g transform="scale({rig.fmt(sx, 3)},{rig.fmt(SPRITE, 3)})">{m_svg}</g>'
            )

    actors_svg = f'<g class="{vis_cls}"><g class="{mv_cls}">{"".join(members_svg)}</g></g>'
    return (
        f'<svg x="{anchor_x}" y="0" width="100%" overflow="visible">'
        f'<g style="--d:{d_sec}s">{tardis_group}{actors_svg}</g>'
        f"</svg>",
        css_rules,
    )


# ---------------------------------------------------------------------------
# SVG Path Compactor & Minifier
# ---------------------------------------------------------------------------

_PATH_TOKEN_RE = re.compile(r"[MmLlHhVvCcSsQqTtAaZz]|[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?")

_CMD_ARITY = {
    "M": 2, "m": 2,
    "L": 2, "l": 2,
    "H": 1, "h": 1,
    "V": 1, "v": 1,
    "C": 6, "c": 6,
    "S": 4, "s": 4,
    "Q": 4, "q": 4,
    "T": 2, "t": 2,
    "A": 7, "a": 7,
    "Z": 0, "z": 0,
}


def _pack_nums(nums: list[str]) -> str:
    out: list[str] = []
    for n in nums:
        if not out:
            out.append(n)
        elif n.startswith("-"):
            out.append(n)
        else:
            out.append(" " + n)
    return "".join(out)


def compact_path(d: str) -> str:
    tokens = _PATH_TOKEN_RE.findall(d)
    if not tokens:
        return d

    i = 0
    n_tok = len(tokens)
    cx = cy = 0.0
    sx = sy = 0.0
    out_cmds: list[tuple[str, list[str]]] = []

    try:
        while i < n_tok:
            tok = tokens[i]
            if not tok[0].isalpha():
                return d
            cmd = tok
            i += 1
            arity = _CMD_ARITY[cmd]
            if arity == 0:
                out_cmds.append(("z", []))
                cx, cy = sx, sy
                continue

            first_pair = True
            while i < n_tok and not tokens[i][0].isalpha():
                eff = cmd
                if not first_pair:
                    if cmd == "M":
                        eff = "L"
                    elif cmd == "m":
                        eff = "l"
                first_pair = False

                if i + arity > n_tok:
                    return d
                vals = [float(tokens[i + k]) for k in range(arity)]
                i += arity

                is_rel = eff.islower()
                up = eff.upper()

                if up == "M":
                    nx = (cx + vals[0]) if is_rel else vals[0]
                    ny = (cy + vals[1]) if is_rel else vals[1]
                    rnx, rny = round(nx, 1), round(ny, 1)
                    if not out_cmds:
                        out_cmds.append(("M", [rig.fmt(rnx, 1), rig.fmt(rny, 1)]))
                    else:
                        dx, dy = round(rnx - cx, 1), round(rny - cy, 1)
                        out_cmds.append(("m", [rig.fmt(dx, 1), rig.fmt(dy, 1)]))
                    cx, cy = rnx, rny
                    sx, sy = rnx, rny
                elif up == "L":
                    nx = (cx + vals[0]) if is_rel else vals[0]
                    ny = (cy + vals[1]) if is_rel else vals[1]
                    rnx, rny = round(nx, 1), round(ny, 1)
                    dx, dy = round(rnx - cx, 1), round(rny - cy, 1)
                    if dx == 0 and dy == 0:
                        pass
                    elif dy == 0:
                        out_cmds.append(("h", [rig.fmt(dx, 1)]))
                    elif dx == 0:
                        out_cmds.append(("v", [rig.fmt(dy, 1)]))
                    else:
                        out_cmds.append(("l", [rig.fmt(dx, 1), rig.fmt(dy, 1)]))
                    cx, cy = rnx, rny
                elif up == "H":
                    nx = (cx + vals[0]) if is_rel else vals[0]
                    rnx = round(nx, 1)
                    dx = round(rnx - cx, 1)
                    if dx != 0:
                        out_cmds.append(("h", [rig.fmt(dx, 1)]))
                    cx = rnx
                elif up == "V":
                    ny = (cy + vals[0]) if is_rel else vals[0]
                    rny = round(ny, 1)
                    dy = round(rny - cy, 1)
                    if dy != 0:
                        out_cmds.append(("v", [rig.fmt(dy, 1)]))
                    cy = rny
                elif up in ("C", "S", "Q", "T"):
                    rel_nums: list[str] = []
                    for k in range(0, arity, 2):
                        px_v = (cx + vals[k]) if is_rel else vals[k]
                        py_v = (cy + vals[k + 1]) if is_rel else vals[k + 1]
                        dx = round(round(px_v, 1) - cx, 1)
                        dy = round(round(py_v, 1) - cy, 1)
                        rel_nums.extend([rig.fmt(dx, 1), rig.fmt(dy, 1)])
                    nx = (cx + vals[-2]) if is_rel else vals[-2]
                    ny = (cy + vals[-1]) if is_rel else vals[-1]
                    cx, cy = round(nx, 1), round(ny, 1)
                    out_cmds.append((up.lower(), rel_nums))
                elif up == "A":
                    rx_v, ry_v, rot, laf, swf, ex, ey = vals
                    nx = (cx + ex) if is_rel else ex
                    ny = (cy + ey) if is_rel else ey
                    rnx, rny = round(nx, 1), round(ny, 1)
                    dx, dy = round(rnx - cx, 1), round(rny - cy, 1)
                    cx, cy = rnx, rny
                    out_cmds.append((
                        "a",
                        [
                            rig.fmt(rx_v, 1),
                            rig.fmt(ry_v, 1),
                            rig.fmt(rot, 1),
                            str(int(round(laf))),
                            str(int(round(swf))),
                            rig.fmt(dx, 1),
                            rig.fmt(dy, 1),
                        ],
                    ))
    except Exception:
        return d

    pieces: list[str] = []
    prev_cmd = ""
    for c_letter, nums in out_cmds:
        if c_letter == "z":
            pieces.append("z")
            prev_cmd = "z"
            continue
        if c_letter == prev_cmd and c_letter not in ("M", "m", "a"):
            packed = _pack_nums(nums)
            if packed and not packed.startswith("-"):
                pieces.append(" " + packed)
            else:
                pieces.append(packed)
        else:
            pieces.append(c_letter + _pack_nums(nums))
            prev_cmd = c_letter
    return "".join(pieces)


_NUM_ATTRS = frozenset({
    "x", "y", "cx", "cy", "r", "rx", "ry", "x1", "y1", "x2", "y2",
    "width", "height", "stroke-width", "opacity", "fill-opacity", "stroke-opacity",
    "font-size", "letter-spacing",
})
_FLOAT_RE = re.compile(r"^-?(?:\d+\.\d+|\d+)$")
_POINTS_NUM_RE = re.compile(r"-?(?:\d+\.?\d*|\.\d+)")
_TF_NUM_RE = re.compile(r"-?(?:\d+\.\d+)")


def _round_attr(name: str, val: str) -> str:
    if name == "d":
        return compact_path(val)
    if name in _NUM_ATTRS and _FLOAT_RE.match(val.strip()):
        dec = 2 if "opacity" in name or name in ("font-size", "letter-spacing") else 1
        return rig.fmt(float(val), dec)
    if name == "points":
        nums = [rig.fmt(float(m), 1) for m in _POINTS_NUM_RE.findall(val)]
        pairs = [f"{nums[i]},{nums[i + 1]}" for i in range(0, len(nums) - 1, 2)]
        return " ".join(pairs)
    if name == "transform":
        def _r(m: re.Match[str]) -> str:
            return rig.fmt(float(m.group(0)), 3)
        return re.sub(r"\s*,\s*", ",", re.sub(r"\s+", " ", _TF_NUM_RE.sub(_r, val.strip())))
    return val


# ---------------------------------------------------------------------------
# CSS Deduplicator & Lowercase Short-Name Renamer
# ---------------------------------------------------------------------------

_KF_RE = re.compile(r"@keyframes\s+([a-zA-Z0-9_-]+)\s*\{")
_CLASS_SEL_RE = re.compile(r"\.([a-zA-Z][a-zA-Z0-9_-]*)")
_URL_REF_RE = re.compile(r"url\(#([^)]+)\)")


def _extract_balanced(css: str, start_brace: int) -> int:
    depth = 0
    for idx in range(start_brace, len(css)):
        ch = css[idx]
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return idx
    return len(css) - 1


def _parse_css_blocks(raw_css: str) -> tuple[dict[str, str], list[tuple[str, str]]]:
    css = re.sub(r"/\*.*?\*/", "", raw_css, flags=re.S)
    keyframes: dict[str, str] = {}
    rules: list[tuple[str, str]] = []
    i = 0
    n = len(css)
    while i < n:
        while i < n and css[i].isspace():
            i += 1
        if i >= n:
            break
        if css.startswith("@keyframes", i):
            m = _KF_RE.match(css, i)
            if not m:
                break
            name = m.group(1)
            brace = m.end() - 1
            end = _extract_balanced(css, brace)
            body = re.sub(r"\s+", " ", css[brace + 1 : end]).strip()
            body = re.sub(r"\s*([{:;,}])\s*", r"\1", body)
            body = body.replace(";}", "}")
            keyframes[name] = body
            i = end + 1
        else:
            brace = css.find("{", i)
            if brace < 0:
                break
            sel = re.sub(r"\s+", " ", css[i:brace]).strip()
            end = _extract_balanced(css, brace)
            body = re.sub(r"\s+", " ", css[brace + 1 : end]).strip()
            body = re.sub(r"\s*([:;,])\s*", r"\1", body).rstrip(";")
            body = re.sub(r"calc\(([^)]+)\)", lambda cm: "calc(" + re.sub(r"\s*([+-])\s*", r" \1 ", cm.group(1)) + ")", body)
            if sel and body:
                rules.append((sel, body))
            i = end + 1
    return keyframes, rules


def _ancestors(el: ET.Element, parent_map: dict[ET.Element, ET.Element]) -> list[ET.Element]:
    res = []
    cur = el
    while cur in parent_map:
        cur = parent_map[cur]
        res.append(cur)
    return res


def _b36(n: int) -> str:
    """Compact strictly-lowercase base-36 token (0-9a-z)."""
    digits = "0123456789abcdefghijklmnopqrstuvwxyz"
    if n == 0:
        return "0"
    out = []
    while n > 0:
        n, r = divmod(n, 36)
        out.append(digits[r])
    return "".join(reversed(out))


def _minify_svg_and_css(svg_body: str, raw_css: str, defs_extra: str, total_s: float) -> str:
    """Minify SVG markup & CSS: hoist/dedupe defs, dedupe static geometry & @keyframes, shorten names."""
    NS = "http://www.w3.org/2000/svg"
    ET.register_namespace("", NS)

    doc_xml = (
        f'<svg xmlns="{NS}" width="100%" height="100%">'
        f"<defs>{defs_extra}</defs>"
        f"{svg_body}"
        f"</svg>"
    )
    root = ET.fromstring(doc_xml)
    defs_el = root.find(f"{{{NS}}}defs")
    assert defs_el is not None

    # 1. Compact paths and round attributes
    for el in root.iter():
        for attr_k in list(el.attrib.keys()):
            el.attrib[attr_k] = _round_attr(attr_k, el.attrib[attr_k])

    # 1b. Hoist nested <defs> into root <defs> and deduplicate identical definitions
    parent_map_init: dict[ET.Element, ET.Element] = {}
    for parent in root.iter():
        for child in parent:
            parent_map_init[child] = parent

    nested_defs = [el for el in root.iter(f"{{{NS}}}defs") if el is not defs_el]
    for nd in nested_defs:
        for ch in list(nd):
            nd.remove(ch)
            defs_el.append(ch)
        p = parent_map_init.get(nd)
        if p is not None:
            p.remove(nd)

    def_sig_to_id: dict[str, str] = {}
    def_id_remap: dict[str, str] = {}
    for ch in list(defs_el):
        orig_id = ch.attrib.get("id")
        if not orig_id:
            continue
        clone = ET.fromstring(ET.tostring(ch, encoding="unicode"))
        del clone.attrib["id"]
        sig = ET.tostring(clone, encoding="unicode")
        if sig in def_sig_to_id:
            def_id_remap[orig_id] = def_sig_to_id[sig]
            defs_el.remove(ch)
        else:
            def_sig_to_id[sig] = orig_id

    if def_id_remap:
        for el in root.iter():
            for attr_k, attr_v in list(el.attrib.items()):
                if attr_k == "href" and attr_v.startswith("#"):
                    t = attr_v[1:]
                    if t in def_id_remap:
                        el.attrib[attr_k] = f"#{def_id_remap[t]}"
                elif "url(#" in attr_v:
                    el.attrib[attr_k] = _URL_REF_RE.sub(
                        lambda m: f"url(#{def_id_remap.get(m.group(1), m.group(1))})",
                        attr_v,
                    )

    # 2. Collect all classes actually used in SVG
    used_classes: set[str] = set()
    for el in root.iter():
        cls_attr = el.attrib.get("class")
        if cls_attr:
            used_classes.update(cls_attr.split())

    # 3. Parse & deduplicate @keyframes (strictly lowercase k0, k1, ..., ka, ...)
    keyframes, rules = _parse_css_blocks(raw_css)

    body_to_kf: dict[str, str] = {}
    old_to_new_kf: dict[str, str] = {}
    kf_out: list[str] = []
    for old_name, body in keyframes.items():
        if body not in body_to_kf:
            new_name = f"k{_b36(len(body_to_kf))}"
            body_to_kf[body] = new_name
            kf_out.append(f"@keyframes {new_name}{{{body}}}")
        old_to_new_kf[old_name] = body_to_kf[body]

    kf_replace_order = sorted(old_to_new_kf.keys(), key=len, reverse=True)
    kf_pat = (
        re.compile(r"\b(" + "|".join(re.escape(k) for k in kf_replace_order) + r")\b")
        if kf_replace_order
        else None
    )

    # 4. Shorten CSS class names (keep '.j' as 'j', rename others to strictly lowercase c0..cz, c10..)
    class_map: dict[str, str] = {"j": "j"}
    c_counter = 0

    def map_cls(name: str) -> str:
        nonlocal c_counter
        if name not in class_map:
            class_map[name] = f"c{_b36(c_counter)}"
            c_counter += 1
        return class_map[name]

    body_to_sels: dict[str, list[str]] = {}
    used_kfs: set[str] = set()

    for sel, body in rules:
        sel_parts = [s.strip() for s in sel.split(",") if s.strip()]
        kept_sels: list[str] = []
        for sp in sel_parts:
            classes_in_sp = _CLASS_SEL_RE.findall(sp)
            if classes_in_sp and not all(cl in used_classes for cl in classes_in_sp):
                continue
            new_sp = _CLASS_SEL_RE.sub(lambda m: "." + map_cls(m.group(1)), sp)
            kept_sels.append(new_sp)
        if not kept_sels:
            continue
        new_body = kf_pat.sub(lambda m: old_to_new_kf[m.group(1)], body) if kf_pat else body
        for kname in old_to_new_kf.values():
            if re.search(rf"\b{re.escape(kname)}\b", new_body):
                used_kfs.add(kname)
        body_to_sels.setdefault(new_body, []).extend(kept_sels)

    # Factor out the dominant shared full-loop animation shorthand to save ~15-20 KiB!
    dur_str = rig.fmt(total_s, 3)
    std_anim_re = re.compile(rf"^animation:(k[a-z0-9]+)\s+{re.escape(dur_str)}s\s+linear\s+var\(--d,0s\)\s+infinite\s+both$")
    shared_base_sels: list[str] = []
    factored_rules: list[str] = []
    other_rules: list[str] = []

    for body, sels in body_to_sels.items():
        uniq_sels = list(dict.fromkeys(sels))
        m = std_anim_re.match(body)
        if m:
            shared_base_sels.extend(uniq_sels)
            factored_rules.append(f"{','.join(uniq_sels)}{{animation-name:{m.group(1)}}}")
        else:
            other_rules.append(f"{','.join(uniq_sels)}{{{body}}}")

    final_kf_out = [k for k in kf_out if k.split("{", 1)[0].split()[1] in used_kfs]
    rule_out: list[str] = []
    if shared_base_sels:
        base_sels_uniq = ",".join(dict.fromkeys(shared_base_sels))
        rule_out.append(f"{base_sels_uniq}{{animation:{dur_str}s linear var(--d,0s) infinite both}}")
        rule_out.extend(factored_rules)
    rule_out.extend(other_rules)
    minified_css = "".join(final_kf_out) + "".join(rule_out)

    for el in root.iter():
        cls_attr = el.attrib.get("class")
        if cls_attr:
            mapped = [class_map[c_tok] for c_tok in cls_attr.split() if c_tok in class_map]
            if mapped:
                el.attrib["class"] = " ".join(dict.fromkeys(mapped))
            else:
                del el.attrib["class"]

    # 5. Deduplicate repeated static <g> subtrees AND static inner-child runs into <defs>/<use>
    def _has_dynamic_descendant(elem: ET.Element, check_self: bool = True) -> bool:
        it = elem.iter() if check_self else (s for ch in elem for s in ch.iter())
        for sub in it:
            if sub.attrib.get("id") or sub.attrib.get("class") or sub.attrib.get("clip-path"):
                return True
            sst = sub.attrib.get("style", "")
            if "animation" in sst or "--d" in sst:
                return True
        return False

    def _is_static_g(elem: ET.Element) -> bool:
        return elem.tag == f"{{{NS}}}g" and not _has_dynamic_descendant(elem, check_self=True)

    parent_map: dict[ET.Element, ET.Element] = {}
    for parent in root.iter():
        for child in parent:
            parent_map[child] = parent

    def _inside_defs(elem: ET.Element) -> bool:
        cur = elem
        while cur in parent_map:
            cur = parent_map[cur]
            if cur is defs_el:
                return True
        return False

    cand_groups: dict[str, list[ET.Element]] = {}
    for el in root.iter():
        if _inside_defs(el):
            continue
        if _is_static_g(el):
            ser = ET.tostring(el, encoding="unicode")
            if len(ser) >= 100:
                cand_groups.setdefault(ser, []).append(el)

    replaced_els: set[ET.Element] = set()
    def_idx = 0
    for ser, els in sorted(cand_groups.items(), key=lambda kv: len(kv[0]), reverse=True):
        live = [
            e for e in els
            if e not in replaced_els and not any(anc in replaced_els for anc in _ancestors(e, parent_map))
        ]
        if len(live) < 2:
            continue
        def_id = f"g{_b36(def_idx)}"
        def_idx += 1
        proto = ET.fromstring(ser)
        proto.attrib["id"] = def_id
        defs_el.append(proto)
        for e in live:
            p = parent_map[e]
            idx_in_p = list(p).index(e)
            use_el = ET.Element(f"{{{NS}}}use", {"href": f"#{def_id}"})
            p.remove(e)
            p.insert(idx_in_p, use_el)
            for sub in e.iter():
                replaced_els.add(sub)

    parent_map = {}
    for parent in root.iter():
        for child in parent:
            parent_map[child] = parent

    inner_cands: dict[str, list[tuple[ET.Element, list[ET.Element]]]] = {}
    for el in root.iter(f"{{{NS}}}g"):
        if _inside_defs(el):
            continue
        children = list(el)
        if not children:
            continue
        run: list[ET.Element] = []
        runs: list[list[ET.Element]] = []
        for ch in children:
            if ch.tag != f"{{{NS}}}use" and not _has_dynamic_descendant(ch, check_self=True):
                run.append(ch)
            else:
                if run:
                    runs.append(run)
                    run = []
        if run:
            runs.append(run)
        for r in runs:
            ser = "".join(ET.tostring(x, encoding="unicode") for x in r)
            if len(ser) >= 100:
                inner_cands.setdefault(ser, []).append((el, r))

    for ser, occs in sorted(inner_cands.items(), key=lambda kv: len(kv[0]), reverse=True):
        if len(occs) < 2:
            continue
        valid_occs = [(p, r) for p, r in occs if all(ch in list(p) for ch in r)]
        if len(valid_occs) < 2:
            continue
        def_id = f"g{_b36(def_idx)}"
        def_idx += 1
        wrapper = ET.Element(f"{{{NS}}}g", {"id": def_id})
        for ch in valid_occs[0][1]:
            wrapper.append(ET.fromstring(ET.tostring(ch, encoding="unicode")))
        defs_el.append(wrapper)
        for p, r in valid_occs:
            idx_in_p = list(p).index(r[0])
            for ch in r:
                p.remove(ch)
            p.insert(idx_in_p, ET.Element(f"{{{NS}}}use", {"href": f"#{def_id}"}))

    # 6. Normalize ALL SVG IDs to strictly lowercase unique d0..dz, d10.. and rewrite refs
    id_map: dict[str, str] = {}
    d_counter = 0
    for el in root.iter():
        old_id = el.attrib.get("id")
        if old_id:
            new_id = f"d{_b36(d_counter)}"
            d_counter += 1
            if old_id not in id_map:
                id_map[old_id] = new_id
            el.attrib["id"] = new_id

    for el in root.iter():
        for attr_k, attr_v in list(el.attrib.items()):
            if attr_k == "href" and attr_v.startswith("#"):
                target = attr_v[1:]
                if target in id_map:
                    el.attrib[attr_k] = f"#{id_map[target]}"
            elif "url(#" in attr_v:
                el.attrib[attr_k] = _URL_REF_RE.sub(
                    lambda m: f"url(#{id_map.get(m.group(1), m.group(1))})",
                    attr_v,
                )

    style_el = ET.Element(f"{{{NS}}}style")
    style_el.text = minified_css
    root.insert(0, style_el)

    if len(defs_el) == 0:
        root.remove(defs_el)

    return ET.tostring(root, encoding="unicode").replace(" />", "/>")


def _validate_svg(svg_str: str, label: str) -> None:
    root = ET.fromstring(svg_str)
    assert root.tag == "{http://www.w3.org/2000/svg}svg", f"{label}: bad root tag {root.tag}"
    assert "viewBox" not in root.attrib, f"{label}: root <svg> must NOT have viewBox"
    assert "<!DOCTYPE" not in svg_str, f"{label}: DTD forbidden"
    assert "<script" not in svg_str.lower(), f"{label}: <script> forbidden"
    assert "prefers-reduced-motion" not in svg_str.lower(), f"{label}: prefers-reduced-motion forbidden"
    assert "xlink:href" not in svg_str.lower(), f"{label}: xlink:href forbidden"
    stripped = svg_str.replace('xmlns="http://www.w3.org/2000/svg"', "")
    assert "http://" not in stripped and "https://" not in stripped, f"{label}: external URL found"

    ids: set[str] = set()
    ids_lower: set[str] = set()
    for el in root.iter():
        eid = el.attrib.get("id")
        if eid:
            assert re.fullmatch(r"[a-z0-9_-]+", eid), f"{label}: non-lowercase id {eid!r}"
            assert eid.lower() not in ids_lower, f"{label}: duplicate id {eid!r}"
            ids.add(eid)
            ids_lower.add(eid.lower())

    for el in root.iter():
        for k, v in el.attrib.items():
            if k == "href" and v.startswith("#"):
                assert v[1:] in ids, f"{label}: unresolved href {v!r}"
            for ref in _URL_REF_RE.findall(v):
                assert ref in ids, f"{label}: unresolved url(#{ref})"

    style_el = root.find("{http://www.w3.org/2000/svg}style")
    if style_el is not None and style_el.text:
        css = style_el.text
        for kf in re.findall(r"@keyframes\s+([a-zA-Z0-9_-]+)", css):
            assert re.fullmatch(r"[a-z0-9_-]+", kf), f"{label}: non-lowercase keyframe {kf!r}"
        for cl in _CLASS_SEL_RE.findall(css):
            assert re.fullmatch(r"[a-z0-9_-]+", cl), f"{label}: non-lowercase class {cl!r}"


# ---------------------------------------------------------------------------
# Strip Generation
# ---------------------------------------------------------------------------

def build_strip(mode: str, sprites: dict[str, Any], seq: list[tuple[str, str]]) -> str:
    total_s = len(seq) * CYCLE
    c = sprite_pkg.collect_colors(mode, sprites)
    css_chunks: list[str] = [rig.base_css()]
    visit_svgs: list[str] = []

    for idx, (side, kind) in enumerate(seq):
        v_svg, v_css = _build_visit(idx, side, kind, mode, c, sprites, total_s)
        visit_svgs.append(v_svg)
        css_chunks.extend(v_css)

    defs_extra = (
        f'<clipPath id="cdl"><rect x="{INSET}" y="-140" width="4000" height="170"/></clipPath>'
        f'<clipPath id="cdr"><rect x="-4000" y="-140" width="{4000 - INSET}" height="170"/></clipPath>'
    )

    body = (
        f'<svg y="100%" width="100%" overflow="visible">'
        f'<g transform="translate(0,-{BASELINE})">'
        f'{"".join(visit_svgs)}'
        f"</g></svg>"
    )

    svg = _minify_svg_and_css(body, "\n".join(css_chunks), defs_extra, total_s)
    _validate_svg(svg, f"tardis-strip-{mode}.svg")
    return svg


def _check_seq_rules(seq: list[tuple[str, str]], label: str) -> None:
    for i in range(len(seq)):
        s0, k0 = seq[i]
        s1, k1 = seq[(i + 1) % len(seq)]
        assert s0 != s1, f"{label}: repeated side {s0} at {i}->{i+1}"
        assert k0 != k1, f"{label}: repeated visit {k0} at {i}->{i+1}"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate Doctor Who UI theme JSONs and animated SVGs.")
    parser.add_argument(
        "--mode",
        choices=("auto", "core", "stretch"),
        default="auto",
        help="auto: ship stretch (34 visits) if both SVGs <= 400 KiB else core (32 visits).",
    )
    args = parser.parse_args(argv)

    _check_seq_rules(SEQ_CORE, "SEQ_CORE")
    _check_seq_rules(SEQ_STRETCH, "SEQ_STRETCH")

    sprites = sprite_pkg.load_all()
    stubs = [k for k, m in sprites.items() if getattr(m, "IS_STUB", False)]
    real = [k for k, m in sprites.items() if not getattr(m, "IS_STUB", False)]
    print(f"Loaded sprites: {len(real)} real, {len(stubs)} stubs {stubs}")

    wcag_ok = print_wcag_report()

    # Build & measure BOTH core (32 visits) and stretch (34 visits)
    core_svgs = {m: build_strip(m, sprites, SEQ_CORE) for m in THEMES}
    stretch_svgs = {m: build_strip(m, sprites, SEQ_STRETCH) for m in THEMES}

    print("\nSVG Size Comparison:")
    for tag, seq_ref, svgs in [
        ("WITHOUT stretch (32 visits)", SEQ_CORE, core_svgs),
        ("WITH stretch    (34 visits)", SEQ_STRETCH, stretch_svgs),
    ]:
        d_len = len(svgs["dark"].encode("utf-8"))
        l_len = len(svgs["light"].encode("utf-8"))
        print(
            f"  {tag} ({len(seq_ref) * CYCLE:.1f}s): "
            f"dark={d_len:,} B ({d_len / 1024:.1f} KiB), "
            f"light={l_len:,} B ({l_len / 1024:.1f} KiB)"
        )

    stretch_fits = all(len(s.encode("utf-8")) <= BUDGET_BYTES for s in stretch_svgs.values())
    if args.mode == "stretch" or (args.mode == "auto" and stretch_fits):
        chosen_seq = SEQ_STRETCH
        chosen_svgs = stretch_svgs
        chosen_label = "WITH stretch (34 visits)"
    else:
        chosen_seq = SEQ_CORE
        chosen_svgs = core_svgs
        chosen_label = "WITHOUT stretch (32 visits)"

    print(f"\nSelected output: {chosen_label} ({len(chosen_seq) * CYCLE:.1f}s total)")

    themes_dir = PLUGIN_DIR / "themes"
    assets_dir = PLUGIN_DIR / "assets"
    themes_dir.mkdir(parents=True, exist_ok=True)
    assets_dir.mkdir(parents=True, exist_ok=True)

    for mode, theme in THEMES.items():
        t_path = themes_dir / f"doctor-who-{mode}.json"
        t_path.write_text(json.dumps(theme, indent=2) + "\n", encoding="utf-8")

        s_path = assets_dir / f"tardis-strip-{mode}.svg"
        s_bytes = chosen_svgs[mode].encode("utf-8")
        s_path.write_bytes(s_bytes)
        kib = len(s_bytes) / 1024.0
        status = "OK" if len(s_bytes) <= BUDGET_BYTES else ("WARN>400KiB" if len(s_bytes) <= HARD_CAP_BYTES else "OVER_CAP")
        print(f"Wrote {s_path.relative_to(PLUGIN_DIR)}: {len(s_bytes):,} bytes ({kib:.1f} KiB) [{status}]")
        if len(s_bytes) > HARD_CAP_BYTES:
            print(f"ERROR: {s_path.name} exceeds 512 KiB hard cap!", file=sys.stderr)
            return 1

    if not wcag_ok:
        print("ERROR: One or more WCAG contrast checks reported LOW!", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

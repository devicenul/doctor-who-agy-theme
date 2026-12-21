"""Classic bronze/gold (and red Supreme variant) Dalek sprite module.

Local units, origin (0, 0) = base bottom-centre, facing -x.
HEIGHT = 62.0 (~34 px tall at SPRITE = 0.55).
Dome, dome lights, and eyestalk are grouped inside rig.joint(uid, "dome", ...)
so Phase 2 can easily add dome swivel animations.
"""

from __future__ import annotations

from typing import Any

from .. import rig

HEIGHT = 62.0
VARIANTS = ("gold", "red")

COLORS: dict[str, dict[str, str]] = {
    "dark": {
        # Bronze / Gold Dalek (Time War classic)
        "dalek_gold_hi": "#e2bd70",
        "dalek_gold_base": "#b88a3c",
        "dalek_gold_mid": "#8f6524",
        "dalek_gold_dark": "#573a11",
        "dalek_gold_edge": "#261808",
        "dalek_gold_globe": "#c99a4a",
        "dalek_gold_globe_dk": "#6e4b17",
        "dalek_gold_spec": "#fff0c2",
        "dalek_gold_slat": "#2a2016",
        "dalek_gold_slat_bar": "#a67d36",
        # Red Supreme Dalek variant
        "dalek_red_hi": "#e05f58",
        "dalek_red_base": "#b02626",
        "dalek_red_mid": "#801819",
        "dalek_red_dark": "#470b0d",
        "dalek_red_edge": "#240507",
        "dalek_red_globe": "#d9b057",
        "dalek_red_globe_dk": "#7d5b1a",
        "dalek_red_spec": "#ffe8cc",
        "dalek_red_slat": "#241414",
        "dalek_red_slat_bar": "#c99c47",
        # Shared hardware & lights
        "dalek_metal_hi": "#cfd8e6",
        "dalek_metal_mid": "#7b8799",
        "dalek_metal_dark": "#384152",
        "dalek_rubber": "#232833",
        "dalek_rubber_hi": "#4b5568",
        "dalek_eye_glow": "#59d8ff",
        "dalek_eye_core": "#e8fbff",
        "dalek_eye_ring": "#1d5b8c",
        "dalek_light_off": "#b59657",
        "dalek_light_on": "#fff7cc",
        "dalek_light_halo": "#ffd466",
    },
    "light": {
        # Bronze / Gold Dalek (deepened for warm parchment #f5f2ea)
        "dalek_gold_hi": "#d1a34b",
        "dalek_gold_base": "#9c6f22",
        "dalek_gold_mid": "#755013",
        "dalek_gold_dark": "#472f08",
        "dalek_gold_edge": "#241604",
        "dalek_gold_globe": "#b58431",
        "dalek_gold_globe_dk": "#5c3d0d",
        "dalek_gold_spec": "#fff3cf",
        "dalek_gold_slat": "#261d14",
        "dalek_gold_slat_bar": "#8f651d",
        # Red Supreme Dalek variant
        "dalek_red_hi": "#cf443e",
        "dalek_red_base": "#991b1d",
        "dalek_red_mid": "#6b0e11",
        "dalek_red_dark": "#3d0608",
        "dalek_red_edge": "#210305",
        "dalek_red_globe": "#c49635",
        "dalek_red_globe_dk": "#6e4d0e",
        "dalek_red_spec": "#ffecd6",
        "dalek_red_slat": "#241515",
        "dalek_red_slat_bar": "#b38329",
        # Shared hardware & lights
        "dalek_metal_hi": "#b8c3d4",
        "dalek_metal_mid": "#626f82",
        "dalek_metal_dark": "#2c3442",
        "dalek_rubber": "#1b2029",
        "dalek_rubber_hi": "#3f4959",
        "dalek_eye_glow": "#25a6e8",
        "dalek_eye_core": "#e8f8ff",
        "dalek_eye_ring": "#104570",
        "dalek_light_off": "#a8833e",
        "dalek_light_on": "#ffeca6",
        "dalek_light_halo": "#f0b429",
    },
}


def _globe(cx: float, cy: float, r: float, base: str, dk: str, hi: str, spec: str) -> str:
    """One metallic Dalek hemisphere (sense globe) with socket shadow and specular highlight."""
    f = rig.fmt
    return (
        f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r + 0.5)}" fill="{dk}" opacity="0.72"/>'
        f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="{base}"/>'
        f'<ellipse cx="{f(cx - r * 0.28)}" cy="{f(cy - r * 0.3)}" rx="{f(r * 0.4)}" ry="{f(r * 0.26)}" fill="{hi}" opacity="0.85"/>'
        f'<circle cx="{f(cx - r * 0.34)}" cy="{f(cy - r * 0.34)}" r="{f(r * 0.16)}" fill="{spec}"/>'
    )


def _hemispheres(p: dict[str, str]) -> str:
    """Four perspective rows of Dalek sense globes across the flared skirt."""
    # (y, row_left_x, row_right_x, radius, x_fracs)
    rows = (
        (-8.6, -18.5, 17.5, 2.7, (0.09, 0.33, 0.62, 0.88)),
        (-15.0, -17.0, 16.5, 2.55, (0.10, 0.34, 0.63, 0.88)),
        (-21.3, -15.4, 15.6, 2.35, (0.11, 0.35, 0.64, 0.88)),
        (-27.4, -13.9, 14.8, 2.15, (0.12, 0.36, 0.65, 0.88)),
    )
    parts: list[str] = []
    for y, xl, xr, r, fracs in rows:
        span = xr - xl
        for i, frac in enumerate(fracs):
            cx = xl + span * frac
            # Slightly narrower horizontal radius effect approximated by smaller edge globes
            ri = r * (0.86 if i in (0, 3) else 1.0)
            # Subtle rear-side darkening for 3D curvature
            g_base = p["globe_dk"] if i == 3 else p["globe"]
            parts.append(_globe(cx, y, ri, g_base, p["dark"], p["hi"], p["spec"]))
    return "".join(parts)


def _phase_delay(delay: Any, offset_s: float) -> Any:
    """Add a phase offset (seconds) to a numeric or CSS-expression delay."""
    if abs(offset_s) < 1e-6:
        return delay
    if isinstance(delay, (int, float)):
        return float(delay) + offset_s
    if isinstance(delay, str) and delay.strip():
        return f"calc({delay.strip()} + {rig.fmt(offset_s, 3)}s)"
    return offset_s


def draw(c: dict[str, str], uid: str, delay: Any = 0, **kwargs: Any) -> tuple[str, str]:
    """Render a classic bronze/gold or red Supreme Dalek facing -x."""
    raw_variant = str(kwargs.get("variant", "gold")).lower()
    v = raw_variant if raw_variant in VARIANTS else "gold"
    phase = float(kwargs.get("phase", 0.0) or 0.0)
    pre = f"dalek_{v}"

    p = {
        "hi": c[f"{pre}_hi"],
        "base": c[f"{pre}_base"],
        "mid": c[f"{pre}_mid"],
        "dark": c[f"{pre}_dark"],
        "edge": c[f"{pre}_edge"],
        "globe": c[f"{pre}_globe"],
        "globe_dk": c[f"{pre}_globe_dk"],
        "spec": c[f"{pre}_spec"],
        "slat": c[f"{pre}_slat"],
        "slat_bar": c[f"{pre}_slat_bar"],
    }
    m_hi = c["dalek_metal_hi"]
    m_mid = c["dalek_metal_mid"]
    m_dark = c["dalek_metal_dark"]
    rub = c["dalek_rubber"]
    rub_hi = c["dalek_rubber_hi"]
    eye_glow = c["dalek_eye_glow"]
    eye_core = c["dalek_eye_core"]
    eye_ring = c["dalek_eye_ring"]
    l_off = c["dalek_light_off"]
    l_on = c["dalek_light_on"]
    l_halo = c["dalek_light_halo"]

    # 1. Base fender & flared skirt (y = -32.8 to 0)
    skirt_svg = (
        # Ground bumper / fender
        f'<path d="M-23.2-1.2L-22.2-4.2L20-4.2L20.8-1.2L20.2 0L-22.6 0Z" '
        f'fill="{p["dark"]}" stroke="{p["edge"]}" stroke-width="0.6"/>'
        f'<path d="M-22.2-4.2L-8.5-4.2L-8.5-1.2L-23.2-1.2Z" fill="{p["mid"]}" opacity="0.85"/>'
        f'<path d="M-22.0-3.7L19.6-3.7" stroke="{p["hi"]}" stroke-width="0.7" opacity="0.75"/>'
        # Main flared skirt silhouette (asymmetric classic profile)
        f'<path d="M-21.2-4.0L-12.6-32.4L14.2-32.4L19.6-4.0Z" '
        f'fill="{p["base"]}" stroke="{p["edge"]}" stroke-width="0.7" stroke-linejoin="round"/>'
        # Left lit bevel panel
        f'<path d="M-21.2-4.0L-12.6-32.4L-5.4-32.4L-10.2-4.0Z" fill="{p["hi"]}" opacity="0.45"/>'
        # Mid-back darker panel
        f'<path d="M3.2-4.0L2.0-32.4L9.2-32.4L13.0-4.0Z" fill="{p["mid"]}" opacity="0.7"/>'
        # Far-right shadow panel
        f'<path d="M13.0-4.0L9.2-32.4L14.2-32.4L19.6-4.0Z" fill="{p["dark"]}" opacity="0.85"/>'
        # Panel divider seams
        f'<path d="M-10.2-4.0L-5.4-32.4M-2.2-4.0L-1.2-32.4M3.2-4.0L2.0-32.4M13.0-4.0L9.2-32.4" '
        f'stroke="{p["edge"]}" stroke-width="0.55" opacity="0.65"/>'
        # Subtle crisp highlight edge along front skirt corner
        f'<path d="M-20.4-4.5L-12.2-31.9" stroke="{p["spec"]}" stroke-width="0.8" opacity="0.55"/>'
        # Hemispheres (sense globes)
        + _hemispheres(p)
        # Waist collar rim
        + f'<path d="M-13.2-32.2L-12.4-34.0L14.0-34.0L14.8-32.2Z" '
        f'fill="{p["mid"]}" stroke="{p["edge"]}" stroke-width="0.55"/>'
        f'<path d="M-12.5-33.5L13.8-33.5" stroke="{p["hi"]}" stroke-width="0.65" opacity="0.8"/>'
    )

    # 2. Slatted shoulder section & gun boxes (y = -42.6 to -34.0)
    shoulder_slats = "".join(
        f'<path d="M{rig.fmt(xb)} -34.0L{rig.fmt(xt)} -41.4" stroke="{p["slat_bar"]}" stroke-width="1.35"/>'
        f'<path d="M{rig.fmt(xb - 0.5)} -34.0L{rig.fmt(xt - 0.5)} -41.4" stroke="{p["hi"]}" stroke-width="0.4" opacity="0.55"/>'
        for xb, xt in ((-7.2, -6.5), (-3.0, -2.6), (1.3, 1.3), (5.5, 5.2), (9.6, 9.0))
    )
    shoulders_svg = (
        f'<path d="M-12.4-34.0L-11.2-41.6L13.0-41.6L14.0-34.0Z" '
        f'fill="{p["slat"]}" stroke="{p["edge"]}" stroke-width="0.6"/>'
        + shoulder_slats
        # Gun-box housing (lower-front left)
        + f'<path d="M-13.0-34.0L-12.2-41.6L-8.8-41.6L-9.4-34.0Z" fill="{p["mid"]}" stroke="{p["edge"]}" stroke-width="0.5"/>'
        f'<path d="M-12.4-34.5L-11.7-41.2" stroke="{p["hi"]}" stroke-width="0.65" opacity="0.65"/>'
        # Top shoulder bevel plate
        f'<path d="M-11.8-41.4L-10.2-43.0L11.6-43.0L13.2-41.4Z" '
        f'fill="{p["base"]}" stroke="{p["edge"]}" stroke-width="0.55"/>'
        f'<path d="M-10.6-42.5L11.2-42.5" stroke="{p["hi"]}" stroke-width="0.7" opacity="0.8"/>'
    )

    # 3. Energy gunstick (whisk) — mounted lower-front, angled slightly down for crisp separation
    whisk_ribs = "".join(
        f'<line x1="{rig.fmt(x)}" y1="-36.2" x2="{rig.fmt(x)}" y2="-32.2" stroke="{m_hi}" stroke-width="0.65"/>'
        for x in (-14.8, -16.4, -18.0, -19.6, -21.2, -22.8, -24.2)
    )
    gun_inner = (
        f'<circle cx="-11.4" cy="-34.4" r="2.2" fill="{m_dark}" stroke="{p["edge"]}" stroke-width="0.5"/>'
        f'<rect x="-25.8" y="-34.85" width="14.4" height="1.3" rx="0.4" fill="{m_hi}" stroke="{m_dark}" stroke-width="0.35"/>'
        + whisk_ribs
        + f'<rect x="-26.4" y="-35.1" width="1.1" height="1.8" rx="0.3" fill="{m_dark}"/>'
    )
    gun_svg = rig.joint(uid, "gun", delay, (-11.4, -34.4), gun_inner)

    # 4. Manipulator arm (suction plunger) — mounted upper-front, angled upward for clear silhouette gap
    arm_inner = (
        f'<circle cx="-9.8" cy="-39.6" r="2.1" fill="{m_dark}" stroke="{p["edge"]}" stroke-width="0.5"/>'
        f'<path d="M-9.8-40.3L-21.6-42.6L-21.6-41.2L-9.8-38.9Z" fill="{m_mid}" stroke="{m_dark}" stroke-width="0.4"/>'
        f'<line x1="-10.2" y1="-40.0" x2="-21.4" y2="-42.2" stroke="{m_hi}" stroke-width="0.55" opacity="0.85"/>'
        # Telescoping collars
        f'<line x1="-13.6" y1="-41.1" x2="-13.6" y2="-39.5" stroke="{m_dark}" stroke-width="0.7"/>'
        f'<line x1="-17.6" y1="-41.9" x2="-17.6" y2="-40.3" stroke="{m_dark}" stroke-width="0.7"/>'
        # Classic rubber suction cup plunger
        f'<path d="M-21.2-41.9C-21.8-43.7 -24.4-45.2 -25.4-45.5L-26.0-39.1C-24.8-39.3 -21.8-40.2 -21.2-41.9Z" '
        f'fill="{rub}" stroke="{p["edge"]}" stroke-width="0.45"/>'
        f'<path d="M-25.4-45.2L-25.9-39.3" stroke="{rub_hi}" stroke-width="0.7" opacity="0.9"/>'
        f'<path d="M-22.0-42.5C-22.8-43.5 -24.2-44.2 -24.9-44.4" stroke="{rub_hi}" stroke-width="0.55" fill="none" opacity="0.75"/>'
    )
    arm_svg = rig.joint(uid, "arm", delay, (-9.8, -39.6), arm_inner)

    # 5. Slatted neck grille (y = -49.5 to -43.0)
    neck_struts = "".join(
        f'<line x1="{rig.fmt(x)}" y1="-43.0" x2="{rig.fmt(x)}" y2="-49.5" stroke="{p["mid"]}" stroke-width="1.15"/>'
        for x in (-6.8, -3.2, 0.8, 4.8, 8.2)
    )
    neck_svg = (
        f'<rect x="-8.6" y="-49.5" width="18.2" height="6.6" fill="{p["slat"]}" stroke="{p["edge"]}" stroke-width="0.5"/>'
        + neck_struts
        # Three horizontal metallic neck rings
        + f'<rect x="-10.2" y="-44.8" width="21.4" height="1.45" rx="0.6" fill="{p["base"]}" stroke="{p["edge"]}" stroke-width="0.45"/>'
        f'<line x1="-9.6" y1="-44.4" x2="10.4" y2="-44.4" stroke="{p["hi"]}" stroke-width="0.5" opacity="0.8"/>'
        f'<rect x="-9.9" y="-46.9" width="20.8" height="1.45" rx="0.6" fill="{p["base"]}" stroke="{p["edge"]}" stroke-width="0.45"/>'
        f'<line x1="-9.3" y1="-46.5" x2="10.1" y2="-46.5" stroke="{p["hi"]}" stroke-width="0.5" opacity="0.8"/>'
        f'<rect x="-9.6" y="-49.0" width="20.2" height="1.45" rx="0.6" fill="{p["base"]}" stroke="{p["edge"]}" stroke-width="0.45"/>'
        f'<line x1="-9.0" y1="-48.6" x2="9.8" y2="-48.6" stroke="{p["hi"]}" stroke-width="0.5" opacity="0.8"/>'
    )

    # 6. Dome + dome lights + eyestalk inside rig.joint(uid, "dome", ...) for Phase 2 swivel!
    lights_glow_inner = (
        # Front-left dome light glow cap
        f'<circle cx="-5.6" cy="-59.2" r="3.9" fill="{l_halo}" opacity="0.52"/>'
        f'<path d="M-7.2-57.6L-7.0-60.2C-6.8-61.0 -4.4-61.0 -4.2-60.1L-4.0-57.5Z" fill="{l_on}"/>'
        # Rear-right dome light glow cap
        f'<circle cx="6.8" cy="-59.1" r="3.9" fill="{l_halo}" opacity="0.52"/>'
        f'<path d="M5.2-57.5L5.4-60.1C5.6-61.0 8.0-61.0 8.2-60.1L8.4-57.5Z" fill="{l_on}"/>'
    )
    lights_svg = (
        # Static lamp bases & warm amber unlit glass core (always legible!)
        f'<path d="M-7.2-57.4L-7.0-60.2C-6.8-61.0 -4.4-61.0 -4.2-60.1L-4.0-57.4Z" '
        f'fill="{l_off}" stroke="{p["edge"]}" stroke-width="0.5"/>'
        f'<rect x="-7.6" y="-58.0" width="4.0" height="1.2" rx="0.4" fill="{p["dark"]}"/>'
        f'<path d="M5.2-57.4L5.4-60.1C5.6-61.0 8.0-61.0 8.2-60.1L8.4-57.4Z" '
        f'fill="{l_off}" stroke="{p["edge"]}" stroke-width="0.5"/>'
        f'<rect x="4.8" y="-58.0" width="4.0" height="1.2" rx="0.4" fill="{p["dark"]}"/>'
        # Flashing bright overlay
        + rig.joint(uid, "lights", delay, (0.5, -59.0), lights_glow_inner)
    )

    eye_inner = (
        f'<rect x="-20.4" y="-55.2" width="11.4" height="1.8" rx="0.6" fill="{m_mid}" stroke="{p["edge"]}" stroke-width="0.4"/>'
        f'<line x1="-19.8" y1="-54.8" x2="-9.4" y2="-54.8" stroke="{m_hi}" stroke-width="0.55" opacity="0.85"/>'
        # Classic dark/white eyestalk rings
        f'<line x1="-11.6" y1="-55.2" x2="-11.6" y2="-53.4" stroke="{p["edge"]}" stroke-width="0.85"/>'
        f'<line x1="-14.2" y1="-55.2" x2="-14.2" y2="-53.4" stroke="{p["edge"]}" stroke-width="0.85"/>'
        f'<line x1="-16.8" y1="-55.2" x2="-16.8" y2="-53.4" stroke="{p["edge"]}" stroke-width="0.85"/>'
        # Eyeball housing
        f'<ellipse cx="-20.9" cy="-54.3" rx="2.0" ry="2.7" fill="{p["dark"]}" stroke="{p["edge"]}" stroke-width="0.45"/>'
        f'<ellipse cx="-21.4" cy="-54.3" rx="1.2" ry="2.1" fill="{eye_ring}"/>'
        # Glowing blue iris lens
        f'<circle cx="-21.9" cy="-54.3" r="3.4" fill="{eye_glow}" opacity="0.34"/>'
        f'<ellipse cx="-21.6" cy="-54.3" rx="0.95" ry="1.6" fill="{eye_glow}"/>'
        f'<circle cx="-21.7" cy="-54.7" r="0.55" fill="{eye_core}"/>'
    )
    eyestalk_svg = rig.joint(uid, "eye", delay, (-9.2, -54.3), eye_inner)

    dome_inner = (
        # Main dome hemisphere
        f'<path d="M-11.0-49.2C-11.2-57.4 -5.8-61.8 0.5-61.8C6.8-61.8 12.2-57.4 12.0-49.2Z" '
        f'fill="{p["base"]}" stroke="{p["edge"]}" stroke-width="0.7"/>'
        # Front-left highlight crescent
        f'<path d="M-10.2-49.8C-10.0-56.2 -5.8-60.4 -1.4-61.0C-5.0-58.6 -6.2-54.2 -5.4-49.8Z" '
        f'fill="{p["hi"]}" opacity="0.62"/>'
        # Rear-right shadow crescent
        f'<path d="M5.6-49.8C6.2-54.8 4.4-58.8 1.6-61.2C7.4-60.6 11.4-56.6 11.4-49.8Z" '
        f'fill="{p["dark"]}" opacity="0.68"/>'
        # Top specular glints
        f'<path d="M-6.4-57.4C-4.4-59.6 -1.6-60.8 1.0-60.8" stroke="{p["spec"]}" stroke-width="1.0" fill="none" stroke-linecap="round" opacity="0.72"/>'
        # Brow rim band
        f'<path d="M-11.4-49.0L-11.2-50.6L12.2-50.6L12.4-49.0Z" fill="{p["mid"]}" stroke="{p["edge"]}" stroke-width="0.5"/>'
        f'<line x1="-10.8" y1="-50.0" x2="11.6" y2="-50.0" stroke="{p["hi"]}" stroke-width="0.6" opacity="0.75"/>'
        # Recessed front eye-slot
        f'<path d="M-10.8-52.8L-7.4-52.8L-7.4-55.8L-10.2-55.8Z" fill="{p["slat"]}" stroke="{p["edge"]}" stroke-width="0.4"/>'
        + lights_svg
        + eyestalk_svg
    )
    dome_svg = rig.joint(uid, "dome", delay, (0.5, -49.2), dome_inner)

    body_svg = skirt_svg + gun_svg + shoulders_svg + arm_svg + neck_svg + dome_svg
    hover_svg = rig.joint(uid, "hover", delay, (0, 0), body_svg)

    svg = rig.shadow(rx=22.0, ry=3.0, opacity=0.28, cx=-1.0, cy=0.0) + hover_svg

    # Ambient animations: out-of-sync hover bob, dome swivel+bob, flashing lights, scanning eyestalk
    d_hover = _phase_delay(delay, phase * 2.6)
    d_dome = _phase_delay(delay, phase * 5.2)
    d_lights = _phase_delay(delay, phase * 1.8)
    d_eye = _phase_delay(delay, phase * 4.2)
    css_parts = [
        rig.loop_css(
            uid,
            "hover",
            [
                (0, "transform:translateY(0)"),
                (50, "transform:translateY(-1.2px)"),
                (100, "transform:translateY(0)"),
            ],
            period_s=2.6,
            delay=d_hover,
            timing="ease-in-out",
        ),
        rig.loop_css(
            uid,
            "dome",
            [
                (0, "transform:translate(0,0) rotate(0deg)"),
                (22, "transform:translate(-1.9px,-0.5px) rotate(-3.2deg)"),
                (48, "transform:translate(0.4px,0.2px) rotate(0.8deg)"),
                (74, "transform:translate(1.8px,-0.4px) rotate(2.8deg)"),
                (100, "transform:translate(0,0) rotate(0deg)"),
            ],
            period_s=5.2,
            delay=d_dome,
            timing="ease-in-out",
        ),
        rig.loop_css(
            uid,
            "lights",
            [
                (0, "opacity:0.08"),
                (12, "opacity:1"),
                (28, "opacity:0.1"),
                (40, "opacity:0.95"),
                (56, "opacity:0.08"),
                (100, "opacity:0.08"),
            ],
            period_s=1.8,
            delay=d_lights,
            timing="ease-in-out",
        ),
        rig.loop_css(
            uid,
            "eye",
            [
                (0, "transform:rotate(0deg)"),
                (30, "transform:rotate(5.5deg)"),
                (62, "transform:rotate(-4deg)"),
                (82, "transform:rotate(2deg)"),
                (100, "transform:rotate(0deg)"),
            ],
            period_s=4.2,
            delay=d_eye,
            timing="ease-in-out",
        ),
    ]
    return svg, "\n".join(css_parts)

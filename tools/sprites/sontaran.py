"""Sontaran warrior sprite module for the Doctor Who theme.

Local coordinates: origin (0, 0) = feet bottom-centre, facing -x, ~60 units tall.
Stocky, broad-shouldered warrior with dome-shaped "potato" head, probic vent
collar, blue-grey metallic battle armour with chest seal/straps, thick legs, and
a Sontaran blaster/baton. Uses the full jointed walk rig with "stomp" gait.
"""

from __future__ import annotations

from typing import Any

try:
    from .. import rig
except ImportError:  # pragma: no cover - direct import fallback
    import rig  # type: ignore[no-redef]

HEIGHT = 60.0
GAIT = "stomp"

COLORS: dict[str, dict[str, str]] = {
    "dark": {
        "sontaran_skin": "#b89578",
        "sontaran_skin_hi": "#d8b89c",
        "sontaran_skin_sh": "#85644b",
        "sontaran_armor": "#586e8a",
        "sontaran_armor_hi": "#84a0c2",
        "sontaran_armor_sh": "#38485e",
        "sontaran_under": "#222c3b",
        "sontaran_trim": "#b0c4db",
        "sontaran_gun": "#3a4657",
        "sontaran_gun_hi": "#697c96",
        "sontaran_glow": "#6ee7ff",
        "sontaran_eye": "#1c222b",
        "sontaran_outline": "#121a26",
    },
    "light": {
        "sontaran_skin": "#a88062",
        "sontaran_skin_hi": "#c9a487",
        "sontaran_skin_sh": "#75543c",
        "sontaran_armor": "#465c75",
        "sontaran_armor_hi": "#708aa8",
        "sontaran_armor_sh": "#2c3b4d",
        "sontaran_under": "#1e2733",
        "sontaran_trim": "#9bb0c7",
        "sontaran_gun": "#2b3542",
        "sontaran_gun_hi": "#57687d",
        "sontaran_glow": "#0099cc",
        "sontaran_eye": "#141a21",
        "sontaran_outline": "#151d28",
    },
}


def _draw_boot(c: dict[str, str], cx: float, front: bool) -> str:
    body = c["sontaran_armor"] if front else c["sontaran_armor_sh"]
    hi = c["sontaran_armor_hi"] if front else c["sontaran_armor"]
    under = c["sontaran_under"]
    out = c["sontaran_outline"]
    # Thick armored boot, flat sole exactly on y=0
    x_toe = cx - 7.4
    x_heel = cx + 4.0
    return (
        f'<path d="M{rig.fmt(cx-3.2)},-5.5L{rig.fmt(cx+3.4)},-5.5'
        f'L{rig.fmt(x_heel)},-2L{rig.fmt(x_heel)},0L{rig.fmt(x_toe)},0'
        f'L{rig.fmt(x_toe)},-2.4Q{rig.fmt(cx-6.2)},-4.4 {rig.fmt(cx-3.2)},-5.5Z" '
        f'fill="{body}" stroke="{out}" stroke-width="0.8" stroke-linejoin="round"/>'
        f'<rect x="{rig.fmt(x_toe)}" y="-1.4" width="{rig.fmt(x_heel-x_toe)}" height="1.4" '
        f'fill="{under}"/>'
        f'<path d="M{rig.fmt(cx-6.6)},-2.3Q{rig.fmt(cx-5.2)},-3.8 {rig.fmt(cx-3.2)},-4.7" '
        f'fill="none" stroke="{hi}" stroke-width="0.9" stroke-linecap="round"/>'
        f'<line x1="{rig.fmt(cx-3.0)}" y1="-3.3" x2="{rig.fmt(cx+3.0)}" y2="-3.3" '
        f'stroke="{c["sontaran_trim"]}" stroke-width="0.6" opacity="0.85"/>'
    )


def _draw_leg(c: dict[str, str], uid: str, delay: Any, side: str, cx: float) -> str:
    front = side == "F"
    armor = c["sontaran_armor"] if front else c["sontaran_armor_sh"]
    hi = c["sontaran_armor_hi"] if front else c["sontaran_armor"]
    sh = c["sontaran_armor_sh"] if front else c["sontaran_under"]
    under = c["sontaran_under"]
    out = c["sontaran_outline"]

    ankle_svg = _draw_boot(c, cx, front)
    ankle_g = rig.joint(uid, f"ankle{side}", delay, (cx, -3.0), ankle_svg)

    # Thick armored shin (-12 to -3)
    shin_svg = (
        f'<path d="M{rig.fmt(cx-4.2)},-13.2L{rig.fmt(cx+4.2)},-13.2'
        f'L{rig.fmt(cx+3.8)},-3.5L{rig.fmt(cx-3.8)},-3.5Z" '
        f'fill="{armor}" stroke="{out}" stroke-width="0.8" stroke-linejoin="round"/>'
        # Knee pad ridge
        f'<path d="M{rig.fmt(cx-4.6)},-13.8Q{rig.fmt(cx-5.1)},-11.5 {rig.fmt(cx-3.9)},-9.6'
        f'L{rig.fmt(cx+2.4)},-10.2L{rig.fmt(cx+3.2)},-13.4Z" '
        f'fill="{hi}" stroke="{out}" stroke-width="0.7"/>'
        # Vertical shin seam & highlight edge
        f'<line x1="{rig.fmt(cx-3.2)}" y1="-9.2" x2="{rig.fmt(cx-2.9)}" y2="-4.4" '
        f'stroke="{hi}" stroke-width="0.9" stroke-linecap="round"/>'
        f'<line x1="{rig.fmt(cx+2.6)}" y1="-12" x2="{rig.fmt(cx+2.4)}" y2="-4.2" '
        f'stroke="{sh}" stroke-width="1.2"/>'
        + ankle_g
    )
    knee_g = rig.joint(uid, f"knee{side}", delay, (cx, -12.0), shin_svg)

    # Stocky armored thigh (-22 to -12)
    thigh_svg = (
        f'<path d="M{rig.fmt(cx-5.0)},-23.5L{rig.fmt(cx+5.0)},-23.5'
        f'L{rig.fmt(cx+4.5)},-11.5L{rig.fmt(cx-4.6)},-11.5Z" '
        f'fill="{armor}" stroke="{out}" stroke-width="0.8" stroke-linejoin="round"/>'
        f'<ellipse cx="{rig.fmt(cx)}" cy="-12.2" rx="4.2" ry="1.8" fill="{under}"/>'
        f'<path d="M{rig.fmt(cx-4.1)},-22L{rig.fmt(cx-3.8)},-14" '
        f'stroke="{hi}" stroke-width="1.0" stroke-linecap="round"/>'
        f'<line x1="{rig.fmt(cx+3.0)}" y1="-22.2" x2="{rig.fmt(cx+2.8)}" y2="-13.6" '
        f'stroke="{sh}" stroke-width="1.5"/>'
        + knee_g
    )
    return rig.joint(uid, f"hip{side}", delay, (cx, -22.0), thigh_svg)


def _draw_back_arm(c: dict[str, str], uid: str, delay: Any) -> str:
    armor_sh = c["sontaran_armor_sh"]
    armor = c["sontaran_armor"]
    under = c["sontaran_under"]
    trim = c["sontaran_trim"]
    out = c["sontaran_outline"]

    # Back forearm + heavy armored gauntlet
    fore_svg = (
        f'<path d="M1.8,-31.8L8.4,-31.8L7.4,-22.8L0.6,-22.8Z" '
        f'fill="{armor_sh}" stroke="{out}" stroke-width="0.8" stroke-linejoin="round"/>'
        f'<line x1="1.6" y1="-25.2" x2="7.2" y2="-25.2" stroke="{trim}" stroke-width="0.7" opacity="0.7"/>'
        # Clenched glove
        f'<rect x="0.4" y="-23.6" width="6.8" height="4.8" rx="1.9" '
        f'fill="{under}" stroke="{out}" stroke-width="0.8"/>'
    )
    el_g = rig.joint(uid, "elB", delay, (5.0, -31.0), fore_svg)

    upper_svg = (
        f'<path d="M0.6,-42.5L9.4,-41.2L8.8,-30.5L1.4,-30.5Z" '
        f'fill="{armor_sh}" stroke="{out}" stroke-width="0.8" stroke-linejoin="round"/>'
        # Back shoulder pauldron hint
        f'<path d="M0.5,-43.2Q6.8,-44.8 11.6,-39.5L9.2,-35.5L1.2,-36.5Z" '
        f'fill="{armor}" stroke="{out}" stroke-width="0.8"/>'
        + el_g
    )
    return rig.joint(uid, "shB", delay, (4.5, -40.0), upper_svg)


def _draw_front_arm(c: dict[str, str], uid: str, delay: Any) -> str:
    armor = c["sontaran_armor"]
    hi = c["sontaran_armor_hi"]
    sh = c["sontaran_armor_sh"]
    under = c["sontaran_under"]
    trim = c["sontaran_trim"]
    gun = c["sontaran_gun"]
    gun_hi = c["sontaran_gun_hi"]
    glow = c["sontaran_glow"]
    out = c["sontaran_outline"]

    # Forearm + gauntlet + classic Sontaran baton/blaster.
    # Angled slightly downward in rest pose so positive forward elbow flexion (+14..+34 deg)
    # levels the blaster straight forward along -x during the stomp.
    fore_svg = (
        f'<path d="M-4.6,-31.4L2.0,-30.2L-4.8,-23.4L-9.6,-26.6Z" '
        f'fill="{armor}" stroke="{out}" stroke-width="0.8" stroke-linejoin="round"/>'
        f'<path d="M-4.2,-30.6L-8.6,-27.0" stroke="{hi}" stroke-width="1.0" stroke-linecap="round"/>'
        # Cuff band
        f'<line x1="-5.2" y1="-28.6" x2="-1.8" y2="-25.2" stroke="{trim}" stroke-width="0.8"/>'
        # Sontaran baton/blaster angled along (-8,-24) -> (-22,-20.5)
        f'<path d="M-5.2,-26.6L-20.8,-22.2L-20.0,-19.0L-4.4,-23.4Z" '
        f'fill="{gun}" stroke="{out}" stroke-width="0.75" stroke-linejoin="round"/>'
        # Cooling ribs on barrel
        f'<path d="M-11.2,-24.9L-10.5,-21.9M-13.8,-24.2L-13.1,-21.2M-16.4,-23.4L-15.7,-20.4" '
        f'stroke="{gun_hi}" stroke-width="0.85"/>'
        # Top receiver highlight
        f'<line x1="-6.0" y1="-26.1" x2="-19.8" y2="-22.1" stroke="{gun_hi}" stroke-width="0.65"/>'
        # Emitter nozzle + glowing tip
        f'<circle cx="-21.0" cy="-20.4" r="1.9" fill="{glow}" opacity="0.45"/>'
        f'<circle cx="-20.8" cy="-20.4" r="1.05" fill="{glow}"/>'
        # Dark gloved fist gripping the baton
        f'<path d="M-9.8,-27.0Q-11.4,-25.2 -9.4,-23.0L-5.4,-22.4Q-3.8,-23.8 -5.0,-26.2Z" '
        f'fill="{under}" stroke="{out}" stroke-width="0.8"/>'
        f'<path d="M-9.0,-25.8L-6.2,-25.0" stroke="{trim}" stroke-width="0.6" opacity="0.6"/>'
    )
    el_g = rig.joint(uid, "elF", delay, (-1.0, -30.5), fore_svg)

    upper_svg = (
        f'<path d="M-6.4,-41.8L2.8,-41.2L2.2,-29.8L-5.2,-29.8Z" '
        f'fill="{armor}" stroke="{out}" stroke-width="0.8" stroke-linejoin="round"/>'
        f'<line x1="-5.2" y1="-39.5" x2="-4.3" y2="-31.4" stroke="{hi}" stroke-width="1.0" stroke-linecap="round"/>'
        f'<line x1="0.8" y1="-40.5" x2="0.6" y2="-31.0" stroke="{sh}" stroke-width="1.3"/>'
        # Prominent broad Sontaran shoulder pauldron
        f'<path d="M-8.8,-37.4Q-8.2,-44.4 -1.4,-44.6Q4.6,-44.5 5.2,-38.0Q0.2,-35.6 -8.8,-37.4Z" '
        f'fill="{armor}" stroke="{out}" stroke-width="0.85" stroke-linejoin="round"/>'
        f'<path d="M-7.5,-39.6Q-5.5,-43.4 -0.4,-43.6" '
        f'fill="none" stroke="{hi}" stroke-width="1.15" stroke-linecap="round"/>'
        f'<circle cx="-2.4" cy="-40.2" r="1.0" fill="{trim}"/>'
        + el_g
    )
    return rig.joint(uid, "shF", delay, (-2.0, -40.0), upper_svg)


def _draw_head(c: dict[str, str], uid: str, delay: Any) -> str:
    skin = c["sontaran_skin"]
    skin_hi = c["sontaran_skin_hi"]
    skin_sh = c["sontaran_skin_sh"]
    armor = c["sontaran_armor"]
    hi = c["sontaran_armor_hi"]
    under = c["sontaran_under"]
    trim = c["sontaran_trim"]
    eye = c["sontaran_eye"]
    out = c["sontaran_outline"]

    head_svg = (
        # Iconic wide dome-shaped "potato" head (top at y=-60)
        f'<path d="M-7.6,-45.0Q-10.2,-47.8 -9.4,-52.8Q-8.4,-59.8 -0.2,-60.0'
        f'Q8.8,-60.0 9.8,-52.6Q10.4,-47.2 7.4,-44.6Z" '
        f'fill="{skin}" stroke="{out}" stroke-width="0.85" stroke-linejoin="round"/>'
        # Back-of-head shadow crescent
        f'<path d="M2.4,-59.2Q8.6,-58.0 9.1,-52.2Q9.4,-47.4 6.6,-45.2'
        f'Q3.8,-46.4 3.4,-51.4Q3.2,-55.8 2.4,-59.2Z" '
        f'fill="{skin_sh}" opacity="0.65"/>'
        # Top-front dome highlight
        f'<path d="M-7.0,-54.8Q-5.4,-59.0 0.2,-59.0" '
        f'fill="none" stroke="{skin_hi}" stroke-width="1.35" stroke-linecap="round"/>'
        f'<ellipse cx="-4.2" cy="-56.0" rx="2.8" ry="1.4" fill="{skin_hi}" opacity="0.6"/>'
        # Subtle lumpy cranial crease lines
        f'<path d="M-5.2,-52.5Q-1.8,-53.4 1.8,-52.2" fill="none" stroke="{skin_sh}" stroke-width="0.6" opacity="0.7"/>'
        # Heavy scowling brow ridge on facing (-x) side
        f'<path d="M-9.3,-50.6Q-6.0,-52.2 -3.2,-50.2" '
        f'fill="none" stroke="{skin_sh}" stroke-width="1.3" stroke-linecap="round"/>'
        # Deep-set fierce eye + glint
        f'<ellipse cx="-6.6" cy="-49.3" rx="1.45" ry="0.95" fill="{eye}"/>'
        f'<circle cx="-7.0" cy="-49.5" r="0.38" fill="#ffffff" opacity="0.9"/>'
        # Squat bulbous Sontaran nose
        f'<path d="M-8.8,-48.2Q-10.0,-47.2 -8.2,-46.4" '
        f'fill="{skin_sh}" stroke="{out}" stroke-width="0.55" stroke-linecap="round"/>'
        # Stern downturned mouth line + lower lip highlight
        f'<path d="M-8.0,-44.8Q-5.4,-45.6 -3.6,-44.4" fill="none" stroke="{out}" stroke-width="0.9" stroke-linecap="round"/>'
        f'<path d="M-7.2,-44.0Q-5.6,-43.7 -4.6,-44.0" fill="none" stroke="{skin_hi}" stroke-width="0.5" opacity="0.7"/>'
        # Probic vent collar housing at rear (+x) base of skull
        f'<path d="M5.6,-48.6L10.6,-48.0L10.0,-42.8L4.8,-43.4Z" '
        f'fill="{armor}" stroke="{out}" stroke-width="0.75" stroke-linejoin="round"/>'
        f'<rect x="6.6" y="-47.0" width="2.8" height="2.4" rx="0.6" fill="{under}"/>'
        f'<line x1="7.2" y1="-46.4" x2="8.8" y2="-46.4" stroke="{trim}" stroke-width="0.5"/>'
        # Heavy ribbed neck collar ring (tucked cleanly into chest backplate)
        f'<path d="M-9.2,-44.4Q-0.2,-42.0 9.0,-43.8L10.0,-40.4Q-0.2,-38.4 -10.2,-40.6Z" '
        f'fill="{armor}" stroke="{out}" stroke-width="0.8" stroke-linejoin="round"/>'
        f'<path d="M-8.2,-43.3Q-2.0,-42.0 2.0,-42.0" fill="none" stroke="{hi}" stroke-width="0.9" stroke-linecap="round"/>'
        f'<circle cx="-5.8" cy="-42.2" r="0.65" fill="{trim}"/>'
        f'<circle cx="1.8" cy="-41.6" r="0.65" fill="{trim}"/>'
    )
    return rig.joint(uid, "head", delay, (0.0, -45.0), head_svg)


def _draw_torso(c: dict[str, str], uid: str, delay: Any, head_svg: str) -> str:
    armor = c["sontaran_armor"]
    hi = c["sontaran_armor_hi"]
    sh = c["sontaran_armor_sh"]
    under = c["sontaran_under"]
    trim = c["sontaran_trim"]
    glow = c["sontaran_glow"]
    out = c["sontaran_outline"]

    torso_svg = (
        # Broad stocky domed collar back-plate rising behind head base
        f'<path d="M-11.2,-42.8Q-13.8,-44.5 -10.8,-46.8Q0.0,-48.8 11.4,-46.2Q14.2,-44.2 12.2,-41.8Z" '
        f'fill="{sh}" stroke="{out}" stroke-width="0.8" stroke-linejoin="round"/>'
        # Massive barrel-chested armoured cuirass
        f'<path d="M-13.2,-41.0Q-14.2,-31.5 -11.4,-22.2L11.8,-22.0'
        f'Q14.8,-31.4 13.0,-41.2Q0.2,-44.8 -13.2,-41.0Z" '
        f'fill="{armor}" stroke="{out}" stroke-width="0.85" stroke-linejoin="round"/>'
        # Right/rear shadow half
        f'<path d="M4.2,-42.4L12.6,-41.0Q14.4,-31.4 11.4,-22.2L4.2,-22.2Z" '
        f'fill="{sh}" opacity="0.72"/>'
        # Front-left facing highlight rim
        f'<path d="M-12.0,-39.8Q-12.6,-32.5 -10.4,-24.2" '
        f'fill="none" stroke="{hi}" stroke-width="1.3" stroke-linecap="round"/>'
        # Heavy chest straps / cross harness
        f'<path d="M-9.8,-41.4L-5.0,-26.5M9.6,-40.8L4.8,-26.5" '
        f'stroke="{under}" stroke-width="2.4" stroke-linecap="round"/>'
        f'<path d="M-9.4,-41.0L-4.8,-27.2" stroke="{trim}" stroke-width="0.5" opacity="0.7"/>'
        # Central Sontaran chest plate seal / medallion
        f'<circle cx="-1.6" cy="-34.2" r="4.3" fill="{under}" stroke="{trim}" stroke-width="1.05"/>'
        f'<circle cx="-1.6" cy="-34.2" r="2.2" fill="{sh}" stroke="{hi}" stroke-width="0.65"/>'
        f'<circle cx="-1.6" cy="-34.2" r="0.85" fill="{glow}" opacity="0.85"/>'
        # Abdominal armor ribbing
        f'<path d="M-9.2,-28.2L9.4,-28.0M-9.6,-25.4L9.8,-25.2" '
        f'stroke="{sh}" stroke-width="0.9"/>'
        # Heavy tactical waist belt with pouches & buckle
        f'<rect x="-11.8" y="-24.8" width="23.8" height="4.2" rx="1.2" '
        f'fill="{under}" stroke="{out}" stroke-width="0.8"/>'
        f'<rect x="-4.4" y="-24.5" width="5.2" height="3.6" rx="0.7" '
        f'fill="{trim}" stroke="{out}" stroke-width="0.55"/>'
        f'<rect x="-10.6" y="-24.6" width="3.8" height="4.0" rx="0.7" '
        f'fill="{sh}" stroke="{out}" stroke-width="0.55"/>'
        f'<rect x="5.4" y="-24.6" width="4.4" height="4.0" rx="0.7" '
        f'fill="{sh}" stroke="{out}" stroke-width="0.55"/>'
        # Shoulder rivet accents
        f'<circle cx="-9.8" cy="-38.8" r="0.7" fill="{trim}"/>'
        f'<circle cx="9.6" cy="-38.4" r="0.7" fill="{trim}"/>'
        + head_svg
    )
    return rig.joint(uid, "torso", delay, (0.0, -23.0), torso_svg)


def draw(c: dict[str, str], uid: str, delay: Any = 0, **kwargs: Any) -> tuple[str, str]:
    """Render a Sontaran warrior in local units with optional stomp walk cycle."""
    safe_uid = rig.slug(uid)
    walk_intervals = kwargs.get("walk_intervals") or []
    total_s = float(kwargs.get("total_s") or rig.CYCLE)
    phase = float(kwargs.get("phase") or 0.0)
    step = float(kwargs.get("step") or 0.42)

    leg_b = _draw_leg(c, safe_uid, delay, "B", 3.2)
    arm_b = _draw_back_arm(c, safe_uid, delay)
    head_g = _draw_head(c, safe_uid, delay)
    torso_g = _draw_torso(c, safe_uid, delay, head_g)
    leg_f = _draw_leg(c, safe_uid, delay, "F", -2.2)
    arm_f = _draw_front_arm(c, safe_uid, delay)

    body_svg = rig.joint(
        safe_uid,
        "body",
        delay,
        (0.0, 0.0),
        leg_b + arm_b + torso_g + leg_f + arm_f,
    )
    svg = f'<g class="sp-{safe_uid}">{rig.shadow(rx=15.0, ry=2.6, opacity=0.25)}{body_svg}</g>'

    css = ""
    if walk_intervals:
        css = rig.gait_css(
            safe_uid,
            walk_intervals,
            total_s,
            step=step,
            preset=GAIT,
            delay=delay,
            phase=phase,
        )
    return svg, css

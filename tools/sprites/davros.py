"""Davros sprite module for the Doctor Who theme.

Local coordinates: origin (0, 0) = base bottom-centre, facing -x, ~64 units tall.
Half-Dalek black/silver life-support chair with glowing console LEDs, withered
pale-grey Kaled torso/head with glowing blue forehead third eye, robotic arm,
and crackling cyan-blue fingertip lightning fired during 5.0..7.5s & 10.5..14.0s.
"""

from __future__ import annotations

from typing import Any

try:
    from .. import rig
except ImportError:  # pragma: no cover - direct import fallback
    import rig  # type: ignore[no-redef]

HEIGHT = 64.0

COLORS: dict[str, dict[str, str]] = {
    "dark": {
        "davros_chair": "#252a34",
        "davros_chair_hi": "#4b5568",
        "davros_chair_sh": "#141820",
        "davros_metal": "#8c99ab",
        "davros_metal_sh": "#505a69",
        "davros_skin": "#a8a39a",
        "davros_skin_sh": "#6e6961",
        "davros_skin_hi": "#d1ccc2",
        "davros_eye": "#4de8ff",
        "davros_led": "#ff595e",
        "davros_bolt": "#80f4ff",
        "davros_outline": "#0f131a",
    },
    "light": {
        "davros_chair": "#1f242e",
        "davros_chair_hi": "#454f63",
        "davros_chair_sh": "#11141a",
        "davros_metal": "#758294",
        "davros_metal_sh": "#424b59",
        "davros_skin": "#8f8a80",
        "davros_skin_sh": "#5c574f",
        "davros_skin_hi": "#b8b2a8",
        "davros_eye": "#0099cc",
        "davros_led": "#d62828",
        "davros_bolt": "#00b4e6",
        "davros_outline": "#12161e",
    },
}

POSES: dict[str, dict[str, Any]] = {
    "idle": {"shF": 6, "bolt": {"o": 0.0, "sx": 0.5, "sy": 0.5}},
    "raise": {"shF": 44, "bolt": {"o": 0.0, "sx": 0.6, "sy": 0.6}},
    "zap_a": {"shF": 54, "bolt": {"o": 1.0, "sx": 1.05, "sy": 1.0}},
    "zap_b": {"shF": 48, "bolt": {"o": 0.85, "sx": 0.92, "sy": 1.15}},
    "zap_c": {"shF": 58, "bolt": {"o": 1.0, "sx": 1.1, "sy": 0.95}},
}

ACTION_SEQ: list[tuple[float, str]] = [
    (0.0, "idle"),
    (4.6, "idle"),
    (4.9, "raise"),
    (5.1, "zap_a"),
    (5.5, "zap_b"),
    (5.9, "zap_c"),
    (6.3, "zap_a"),
    (6.7, "zap_b"),
    (7.1, "zap_c"),
    (7.5, "idle"),
    (10.2, "idle"),
    (10.5, "raise"),
    (10.8, "zap_a"),
    (11.3, "zap_b"),
    (11.8, "zap_c"),
    (12.3, "zap_a"),
    (12.8, "zap_b"),
    (13.4, "zap_c"),
    (14.0, "idle"),
]


def _draw_chair(c: dict[str, str]) -> str:
    ch = c["davros_chair"]
    chi = c["davros_chair_hi"]
    csh = c["davros_chair_sh"]
    mt = c["davros_metal"]
    msh = c["davros_metal_sh"]
    led = c["davros_led"]
    eye = c["davros_eye"]
    out = c["davros_outline"]

    # Classic black flared Dalek lower travel chair + rows of metallic hemispheres
    hemi = "".join(
        f'<circle cx="{rig.fmt(x)}" cy="{rig.fmt(y)}" r="2.6" fill="{msh}" stroke="{out}" stroke-width="0.5"/>'
        f'<circle cx="{rig.fmt(x-0.7)}" cy="{rig.fmt(y-0.7)}" r="0.9" fill="{mt}"/>'
        for y, xs in ((-8.5, (-10.0, -2.0, 6.0)), (-17.5, (-8.5, -1.0, 6.0)))
        for x in xs
    )
    return (
        f'<path d="M-15.6,0L15.6,0L12.6,-25.0L-11.8,-25.0Z" '
        f'fill="{ch}" stroke="{out}" stroke-width="0.85" stroke-linejoin="round"/>'
        f'<path d="M3.0,-25.0L12.6,-25.0L15.6,0L4.4,0Z" fill="{csh}" opacity="0.6"/>'
        # Base skirt bumper band
        f'<rect x="-15.8" y="-2.6" width="31.6" height="2.6" rx="0.8" fill="{msh}" stroke="{out}" stroke-width="0.6"/>'
        # Front highlight panel line
        f'<line x1="-10.8" y1="-23.5" x2="-14.0" y2="-3.4" stroke="{chi}" stroke-width="0.95"/>'
        + hemi
        # Silver-rimmed control panel deck at waist height
        + f'<path d="M-14.2,-25.0L13.0,-25.0L11.6,-32.6L-11.4,-32.6Z" '
        f'fill="{msh}" stroke="{out}" stroke-width="0.8" stroke-linejoin="round"/>'
        f'<path d="M-13.2,-26.4L-4.2,-26.4L-4.2,-30.8L-10.6,-30.8Z" fill="{csh}" stroke="{out}" stroke-width="0.5"/>'
        # Glowing console indicator buttons
        f'<circle cx="-8.8" cy="-28.6" r="1.05" fill="{led}"/>'
        f'<circle cx="-6.0" cy="-28.6" r="0.95" fill="{eye}"/>'
        # Slanted black high-backed life-support chair collar behind torso
        f'<path d="M4.2,-32.4L12.8,-32.4L13.8,-56.4L6.8,-57.2Z" '
        f'fill="{ch}" stroke="{out}" stroke-width="0.8" stroke-linejoin="round"/>'
        f'<line x1="7.4" y1="-55.2" x2="5.2" y2="-34.0" stroke="{chi}" stroke-width="0.8"/>'
    )


def _draw_upper(c: dict[str, str], uid: str, delay: Any) -> str:
    ch = c["davros_chair"]
    chi = c["davros_chair_hi"]
    mt = c["davros_metal"]
    sk = c["davros_skin"]
    sks = c["davros_skin_sh"]
    skh = c["davros_skin_hi"]
    eye = c["davros_eye"]
    bolt = c["davros_bolt"]
    out = c["davros_outline"]

    torso = (
        # Withered armoured chest + heavy collar mantle
        f'<path d="M-6.4,-32.6L-7.2,-49.8L6.4,-50.6L8.2,-32.6Z" '
        f'fill="{ch}" stroke="{out}" stroke-width="0.8" stroke-linejoin="round"/>'
        f'<path d="M-8.8,-46.4Q-0.6,-52.0 8.6,-46.8L6.8,-42.2Q-0.6,-45.2 -7.2,-42.6Z" '
        f'fill="{mt}" stroke="{out}" stroke-width="0.7" stroke-linejoin="round"/>'
        f'<line x1="-5.8" y1="-44.0" x2="-5.4" y2="-34.2" stroke="{chi}" stroke-width="0.8"/>'
        # Withered grey-pale Davros skull & sunken face (top at y=-64)
        f'<path d="M-5.2,-51.0Q-6.8,-57.0 -4.8,-62.2Q-0.4,-64.8 4.4,-62.6'
        f'Q6.4,-57.4 4.8,-50.6Z" fill="{sk}" stroke="{out}" stroke-width="0.8"/>'
        f'<path d="M0.8,-63.2Q5.8,-61.0 4.8,-50.6L0.4,-50.8Z" fill="{sks}" opacity="0.65"/>'
        f'<path d="M-4.0,-60.4Q-1.8,-63.2 1.4,-62.8" fill="none" stroke="{skh}" stroke-width="0.9" stroke-linecap="round"/>'
        # Hollow dark eye sockets & snarling jaw crease
        f'<ellipse cx="-3.6" cy="-56.0" rx="1.25" ry="0.9" fill="{out}"/>'
        f'<path d="M-4.6,-52.4L-1.4,-52.6" stroke="{out}" stroke-width="0.8" stroke-linecap="round"/>'
        # Iconic glowing blue cybernetic third eye on forehead!
        f'<circle cx="-3.2" cy="-59.6" r="2.2" fill="{eye}" opacity="0.38"/>'
        f'<circle cx="-3.2" cy="-59.6" r="1.2" fill="{eye}" stroke="{out}" stroke-width="0.4"/>'
        # Cybernetic breathing tube/wire curving down into chair
        f'<path d="M1.8,-52.6Q5.4,-49.4 4.8,-44.2" fill="none" stroke="{mt}" stroke-width="0.8"/>'
    )

    bolt_svg = (
        f'<path d="M-12.4,-39.4L-19.6,-42.2L-17.8,-37.6L-27.8,-41.4L-24.4,-35.8L-36.0,-38.8" '
        f'fill="none" stroke="{eye}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" opacity="0.55"/>'
        f'<path d="M-12.4,-39.4L-19.6,-42.2L-17.8,-37.6L-27.8,-41.4L-24.4,-35.8L-36.0,-38.8" '
        f'fill="none" stroke="{bolt}" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<path d="M-18.8,-41.8L-26.2,-46.0M-24.6,-36.0L-31.0,-31.4" '
        f'fill="none" stroke="{bolt}" stroke-width="0.9" stroke-linecap="round"/>'
        f'<circle cx="-12.4" cy="-39.4" r="2.4" fill="{bolt}" opacity="0.75"/>'
    )
    bolt_g = rig.joint(uid, "bolt", delay, (-12.4, -39.4), bolt_svg)

    arm_svg = (
        f'<path d="M-4.6,-44.8L-11.8,-41.2L-10.6,-37.8L-3.2,-40.8Z" '
        f'fill="{ch}" stroke="{out}" stroke-width="0.7" stroke-linejoin="round"/>'
        # Withered claw / robotic hand emitting lightning
        f'<path d="M-11.6,-41.4L-14.2,-40.2L-12.2,-38.2L-10.2,-38.0Z" '
        f'fill="{sk}" stroke="{out}" stroke-width="0.55"/>'
        + bolt_g
    )
    arm_g = rig.joint(uid, "shF", delay, (-3.6, -43.2), arm_svg)
    return torso + arm_g


def draw(c: dict[str, str], uid: str, delay: Any = 0, **kwargs: Any) -> tuple[str, str]:
    """Render Davros in his black/silver Dalek life-support chair with lightning."""
    safe_uid = rig.slug(uid)
    total_s = float(kwargs.get("total_s") or rig.CYCLE)
    phase = float(kwargs.get("phase") or 0.0)
    action_seq = kwargs.get("action_seq")
    timeline = list(action_seq) if action_seq else list(ACTION_SEQ)

    hover_inner = _draw_chair(c) + _draw_upper(c, safe_uid, delay)
    hover_g = rig.joint(safe_uid, "hover", delay, (0.0, 0.0), hover_inner)
    svg = f'<g class="sp-{safe_uid}">{rig.shadow(rx=16.5, ry=2.6, opacity=0.28)}{hover_g}</g>'

    hover_css = rig.loop_css(
        safe_uid,
        "hover",
        [(0.0, "transform:translateY(0)"), (50.0, "transform:translateY(-2px)"), (100.0, "transform:translateY(0)")],
        period_s=2.4,
        delay=phase * 2.4 if not delay else delay,
    )
    zap_css = rig.pose_css(safe_uid, timeline, POSES, total_s, delay=delay)
    return svg, "\n".join(x for x in (hover_css, zap_css) if x)

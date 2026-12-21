"""Eleventh Doctor (Matt Smith) sprite module for the Doctor Who theme.

Local coordinates: origin (0, 0) = feet bottom-centre, facing -x, ~72 units tall.
Floppy brown hair, brown tweed jacket with suede elbow patch, maroon bow tie,
braces/suspenders, dark trousers, and iconic red fez with gold tassel. Action
sequence raises his hand to fiddle with, tilt, straighten, and flick the fez.
"""

from __future__ import annotations

from typing import Any

try:
    from .. import rig
except ImportError:  # pragma: no cover - direct import fallback
    import rig  # type: ignore[no-redef]

HEIGHT = 72.0
GAIT = "natural"

COLORS: dict[str, dict[str, str]] = {
    "dark": {
        "doc11_skin": "#edd0b6",
        "doc11_skin_sh": "#c79e7c",
        "doc11_hair": "#5c3b24",
        "doc11_hair_hi": "#825838",
        "doc11_tweed": "#6e5640",
        "doc11_tweed_hi": "#917459",
        "doc11_tweed_sh": "#473626",
        "doc11_patch": "#3b2c1f",
        "doc11_shirt": "#e8ecf2",
        "doc11_bow": "#8c1d32",
        "doc11_fez": "#c91c2b",
        "doc11_fez_hi": "#f04856",
        "doc11_fez_sh": "#85101b",
        "doc11_tassel": "#f2c14e",
        "doc11_trouser": "#2d323d",
        "doc11_trouser_sh": "#1a1d24",
        "doc11_shoe": "#241d18",
        "doc11_outline": "#141820",
    },
    "light": {
        "doc11_skin": "#e3bfa0",
        "doc11_skin_sh": "#b88d68",
        "doc11_hair": "#472c1a",
        "doc11_hair_hi": "#6e472c",
        "doc11_tweed": "#634b36",
        "doc11_tweed_hi": "#85674c",
        "doc11_tweed_sh": "#3d2d1f",
        "doc11_patch": "#2e2116",
        "doc11_shirt": "#eef0f4",
        "doc11_bow": "#7a1428",
        "doc11_fez": "#b81422",
        "doc11_fez_hi": "#e03a48",
        "doc11_fez_sh": "#750c15",
        "doc11_tassel": "#c99416",
        "doc11_trouser": "#252933",
        "doc11_trouser_sh": "#15181f",
        "doc11_shoe": "#1c1612",
        "doc11_outline": "#171c24",
    },
}

# Hand reaches gracefully forward & up right to the fez brim (-4.2, -66.5) to fiddle & flick tassel.
POSES: dict[str, dict[str, Any]] = {
    "idle": {
        "torso": 0, "head": 0, "shF": -8, "elF": 16, "shB": -2, "elB": 10,
        "fez": 0, "tassel": 0,
    },
    "reach": {
        "torso": -2, "head": -2, "shF": 114, "elF": 98, "shB": -8, "elB": 18,
        "fez": -4, "tassel": 18,
    },
    "tilt_f": {
        "torso": -3, "head": -4, "shF": 120, "elF": 96, "shB": -10, "elB": 20,
        "fez": -18, "tassel": 42,
    },
    "tilt_b": {
        "torso": 2, "head": 4, "shF": 112, "elF": 104, "shB": -6, "elB": 16,
        "fez": 16, "tassel": -42,
    },
    "flick": {
        "torso": -2, "head": -2, "shF": 122, "elF": 90, "shB": -8, "elB": 18,
        "fez": -6, "tassel": 62,
    },
    "straight": {
        "torso": 0, "head": 0, "shF": 116, "elF": 98, "shB": -4, "elB": 14,
        "fez": 0, "tassel": -30,
    },
    "flick2": {
        "torso": -2, "head": -3, "shF": 120, "elF": 92, "shB": -8, "elB": 18,
        "fez": -4, "tassel": 48,
    },
}

ACTION_SEQ: list[tuple[float, str]] = [
    (0.0, "idle"),
    (4.3, "idle"),
    (4.9, "reach"),
    (5.6, "tilt_f"),
    (6.4, "tilt_b"),
    (7.1, "flick"),
    (7.8, "straight"),
    (8.6, "flick2"),
    (9.4, "idle"),
    (9.9, "idle"),
    (10.1, "idle"),
    (12.2, "idle"),
]


def _draw_leg(c: dict[str, str], uid: str, delay: Any, side: str, cx: float) -> str:
    front = side == "F"
    tr = c["doc11_trouser"] if front else c["doc11_trouser_sh"]
    sh = c["doc11_shoe"]
    out = c["doc11_outline"]

    ankle_svg = (
        f'<path d="M{rig.fmt(cx-2.3)},-3.6L{rig.fmt(cx+2.4)},-3.6'
        f'L{rig.fmt(cx+3.0)},-1.2L{rig.fmt(cx+2.8)},0L{rig.fmt(cx-6.8)},0'
        f'Q{rig.fmt(cx-6.2)},-2.4 {rig.fmt(cx-2.3)},-3.6Z" '
        f'fill="{sh}" stroke="{out}" stroke-width="0.7" stroke-linejoin="round"/>'
    )
    ankle_g = rig.joint(uid, f"ankle{side}", delay, (cx, -3.0), ankle_svg)

    shin_svg = (
        f'<path d="M{rig.fmt(cx-2.6)},-19.2L{rig.fmt(cx+2.6)},-19.2'
        f'L{rig.fmt(cx+2.2)},-3.2L{rig.fmt(cx-2.3)},-3.2Z" '
        f'fill="{tr}" stroke="{out}" stroke-width="0.7" stroke-linejoin="round"/>'
        + ankle_g
    )
    knee_g = rig.joint(uid, f"knee{side}", delay, (cx, -18.8), shin_svg)

    thigh_svg = (
        f'<path d="M{rig.fmt(cx-3.1)},-35.6L{rig.fmt(cx+3.1)},-35.6'
        f'L{rig.fmt(cx+2.8)},-18.2L{rig.fmt(cx-2.8)},-18.2Z" '
        f'fill="{tr}" stroke="{out}" stroke-width="0.7" stroke-linejoin="round"/>'
        + knee_g
    )
    return rig.joint(uid, f"hip{side}", delay, (cx, -35.0), thigh_svg)


def _draw_back_arm(c: dict[str, str], uid: str, delay: Any) -> str:
    tw = c["doc11_tweed_sh"]
    skin_sh = c["doc11_skin_sh"]
    out = c["doc11_outline"]
    fore = (
        f'<path d="M1.2,-43.8L4.8,-43.4L4.2,-33.4L0.8,-33.8Z" '
        f'fill="{tw}" stroke="{out}" stroke-width="0.65" stroke-linejoin="round"/>'
        f'<circle cx="2.2" cy="-32.8" r="1.9" fill="{skin_sh}" stroke="{out}" stroke-width="0.55"/>'
    )
    el_g = rig.joint(uid, "elB", delay, (3.0, -43.2), fore)
    upper = (
        f'<path d="M1.0,-54.8L5.4,-54.0L5.0,-43.0L1.2,-43.4Z" '
        f'fill="{tw}" stroke="{out}" stroke-width="0.65" stroke-linejoin="round"/>'
        + el_g
    )
    return rig.joint(uid, "shB", delay, (3.2, -53.8), upper)


def _draw_front_arm(c: dict[str, str], uid: str, delay: Any) -> str:
    tw = c["doc11_tweed"]
    twhi = c["doc11_tweed_hi"]
    patch = c["doc11_patch"]
    skin = c["doc11_skin"]
    out = c["doc11_outline"]
    fore = (
        f'<path d="M-3.2,-43.8L0.6,-43.2L-0.8,-33.4L-4.2,-34.0Z" '
        f'fill="{tw}" stroke="{out}" stroke-width="0.7" stroke-linejoin="round"/>'
        f'<line x1="-2.8" y1="-42.6" x2="-3.6" y2="-34.8" stroke="{twhi}" stroke-width="0.65"/>'
        # Classic suede elbow patch
        f'<ellipse cx="-0.4" cy="-42.6" rx="1.4" ry="1.8" fill="{patch}" stroke="{out}" stroke-width="0.4"/>'
        f'<circle cx="-2.4" cy="-32.8" r="2.0" fill="{skin}" stroke="{out}" stroke-width="0.6"/>'
    )
    el_g = rig.joint(uid, "elF", delay, (-1.4, -43.2), fore)
    upper = (
        f'<path d="M-4.0,-54.8L0.8,-54.0L0.6,-42.8L-3.4,-43.0Z" '
        f'fill="{tw}" stroke="{out}" stroke-width="0.7" stroke-linejoin="round"/>'
        f'<line x1="-3.2" y1="-53.2" x2="-2.8" y2="-44.2" stroke="{twhi}" stroke-width="0.7"/>'
        + el_g
    )
    return rig.joint(uid, "shF", delay, (-1.6, -53.8), upper)


def _draw_fez(c: dict[str, str], uid: str, delay: Any) -> str:
    fez = c["doc11_fez"]
    hi = c["doc11_fez_hi"]
    sh = c["doc11_fez_sh"]
    tas = c["doc11_tassel"]
    out = c["doc11_outline"]

    tassel_g = rig.joint(
        uid, "tassel", delay, (0.4, -71.8),
        f'<path d="M0.4,-71.8Q4.0,-71.4 5.0,-68.4L5.4,-65.4" '
        f'fill="none" stroke="{tas}" stroke-width="1.2" stroke-linecap="round"/>'
        f'<path d="M4.0,-66.2L6.6,-66.2L7.2,-63.2L3.4,-63.2Z" '
        f'fill="{tas}" stroke="{out}" stroke-width="0.45"/>',
    )
    inner = (
        # Iconic tapered crimson velvet fez (top at y=-72)
        f'<path d="M-4.2,-65.6L-3.0,-71.8Q0.0,-72.6 3.2,-71.8L4.4,-65.6Q0.0,-64.8 -4.2,-65.6Z" '
        f'fill="{fez}" stroke="{out}" stroke-width="0.7" stroke-linejoin="round"/>'
        f'<path d="M1.2,-72.0L3.2,-71.8L4.4,-65.6L1.2,-65.4Z" fill="{sh}" opacity="0.6"/>'
        f'<line x1="-2.8" y1="-70.8" x2="-3.4" y2="-66.6" stroke="{hi}" stroke-width="0.85" stroke-linecap="round"/>'
        + tassel_g
    )
    return rig.joint(uid, "fez", delay, (0.0, -65.6), inner)


def _draw_head(c: dict[str, str], uid: str, delay: Any) -> str:
    skin = c["doc11_skin"]
    skin_sh = c["doc11_skin_sh"]
    hair = c["doc11_hair"]
    hhi = c["doc11_hair_hi"]
    out = c["doc11_outline"]

    fez_g = _draw_fez(c, uid, delay)
    inner = (
        f'<rect x="-2.2" y="-57.6" width="4.4" height="4.4" fill="{skin_sh}" stroke="{out}" stroke-width="0.55"/>'
        # Face profile
        f'<path d="M-4.8,-64.6Q-5.2,-57.2 -0.2,-56.4Q4.8,-56.6 5.0,-64.0Z" '
        f'fill="{skin}" stroke="{out}" stroke-width="0.7"/>'
        # Floppy chestnut-brown Matt Smith hair fringe
        f'<path d="M-5.8,-63.8Q-5.2,-68.4 0.8,-67.8Q6.2,-67.4 6.2,-61.2'
        f'Q5.4,-57.6 3.4,-57.4Q2.6,-61.6 1.0,-63.0Q-2.2,-62.2 -5.8,-63.8Z" '
        f'fill="{hair}" stroke="{out}" stroke-width="0.65" stroke-linejoin="round"/>'
        f'<path d="M-3.6,-65.6Q0.2,-66.8 3.6,-65.4" fill="none" stroke="{hhi}" stroke-width="0.85" stroke-linecap="round"/>'
        # Subtle nose, eye & grin
        f'<circle cx="-2.6" cy="-61.4" r="0.8" fill="{out}"/>'
        f'<path d="M-4.9,-60.4Q-5.7,-59.6 -4.6,-59.0" fill="{skin}" stroke="{skin_sh}" stroke-width="0.5" stroke-linecap="round"/>'
        f'<path d="M-4.0,-57.6Q-2.2,-57.0 -1.2,-57.8" fill="none" stroke="{out}" stroke-width="0.55" stroke-linecap="round"/>'
        + fez_g
    )
    return rig.joint(uid, "head", delay, (0.0, -56.4), inner)


def _draw_torso(c: dict[str, str], uid: str, delay: Any, head_g: str) -> str:
    tw = c["doc11_tweed"]
    twhi = c["doc11_tweed_hi"]
    twsh = c["doc11_tweed_sh"]
    shirt = c["doc11_shirt"]
    bow = c["doc11_bow"]
    tr = c["doc11_trouser"]
    out = c["doc11_outline"]

    inner = (
        # Brown tweed jacket
        f'<path d="M-5.8,-55.0Q-0.2,-56.6 5.6,-54.6L6.6,-32.4L-5.8,-32.6Z" '
        f'fill="{tw}" stroke="{out}" stroke-width="0.75" stroke-linejoin="round"/>'
        f'<path d="M1.8,-55.2L5.6,-54.6L6.6,-32.4L2.0,-32.4Z" fill="{twsh}" opacity="0.55"/>'
        # Open front crisp white shirt + braces/suspenders
        f'<path d="M-3.0,-54.8L1.0,-54.6L0.4,-35.8L-3.4,-35.8Z" '
        f'fill="{shirt}" stroke="{out}" stroke-width="0.5"/>'
        f'<line x1="-2.3" y1="-52.6" x2="-2.5" y2="-36.2" stroke="{tr}" stroke-width="0.85"/>'
        f'<line x1="0.1" y1="-52.4" x2="-0.2" y2="-36.2" stroke="{tr}" stroke-width="0.85"/>'
        # Iconic maroon bow tie (positioned clearly forward of arm!)
        f'<path d="M-4.8,-54.2L-2.4,-53.2L-4.8,-52.0Z" fill="{bow}" stroke="{out}" stroke-width="0.4"/>'
        f'<path d="M-0.2,-54.2L-2.4,-53.2L-0.2,-52.0Z" fill="{bow}" stroke="{out}" stroke-width="0.4"/>'
        f'<circle cx="-2.4" cy="-53.1" r="0.7" fill="{bow}"/>'
        # Subtle tweed flecks + front rim highlight
        f'<line x1="-5.0" y1="-53.4" x2="-5.2" y2="-34.4" stroke="{twhi}" stroke-width="0.8"/>'
        f'<path d="M-3.8,-44.0L-3.6,-43.4M3.6,-46.4L3.8,-45.8M3.0,-38.8L3.2,-38.2" '
        f'stroke="{twsh}" stroke-width="0.7" stroke-linecap="round"/>'
        + head_g
    )
    return rig.joint(uid, "torso", delay, (0.0, -35.4), inner)


def draw(c: dict[str, str], uid: str, delay: Any = 0, **kwargs: Any) -> tuple[str, str]:
    """Render the Eleventh Doctor with walk cycle and fez fiddling action."""
    safe_uid = rig.slug(uid)
    walk_intervals = kwargs.get("walk_intervals")
    if walk_intervals is None:
        walk_intervals = []
    action_seq = kwargs.get("action_seq")
    timeline = list(action_seq) if action_seq else list(ACTION_SEQ)
    total_s = float(kwargs.get("total_s") or rig.CYCLE)
    phase = float(kwargs.get("phase") or 0.0)
    step = float(kwargs.get("step") or 0.4)

    leg_b = _draw_leg(c, safe_uid, delay, "B", 1.8)
    arm_b = _draw_back_arm(c, safe_uid, delay)
    head_g = _draw_head(c, safe_uid, delay)
    torso_g = _draw_torso(c, safe_uid, delay, head_g)
    leg_f = _draw_leg(c, safe_uid, delay, "F", -1.4)
    arm_f = _draw_front_arm(c, safe_uid, delay)

    body_svg = rig.joint(
        safe_uid, "body", delay, (0.0, 0.0),
        leg_b + arm_b + torso_g + leg_f + arm_f,
    )
    svg = f'<g class="sp-{safe_uid}">{rig.shadow(rx=12.0, ry=2.3, opacity=0.22)}{body_svg}</g>'

    css = rig.actor_css(
        safe_uid,
        walk_intervals,
        timeline,
        POSES,
        total_s,
        step=step,
        preset=GAIT,
        delay=delay,
        phase=phase,
    )
    return svg, css

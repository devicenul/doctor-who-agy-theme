"""Twelfth Doctor (Peter Capaldi) sprite module for the Doctor Who theme.

Local coordinates: origin (0, 0) = feet bottom-centre, facing -x, ~73 units tall.
Swept silver-white hair, Wayfarer sunglasses, dark frock coat with bright red
lining over a dark hoodie, check trousers, and a red electric guitar on a strap.
Action sequence plays a riff with strumming arm, fretting hand, and head bob.
"""

from __future__ import annotations

from typing import Any

try:
    from .. import rig
except ImportError:  # pragma: no cover - direct import fallback
    import rig  # type: ignore[no-redef]

HEIGHT = 73.0
GAIT = "natural"

COLORS: dict[str, dict[str, str]] = {
    "dark": {
        "doc12_skin": "#e8c4a6",
        "doc12_skin_sh": "#bd9270",
        "doc12_hair": "#cfd6e0",
        "doc12_hair_hi": "#f2f5fa",
        "doc12_hair_sh": "#8d97a6",
        "doc12_shades": "#161920",
        "doc12_coat": "#353e52",
        "doc12_coat_hi": "#5d6b8a",
        "doc12_coat_sh": "#1e2430",
        "doc12_lining": "#e62e40",
        "doc12_hoodie": "#474f61",
        "doc12_trouser": "#3c4454",
        "doc12_trouser_chk": "#5d6982",
        "doc12_boot": "#1d222b",
        "doc12_guitar": "#d92332",
        "doc12_guitar_hi": "#ff5c6c",
        "doc12_guitar_sh": "#8c1420",
        "doc12_pickguard": "#eef2f7",
        "doc12_neck": "#5c402c",
        "doc12_outline": "#0f131a",
    },
    "light": {
        "doc12_skin": "#deb592",
        "doc12_skin_sh": "#b38764",
        "doc12_hair": "#b8c0cc",
        "doc12_hair_hi": "#e4e8ee",
        "doc12_hair_sh": "#76808f",
        "doc12_shades": "#12151a",
        "doc12_coat": "#1f2430",
        "doc12_coat_hi": "#3b4559",
        "doc12_coat_sh": "#11141c",
        "doc12_lining": "#c41b2c",
        "doc12_hoodie": "#2e3440",
        "doc12_trouser": "#272c36",
        "doc12_trouser_chk": "#444e61",
        "doc12_boot": "#16191f",
        "doc12_guitar": "#bf1926",
        "doc12_guitar_hi": "#e84856",
        "doc12_guitar_sh": "#780e17",
        "doc12_pickguard": "#f5f7fa",
        "doc12_neck": "#4d3422",
        "doc12_outline": "#141820",
    },
}

# Rapid rock-riff strumming with rocking guitar neck and head bobs!
POSES: dict[str, dict[str, Any]] = {
    "idle": {
        "torso": 0, "head": 0, "shF": 12, "elF": 38, "shB": 30, "elB": 36,
        "guitar": {"r": 0},
    },
    "riff_d": {
        "torso": 5, "head": -10, "shF": 34, "elF": 62, "shB": 44, "elB": 28,
        "guitar": {"r": 12},
    },
    "riff_u": {
        "torso": 2, "head": 4, "shF": 16, "elF": 44, "shB": 38, "elB": 34,
        "guitar": {"r": 6},
    },
    "solo_d": {
        "torso": 7, "head": -12, "shF": 38, "elF": 68, "shB": 48, "elB": 24,
        "guitar": {"r": 16},
    },
    "solo_u": {
        "torso": 3, "head": 2, "shF": 14, "elF": 40, "shB": 42, "elB": 30,
        "guitar": {"r": 10},
    },
    "chord": {
        "torso": 6, "head": -8, "shF": 30, "elF": 58, "shB": 46, "elB": 26,
        "guitar": {"r": 18},
    },
}

ACTION_SEQ: list[tuple[float, str]] = [
    (0.0, "idle"),
    (4.3, "idle"),
    (4.8, "riff_d"),
    (5.2, "riff_u"),
    (5.6, "riff_d"),
    (6.0, "riff_u"),
    (6.5, "solo_d"),
    (6.9, "solo_u"),
    (7.3, "solo_d"),
    (7.7, "solo_u"),
    (8.1, "solo_d"),
    (8.6, "chord"),
    (9.4, "idle"),
    (9.9, "idle"),
    (10.1, "idle"),
    (12.2, "idle"),
]


def _draw_leg(c: dict[str, str], uid: str, delay: Any, side: str, cx: float) -> str:
    front = side == "F"
    tr = c["doc12_trouser"] if front else c["doc12_coat_sh"]
    chk = c["doc12_trouser_chk"]
    bt = c["doc12_boot"]
    out = c["doc12_outline"]

    ankle_svg = (
        f'<path d="M{rig.fmt(cx-2.4)},-3.8L{rig.fmt(cx+2.6)},-3.8'
        f'L{rig.fmt(cx+3.2)},-1.2L{rig.fmt(cx+3.0)},0L{rig.fmt(cx-7.0)},0'
        f'Q{rig.fmt(cx-6.4)},-2.5 {rig.fmt(cx-2.4)},-3.8Z" '
        f'fill="{bt}" stroke="{out}" stroke-width="0.7" stroke-linejoin="round"/>'
    )
    ankle_g = rig.joint(uid, f"ankle{side}", delay, (cx, -3.0), ankle_svg)

    shin_svg = (
        f'<path d="M{rig.fmt(cx-2.7)},-19.6L{rig.fmt(cx+2.7)},-19.6'
        f'L{rig.fmt(cx+2.3)},-3.2L{rig.fmt(cx-2.4)},-3.2Z" '
        f'fill="{tr}" stroke="{out}" stroke-width="0.7" stroke-linejoin="round"/>'
        # Subtle check trouser pattern lines
        + (f'<path d="M{rig.fmt(cx-2.2)},-14.0L{rig.fmt(cx+2.2)},-14.0M{rig.fmt(cx-2.2)},-9.0L{rig.fmt(cx+2.2)},-9.0'
           f'M{rig.fmt(cx-0.4)},-18.8L{rig.fmt(cx-0.4)},-4.0" stroke="{chk}" stroke-width="0.45" opacity="0.6"/>'
           if front else "")
        + ankle_g
    )
    knee_g = rig.joint(uid, f"knee{side}", delay, (cx, -19.0), shin_svg)

    thigh_svg = (
        f'<path d="M{rig.fmt(cx-3.2)},-36.0L{rig.fmt(cx+3.2)},-36.0'
        f'L{rig.fmt(cx+2.9)},-18.6L{rig.fmt(cx-2.9)},-18.6Z" '
        f'fill="{tr}" stroke="{out}" stroke-width="0.7" stroke-linejoin="round"/>'
        + (f'<path d="M{rig.fmt(cx-2.8)},-29.0L{rig.fmt(cx+2.8)},-29.0M{rig.fmt(cx-2.8)},-24.0L{rig.fmt(cx+2.8)},-24.0'
           f'M{rig.fmt(cx-0.5)},-35.0L{rig.fmt(cx-0.5)},-19.2" stroke="{chk}" stroke-width="0.45" opacity="0.6"/>'
           if front else "")
        + knee_g
    )
    return rig.joint(uid, f"hip{side}", delay, (cx, -35.4), thigh_svg)


def _draw_back_arm(c: dict[str, str], uid: str, delay: Any) -> str:
    csh = c["doc12_coat_sh"]
    skin_sh = c["doc12_skin_sh"]
    out = c["doc12_outline"]
    fore = (
        f'<path d="M1.2,-44.4L4.8,-44.0L4.0,-34.4L0.6,-34.8Z" '
        f'fill="{csh}" stroke="{out}" stroke-width="0.65" stroke-linejoin="round"/>'
        f'<circle cx="2.0" cy="-33.6" r="1.9" fill="{skin_sh}" stroke="{out}" stroke-width="0.55"/>'
    )
    el_g = rig.joint(uid, "elB", delay, (3.0, -43.8), fore)
    upper = (
        f'<path d="M1.0,-55.8L5.6,-55.0L5.0,-43.8L1.2,-44.2Z" '
        f'fill="{csh}" stroke="{out}" stroke-width="0.65" stroke-linejoin="round"/>'
        + el_g
    )
    return rig.joint(uid, "shB", delay, (3.2, -54.8), upper)


def _draw_front_arm(c: dict[str, str], uid: str, delay: Any) -> str:
    ct = c["doc12_coat"]
    chi = c["doc12_coat_hi"]
    lin = c["doc12_lining"]
    skin = c["doc12_skin"]
    out = c["doc12_outline"]
    fore = (
        f'<path d="M-3.4,-44.4L0.6,-43.8L-1.2,-34.2L-4.6,-34.8Z" '
        f'fill="{ct}" stroke="{out}" stroke-width="0.7" stroke-linejoin="round"/>'
        f'<line x1="-3.0" y1="-43.2" x2="-4.0" y2="-35.6" stroke="{chi}" stroke-width="0.7"/>'
        # Hint of crimson cuff lining
        f'<line x1="-4.4" y1="-35.2" x2="-1.4" y2="-34.6" stroke="{lin}" stroke-width="0.8"/>'
        f'<circle cx="-2.8" cy="-33.6" r="2.0" fill="{skin}" stroke="{out}" stroke-width="0.6"/>'
    )
    el_g = rig.joint(uid, "elF", delay, (-1.6, -43.8), fore)
    upper = (
        f'<path d="M-4.2,-55.8L0.8,-55.0L0.6,-43.4L-3.6,-43.6Z" '
        f'fill="{ct}" stroke="{out}" stroke-width="0.7" stroke-linejoin="round"/>'
        f'<line x1="-3.4" y1="-54.2" x2="-3.0" y2="-44.8" stroke="{chi}" stroke-width="0.75"/>'
        + el_g
    )
    return rig.joint(uid, "shF", delay, (-1.8, -54.8), upper)


def _draw_guitar(c: dict[str, str], uid: str, delay: Any) -> str:
    gt = c["doc12_guitar"]
    ghi = c["doc12_guitar_hi"]
    gsh = c["doc12_guitar_sh"]
    pg = c["doc12_pickguard"]
    nk = c["doc12_neck"]
    out = c["doc12_outline"]

    inner = (
        # Black shoulder strap running across chest
        f'<path d="M-3.6,-55.2L5.0,-38.8" stroke="{out}" stroke-width="1.5" stroke-linecap="round"/>'
        # Long fretboard neck extending forward-up toward (-23, -44)
        f'<path d="M-7.2,-39.8L-22.4,-44.6L-22.0,-42.6L-6.8,-37.8Z" '
        f'fill="{nk}" stroke="{out}" stroke-width="0.6" stroke-linejoin="round"/>'
        # Headstock + tuning peg glints
        f'<path d="M-22.4,-44.8L-25.8,-46.4L-26.2,-44.2L-22.0,-42.4Z" '
        f'fill="{out}" stroke="{out}" stroke-width="0.4"/>'
        f'<circle cx="-24.6" cy="-46.2" r="0.45" fill="{pg}"/>'
        f'<circle cx="-23.4" cy="-45.6" r="0.45" fill="{pg}"/>'
        # Iconic bright red cutaway electric guitar body
        f'<path d="M-7.8,-41.4Q-3.8,-44.2 -1.2,-41.0Q2.6,-43.4 4.8,-39.2'
        f'Q5.8,-34.8 1.6,-33.4Q-2.8,-32.6 -6.8,-35.8Q-9.2,-38.4 -7.8,-41.4Z" '
        f'fill="{gt}" stroke="{out}" stroke-width="0.75" stroke-linejoin="round"/>'
        f'<path d="M-0.2,-33.4Q4.2,-34.6 4.8,-39.2L1.6,-38.2Z" fill="{gsh}" opacity="0.55"/>'
        f'<path d="M-6.8,-40.6Q-4.0,-42.6 -1.6,-40.6" fill="none" stroke="{ghi}" stroke-width="0.9" stroke-linecap="round"/>'
        # Crisp white pickguard & silver pickup/bridge details
        f'<path d="M-5.2,-39.6Q-2.2,-40.6 -0.2,-38.4L-1.6,-35.2Q-4.4,-35.6 -5.8,-37.4Z" '
        f'fill="{pg}" stroke="{out}" stroke-width="0.4"/>'
        f'<line x1="-1.4" y1="-39.8" x2="-2.2" y2="-35.6" stroke="{out}" stroke-width="0.65"/>'
        f'<line x1="0.8" y1="-39.2" x2="-0.2" y2="-35.0" stroke="{out}" stroke-width="0.75"/>'
    )
    return rig.joint(uid, "guitar", delay, (-1.0, -38.5), inner)


def _draw_head(c: dict[str, str], uid: str, delay: Any) -> str:
    skin = c["doc12_skin"]
    skin_sh = c["doc12_skin_sh"]
    hair = c["doc12_hair"]
    hhi = c["doc12_hair_hi"]
    hsh = c["doc12_hair_sh"]
    shd = c["doc12_shades"]
    out = c["doc12_outline"]

    inner = (
        f'<rect x="-2.2" y="-58.6" width="4.4" height="4.4" fill="{skin_sh}" stroke="{out}" stroke-width="0.55"/>'
        # Lean Capaldi face profile
        f'<path d="M-4.8,-66.0Q-5.2,-58.4 -0.2,-57.4Q4.8,-57.6 5.0,-65.4Z" '
        f'fill="{skin}" stroke="{out}" stroke-width="0.7"/>'
        # Voluminous swept silver-white hair (top at y=-73)
        f'<path d="M-5.6,-65.4Q-6.8,-70.4 -1.6,-72.8Q4.2,-73.2 6.8,-68.2'
        f'Q8.0,-64.2 5.4,-59.8L3.4,-60.4Q3.8,-64.6 1.2,-65.8Q-2.2,-65.4 -5.6,-65.4Z" '
        f'fill="{hair}" stroke="{out}" stroke-width="0.7" stroke-linejoin="round"/>'
        f'<path d="M-4.0,-69.8Q-0.6,-72.2 3.8,-70.4" fill="none" stroke="{hhi}" stroke-width="1.15" stroke-linecap="round"/>'
        f'<path d="M-1.2,-68.6Q2.8,-68.8 5.2,-65.6" fill="none" stroke="{hsh}" stroke-width="0.8"/>'
        # Iconic dark Wayfarer sonic sunglasses with crisp glint!
        f'<path d="M-5.6,-64.2L0.8,-63.6L0.2,-61.0L-4.8,-61.4Z" fill="{shd}" stroke="{out}" stroke-width="0.5"/>'
        f'<line x1="0.8" y1="-63.6" x2="4.2" y2="-62.6" stroke="{shd}" stroke-width="0.9"/>'
        f'<line x1="-4.4" y1="-63.6" x2="-3.4" y2="-62.2" stroke="{hhi}" stroke-width="0.65" stroke-linecap="round"/>'
        # Determined expression line
        f'<path d="M-4.2,-59.2L-1.8,-59.0" stroke="{out}" stroke-width="0.65" stroke-linecap="round"/>'
    )
    return rig.joint(uid, "head", delay, (0.0, -57.4), inner)


def _draw_torso(c: dict[str, str], uid: str, delay: Any, head_g: str, guitar_g: str) -> str:
    ct = c["doc12_coat"]
    chi = c["doc12_coat_hi"]
    csh = c["doc12_coat_sh"]
    lin = c["doc12_lining"]
    hd = c["doc12_hoodie"]
    out = c["doc12_outline"]

    inner = (
        # Long dark Crombie frock coat extending down to y=-24 with flaring tail!
        f'<path d="M-6.2,-56.0Q-0.2,-57.4 5.8,-55.6L8.2,-24.6L4.0,-24.0L-6.0,-26.6Z" '
        f'fill="{ct}" stroke="{out}" stroke-width="0.75" stroke-linejoin="round"/>'
        f'<path d="M2.2,-56.0L5.8,-55.6L8.2,-24.6L4.0,-24.0L2.2,-35.6Z" fill="{csh}" opacity="0.55"/>'
        # Unmistakable bright crimson RED interior coat lining!
        f'<path d="M-4.6,-55.2L-1.6,-55.2L-2.8,-27.2L-5.6,-27.0Z" fill="{lin}"/>'
        f'<path d="M3.2,-24.6L5.6,-24.6L4.2,-33.4L2.0,-33.4Z" fill="{lin}" opacity="0.8"/>'
        # Dark hoodie peeking inside open coat front
        f'<path d="M-2.2,-55.6L1.4,-55.4L0.8,-34.8L-2.8,-34.8Z" fill="{hd}" stroke="{out}" stroke-width="0.5"/>'
        f'<line x1="-1.2" y1="-53.6" x2="-1.2" y2="-48.0" stroke="{chi}" stroke-width="0.5"/>'
        # Front highlight rim
        f'<line x1="-5.2" y1="-54.4" x2="-5.4" y2="-28.8" stroke="{chi}" stroke-width="0.85"/>'
        + head_g
        + guitar_g
    )
    return rig.joint(uid, "torso", delay, (0.0, -35.8), inner)


def draw(c: dict[str, str], uid: str, delay: Any = 0, **kwargs: Any) -> tuple[str, str]:
    """Render the Twelfth Doctor with walk cycle and electric guitar riff."""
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
    guitar_g = _draw_guitar(c, safe_uid, delay)
    torso_g = _draw_torso(c, safe_uid, delay, head_g, guitar_g)
    leg_f = _draw_leg(c, safe_uid, delay, "F", -1.4)
    arm_f = _draw_front_arm(c, safe_uid, delay)

    # Draw both legs BEFORE torso/coat/guitar so the open frock coat and red
    # electric guitar layer properly OVER the hips and trousers!
    body_svg = rig.joint(
        safe_uid, "body", delay, (0.0, 0.0),
        leg_b + arm_b + leg_f + torso_g + arm_f,
    )
    svg = f'<g class="sp-{safe_uid}">{rig.shadow(rx=12.5, ry=2.3, opacity=0.22)}{body_svg}</g>'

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

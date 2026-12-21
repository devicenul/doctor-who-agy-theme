"""Fugitive Doctor (Jo Martin) sprite module for the Doctor Who theme.

Local coordinates: origin (0, 0) = feet bottom-centre, facing -x, ~71 units tall.
Dark braids, navy frock coat with bright red lining, high flared gold collar,
patterned waistcoat, and dark trousers/boots. Action (4.4..9.8s): raises a
silver blaster rifle (attached to front hand) and sweeps smoothly across the column.
"""

from __future__ import annotations

from typing import Any

try:
    from .. import rig
except ImportError:  # pragma: no cover - direct import fallback
    import rig  # type: ignore[no-redef]

HEIGHT = 71.0
GAIT = "natural"

COLORS: dict[str, dict[str, str]] = {
    "dark": {
        "doc_fugitive_skin": "#7d4c30",
        "doc_fugitive_skin_hi": "#a36846",
        "doc_fugitive_skin_sh": "#4f2d1b",
        "doc_fugitive_hair": "#1b1412",
        "doc_fugitive_hair_hi": "#332622",
        "doc_fugitive_coat": "#21314d",
        "doc_fugitive_coat_hi": "#415982",
        "doc_fugitive_coat_sh": "#131c2e",
        "doc_fugitive_lining": "#e0283e",
        "doc_fugitive_gold": "#ebb83e",
        "doc_fugitive_gold_hi": "#ffe07d",
        "doc_fugitive_gold_sh": "#a87816",
        "doc_fugitive_vest": "#2c6166",
        "doc_fugitive_shirt": "#e8e3d5",
        "doc_fugitive_trouser": "#222938",
        "doc_fugitive_trouser_sh": "#141822",
        "doc_fugitive_boot": "#191c24",
        "doc_fugitive_metal": "#cfd8e6",
        "doc_fugitive_metal_sh": "#737f94",
        "doc_fugitive_glow": "#52e5ff",
        "doc_fugitive_outline": "#0f131c",
    },
    "light": {
        "doc_fugitive_skin": "#6e4128",
        "doc_fugitive_skin_hi": "#91593a",
        "doc_fugitive_skin_sh": "#452616",
        "doc_fugitive_hair": "#120d0c",
        "doc_fugitive_hair_hi": "#291e1a",
        "doc_fugitive_coat": "#19263d",
        "doc_fugitive_coat_hi": "#34496e",
        "doc_fugitive_coat_sh": "#0f1624",
        "doc_fugitive_lining": "#c41b2f",
        "doc_fugitive_gold": "#c99214",
        "doc_fugitive_gold_hi": "#f0c243",
        "doc_fugitive_gold_sh": "#8c6109",
        "doc_fugitive_vest": "#1f4d52",
        "doc_fugitive_shirt": "#f0ece1",
        "doc_fugitive_trouser": "#1a202b",
        "doc_fugitive_trouser_sh": "#10131a",
        "doc_fugitive_boot": "#14171f",
        "doc_fugitive_metal": "#9aa6b8",
        "doc_fugitive_metal_sh": "#535f73",
        "doc_fugitive_glow": "#0099bd",
        "doc_fugitive_outline": "#121620",
    },
}

# Rifle is parented to front hand (-2.4, -33.2) pointing along -x in local coords.
# World rifle angle = shF + elF + rifle (0 = straight horizontal left, +deg = up-left, -deg = down-left).
POSES: dict[str, dict[str, Any]] = {
    "idle": {
        "torso": 0, "head": 0, "shF": -6, "elF": 14, "shB": -2, "elB": 10,
        "rifle": {"r": -20, "o": 0},
    },
    "draw": {
        "torso": -2, "head": -2, "shF": 54, "elF": 32, "shB": 48, "elB": 28,
        "rifle": {"r": -98, "o": 1},
    },
    "aim_mid": {
        "torso": -4, "head": -4, "shF": 68, "elF": 22, "shB": 62, "elB": 26,
        "rifle": {"r": -88, "o": 1},
    },
    "aim_hi": {
        "torso": -5, "head": -8, "shF": 78, "elF": 24, "shB": 72, "elB": 28,
        "rifle": {"r": -82, "o": 1},
    },
    "aim_low": {
        "torso": -2, "head": 0, "shF": 58, "elF": 20, "shB": 52, "elB": 24,
        "rifle": {"r": -96, "o": 1},
    },
    "holster": {
        "torso": 0, "head": 0, "shF": 36, "elF": 34, "shB": 26, "elB": 22,
        "rifle": {"r": -60, "o": 0},
    },
}

ACTION_SEQ: list[tuple[float, str]] = [
    (0.0, "idle"),
    (4.3, "idle"),
    (4.75, "draw"),
    (5.3, "aim_mid"),
    (6.2, "aim_hi"),
    (7.1, "aim_low"),
    (8.0, "aim_hi"),
    (8.8, "aim_mid"),
    (9.35, "holster"),
    (9.75, "idle"),
    (9.9, "idle"),
    (10.1, "idle"),
    (12.2, "idle"),
]


def _draw_leg(c: dict[str, str], uid: str, delay: Any, side: str, cx: float) -> str:
    front = side == "F"
    tr = c["doc_fugitive_trouser"] if front else c["doc_fugitive_trouser_sh"]
    bt = c["doc_fugitive_boot"]
    out = c["doc_fugitive_outline"]

    ankle_svg = (
        f'<path d="M{rig.fmt(cx-2.2)},-3.8h4.6l.4,2.6l-.2,1.2h-9.2q.6-2.5,4.4-3.8Z" '
        f'fill="{bt}" stroke="{out}" stroke-width=".65" stroke-linejoin="round"/>'
    )
    ankle_g = rig.joint(uid, f"ankle{side}", delay, (cx, -3.0), ankle_svg)

    shin_svg = (
        f'<path d="M{rig.fmt(cx-2.5)},-18.8h5l-.4,15.6h-4.3Z" fill="{tr}" stroke="{out}" stroke-width=".65"/>'
        + ankle_g
    )
    knee_g = rig.joint(uid, f"knee{side}", delay, (cx, -18.4), shin_svg)

    thigh_svg = (
        f'<path d="M{rig.fmt(cx-3)},-34.8h6l-.3,17h-5.4Z" fill="{tr}" stroke="{out}" stroke-width=".65"/>'
        + knee_g
    )
    return rig.joint(uid, f"hip{side}", delay, (cx, -34.2), thigh_svg)


def _draw_back_arm(c: dict[str, str], uid: str, delay: Any) -> str:
    csh = c["doc_fugitive_coat_sh"]
    sksh = c["doc_fugitive_skin_sh"]
    out = c["doc_fugitive_outline"]
    fore = (
        f'<path d="M1.2,-43L4.8,-42.6L4.2,-33L0.8,-33.4Z" '
        f'fill="{csh}" stroke="{out}" stroke-width="0.6" stroke-linejoin="round"/>'
        f'<circle cx="2.2" cy="-32.4" r="1.9" fill="{sksh}" stroke="{out}" stroke-width="0.5"/>'
    )
    el_g = rig.joint(uid, "elB", delay, (3.0, -42.4), fore)
    upper = (
        f'<path d="M1,-54L5.2,-53.2L4.8,-42.2L1.2,-42.6Z" '
        f'fill="{csh}" stroke="{out}" stroke-width="0.6" stroke-linejoin="round"/>'
        + el_g
    )
    return rig.joint(uid, "shB", delay, (3.0, -53.0), upper)


def _draw_rifle(c: dict[str, str], uid: str, delay: Any) -> str:
    m = c["doc_fugitive_metal"]
    ms = c["doc_fugitive_metal_sh"]
    gl = c["doc_fugitive_glow"]
    out = c["doc_fugitive_outline"]
    # Sleek silver sci-fi blaster rifle anchored at front grip (-2.4, -33.2), pointing -x
    inner = (
        f'<path d="M-2.8,-34.4l9.6-.4l1.6,2.4l-11.2,.4Z" fill="{ms}" stroke="{out}" stroke-width=".55" stroke-linejoin="round"/>'
        f'<path d="M-16.4,-34.8l14.2-.6v3.2l-14.2-.6Z" fill="{m}" stroke="{out}" stroke-width=".6" stroke-linejoin="round"/>'
        f'<path d="M-2.6,-32.2l1.4,4h-2.2l-1-4Z" fill="{out}"/>'
        f'<line x1="-13.6" y1="-35.6" x2="-4.2" y2="-35.8" stroke="{m}" stroke-width=".8"/>'
        f'<line x1="-12" y1="-33.8" x2="-5" y2="-33.8" stroke="{gl}" stroke-width="1.2"/>'
        f'<circle cx="-17" cy="-33.8" r="1.4" fill="{gl}"/>'
    )
    return rig.joint(uid, "rifle", delay, (-2.4, -33.2), inner)


def _draw_front_arm(c: dict[str, str], uid: str, delay: Any) -> str:
    ct = c["doc_fugitive_coat"]
    chi = c["doc_fugitive_coat_hi"]
    lin = c["doc_fugitive_lining"]
    sk = c["doc_fugitive_skin"]
    out = c["doc_fugitive_outline"]
    rifle_g = _draw_rifle(c, uid, delay)
    fore = (
        rifle_g
        + f'<path d="M-3.2,-43L0.6,-42.4L-0.8,-33L-4.2,-33.6Z" '
        f'fill="{ct}" stroke="{out}" stroke-width="0.65" stroke-linejoin="round"/>'
        f'<line x1="-2.8" y1="-41.8" x2="-3.6" y2="-34.4" stroke="{chi}" stroke-width="0.65"/>'
        f'<line x1="-4" y1="-34" x2="-1" y2="-33.4" stroke="{lin}" stroke-width="0.8"/>'
        f'<circle cx="-2.4" cy="-32.4" r="2" fill="{sk}" stroke="{out}" stroke-width="0.55"/>'
    )
    el_g = rig.joint(uid, "elF", delay, (-1.4, -42.4), fore)
    upper = (
        f'<path d="M-3.8,-54L0.8,-53.2L0.6,-42L-3.2,-42.2Z" '
        f'fill="{ct}" stroke="{out}" stroke-width="0.65" stroke-linejoin="round"/>'
        f'<line x1="-3" y1="-52.4" x2="-2.6" y2="-43.4" stroke="{chi}" stroke-width="0.7"/>'
        + el_g
    )
    return rig.joint(uid, "shF", delay, (-1.6, -53.0), upper)


def _draw_head(c: dict[str, str], uid: str, delay: Any) -> str:
    sk = c["doc_fugitive_skin"]
    skhi = c["doc_fugitive_skin_hi"]
    sksh = c["doc_fugitive_skin_sh"]
    hr = c["doc_fugitive_hair"]
    hhi = c["doc_fugitive_hair_hi"]
    gold = c["doc_fugitive_gold"]
    out = c["doc_fugitive_outline"]

    inner = (
        # Long dark braids trailing cleanly down past the gold collar
        f'<path d="M2.6,-65.6q4.6,2.4,5.8,10.8l-2.2,.8q-1-5.8-4.2-8.4ZM4.2,-64.4q3.6,4,5.4,12.4l-2.2,.6q-1.4-5.8-4.2-10.2Z" '
        f'fill="{hr}" stroke="{out}" stroke-width=".55" stroke-linejoin="round"/>'
        f'<path d="M4.8,-60.2l2.4,.6M6,-56.6l2.4,.6M7,-53.2l2.2,.6" stroke="{hhi}" stroke-width=".55" stroke-linecap="round"/>'
        f'<rect x="-2" y="-56.8" width="4" height="4.2" fill="{sksh}" stroke="{out}" stroke-width=".5"/>'
        f'<path d="M-4.6,-63.8q-.4,7.4,4.4,8.2q4.8-.2,5-7.6Z" fill="{sk}" stroke="{out}" stroke-width=".65"/>'
        f'<path d="M-3.1,-61.8q0,2.6,.6,3.8" fill="none" stroke="{skhi}" stroke-width=".55" stroke-linecap="round"/>'
        f'<path d="M-4.8,-63.2q.4-5.2,5.6-4.8q5.2,.4,4.6,6.6l-2.2-.4q-.4-1.8-2.6-1.8l-5.4,.4Z" '
        f'fill="{hr}" stroke="{out}" stroke-width=".6" stroke-linejoin="round"/>'
        f'<path d="M-2.2,-66.4q2.4-.7,4.8,.5" fill="none" stroke="{hhi}" stroke-width=".55" stroke-linecap="round"/>'
        f'<circle cx="-2.4" cy="-60.6" r=".8" fill="{out}"/>'
        f'<path d="M-3.6,-62l2.4,.2" stroke="{hr}" stroke-width=".6" stroke-linecap="round"/>'
        f'<circle cx="1.6" cy="-58.6" r=".6" fill="{gold}"/>'
        f'<line x1="-3.3" y1="-57.2" x2="-1.5" y2="-57.4" stroke="{out}" stroke-width=".55" stroke-linecap="round"/>'
    )
    return rig.joint(uid, "head", delay, (0.0, -55.6), inner)


def _draw_torso(c: dict[str, str], uid: str, delay: Any, head_g: str) -> str:
    ct = c["doc_fugitive_coat"]
    chi = c["doc_fugitive_coat_hi"]
    csh = c["doc_fugitive_coat_sh"]
    lin = c["doc_fugitive_lining"]
    gd = c["doc_fugitive_gold"]
    ghi = c["doc_fugitive_gold_hi"]
    gsh = c["doc_fugitive_gold_sh"]
    vt = c["doc_fugitive_vest"]
    shrt = c["doc_fugitive_shirt"]
    out = c["doc_fugitive_outline"]

    inner = (
        # Navy frock coat flaring into structured tails with bright red lining
        f'<path d="M-5.8,-54.2Q-0.2,-55.8 5.6,-53.8L8.2,-24.2L3.8,-23.6L-5.6,-26.4Z" '
        f'fill="{ct}" stroke="{out}" stroke-width="0.7" stroke-linejoin="round"/>'
        f'<path d="M2,-54L5.6,-53.8L8.2,-24.2L3.8,-23.6L2.2,-35Z" fill="{csh}" opacity="0.5"/>'
        # Bright red interior coat lining at front edge & flared tail!
        f'<path d="M-4.6,-53.6L-1.8,-53.6L-2.8,-26.8L-5.4,-26.6Z" fill="{lin}"/>'
        f'<path d="M3,-24.2L5.6,-24.2L4.2,-32.6L2,-32.6Z" fill="{lin}" opacity="0.85"/>'
        # Patterned teal/gold brocade waistcoat over cream shirt
        f'<path d="M-2.8,-53.6L1.6,-53.4L1,-35L-3.2,-35.2Z" '
        f'fill="{vt}" stroke="{out}" stroke-width="0.45"/>'
        f'<path d="M-2,-53.6L0.2,-53.6L-1,-47.8Z" fill="{shrt}"/>'
        f'<path d="M-2.4,-46l1.2,-1.6l1.2,1.6l-1.2,1.6ZM-2.4,-41l1.2,-1.6l1.2,1.6l-1.2,1.6Z" '
        f'fill="{gd}" opacity="0.75"/>'
        # Iconic high flared GOLD collar wrapping behind the head!
        f'<path d="M-4.8,-53.6L-6.8,-59.8L-1.6,-57.6L4.2,-59.8L5.4,-53.4L2.2,-54L-2,-54Z" '
        f'fill="{gd}" stroke="{out}" stroke-width="0.6" stroke-linejoin="round"/>'
        f'<path d="M-6.4,-59L-2,-57.2" fill="none" stroke="{ghi}" stroke-width="0.9"/>'
        f'<path d="M2.2,-54L5.4,-53.4L4.2,-59.8L2,-56.8Z" fill="{gsh}" opacity="0.55"/>'
        f'<line x1="-5" y1="-52.2" x2="-4.8" y2="-28.6" stroke="{chi}" stroke-width="0.8"/>'
        + head_g
    )
    return rig.joint(uid, "torso", delay, (0.0, -34.6), inner)


def draw(c: dict[str, str], uid: str, delay: Any = 0, **kwargs: Any) -> tuple[str, str]:
    """Render the Fugitive Doctor sweeping a silver blaster rifle across the column."""
    safe_uid = rig.slug(uid)
    walk_intervals = kwargs.get("walk_intervals")
    if walk_intervals is None:
        walk_intervals = [(2.1, 4.3), (10.1, 12.2)]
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
        leg_b + arm_b + leg_f + torso_g + arm_f,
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

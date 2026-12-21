"""Fifteenth Doctor (Ncuti Gatwa) sprite module for the Doctor Who theme.

Local coordinates: origin (0, 0) = feet bottom-centre, facing -x, ~72 units tall.
Short fade haircut & mustache, warm tan leather trench coat, bright orange
jumper, dark trousers & shoes. Action (4.4..9.8s): joyful dance groove with
rhythmic torso sway, upbeat bounce, arm pumps, head bob, and floating music notes.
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
        "doc15_skin": "#8c5738",
        "doc15_skin_hi": "#b0724d",
        "doc15_skin_sh": "#5c3620",
        "doc15_hair": "#1c1512",
        "doc15_coat": "#b8824f",
        "doc15_coat_hi": "#dea671",
        "doc15_coat_sh": "#7d532c",
        "doc15_jumper": "#ff7a1a",
        "doc15_jumper_hi": "#ffa94d",
        "doc15_jumper_sh": "#cc5508",
        "doc15_trouser": "#2c3340",
        "doc15_trouser_sh": "#1a1f29",
        "doc15_shoe": "#1c1614",
        "doc15_note": "#ffd166",
        "doc15_note_b": "#5be3ff",
        "doc15_outline": "#12151f",
    },
    "light": {
        "doc15_skin": "#7d4c30",
        "doc15_skin_hi": "#9e6341",
        "doc15_skin_sh": "#522f1c",
        "doc15_hair": "#140f0d",
        "doc15_coat": "#a87240",
        "doc15_coat_hi": "#cc935c",
        "doc15_coat_sh": "#6e4724",
        "doc15_jumper": "#e8640c",
        "doc15_jumper_hi": "#ff9138",
        "doc15_jumper_sh": "#b34604",
        "doc15_trouser": "#232833",
        "doc15_trouser_sh": "#141820",
        "doc15_shoe": "#171210",
        "doc15_note": "#c96f00",
        "doc15_note_b": "#0b7fa3",
        "doc15_outline": "#141820",
    },
}

# Upbeat bounce (ty <= 0 so feet never clip floor) keeps leg walk keyframes fully shared!
POSES: dict[str, dict[str, Any]] = {
    "idle": {
        "body": {"ty": 0}, "torso": 0, "head": 0,
        "shF": -6, "elF": 14, "shB": -2, "elB": 10,
        "note1": {"ty": 4, "o": 0}, "note2": {"ty": 4, "o": 0}, "note3": {"ty": 4, "o": 0},
    },
    "gr_l": {
        "body": {"ty": -2.4}, "torso": -7, "head": -10,
        "shF": 54, "elF": 82, "shB": 16, "elB": 56,
        "note1": {"ty": -4, "o": 1}, "note2": {"ty": 2, "o": 0.4}, "note3": {"ty": -10, "o": 0.9},
    },
    "gr_r": {
        "body": {"ty": 0}, "torso": 7, "head": 10,
        "shF": 20, "elF": 54, "shB": 68, "elB": 76,
        "note1": {"ty": -12, "o": 0.95}, "note2": {"ty": -6, "o": 1}, "note3": {"ty": -18, "o": 0.2},
    },
    "gr_l2": {
        "body": {"ty": -2.8}, "torso": -8, "head": -12,
        "shF": 74, "elF": 62, "shB": 12, "elB": 48,
        "note1": {"ty": -20, "o": 0.15}, "note2": {"ty": -14, "o": 0.9}, "note3": {"ty": -2, "o": 1},
    },
    "gr_r2": {
        "body": {"ty": 0}, "torso": 8, "head": 9,
        "shF": 18, "elF": 66, "shB": 76, "elB": 60,
        "note1": {"ty": -2, "o": 1}, "note2": {"ty": -21, "o": 0.1}, "note3": {"ty": -12, "o": 0.95},
    },
    "spin": {
        "body": {"ty": -2.6}, "torso": -4, "head": -6,
        "shF": 88, "elF": 44, "shB": 82, "elB": 48,
        "note1": {"ty": -14, "o": 1}, "note2": {"ty": -8, "o": 1}, "note3": {"ty": -22, "o": 0.4},
    },
}

ACTION_SEQ: list[tuple[float, str]] = [
    (0.0, "idle"),
    (4.3, "idle"),
    (4.7, "gr_l"),
    (5.2, "gr_r"),
    (5.7, "gr_l2"),
    (6.2, "gr_r2"),
    (6.7, "spin"),
    (7.2, "gr_r"),
    (7.7, "gr_l"),
    (8.2, "gr_r2"),
    (8.7, "gr_l2"),
    (9.2, "spin"),
    (9.65, "idle"),
    (9.9, "idle"),
    (10.1, "idle"),
    (12.2, "idle"),
]


def _draw_leg(c: dict[str, str], uid: str, delay: Any, side: str, cx: float) -> str:
    front = side == "F"
    tr = c["doc15_trouser"] if front else c["doc15_trouser_sh"]
    sh = c["doc15_shoe"]
    out = c["doc15_outline"]

    ankle_svg = (
        f'<path d="M{rig.fmt(cx-2.3)},-3.6h4.7L{rig.fmt(cx+3)},-1.1L{rig.fmt(cx+2.8)},0'
        f'L{rig.fmt(cx-6.8)},0Q{rig.fmt(cx-6.2)},-2.5 {rig.fmt(cx-2.3)},-3.6Z" '
        f'fill="{sh}" stroke="{out}" stroke-width="0.65" stroke-linejoin="round"/>'
    )
    ankle_g = rig.joint(uid, f"ankle{side}", delay, (cx, -3.0), ankle_svg)

    shin_svg = (
        f'<path d="M{rig.fmt(cx-2.6)},-19.2h5.2L{rig.fmt(cx+2.2)},-3.2h-4.5Z" '
        f'fill="{tr}" stroke="{out}" stroke-width="0.65" stroke-linejoin="round"/>'
        + ankle_g
    )
    knee_g = rig.joint(uid, f"knee{side}", delay, (cx, -18.8), shin_svg)

    thigh_svg = (
        f'<path d="M{rig.fmt(cx-3.1)},-35.6h6.2L{rig.fmt(cx+2.8)},-18.2h-5.6Z" '
        f'fill="{tr}" stroke="{out}" stroke-width="0.65" stroke-linejoin="round"/>'
        + knee_g
    )
    return rig.joint(uid, f"hip{side}", delay, (cx, -35.0), thigh_svg)


def _draw_back_arm(c: dict[str, str], uid: str, delay: Any) -> str:
    csh = c["doc15_coat_sh"]
    sksh = c["doc15_skin_sh"]
    out = c["doc15_outline"]
    fore = (
        f'<path d="M1.2,-43.8L4.8,-43.4L4.2,-33.4L0.8,-33.8Z" '
        f'fill="{csh}" stroke="{out}" stroke-width="0.6" stroke-linejoin="round"/>'
        f'<circle cx="2.2" cy="-32.8" r="1.9" fill="{sksh}" stroke="{out}" stroke-width="0.5"/>'
    )
    el_g = rig.joint(uid, "elB", delay, (3.0, -43.2), fore)
    upper = (
        f'<path d="M1,-54.8L5.4,-54L5,-43L1.2,-43.4Z" '
        f'fill="{csh}" stroke="{out}" stroke-width="0.6" stroke-linejoin="round"/>'
        + el_g
    )
    return rig.joint(uid, "shB", delay, (3.2, -53.8), upper)


def _draw_front_arm(c: dict[str, str], uid: str, delay: Any) -> str:
    ct = c["doc15_coat"]
    chi = c["doc15_coat_hi"]
    sk = c["doc15_skin"]
    out = c["doc15_outline"]
    fore = (
        f'<path d="M-3.2,-43.8L0.6,-43.2L-0.8,-33.4L-4.2,-34Z" '
        f'fill="{ct}" stroke="{out}" stroke-width="0.65" stroke-linejoin="round"/>'
        f'<line x1="-2.8" y1="-42.6" x2="-3.6" y2="-34.8" stroke="{chi}" stroke-width="0.7"/>'
        f'<circle cx="-2.4" cy="-32.8" r="2" fill="{sk}" stroke="{out}" stroke-width="0.55"/>'
    )
    el_g = rig.joint(uid, "elF", delay, (-1.4, -43.2), fore)
    upper = (
        f'<path d="M-4,-54.8L0.8,-54L0.6,-42.8L-3.4,-43Z" '
        f'fill="{ct}" stroke="{out}" stroke-width="0.65" stroke-linejoin="round"/>'
        f'<line x1="-3.2" y1="-53.2" x2="-2.8" y2="-44.2" stroke="{chi}" stroke-width="0.75"/>'
        + el_g
    )
    return rig.joint(uid, "shF", delay, (-1.6, -53.8), upper)


def _draw_head(c: dict[str, str], uid: str, delay: Any) -> str:
    sk = c["doc15_skin"]
    skhi = c["doc15_skin_hi"]
    sksh = c["doc15_skin_sh"]
    hr = c["doc15_hair"]
    out = c["doc15_outline"]

    inner = (
        f'<rect x="-2.1" y="-57.6" width="4.2" height="4.2" fill="{sksh}" stroke="{out}" stroke-width="0.5"/>'
        # Face profile
        f'<path d="M-4.6,-64.6Q-5,-57.2 -0.2,-56.4Q4.6,-56.6 4.8,-64Z" '
        f'fill="{sk}" stroke="{out}" stroke-width="0.65"/>'
        f'<path d="M-3.6,-63Q-3.8,-59.8 -2.8,-58.4" fill="none" stroke="{skhi}" stroke-width="0.75" stroke-linecap="round"/>'
        # Short crisp fade haircut (flat sculpted top reaching ~-68.6, tapered back/temple)
        f'<path d="M-4.8,-64.2Q-4.8,-68.4 -0.4,-68.6Q4.6,-68.4 5.2,-64.2'
        f'L4.8,-60.4L3.2,-60.6Q3.2,-64.4 0.8,-65.4Q-2.2,-65.2 -4.8,-64.2Z" '
        f'fill="{hr}" stroke="{out}" stroke-width="0.6" stroke-linejoin="round"/>'
        # Eye, nose, signature mustache & joyful smile
        f'<circle cx="-2.6" cy="-61.4" r="0.8" fill="{out}"/>'
        f'<path d="M-4.6,-60.3Q-5.2,-59.5 -4.2,-59.1" fill="{sk}" stroke="{sksh}" stroke-width="0.45"/>'
        f'<path d="M-4.2,-58.6q1.4-.7,2.8.1" fill="none" stroke="{hr}" stroke-width=".9" stroke-linecap="round"/>'
        f'<path d="M-3.8,-57.3q1.3.5,2.2-.2" fill="none" stroke="#f5efe6" stroke-width=".55" stroke-linecap="round"/>'
    )
    return rig.joint(uid, "head", delay, (0.0, -56.4), inner)


def _draw_torso(c: dict[str, str], uid: str, delay: Any, head_g: str) -> str:
    ct = c["doc15_coat"]
    chi = c["doc15_coat_hi"]
    csh = c["doc15_coat_sh"]
    jp = c["doc15_jumper"]
    jhi = c["doc15_jumper_hi"]
    jsh = c["doc15_jumper_sh"]
    out = c["doc15_outline"]

    inner = (
        # Tan leather trench coat flaring nicely down to y=-24
        f'<path d="M-5.8,-55Q-0.2,-56.4 5.6,-54.6L8.2,-24.6L4,-24L-5.6,-26.6Z" '
        f'fill="{ct}" stroke="{out}" stroke-width="0.7" stroke-linejoin="round"/>'
        f'<path d="M2,-55L5.6,-54.6L8.2,-24.6L4,-24L2.2,-35.6Z" fill="{csh}" opacity="0.5"/>'
        # Bright iconic orange jumper peeking inside the open trench!
        f'<path d="M-3.8,-54.8L1.6,-54.6L1,-35.2L-4.2,-35.4Z" '
        f'fill="{jp}" stroke="{out}" stroke-width="0.5"/>'
        f'<line x1="-2.8" y1="-53.4" x2="-3.1" y2="-37.2" stroke="{jhi}" stroke-width="0.9"/>'
        f'<line x1="-4.1" y1="-36.4" x2="0.9" y2="-36.2" stroke="{jsh}" stroke-width="1.1"/>'
        # Leather trench lapel + highlight sheen
        f'<path d="M-4,-54.8L-5.8,-48.2L-3.8,-45.2" fill="{ct}" stroke="{out}" stroke-width="0.5"/>'
        f'<line x1="-5.2" y1="-53.4" x2="-5" y2="-28.8" stroke="{chi}" stroke-width="0.9"/>'
        f'<line x1="-4" y1="-39.8" x2="5.8" y2="-39.4" stroke="{csh}" stroke-width="0.9"/>'
        + head_g
    )
    return rig.joint(uid, "torso", delay, (0.0, -35.4), inner)


def _draw_notes(c: dict[str, str], uid: str, delay: Any) -> str:
    n1 = c["doc15_note"]
    n2 = c["doc15_note_b"]
    # Three crisp floating music notes (beamed + single eighth notes) around head
    g1 = rig.joint(
        uid, "note1", delay, (-16.0, -64.0),
        f'<path d="M-17.6,-60v-7l5,-1.6v7" fill="none" stroke="{n1}" stroke-width="1.2" stroke-linecap="round"/>'
        f'<line x1="-17.6" y1="-67" x2="-12.6" y2="-68.6" stroke="{n1}" stroke-width="1.8"/>'
        f'<circle cx="-18.6" cy="-59.8" r="1.5" fill="{n1}"/>'
        f'<circle cx="-13.6" cy="-61.4" r="1.5" fill="{n1}"/>',
    )
    g2 = rig.joint(
        uid, "note2", delay, (13.0, -62.0),
        f'<path d="M12.6,-58.6v-7.4l3,1.4" fill="none" stroke="{n2}" stroke-width="1.25" stroke-linecap="round"/>'
        f'<circle cx="11.4" cy="-58.4" r="1.6" fill="{n2}"/>',
    )
    g3 = rig.joint(
        uid, "note3", delay, (-8.0, -73.0),
        f'<path d="M-7.2,-69.6v-6.4l2.8,1.2" fill="none" stroke="{n1}" stroke-width="1.2" stroke-linecap="round"/>'
        f'<circle cx="-8.3" cy="-69.4" r="1.45" fill="{n1}"/>',
    )
    return g1 + g2 + g3


def draw(c: dict[str, str], uid: str, delay: Any = 0, **kwargs: Any) -> tuple[str, str]:
    """Render the Fifteenth Doctor with dance groove and floating music notes."""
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
    notes_g = _draw_notes(c, safe_uid, delay)

    body_svg = rig.joint(
        safe_uid, "body", delay, (0.0, 0.0),
        leg_b + arm_b + leg_f + torso_g + arm_f,
    )
    svg = f'<g class="sp-{safe_uid}">{rig.shadow(rx=12.0, ry=2.3, opacity=0.22)}{body_svg}{notes_g}</g>'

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

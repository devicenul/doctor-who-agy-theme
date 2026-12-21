"""Sixth Doctor (Colin Baker) sprite for the Doctor Who theme.

Local units, origin (0, 0) = feet bottom-centre, facing -x, height 72 units.
Blond curly hair, loud multicoloured patchwork coat, cravat, yellow striped trousers.
Action (4.4..9.8s): holds up a glinting hand mirror, pats his curls, and puffs lapels!
"""

from __future__ import annotations

from typing import Any

try:
    from tools import rig
except ImportError:
    import rig  # type: ignore[no-redef]

HEIGHT = 72.0
GAIT = "natural"

COLORS: dict[str, dict[str, str]] = {
    "dark": {
        "doc06_hair": "#f0d06c",
        "doc06_hair_hi": "#fff0a8",
        "doc06_skin": "#f0c2a2",
        "doc06_skin_sh": "#cc9878",
        "doc06_red": "#e63b43",
        "doc06_yellow": "#f2c938",
        "doc06_green": "#39a86b",
        "doc06_blue": "#3b7be0",
        "doc06_orange": "#f07c29",
        "doc06_cravat": "#4cd6c4",
        "doc06_trouser": "#e8c448",
        "doc06_trouser_sh": "#ba9729",
        "doc06_mirror": "#c2e6ff",
        "doc06_line": "#1a1824",
    },
    "light": {
        "doc06_hair": "#c9a230",
        "doc06_hair_hi": "#e8c55a",
        "doc06_skin": "#e3ae8c",
        "doc06_skin_sh": "#bd8462",
        "doc06_red": "#bd2028",
        "doc06_yellow": "#c79a12",
        "doc06_green": "#1e7d4a",
        "doc06_blue": "#2058b0",
        "doc06_orange": "#c4570c",
        "doc06_cravat": "#1c9485",
        "doc06_trouser": "#c49b1d",
        "doc06_trouser_sh": "#94720c",
        "doc06_mirror": "#8bc7f0",
        "doc06_line": "#15131f",
    },
}

POSES: dict[str, dict[str, Any]] = {
    "idle": {
        "torso": 0.0,
        "head": 0.0,
        "shF": 0.0,
        "elF": 8.0,
        "shB": 0.0,
        "elB": 6.0,
        "mirror": {"o": 0.0},
        "glint": {"o": 0.0, "sx": 0.4, "sy": 0.4},
    },
    "admire": {
        "torso": 2.0,
        "head": -4.0,
        "shF": 54.0,
        "elF": 44.0,
        "shB": 16.0,
        "elB": 24.0,
        "mirror": {"o": 1.0},
        "glint": {"o": 1.0, "sx": 1.1, "sy": 1.1},
    },
    "pat_curls": {
        "torso": 3.0,
        "head": 4.0,
        "shF": 56.0,
        "elF": 48.0,
        "shB": 106.0,
        "elB": 72.0,
        "mirror": {"o": 1.0},
        "glint": {"o": 0.3, "sx": 0.7, "sy": 0.7},
    },
    "pat_curls2": {
        "torso": 3.0,
        "head": -2.0,
        "shF": 54.0,
        "elF": 44.0,
        "shB": 94.0,
        "elB": 62.0,
        "mirror": {"o": 1.0},
        "glint": {"o": 1.0, "sx": 1.2, "sy": 1.2},
    },
    "puff": {
        "torso": 6.0,
        "head": -5.0,
        "shF": 36.0,
        "elF": 74.0,
        "shB": 36.0,
        "elB": 74.0,
        "mirror": {"o": 0.0},
        "glint": {"o": 0.0, "sx": 0.4, "sy": 0.4},
    },
}

ACTION_SEQ: list[tuple[float, str]] = [
    (0.0, "idle"),
    (4.3, "idle"),
    (4.9, "admire"),
    (5.7, "pat_curls"),
    (6.3, "pat_curls2"),
    (6.9, "pat_curls"),
    (7.6, "admire"),
    (8.3, "puff"),
    (9.4, "puff"),
    (9.9, "idle"),
]


def _leg(c: dict[str, str], uid: str, delay: Any, side: str, x: float, back: bool) -> str:
    tr = c["doc06_trouser_sh"] if back else c["doc06_trouser"]
    ln = c["doc06_line"]
    ft = rig.joint(
        uid,
        f"ankle{side}",
        delay,
        (x, -3.8),
        f'<path d="M{rig.fmt(x+2.4)},-3.8 H{rig.fmt(x-1.6)} L{rig.fmt(x-5.4)},-1.3 L{rig.fmt(x-5.2)},0 H{rig.fmt(x+2.6)}Z" fill="{ln}"/>',
    )
    sh = rig.joint(
        uid,
        f"knee{side}",
        delay,
        (x, -19.5),
        f'<path d="M{rig.fmt(x-2.6)},-19.8 H{rig.fmt(x+2.6)} L{rig.fmt(x+2.3)},-3.4 H{rig.fmt(x-2.4)}Z" fill="{tr}" stroke="{ln}" stroke-width="0.55"/>'
        f'<line x1="{rig.fmt(x-0.8)}" y1="-19.2" x2="{rig.fmt(x-0.8)}" y2="-3.6" stroke="{ln}" stroke-width="0.55" opacity="0.65"/>'
        f'<line x1="{rig.fmt(x+1.0)}" y1="-19.2" x2="{rig.fmt(x+1.0)}" y2="-3.6" stroke="{ln}" stroke-width="0.55" opacity="0.65"/>{ft}',
    )
    return rig.joint(
        uid,
        f"hip{side}",
        delay,
        (x, -36.0),
        f'<path d="M{rig.fmt(x-3.2)},-36.4 H{rig.fmt(x+3.4)} L{rig.fmt(x+2.7)},-19.2 H{rig.fmt(x-2.7)}Z" fill="{tr}" stroke="{ln}" stroke-width="0.55"/>'
        f'<line x1="{rig.fmt(x-0.9)}" y1="-35.8" x2="{rig.fmt(x-0.8)}" y2="-19.6" stroke="{ln}" stroke-width="0.55" opacity="0.65"/>{sh}',
    )


def _arm(c: dict[str, str], uid: str, delay: Any, side: str, x: float, back: bool) -> str:
    up_c = c["doc06_blue"] if back else c["doc06_yellow"]
    lo_c = c["doc06_green"] if back else c["doc06_red"]
    sk = c["doc06_skin_sh"] if back else c["doc06_skin"]
    ln = c["doc06_line"]

    mirror = ""
    if not back:
        glint = rig.joint(
            uid,
            "glint",
            delay,
            (x - 0.8, -28.0),
            f'<path d="M{rig.fmt(x-4.2)},-28.0 L{rig.fmt(x-0.8)},-29.0 L{rig.fmt(x-0.8)},-32.0 L{rig.fmt(x-0.0)},-29.0 L{rig.fmt(x+2.8)},-28.0 L{rig.fmt(x-0.0)},-27.0 L{rig.fmt(x-0.8)},-24.2 L{rig.fmt(x-1.6)},-27.0Z" fill="#ffffff"/>',
        )
        mirror = rig.joint(
            uid,
            "mirror",
            delay,
            (x - 0.5, -33.5),
            f'<line x1="{rig.fmt(x-0.5)}" y1="-33.5" x2="{rig.fmt(x-0.8)}" y2="-30.4" stroke="{c["doc06_yellow"]}" stroke-width="1.2"/>'
            f'<ellipse cx="{rig.fmt(x-0.8)}" cy="-28.0" rx="2.6" ry="3.2" fill="{c["doc06_mirror"]}" stroke="{c["doc06_yellow"]}" stroke-width="0.9"/>{glint}',
        )
    el = rig.joint(
        uid,
        f"el{side}",
        delay,
        (x, -44.0),
        f'<path d="M{rig.fmt(x-1.7)},-44.2 H{rig.fmt(x+1.7)} L{rig.fmt(x+1.4)},-35.5 H{rig.fmt(x-1.5)}Z" fill="{lo_c}" stroke="{ln}" stroke-width="0.55"/>'
        f'{mirror}<ellipse cx="{rig.fmt(x-0.3)}" cy="-34.2" rx="1.6" ry="1.8" fill="{sk}" stroke="{ln}" stroke-width="0.45"/>',
    )
    return rig.joint(
        uid,
        f"sh{side}",
        delay,
        (x, -55.0),
        f'<path d="M{rig.fmt(x-2.1)},-55.0 Q{rig.fmt(x)},-56.8 {rig.fmt(x+2.1)},-55.0 L{rig.fmt(x+1.8)},-43.6 H{rig.fmt(x-1.8)}Z" fill="{up_c}" stroke="{ln}" stroke-width="0.55"/>{el}',
    )


def draw(c: dict[str, str], uid: str, delay: Any = 0, **kwargs: Any) -> tuple[str, str]:
    """Render Sixth Doctor with loud patchwork coat, glinting mirror, and curl pat."""
    walk_intervals = kwargs.get("walk_intervals")
    if walk_intervals is None:
        walk_intervals = [(2.1, 4.3), (10.1, 12.2)]
    action_seq = kwargs.get("action_seq") or ACTION_SEQ
    total_s = float(kwargs.get("total_s", 17.0))
    phase = float(kwargs.get("phase", 0.0))

    ln = c["doc06_line"]
    head = rig.joint(
        uid,
        "head",
        delay,
        (0.0, -58.5),
        f'<rect x="-1.6" y="-59.8" width="3.4" height="3.0" rx="0.8" fill="{c["doc06_skin_sh"]}" stroke="{ln}" stroke-width="0.45"/>'
        f'<path d="M-4.6,-65.2 L-5.7,-62.2 L-4.7,-61.6 L-4.6,-59.4 C-3.4,-58.0 0.8,-58.0 2.4,-59.6 C3.5,-61.2 3.2,-65.8 0.6,-67.2 C-1.8,-68.0 -4.4,-66.8 -4.6,-65.2Z" fill="{c["doc06_skin"]}" stroke="{ln}" stroke-width="0.55"/>'
        f'<circle cx="-3.1" cy="-63.8" r="0.65" fill="{ln}"/><line x1="-4.3" y1="-60.8" x2="-2.5" y2="-60.6" stroke="{ln}" stroke-width="0.5"/>'
        # Golden blond bouncy curls
        f'<path d="M-4.8,-65.4 C-5.4,-69.8 -1.6,-72.2 2.8,-71.6 C6.8,-70.8 8.2,-66.0 6.8,-60.4 C5.8,-57.8 3.2,-57.4 1.6,-59.0 C2.6,-61.2 2.2,-64.2 0.2,-65.2 C-1.6,-66.0 -3.4,-65.8 -4.8,-65.4Z" fill="{c["doc06_hair"]}" stroke="{ln}" stroke-width="0.6"/>'
        f'<path d="M-2.6,-69.6 C0.2,-71.0 3.8,-70.2 5.4,-67.4" fill="none" stroke="{c["doc06_hair_hi"]}" stroke-width="1.1" stroke-linecap="round"/>',
    )
    torso = rig.joint(
        uid,
        "torso",
        delay,
        (0.0, -36.0),
        # Loud multicoloured patchwork coat!
        f'<path d="M-5.4,-55.8 C-2.4,-57.2 2.8,-57.2 5.6,-55.6 L6.8,-23.5 L-5.4,-23.5Z" fill="{c["doc06_red"]}" stroke="{ln}" stroke-width="0.6" stroke-linejoin="round"/>'
        f'<rect x="-5.0" y="-44.0" width="5.2" height="10.5" fill="{c["doc06_yellow"]}"/>'
        f'<rect x="0.2" y="-55.0" width="5.0" height="11.0" fill="{c["doc06_green"]}"/>'
        f'<rect x="0.2" y="-34.5" width="5.6" height="10.6" fill="{c["doc06_blue"]}"/>'
        f'<rect x="-5.0" y="-33.5" width="5.2" height="9.6" fill="{c["doc06_orange"]}"/>'
        # Contrasting lapel & bright teal cravat
        f'<polygon points="-4.6,-55.8 -0.6,-55.8 -2.6,-47.5 -4.6,-48.2" fill="{c["doc06_cravat"]}" stroke="{ln}" stroke-width="0.35"/>'
        f'<path d="M-0.4,-56.0 L1.6,-55.2 L-2.4,-45.2 L-3.6,-46.2Z" fill="{c["doc06_yellow"]}" stroke="{ln}" stroke-width="0.35"/>{head}',
    )
    body = rig.joint(
        uid,
        "body",
        delay,
        (0.0, -36.0),
        f'{_leg(c, uid, delay, "B", 0.9, True)}{_arm(c, uid, delay, "B", 1.8, True)}{torso}{_leg(c, uid, delay, "F", -0.8, False)}{_arm(c, uid, delay, "F", -0.4, False)}',
    )
    svg = f"<g>{rig.shadow(rx=11.0, ry=2.1, opacity=0.22)}{body}</g>"
    css = rig.actor_css(uid, walk_intervals, action_seq, POSES, total_s, step=0.4, preset=GAIT, delay=delay, phase=phase)
    return svg, css

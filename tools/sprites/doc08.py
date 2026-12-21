"""Eighth Doctor (Paul McGann) sprite for the Doctor Who theme.

Local units, origin (0, 0) = feet bottom-centre, facing -x, height 72 units.
Flowing brown hair, green velvet frock coat, pale cravat & grey waistcoat, dark trousers.
Action (4.4..9.8s): snaps open a brass pocket watch with a bright glint and scans column.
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
        "doc08_hair": "#69432c",
        "doc08_hair_hi": "#946446",
        "doc08_skin": "#f0c2a2",
        "doc08_skin_sh": "#cc9878",
        "doc08_coat": "#256e4d",
        "doc08_coat_hi": "#3da374",
        "doc08_coat_sh": "#164731",
        "doc08_vest": "#aeb7c7",
        "doc08_cravat": "#f2efe4",
        "doc08_trouser": "#373d4d",
        "doc08_trouser_sh": "#222633",
        "doc08_brass": "#f0c754",
        "doc08_watch_face": "#fff9e6",
        "doc08_line": "#141821",
    },
    "light": {
        "doc08_hair": "#4a2c1a",
        "doc08_hair_hi": "#70462c",
        "doc08_skin": "#e3ae8c",
        "doc08_skin_sh": "#bd8462",
        "doc08_coat": "#184f36",
        "doc08_coat_hi": "#2a7854",
        "doc08_coat_sh": "#0e3322",
        "doc08_vest": "#8690a1",
        "doc08_cravat": "#e6e0d1",
        "doc08_trouser": "#282d3b",
        "doc08_trouser_sh": "#171a24",
        "doc08_brass": "#ba8d1a",
        "doc08_watch_face": "#f2ead5",
        "doc08_line": "#10141c",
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
        "watch": {"o": 0.0},
        "glint": {"o": 0.0, "sx": 0.4, "sy": 0.4},
    },
    "open_watch": {
        "torso": -2.0,
        "head": 8.0,
        "shF": 42.0,
        "elF": 42.0,
        "shB": 14.0,
        "elB": 28.0,
        "watch": {"o": 1.0},
        "glint": {"o": 1.0, "sx": 1.25, "sy": 1.25},
    },
    "scan_l": {
        "torso": -3.0,
        "head": -8.0,
        "shF": 44.0,
        "elF": 38.0,
        "shB": 12.0,
        "elB": 22.0,
        "watch": {"o": 1.0},
        "glint": {"o": 0.35, "sx": 0.7, "sy": 0.7},
    },
    "scan_r": {
        "torso": 1.0,
        "head": 6.0,
        "shF": 40.0,
        "elF": 44.0,
        "shB": 10.0,
        "elB": 20.0,
        "watch": {"o": 1.0},
        "glint": {"o": 1.0, "sx": 1.15, "sy": 1.15},
    },
}

ACTION_SEQ: list[tuple[float, str]] = [
    (0.0, "idle"),
    (4.3, "idle"),
    (4.9, "open_watch"),
    (5.8, "open_watch"),
    (6.8, "scan_l"),
    (8.0, "scan_r"),
    (9.2, "open_watch"),
    (9.9, "idle"),
]


def _leg(c: dict[str, str], uid: str, delay: Any, side: str, x: float, back: bool) -> str:
    tr = c["doc08_trouser_sh"] if back else c["doc08_trouser"]
    ln = c["doc08_line"]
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
        f'<path d="M{rig.fmt(x-2.6)},-19.8 H{rig.fmt(x+2.6)} L{rig.fmt(x+2.2)},-3.4 H{rig.fmt(x-2.3)}Z" fill="{tr}" stroke="{ln}" stroke-width="0.55"/>{ft}',
    )
    return rig.joint(
        uid,
        f"hip{side}",
        delay,
        (x, -36.0),
        f'<path d="M{rig.fmt(x-3.1)},-36.4 H{rig.fmt(x+3.3)} L{rig.fmt(x+2.7)},-19.2 H{rig.fmt(x-2.7)}Z" fill="{tr}" stroke="{ln}" stroke-width="0.55"/>{sh}',
    )


def _arm(c: dict[str, str], uid: str, delay: Any, side: str, x: float, back: bool) -> str:
    ct = c["doc08_coat_sh"] if back else c["doc08_coat"]
    hi = c["doc08_coat"] if back else c["doc08_coat_hi"]
    sk = c["doc08_skin_sh"] if back else c["doc08_skin"]
    ln = c["doc08_line"]

    watch = ""
    if not back:
        glint = rig.joint(
            uid,
            "glint",
            delay,
            (x - 1.2, -31.6),
            f'<path d="M{rig.fmt(x-4.6)},-31.6 L{rig.fmt(x-1.6)},-32.3 L{rig.fmt(x-1.2)},-35.2 L{rig.fmt(x-0.6)},-32.3 L{rig.fmt(x+2.2)},-31.6 L{rig.fmt(x-0.6)},-30.9 L{rig.fmt(x-1.2)},-28.0 L{rig.fmt(x-1.6)},-30.9Z" fill="#ffffff"/>',
        )
        watch = rig.joint(
            uid,
            "watch",
            delay,
            (x - 1.2, -32.2),
            f'<path d="M{rig.fmt(x+0.4)},-34.0 Q{rig.fmt(x+1.6)},-31.5 {rig.fmt(x-0.2)},-31.4" fill="none" stroke="{c["doc08_brass"]}" stroke-width="0.6"/>'
            f'<circle cx="{rig.fmt(x-1.2)}" cy="-31.6" r="2.2" fill="{c["doc08_watch_face"]}" stroke="{c["doc08_brass"]}" stroke-width="0.9"/>'
            f'<path d="M{rig.fmt(x-3.2)},-32.6 L{rig.fmt(x-5.2)},-34.4" stroke="{c["doc08_brass"]}" stroke-width="0.9" stroke-linecap="round"/>{glint}',
        )
    el = rig.joint(
        uid,
        f"el{side}",
        delay,
        (x, -44.0),
        f'<path d="M{rig.fmt(x-1.7)},-44.2 H{rig.fmt(x+1.7)} L{rig.fmt(x+1.4)},-35.5 H{rig.fmt(x-1.5)}Z" fill="{ct}" stroke="{ln}" stroke-width="0.55"/>'
        f'{watch}<ellipse cx="{rig.fmt(x-0.3)}" cy="-34.2" rx="1.6" ry="1.8" fill="{sk}" stroke="{ln}" stroke-width="0.45"/>',
    )
    return rig.joint(
        uid,
        f"sh{side}",
        delay,
        (x, -55.0),
        f'<path d="M{rig.fmt(x-2.1)},-55.0 Q{rig.fmt(x)},-56.8 {rig.fmt(x+2.1)},-55.0 L{rig.fmt(x+1.8)},-43.6 H{rig.fmt(x-1.8)}Z" fill="{ct}" stroke="{ln}" stroke-width="0.55"/>'
        f'<line x1="{rig.fmt(x-1.1)}" y1="-54.0" x2="{rig.fmt(x-1.1)}" y2="-44.2" stroke="{hi}" stroke-width="0.7" opacity="0.75"/>{el}',
    )


def draw(c: dict[str, str], uid: str, delay: Any = 0, **kwargs: Any) -> tuple[str, str]:
    """Render Eighth Doctor with green velvet coat and glinting brass pocket watch."""
    walk_intervals = kwargs.get("walk_intervals")
    if walk_intervals is None:
        walk_intervals = [(2.1, 4.3), (10.1, 12.2)]
    action_seq = kwargs.get("action_seq") or ACTION_SEQ
    total_s = float(kwargs.get("total_s", 17.0))
    phase = float(kwargs.get("phase", 0.0))

    ln = c["doc08_line"]
    head = rig.joint(
        uid,
        "head",
        delay,
        (0.0, -58.5),
        f'<rect x="-1.6" y="-59.8" width="3.4" height="3.0" rx="0.8" fill="{c["doc08_skin_sh"]}" stroke="{ln}" stroke-width="0.45"/>'
        f'<path d="M-4.6,-65.2 L-5.6,-62.2 L-4.7,-61.6 L-4.6,-59.4 C-3.4,-58.0 0.8,-58.0 2.4,-59.6 C3.5,-61.2 3.2,-65.8 0.6,-67.2 C-1.8,-68.0 -4.4,-66.8 -4.6,-65.2Z" fill="{c["doc08_skin"]}" stroke="{ln}" stroke-width="0.55"/>'
        f'<circle cx="-3.1" cy="-63.8" r="0.65" fill="{ln}"/><line x1="-4.3" y1="-60.8" x2="-2.6" y2="-60.8" stroke="{ln}" stroke-width="0.45"/>'
        # Flowing romantic chestnut brown hair down to collar
        f'<path d="M-4.6,-65.4 C-5.0,-69.4 -1.2,-71.8 3.2,-71.0 C7.0,-70.0 8.2,-64.4 6.8,-56.4 C5.4,-55.0 3.0,-55.4 1.8,-57.2 C3.0,-60.2 2.4,-64.2 0.2,-65.4 C-1.6,-66.0 -3.2,-65.8 -4.6,-65.4Z" fill="{c["doc08_hair"]}" stroke="{ln}" stroke-width="0.6"/>'
        f'<path d="M-2.2,-69.2 C0.6,-70.4 4.0,-69.6 5.6,-66.2" fill="none" stroke="{c["doc08_hair_hi"]}" stroke-width="1.0" stroke-linecap="round"/>',
    )
    torso = rig.joint(
        uid,
        "torso",
        delay,
        (0.0, -36.0),
        # Long green velvet frock coat
        f'<path d="M-5.2,-55.8 C-2.4,-57.2 2.8,-57.2 5.4,-55.6 L6.8,-22.5 L0.6,-22.5 L-1.4,-35.5 L-5.2,-35.5Z" fill="{c["doc08_coat"]}" stroke="{ln}" stroke-width="0.6" stroke-linejoin="round"/>'
        f'<line x1="3.4" y1="-54.6" x2="4.4" y2="-24.0" stroke="{c["doc08_coat_hi"]}" stroke-width="0.85" opacity="0.7"/>'
        # Grey waistcoat & pale cream cravat
        f'<polygon points="-4.8,-55.8 -0.6,-55.8 -2.2,-36.0 -5.0,-36.0" fill="{c["doc08_vest"]}"/>'
        f'<polygon points="-4.4,-56.4 -1.0,-56.4 -2.6,-49.0 -4.6,-49.8" fill="{c["doc08_cravat"]}" stroke="{ln}" stroke-width="0.35"/>'
        f'<circle cx="-2.8" cy="-42.0" r="0.6" fill="{c["doc08_brass"]}"/><circle cx="-2.8" cy="-38.8" r="0.6" fill="{c["doc08_brass"]}"/>{head}',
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

"""Fourth Doctor (Tom Baker) sprite for the Doctor Who theme.

Local units, origin (0, 0) = feet bottom-centre, facing -x, height 73 units.
Brown fedora, unruly curls, long coat, iconic striped scarf, paper bag of jelly babies.
Action (4.4..9.8s): offers jelly baby bag, tosses a jelly baby in an arc & catches it!
"""

from __future__ import annotations

from typing import Any

try:
    from tools import rig
except ImportError:
    import rig  # type: ignore[no-redef]

HEIGHT = 73.0
GAIT = "natural"

COLORS: dict[str, dict[str, str]] = {
    "dark": {
        "doc04_hat": "#6e4830",
        "doc04_hat_hi": "#946446",
        "doc04_hair": "#5c3924",
        "doc04_skin": "#f0c2a2",
        "doc04_skin_sh": "#cc9878",
        "doc04_coat": "#7a3b34",
        "doc04_coat_hi": "#a3534a",
        "doc04_coat_sh": "#52241f",
        "doc04_trouser": "#464b59",
        "doc04_trouser_sh": "#2c303b",
        "doc04_sc_burg": "#b02c44",
        "doc04_sc_must": "#ebb838",
        "doc04_sc_olive": "#6d8c3e",
        "doc04_sc_camel": "#d6aa6b",
        "doc04_bag": "#f5f2e6",
        "doc04_jb": "#ff4d6d",
        "doc04_line": "#17141a",
    },
    "light": {
        "doc04_hat": "#52331f",
        "doc04_hat_hi": "#754b30",
        "doc04_hair": "#422616",
        "doc04_skin": "#e3ae8c",
        "doc04_skin_sh": "#bd8462",
        "doc04_coat": "#5c2620",
        "doc04_coat_hi": "#823a32",
        "doc04_coat_sh": "#3d1612",
        "doc04_trouser": "#333845",
        "doc04_trouser_sh": "#20242e",
        "doc04_sc_burg": "#851b2f",
        "doc04_sc_must": "#b88612",
        "doc04_sc_olive": "#4a6324",
        "doc04_sc_camel": "#a37538",
        "doc04_bag": "#e8e3d3",
        "doc04_jb": "#d91c42",
        "doc04_line": "#141017",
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
        "bag": {"o": 0.0},
        "jb": {"tx": 0.0, "ty": 0.0, "o": 0.0},
    },
    "offer": {
        "torso": -3.0,
        "head": -2.0,
        "shF": 48.0,
        "elF": 28.0,
        "shB": 14.0,
        "elB": 32.0,
        "bag": {"o": 1.0},
        "jb": {"tx": -11.0, "ty": -46.0, "o": 0.0},
    },
    "toss_launch": {
        "torso": -1.0,
        "head": 4.0,
        "shF": 58.0,
        "elF": 42.0,
        "shB": 28.0,
        "elB": 50.0,
        "bag": {"o": 1.0},
        "jb": {"tx": -11.0, "ty": -54.0, "o": 1.0},
    },
    "toss_peak": {
        "torso": 3.0,
        "head": 16.0,
        "shF": 44.0,
        "elF": 30.0,
        "shB": 18.0,
        "elB": 30.0,
        "bag": {"o": 1.0},
        "jb": {"tx": -8.0, "ty": -76.0, "o": 1.0},
    },
    "catch": {
        "torso": 2.0,
        "head": 12.0,
        "shF": 42.0,
        "elF": 26.0,
        "shB": 12.0,
        "elB": 24.0,
        "bag": {"o": 1.0},
        "jb": {"tx": -4.0, "ty": -61.0, "o": 1.0},
    },
    "chew": {
        "torso": -2.0,
        "head": -4.0,
        "shF": 46.0,
        "elF": 28.0,
        "shB": 10.0,
        "elB": 22.0,
        "bag": {"o": 1.0},
        "jb": {"tx": -4.0, "ty": -61.0, "o": 0.0},
    },
}

ACTION_SEQ: list[tuple[float, str]] = [
    (0.0, "idle"),
    (4.3, "idle"),
    (4.8, "offer"),
    (5.8, "offer"),
    (6.2, "toss_launch"),
    (6.7, "toss_peak"),
    (7.3, "catch"),
    (7.6, "chew"),
    (9.4, "offer"),
    (9.9, "idle"),
]


def _leg(c: dict[str, str], uid: str, delay: Any, side: str, x: float, back: bool) -> str:
    tr = c["doc04_trouser_sh"] if back else c["doc04_trouser"]
    ln = c["doc04_line"]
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
        f'<path d="M{rig.fmt(x-2.6)},-19.8 H{rig.fmt(x+2.6)} L{rig.fmt(x+2.3)},-3.4 H{rig.fmt(x-2.3)}Z" fill="{tr}" stroke="{ln}" stroke-width="0.55"/>{ft}',
    )
    return rig.joint(
        uid,
        f"hip{side}",
        delay,
        (x, -36.0),
        f'<path d="M{rig.fmt(x-3.1)},-36.4 H{rig.fmt(x+3.3)} L{rig.fmt(x+2.7)},-19.2 H{rig.fmt(x-2.7)}Z" fill="{tr}" stroke="{ln}" stroke-width="0.55"/>{sh}',
    )


def _arm(c: dict[str, str], uid: str, delay: Any, side: str, x: float, back: bool) -> str:
    ct = c["doc04_coat_sh"] if back else c["doc04_coat"]
    hi = c["doc04_coat"] if back else c["doc04_coat_hi"]
    sk = c["doc04_skin_sh"] if back else c["doc04_skin"]
    ln = c["doc04_line"]

    bag = ""
    if not back:
        bag = rig.joint(
            uid,
            "bag",
            delay,
            (x - 1.0, -34.0),
            f'<polygon points="{rig.fmt(x-3.8)},-35.8 {rig.fmt(x+1.4)},-35.8 {rig.fmt(x+2.0)},-29.8 {rig.fmt(x-4.2)},-29.8" fill="{c["doc04_bag"]}" stroke="{ln}" stroke-width="0.5"/>'
            f'<circle cx="{rig.fmt(x-2.0)}" cy="-35.8" r="0.9" fill="{c["doc04_jb"]}"/>'
            f'<circle cx="{rig.fmt(x-0.2)}" cy="-35.8" r="0.9" fill="{c["doc04_sc_must"]}"/>',
        )
    el = rig.joint(
        uid,
        f"el{side}",
        delay,
        (x, -44.0),
        f'<path d="M{rig.fmt(x-1.7)},-44.2 H{rig.fmt(x+1.7)} L{rig.fmt(x+1.4)},-35.5 H{rig.fmt(x-1.5)}Z" fill="{ct}" stroke="{ln}" stroke-width="0.55"/>'
        f'{bag}<ellipse cx="{rig.fmt(x-0.3)}" cy="-34.2" rx="1.6" ry="1.8" fill="{sk}" stroke="{ln}" stroke-width="0.45"/>',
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
    """Render Fourth Doctor with fedora, long striped scarf, and jelly baby toss."""
    walk_intervals = kwargs.get("walk_intervals")
    if walk_intervals is None:
        walk_intervals = [(2.1, 4.3), (10.1, 12.2)]
    action_seq = kwargs.get("action_seq") or ACTION_SEQ
    total_s = float(kwargs.get("total_s", 17.0))
    phase = float(kwargs.get("phase", 0.0))

    ln = c["doc04_line"]
    head = rig.joint(
        uid,
        "head",
        delay,
        (0.0, -58.5),
        f'<rect x="-1.6" y="-59.8" width="3.4" height="3.0" rx="0.8" fill="{c["doc04_skin_sh"]}" stroke="{ln}" stroke-width="0.45"/>'
        # Unruly brown curls behind & around head
        f'<path d="M-3.0,-66.5 C3.5,-69.0 8.5,-64.5 7.4,-58.6 C6.6,-55.8 3.6,-55.4 1.6,-57.2 Z" fill="{c["doc04_hair"]}" stroke="{ln}" stroke-width="0.55"/>'
        # Expressive face
        f'<path d="M-4.6,-65.2 L-5.8,-62.2 L-4.8,-61.6 L-4.6,-59.4 C-3.4,-58.0 0.8,-58.0 2.4,-59.6 C3.5,-61.2 3.2,-65.8 0.6,-67.2 C-1.8,-68.0 -4.4,-66.8 -4.6,-65.2Z" fill="{c["doc04_skin"]}" stroke="{ln}" stroke-width="0.55"/>'
        f'<circle cx="-3.1" cy="-63.8" r="0.75" fill="{ln}"/><path d="M-4.6,-60.8 Q-3.2,-59.8 -2.0,-60.8" fill="none" stroke="{ln}" stroke-width="0.55"/>'
        # Wide-brimmed brown fedora
        f'<path d="M-9.2,-65.8 Q0,-67.6 9.6,-65.4 L8.6,-64.4 Q0,-66.2 -8.6,-64.6Z" fill="{c["doc04_hat"]}" stroke="{ln}" stroke-width="0.55"/>'
        f'<path d="M-5.0,-66.2 L-4.0,-72.2 C-1.6,-73.2 2.0,-73.2 4.4,-72.0 L5.4,-66.0Z" fill="{c["doc04_hat"]}" stroke="{ln}" stroke-width="0.55"/>'
        f'<line x1="-4.6" y1="-67.4" x2="5.0" y2="-67.4" stroke="{c["doc04_hat_hi"]}" stroke-width="1.2"/>',
    )

    # Iconic long multicoloured striped scarf hanging down front & back
    scarf_stripes = (
        f'<rect x="-4.4" y="-56.5" width="9.2" height="3.2" rx="1.2" fill="{c["doc04_sc_burg"]}" stroke="{ln}" stroke-width="0.45"/>'
        f'<rect x="-4.0" y="-53.4" width="3.8" height="4.8" fill="{c["doc04_sc_must"]}"/>'
        f'<rect x="-4.0" y="-48.6" width="3.8" height="4.8" fill="{c["doc04_sc_olive"]}"/>'
        f'<rect x="-4.0" y="-43.8" width="3.8" height="4.8" fill="{c["doc04_sc_burg"]}"/>'
        f'<rect x="-4.0" y="-39.0" width="3.8" height="4.8" fill="{c["doc04_sc_camel"]}"/>'
        f'<rect x="-4.0" y="-34.2" width="3.8" height="4.8" fill="{c["doc04_sc_must"]}"/>'
        f'<rect x="-4.0" y="-29.4" width="3.8" height="4.8" fill="{c["doc04_sc_olive"]}"/>'
        f'<rect x="-4.0" y="-24.6" width="3.8" height="4.6" fill="{c["doc04_sc_burg"]}"/>'
        f'<rect x="-4.0" y="-53.4" width="3.8" height="33.4" fill="none" stroke="{ln}" stroke-width="0.45"/>'
    )

    torso = rig.joint(
        uid,
        "torso",
        delay,
        (0.0, -36.0),
        f'<path d="M-5.2,-55.8 C-2.4,-57.2 2.8,-57.2 5.4,-55.6 L6.8,-22.0 L-5.4,-22.0Z" fill="{c["doc04_coat"]}" stroke="{ln}" stroke-width="0.6" stroke-linejoin="round"/>'
        f'<line x1="3.4" y1="-54.6" x2="4.4" y2="-23.5" stroke="{c["doc04_coat_hi"]}" stroke-width="0.85" opacity="0.65"/>'
        f"{scarf_stripes}{head}",
    )

    # Tossed colourful jelly baby (animated arc in body coordinates)
    jb = rig.joint(
        uid,
        "jb",
        delay,
        (0.0, 0.0),
        f'<ellipse cx="0" cy="0" rx="1.25" ry="1.8" fill="{c["doc04_jb"]}" stroke="{ln}" stroke-width="0.35"/>',
    )

    body = rig.joint(
        uid,
        "body",
        delay,
        (0.0, -36.0),
        f'{_leg(c, uid, delay, "B", 0.9, True)}{_arm(c, uid, delay, "B", 1.8, True)}{torso}{_leg(c, uid, delay, "F", -0.8, False)}{_arm(c, uid, delay, "F", -0.4, False)}{jb}',
    )
    svg = f"<g>{rig.shadow(rx=11.0, ry=2.1, opacity=0.22)}{body}</g>"
    css = rig.actor_css(uid, walk_intervals, action_seq, POSES, total_s, step=0.4, preset=GAIT, delay=delay, phase=phase)
    return svg, css

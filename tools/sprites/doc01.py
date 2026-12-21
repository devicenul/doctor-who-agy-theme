"""First Doctor (William Hartnell) sprite for the Doctor Who theme.

Local units, origin (0, 0) = feet bottom-centre, facing -x, height 69 units.
Silver swept hair, Edwardian frock coat, white cravat, check trousers, wooden cane.
Action (4.4..9.8s): clutches lapels proudly and taps his cane twice on the ground.
"""

from __future__ import annotations

from typing import Any

try:
    from tools import rig
except ImportError:
    import rig  # type: ignore[no-redef]

HEIGHT = 69.0
GAIT = "natural"

COLORS: dict[str, dict[str, str]] = {
    "dark": {
        "doc01_hair": "#dde3ed",
        "doc01_hair_hi": "#ffffff",
        "doc01_skin": "#ebc0a4",
        "doc01_skin_sh": "#c79779",
        "doc01_coat": "#2c3140",
        "doc01_coat_hi": "#4b536b",
        "doc01_coat_sh": "#1a1d26",
        "doc01_vest": "#9aa4b5",
        "doc01_cravat": "#f5f7fc",
        "doc01_trouser": "#768091",
        "doc01_trouser_sh": "#535b69",
        "doc01_cane": "#8f5932",
        "doc01_brass": "#ebc352",
        "doc01_line": "#141721",
    },
    "light": {
        "doc01_hair": "#c2cad6",
        "doc01_hair_hi": "#e6ebf2",
        "doc01_skin": "#deac8c",
        "doc01_skin_sh": "#b88262",
        "doc01_coat": "#222633",
        "doc01_coat_hi": "#3f465c",
        "doc01_coat_sh": "#14171f",
        "doc01_vest": "#7a8494",
        "doc01_cravat": "#e8ecf2",
        "doc01_trouser": "#596270",
        "doc01_trouser_sh": "#3c434f",
        "doc01_cane": "#6e401f",
        "doc01_brass": "#b58819",
        "doc01_line": "#11131c",
    },
}

POSES: dict[str, dict[str, Any]] = {
    "idle": {
        "torso": -3.0,
        "head": 2.0,
        "shF": 14.0,
        "elF": 16.0,
        "shB": 0.0,
        "elB": 8.0,
        "cane": -18.0,
    },
    "lapel": {
        "torso": 3.0,
        "head": -2.0,
        "shF": 24.0,
        "elF": 26.0,
        "shB": 42.0,
        "elB": 68.0,
        "cane": -32.0,
    },
    "tap_up": {
        "torso": 2.0,
        "head": -3.0,
        "shF": 44.0,
        "elF": 44.0,
        "shB": 44.0,
        "elB": 72.0,
        "cane": -56.0,
    },
    "tap_dn": {
        "torso": 3.0,
        "head": 1.0,
        "shF": 22.0,
        "elF": 22.0,
        "shB": 44.0,
        "elB": 72.0,
        "cane": -26.0,
    },
}

ACTION_SEQ: list[tuple[float, str]] = [
    (0.0, "idle"),
    (4.3, "idle"),
    (4.7, "lapel"),
    (5.2, "tap_up"),
    (5.6, "tap_dn"),
    (6.2, "tap_up"),
    (6.6, "tap_dn"),
    (7.3, "lapel"),
    (9.4, "lapel"),
    (9.9, "idle"),
]


def _leg(c: dict[str, str], uid: str, delay: Any, side: str, x: float, back: bool) -> str:
    tr = c["doc01_trouser_sh"] if back else c["doc01_trouser"]
    ln = c["doc01_line"]
    ft = rig.joint(
        uid,
        f"ankle{side}",
        delay,
        (x, -3.6),
        f'<path d="M{rig.fmt(x+2.4)},-3.6 H{rig.fmt(x-1.5)} L{rig.fmt(x-5.3)},-1.3 L{rig.fmt(x-5.1)},0 H{rig.fmt(x+2.5)}Z" fill="{ln}"/>',
    )
    sh = rig.joint(
        uid,
        f"knee{side}",
        delay,
        (x, -18.5),
        f'<path d="M{rig.fmt(x-2.4)},-18.8 H{rig.fmt(x+2.4)} L{rig.fmt(x+2.1)},-3.2 H{rig.fmt(x-2.2)}Z" fill="{tr}" stroke="{ln}" stroke-width="0.55"/>'
        f'<line x1="{rig.fmt(x)}" y1="-18.2" x2="{rig.fmt(x)}" y2="-3.6" stroke="{ln}" stroke-width="0.45" stroke-dasharray="1.6 1.6" opacity="0.55"/>{ft}',
    )
    return rig.joint(
        uid,
        f"hip{side}",
        delay,
        (x, -34.0),
        f'<path d="M{rig.fmt(x-3.0)},-34.4 H{rig.fmt(x+3.1)} L{rig.fmt(x+2.5)},-18.2 H{rig.fmt(x-2.5)}Z" fill="{tr}" stroke="{ln}" stroke-width="0.55"/>{sh}',
    )


def _arm(c: dict[str, str], uid: str, delay: Any, side: str, x: float, back: bool) -> str:
    ct = c["doc01_coat_sh"] if back else c["doc01_coat"]
    hi = c["doc01_coat"] if back else c["doc01_coat_hi"]
    sk = c["doc01_skin_sh"] if back else c["doc01_skin"]
    ln = c["doc01_line"]

    cane = ""
    if not back:
        cane = rig.joint(
            uid,
            "cane",
            delay,
            (x - 0.5, -32.2),
            f'<line x1="{rig.fmt(x-0.5)}" y1="-32.2" x2="{rig.fmt(x-3.0)}" y2="0.2" stroke="{c["doc01_cane"]}" stroke-width="1.35" stroke-linecap="round"/>'
            f'<circle cx="{rig.fmt(x-0.5)}" cy="-32.6" r="1.45" fill="{c["doc01_brass"]}" stroke="{ln}" stroke-width="0.4"/>',
        )
    el = rig.joint(
        uid,
        f"el{side}",
        delay,
        (x, -42.0),
        f'<path d="M{rig.fmt(x-1.6)},-42.2 H{rig.fmt(x+1.6)} L{rig.fmt(x+1.3)},-34.0 H{rig.fmt(x-1.4)}Z" fill="{ct}" stroke="{ln}" stroke-width="0.55"/>'
        f'{cane}<ellipse cx="{rig.fmt(x-0.3)}" cy="-32.5" rx="1.5" ry="1.7" fill="{sk}" stroke="{ln}" stroke-width="0.45"/>',
    )
    return rig.joint(
        uid,
        f"sh{side}",
        delay,
        (x, -52.5),
        f'<path d="M{rig.fmt(x-2.0)},-52.5 Q{rig.fmt(x)},-54.2 {rig.fmt(x+2.0)},-52.5 L{rig.fmt(x+1.7)},-41.7 H{rig.fmt(x-1.7)}Z" fill="{ct}" stroke="{ln}" stroke-width="0.55"/>'
        f'<line x1="{rig.fmt(x-1.0)}" y1="-51.5" x2="{rig.fmt(x-1.0)}" y2="-42.4" stroke="{hi}" stroke-width="0.65" opacity="0.7"/>{el}',
    )


def draw(c: dict[str, str], uid: str, delay: Any = 0, **kwargs: Any) -> tuple[str, str]:
    """Render First Doctor with lapel-clutch and double cane tap."""
    walk_intervals = kwargs.get("walk_intervals")
    if walk_intervals is None:
        walk_intervals = [(2.1, 4.3), (10.1, 12.2)]
    action_seq = kwargs.get("action_seq") or ACTION_SEQ
    total_s = float(kwargs.get("total_s", 17.0))
    phase = float(kwargs.get("phase", 0.0))

    ln = c["doc01_line"]
    head = rig.joint(
        uid,
        "head",
        delay,
        (0.0, -56.0),
        f'<rect x="-1.5" y="-57.4" width="3.2" height="3.0" rx="0.8" fill="{c["doc01_skin_sh"]}" stroke="{ln}" stroke-width="0.45"/>'
        f'<path d="M-4.4,-63.0 L-5.5,-60.2 L-4.5,-59.6 L-4.4,-57.2 C-3.2,-56.0 0.8,-56.0 2.3,-57.4 C3.4,-58.8 3.0,-63.4 0.6,-64.8 C-1.8,-65.6 -4.2,-64.4 -4.4,-63.0Z" fill="{c["doc01_skin"]}" stroke="{ln}" stroke-width="0.55"/>'
        f'<circle cx="-3.0" cy="-61.6" r="0.65" fill="{ln}"/><line x1="-4.2" y1="-58.6" x2="-2.5" y2="-58.6" stroke="{ln}" stroke-width="0.45"/>'
        # Swept silver Edwardian hair
        f'<path d="M-4.4,-63.2 C-4.8,-66.8 -1.2,-69.2 2.8,-68.4 C6.4,-67.6 7.4,-62.6 6.2,-56.2 C4.6,-55.4 2.4,-55.8 1.6,-57.4 C2.8,-59.8 2.2,-62.8 0.2,-63.8 C-1.6,-64.4 -3.2,-63.8 -4.4,-63.2Z" fill="{c["doc01_hair"]}" stroke="{ln}" stroke-width="0.6"/>'
        f'<path d="M-2.2,-66.8 C0.4,-68.0 3.6,-67.2 5.2,-64.4" fill="none" stroke="{c["doc01_hair_hi"]}" stroke-width="1.0" stroke-linecap="round"/>',
    )
    torso = rig.joint(
        uid,
        "torso",
        delay,
        (0.0, -34.0),
        # Edwardian frock coat with tails
        f'<path d="M-4.9,-53.2 C-2.2,-54.6 2.6,-54.6 5.0,-53.0 L6.2,-24.5 L0.8,-24.5 L-1.2,-33.5 L-5.1,-33.5Z" fill="{c["doc01_coat"]}" stroke="{ln}" stroke-width="0.6" stroke-linejoin="round"/>'
        f'<line x1="-3.6" y1="-52.2" x2="-3.8" y2="-35.0" stroke="{c["doc01_coat_hi"]}" stroke-width="0.75" opacity="0.7"/>'
        # Silver waistcoat & white cravat
        f'<polygon points="-4.6,-53.2 -0.6,-53.2 -2.4,-36.0 -4.8,-36.0" fill="{c["doc01_vest"]}"/>'
        f'<polygon points="-4.2,-54.0 -1.0,-54.0 -2.6,-47.5 -4.4,-48.2" fill="{c["doc01_cravat"]}" stroke="{ln}" stroke-width="0.35"/>'
        f'<path d="M-0.6,-53.4 L1.4,-52.6 L-2.4,-42.5 L-3.4,-43.5Z" fill="{c["doc01_coat_hi"]}"/>{head}',
    )
    body = rig.joint(
        uid,
        "body",
        delay,
        (0.0, -34.0),
        f'{_leg(c, uid, delay, "B", 0.8, True)}{_arm(c, uid, delay, "B", 1.7, True)}{torso}{_leg(c, uid, delay, "F", -0.8, False)}{_arm(c, uid, delay, "F", -0.3, False)}',
    )
    svg = f"<g>{rig.shadow(rx=10.5, ry=2.0, opacity=0.22)}{body}</g>"
    css = rig.actor_css(uid, walk_intervals, action_seq, POSES, total_s, step=0.4, preset=GAIT, delay=delay, phase=phase)
    return svg, css

"""Thirteenth Doctor (Jodie Whittaker) sprite module — crouches & tinkers with sonic sparks.

Local units, origin (0, 0) = feet bottom-centre, facing -x.
HEIGHT = 69.0 (~38 px tall at SPRITE = 0.55).
"""

from __future__ import annotations

from typing import Any

from .. import rig

HEIGHT = 69.0
GAIT = "natural"

COLORS: dict[str, dict[str, str]] = {
    "dark": {
        "doc13_skin": "#edd0b4",
        "doc13_skin_sh": "#c49f80",
        "doc13_hair": "#e3c56d",
        "doc13_hair_hi": "#f7e49e",
        "doc13_hair_dk": "#a68635",
        "doc13_eye": "#1c2433",
        "doc13_coat": "#9ab3d6",
        "doc13_coat_hi": "#c2d6f0",
        "doc13_coat_dk": "#627ca3",
        "doc13_lining": "#f2ca44",
        "doc13_top": "#21304d",
        "doc13_brace": "#f2c138",
        "doc13_trouser": "#3d465c",
        "doc13_boot": "#5c3d28",
        "doc13_sonic": "#cfd8e6",
        "doc13_spark": "#ff9e36",
        "doc13_spark_hi": "#fff0a6",
        "doc13_edge": "#191f2b",
    },
    "light": {
        "doc13_skin": "#e3c09f",
        "doc13_skin_sh": "#ba9270",
        "doc13_hair": "#cfb053",
        "doc13_hair_hi": "#ebd17c",
        "doc13_hair_dk": "#8f7126",
        "doc13_eye": "#171d29",
        "doc13_coat": "#7c98bf",
        "doc13_coat_hi": "#a7bfe0",
        "doc13_coat_dk": "#4f688c",
        "doc13_lining": "#d9a918",
        "doc13_top": "#1a2842",
        "doc13_brace": "#d6a018",
        "doc13_trouser": "#2f374a",
        "doc13_boot": "#4a301e",
        "doc13_sonic": "#9aa6b8",
        "doc13_spark": "#e66e00",
        "doc13_spark_hi": "#ffe173",
        "doc13_edge": "#141924",
    },
}

POSES: dict[str, dict[str, float | dict[str, float]]] = {
    "idle": {
        "body": {"ty": 0.0},
        "torso": {"r": 0.0},
        "head": {"r": 0.0},
        "hipF": {"r": 0.0}, "kneeF": {"r": 0.0}, "ankleF": {"r": 0.0},
        "hipB": {"r": 0.0}, "kneeB": {"r": 0.0}, "ankleB": {"r": 0.0},
        "shF": {"r": 0.0}, "elF": {"r": 10.0},
        "shB": {"r": 0.0}, "elB": {"r": 8.0},
        "sparks": {"o": 0.0, "sx": 0.6, "sy": 0.6},
    },
    "crouch": {
        "body": {"ty": 8.6},
        "torso": {"r": -18.0},
        "head": {"r": 10.0},
        "hipF": {"r": 54.0}, "kneeF": {"r": -92.0}, "ankleF": {"r": 38.0},
        "hipB": {"r": 46.0}, "kneeB": {"r": -88.0}, "ankleB": {"r": 42.0},
        "shF": {"r": 62.0}, "elF": {"r": 26.0},
        "shB": {"r": 46.0}, "elB": {"r": 22.0},
        "sparks": {"o": 0.95, "sx": 1.0, "sy": 1.0},
    },
    "tinker": {
        "body": {"ty": 8.6},
        "torso": {"r": -21.0},
        "head": {"r": 13.0},
        "hipF": {"r": 54.0}, "kneeF": {"r": -92.0}, "ankleF": {"r": 38.0},
        "hipB": {"r": 46.0}, "kneeB": {"r": -88.0}, "ankleB": {"r": 42.0},
        "shF": {"r": 68.0}, "elF": {"r": 34.0},
        "shB": {"r": 50.0}, "elB": {"r": 26.0},
        "sparks": {"o": 1.0, "sx": 1.35, "sy": 1.35},
    },
}

ACTION_SEQ: list[tuple[float, str]] = [
    (0.0, "idle"),
    (4.3, "idle"),
    (5.0, "crouch"),
    (5.6, "tinker"),
    (6.2, "crouch"),
    (6.8, "tinker"),
    (7.4, "crouch"),
    (8.1, "tinker"),
    (8.8, "crouch"),
    (9.7, "idle"),
]


def _leg(c: dict[str, str], uid: str, delay: Any, hp: str, kp: str, ap: str, hx: float, back: bool) -> str:
    f = rig.fmt
    tr = c["doc13_coat_dk"] if back else c["doc13_trouser"]
    bt = c["doc13_edge"] if back else c["doc13_boot"]
    e = c["doc13_edge"]
    ankle = rig.joint(
        uid, ap, delay, (hx, -3.5),
        f'<path d="M{f(hx - 2.3)}-4.4H{f(hx + 2.3)}L{f(hx + 2.4)} 0H{f(hx - 4.9)}C{f(hx - 5.0)}-2 {f(hx - 3.8)}-3.4 {f(hx - 2.3)}-4.4Z" fill="{bt}" stroke="{e}" stroke-width="0.45"/>',
    )
    knee = rig.joint(
        uid, kp, delay, (hx, -15.5),
        f'<path d="M{f(hx - 2.8)}-16.2H{f(hx + 2.8)}L{f(hx + 2.4)}-4.4H{f(hx - 2.4)}Z" fill="{tr}" stroke="{e}" stroke-width="0.45"/>' + ankle,
    )
    return rig.joint(
        uid, hp, delay, (hx, -31.5),
        f'<path d="M{f(hx - 3.2)}-32.5H{f(hx + 3.2)}L{f(hx + 2.8)}-15.2H{f(hx - 2.8)}Z" fill="{tr}" stroke="{e}" stroke-width="0.45"/>' + knee,
    )


def _arm(c: dict[str, str], uid: str, delay: Any, sp: str, ep: str, sx: float, back: bool, with_sonic: bool = False) -> str:
    f = rig.fmt
    ct = c["doc13_coat_dk"] if back else c["doc13_coat"]
    hi = c["doc13_coat"] if back else c["doc13_coat_hi"]
    sk = c["doc13_skin_sh"] if back else c["doc13_skin"]
    e = c["doc13_edge"]
    sonic = ""
    if with_sonic:
        sparks = rig.joint(
            uid, "sparks", delay, (sx, -24.0),
            f'<circle cx="{f(sx)}" cy="-24" r="3.6" fill="{c["doc13_spark"]}" opacity="0.5"/>'
            f'<path d="M{f(sx)}-24L{f(sx - 3.8)}-26M{f(sx)}-24L{f(sx - 3.2)}-21.4M{f(sx)}-24L{f(sx + 1.8)}-20.6M{f(sx)}-24L{f(sx + 2.6)}-26.2" '
            f'stroke="{c["doc13_spark_hi"]}" stroke-width="1.0" stroke-linecap="round"/>'
            f'<circle cx="{f(sx)}" cy="-24" r="1.4" fill="{c["doc13_spark_hi"]}"/>',
        )
        sonic = (
            f'<rect x="{f(sx - 0.85)}" y="-30.4" width="1.7" height="6.8" rx="0.6" fill="{c["doc13_sonic"]}" stroke="{e}" stroke-width="0.35"/>'
            f'<circle cx="{f(sx)}" cy="-24.0" r="1.05" fill="{c["doc13_spark"]}"/>'
            + sparks
        )
    elbow = rig.joint(
        uid, ep, delay, (sx, -40.5),
        f'<path d="M{f(sx - 2.1)}-41H{f(sx + 2.1)}L{f(sx + 1.9)}-31H{f(sx - 2.0)}Z" fill="{ct}" stroke="{e}" stroke-width="0.45"/>'
        f'<line x1="{f(sx - 1.2)}" y1="-40.2" x2="{f(sx - 1.1)}" y2="-31.6" stroke="{hi}" stroke-width="0.7"/>'
        + sonic
        + f'<circle cx="{f(sx)}" cy="-29.6" r="1.85" fill="{sk}" stroke="{c["doc13_skin_sh"]}" stroke-width="0.38"/>',
    )
    return rig.joint(
        uid, sp, delay, (sx, -51.5),
        f'<circle cx="{f(sx)}" cy="-51" r="2.8" fill="{ct}" stroke="{e}" stroke-width="0.45"/>'
        f'<path d="M{f(sx - 2.3)}-51H{f(sx + 2.3)}L{f(sx + 2.0)}-40H{f(sx - 2.1)}Z" fill="{ct}" stroke="{e}" stroke-width="0.45"/>'
        f'<line x1="{f(sx - 1.4)}" y1="-50.2" x2="{f(sx - 1.3)}" y2="-41" stroke="{hi}" stroke-width="0.7"/>' + elbow,
    )


def draw(c: dict[str, str], uid: str, delay: Any = 0, **kwargs: Any) -> tuple[str, str]:
    """Render the Thirteenth Doctor (Whittaker) in lilac-blue coat, rainbow top & yellow braces."""
    walk_intervals = kwargs.get("walk_intervals")
    action_seq = kwargs.get("action_seq") or ACTION_SEQ
    total_s = float(kwargs.get("total_s", 17.0) or 17.0)
    phase = float(kwargs.get("phase", 0.0) or 0.0)

    e = c["doc13_edge"]
    head = rig.joint(
        uid, "head", delay, (0.0, -56.2),
        f'<rect x="-2.1" y="-58" width="3.9" height="4.4" fill="{c["doc13_skin_sh"]}"/>'
        f'<path d="M-4.2-64.4C-4.5-61.2 -4.1-57.4 -2.6-56.4C-0.8-55.6 2.1-56.2 3.0-58.6L3.2-64.2Z" fill="{c["doc13_skin"]}" stroke="{c["doc13_skin_sh"]}" stroke-width="0.4"/>'
        f'<circle cx="-2.8" cy="-61.4" r="0.6" fill="{c["doc13_eye"]}"/>'
        f'<path d="M-3.7-58.4C-2.9-57.9 -2.0-57.9 -1.5-58.5" stroke="{c["doc13_skin_sh"]}" stroke-width="0.5" fill="none" stroke-linecap="round"/>'
        # Blonde bob hair!
        f'<path d="M-4.6-64.2C-4.8-67.4 -2.2-69 1.0-68.8C4.0-68.6 5.2-65.6 4.8-61.2C4.6-58.4 3.8-56.4 2.4-55.8C1.8-58.2 1.6-61.2 1.2-63.4L-2.0-63.8Z" '
        f'fill="{c["doc13_hair"]}" stroke="{c["doc13_hair_dk"]}" stroke-width="0.4"/>'
        f'<path d="M-3.4-66.8C-1.4-67.8 1.2-67.8 2.8-66.4" stroke="{c["doc13_hair_hi"]}" stroke-width="1.0" fill="none" stroke-linecap="round"/>',
    )
    torso = rig.joint(
        uid, "torso", delay, (0.0, -32.0),
        # Lilac-blue long hooded coat with bright yellow inner lining edge
        f'<path d="M-5.6-54.4L5.6-54.4L7.2-19.5L1.8-19.2L-1.4-30.5L-5.2-21.5Z" fill="{c["doc13_coat"]}" stroke="{e}" stroke-width="0.55" stroke-linejoin="round"/>'
        f'<path d="M-1.8-54.0H-0.4L-0.8-20.5H-2.0Z" fill="{c["doc13_lining"]}"/>'
        f'<path d="M2.8-54.0H5.2L6.6-20.0H3.4Z" fill="{c["doc13_coat_dk"]}" opacity="0.55"/>'
        # Navy top with iconic rainbow chest stripe!
        f'<path d="M-5.3-54.0H-1.8V-32.0H-5.3Z" fill="{c["doc13_top"]}"/>'
        f'<rect x="-5.3" y="-48.2" width="3.5" height="0.9" fill="#e64545"/>'
        f'<rect x="-5.3" y="-47.3" width="3.5" height="0.9" fill="#f7b731"/>'
        f'<rect x="-5.3" y="-46.4" width="3.5" height="0.9" fill="#4ecdc4"/>'
        # Bright yellow braces/suspenders
        f'<line x1="-4.4" y1="-53.6" x2="-4.4" y2="-32.0" stroke="{c["doc13_brace"]}" stroke-width="0.75"/>'
        f'<line x1="-2.6" y1="-53.6" x2="-2.6" y2="-32.0" stroke="{c["doc13_brace"]}" stroke-width="0.75"/>'
        + head,
    )
    body = rig.joint(
        uid, "body", delay, (0.0, 0.0),
        _leg(c, uid, delay, "hipB", "kneeB", "ankleB", 0.9, True)
        + _arm(c, uid, delay, "shB", "elB", 1.2, True)
        + torso
        + _leg(c, uid, delay, "hipF", "kneeF", "ankleF", -0.8, False)
        + _arm(c, uid, delay, "shF", "elF", -0.6, False, True),
    )
    svg = rig.shadow(rx=11.5, ry=2.3, opacity=0.23, cx=-0.4) + body
    css = rig.actor_css(uid, walk_intervals, action_seq, POSES, total_s, step=0.4, preset=GAIT, delay=delay, phase=phase)
    return svg, css

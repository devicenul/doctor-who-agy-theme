"""Ninth Doctor (Christopher Eccleston) sprite module — proudly holds up a banana.

Local units, origin (0, 0) = feet bottom-centre, facing -x.
HEIGHT = 72.0 (~39.5 px tall at SPRITE = 0.55).
"""

from __future__ import annotations

from typing import Any

from .. import rig

HEIGHT = 72.0
GAIT = "natural"

COLORS: dict[str, dict[str, str]] = {
    "dark": {
        "doc09_skin": "#e8bf9c",
        "doc09_skin_sh": "#bf9471",
        "doc09_hair": "#473c36",
        "doc09_hair_hi": "#6e5f56",
        "doc09_eye": "#171c26",
        "doc09_jacket": "#2c3240",
        "doc09_jacket_hi": "#4d566b",
        "doc09_jacket_dk": "#181c24",
        "doc09_jumper": "#8a2936",
        "doc09_jumper_hi": "#b33b4b",
        "doc09_trouser": "#272b36",
        "doc09_boot": "#1b1d24",
        "doc09_banana": "#f5d742",
        "doc09_banana_hi": "#fff199",
        "doc09_banana_dk": "#8a6d0e",
        "doc09_edge": "#10131a",
    },
    "light": {
        "doc09_skin": "#dbb08c",
        "doc09_skin_sh": "#b3845e",
        "doc09_hair": "#3d332d",
        "doc09_hair_hi": "#63554d",
        "doc09_eye": "#141821",
        "doc09_jacket": "#232833",
        "doc09_jacket_hi": "#434c5e",
        "doc09_jacket_dk": "#12151c",
        "doc09_jumper": "#781f2b",
        "doc09_jumper_hi": "#9e303f",
        "doc09_trouser": "#20242e",
        "doc09_boot": "#15171d",
        "doc09_banana": "#e3bd17",
        "doc09_banana_hi": "#fce97d",
        "doc09_banana_dk": "#735905",
        "doc09_edge": "#0d1017",
    },
}

POSES: dict[str, dict[str, float | dict[str, float]]] = {
    "idle": {
        "torso": {"r": 0.0},
        "head": {"r": 0.0},
        "shF": {"r": 0.0},
        "elF": {"r": 10.0},
        "banana": {"o": 0.0, "r": 0.0},
    },
    "hold_up": {
        "torso": {"r": -3.0},
        "head": {"r": -4.0},
        "shF": {"r": 96.0},
        "elF": {"r": 36.0},
        "banana": {"o": 1.0, "r": -46.0},
    },
    "admire": {
        "torso": {"r": -1.5},
        "head": {"r": 4.0},
        "shF": {"r": 104.0},
        "elF": {"r": 44.0},
        "banana": {"o": 1.0, "r": -54.0},
    },
}

ACTION_SEQ: list[tuple[float, str]] = [
    (0.0, "idle"),
    (4.3, "idle"),
    (4.9, "hold_up"),
    (6.2, "admire"),
    (7.6, "hold_up"),
    (8.9, "admire"),
    (9.7, "idle"),
]


def _leg(c: dict[str, str], uid: str, delay: Any, hp: str, kp: str, ap: str, hx: float, back: bool) -> str:
    f = rig.fmt
    tr = c["doc09_jacket_dk"] if back else c["doc09_trouser"]
    bt = c["doc09_edge"] if back else c["doc09_boot"]
    e = c["doc09_edge"]
    ankle = rig.joint(
        uid, ap, delay, (hx, -3.5),
        f'<path d="M{f(hx - 2.6)}-4.4H{f(hx + 2.6)}L{f(hx + 2.7)} 0H{f(hx - 5.4)}C{f(hx - 5.5)}-2 {f(hx - 4.2)}-3.4 {f(hx - 2.6)}-4.4Z" fill="{bt}" stroke="{e}" stroke-width="0.45"/>'
        f'<line x1="{f(hx - 4.8)}" y1="-0.8" x2="{f(hx + 2.5)}" y2="-0.8" stroke="{c["doc09_jacket_hi"]}" stroke-width="0.4" opacity="0.65"/>',
    )
    knee = rig.joint(
        uid, kp, delay, (hx, -16.5),
        f'<path d="M{f(hx - 3.2)}-17.2H{f(hx + 3.1)}L{f(hx + 2.8)}-3.8H{f(hx - 2.8)}Z" fill="{tr}" stroke="{e}" stroke-width="0.45"/>' + ankle,
    )
    return rig.joint(
        uid, hp, delay, (hx, -33.0),
        f'<path d="M{f(hx - 3.6)}-34H{f(hx + 3.5)}L{f(hx + 3.2)}-16H{f(hx - 3.2)}Z" fill="{tr}" stroke="{e}" stroke-width="0.45"/>' + knee,
    )


def _arm(c: dict[str, str], uid: str, delay: Any, sp: str, ep: str, sx: float, back: bool, with_banana: bool = False) -> str:
    f = rig.fmt
    jk = c["doc09_jacket_dk"] if back else c["doc09_jacket"]
    hi = c["doc09_jacket"] if back else c["doc09_jacket_hi"]
    sk = c["doc09_skin_sh"] if back else c["doc09_skin"]
    e = c["doc09_edge"]
    ban = ""
    if with_banana:
        ban = rig.joint(
            uid, "banana", delay, (sx, -30.5),
            f'<path d="M{f(sx - 1.2)}-29.5C{f(sx - 5.2)}-32 {f(sx - 6.6)}-37.4 {f(sx - 4.8)}-41.6C{f(sx - 4.2)}-40.4 {f(sx - 3.4)}-36 {f(sx + 0.2)}-31.2Z" '
            f'fill="{c["doc09_banana"]}" stroke="{c["doc09_banana_dk"]}" stroke-width="0.5"/>'
            f'<path d="M{f(sx - 1.8)}-30.6C{f(sx - 4.4)}-33.2 {f(sx - 5.4)}-36.8 {f(sx - 4.6)}-40.2" '
            f'stroke="{c["doc09_banana_hi"]}" stroke-width="0.7" fill="none" stroke-linecap="round"/>'
            f'<rect x="{f(sx - 5.3)}" y="-42.3" width="1.1" height="1.2" rx="0.3" fill="{c["doc09_banana_dk"]}"/>',
        )
    elbow = rig.joint(
        uid, ep, delay, (sx, -42.5),
        f'<path d="M{f(sx - 2.4)}-43H{f(sx + 2.3)}L{f(sx + 2.0)}-32H{f(sx - 2.1)}Z" fill="{jk}" stroke="{e}" stroke-width="0.45"/>'
        f'<line x1="{f(sx - 1.4)}" y1="-42" x2="{f(sx - 1.3)}" y2="-32.6" stroke="{hi}" stroke-width="0.75" opacity="0.75"/>'
        + ban
        + f'<circle cx="{f(sx)}" cy="-30.4" r="2.0" fill="{sk}" stroke="{c["doc09_skin_sh"]}" stroke-width="0.4"/>',
    )
    return rig.joint(
        uid, sp, delay, (sx, -53.8),
        f'<circle cx="{f(sx)}" cy="-53.4" r="3.2" fill="{jk}" stroke="{e}" stroke-width="0.45"/>'
        f'<path d="M{f(sx - 2.7)}-53.2H{f(sx + 2.6)}L{f(sx + 2.3)}-42H{f(sx - 2.4)}Z" fill="{jk}" stroke="{e}" stroke-width="0.45"/>'
        f'<line x1="{f(sx - 1.6)}" y1="-52.5" x2="{f(sx - 1.5)}" y2="-43" stroke="{hi}" stroke-width="0.8" opacity="0.7"/>' + elbow,
    )


def draw(c: dict[str, str], uid: str, delay: Any = 0, **kwargs: Any) -> tuple[str, str]:
    """Render the Ninth Doctor (Eccleston) in black leather jacket holding a yellow banana."""
    walk_intervals = kwargs.get("walk_intervals")
    action_seq = kwargs.get("action_seq") or ACTION_SEQ
    total_s = float(kwargs.get("total_s", 17.0) or 17.0)
    phase = float(kwargs.get("phase", 0.0) or 0.0)

    e = c["doc09_edge"]
    head = rig.joint(
        uid, "head", delay, (0.0, -58.5),
        f'<rect x="-2.4" y="-60.5" width="4.4" height="4.8" fill="{c["doc09_skin_sh"]}"/>'
        f'<path d="M-4.5-67.4C-4.8-63.8 -4.4-59.6 -2.6-58.6C-0.8-57.6 2.4-58.4 3.4-61.2L3.6-67.4Z" fill="{c["doc09_skin"]}" stroke="{c["doc09_skin_sh"]}" stroke-width="0.45"/>'
        f'<path d="M-4.5-63.6L-5.5-62.4L-4.3-62" fill="{c["doc09_skin"]}" stroke="{c["doc09_skin_sh"]}" stroke-width="0.4"/>'
        # Classic prominent ear
        f'<ellipse cx="1.9" cy="-62.8" rx="1.15" ry="1.6" fill="{c["doc09_skin"]}" stroke="{c["doc09_skin_sh"]}" stroke-width="0.4"/>'
        f'<circle cx="-3.0" cy="-64" r="0.6" fill="{c["doc09_eye"]}"/>'
        # Fantastic grin!
        f'<path d="M-4.1-60.8C-3.2-60.1 -1.9-60.1 -1.3-60.8" stroke="#ffffff" stroke-width="0.7" fill="none" stroke-linecap="round"/>'
        # Short military buzz cut
        f'<path d="M-4.6-66.6C-4.6-70.4 -1.6-72 1.4-71.4C3.8-70.8 4.6-68.6 4.4-65.4L2.6-64.4L1.4-66.8L-2.6-66.6Z" fill="{c["doc09_hair"]}" stroke="{e}" stroke-width="0.4"/>'
        f'<path d="M-3.4-69.8C-1.4-70.8 1-70.8 2.6-69.8" stroke="{c["doc09_hair_hi"]}" stroke-width="0.8" fill="none" opacity="0.75"/>',
    )
    torso = rig.joint(
        uid, "torso", delay, (0.0, -34.0),
        # Classic cropped black leather U-boat jacket over maroon jumper
        f'<path d="M-6.4-56.8L6.0-56.8L6.4-33.5H-6.2Z" fill="{c["doc09_jacket"]}" stroke="{e}" stroke-width="0.55" stroke-linejoin="round"/>'
        # Maroon V-neck jumper down front
        f'<path d="M-5.5-56.6H-1.8L-2.2-34.5H-5.5Z" fill="{c["doc09_jumper"]}"/>'
        f'<path d="M-4.8-56H-2.6L-2.8-35.2H-4.8Z" fill="{c["doc09_jumper_hi"]}" opacity="0.55"/>'
        # Leather lapel highlight & back shadow
        f'<path d="M-2.2-56.4L0.4-56.4L0.2-34.2H-2Z" fill="{c["doc09_jacket_hi"]}" opacity="0.72"/>'
        f'<path d="M3-56.4L5.6-56.4L5.9-34.2H3.2Z" fill="{c["doc09_jacket_dk"]}" opacity="0.6"/>'
        # Leather jacket collar
        f'<path d="M-6.2-57.6L5.8-57.6L6.4-55.6H-6.4Z" fill="{c["doc09_jacket_hi"]}" stroke="{e}" stroke-width="0.45"/>'
        + head,
    )
    body = rig.joint(
        uid, "body", delay, (0.0, 0.0),
        _leg(c, uid, delay, "hipB", "kneeB", "ankleB", 1.0, True)
        + _arm(c, uid, delay, "shB", "elB", 1.5, True)
        + torso
        + _leg(c, uid, delay, "hipF", "kneeF", "ankleF", -0.8, False)
        + _arm(c, uid, delay, "shF", "elF", -0.6, False, True),
    )
    svg = rig.shadow(rx=12.5, ry=2.4, opacity=0.24, cx=-0.5) + body
    css = rig.actor_css(uid, walk_intervals, action_seq, POSES, total_s, step=0.4, preset=GAIT, delay=delay, phase=phase)
    return svg, css

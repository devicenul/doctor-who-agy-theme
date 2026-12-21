"""Tenth Doctor (David Tennant) sprite module — puts on red/cyan 3D glasses and peers.

Local units, origin (0, 0) = feet bottom-centre, facing -x.
HEIGHT = 73.0 (~40 px tall at SPRITE = 0.55).
"""

from __future__ import annotations

from typing import Any

from .. import rig

HEIGHT = 73.0
GAIT = "natural"

COLORS: dict[str, dict[str, str]] = {
    "dark": {
        "doc10_skin": "#ebc4a2",
        "doc10_skin_sh": "#c29774",
        "doc10_hair": "#4f3624",
        "doc10_hair_hi": "#7a573d",
        "doc10_eye": "#171c26",
        "doc10_coat": "#99704c",
        "doc10_coat_hi": "#ba906a",
        "doc10_coat_dk": "#66482e",
        "doc10_suit": "#4a3b34",
        "doc10_stripe": "#735d52",
        "doc10_shirt": "#e6edf7",
        "doc10_tie": "#8f2c2b",
        "doc10_shoe": "#c7322e",
        "doc10_sole": "#f0f2f5",
        "doc10_frame": "#e8edf2",
        "doc10_lens_r": "#ff4d5a",
        "doc10_lens_c": "#3de0ff",
        "doc10_edge": "#1c1612",
    },
    "light": {
        "doc10_skin": "#dfb48e",
        "doc10_skin_sh": "#b58660",
        "doc10_hair": "#422b1b",
        "doc10_hair_hi": "#6b4a32",
        "doc10_eye": "#141821",
        "doc10_coat": "#855e3c",
        "doc10_coat_hi": "#a67c56",
        "doc10_coat_dk": "#543922",
        "doc10_suit": "#3b2f29",
        "doc10_stripe": "#614d43",
        "doc10_shirt": "#ffffff",
        "doc10_tie": "#7d2222",
        "doc10_shoe": "#b02522",
        "doc10_sole": "#e0e3e8",
        "doc10_frame": "#d6dce6",
        "doc10_lens_r": "#e02b3a",
        "doc10_lens_c": "#11a3cc",
        "doc10_edge": "#17120e",
    },
}

POSES: dict[str, dict[str, float | dict[str, float]]] = {
    "idle": {
        "torso": {"r": 0.0},
        "head": {"r": 0.0},
        "shF": {"r": 0.0},
        "elF": {"r": 8.0},
        "glasses": {"o": 0.0, "ty": -4.0},
    },
    "put_on": {
        "torso": {"r": -2.0},
        "head": {"r": 2.0},
        "shF": {"r": 46.0},
        "elF": {"r": 122.0},
        "glasses": {"o": 0.9, "ty": -1.5},
    },
    "peer_dn": {
        "torso": {"r": -7.5},
        "head": {"r": 6.0},
        "shF": {"r": 14.0},
        "elF": {"r": 28.0},
        "glasses": {"o": 1.0, "ty": 0.0},
    },
    "peer_up": {
        "torso": {"r": -5.0},
        "head": {"r": -4.0},
        "shF": {"r": 18.0},
        "elF": {"r": 32.0},
        "glasses": {"o": 1.0, "ty": 0.0},
    },
}

ACTION_SEQ: list[tuple[float, str]] = [
    (0.0, "idle"),
    (4.3, "idle"),
    (4.9, "put_on"),
    (5.6, "peer_dn"),
    (6.9, "peer_up"),
    (8.1, "peer_dn"),
    (9.0, "put_on"),
    (9.7, "idle"),
]


def _leg(c: dict[str, str], uid: str, delay: Any, hp: str, kp: str, ap: str, hx: float, back: bool) -> str:
    f = rig.fmt
    tr = c["doc10_coat_dk"] if back else c["doc10_suit"]
    e = c["doc10_edge"]
    ankle = rig.joint(
        uid, ap, delay, (hx, -3.4),
        # Iconic red Converse Chuck Taylor trainers with crisp white sole & toe cap!
        f'<path d="M{f(hx - 2.4)}-4.2H{f(hx + 2.5)}L{f(hx + 2.6)}-0.9H{f(hx - 5.2)}C{f(hx - 5.3)}-2.3 {f(hx - 4.0)}-3.4 {f(hx - 2.4)}-4.2Z" fill="{c["doc10_shoe"]}" stroke="{e}" stroke-width="0.4"/>'
        f'<path d="M{f(hx - 5.3)}-1.2H{f(hx + 2.6)}V0H{f(hx - 5.3)}Z" fill="{c["doc10_sole"]}" stroke="{e}" stroke-width="0.35"/>'
        f'<path d="M{f(hx - 5.2)}-1.2C{f(hx - 5.1)}-2.2 {f(hx - 4.3)}-2.6 {f(hx - 3.4)}-2.6V-1.2Z" fill="{c["doc10_sole"]}"/>',
    )
    knee = rig.joint(
        uid, kp, delay, (hx, -17.0),
        f'<path d="M{f(hx - 3.0)}-17.8H{f(hx + 3.0)}L{f(hx + 2.6)}-3.8H{f(hx - 2.6)}Z" fill="{tr}" stroke="{e}" stroke-width="0.45"/>'
        f'<line x1="{f(hx - 0.8)}" y1="-17" x2="{f(hx - 0.8)}" y2="-4.2" stroke="{c["doc10_stripe"]}" stroke-width="0.45" opacity="0.65"/>' + ankle,
    )
    return rig.joint(
        uid, hp, delay, (hx, -33.5),
        f'<path d="M{f(hx - 3.4)}-34.5H{f(hx + 3.4)}L{f(hx + 3.0)}-16.5H{f(hx - 3.0)}Z" fill="{tr}" stroke="{e}" stroke-width="0.45"/>'
        f'<line x1="{f(hx - 1.0)}" y1="-33.5" x2="{f(hx - 0.9)}" y2="-17" stroke="{c["doc10_stripe"]}" stroke-width="0.45" opacity="0.65"/>' + knee,
    )


def _arm(c: dict[str, str], uid: str, delay: Any, sp: str, ep: str, sx: float, back: bool) -> str:
    f = rig.fmt
    ct = c["doc10_coat_dk"] if back else c["doc10_coat"]
    hi = c["doc10_coat"] if back else c["doc10_coat_hi"]
    sk = c["doc10_skin_sh"] if back else c["doc10_skin"]
    e = c["doc10_edge"]
    elbow = rig.joint(
        uid, ep, delay, (sx, -42.8),
        f'<path d="M{f(sx - 2.2)}-43.2H{f(sx + 2.2)}L{f(sx + 1.9)}-32.6H{f(sx - 2.0)}Z" fill="{ct}" stroke="{e}" stroke-width="0.45"/>'
        f'<line x1="{f(sx - 1.3)}" y1="-42.2" x2="{f(sx - 1.2)}" y2="-33.2" stroke="{hi}" stroke-width="0.7" opacity="0.75"/>'
        f'<circle cx="{f(sx)}" cy="-31" r="1.9" fill="{sk}" stroke="{c["doc10_skin_sh"]}" stroke-width="0.4"/>',
    )
    return rig.joint(
        uid, sp, delay, (sx, -54.5),
        f'<circle cx="{f(sx)}" cy="-54" r="2.9" fill="{ct}" stroke="{e}" stroke-width="0.45"/>'
        f'<path d="M{f(sx - 2.4)}-54H{f(sx + 2.4)}L{f(sx + 2.1)}-42.5H{f(sx - 2.2)}Z" fill="{ct}" stroke="{e}" stroke-width="0.45"/>'
        f'<line x1="{f(sx - 1.5)}" y1="-53" x2="{f(sx - 1.4)}" y2="-43.2" stroke="{hi}" stroke-width="0.75" opacity="0.7"/>' + elbow,
    )


def draw(c: dict[str, str], uid: str, delay: Any = 0, **kwargs: Any) -> tuple[str, str]:
    """Render the Tenth Doctor (Tennant) in brown trench coat, pinstripes, red Converse & 3D glasses."""
    walk_intervals = kwargs.get("walk_intervals")
    action_seq = kwargs.get("action_seq") or ACTION_SEQ
    total_s = float(kwargs.get("total_s", 17.0) or 17.0)
    phase = float(kwargs.get("phase", 0.0) or 0.0)

    e = c["doc10_edge"]
    glasses = rig.joint(
        uid, "glasses", delay, (-3.6, -64.4),
        # White cardboard red/cyan 3D glasses frame!
        f'<path d="M-5.8-65.8H0.4L1.4-64.6H-5.8Z" fill="{c["doc10_frame"]}" stroke="{e}" stroke-width="0.35"/>'
        f'<rect x="-5.9" y="-65.6" width="2.4" height="2.2" rx="0.3" fill="{c["doc10_lens_r"]}" stroke="{c["doc10_frame"]}" stroke-width="0.5"/>'
        f'<rect x="-3.2" y="-65.6" width="2.1" height="2.2" rx="0.3" fill="{c["doc10_lens_c"]}" stroke="{c["doc10_frame"]}" stroke-width="0.5"/>',
    )
    head = rig.joint(
        uid, "head", delay, (0.0, -59.5),
        f'<rect x="-2.2" y="-61.2" width="4.0" height="4.8" fill="{c["doc10_skin_sh"]}"/>'
        f'<path d="M-4.3-67.8C-4.6-64.4 -4.2-60.4 -2.6-59.4C-0.8-58.4 2.2-59.2 3.1-61.8L3.4-67.6Z" fill="{c["doc10_skin"]}" stroke="{c["doc10_skin_sh"]}" stroke-width="0.45"/>'
        f'<path d="M-4.3-64.2L-5.4-63L-4.2-62.6" fill="{c["doc10_skin"]}" stroke="{c["doc10_skin_sh"]}" stroke-width="0.4"/>'
        f'<circle cx="-2.9" cy="-64.6" r="0.6" fill="{c["doc10_eye"]}"/>'
        f'<path d="M-3.8-61.4C-3.0-61.0 -2.0-61.0 -1.5-61.5" stroke="{c["doc10_skin_sh"]}" stroke-width="0.5" fill="none"/>'
        # Iconic spiky windswept brown hair!
        f'<path d="M-5.2-67.6L-4.8-70.4L-3.0-69.6L-2.0-72.4L-0.2-70.4L1.6-72.8L2.6-70.0L4.4-70.4L3.8-67.0L4.6-64.8L3.4-62.2L2.2-62.2L1.6-66.6L-4.4-66.8Z" '
        f'fill="{c["doc10_hair"]}" stroke="{e}" stroke-width="0.45" stroke-linejoin="round"/>'
        f'<path d="M-2.2-71.4L-0.4-69.6M1.4-71.6L2.4-69.4" stroke="{c["doc10_hair_hi"]}" stroke-width="0.8" stroke-linecap="round"/>'
        + glasses,
    )
    torso = rig.joint(
        uid, "torso", delay, (0.0, -34.5),
        # Long flowing brown trench coat reaching below knees!
        f'<path d="M-5.8-57.4L5.6-57.4L7.8-18.0L2.0-17.8L0.4-31.0L-5.6-20.0Z" fill="{c["doc10_coat"]}" stroke="{e}" stroke-width="0.55" stroke-linejoin="round"/>'
        f'<path d="M-2.0-56.8L0.8-56.8L1.2-22.0H-1.6Z" fill="{c["doc10_coat_hi"]}" opacity="0.65"/>'
        f'<path d="M3.2-56.8L5.4-56.8L7.2-18.6H3.8Z" fill="{c["doc10_coat_dk"]}" opacity="0.58"/>'
        # Brown pinstriped suit jacket + crisp shirt + tie peeking out front
        f'<path d="M-5.4-57.0H-1.6L-2.0-34.5H-5.4Z" fill="{c["doc10_suit"]}"/>'
        f'<line x1="-3.6" y1="-56.5" x2="-3.6" y2="-35" stroke="{c["doc10_stripe"]}" stroke-width="0.45" opacity="0.7"/>'
        f'<path d="M-5.0-57.0H-3.0L-3.8-48.5Z" fill="{c["doc10_shirt"]}"/>'
        f'<path d="M-4.3-56.8H-3.6L-3.4-48.2H-4.2Z" fill="{c["doc10_tie"]}"/>'
        + head,
    )
    body = rig.joint(
        uid, "body", delay, (0.0, 0.0),
        _leg(c, uid, delay, "hipB", "kneeB", "ankleB", 1.0, True)
        + _arm(c, uid, delay, "shB", "elB", 1.3, True)
        + torso
        + _leg(c, uid, delay, "hipF", "kneeF", "ankleF", -0.8, False)
        + _arm(c, uid, delay, "shF", "elF", -0.6, False),
    )
    svg = rig.shadow(rx=12.0, ry=2.4, opacity=0.24, cx=-0.5) + body
    css = rig.actor_css(uid, walk_intervals, action_seq, POSES, total_s, step=0.4, preset=GAIT, delay=delay, phase=phase)
    return svg, css

"""War Doctor (John Hurt) sprite module — kneels with the glowing Moment box.

Local units, origin (0, 0) = feet bottom-centre, facing -x.
HEIGHT = 70.0 (~38.5 px tall at SPRITE = 0.55).
"""

from __future__ import annotations

from typing import Any

from .. import rig

HEIGHT = 70.0
GAIT = "natural"

COLORS: dict[str, dict[str, str]] = {
    "dark": {
        "docwar_skin": "#e3ba96",
        "docwar_skin_sh": "#ba906c",
        "docwar_hair": "#cfd4dc",
        "docwar_hair_dk": "#878f9c",
        "docwar_eye": "#1c202b",
        "docwar_coat": "#5e432c",
        "docwar_coat_hi": "#876345",
        "docwar_coat_dk": "#362416",
        "docwar_vest": "#4a3d33",
        "docwar_strap": "#2e2017",
        "docwar_brass": "#d9b04c",
        "docwar_trouser": "#302b28",
        "docwar_boot": "#261c16",
        "docwar_gold": "#ffd15c",
        "docwar_gold_hi": "#fff3b8",
        "docwar_gold_dk": "#9e6b14",
        "docwar_edge": "#17120e",
    },
    "light": {
        "docwar_skin": "#d6a882",
        "docwar_skin_sh": "#ab7e58",
        "docwar_hair": "#adb4c0",
        "docwar_hair_dk": "#6e7685",
        "docwar_eye": "#171b24",
        "docwar_coat": "#523923",
        "docwar_coat_hi": "#785538",
        "docwar_coat_dk": "#2e1d10",
        "docwar_vest": "#3d3128",
        "docwar_strap": "#241810",
        "docwar_brass": "#ba9132",
        "docwar_trouser": "#292421",
        "docwar_boot": "#1f1610",
        "docwar_gold": "#e6a817",
        "docwar_gold_hi": "#ffeb99",
        "docwar_gold_dk": "#7d5105",
        "docwar_edge": "#140f0b",
    },
}

POSES: dict[str, dict[str, float | dict[str, float]]] = {
    "idle": {
        "body": {"ty": 0.0},
        "torso": {"r": -2.0},
        "head": {"r": 2.0},
        "hipF": {"r": 0.0}, "kneeF": {"r": 0.0}, "ankleF": {"r": 0.0},
        "hipB": {"r": 0.0}, "kneeB": {"r": 0.0}, "ankleB": {"r": 0.0},
        "shF": {"r": 0.0}, "elF": {"r": 12.0},
        "shB": {"r": 0.0}, "elB": {"r": 10.0},
        "moment": {"tx": 0.0, "ty": -24.0, "o": 0.0, "sx": 0.85, "sy": 0.85},
    },
    "kneel": {
        "body": {"ty": 12.2},
        "torso": {"r": -14.0},
        "head": {"r": 10.0},
        "hipF": {"r": 76.0}, "kneeF": {"r": -84.0}, "ankleF": {"r": 8.0},
        "hipB": {"r": 5.0}, "kneeB": {"r": -92.0}, "ankleB": {"r": 82.0},
        "shF": {"r": 54.0}, "elF": {"r": 24.0},
        "shB": {"r": 42.0}, "elB": {"r": 20.0},
        "moment": {"tx": -5.5, "ty": 0.0, "o": 1.0, "sx": 1.0, "sy": 1.0},
    },
    "hesitate": {
        "body": {"ty": 12.2},
        "torso": {"r": -10.0},
        "head": {"r": 12.0},
        "hipF": {"r": 76.0}, "kneeF": {"r": -84.0}, "ankleF": {"r": 8.0},
        "hipB": {"r": 5.0}, "kneeB": {"r": -92.0}, "ankleB": {"r": 82.0},
        "shF": {"r": 46.0}, "elF": {"r": 42.0},
        "shB": {"r": 38.0}, "elB": {"r": 24.0},
        "moment": {"tx": -5.5, "ty": 0.0, "o": 1.0, "sx": 1.08, "sy": 1.08},
    },
    "pickup": {
        "body": {"ty": 12.2},
        "torso": {"r": -14.0},
        "head": {"r": 10.0},
        "hipF": {"r": 76.0}, "kneeF": {"r": -84.0}, "ankleF": {"r": 8.0},
        "hipB": {"r": 5.0}, "kneeB": {"r": -92.0}, "ankleB": {"r": 82.0},
        "shF": {"r": 54.0}, "elF": {"r": 24.0},
        "shB": {"r": 42.0}, "elB": {"r": 20.0},
        "moment": {"tx": -5.5, "ty": 0.0, "o": 1.0, "sx": 1.0, "sy": 1.0},
    },
}

ACTION_SEQ: list[tuple[float, str]] = [
    (0.0, "idle"),
    (4.3, "idle"),
    (5.0, "kneel"),
    (5.9, "hesitate"),
    (6.8, "hesitate"),
    (7.6, "hesitate"),
    (8.6, "pickup"),
    (9.6, "idle"),
]


def _leg(c: dict[str, str], uid: str, delay: Any, hp: str, kp: str, ap: str, hx: float, back: bool) -> str:
    f = rig.fmt
    tr = c["docwar_coat_dk"] if back else c["docwar_trouser"]
    bt = c["docwar_edge"] if back else c["docwar_boot"]
    e = c["docwar_edge"]
    ankle = rig.joint(
        uid, ap, delay, (hx, -3.5),
        f'<path d="M{f(hx - 2.6)}-4.4H{f(hx + 2.6)}L{f(hx + 2.7)} 0H{f(hx - 5.4)}C{f(hx - 5.5)}-2 {f(hx - 4.2)}-3.4 {f(hx - 2.6)}-4.4Z" fill="{bt}" stroke="{e}" stroke-width="0.45"/>'
        f'<line x1="{f(hx - 4.8)}" y1="-0.8" x2="{f(hx + 2.5)}" y2="-0.8" stroke="{c["docwar_coat_hi"]}" stroke-width="0.4" opacity="0.6"/>',
    )
    knee = rig.joint(
        uid, kp, delay, (hx, -16.0),
        f'<path d="M{f(hx - 3.2)}-16.8H{f(hx + 3.1)}L{f(hx + 2.8)}-3.8H{f(hx - 2.8)}Z" fill="{tr}" stroke="{e}" stroke-width="0.45"/>' + ankle,
    )
    return rig.joint(
        uid, hp, delay, (hx, -32.0),
        f'<path d="M{f(hx - 3.6)}-33H{f(hx + 3.5)}L{f(hx + 3.2)}-15.6H{f(hx - 3.2)}Z" fill="{tr}" stroke="{e}" stroke-width="0.45"/>' + knee,
    )


def _arm(c: dict[str, str], uid: str, delay: Any, sp: str, ep: str, sx: float, back: bool) -> str:
    f = rig.fmt
    ct = c["docwar_coat_dk"] if back else c["docwar_coat"]
    hi = c["docwar_coat"] if back else c["docwar_coat_hi"]
    sk = c["docwar_skin_sh"] if back else c["docwar_skin"]
    e = c["docwar_edge"]
    elbow = rig.joint(
        uid, ep, delay, (sx, -40.5),
        f'<path d="M{f(sx - 2.4)}-41H{f(sx + 2.3)}L{f(sx + 2.0)}-30.8H{f(sx - 2.2)}Z" fill="{ct}" stroke="{e}" stroke-width="0.45"/>'
        f'<line x1="{f(sx - 1.4)}" y1="-40" x2="{f(sx - 1.3)}" y2="-31.4" stroke="{hi}" stroke-width="0.7" opacity="0.7"/>'
        f'<circle cx="{f(sx)}" cy="-29.2" r="2" fill="{sk}" stroke="{c["docwar_skin_sh"]}" stroke-width="0.4"/>',
    )
    return rig.joint(
        uid, sp, delay, (sx, -51.5),
        f'<circle cx="{f(sx)}" cy="-51" r="3.1" fill="{ct}" stroke="{e}" stroke-width="0.45"/>'
        f'<path d="M{f(sx - 2.7)}-51H{f(sx + 2.6)}L{f(sx + 2.3)}-40H{f(sx - 2.4)}Z" fill="{ct}" stroke="{e}" stroke-width="0.45"/>'
        f'<line x1="{f(sx - 1.7)}" y1="-50.2" x2="{f(sx - 1.5)}" y2="-41" stroke="{hi}" stroke-width="0.75" opacity="0.65"/>' + elbow,
    )


def draw(c: dict[str, str], uid: str, delay: Any = 0, **kwargs: Any) -> tuple[str, str]:
    """Render the War Doctor (John Hurt) with leather duster, bandolier, and glowing Moment box."""
    walk_intervals = kwargs.get("walk_intervals")
    action_seq = kwargs.get("action_seq") or ACTION_SEQ
    total_s = float(kwargs.get("total_s", 17.0) or 17.0)
    phase = float(kwargs.get("phase", 0.0) or 0.0)

    e = c["docwar_edge"]
    head = rig.joint(
        uid, "head", delay, (0.0, -56.5),
        f'<rect x="-2.4" y="-58.5" width="4.4" height="4.4" fill="{c["docwar_skin_sh"]}"/>'
        f'<path d="M-4.6-64.8C-5-61.6 -4.6-57.8 -3-56.8C-1.2-55.8 2.2-56.4 3.2-58.8L3.4-64.8Z" fill="{c["docwar_skin"]}" stroke="{c["docwar_skin_sh"]}" stroke-width="0.45"/>'
        f'<path d="M-4.6-61.8L-5.6-60.6L-4.4-60.2" fill="{c["docwar_skin"]}" stroke="{c["docwar_skin_sh"]}" stroke-width="0.4"/>'
        f'<circle cx="-3.1" cy="-62" r="0.6" fill="{c["docwar_eye"]}"/>'
        f'<path d="M-4.3-63.4L-2.2-63.1" stroke="{c["docwar_hair_dk"]}" stroke-width="0.65" stroke-linecap="round"/>'
        # Grizzled white beard & moustache
        f'<path d="M-4.7-59.4C-4.8-57.2 -3.4-55.4 -1.4-55.4C0.8-55.4 2.4-57 2.8-59.2L-1.8-59.2Z" fill="{c["docwar_hair"]}" stroke="{c["docwar_hair_dk"]}" stroke-width="0.4"/>'
        f'<path d="M-4.8-59.5L-1.6-59.4" stroke="{c["docwar_hair_dk"]}" stroke-width="0.5"/>'
        # Grizzled swept-back hair
        f'<path d="M-4.8-64.4C-4.6-68.6 -1.2-70 2-69.2C4.8-68.4 5.4-65 4.8-61.2C4.4-59.6 3.4-58.6 2.2-58.6L1.8-63.8Z" fill="{c["docwar_hair"]}" stroke="{c["docwar_hair_dk"]}" stroke-width="0.45"/>'
        f'<path d="M-3.4-67.4C-1-68.6 1.6-68.4 3.2-66.8" stroke="#fff" stroke-width="0.6" fill="none" opacity="0.55"/>',
    )
    torso = rig.joint(
        uid, "torso", delay, (0.0, -33.0),
        # Weathered leather duster coat body + flared lower hem
        f'<path d="M-6.4-54.8L6.2-54.8L7.6-22.5L2.4-22L-1.8-28L-6.2-24Z" fill="{c["docwar_coat"]}" stroke="{e}" stroke-width="0.55" stroke-linejoin="round"/>'
        f'<path d="M-6-54.2L-2.2-54.2L-2.8-32H-5.8Z" fill="{c["docwar_coat_hi"]}" opacity="0.72"/>'
        f'<path d="M3-54.2L5.8-54.2L7-23H3.4Z" fill="{c["docwar_coat_dk"]}" opacity="0.6"/>'
        # Waistcoat front inside open coat
        f'<path d="M-5.4-54.2H-2L-2.4-34H-5.4Z" fill="{c["docwar_vest"]}"/>'
        # Iconic diagonal leather bandolier + brass pouches
        f'<path d="M-5.8-52.2L5.6-37.4" stroke="{c["docwar_strap"]}" stroke-width="2.1" stroke-linecap="round"/>'
        f'<rect x="-4" y="-49.2" width="2.2" height="1.5" rx="0.3" fill="{c["docwar_brass"]}"/>'
        f'<rect x="-1.2" y="-45.6" width="2.2" height="1.5" rx="0.3" fill="{c["docwar_brass"]}"/>'
        f'<rect x="1.6" y="-42" width="2.2" height="1.5" rx="0.3" fill="{c["docwar_brass"]}"/>'
        # Heavy collar
        f'<path d="M-6.4-55.6L5.8-55.6L6.4-53.4L-6.6-53.4Z" fill="{c["docwar_coat_dk"]}" stroke="{e}" stroke-width="0.45"/>'
        + head,
    )

    # Ornate glowing Moment box sitting cleanly on ground at (-14.5, -4.5) when placed
    moment_svg = rig.joint(
        uid, "moment", delay, (-14.5, -4.5),
        f'<circle cx="-14.5" cy="-4.5" r="9" fill="{c["docwar_gold"]}" opacity="0.32"/>'
        f'<rect x="-18.5" y="-8.5" width="8" height="8" rx="0.8" fill="{c["docwar_gold"]}" stroke="{c["docwar_gold_dk"]}" stroke-width="0.6"/>'
        f'<path d="M-18.5-4.5H-10.5M-14.5-8.5V-0.5M-17.2-7.2L-11.8-1.8M-11.8-7.2L-17.2-1.8" stroke="{c["docwar_gold_dk"]}" stroke-width="0.5"/>'
        f'<circle cx="-14.5" cy="-4.5" r="1.8" fill="{c["docwar_gold_hi"]}"/>',
    )

    body = rig.joint(
        uid, "body", delay, (0.0, 0.0),
        _leg(c, uid, delay, "hipB", "kneeB", "ankleB", 1.0, True)
        + _arm(c, uid, delay, "shB", "elB", 1.5, True)
        + torso
        + _leg(c, uid, delay, "hipF", "kneeF", "ankleF", -0.8, False)
        + _arm(c, uid, delay, "shF", "elF", -0.6, False),
    )
    svg = rig.shadow(rx=13.0, ry=2.5, opacity=0.25, cx=-0.5) + body + moment_svg
    css = rig.actor_css(uid, walk_intervals, action_seq, POSES, total_s, step=0.4, preset=GAIT, delay=delay, phase=phase)
    return svg, css

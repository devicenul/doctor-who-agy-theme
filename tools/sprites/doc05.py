"""Fifth Doctor (Peter Davison) sprite module — leans out from behind TARDIS tipping hat.

Local units, origin (0, 0) = feet bottom-centre, facing -x.
HEIGHT = 71.0 (~39 px tall at SPRITE = 0.55).
Drawn behind the opaque TARDIS in generate.py so legs stay hidden; upper torso leans
clearly past TARDIS left edge (x=-25.0) while lifting/tipping his straw panama hat.
"""

from __future__ import annotations

from typing import Any

from .. import rig

HEIGHT = 71.0

COLORS: dict[str, dict[str, str]] = {
    "dark": {
        "doc05_skin": "#ebc4a0",
        "doc05_skin_sh": "#c79a76",
        "doc05_hair": "#d9b45b",
        "doc05_hair_hi": "#f0d68a",
        "doc05_hair_dk": "#9c7a32",
        "doc05_eye": "#202b3d",
        "doc05_hat": "#efe0b1",
        "doc05_hat_hi": "#fff3d1",
        "doc05_hat_sh": "#c7b178",
        "doc05_hat_band": "#b82e2e",
        "doc05_coat": "#d4be96",
        "doc05_coat_hi": "#e8d8b7",
        "doc05_coat_dk": "#a38c63",
        "doc05_jumper": "#f2ead5",
        "doc05_trim_red": "#c4352f",
        "doc05_trim_grn": "#2f7d4b",
        "doc05_celery": "#9cd66d",
        "doc05_celery_hi": "#cbf09c",
        "doc05_celery_dk": "#528031",
        "doc05_trouser": "#c9c0aa",
        "doc05_stripe": "#a64030",
        "doc05_shoe": "#5e3d24",
        "doc05_edge": "#241d15",
    },
    "light": {
        "doc05_skin": "#e0b38b",
        "doc05_skin_sh": "#b88760",
        "doc05_hair": "#c79d42",
        "doc05_hair_hi": "#e6c36c",
        "doc05_hair_dk": "#8a6823",
        "doc05_eye": "#192233",
        "doc05_hat": "#dfd09e",
        "doc05_hat_hi": "#f5e8c1",
        "doc05_hat_sh": "#b39b60",
        "doc05_hat_band": "#a32222",
        "doc05_coat": "#bfa77e",
        "doc05_coat_hi": "#d9c6a3",
        "doc05_coat_dk": "#8f7851",
        "doc05_jumper": "#e8dfc5",
        "doc05_trim_red": "#ad2822",
        "doc05_trim_grn": "#24663b",
        "doc05_celery": "#7cb84d",
        "doc05_celery_hi": "#a8de78",
        "doc05_celery_dk": "#3f6622",
        "doc05_trouser": "#b5aa91",
        "doc05_stripe": "#8f3224",
        "doc05_shoe": "#4d311c",
        "doc05_edge": "#1e1710",
    },
}

# TARDIS opaque edge is at x = -25.0; torso lean tx=-20.0, r=-27deg pushes head/celery/hat
# completely outside x=-25.0 while keeping waist & legs safely tucked behind the TARDIS!
POSES: dict[str, dict[str, float | dict[str, float]]] = {
    "hidden": {
        "torso": {"tx": 0.0, "ty": 0.0, "r": 0.0},
        "head": {"r": 0.0},
        "shF": {"r": 0.0},
        "elF": {"r": 6.0},
        "hat": {"tx": 0.0, "ty": 0.0, "r": 0.0},
    },
    "lean": {
        "torso": {"tx": -20.0, "ty": 1.0, "r": -25.0},
        "head": {"r": 12.0},
        "shF": {"r": 4.0},
        "elF": {"r": 10.0},
        "hat": {"tx": 0.0, "ty": 0.0, "r": 0.0},
    },
    "reach": {
        "torso": {"tx": -20.0, "ty": 1.0, "r": -25.0},
        "head": {"r": 10.0},
        "shF": {"r": 66.0},
        "elF": {"r": 134.0},
        "hat": {"tx": -0.5, "ty": -0.6, "r": -6.0},
    },
    "tip": {
        "torso": {"tx": -20.5, "ty": 1.0, "r": -26.0},
        "head": {"r": 14.0},
        "shF": {"r": 76.0},
        "elF": {"r": 136.0},
        "hat": {"tx": -2.4, "ty": -3.8, "r": -24.0},
    },
}

ACTION_SEQ: list[tuple[float, str]] = [
    (0.0, "hidden"),
    (2.3, "hidden"),
    (3.0, "lean"),
    (3.7, "reach"),
    (4.3, "tip"),
    (6.2, "tip"),
    (6.9, "reach"),
    (7.6, "tip"),
    (8.5, "lean"),
    (9.2, "lean"),
    (10.2, "hidden"),
]


def _hat_svg(c: dict[str, str], uid: str, delay: Any) -> str:
    """Classic straw panama hat with red ribbon band inside its own tippable joint."""
    hat = c["doc05_hat"]
    hi = c["doc05_hat_hi"]
    sh = c["doc05_hat_sh"]
    band = c["doc05_hat_band"]
    edge = c["doc05_edge"]

    inner = (
        # Sweeping brim
        f'<path d="M-8.8-65.6C-5.0-67.0 4.6-67.0 8.2-65.4C5.2-64.0 -5.2-63.8 -8.8-65.6Z" '
        f'fill="{hat}" stroke="{edge}" stroke-width="0.45"/>'
        # Crown
        f'<path d="M-5.2-65.8L-4.4-70.2C-3.8-71.4 3.0-71.4 3.8-70.0L4.8-65.6Z" '
        f'fill="{hat}" stroke="{edge}" stroke-width="0.45"/>'
        f'<path d="M-4.2-69.8L-2.0-70.7L-1.8-66.0L-4.8-66.0Z" fill="{hi}" opacity="0.72"/>'
        f'<path d="M1.6-70.6L3.6-69.8L4.4-65.8L1.8-65.8Z" fill="{sh}" opacity="0.65"/>'
        # Classic pinched top crease
        f'<path d="M-3.0-70.4C-1.0-69.4 1.0-69.4 2.8-70.4" stroke="{sh}" stroke-width="0.65" fill="none"/>'
        # Iconic red ribbon band
        f'<path d="M-4.9-67.0L4.6-66.8L4.7-65.6L-5.0-65.8Z" fill="{band}"/>'
    )
    return rig.joint(uid, "hat", delay, (-1.0, -65.6), inner)


def _head_svg(c: dict[str, str], uid: str, delay: Any) -> str:
    skin = c["doc05_skin"]
    sh = c["doc05_skin_sh"]
    hair = c["doc05_hair"]
    h_hi = c["doc05_hair_hi"]
    h_dk = c["doc05_hair_dk"]

    head_inner = (
        # Neck
        f'<rect x="-2.4" y="-58.6" width="4.4" height="4.8" fill="{sh}"/>'
        # Blond tousled back hair
        f'<path d="M-4.8-65.0C-5.0-67.2 -2.6-68.8 0.8-68.6C4.2-68.4 5.4-65.6 5.0-62.2C4.6-59.4 3.4-58.0 2.0-57.8L1.6-63.8Z" '
        f'fill="{hair}" stroke="{h_dk}" stroke-width="0.4"/>'
        # Friendly youthful face facing -x
        f'<path d="M-4.6-65.2C-5.0-62.0 -4.8-58.4 -3.2-57.4C-1.2-56.2 2.0-56.8 3.0-59.2L3.4-64.8Z" '
        f'fill="{skin}" stroke="{sh}" stroke-width="0.45"/>'
        f'<path d="M-4.6-62.0L-5.6-60.8L-4.5-60.4" fill="{skin}" stroke="{sh}" stroke-width="0.4"/>'
        f'<ellipse cx="1.8" cy="-61.0" rx="0.95" ry="1.4" fill="{sh}"/>'
        f'<circle cx="-3.1" cy="-62.4" r="0.6" fill="{c["doc05_eye"]}"/>'
        f'<path d="M-4.2-63.8L-2.2-63.6" stroke="{h_dk}" stroke-width="0.55" stroke-linecap="round"/>'
        # Cheerful slight smile
        f'<path d="M-4.0-59.2C-3.4-58.8 -2.5-58.8 -2.0-59.3" stroke="{sh}" stroke-width="0.55" fill="none" stroke-linecap="round"/>'
        # Blond side-swept fringe hair highlight
        f'<path d="M-4.6-64.8C-3.4-65.8 -1.6-65.6 0.4-64.6" stroke="{h_hi}" stroke-width="1.1" fill="none" stroke-linecap="round"/>'
        f'<path d="M2.2-64.2C3.0-62.4 2.8-60.2 2.2-58.4" stroke="{h_dk}" stroke-width="0.7" fill="none"/>'
        + _hat_svg(c, uid, delay)
    )
    return rig.joint(uid, "head", delay, (0.0, -56.5), head_inner)


def _arm_front_svg(c: dict[str, str], uid: str, delay: Any) -> str:
    """Near arm that reaches cleanly up to tip the panama hat brim."""
    coat = c["doc05_coat"]
    hi = c["doc05_coat_hi"]
    edge = c["doc05_edge"]
    skin = c["doc05_skin"]
    sh = c["doc05_skin_sh"]

    forearm = (
        f'<path d="M-2.2 -41.5L2.0 -41.5L1.8 -31.2L-2.0 -31.2Z" fill="{coat}" stroke="{edge}" stroke-width="0.45"/>'
        f'<line x1="-1.3" y1="-40.8" x2="-1.2" y2="-31.8" stroke="{hi}" stroke-width="0.7"/>'
        f'<rect x="-1.8" y="-31.6" width="3.5" height="1.0" fill="{c["doc05_jumper"]}"/>'
        f'<circle cx="0.0" cy="-29.5" r="2.0" fill="{skin}" stroke="{sh}" stroke-width="0.4"/>'
    )
    elbow = rig.joint(uid, "elF", delay, (0.0, -41.0), forearm)
    upper = (
        f'<circle cx="0.0" cy="-51.5" r="3.0" fill="{coat}" stroke="{edge}" stroke-width="0.45"/>'
        f'<path d="M-2.6 -51.5L2.6 -51.5L2.2 -40.8L-2.3 -40.8Z" fill="{coat}" stroke="{edge}" stroke-width="0.45"/>'
        f'<line x1="-1.6" y1="-50.8" x2="-1.5" y2="-41.6" stroke="{hi}" stroke-width="0.75"/>'
        + elbow
    )
    return rig.joint(uid, "shF", delay, (0.0, -51.5), upper)


def _torso_svg(c: dict[str, str], uid: str, delay: Any) -> str:
    """Beige frock coat, cream cricket jumper with red/green V-neck trim, celery on lapel."""
    coat = c["doc05_coat"]
    hi = c["doc05_coat_hi"]
    dk = c["doc05_coat_dk"]
    edge = c["doc05_edge"]
    jumper = c["doc05_jumper"]
    red = c["doc05_trim_red"]
    grn = c["doc05_trim_grn"]

    inner = (
        # Cream cricket jumper torso visible at front opening
        f'<path d="M-6.0-55.0L5.6-55.0L6.0-34.0L-5.8-34.0Z" fill="{jumper}" stroke="{edge}" stroke-width="0.5"/>'
        # Classic red & green cricket V-neck stripes!
        f'<path d="M-5.4-54.8L-3.2-48.6L-0.8-54.8" stroke="{red}" stroke-width="1.05" fill="none" stroke-linejoin="round"/>'
        f'<path d="M-4.6-54.8L-3.2-50.2L-1.7-54.8" stroke="{grn}" stroke-width="0.75" fill="none" stroke-linejoin="round"/>'
        # Red & green hem trim at waist
        f'<line x1="-5.8" y1="-35.6" x2="5.8" y2="-35.6" stroke="{red}" stroke-width="0.9"/>'
        f'<line x1="-5.8" y1="-34.6" x2="5.8" y2="-34.6" stroke="{grn}" stroke-width="0.8"/>'
        # Beige frock coat sides & wide back wrapping around jumper
        f'<path d="M-1.2-55.4L6.2-55.4L7.2-28.0L-0.8-28.0Z" fill="{coat}" stroke="{edge}" stroke-width="0.5" stroke-linejoin="round"/>'
        f'<path d="M-6.4-55.2L-4.2-55.2L-4.8-31.0L-6.2-31.0Z" fill="{coat}" stroke="{edge}" stroke-width="0.45"/>'
        # Coat lapel & shadow
        f'<path d="M-1.4-55.0L0.8-55.0L0.4-34.0L-1.2-34.0Z" fill="{hi}" opacity="0.75"/>'
        f'<path d="M3.6-55.0L6.0-55.0L6.8-28.6L3.8-28.6Z" fill="{dk}" opacity="0.55"/>'
        # Iconic fresh stick of CELERY pinned right on the left lapel!
        f'<g>'
        f'<path d="M-5.2-46.8L-4.2-51.8M-4.6-46.8L-3.3-51.4M-4.0-46.8L-2.6-50.6" '
        f'stroke="{c["doc05_celery"]}" stroke-width="0.95" stroke-linecap="round"/>'
        f'<path d="M-4.6-47.2L-3.6-51.6" stroke="{c["doc05_celery_hi"]}" stroke-width="0.45" stroke-linecap="round"/>'
        # Feathery celery leaves at top
        f'<circle cx="-4.3" cy="-52.1" r="0.95" fill="{c["doc05_celery_dk"]}"/>'
        f'<circle cx="-3.1" cy="-51.7" r="0.85" fill="{c["doc05_celery"]}"/>'
        f'<circle cx="-2.4" cy="-50.8" r="0.7" fill="{c["doc05_celery_hi"]}"/>'
        f'</g>'
        + _head_svg(c, uid, delay)
        + _arm_front_svg(c, uid, delay)
    )
    return rig.joint(uid, "torso", delay, (0.0, -34.0), inner)


def draw(c: dict[str, str], uid: str, delay: Any = 0, **kwargs: Any) -> tuple[str, str]:
    """Render the Fifth Doctor leaning out from behind the opaque TARDIS door."""
    action_seq = kwargs.get("action_seq") or ACTION_SEQ
    total_s = float(kwargs.get("total_s", 17.0) or 17.0)

    tr = c["doc05_trouser"]
    st = c["doc05_stripe"]
    edge = c["doc05_edge"]
    # Striped cricket trousers (normally hidden behind opaque TARDIS)
    legs_svg = (
        f'<rect x="-3.4" y="-34.0" width="6.8" height="31.5" fill="{tr}" stroke="{edge}" stroke-width="0.5"/>'
        f'<line x1="-1.2" y1="-34.0" x2="-1.2" y2="-2.5" stroke="{st}" stroke-width="0.75"/>'
        f'<line x1="1.2" y1="-34.0" x2="1.2" y2="-2.5" stroke="{st}" stroke-width="0.75"/>'
        f'<path d="M-5.2-2.6L3.2-2.6L3.2 0L-5.4 0Z" fill="{c["doc05_shoe"]}" stroke="{edge}" stroke-width="0.4"/>'
    )
    svg = legs_svg + _torso_svg(c, uid, delay)
    css = rig.pose_css(uid, action_seq, POSES, total_s, delay=delay, timing="ease-in-out")
    return svg, css

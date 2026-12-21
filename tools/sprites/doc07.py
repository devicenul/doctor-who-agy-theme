"""Seventh Doctor (Sylvester McCoy) sprite module for the Doctor Who theme.

Local coordinates: origin (0, 0) = feet bottom-centre, facing -x, ~67 units tall.
Cream linen jacket over a pullover with a red '?' motif, dark trousers, straw
panama hat with paisley band, and a dark umbrella with a red '?' handle that
performs a convincing multi-turn twirl (4 full revolutions) via CSS transform.
"""

from __future__ import annotations

from typing import Any

try:
    from .. import rig
except ImportError:  # pragma: no cover - direct import fallback
    import rig  # type: ignore[no-redef]

HEIGHT = 67.0
GAIT = "natural"

COLORS: dict[str, dict[str, str]] = {
    "dark": {
        "doc07_skin": "#e8bf9c",
        "doc07_skin_sh": "#c4946e",
        "doc07_hair": "#4d382a",
        "doc07_jacket": "#e6dcc8",
        "doc07_jacket_hi": "#f7f1e3",
        "doc07_jacket_sh": "#b8ab92",
        "doc07_vest": "#cfc0a3",
        "doc07_q": "#d62828",
        "doc07_q_hi": "#ff5a5a",
        "doc07_trouser": "#363c48",
        "doc07_trouser_sh": "#20242c",
        "doc07_shoe": "#4a3020",
        "doc07_hat": "#e6cc8a",
        "doc07_hat_sh": "#bfa05c",
        "doc07_band": "#7d2130",
        "doc07_band_acc": "#3f9c8f",
        "doc07_umb": "#2a313d",
        "doc07_umb_hi": "#5c687a",
        "doc07_outline": "#161b24",
    },
    "light": {
        "doc07_skin": "#dfb18a",
        "doc07_skin_sh": "#b5845d",
        "doc07_hair": "#3b2a1e",
        "doc07_jacket": "#dfd2b8",
        "doc07_jacket_hi": "#f2e8d4",
        "doc07_jacket_sh": "#a8987c",
        "doc07_vest": "#c4b292",
        "doc07_q": "#c1121f",
        "doc07_q_hi": "#e63946",
        "doc07_trouser": "#2c313b",
        "doc07_trouser_sh": "#181b21",
        "doc07_shoe": "#3d2517",
        "doc07_hat": "#d9bc73",
        "doc07_hat_sh": "#ad8e47",
        "doc07_band": "#691926",
        "doc07_band_acc": "#2a7f74",
        "doc07_umb": "#232933",
        "doc07_umb_hi": "#4e596b",
        "doc07_outline": "#1a2029",
    },
}

# Umbrella spins 4 full revolutions (0 -> 1440 deg) during 4.8..9.0s, then holds
# at 1440 deg (visually identical to 0 deg) so the loop resets with no unwind.
POSES: dict[str, dict[str, Any]] = {
    "idle": {
        "torso": 0, "head": 0, "shF": 8, "elF": 24, "shB": -4, "elB": 12,
        "umbrella": {"r": 0},
    },
    "raise": {
        "torso": 3, "head": -6, "shF": 56, "elF": 32, "shB": -12, "elB": 22,
        "umbrella": {"r": 0},
    },
    "t1": {
        "torso": 5, "head": -8, "shF": 62, "elF": 36, "shB": -16, "elB": 26,
        "umbrella": {"r": 360},
    },
    "t2": {
        "torso": 1, "head": -4, "shF": 58, "elF": 30, "shB": -10, "elB": 18,
        "umbrella": {"r": 720},
    },
    "t3": {
        "torso": 5, "head": -8, "shF": 64, "elF": 38, "shB": -18, "elB": 28,
        "umbrella": {"r": 1080},
    },
    "t4": {
        "torso": 2, "head": -5, "shF": 58, "elF": 32, "shB": -12, "elB": 20,
        "umbrella": {"r": 1440},
    },
    "idle_end": {
        "torso": 0, "head": 0, "shF": 8, "elF": 24, "shB": -4, "elB": 12,
        "umbrella": {"r": 1440},
    },
}

ACTION_SEQ: list[tuple[float, str]] = [
    (0.0, "idle"),
    (4.3, "idle"),
    (4.8, "raise"),
    (5.85, "t1"),
    (6.9, "t2"),
    (7.95, "t3"),
    (9.0, "t4"),
    (9.85, "idle_end"),
    (10.1, "idle_end"),
    (12.2, "idle_end"),
]


def _draw_leg(c: dict[str, str], uid: str, delay: Any, side: str, cx: float) -> str:
    front = side == "F"
    tr = c["doc07_trouser"] if front else c["doc07_trouser_sh"]
    sh = c["doc07_shoe"]
    out = c["doc07_outline"]

    ankle_svg = (
        f'<path d="M{rig.fmt(cx-2.4)},-3.6L{rig.fmt(cx+2.6)},-3.6'
        f'L{rig.fmt(cx+3.2)},-1.2L{rig.fmt(cx+3.0)},0L{rig.fmt(cx-6.6)},0'
        f'Q{rig.fmt(cx-6.0)},-2.4 {rig.fmt(cx-2.4)},-3.6Z" '
        f'fill="{sh}" stroke="{out}" stroke-width="0.7" stroke-linejoin="round"/>'
    )
    ankle_g = rig.joint(uid, f"ankle{side}", delay, (cx, -3.0), ankle_svg)

    shin_svg = (
        f'<path d="M{rig.fmt(cx-2.8)},-17.2L{rig.fmt(cx+2.8)},-17.2'
        f'L{rig.fmt(cx+2.4)},-3.2L{rig.fmt(cx-2.6)},-3.2Z" '
        f'fill="{tr}" stroke="{out}" stroke-width="0.7" stroke-linejoin="round"/>'
        + ankle_g
    )
    knee_g = rig.joint(uid, f"knee{side}", delay, (cx, -16.8), shin_svg)

    thigh_svg = (
        f'<path d="M{rig.fmt(cx-3.4)},-32.4L{rig.fmt(cx+3.4)},-32.4'
        f'L{rig.fmt(cx+3.0)},-16.2L{rig.fmt(cx-3.0)},-16.2Z" '
        f'fill="{tr}" stroke="{out}" stroke-width="0.7" stroke-linejoin="round"/>'
        + knee_g
    )
    return rig.joint(uid, f"hip{side}", delay, (cx, -31.8), thigh_svg)


def _draw_back_arm(c: dict[str, str], uid: str, delay: Any) -> str:
    jsh = c["doc07_jacket_sh"]
    skin_sh = c["doc07_skin_sh"]
    out = c["doc07_outline"]
    fore = (
        f'<path d="M1.2,-40.6L5.0,-40.2L4.2,-30.8L0.6,-31.2Z" '
        f'fill="{jsh}" stroke="{out}" stroke-width="0.65" stroke-linejoin="round"/>'
        f'<circle cx="2.2" cy="-30.4" r="2.0" fill="{skin_sh}" stroke="{out}" stroke-width="0.55"/>'
    )
    el_g = rig.joint(uid, "elB", delay, (3.0, -40.0), fore)
    upper = (
        f'<path d="M0.8,-50.6L5.6,-49.8L5.2,-39.8L1.2,-40.2Z" '
        f'fill="{jsh}" stroke="{out}" stroke-width="0.65" stroke-linejoin="round"/>'
        + el_g
    )
    return rig.joint(uid, "shB", delay, (3.2, -49.5), upper)


def _draw_umbrella(c: dict[str, str], uid: str, delay: Any) -> str:
    umb = c["doc07_umb"]
    hi = c["doc07_umb_hi"]
    qcol = c["doc07_q"]
    qhi = c["doc07_q_hi"]
    out = c["doc07_outline"]
    # Pivot placed right at hand grip (-6.0, -32.2) for clean baton-style spin!
    inner = (
        # Slender shaft + furled canopy extending forward-down (-x, +y)
        f'<path d="M-6.0,-32.2L-17.8,-22.2" stroke="{out}" stroke-width="1.3" stroke-linecap="round"/>'
        f'<path d="M-7.2,-31.2L-17.8,-22.2L-16.4,-20.2L-5.8,-29.2Z" '
        f'fill="{umb}" stroke="{out}" stroke-width="0.65" stroke-linejoin="round"/>'
        f'<line x1="-7.6" y1="-30.4" x2="-16.2" y2="-23.0" stroke="{hi}" stroke-width="0.6"/>'
        # Metal ferrule tip
        f'<line x1="-17.8" y1="-22.2" x2="-20.2" y2="-20.2" stroke="{hi}" stroke-width="1.0" stroke-linecap="round"/>'
        # Iconic bright RED '?' hook handle pointing forward-up from grip (clear of elbow!)
        f'<path d="M-6.0,-32.2L-8.8,-36.0Q-10.2,-39.4 -7.4,-41.2Q-4.6,-42.6 -3.8,-39.4" '
        f'fill="none" stroke="{out}" stroke-width="2.7" stroke-linecap="round"/>'
        f'<path d="M-6.0,-32.2L-8.8,-36.0Q-10.2,-39.4 -7.4,-41.2Q-4.6,-42.6 -3.8,-39.4" '
        f'fill="none" stroke="{qcol}" stroke-width="1.7" stroke-linecap="round"/>'
        f'<circle cx="-3.8" cy="-39.4" r="0.6" fill="{qhi}"/>'
    )
    return rig.joint(uid, "umbrella", delay, (-6.0, -32.2), inner)


def _draw_front_arm(c: dict[str, str], uid: str, delay: Any) -> str:
    j = c["doc07_jacket"]
    jhi = c["doc07_jacket_hi"]
    skin = c["doc07_skin"]
    out = c["doc07_outline"]
    umb_g = _draw_umbrella(c, uid, delay)
    fore = (
        f'<path d="M-3.6,-40.6L0.4,-39.8L-4.4,-31.4L-7.6,-33.2Z" '
        f'fill="{j}" stroke="{out}" stroke-width="0.7" stroke-linejoin="round"/>'
        f'<line x1="-3.4" y1="-39.8" x2="-6.6" y2="-33.6" stroke="{jhi}" stroke-width="0.7"/>'
        + umb_g
        + f'<circle cx="-6.0" cy="-32.2" r="2.1" fill="{skin}" stroke="{out}" stroke-width="0.6"/>'
    )
    el_g = rig.joint(uid, "elF", delay, (-1.6, -39.8), fore)
    upper = (
        f'<path d="M-4.6,-50.6L0.6,-49.8L0.2,-39.4L-4.2,-39.6Z" '
        f'fill="{j}" stroke="{out}" stroke-width="0.7" stroke-linejoin="round"/>'
        f'<line x1="-3.6" y1="-49.0" x2="-3.4" y2="-40.8" stroke="{jhi}" stroke-width="0.75"/>'
        + el_g
    )
    return rig.joint(uid, "shF", delay, (-2.0, -49.5), upper)


def _draw_head(c: dict[str, str], uid: str, delay: Any) -> str:
    skin = c["doc07_skin"]
    skin_sh = c["doc07_skin_sh"]
    hair = c["doc07_hair"]
    hat = c["doc07_hat"]
    hat_sh = c["doc07_hat_sh"]
    band = c["doc07_band"]
    bacc = c["doc07_band_acc"]
    out = c["doc07_outline"]

    inner = (
        # Neck
        f'<rect x="-2.4" y="-53.6" width="4.6" height="4.4" fill="{skin_sh}" stroke="{out}" stroke-width="0.55"/>'
        # Face profile
        f'<path d="M-5.2,-60.4Q-5.4,-53.6 -0.2,-52.8Q5.0,-52.8 5.2,-59.8Z" '
        f'fill="{skin}" stroke="{out}" stroke-width="0.75"/>'
        # Hair peeking beneath hat
        f'<path d="M1.6,-60.6L5.8,-60.4Q6.0,-56.4 4.2,-54.2L2.4,-55.8Z" fill="{hair}"/>'
        # Lively eye, subtle nose & knowing smile
        f'<circle cx="-2.8" cy="-57.6" r="0.85" fill="{out}"/>'
        f'<path d="M-5.1,-56.6Q-6.0,-55.8 -4.9,-55.2" fill="{skin}" stroke="{skin_sh}" stroke-width="0.55" stroke-linecap="round"/>'
        f'<path d="M-4.4,-53.8Q-2.4,-53.0 -1.2,-54.0" fill="none" stroke="{out}" stroke-width="0.6" stroke-linecap="round"/>'
        # Straw panama hat crown & jaunty brim (top at y=-67)
        f'<path d="M-9.6,-59.8Q-0.4,-62.4 9.2,-59.6Q-0.4,-57.8 -9.6,-59.8Z" '
        f'fill="{hat}" stroke="{out}" stroke-width="0.75" stroke-linejoin="round"/>'
        f'<path d="M-5.4,-60.4L-4.4,-66.2Q-0.2,-67.6 4.4,-66.0L5.4,-60.2Z" '
        f'fill="{hat}" stroke="{out}" stroke-width="0.75" stroke-linejoin="round"/>'
        f'<path d="M1.8,-66.6L4.4,-66.0L5.4,-60.2L1.6,-60.2Z" fill="{hat_sh}" opacity="0.55"/>'
        # Burgundy paisley hatband with subtle teal dots
        f'<path d="M-5.3,-60.6L5.3,-60.4L5.0,-62.4L-5.0,-62.6Z" fill="{band}" stroke="{out}" stroke-width="0.45"/>'
        f'<path d="M-3.6,-61.6L-2.6,-61.6M-0.4,-61.5L0.6,-61.5M2.8,-61.4L3.8,-61.4" '
        f'stroke="{bacc}" stroke-width="0.9" stroke-linecap="round"/>'
    )
    return rig.joint(uid, "head", delay, (0.0, -52.4), inner)


def _draw_torso(c: dict[str, str], uid: str, delay: Any, head_g: str) -> str:
    j = c["doc07_jacket"]
    jhi = c["doc07_jacket_hi"]
    jsh = c["doc07_jacket_sh"]
    vest = c["doc07_vest"]
    qcol = c["doc07_q"]
    qhi = c["doc07_q_hi"]
    out = c["doc07_outline"]

    inner = (
        # Cream jacket body & lower hem
        f'<path d="M-6.4,-51.0Q-0.2,-52.6 6.2,-50.6L7.4,-29.2L-6.6,-29.4Z" '
        f'fill="{j}" stroke="{out}" stroke-width="0.75" stroke-linejoin="round"/>'
        f'<path d="M2.2,-51.2L6.2,-50.6L7.4,-29.2L2.4,-29.2Z" fill="{jsh}" opacity="0.55"/>'
        # Pullover sweater V-front with bright red '?' motif!
        f'<path d="M-3.4,-51.0L0.8,-50.8L0.2,-33.8L-4.0,-34.0Z" '
        f'fill="{vest}" stroke="{out}" stroke-width="0.5"/>'
        # Iconic bold red '?' on pullover chest
        f'<path d="M-3.0,-46.4Q-3.2,-48.2 -1.6,-48.2Q-0.2,-48.2 -0.3,-46.6'
        f'Q-0.4,-45.6 -1.6,-45.2L-1.6,-44.0" '
        f'fill="none" stroke="{qcol}" stroke-width="1.25" stroke-linecap="round"/>'
        f'<circle cx="-1.6" cy="-42.3" r="0.65" fill="{qcol}"/>'
        # Jacket lapels & handkerchief pocket square
        f'<path d="M-5.4,-50.6L-3.6,-42.2M1.8,-50.4L0.4,-42.0" fill="none" stroke="{jsh}" stroke-width="0.8"/>'
        f'<path d="M-5.8,-44.2L-4.4,-44.2" stroke="{qhi}" stroke-width="1.0"/>'
        # Front highlight rim
        f'<line x1="-5.6" y1="-49.4" x2="-5.8" y2="-31.2" stroke="{jhi}" stroke-width="0.85"/>'
        # Jacket button
        f'<circle cx="-4.0" cy="-36.4" r="0.6" fill="{jsh}"/>'
        + head_g
    )
    return rig.joint(uid, "torso", delay, (0.0, -32.2), inner)


def draw(c: dict[str, str], uid: str, delay: Any = 0, **kwargs: Any) -> tuple[str, str]:
    """Render the Seventh Doctor with walk cycle and multi-turn umbrella twirl."""
    safe_uid = rig.slug(uid)
    walk_intervals = kwargs.get("walk_intervals")
    if walk_intervals is None:
        walk_intervals = []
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

    body_svg = rig.joint(
        safe_uid, "body", delay, (0.0, 0.0),
        leg_b + arm_b + torso_g + leg_f + arm_f,
    )
    svg = f'<g class="sp-{safe_uid}">{rig.shadow(rx=12.5, ry=2.3, opacity=0.22)}{body_svg}</g>'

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

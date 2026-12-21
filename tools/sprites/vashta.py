"""Vashta Nerada sprite module for the Doctor Who theme.

Local coordinates: origin (0, 0) = boots bottom-centre, facing -x, ~72 units tall.
Bulky bright orange library spacesuit with TWO distinct dark ground shadows
beneath/beside the suit. Uses rig.actor_css ("stomp" gait) and flashes the dark
helmet visor to a glowing pale-white skull during 5.8..7.2s & 11.0..14.2s.
"""

from __future__ import annotations

from typing import Any

try:
    from .. import rig
except ImportError:  # pragma: no cover - direct import fallback
    import rig  # type: ignore[no-redef]

HEIGHT = 72.0
GAIT = "stomp"

COLORS: dict[str, dict[str, str]] = {
    "dark": {
        "vashta_suit": "#e86f24",
        "vashta_suit_hi": "#ff994d",
        "vashta_suit_sh": "#a64512",
        "vashta_ring": "#c8d1de",
        "vashta_pack": "#4a5363",
        "vashta_visor": "#18202c",
        "vashta_glint": "#5c7699",
        "vashta_skull": "#f2f5fa",
        "vashta_boot": "#262c38",
        "vashta_outline": "#131720",
    },
    "light": {
        "vashta_suit": "#d45c14",
        "vashta_suit_hi": "#f28133",
        "vashta_suit_sh": "#91380a",
        "vashta_ring": "#adb6c4",
        "vashta_pack": "#3c4452",
        "vashta_visor": "#141a24",
        "vashta_glint": "#4e6787",
        "vashta_skull": "#ffffff",
        "vashta_boot": "#1f242e",
        "vashta_outline": "#141820",
    },
}

POSES: dict[str, dict[str, Any]] = {
    "dark": {"skull": {"o": 0.0}},
    "flash": {"skull": {"o": 1.0}},
}

ACTION_SEQ: list[tuple[float, str]] = [
    (0.0, "dark"),
    (5.75, "dark"),
    (5.85, "flash"),
    (7.15, "flash"),
    (7.25, "dark"),
    (10.95, "dark"),
    (11.05, "flash"),
    (14.15, "flash"),
    (14.25, "dark"),
]


def _draw_leg(c: dict[str, str], uid: str, delay: Any, side: str, cx: float) -> str:
    front = side == "F"
    su = c["vashta_suit"] if front else c["vashta_suit_sh"]
    hi = c["vashta_suit_hi"] if front else c["vashta_suit"]
    rg = c["vashta_ring"]
    bt = c["vashta_boot"]
    out = c["vashta_outline"]

    ankle_svg = (
        f'<path d="M{rig.fmt(cx-3.2)},-4.8L{rig.fmt(cx+3.4)},-4.8'
        f'L{rig.fmt(cx+4.0)},-1.4L{rig.fmt(cx+3.8)},0L{rig.fmt(cx-7.8)},0'
        f'Q{rig.fmt(cx-7.2)},-3.2 {rig.fmt(cx-3.2)},-4.8Z" '
        f'fill="{bt}" stroke="{out}" stroke-width="0.75" stroke-linejoin="round"/>'
    )
    ankle_g = rig.joint(uid, f"ankle{side}", delay, (cx, -3.0), ankle_svg)

    shin_svg = (
        f'<path d="M{rig.fmt(cx-3.8)},-18.8L{rig.fmt(cx+3.8)},-18.8'
        f'L{rig.fmt(cx+3.4)},-3.6L{rig.fmt(cx-3.4)},-3.6Z" '
        f'fill="{su}" stroke="{out}" stroke-width="0.75" stroke-linejoin="round"/>'
        f'<line x1="{rig.fmt(cx-3.6)}" y1="-16.2" x2="{rig.fmt(cx+3.6)}" y2="-16.2" stroke="{rg}" stroke-width="1.3"/>'
        f'<line x1="{rig.fmt(cx-2.6)}" y1="-14.4" x2="{rig.fmt(cx-2.4)}" y2="-5.2" stroke="{hi}" stroke-width="0.8"/>'
        + ankle_g
    )
    knee_g = rig.joint(uid, f"knee{side}", delay, (cx, -18.2), shin_svg)

    thigh_svg = (
        f'<path d="M{rig.fmt(cx-4.4)},-33.8L{rig.fmt(cx+4.4)},-33.8'
        f'L{rig.fmt(cx+4.0)},-17.8L{rig.fmt(cx-4.0)},-17.8Z" '
        f'fill="{su}" stroke="{out}" stroke-width="0.75" stroke-linejoin="round"/>'
        + knee_g
    )
    return rig.joint(uid, f"hip{side}", delay, (cx, -33.2), thigh_svg)


def _draw_arm(c: dict[str, str], uid: str, delay: Any, side: str) -> str:
    front = side == "F"
    su = c["vashta_suit"] if front else c["vashta_suit_sh"]
    hi = c["vashta_suit_hi"] if front else c["vashta_suit"]
    rg = c["vashta_ring"]
    bt = c["vashta_boot"]
    out = c["vashta_outline"]
    cx = -2.0 if front else 3.8

    fore = (
        f'<path d="M{rig.fmt(cx-2.6)},-42.4L{rig.fmt(cx+2.6)},-42.0L{rig.fmt(cx+1.6)},-31.8L{rig.fmt(cx-3.2)},-32.2Z" '
        f'fill="{su}" stroke="{out}" stroke-width="0.7" stroke-linejoin="round"/>'
        f'<line x1="{rig.fmt(cx-2.6)}" y1="-35.4" x2="{rig.fmt(cx+1.8)}" y2="-35.0" stroke="{rg}" stroke-width="1.2"/>'
        f'<circle cx="{rig.fmt(cx-0.8)}" cy="-31.4" r="2.5" fill="{bt}" stroke="{out}" stroke-width="0.6"/>'
    )
    el_g = rig.joint(uid, f"el{side}", delay, (cx, -41.8), fore)
    upper = (
        f'<path d="M{rig.fmt(cx-3.2)},-54.4L{rig.fmt(cx+3.2)},-53.8L{rig.fmt(cx+2.6)},-41.4L{rig.fmt(cx-2.8)},-41.6Z" '
        f'fill="{su}" stroke="{out}" stroke-width="0.7" stroke-linejoin="round"/>'
        + (f'<line x1="{rig.fmt(cx-2.2)}" y1="-52.2" x2="{rig.fmt(cx-2.0)}" y2="-43.2" stroke="{hi}" stroke-width="0.85"/>' if front else "")
        + el_g
    )
    return rig.joint(uid, f"sh{side}", delay, (cx, -53.4), upper)


def _draw_head(c: dict[str, str], uid: str, delay: Any) -> str:
    su = c["vashta_suit"]
    hi = c["vashta_suit_hi"]
    rg = c["vashta_ring"]
    vis = c["vashta_visor"]
    gl = c["vashta_glint"]
    skl = c["vashta_skull"]
    out = c["vashta_outline"]

    # Glowing white grinning skull flashing inside the helmet visor!
    skull_svg = (
        f'<path d="M-7.2,-64.2Q-4.0,-67.2 -0.8,-63.8Q-0.6,-59.8 -2.8,-58.6'
        f'L-6.0,-58.6Q-7.8,-60.4 -7.2,-64.2Z" fill="{skl}"/>'
        f'<circle cx="-5.6" cy="-62.4" r="1.25" fill="{vis}"/>'
        f'<circle cx="-2.8" cy="-62.4" r="1.1" fill="{vis}"/>'
        f'<path d="M-5.8,-59.8L-2.6,-59.8" stroke="{vis}" stroke-width="0.9" stroke-dasharray="0.9,0.6"/>'
    )
    skull_g = rig.joint(uid, "skull", delay, (-4.0, -61.8), skull_svg)

    inner = (
        # Neck seal ring
        f'<rect x="-6.6" y="-56.0" width="13.6" height="3.2" rx="1.2" fill="{rg}" stroke="{out}" stroke-width="0.7"/>'
        # Bulky orange spacesuit helmet dome (top at y=-72)
        f'<ellipse cx="0.2" cy="-63.6" rx="9.4" ry="8.4" fill="{su}" stroke="{out}" stroke-width="0.85"/>'
        f'<path d="M-6.4,-68.8Q-2.2,-71.6 3.6,-70.4" fill="none" stroke="{hi}" stroke-width="1.2" stroke-linecap="round"/>'
        # Dark reflective helmet visor
        f'<path d="M-8.6,-63.6Q-8.2,-68.0 -2.6,-67.6Q1.4,-67.2 1.2,-62.2Q0.8,-57.8 -4.4,-57.8Q-8.2,-58.2 -8.6,-63.6Z" '
        f'fill="{vis}" stroke="{rg}" stroke-width="1.15"/>'
        f'<path d="M-7.2,-65.6Q-5.4,-67.0 -3.2,-66.8" fill="none" stroke="{gl}" stroke-width="1.0" stroke-linecap="round"/>'
        + skull_g
    )
    return rig.joint(uid, "head", delay, (0.0, -54.8), inner)


def _draw_torso(c: dict[str, str], uid: str, delay: Any, head_g: str) -> str:
    su = c["vashta_suit"]
    hi = c["vashta_suit_hi"]
    sh = c["vashta_suit_sh"]
    rg = c["vashta_ring"]
    pk = c["vashta_pack"]
    out = c["vashta_outline"]

    inner = (
        # Bulky oxygen backpack tank
        f'<rect x="5.4" y="-54.4" width="6.2" height="19.6" rx="2.0" fill="{pk}" stroke="{out}" stroke-width="0.8"/>'
        # Orange pressure suit torso
        f'<path d="M-8.2,-54.2Q0.2,-56.4 8.2,-54.0L8.6,-32.4L-7.8,-32.6Z" '
        f'fill="{su}" stroke="{out}" stroke-width="0.85" stroke-linejoin="round"/>'
        f'<path d="M2.6,-54.6L8.2,-54.0L8.6,-32.4L2.8,-32.4Z" fill="{sh}" opacity="0.6"/>'
        f'<line x1="-6.8" y1="-52.2" x2="-6.8" y2="-34.4" stroke="{hi}" stroke-width="1.1"/>'
        # Chest control pack + ribbed waist belt
        f'<rect x="-6.4" y="-49.0" width="7.8" height="6.8" rx="1.0" fill="{pk}" stroke="{rg}" stroke-width="0.7"/>'
        f'<circle cx="-4.2" cy="-45.6" r="1.0" fill="{hi}"/>'
        f'<circle cx="-1.2" cy="-45.6" r="0.9" fill="{rg}"/>'
        f'<rect x="-8.0" y="-35.4" width="16.8" height="3.2" rx="1.0" fill="{rg}" stroke="{out}" stroke-width="0.7"/>'
        + head_g
    )
    return rig.joint(uid, "torso", delay, (0.0, -33.2), inner)


def draw(c: dict[str, str], uid: str, delay: Any = 0, **kwargs: Any) -> tuple[str, str]:
    """Render Vashta Nerada spacesuit with two ground shadows & flashing skull visor."""
    safe_uid = rig.slug(uid)
    walk_intervals = kwargs.get("walk_intervals")
    if walk_intervals is None:
        walk_intervals = []
    action_seq = kwargs.get("action_seq")
    timeline = list(action_seq) if action_seq else list(ACTION_SEQ)
    total_s = float(kwargs.get("total_s") or rig.CYCLE)
    phase = float(kwargs.get("phase") or 0.0)
    step = float(kwargs.get("step") or 0.42)

    leg_b = _draw_leg(c, safe_uid, delay, "B", 2.2)
    arm_b = _draw_arm(c, safe_uid, delay, "B")
    head_g = _draw_head(c, safe_uid, delay)
    torso_g = _draw_torso(c, safe_uid, delay, head_g)
    leg_f = _draw_leg(c, safe_uid, delay, "F", -1.6)
    arm_f = _draw_arm(c, safe_uid, delay, "F")

    body_svg = rig.joint(safe_uid, "body", delay, (0.0, 0.0), leg_b + arm_b + torso_g + leg_f + arm_f)
    # TWO DISTINCT dark ground shadows! ("Hey, who turned out the lights?")
    shadows = (
        rig.shadow(rx=11.0, ry=2.6, opacity=0.48, cx=-5.0, cy=0.0)
        + rig.shadow(rx=11.0, ry=2.6, opacity=0.48, cx=13.5, cy=1.4)
    )
    svg = f'<g class="sp-{safe_uid}">{shadows}{body_svg}</g>'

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

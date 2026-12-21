"""Martian Ice Warrior sprite module for the Doctor Who theme.

Local coordinates: origin (0, 0) = feet bottom-centre, facing -x, ~75 units tall.
Bulky hunched green reptilian armour with turtle-like ribbed carapace, ridged
helmet with glowing eyes, clawed wrist gauntlets, and heavy stomp gait.
During the mid-march pause (6.2..8.8s), raises its front wrist gauntlet and
fires expanding pale-blue sonic rings toward -x (6.5..8.5s).
"""

from __future__ import annotations

from typing import Any

try:
    from .. import rig
except ImportError:  # pragma: no cover - direct import fallback
    import rig  # type: ignore[no-redef]

HEIGHT = 75.0
GAIT = "stomp"

COLORS: dict[str, dict[str, str]] = {
    "dark": {
        "ice_warrior_armor": "#4f7d4c",
        "ice_warrior_hi": "#80b376",
        "ice_warrior_sh": "#2e4d2e",
        "ice_warrior_scale": "#263829",
        "ice_warrior_scale_hi": "#446346",
        "ice_warrior_eye": "#ffe066",
        "ice_warrior_claw": "#d8d1bc",
        "ice_warrior_sonic": "#9de8ff",
        "ice_warrior_sonic_hi": "#e6fbff",
        "ice_warrior_outline": "#111f13",
    },
    "light": {
        "ice_warrior_armor": "#3c633b",
        "ice_warrior_hi": "#62945a",
        "ice_warrior_sh": "#223b23",
        "ice_warrior_scale": "#1d2b1f",
        "ice_warrior_scale_hi": "#344d37",
        "ice_warrior_eye": "#e09f0b",
        "ice_warrior_claw": "#bdb59c",
        "ice_warrior_sonic": "#0d8ec7",
        "ice_warrior_sonic_hi": "#5bd0fa",
        "ice_warrior_outline": "#111c12",
    },
}

POSES: dict[str, dict[str, Any]] = {
    "idle": {
        "torso": -4.0,
        "head": 4.0,
        "shF": 0.0,
        "elF": 16.0,
        "shB": 0.0,
        "elB": 14.0,
        "ring1": {"tx": 0.0, "ty": 0.0, "sx": 0.3, "sy": 0.3, "o": 0.0},
        "ring2": {"tx": 0.0, "ty": 0.0, "sx": 0.3, "sy": 0.3, "o": 0.0},
        "ring3": {"tx": 0.0, "ty": 0.0, "sx": 0.3, "sy": 0.3, "o": 0.0},
    },
    "raise": {
        "torso": -2.0,
        "head": 2.0,
        "shF": 78.0,
        "elF": 12.0,
        "shB": -10.0,
        "elB": 18.0,
        "ring1": {"tx": 0.0, "ty": 0.0, "sx": 0.35, "sy": 0.35, "o": 0.0},
        "ring2": {"tx": 0.0, "ty": 0.0, "sx": 0.35, "sy": 0.35, "o": 0.0},
        "ring3": {"tx": 0.0, "ty": 0.0, "sx": 0.35, "sy": 0.35, "o": 0.0},
    },
    "fire1": {
        "torso": -3.0,
        "head": 3.0,
        "shF": 78.0,
        "elF": 12.0,
        "shB": -12.0,
        "elB": 20.0,
        "ring1": {"tx": 0.0, "ty": 8.0, "sx": 0.85, "sy": 0.75, "o": 0.95},
        "ring2": {"tx": 0.0, "ty": 2.0, "sx": 0.4, "sy": 0.4, "o": 0.0},
        "ring3": {"tx": 0.0, "ty": 0.0, "sx": 0.35, "sy": 0.35, "o": 0.0},
    },
    "fire2": {
        "torso": -4.0,
        "head": 3.0,
        "shF": 76.0,
        "elF": 14.0,
        "shB": -12.0,
        "elB": 20.0,
        "ring1": {"tx": 0.0, "ty": 24.0, "sx": 1.65, "sy": 1.35, "o": 0.5},
        "ring2": {"tx": 0.0, "ty": 10.0, "sx": 0.95, "sy": 0.8, "o": 0.95},
        "ring3": {"tx": 0.0, "ty": 2.0, "sx": 0.45, "sy": 0.4, "o": 0.0},
    },
    "fire3": {
        "torso": -4.0,
        "head": 3.0,
        "shF": 78.0,
        "elF": 12.0,
        "shB": -11.0,
        "elB": 19.0,
        "ring1": {"tx": 0.0, "ty": 34.0, "sx": 2.2, "sy": 1.7, "o": 0.0},
        "ring2": {"tx": 0.0, "ty": 24.0, "sx": 1.7, "sy": 1.35, "o": 0.5},
        "ring3": {"tx": 0.0, "ty": 11.0, "sx": 1.0, "sy": 0.85, "o": 0.95},
    },
    "fire4": {
        "torso": -3.0,
        "head": 2.0,
        "shF": 76.0,
        "elF": 14.0,
        "shB": -10.0,
        "elB": 18.0,
        "ring1": {"tx": 0.0, "ty": 0.0, "sx": 0.35, "sy": 0.35, "o": 0.0},
        "ring2": {"tx": 0.0, "ty": 34.0, "sx": 2.2, "sy": 1.7, "o": 0.0},
        "ring3": {"tx": 0.0, "ty": 26.0, "sx": 1.85, "sy": 1.45, "o": 0.35},
    },
}

ACTION_SEQ: list[tuple[float, str]] = [
    (0.0, "idle"),
    (6.2, "idle"),
    (6.48, "raise"),
    (6.72, "fire1"),
    (7.05, "fire2"),
    (7.38, "fire3"),
    (7.72, "fire1"),
    (8.05, "fire2"),
    (8.38, "fire4"),
    (8.62, "raise"),
    (8.8, "idle"),
]


def _draw_claws(c: dict[str, str], x: float, y: float, s: float = 1.0) -> str:
    claw = c["ice_warrior_claw"]
    out = c["ice_warrior_outline"]
    f = rig.fmt
    return (
        f'<path d="M{f(x-2*s)},{f(y)}l{f(-1.8*s)},{f(3.4*s)}l{f(1.8*s)},{f(-1.4*s)}z'
        f'M{f(x)},{f(y+0.3*s)}l{f(-1.4*s)},{f(4.2*s)}l{f(2*s)},{f(-2*s)}z'
        f'M{f(x+2*s)},{f(y)}l{f(-0.6*s)},{f(3.4*s)}l{f(1.8*s)},{f(-1.6*s)}z" '
        f'fill="{claw}" stroke="{out}" stroke-width=".4"/>'
    )


def _draw_leg(c: dict[str, str], uid: str, delay: Any, side: str, hx: float) -> str:
    front = side == "F"
    arm = c["ice_warrior_armor"] if front else c["ice_warrior_sh"]
    hi = c["ice_warrior_hi"] if front else c["ice_warrior_armor"]
    sh = c["ice_warrior_sh"] if front else c["ice_warrior_scale"]
    sc = c["ice_warrior_scale"]
    claw = c["ice_warrior_claw"]
    out = c["ice_warrior_outline"]
    f = rig.fmt

    foot = (
        f'<path d="M{f(hx-3.4)},-5h6.8l1.2,3.4V0h-11.8v-1.8Q{f(hx-6.8)},-3.8 {f(hx-3.4)},-5Z" '
        f'fill="{arm}" stroke="{out}" stroke-width=".7"/>'
        f'<path d="M{f(hx-7.6)},-.4l-2.2,.4l2.4-1.6zM{f(hx-6.4)},-1.9h-2l2.4-1.2z" '
        f'fill="{claw}" stroke="{out}" stroke-width=".4"/>'
        f'<path d="M{f(hx-6.4)},-2.2Q{f(hx-5)},-3.8 {f(hx-3)},-4.3" fill="none" stroke="{hi}" stroke-width=".8"/>'
    )
    ankle_g = rig.joint(uid, f"ankle{side}", delay, (hx, -3.5), foot)

    shin = (
        f'<path d="M{f(hx-4.2)},-18h8.4l-.8,14.2h-6.8z" fill="{arm}" stroke="{out}" stroke-width=".7"/>'
        f'<path d="M{f(hx-4.8)},-18.8q4.4-1.4 8.6,.2l-.6,4.2q-4,.8-8-.2z" fill="{hi}" stroke="{out}" stroke-width=".6"/>'
        f'<path d="M{f(hx-3.6)},-10.2h7.2" stroke="{sh}" stroke-width="1.2"/>'
        f'<path d="M{f(hx-2.8)},-13.6l.2,8.2" stroke="{hi}" stroke-width=".9"/>'
        + ankle_g
    )
    knee_g = rig.joint(uid, f"knee{side}", delay, (hx, -17.0), shin)

    thigh = (
        f'<path d="M{f(hx-5)},-34h10l-.8,17.2h-8.4z" fill="{arm}" stroke="{out}" stroke-width=".7"/>'
        f'<ellipse cx="{f(hx)}" cy="-17.5" rx="4.2" ry="1.8" fill="{sc}"/>'
        f'<path d="M{f(hx-4.2)},-26h8.4" stroke="{sh}" stroke-width="1.1"/>'
        f'<path d="M{f(hx-3.8)},-32l.4,12.5" stroke="{hi}" stroke-width="1"/>'
        + knee_g
    )
    return rig.joint(uid, f"hip{side}", delay, (hx, -33.0), thigh)


def _draw_back_arm(c: dict[str, str], uid: str, delay: Any) -> str:
    sh = c["ice_warrior_sh"]
    arm = c["ice_warrior_armor"]
    sc = c["ice_warrior_scale"]
    out = c["ice_warrior_outline"]

    fore = (
        f'<path d="M1.2,-40.6h6.4l-1,11h-4.8z" fill="{sh}" stroke="{out}" stroke-width=".7"/>'
        f'<rect x="1" y="-34.4" width="6" height="4.8" rx="1" fill="{sc}" stroke="{out}" stroke-width=".6"/>'
        + _draw_claws(c, 3.8, -29.8, 0.9)
    )
    el_g = rig.joint(uid, "elB", delay, (4.4, -40.0), fore)

    upper = (
        f'<path d="M.8,-53l7.6,.8l-.8,13.6h-6.4z" fill="{sh}" stroke="{out}" stroke-width=".7"/>'
        f'<path d="M.4,-54q6.4-2 10,3.6l-3,3.8l-6.6-1.8z" fill="{arm}" stroke="{out}" stroke-width=".7"/>'
        + el_g
    )
    return rig.joint(uid, "shB", delay, (4.2, -52.0), upper)


def _draw_sonic_ring(c: dict[str, str], uid: str, delay: Any, name: str, cx: float, cy: float) -> str:
    sn = c["ice_warrior_sonic"]
    hi = c["ice_warrior_sonic_hi"]
    # Elliptical arc perpendicular to local +y (world -x when arm aims forward)
    inner = (
        f'<ellipse cx="{rig.fmt(cx)}" cy="{rig.fmt(cy)}" rx="6.8" ry="2.1" fill="none" stroke="{sn}" stroke-width="2.4" opacity=".92"/>'
        f'<ellipse cx="{rig.fmt(cx)}" cy="{rig.fmt(cy)}" rx="6.8" ry="2.1" fill="none" stroke="{hi}" stroke-width=".9"/>'
    )
    return rig.joint(uid, name, delay, (cx, cy), inner)


def _draw_front_arm(c: dict[str, str], uid: str, delay: Any) -> str:
    arm = c["ice_warrior_armor"]
    hi = c["ice_warrior_hi"]
    sh = c["ice_warrior_sh"]
    sc = c["ice_warrior_scale"]
    sn = c["ice_warrior_sonic"]
    out = c["ice_warrior_outline"]

    rings = (
        _draw_sonic_ring(c, uid, delay, "ring1", -2.0, -28.0)
        + _draw_sonic_ring(c, uid, delay, "ring2", -2.0, -28.0)
        + _draw_sonic_ring(c, uid, delay, "ring3", -2.0, -28.0)
    )

    fore = (
        f'<circle cx="-2" cy="-40" r="3.4" fill="{sc}" stroke="{out}" stroke-width=".5"/>'
        f'<path d="M-5.8,-40h7.6l-1.2,10.8h-5.2z" fill="{arm}" stroke="{out}" stroke-width=".7"/>'
        f'<path d="M-5.2,-38.8l.4,8.6" stroke="{hi}" stroke-width="1"/>'
        f'<path d="M-5.2,-36.2h6.4M-5,-33.4h6" stroke="{sh}" stroke-width=".9"/>'
        f'<rect x="-4.4" y="-30.4" width="4.8" height="2.2" rx=".6" fill="{sc}" stroke="{out}" stroke-width=".5"/>'
        f'<circle cx="-2" cy="-28.6" r="1.2" fill="{sn}"/>'
        + _draw_claws(c, -2.0, -28.6, 1.05)
        + rings
    )
    el_g = rig.joint(uid, "elF", delay, (-2.0, -40.0), fore)

    upper = (
        f'<path d="M-5.8,-52.6h7.8l-.8,12.8h-6.4z" fill="{arm}" stroke="{out}" stroke-width=".7"/>'
        f'<path d="M-4.6,-50.4l.4,9.2" stroke="{hi}" stroke-width="1"/>'
        f'<path d="M-8.8,-48.4q.4-8.6 7.4-8.6q6.8,0 7.2,7.6q-7,2.8-14.6,1z" fill="{arm}" stroke="{out}" stroke-width=".8"/>'
        f'<path d="M-7.2,-50.6q1.8-4.8 5.6-5.2" fill="none" stroke="{hi}" stroke-width="1.1"/>'
        f'<path d="M-5.4,-52.8q4.6,0 9.4,2.8M-6.4,-49.8q4.8-.6 10.6,1.4" fill="none" stroke="{sh}" stroke-width=".9"/>'
        + el_g
    )
    return rig.joint(uid, "shF", delay, (-2.0, -52.0), upper)


def _draw_head(c: dict[str, str], uid: str, delay: Any) -> str:
    arm = c["ice_warrior_armor"]
    hi = c["ice_warrior_hi"]
    sh = c["ice_warrior_sh"]
    sc = c["ice_warrior_scale"]
    sc_hi = c["ice_warrior_scale_hi"]
    eye = c["ice_warrior_eye"]
    out = c["ice_warrior_outline"]

    head = (
        f'<rect x="-5.4" y="-58.6" width="10.4" height="5.4" rx="1" fill="{sc}" stroke="{out}" stroke-width=".6"/>'
        f'<path d="M-4.8,-56.4h9.2M-4.8,-54.6h9.2" stroke="{sc_hi}" stroke-width=".7"/>'
        f'<path d="M-9.6,-60.4Q-10.2,-69.8 -2.8,-74.2Q5.8,-75.6 9.8,-66.8Q11.2,-60.8 7.8,-56.8H-5.6Q-8.2,-57.6 -9.6,-60.4Z" fill="{arm}" stroke="{out}" stroke-width=".8"/>'
        f'<path d="M2.2,-72.6Q8.2,-69.8 9.2,-63.2Q9.6,-59 6.8,-57.2H1.6Q3.8,-64.2 2.2,-72.6Z" fill="{sh}" opacity=".68"/>'
        f'<path d="M-7.8,-68.8Q-1.8,-73.2 5.4,-70M-8.8,-65.6Q-1.8,-69.8 7.2,-66.4M-8.6,-62.4Q-1.2,-65.8 8,-62.6" fill="none" stroke="{sh}" stroke-width="1.2"/>'
        f'<path d="M-7.2,-69.8Q-2,-73.6 3.6,-71.6M-8.2,-66.6Q-2.2,-70.2 5,-68" fill="none" stroke="{hi}" stroke-width=".9"/>'
        f'<path d="M-9.4,-64.8h5.2l.6,6.2h-5.4Q-11,-61.6 -9.4,-64.8Z" fill="{sc}" stroke="{out}" stroke-width=".6"/>'
        f'<ellipse cx="-7.6" cy="-62.6" rx="1.6" ry=".95" fill="{eye}"/>'
        f'<path d="M-9.2,-60h4.2" stroke="{sc_hi}" stroke-width=".7"/>'
        f'<path d="M-9.6,-58.6l4.6,.4l1.2,1.6h-4.6z" fill="{arm}" stroke="{out}" stroke-width=".5"/>'
    )
    return rig.joint(uid, "head", delay, (-1.0, -56.4), head)


def _draw_torso(c: dict[str, str], uid: str, delay: Any, head_g: str) -> str:
    arm = c["ice_warrior_armor"]
    hi = c["ice_warrior_hi"]
    sh = c["ice_warrior_sh"]
    sc = c["ice_warrior_scale"]
    out = c["ice_warrior_outline"]

    torso = (
        f'<path d="M3.2,-58Q15,-58 16.6,-44.8Q15.8,-35.6 8.2,-33.2L4.2,-34Z" fill="{sh}" stroke="{out}" stroke-width=".8"/>'
        f'<path d="M6.4,-53.8Q12.8,-49.6 14,-42.2M6.2,-48.2Q12,-44.8 13,-38.8" fill="none" stroke="{arm}" stroke-width="1.2"/>'
        f'<path d="M-9.6,-55.4Q-1.2,-58.6 8,-54.8Q11,-44 8.4,-32.6H-8.6Q-11.4,-43.4 -9.6,-55.4Z" fill="{arm}" stroke="{out}" stroke-width=".8"/>'
        f'<path d="M1.8,-55.8L8,-54.6Q10.4,-44 8,-32.6H1.8Z" fill="{sh}" opacity=".62"/>'
        f'<path d="M-8.2,-53.4Q-9.6,-43.8 -7.6,-34.6" fill="none" stroke="{hi}" stroke-width="1.2"/>'
        f'<path d="M-9.6,-49.2Q-.4,-51 9,-48.6M-9.8,-43.4Q-.2,-45 9.2,-42.8M-9.2,-37.8Q0,-39.2 8.8,-37.2" fill="none" stroke="{sh}" stroke-width="1.3"/>'
        f'<path d="M-9,-50.2Q-.8,-51.8 6.8,-50M-9.2,-44.4Q-.6,-45.8 7,-44" fill="none" stroke="{hi}" stroke-width=".7" opacity=".75"/>'
        f'<rect x="-6.6" y="-52.2" width="4.4" height="5.4" rx=".8" fill="{sc}" stroke="{out}" stroke-width=".5"/>'
        f'<path d="M-5.6,-50.4h2.4M-5.6,-48.4h2.4" stroke="{hi}" stroke-width=".6"/>'
        f'<rect x="-9" y="-34.8" width="17.8" height="3.8" rx="1" fill="{sc}" stroke="{out}" stroke-width=".7"/>'
        f'<path d="M-8.4,-31.4l-.8,4.6l5.4-.8l3.6,1.4l4-1.4l4.8,.8l-.8-4.6z" fill="{arm}" stroke="{out}" stroke-width=".7"/>'
        + head_g
    )
    return rig.joint(uid, "torso", delay, (0.0, -33.0), torso)


def draw(c: dict[str, str], uid: str, delay: Any = 0, **kwargs: Any) -> tuple[str, str]:
    """Render an Ice Warrior with heavy hunched march and mid-march sonic rings."""
    safe_uid = rig.slug(uid)
    walk_intervals = kwargs.get("walk_intervals")
    if walk_intervals is None:
        walk_intervals = [(2.0, 6.2), (8.8, 12.4)]
    timeline = kwargs.get("action_seq") or ACTION_SEQ
    total_s = float(kwargs.get("total_s") or rig.CYCLE)
    phase = float(kwargs.get("phase") or 0.0)
    step = float(kwargs.get("step") or 0.44)

    body_inner = (
        _draw_leg(c, safe_uid, delay, "B", 2.8)
        + _draw_back_arm(c, safe_uid, delay)
        + _draw_torso(c, safe_uid, delay, _draw_head(c, safe_uid, delay))
        + _draw_leg(c, safe_uid, delay, "F", -1.8)
        + _draw_front_arm(c, safe_uid, delay)
    )
    body_g = rig.joint(safe_uid, "body", delay, (0.0, 0.0), body_inner)
    svg = f'<g class="sp-{safe_uid}">{rig.shadow(rx=15.5, ry=2.6, opacity=0.26)}{body_g}</g>'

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

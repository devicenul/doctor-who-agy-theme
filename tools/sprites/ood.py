"""Ood sprite module for the Doctor Who theme.

Local coordinates: origin (0, 0) = feet bottom-centre, facing -x, ~70 units tall.
Sleek dark grey/black suit, pale pinkish-grey domed head with hanging facial
tentacles, holding a translator orb on a short cord. Uses rig.gait_css for a
slow deliberate march and rig.pose_css(..., timing="steps(1,end)") so the eyes
and translator orb snap instantaneously from white to glowing red at t=7.5s.
"""

from __future__ import annotations

from typing import Any

try:
    from .. import rig
except ImportError:  # pragma: no cover - direct import fallback
    import rig  # type: ignore[no-redef]

HEIGHT = 70.0
GAIT = "stiff"

COLORS: dict[str, dict[str, str]] = {
    "dark": {
        "ood_suit": "#2e3442",
        "ood_suit_hi": "#545f75",
        "ood_suit_sh": "#1a1e29",
        "ood_skin": "#cfb2b0",
        "ood_skin_hi": "#ead3d0",
        "ood_skin_sh": "#9e7d7b",
        "ood_cord": "#6f7a91",
        "ood_calm": "#f0f7ff",
        "ood_calm_halo": "#9fd8ff",
        "ood_red": "#ff3344",
        "ood_red_core": "#ffb3b8",
        "ood_outline": "#10141f",
    },
    "light": {
        "ood_suit": "#252a36",
        "ood_suit_hi": "#485266",
        "ood_suit_sh": "#151821",
        "ood_skin": "#c2a09d",
        "ood_skin_hi": "#e0c5c2",
        "ood_skin_sh": "#8c6966",
        "ood_cord": "#495266",
        "ood_calm": "#f5fbff",
        "ood_calm_halo": "#5c8fb8",
        "ood_red": "#d91428",
        "ood_red_core": "#ff8f99",
        "ood_outline": "#12151f",
    },
}

SNAP_POSES: dict[str, dict[str, dict[str, float]]] = {
    "calm": {
        "calm": {"o": 1.0},
        "red": {"o": 0.0},
    },
    "red": {
        "calm": {"o": 0.0},
        "red": {"o": 1.0},
    },
}

SNAP_SEQ: list[tuple[float, str]] = [
    (0.0, "calm"),
    (7.5, "red"),
    (16.2, "red"),
]


def _draw_leg(c: dict[str, str], uid: str, delay: Any, side: str, hx: float) -> str:
    front = side == "F"
    suit = c["ood_suit"] if front else c["ood_suit_sh"]
    hi = c["ood_suit_hi"] if front else c["ood_suit"]
    out = c["ood_outline"]
    f = rig.fmt

    foot = (
        f'<path d="M{f(hx-2.6)},-4h5.2l.6,2.4V0h-9.6v-1.5Q{f(hx-5.4)},-3.2 {f(hx-2.6)},-4Z" '
        f'fill="{out}" stroke="{hi}" stroke-width=".5"/>'
    )
    ankle_g = rig.joint(uid, f"ankle{side}", delay, (hx, -3.4), foot)

    shin = (
        f'<path d="M{f(hx-2.8)},-19h5.6l-.6,15.6h-4.4z" fill="{suit}" stroke="{out}" stroke-width=".6"/>'
        f'<path d="M{f(hx-1.9)},-17.8l.3,13" stroke="{hi}" stroke-width=".6" opacity=".7"/>'
        + ankle_g
    )
    knee_g = rig.joint(uid, f"knee{side}", delay, (hx, -18.5), shin)

    thigh = (
        f'<path d="M{f(hx-3.4)},-35h6.8l-.6,16.4h-5.6z" fill="{suit}" stroke="{out}" stroke-width=".6"/>'
        f'<path d="M{f(hx-2.5)},-33.4l.3,13.4" stroke="{hi}" stroke-width=".7" opacity=".7"/>'
        + knee_g
    )
    return rig.joint(uid, f"hip{side}", delay, (hx, -34.5), thigh)


def _draw_back_arm(c: dict[str, str], uid: str, delay: Any) -> str:
    sh = c["ood_suit_sh"]
    skin_sh = c["ood_skin_sh"]
    out = c["ood_outline"]

    fore = (
        f'<path d="M1.4,-41.8h3.6l-.6,9.2h-2.8z" fill="{sh}" stroke="{out}" stroke-width=".5"/>'
        f'<ellipse cx="3" cy="-31.8" rx="1.5" ry="1.8" fill="{skin_sh}" stroke="{out}" stroke-width=".4"/>'
    )
    el_g = rig.joint(uid, "elB", delay, (3.2, -41.5), fore)

    upper = (
        f'<path d="M1.2,-52.2q2.4-1.2 4.2,.4l-.6,10.8h-3.6z" fill="{sh}" stroke="{out}" stroke-width=".5"/>'
        + el_g
    )
    return rig.joint(uid, "shB", delay, (3.0, -51.5), upper)


def _draw_head(c: dict[str, str], uid: str, delay: Any) -> str:
    skin = c["ood_skin"]
    hi = c["ood_skin_hi"]
    sh = c["ood_skin_sh"]
    calm = c["ood_calm"]
    calm_h = c["ood_calm_halo"]
    red = c["ood_red"]
    red_c = c["ood_red_core"]
    out = c["ood_outline"]

    calm_eyes = (
        f'<g class="j {rig.joint_class(uid, "calm")}">'
        f'<ellipse cx="-4.2" cy="-61.4" rx="2" ry="1.4" fill="{calm_h}" opacity=".5"/>'
        f'<ellipse cx="-4.2" cy="-61.4" rx="1.25" ry=".8" fill="{calm}" stroke="{out}" stroke-width=".35"/></g>'
    )
    red_eyes = (
        f'<g class="j {rig.joint_class(uid, "red")}">'
        f'<ellipse cx="-4.2" cy="-61.4" rx="2.6" ry="1.8" fill="{red}" opacity=".55"/>'
        f'<ellipse cx="-4.2" cy="-61.4" rx="1.35" ry=".85" fill="{red}"/>'
        f'<circle cx="-4.4" cy="-61.5" r=".45" fill="{red_c}"/></g>'
    )

    head = (
        f'<rect x="-3.4" y="-56.8" width="6.8" height="4.2" fill="{sh}" stroke="{out}" stroke-width=".5"/>'
        f'<path d="M-6.4,-60.6Q-6.8,-69.4 .8,-70Q7.8,-69.8 7.8,-61.6Q7.6,-55.8 1.2,-55Q-5.4,-54.8 -6.4,-60.6Z" fill="{skin}" stroke="{out}" stroke-width=".7"/>'
        f'<path d="M2.2,-69.2Q7,-67.8 7.2,-61.4Q7,-56.6 2.8,-55.6Q4.2,-62.2 2.2,-69.2Z" fill="{sh}" opacity=".55"/>'
        f'<path d="M-4.6,-65.8Q-2.6,-69 2,-68.8" fill="none" stroke="{hi}" stroke-width="1.1"/>'
        f'<path d="M-5.2,-63.6Q-1.8,-64.8 1.6,-63.4M-2.2,-66.8Q1.2,-66.2 3.8,-64.6" fill="none" stroke="{sh}" stroke-width=".5" opacity=".65"/>'
        f'<ellipse cx="-4.2" cy="-61.4" rx="1.8" ry="1.15" fill="{out}"/>'
        f'<path d="M-5.6,-58.6Q-8.2,-54.4 -7,-49.6Q-6.2,-52.8 -4.4,-56.6M-3,-57.4Q-4.6,-51.4 -3.2,-46.8Q-2.2,-51 -1.2,-56M-.4,-57Q-.6,-52 .6,-48.8Q1,-52.6 1.2,-56.6" fill="{sh}" stroke="{out}" stroke-width=".4"/>'
        f'<path d="M-5.2,-58.8Q-7.4,-54.8 -5.8,-50.6Q-4.6,-53.4 -3.6,-57.2M-3.2,-57.8Q-4.2,-52.8 -2.2,-47.8Q-1.4,-52.2 -1.2,-56.6M-1,-57.2Q-1,-52.8 .4,-49.8Q1,-53.6 .8,-57.2" fill="{skin}" stroke="{out}" stroke-width=".5"/>'
        f'<path d="M-5.8,-56.6Q-6.4,-53.6 -5.6,-51.6M-3.2,-55.8Q-3.4,-52 -2.4,-49" fill="none" stroke="{hi}" stroke-width=".6"/>'
        + calm_eyes
        + red_eyes
    )
    return rig.joint(uid, "head", delay, (0.0, -54.8), head)


def _draw_torso(c: dict[str, str], uid: str, delay: Any, head_g: str) -> str:
    suit = c["ood_suit"]
    hi = c["ood_suit_hi"]
    sh = c["ood_suit_sh"]
    skin = c["ood_skin"]
    cord = c["ood_cord"]
    calm = c["ood_calm"]
    calm_h = c["ood_calm_halo"]
    red = c["ood_red"]
    red_c = c["ood_red_core"]
    out = c["ood_outline"]

    calm_orb = (
        f'<g class="j {rig.joint_class(uid, "calm")}">'
        f'<circle cx="-13.8" cy="-42.4" r="4.6" fill="{calm_h}" opacity=".35"/>'
        f'<circle cx="-13.8" cy="-42.4" r="2.8" fill="{calm}" stroke="{calm_h}" stroke-width=".7"/>'
        f'<circle cx="-14.6" cy="-43.2" r=".9" fill="#fff"/></g>'
    )
    red_orb = (
        f'<g class="j {rig.joint_class(uid, "red")}">'
        f'<circle cx="-13.8" cy="-42.4" r="6.2" fill="{red}" opacity=".38"/>'
        f'<circle cx="-13.8" cy="-42.4" r="3" fill="{red}" stroke="{out}" stroke-width=".45"/>'
        f'<circle cx="-14.6" cy="-43.2" r="1" fill="{red_c}"/></g>'
    )

    orb_arm = (
        f'<path d="M-3.6,-52Q-8.2,-49.4 -12.6,-44.4" fill="none" stroke="{cord}" stroke-width=".9"/>'
        f'<path d="M-3.6,-51.4L-8.8,-44.2L-12.4,-40.8L-10.2,-38.8L-5.8,-42.6L-.8,-49.2Z" fill="{suit}" stroke="{out}" stroke-width=".6"/>'
        f'<path d="M-4.2,-50.2L-11,-41.4" stroke="{hi}" stroke-width=".8" opacity=".75"/>'
        f'<path d="M-15.4,-40.6Q-13.8,-38.8 -11.4,-40L-11.8,-41.8Q-13.6,-40.4 -15.4,-40.6Z" fill="{skin}" stroke="{out}" stroke-width=".5"/>'
        + calm_orb
        + red_orb
    )

    torso = (
        f'<path d="M-6.4,-52.8Q.2,-55 6.8,-52L7.4,-33.8Q.2,-32.4 -6.6,-33.8Z" fill="{suit}" stroke="{out}" stroke-width=".7"/>'
        f'<path d="M1.8,-53.4L6.8,-52L7.4,-33.8H1.8Z" fill="{sh}" opacity=".68"/>'
        f'<path d="M-5.4,-51.6l-.2,16.6" stroke="{hi}" stroke-width="1"/>'
        f'<path d="M-5.8,-53.2Q.2,-51.2 6,-52.6" fill="none" stroke="{hi}" stroke-width=".9"/>'
        f'<path d="M-2.2,-52.4v18.8" stroke="{hi}" stroke-width=".6" opacity=".7"/>'
        f'<rect x="-6.6" y="-37.2" width="14" height="2" rx=".5" fill="{sh}" stroke="{out}" stroke-width=".4"/>'
        f'<path d="M-6.6,-33.8l-.4,4Q.4,-28.6 7.8,-29.8l-.4-4Z" fill="{suit}" stroke="{out}" stroke-width=".6"/>'
        + head_g
        + orb_arm
    )
    return rig.joint(uid, "torso", delay, (0.0, -33.5), torso)


def draw(c: dict[str, str], uid: str, delay: Any = 0, **kwargs: Any) -> tuple[str, str]:
    """Render an Ood with slow walk cycle and instant white->red eye+orb snap."""
    safe_uid = rig.slug(uid)
    walk_intervals = kwargs.get("walk_intervals")
    if walk_intervals is None:
        walk_intervals = [(2.0, 12.4)]
    total_s = float(kwargs.get("total_s") or rig.CYCLE)
    phase = float(kwargs.get("phase") or 0.0)
    step = float(kwargs.get("step") or 0.56)
    snap_seq = kwargs.get("action_seq") or SNAP_SEQ

    body_inner = (
        _draw_leg(c, safe_uid, delay, "B", 2.0)
        + _draw_back_arm(c, safe_uid, delay)
        + _draw_torso(c, safe_uid, delay, _draw_head(c, safe_uid, delay))
        + _draw_leg(c, safe_uid, delay, "F", -1.4)
    )
    body_g = rig.joint(safe_uid, "body", delay, (0.0, 0.0), body_inner)
    svg = f'<g class="sp-{safe_uid}">{rig.shadow(rx=12.5, ry=2.3, opacity=0.23)}{body_g}</g>'

    gait = ""
    if walk_intervals:
        gait = rig.gait_css(
            safe_uid,
            walk_intervals,
            total_s,
            step=step,
            preset=GAIT,
            delay=delay,
            phase=phase,
            parts=("body", "torso", "head", "hipF", "kneeF", "ankleF", "hipB", "kneeB", "ankleB", "shB", "elB"),
        )
    snap = rig.pose_css(
        safe_uid,
        snap_seq,
        SNAP_POSES,
        total_s,
        delay=delay,
        timing="steps(1,end)",
    )
    css = "\n".join(part for part in (gait, snap) if part)
    return svg, css

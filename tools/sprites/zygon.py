"""Zygon sprite module (STRETCH) for the Doctor Who theme.

Local coordinates: origin (0, 0) = feet bottom-centre, facing -x, ~72 units tall.
Walks in as a UNIT soldier decoy (olive beret, khaki/olive fatigues, rifle),
pauses mid-march (6.8..8.2s) inside a blazing orange morph shimmer, snaps at
t=7.5s into a crimson bumpy-skinned Zygon covered in raised suckers, and marches
on (8.2..12.4s). Uses shared gait keyframes so decoy & Zygon never desync.
"""

from __future__ import annotations

from typing import Any

try:
    from .. import rig
except ImportError:  # pragma: no cover - direct import fallback
    import rig  # type: ignore[no-redef]

HEIGHT = 72.0
GAIT = "natural"

COLORS: dict[str, dict[str, str]] = {
    "dark": {
        # UNIT soldier decoy
        "zygon_unit": "#61704b",
        "zygon_unit_hi": "#8a9c6d",
        "zygon_unit_sh": "#3c472e",
        "zygon_beret": "#425232",
        "zygon_skin_h": "#e0b090",
        "zygon_gun": "#2b323d",
        "zygon_boot": "#1f2229",
        # Crimson Zygon
        "zygon_red": "#b5362f",
        "zygon_red_hi": "#de6456",
        "zygon_red_sh": "#731c1a",
        "zygon_sucker": "#e39c88",
        "zygon_eye": "#ffdd66",
        # Orange morph shimmer
        "zygon_morph": "#ff8822",
        "zygon_morph_hi": "#ffe07d",
        "zygon_outline": "#171414",
    },
    "light": {
        "zygon_unit": "#4f5e3c",
        "zygon_unit_hi": "#728557",
        "zygon_unit_sh": "#303b23",
        "zygon_beret": "#324024",
        "zygon_skin_h": "#d19e7c",
        "zygon_gun": "#232830",
        "zygon_boot": "#1b1d24",
        "zygon_red": "#9c2822",
        "zygon_red_hi": "#c95144",
        "zygon_red_sh": "#5e1513",
        "zygon_sucker": "#d48670",
        "zygon_eye": "#e09f0b",
        "zygon_morph": "#e6630a",
        "zygon_morph_hi": "#ffc13b",
        "zygon_outline": "#171212",
    },
}

MORPH_SWAP_POSES: dict[str, dict[str, dict[str, float]]] = {
    "decoy": {"dec": {"o": 1.0}, "zyg": {"o": 0.0}},
    "zygon": {"dec": {"o": 0.0}, "zyg": {"o": 1.0}},
}

MORPH_SWAP_SEQ: list[tuple[float, str]] = [
    (0.0, "decoy"),
    (7.5, "zygon"),
    (16.2, "zygon"),
]

SHIMMER_POSES: dict[str, dict[str, dict[str, float]]] = {
    "off": {"flare": {"sx": 0.4, "sy": 0.4, "o": 0.0}},
    "in": {"flare": {"sx": 0.9, "sy": 0.9, "o": 0.55}},
    "peak": {"flare": {"sx": 1.25, "sy": 1.1, "o": 0.95}},
    "out": {"flare": {"sx": 1.4, "sy": 1.15, "o": 0.0}},
}

SHIMMER_SEQ: list[tuple[float, str]] = [
    (0.0, "off"),
    (6.75, "off"),
    (7.1, "in"),
    (7.45, "peak"),
    (7.6, "peak"),
    (8.18, "out"),
    (16.2, "off"),
]


def _pair(uid: str, delay: Any, dec_svg: str, zyg_svg: str) -> str:
    return (
        f'<g class="j {rig.joint_class(uid, "dec")}">{dec_svg}</g>'
        f'<g class="j {rig.joint_class(uid, "zyg")}">{zyg_svg}</g>'
    )


def _draw_leg(c: dict[str, str], uid: str, delay: Any, side: str, hx: float) -> str:
    front = side == "F"
    uni = c["zygon_unit"] if front else c["zygon_unit_sh"]
    uhi = c["zygon_unit_hi"] if front else c["zygon_unit"]
    red = c["zygon_red"] if front else c["zygon_red_sh"]
    rhi = c["zygon_red_hi"] if front else c["zygon_red"]
    suck = c["zygon_sucker"]
    boot = c["zygon_boot"]
    out = c["zygon_outline"]
    f = rig.fmt

    foot_d = f'<path d="M{f(hx-2.6)},-4h5.4l.6,2.4V0h-9.4v-1.6Q{f(hx-5.6)},-3.2 {f(hx-2.6)},-4Z" fill="{boot}" stroke="{out}" stroke-width=".5"/>'
    foot_z = f'<path d="M{f(hx-2.8)},-4.2h5.8l.8,2.6V0h-10.4v-1.8Q{f(hx-6)},-3.2 {f(hx-2.8)},-4.2Z" fill="{red}" stroke="{out}" stroke-width=".6"/><circle cx="{f(hx-2)}" cy="-2.2" r=".7" fill="{suck}"/>'
    ankle_g = rig.joint(uid, f"ankle{side}", delay, (hx, -3.5), _pair(uid, delay, foot_d, foot_z))

    shin_d = f'<path d="M{f(hx-2.9)},-18.6h5.8l-.6,15h-4.6z" fill="{uni}" stroke="{out}" stroke-width=".6"/><path d="M{f(hx-2)},-17.2l.3,12.4" stroke="{uhi}" stroke-width=".7" opacity=".7"/>'
    shin_z = f'<path d="M{f(hx-3.4)},-18.8h6.8l-.6,15.2h-5.6z" fill="{red}" stroke="{out}" stroke-width=".6"/><circle cx="{f(hx-1.2)}" cy="-13.6" r="1.1" fill="{suck}" stroke="{out}" stroke-width=".3"/><circle cx="{f(hx+.9)}" cy="-8.8" r="1" fill="{suck}" stroke="{out}" stroke-width=".3"/><path d="M{f(hx-2.4)},-17l.2,11.6" stroke="{rhi}" stroke-width=".6" opacity=".7"/>'
    knee_g = rig.joint(uid, f"knee{side}", delay, (hx, -18.0), _pair(uid, delay, shin_d, shin_z) + ankle_g)

    thigh_d = f'<path d="M{f(hx-3.4)},-34.8h6.8l-.6,16.8h-5.6z" fill="{uni}" stroke="{out}" stroke-width=".6"/>'
    thigh_z = f'<path d="M{f(hx-4.2)},-35h8.4l-.8,17.2h-6.8z" fill="{red}" stroke="{out}" stroke-width=".6"/><circle cx="{f(hx-1.5)}" cy="-28.6" r="1.2" fill="{suck}" stroke="{out}" stroke-width=".3"/><circle cx="{f(hx+1.2)}" cy="-23.2" r="1.1" fill="{suck}" stroke="{out}" stroke-width=".3"/>'
    return rig.joint(uid, f"hip{side}", delay, (hx, -34.0), _pair(uid, delay, thigh_d, thigh_z) + knee_g)


def _draw_back_arm(c: dict[str, str], uid: str, delay: Any) -> str:
    ush = c["zygon_unit_sh"]
    rsh = c["zygon_red_sh"]
    suck = c["zygon_sucker"]
    skin = c["zygon_skin_h"]
    out = c["zygon_outline"]

    fore_d = f'<path d="M1.4,-41.8h3.6l-.5,9.4h-2.8z" fill="{ush}" stroke="{out}" stroke-width=".5"/><circle cx="2.9" cy="-31.4" r="1.5" fill="{skin}" stroke="{out}" stroke-width=".4"/>'
    fore_z = f'<path d="M1,-42h4.4l-.6,9.8h-3.4z" fill="{rsh}" stroke="{out}" stroke-width=".5"/><circle cx="3.1" cy="-37.4" r=".9" fill="{suck}"/><path d="M1.4,-32.4h3l-.4,3.4l-1.4-1.4l-1,1.8z" fill="{rsh}" stroke="{out}" stroke-width=".4"/>'
    el_g = rig.joint(uid, "elB", delay, (3.2, -41.5), _pair(uid, delay, fore_d, fore_z))

    up_d = f'<path d="M1.2,-52.2q2.4-1.2 4.2,.4l-.6,10.8h-3.6z" fill="{ush}" stroke="{out}" stroke-width=".5"/>'
    up_z = f'<path d="M.8,-52.8q2.8-1.4 5,.4l-.6,11.6h-4.2z" fill="{rsh}" stroke="{out}" stroke-width=".5"/><circle cx="3.4" cy="-47.6" r=".95" fill="{suck}"/>'
    return rig.joint(uid, "shB", delay, (3.0, -51.5), _pair(uid, delay, up_d, up_z) + el_g)


def _draw_front_arm(c: dict[str, str], uid: str, delay: Any) -> str:
    uni = c["zygon_unit"]
    uhi = c["zygon_unit_hi"]
    red = c["zygon_red"]
    rhi = c["zygon_red_hi"]
    suck = c["zygon_sucker"]
    skin = c["zygon_skin_h"]
    gun = c["zygon_gun"]
    out = c["zygon_outline"]

    fore_d = (
        f'<path d="M-4,-42.2l3.8,.4l-1.4,9.6l-3.6-.8z" fill="{uni}" stroke="{out}" stroke-width=".5"/>'
        f'<path d="M-1,-37.4l-15.6,4.8l.6,2.3l15.6-4.8z" fill="{gun}" stroke="{out}" stroke-width=".5"/>'
        f'<rect x="-9.6" y="-34.6" width="2.2" height="3" rx=".4" fill="{out}" transform="rotate(-17 -8.5 -33.1)"/>'
        f'<circle cx="-3.6" cy="-32.8" r="1.5" fill="{skin}" stroke="{out}" stroke-width=".4"/>'
    )
    fore_z = (
        f'<path d="M-4.6,-42.4l4.8,.4l-1.4,10.2l-4.2-.8z" fill="{red}" stroke="{out}" stroke-width=".6"/>'
        f'<circle cx="-2.6" cy="-38.8" r="1.1" fill="{suck}" stroke="{out}" stroke-width=".3"/>'
        f'<circle cx="-3.4" cy="-35" r=".95" fill="{suck}" stroke="{out}" stroke-width=".3"/>'
        f'<path d="M-5.6,-33h4l-1,4.2l-1.2-1.8l-1.4,2.2l-.6-2.4l-1.4,1.6z" fill="{red}" stroke="{out}" stroke-width=".45"/>'
    )
    el_g = rig.joint(uid, "elF", delay, (-2.0, -41.5), _pair(uid, delay, fore_d, fore_z))

    up_d = f'<path d="M-4.4,-52.2q2.4-1.4 4.6,.2l-.4,10.8h-4z" fill="{uni}" stroke="{out}" stroke-width=".5"/><path d="M-3.4,-50.8l.2,8.4" stroke="{uhi}" stroke-width=".7" opacity=".75"/>'
    up_z = f'<path d="M-5.4,-53.4q3.2-1.8 6,.2l-.4,12h-5.4z" fill="{red}" stroke="{out}" stroke-width=".6"/><circle cx="-2.6" cy="-48.2" r="1.2" fill="{suck}" stroke="{out}" stroke-width=".3"/><path d="M-4.2,-51.4l.2,8.6" stroke="{rhi}" stroke-width=".7" opacity=".75"/>'
    return rig.joint(uid, "shF", delay, (-2.0, -51.5), _pair(uid, delay, up_d, up_z) + el_g)


def _draw_head(c: dict[str, str], uid: str, delay: Any) -> str:
    skin = c["zygon_skin_h"]
    beret = c["zygon_beret"]
    red = c["zygon_red"]
    rhi = c["zygon_red_hi"]
    rsh = c["zygon_red_sh"]
    suck = c["zygon_sucker"]
    eye = c["zygon_eye"]
    out = c["zygon_outline"]

    head_d = (
        f'<rect x="-2.8" y="-56.6" width="5.4" height="4.2" fill="{skin}" stroke="{out}" stroke-width=".4"/>'
        f'<path d="M-5.6,-61.6Q-5.6,-67.6 .4,-67.8Q6,-67.6 6,-61.4Q5.6,-55.8 -.2,-55.6Q-5.4,-56 -5.6,-61.6Z" fill="{skin}" stroke="{out}" stroke-width=".6"/>'
        f'<path d="M-6.4,-64.2Q-6.4,-70.4 1.6,-70.2Q7.8,-69.4 7.6,-64.6Q1,-65.6 -6.4,-64.2Z" fill="{beret}" stroke="{out}" stroke-width=".6"/>'
        f'<circle cx="-3.8" cy="-66.6" r="1" fill="{eye}"/><circle cx="-3.2" cy="-61.4" r=".8" fill="{out}"/>'
        f'<path d="M-5.4,-58.6h2.6" stroke="{out}" stroke-width=".6"/>'
    )
    head_z = (
        f'<rect x="-3.6" y="-57.2" width="7.2" height="4.6" fill="{rsh}" stroke="{out}" stroke-width=".5"/>'
        f'<path d="M-7,-60.4Q-7.4,-69.8 .4,-72.6Q8.8,-73.2 9.4,-63.2Q8.8,-56.4 1.4,-55.2Q-5.8,-55 -7,-60.4Z" fill="{red}" stroke="{out}" stroke-width=".7"/>'
        f'<path d="M2.6,-71.6Q8.2,-69.2 8.4,-62.8Q8,-57.2 2.8,-55.8Q4.6,-63.6 2.6,-71.6Z" fill="{rsh}" opacity=".62"/>'
        f'<path d="M-4.6,-66.8Q-2.6,-71.2 2,-71.2" fill="none" stroke="{rhi}" stroke-width="1.1"/>'
        f'<circle cx="-2.4" cy="-68.4" r="1.4" fill="{suck}" stroke="{out}" stroke-width=".3"/><circle cx="2" cy="-69.2" r="1.5" fill="{suck}" stroke="{out}" stroke-width=".3"/>'
        f'<circle cx="5.4" cy="-65.2" r="1.4" fill="{suck}" stroke="{out}" stroke-width=".3"/><circle cx="1.8" cy="-63.4" r="1.2" fill="{suck}" stroke="{out}" stroke-width=".3"/>'
        f'<circle cx="4.8" cy="-60.4" r="1.2" fill="{suck}" stroke="{out}" stroke-width=".3"/>'
        f'<ellipse cx="-4.6" cy="-61.8" rx="1.5" ry=".95" fill="{eye}" stroke="{out}" stroke-width=".4"/><circle cx="-5" cy="-61.9" r=".4" fill="{out}"/>'
        f'<path d="M-6.6,-58.6h3.2" stroke="{out}" stroke-width=".7"/>'
    )
    return rig.joint(uid, "head", delay, (0.0, -55.0), _pair(uid, delay, head_d, head_z))


def _draw_torso(c: dict[str, str], uid: str, delay: Any, head_g: str) -> str:
    uni = c["zygon_unit"]
    uhi = c["zygon_unit_hi"]
    ush = c["zygon_unit_sh"]
    red = c["zygon_red"]
    rhi = c["zygon_red_hi"]
    rsh = c["zygon_red_sh"]
    suck = c["zygon_sucker"]
    boot = c["zygon_boot"]
    out = c["zygon_outline"]

    torso_d = (
        f'<path d="M-6.6,-53Q0,-54.8 6.8,-52.2L6.6,-33.4H-6.6Z" fill="{uni}" stroke="{out}" stroke-width=".7"/>'
        f'<path d="M1.6,-53.4L6.8,-52.2L6.6,-33.4H1.6Z" fill="{ush}" opacity=".62"/>'
        f'<path d="M-5.2,-51.4l-.2,16.2" stroke="{uhi}" stroke-width=".9"/>'
        f'<rect x="-6.8" y="-36.4" width="13.6" height="2.8" rx=".5" fill="{boot}" stroke="{out}" stroke-width=".4"/>'
        f'<rect x="-4.4" y="-48.2" width="3.6" height="3.8" rx=".4" fill="{ush}" stroke="{out}" stroke-width=".4"/>'
    )
    torso_z = (
        f'<path d="M-8.2,-53.8Q0,-56.4 8.4,-53.2L7.4,-33.2H-7.4Z" fill="{red}" stroke="{out}" stroke-width=".75"/>'
        f'<path d="M2,-54.4L8.4,-53.2L7.4,-33.2H2Z" fill="{rsh}" opacity=".65"/>'
        f'<path d="M-6.6,-52l.4,17" stroke="{rhi}" stroke-width="1"/>'
        f'<path d="M-7.2,-46.8Q0,-48.2 7.2,-46.4M-7,-41.4Q0,-42.6 7,-41" fill="none" stroke="{rsh}" stroke-width="1"/>'
        f'<circle cx="-3.2" cy="-49.2" r="1.3" fill="{suck}" stroke="{out}" stroke-width=".3"/><circle cx="2.4" cy="-48.6" r="1.25" fill="{suck}" stroke="{out}" stroke-width=".3"/>'
        f'<circle cx="-1.8" cy="-43.8" r="1.2" fill="{suck}" stroke="{out}" stroke-width=".3"/><circle cx="3" cy="-38.8" r="1.15" fill="{suck}" stroke="{out}" stroke-width=".3"/>'
    )
    return rig.joint(uid, "torso", delay, (0.0, -33.5), _pair(uid, delay, torso_d, torso_z) + head_g)


def _draw_morph_flare(c: dict[str, str], uid: str, delay: Any) -> str:
    m = c["zygon_morph"]
    hi = c["zygon_morph_hi"]
    # Translucent shimmering orange energy ribbons & glowing aura (not a solid pill)
    inner = (
        f'<ellipse cx="0" cy="-37" rx="19" ry="40" fill="{m}" opacity=".24"/>'
        f'<ellipse cx="0" cy="-37" rx="13" ry="34" fill="{hi}" opacity=".32"/>'
        f'<path d="M-19,-58q10-9 19,0t19,0M-21,-40q11,9 21,0t21,0M-18,-22q9-8 18,0t18,0" fill="none" stroke="{hi}" stroke-width="2.2" stroke-linecap="round"/>'
        f'<path d="M-16,-67q16,8 32,0M-20,-49q20-7 40,0M-19,-30q19,8 38,0M-14,-11q14-6 28,0" fill="none" stroke="{m}" stroke-width="1.9" stroke-linecap="round"/>'
        f'<circle cx="-14" cy="-52" r="2.2" fill="{hi}"/><circle cx="15" cy="-34" r="2.5" fill="{hi}"/><circle cx="-12" cy="-16" r="1.8" fill="{m}"/>'
    )
    return rig.joint(uid, "flare", delay, (0.0, -37.0), inner)


def draw(c: dict[str, str], uid: str, delay: Any = 0, **kwargs: Any) -> tuple[str, str]:
    """Render a UNIT soldier decoy that shimmers orange and morphs into a crimson Zygon."""
    safe_uid = rig.slug(uid)
    walk_intervals = kwargs.get("walk_intervals")
    if walk_intervals is None:
        walk_intervals = [(2.0, 6.8), (8.2, 12.4)]
    total_s = float(kwargs.get("total_s") or rig.CYCLE)
    phase = float(kwargs.get("phase") or 0.0)
    step = float(kwargs.get("step") or 0.42)

    body_inner = (
        _draw_leg(c, safe_uid, delay, "B", 2.0)
        + _draw_back_arm(c, safe_uid, delay)
        + _draw_torso(c, safe_uid, delay, _draw_head(c, safe_uid, delay))
        + _draw_leg(c, safe_uid, delay, "F", -1.4)
        + _draw_front_arm(c, safe_uid, delay)
    )
    body_g = rig.joint(safe_uid, "body", delay, (0.0, 0.0), body_inner)
    flare_g = _draw_morph_flare(c, safe_uid, delay)
    svg = f'<g class="sp-{safe_uid}">{rig.shadow(rx=12.5, ry=2.3, opacity=0.23)}{body_g}{flare_g}</g>'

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
        )
    swap = rig.pose_css(safe_uid, MORPH_SWAP_SEQ, MORPH_SWAP_POSES, total_s, delay=delay, timing="steps(1,end)")
    shimmer = rig.pose_css(safe_uid, SHIMMER_SEQ, SHIMMER_POSES, total_s, delay=delay, timing="ease-in-out")
    css = "\n".join(part for part in (gait, swap, shimmer) if part)
    return svg, css

"""Second Doctor (Patrick Troughton) sprite module with wooden recorder action.

Local units, origin (0, 0) = feet bottom-centre, facing -x.
HEIGHT = 68.0 (~37 px tall at SPRITE = 0.55).
Uses rig.actor_css combining natural walk gait with raising & playing his recorder.
"""

from __future__ import annotations

from typing import Any

from .. import rig

HEIGHT = 68.0
GAIT = "natural"

COLORS: dict[str, dict[str, str]] = {
    "dark": {
        "doc02_skin": "#e8c09c",
        "doc02_skin_sh": "#c79a76",
        "doc02_hair": "#1c1817",
        "doc02_hair_hi": "#3b3432",
        "doc02_eye": "#161922",
        "doc02_coat": "#242936",
        "doc02_coat_hi": "#3d465c",
        "doc02_coat_dk": "#151924",
        "doc02_shirt": "#e8edf5",
        "doc02_vest": "#373f52",
        "doc02_tie": "#1b2438",
        "doc02_tie_hi": "#48608c",
        "doc02_trouser_a": "#c4c9d4",
        "doc02_trouser_b": "#3b4252",
        "doc02_trouser_dk": "#8c93a3",
        "doc02_shoe": "#1c191a",
        "doc02_shoe_hi": "#4a4345",
        "doc02_wood": "#b8763e",
        "doc02_wood_hi": "#de9e60",
        "doc02_wood_dk": "#6b3d17",
        "doc02_note": "#ffe28a",
        "doc02_edge": "#0f121a",
    },
    "light": {
        "doc02_skin": "#dfb189",
        "doc02_skin_sh": "#b88760",
        "doc02_hair": "#181414",
        "doc02_hair_hi": "#362e2c",
        "doc02_eye": "#141821",
        "doc02_coat": "#1f2430",
        "doc02_coat_hi": "#394257",
        "doc02_coat_dk": "#12151e",
        "doc02_shirt": "#ffffff",
        "doc02_vest": "#2f3647",
        "doc02_tie": "#152036",
        "doc02_tie_hi": "#395485",
        "doc02_trouser_a": "#aeb4c2",
        "doc02_trouser_b": "#303645",
        "doc02_trouser_dk": "#7b8291",
        "doc02_shoe": "#181517",
        "doc02_shoe_hi": "#453e40",
        "doc02_wood": "#a6652d",
        "doc02_wood_hi": "#d49150",
        "doc02_wood_dk": "#5c3310",
        "doc02_note": "#9c5700",
        "doc02_edge": "#0e1118",
    },
}

# Poses: idle, raising recorder, playing left/right gentle sway
# Note: forearm world angle during play is shF + elF ≈ 176..182° (pointing straight UP),
# so local (0, -1) points DOWN; adding recorder.r ≈ +66..+72° aims recorder outward-left (-x)!
POSES: dict[str, dict[str, float | dict[str, float]]] = {
    "idle": {
        "body": {"ty": 0.0},
        "torso": {"r": 0.0},
        "head": {"r": 0.0},
        "shF": {"r": 0.0},
        "elF": {"r": 8.0},
        "shB": {"r": 0.0},
        "elB": {"r": 8.0},
        "recorder": {"r": -155.0, "tx": 0.0, "ty": 0.0},
        "notes": {"o": 0.0, "tx": 0.0, "ty": 0.0},
    },
    "raise": {
        "body": {"ty": 0.0},
        "torso": {"r": -3.0},
        "head": {"r": 4.0},
        "shF": {"r": 42.0},
        "elF": {"r": 120.0},
        "shB": {"r": 38.0},
        "elB": {"r": 114.0},
        "recorder": {"r": 58.0, "tx": -0.5, "ty": -1.5},
        "notes": {"o": 0.0, "tx": 0.0, "ty": 2.0},
    },
    "play_a": {
        "body": {"ty": 0.4},
        "torso": {"r": -4.5},
        "head": {"r": 7.0},
        "shF": {"r": 46.0},
        "elF": {"r": 130.0},
        "shB": {"r": 42.0},
        "elB": {"r": 122.0},
        "recorder": {"r": 74.0, "tx": -0.8, "ty": -2.2},
        "notes": {"o": 0.95, "tx": -3.5, "ty": -4.0},
    },
    "play_b": {
        "body": {"ty": 0.0},
        "torso": {"r": -1.5},
        "head": {"r": 3.5},
        "shF": {"r": 43.0},
        "elF": {"r": 126.0},
        "shB": {"r": 39.0},
        "elB": {"r": 118.0},
        "recorder": {"r": 68.0, "tx": -0.8, "ty": -2.2},
        "notes": {"o": 0.85, "tx": -7.0, "ty": -9.0},
    },
}

# Default action window inside 4.4..9.8s (per Phase 2 cameo contract)
ACTION_SEQ: list[tuple[float, str]] = [
    (0.0, "idle"),
    (4.3, "idle"),
    (4.8, "raise"),
    (5.2, "play_a"),
    (6.0, "play_b"),
    (6.8, "play_a"),
    (7.6, "play_b"),
    (8.4, "play_a"),
    (9.2, "raise"),
    (9.8, "idle"),
]


def _check_leg_svg(
    c: dict[str, str],
    uid: str,
    delay: Any,
    hip_part: str,
    knee_part: str,
    ankle_part: str,
    hip_x: float,
    is_back: bool,
) -> str:
    """Baggy houndstooth/check trousers + leather Oxford shoe anchored on y=0."""
    f = rig.fmt
    ta = c["doc02_trouser_dk"] if is_back else c["doc02_trouser_a"]
    tb = c["doc02_trouser_b"]
    edge = c["doc02_edge"]
    shoe = c["doc02_shoe"]
    shoe_hi = c["doc02_shoe_hi"]

    def checks(x0: float, y0: float, w: float, h: float) -> str:
        # Crisp simplified check/houndstooth squares readable at ~37 px
        cw, ch = w / 3.0, h / 4.0
        rects = []
        for r in range(4):
            for col in range(3):
                if (r + col) % 2 == 0:
                    rects.append(
                        f'<rect x="{f(x0 + col * cw)}" y="{f(y0 + r * ch)}" '
                        f'width="{f(cw)}" height="{f(ch)}" fill="{tb}" opacity="0.72"/>'
                    )
        return "".join(rects)

    boot_inner = (
        f'<path d="M{f(hip_x - 2.4)} -4.2L{f(hip_x + 2.4)} -4.2L{f(hip_x + 2.6)} -0.7L{f(hip_x - 5.2)} -0.7C{f(hip_x - 5.4)} -2.2 {f(hip_x - 4.0)} -3.4 {f(hip_x - 2.4)} -4.2Z" '
        f'fill="{shoe}" stroke="{edge}" stroke-width="0.45"/>'
        f'<path d="M{f(hip_x - 5.3)} -1.0L{f(hip_x + 2.6)} -1.0L{f(hip_x + 2.6)} 0L{f(hip_x - 5.3)} 0Z" fill="{edge}"/>'
        f'<path d="M{f(hip_x - 4.4)} -2.0L{f(hip_x - 2.5)} -3.5" stroke="{shoe_hi}" stroke-width="0.6" stroke-linecap="round"/>'
    )
    ankle_svg = rig.joint(uid, ankle_part, delay, (hip_x, -3.5), boot_inner)

    shin_inner = (
        f'<path d="M{f(hip_x - 3.3)} -16.8L{f(hip_x + 3.2)} -16.8L{f(hip_x + 2.8)} -3.8L{f(hip_x - 2.8)} -3.8Z" '
        f'fill="{ta}" stroke="{edge}" stroke-width="0.5"/>'
        + checks(hip_x - 2.7, -16.2, 5.4, 12.0)
        + ankle_svg
    )
    knee_svg = rig.joint(uid, knee_part, delay, (hip_x, -16.0), shin_inner)

    thigh_inner = (
        f'<path d="M{f(hip_x - 3.6)} -31.8L{f(hip_x + 3.6)} -31.8L{f(hip_x + 3.3)} -15.6L{f(hip_x - 3.3)} -15.6Z" '
        f'fill="{ta}" stroke="{edge}" stroke-width="0.5"/>'
        + checks(hip_x - 3.1, -31.0, 6.2, 14.8)
        + knee_svg
    )
    return rig.joint(uid, hip_part, delay, (hip_x, -31.0), thigh_inner)


def _recorder_svg(c: dict[str, str], uid: str, delay: Any, hand_xy: tuple[float, float]) -> str:
    """Wooden descant recorder pivoted at the mouthpiece/near hand end."""
    hx, hy = hand_xy
    f = rig.fmt
    inner = (
        f'<rect x="{f(hx - 1.05)}" y="{f(hy - 13.8)}" width="2.1" height="15.0" rx="0.65" '
        f'fill="{c["doc02_wood"]}" stroke="{c["doc02_wood_dk"]}" stroke-width="0.4"/>'
        f'<line x1="{f(hx - 0.45)}" y1="{f(hy - 13.2)}" x2="{f(hx - 0.45)}" y2="{f(hy + 0.6)}" '
        f'stroke="{c["doc02_wood_hi"]}" stroke-width="0.55" opacity="0.88"/>'
        # Ivory mouthpiece ring near hand/lips end & flared bell ring at far end
        f'<rect x="{f(hx - 1.15)}" y="{f(hy - 2.6)}" width="2.3" height="1.0" fill="{c["doc02_shirt"]}" opacity="0.85"/>'
        f'<rect x="{f(hx - 1.2)}" y="{f(hy - 13.5)}" width="2.4" height="1.1" rx="0.3" fill="{c["doc02_shirt"]}" opacity="0.75"/>'
        # Finger holes along barrel
        f'<circle cx="{f(hx)}" cy="{f(hy - 5.4)}" r="0.35" fill="{c["doc02_wood_dk"]}"/>'
        f'<circle cx="{f(hx)}" cy="{f(hy - 7.6)}" r="0.35" fill="{c["doc02_wood_dk"]}"/>'
        f'<circle cx="{f(hx)}" cy="{f(hy - 9.8)}" r="0.35" fill="{c["doc02_wood_dk"]}"/>'
    )
    return rig.joint(uid, "recorder", delay, hand_xy, inner)


def _arm_svg(
    c: dict[str, str],
    uid: str,
    delay: Any,
    sh_part: str,
    el_part: str,
    sh_xy: tuple[float, float],
    el_xy: tuple[float, float],
    is_back: bool,
    with_recorder: bool = False,
) -> str:
    sx, sy = sh_xy
    ex, ey = el_xy
    f = rig.fmt
    coat = c["doc02_coat_dk"] if is_back else c["doc02_coat"]
    hi = c["doc02_coat"] if is_back else c["doc02_coat_hi"]
    edge = c["doc02_edge"]
    skin = c["doc02_skin_sh"] if is_back else c["doc02_skin"]

    hand_xy = (ex, ey + 11.2)
    rec = _recorder_svg(c, uid, delay, hand_xy) if with_recorder else ""

    forearm_inner = (
        f'<path d="M{f(ex - 2.3)} {f(ey - 0.5)}L{f(ex + 2.3)} {f(ey - 0.5)}L{f(ex + 2.0)} {f(ey + 9.2)}L{f(ex - 2.1)} {f(ey + 9.2)}Z" '
        f'fill="{coat}" stroke="{edge}" stroke-width="0.45"/>'
        f'<line x1="{f(ex - 1.5)}" y1="{f(ey + 0.5)}" x2="{f(ex - 1.3)}" y2="{f(ey + 8.6)}" stroke="{hi}" stroke-width="0.7" opacity="0.7"/>'
        # White shirt cuff peeking out
        f'<rect x="{f(ex - 1.9)}" y="{f(ey + 8.6)}" width="3.8" height="1.1" fill="{c["doc02_shirt"]}"/>'
        + rec
        # Hand
        + f'<circle cx="{f(ex)}" cy="{f(ey + 11.2)}" r="2.0" fill="{skin}" stroke="{c["doc02_skin_sh"]}" stroke-width="0.4"/>'
    )
    elbow_svg = rig.joint(uid, el_part, delay, el_xy, forearm_inner)

    upper_inner = (
        f'<circle cx="{f(sx)}" cy="{f(sy + 0.5)}" r="3.1" fill="{coat}" stroke="{edge}" stroke-width="0.45"/>'
        f'<path d="M{f(sx - 2.6)} {f(sy + 0.5)}L{f(sx + 2.6)} {f(sy + 0.5)}L{f(sx + 2.3)} {f(ey + 0.5)}L{f(sx - 2.4)} {f(ey + 0.5)}Z" '
        f'fill="{coat}" stroke="{edge}" stroke-width="0.45"/>'
        f'<line x1="{f(sx - 1.7)}" y1="{f(sy + 1.2)}" x2="{f(sx - 1.5)}" y2="{f(ey - 0.4)}" stroke="{hi}" stroke-width="0.75" opacity="0.65"/>'
        + elbow_svg
    )
    return rig.joint(uid, sh_part, delay, sh_xy, upper_inner)


def _head_svg(c: dict[str, str], uid: str, delay: Any) -> str:
    """Patrick Troughton head with shaggy dark mop hair and warm expression."""
    skin = c["doc02_skin"]
    sh = c["doc02_skin_sh"]
    hair = c["doc02_hair"]
    h_hi = c["doc02_hair_hi"]
    edge = c["doc02_edge"]
    note_c = c["doc02_note"]

    notes_inner = (
        f'<g fill="{note_c}">'
        f'<path d="M-12.5-61.0V-66.5L-8.8-67.4V-62.2" fill="none" stroke="{note_c}" stroke-width="0.9"/>'
        f'<ellipse cx="-13.6" cy="-61.0" rx="1.4" ry="1.0"/>'
        f'<ellipse cx="-9.9" cy="-62.2" rx="1.4" ry="1.0"/>'
        f'</g>'
    )
    notes_svg = rig.joint(uid, "notes", delay, (-11.0, -62.0), notes_inner)

    head_inner = (
        # Neck
        f'<rect x="-2.4" y="-56.5" width="4.4" height="4.2" fill="{sh}"/>'
        # Face shape (friendly slightly rounded jawline facing -x)
        f'<path d="M-4.4-63.4C-4.8-60.4 -4.6-56.8 -3.0-55.8C-1.2-54.8 2.2-55.2 3.2-57.6L3.6-63.2Z" '
        f'fill="{skin}" stroke="{sh}" stroke-width="0.45"/>'
        # Subtle nose profile & friendly ear
        f'<path d="M-4.4-60.2L-5.4-59.0L-4.3-58.6" fill="{skin}" stroke="{sh}" stroke-width="0.4"/>'
        f'<ellipse cx="2.0" cy="-59.4" rx="1.0" ry="1.5" fill="{sh}"/>'
        # Eye & expressive brow
        f'<circle cx="-3.1" cy="-60.5" r="0.65" fill="{c["doc02_eye"]}"/>'
        f'<path d="M-4.2-61.9L-2.2-61.7" stroke="{hair}" stroke-width="0.6" stroke-linecap="round"/>'
        # Slight pursed smile for recorder playing
        f'<path d="M-4.0-57.3L-2.4-57.4" stroke="{sh}" stroke-width="0.55" stroke-linecap="round"/>'
        # Iconic Beatles-style shaggy dark mop hair!
        f'<path d="M-5.2-62.6C-5.8-65.8 -3.8-68.2 0.2-68.2C4.2-68.2 6.0-65.6 5.8-61.4C5.7-58.2 4.6-56.4 3.0-56.2C2.6-58.4 2.2-60.4 1.6-61.8L-0.8-62.0C-2.2-62.4 -3.6-61.8 -4.8-62.0Z" '
        f'fill="{hair}" stroke="{edge}" stroke-width="0.45"/>'
        # Feathery uneven mop bangs over forehead
        f'<path d="M-5.0-62.2L-4.0-61.4L-2.9-62.4L-1.6-61.5L-0.4-62.5" stroke="{hair}" stroke-width="0.9" fill="none" stroke-linecap="round"/>'
        # Hair crown highlight sheen
        f'<path d="M-3.2-66.2C-1.2-67.4 1.6-67.4 3.4-65.8" stroke="{h_hi}" stroke-width="1.1" fill="none" stroke-linecap="round" opacity="0.8"/>'
        + notes_svg
    )
    return rig.joint(uid, "head", delay, (-0.2, -55.0), head_inner)


def _torso_svg(c: dict[str, str], uid: str, delay: Any) -> str:
    """Rumpled dark frock coat, waistcoat, white shirt collar, and dapper bow tie."""
    coat = c["doc02_coat"]
    hi = c["doc02_coat_hi"]
    dk = c["doc02_coat_dk"]
    edge = c["doc02_edge"]
    shirt = c["doc02_shirt"]
    vest = c["doc02_vest"]
    tie = c["doc02_tie"]
    tie_hi = c["doc02_tie_hi"]

    torso_inner = (
        # Slightly longer frock coat skirt / tails hanging past waist
        f'<path d="M-5.8-35.0L5.8-35.0L7.2-25.8L2.0-25.4L-1.4-28.4L-5.6-26.6Z" '
        f'fill="{dk}" stroke="{edge}" stroke-width="0.5" stroke-linejoin="round"/>'
        # Main frock coat torso
        f'<path d="M-6.4-53.4L6.0-53.4L6.4-33.0L-6.0-33.0Z" '
        f'fill="{coat}" stroke="{edge}" stroke-width="0.55" stroke-linejoin="round"/>'
        # Crisp white shirt front visible inside open coat lapels
        f'<path d="M-5.4-53.2L-1.8-53.2L-2.6-41.2L-5.0-41.2Z" fill="{shirt}"/>'
        # Dark waistcoat strip + tiny brass buttons
        f'<path d="M-5.0-43.8L-2.0-43.8L-2.2-34.0L-5.2-34.0Z" fill="{vest}"/>'
        f'<circle cx="-3.6" cy="-41.6" r="0.45" fill="{c["doc02_wood_hi"]}"/>'
        f'<circle cx="-3.6" cy="-38.8" r="0.45" fill="{c["doc02_wood_hi"]}"/>'
        f'<circle cx="-3.6" cy="-36.0" r="0.45" fill="{c["doc02_wood_hi"]}"/>'
        # Coat lapel & shoulder highlight
        f'<path d="M-5.8-52.8L-2.2-52.8L-1.2-42.0L-2.6-42.0L-5.6-51.8Z" fill="{hi}" opacity="0.72"/>'
        f'<path d="M2.6-52.8L5.6-52.8L6.0-33.6L3.0-33.6Z" fill="{dk}" opacity="0.65"/>'
        # Classic Troughton bow tie!
        f'<path d="M-5.8-52.8L-3.8-51.8L-5.8-50.8Z" fill="{tie}"/>'
        f'<path d="M-1.8-52.8L-3.8-51.8L-1.8-50.8Z" fill="{tie_hi}"/>'
        f'<circle cx="-3.8" cy="-51.8" r="0.65" fill="{tie_hi}"/>'
        # Head nested inside torso
        + _head_svg(c, uid, delay)
    )
    return rig.joint(uid, "torso", delay, (0.0, -32.0), torso_inner)


def draw(c: dict[str, str], uid: str, delay: Any = 0, **kwargs: Any) -> tuple[str, str]:
    """Render the Second Doctor (Troughton) facing -x with walk + recorder action."""
    walk_intervals = kwargs.get("walk_intervals")
    action_seq = kwargs.get("action_seq") or ACTION_SEQ
    total_s = float(kwargs.get("total_s", 17.0) or 17.0)
    phase = float(kwargs.get("phase", 0.0) or 0.0)

    body_inner = (
        _check_leg_svg(c, uid, delay, "hipB", "kneeB", "ankleB", hip_x=1.0, is_back=True)
        + _arm_svg(c, uid, delay, "shB", "elB", sh_xy=(1.4, -49.8), el_xy=(1.4, -39.2), is_back=True)
        + _torso_svg(c, uid, delay)
        + _check_leg_svg(c, uid, delay, "hipF", "kneeF", "ankleF", hip_x=-0.8, is_back=False)
        + _arm_svg(c, uid, delay, "shF", "elF", sh_xy=(-0.6, -49.8), el_xy=(-0.6, -39.2), is_back=False, with_recorder=True)
    )
    body_svg = rig.joint(uid, "body", delay, (0.0, 0.0), body_inner)
    svg = rig.shadow(rx=12.5, ry=2.4, opacity=0.24, cx=-0.5, cy=0.0) + body_svg

    css = rig.actor_css(
        uid,
        walk_intervals,
        action_seq,
        POSES,
        total_s,
        step=0.4,
        preset=GAIT,
        delay=delay,
        phase=phase,
    )
    return svg, css

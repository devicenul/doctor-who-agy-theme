"""The Silence sprite module (STRETCH) for the Doctor Who theme.

Local coordinates: origin (0, 0) = feet bottom-centre, facing -x, ~76 units tall.
Tall gaunt black business suit, white shirt & tie, pale bulbous skull-like
eyeless head with cavernous mouth. Stands mid-strip (no walk), flickers eerily
(2.4..11.8s), black slashed tally marks (||||) appear beside/above (3.6..14.8s),
and fires crackling blue-white finger lightning (12.0..14.4s) as the TARDIS leaves.
"""

from __future__ import annotations

from typing import Any

try:
    from .. import rig
except ImportError:  # pragma: no cover - direct import fallback
    import rig  # type: ignore[no-redef]

HEIGHT = 76.0

COLORS: dict[str, dict[str, str]] = {
    "dark": {
        "silence_suit": "#1d222e",
        "silence_suit_hi": "#444e66",
        "silence_suit_sh": "#0f121a",
        "silence_shirt": "#e4e9f2",
        "silence_skin": "#cfd6d9",
        "silence_skin_hi": "#edf2f5",
        "silence_skin_sh": "#8d969c",
        "silence_void": "#090c12",
        "silence_tally": "#10141c",
        "silence_tally_rim": "#b8c7de",
        "silence_zap": "#5fd8ff",
        "silence_zap_core": "#f4fbff",
        "silence_outline": "#0c0f17",
    },
    "light": {
        "silence_suit": "#171a24",
        "silence_suit_hi": "#394154",
        "silence_suit_sh": "#0c0e14",
        "silence_shirt": "#edf0f5",
        "silence_skin": "#c2c9cc",
        "silence_skin_hi": "#e1e7ea",
        "silence_skin_sh": "#80898f",
        "silence_void": "#0b0e14",
        "silence_tally": "#14171f",
        "silence_tally_rim": "#f5f2ea",
        "silence_zap": "#1499d6",
        "silence_zap_core": "#eefaff",
        "silence_outline": "#0b0d14",
    },
}

POSES: dict[str, dict[str, Any]] = {
    "stand": {
        "flick": {"o": 1.0},
        "head": 0.0,
        "shF": 0.0,
        "elF": 8.0,
        "shB": 0.0,
        "elB": 6.0,
    },
    "dim": {
        "flick": {"o": 0.24},
        "head": 0.0,
        "shF": 0.0,
        "elF": 8.0,
        "shB": 0.0,
        "elB": 6.0,
    },
    "attack": {
        "flick": {"o": 1.0},
        "head": -4.0,
        "shF": 78.0,
        "elF": 12.0,
        "shB": 52.0,
        "elB": 30.0,
    },
}

TALLY_POSES: dict[str, dict[str, dict[str, float]]] = {
    "none": {"tall1": {"o": 0.0}, "tall2": {"o": 0.0}, "tall3": {"o": 0.0}},
    "t1": {"tall1": {"o": 1.0}, "tall2": {"o": 0.0}, "tall3": {"o": 0.0}},
    "t2": {"tall1": {"o": 1.0}, "tall2": {"o": 1.0}, "tall3": {"o": 0.0}},
    "t3": {"tall1": {"o": 1.0}, "tall2": {"o": 1.0}, "tall3": {"o": 1.0}},
}

ZAP_POSES: dict[str, dict[str, dict[str, float]]] = {
    "off": {"zap1": {"o": 0.0}, "zap2": {"o": 0.0}},
    "a": {"zap1": {"o": 1.0}, "zap2": {"o": 0.0}},
    "b": {"zap1": {"o": 0.35}, "zap2": {"o": 1.0}},
    "both": {"zap1": {"o": 1.0}, "zap2": {"o": 1.0}},
}

ACTION_SEQ: list[tuple[float, str]] = [
    (0.0, "stand"),
    (3.1, "dim"),
    (3.35, "stand"),
    (5.8, "dim"),
    (6.1, "stand"),
    (8.4, "dim"),
    (8.62, "stand"),
    (10.8, "dim"),
    (11.1, "stand"),
    (11.7, "stand"),
    (12.0, "attack"),
    (14.5, "attack"),
    (14.8, "stand"),
]

TALLY_SEQ: list[tuple[float, str]] = [
    (0.0, "none"),
    (3.6, "t1"),
    (5.9, "t2"),
    (8.2, "t3"),
    (14.9, "none"),
]

ZAP_SEQ: list[tuple[float, str]] = [
    (0.0, "off"),
    (12.0, "a"),
    (12.22, "b"),
    (12.44, "both"),
    (12.66, "a"),
    (12.88, "b"),
    (13.1, "both"),
    (13.32, "a"),
    (13.54, "b"),
    (13.76, "both"),
    (13.98, "a"),
    (14.2, "b"),
    (14.42, "off"),
]


def _tally_mark(c: dict[str, str], x: float, y: float, s: float = 1.0) -> str:
    """Slashed four-bar tally mark (||||/) legible on both dark & light themes."""
    ink = c["silence_tally"]
    rim = c["silence_tally_rim"]
    dx = 2.6 * s
    h = 9.0 * s
    f = rig.fmt
    d = "".join(f"M{f(x+i*dx)},{f(y)}l{f(-.4*s)},{f(h)}" for i in range(4))
    d += f"M{f(x-1.8*s)},{f(y+h*.72)}L{f(x+3.6*dx+1.2*s)},{f(y+h*.24)}"
    return (
        f'<path d="{d}" fill="none" stroke="{rim}" stroke-width="{f(2.4*s)}" stroke-linecap="round" opacity=".7"/>'
        f'<path d="{d}" fill="none" stroke="{ink}" stroke-width="{f(1.4*s)}" stroke-linecap="round"/>'
    )


def _draw_bolt(c: dict[str, str], d: str) -> str:
    return (
        f'<path d="{d}" fill="none" stroke="{c["silence_zap"]}" stroke-width="2.4" stroke-linejoin="round" opacity=".92"/>'
        f'<path d="{d}" fill="none" stroke="{c["silence_zap_core"]}" stroke-width=".95" stroke-linejoin="round"/>'
    )


def _draw_arm(c: dict[str, str], uid: str, delay: Any, side: str, sx: float, is_back: bool) -> str:
    suit = c["silence_suit_sh"] if is_back else c["silence_suit"]
    hi = c["silence_suit_hi"]
    skin = c["silence_skin_sh"] if is_back else c["silence_skin"]
    out = c["silence_outline"]
    f = rig.fmt

    zap_svg = ""
    if not is_back:
        z1 = (
            f'<g class="j {rig.joint_class(uid, "zap1")}">'
            + _draw_bolt(c, f"M{f(sx)},-29l-2,8l3,5l-3,9l2,6M{f(sx-1)},-21l-5,4l2,5")
            + f'<circle cx="{f(sx)}" cy="-28.8" r="2.2" fill="{c["silence_zap"]}" opacity=".75"/></g>'
        )
        z2 = (
            f'<g class="j {rig.joint_class(uid, "zap2")}">'
            + _draw_bolt(c, f"M{f(sx)},-29l3,7l-4,6l3,9l-1,7M{f(sx+1)},-22l5,5l-2,5")
            + f'<circle cx="{f(sx)}" cy="-28.8" r="2.8" fill="{c["silence_zap_core"]}" opacity=".85"/></g>'
        )
        zap_svg = z1 + z2

    fore = (
        f'<path d="M{f(sx-1.5)},-42.6h3l-.4,12.4h-2.2z" fill="{suit}" stroke="{out}" stroke-width=".5"/>'
        f'<path d="M{f(sx-1.2)},-41.8v10.8" stroke="{hi}" stroke-width=".5" opacity=".7"/>'
        f'<path d="M{f(sx-1.2)},-30.4h2.4l.6,4.2l-.8,.2l-.3-2.6l-.4,3.4h-.7l-.2-3.2l-.6,2.8l-.6-.2z" fill="{skin}" stroke="{out}" stroke-width=".35"/>'
        + zap_svg
    )
    el_g = rig.joint(uid, f"el{side}", delay, (sx, -42.4), fore)

    upper = (
        f'<path d="M{f(sx-1.8)},-57.4q1.8-1.6 3.6,0l-.3,15.2h-3z" fill="{suit}" stroke="{out}" stroke-width=".5"/>'
        f'<path d="M{f(sx-1.4)},-56.2v13" stroke="{hi}" stroke-width=".6" opacity=".75"/>'
        + el_g
    )
    return rig.joint(uid, f"sh{side}", delay, (sx, -56.6), upper)


def _draw_head(c: dict[str, str], uid: str, delay: Any) -> str:
    skin = c["silence_skin"]
    hi = c["silence_skin_hi"]
    sh = c["silence_skin_sh"]
    void = c["silence_void"]
    out = c["silence_outline"]

    head = (
        f'<rect x="-2.2" y="-61" width="4.4" height="4.4" fill="{sh}" stroke="{out}" stroke-width=".4"/>'
        f'<path d="M-5.4,-68.4Q-6,-75.6 .6,-76Q6.8,-75.8 6.8,-68.6Q6.6,-63.8 3.6,-62.2Q1.6,-59.6 -1.8,-59.6Q-4.8,-59.8 -5.4,-64.2Z" fill="{skin}" stroke="{out}" stroke-width=".7"/>'
        f'<path d="M1.8,-75.2Q6.2,-73.8 6.2,-68.4Q6,-64.2 3.2,-62.8Q4.2,-68.8 1.8,-75.2Z" fill="{sh}" opacity=".62"/>'
        f'<path d="M-3.8,-71.6Q-2.2,-75 1.6,-74.8" fill="none" stroke="{hi}" stroke-width="1.2"/>'
        f'<path d="M-4.6,-68.6Q-3.2,-70.4 -1.4,-68.8Q-2,-66.2 -4,-66.4Z" fill="{sh}" opacity=".92"/>'
        f'<path d="M-4.1,-68.3Q-3.1,-69.4 -2,-68.4Q-2.4,-66.9 -3.7,-67.1Z" fill="{void}" opacity=".72"/>'
        f'<path d="M-4.6,-65.2l.6,1" stroke="{sh}" stroke-width=".6"/>'
        f'<ellipse cx="-3.6" cy="-62" rx="1.25" ry="1.9" fill="{void}" stroke="{sh}" stroke-width=".5"/>'
        f'<path d="M-1.2,-66.4Q.6,-64.8 -.6,-61.6" fill="none" stroke="{sh}" stroke-width=".5" opacity=".7"/>'
    )
    return rig.joint(uid, "head", delay, (0.0, -59.0), head)


def draw(c: dict[str, str], uid: str, delay: Any = 0, **kwargs: Any) -> tuple[str, str]:
    """Render The Silence standing mid-strip with flicker, tally marks, and finger lightning."""
    safe_uid = rig.slug(uid)
    total_s = float(kwargs.get("total_s") or rig.CYCLE)
    action_seq = kwargs.get("action_seq") or ACTION_SEQ
    suit = c["silence_suit"]
    hi = c["silence_suit_hi"]
    sh = c["silence_suit_sh"]
    shirt = c["silence_shirt"]
    out = c["silence_outline"]

    legs = (
        f'<path d="M.4,-37.4h4.4l-.8,36.2h-2.8z" fill="{sh}" stroke="{out}" stroke-width=".5"/>'
        f'<path d="M-4.2,-37.4h4.6l-.8,36.2h-3z" fill="{suit}" stroke="{out}" stroke-width=".6"/>'
        f'<path d="M-3.4,-35.8l.6,33.4" stroke="{hi}" stroke-width=".6" opacity=".72"/>'
        f'<path d="M-6.4,-1.4h6V0h-6.6zM-.4,-1.4h5.4V0h-5.4z" fill="{out}" stroke="{hi}" stroke-width=".25"/>'
    )
    torso = (
        f'<path d="M-5.8,-57.4Q0,-59.4 5.8,-57.4L4.8,-36.8H-4.8Z" fill="{suit}" stroke="{out}" stroke-width=".7"/>'
        f'<path d="M1.6,-58L5.8,-57.4L4.8,-36.8H1.4Z" fill="{sh}" opacity=".65"/>'
        f'<path d="M-3.4,-57.4H.8L-1.4,-48.2Z" fill="{shirt}" stroke="{out}" stroke-width=".3"/>'
        f'<path d="M-1.9,-57.4H-.9l.1,8l-.6,1.6l-.6-1.6z" fill="{out}"/>'
        f'<path d="M-4.8,-56.6l.8,18.6" stroke="{hi}" stroke-width=".8"/>'
        f'<path d="M-3.8,-57l2,9.4M1.2,-57l-2.2,9.4" stroke="{hi}" stroke-width=".5" opacity=".75"/>'
    )

    arm_b = _draw_arm(c, safe_uid, delay, "B", 3.4, True)
    arm_f = _draw_arm(c, safe_uid, delay, "F", -2.6, False)
    head_g = _draw_head(c, safe_uid, delay)

    flick_g = f'<g class="j {rig.joint_class(safe_uid, "flick")}">{legs}{arm_b}{torso}{head_g}{arm_f}</g>'
    t1 = f'<g class="j {rig.joint_class(safe_uid, "tall1")}">{_tally_mark(c, -28, -68, 0.95)}</g>'
    t2 = f'<g class="j {rig.joint_class(safe_uid, "tall2")}">{_tally_mark(c, 16, -78, 0.88)}</g>'
    t3 = f'<g class="j {rig.joint_class(safe_uid, "tall3")}">{_tally_mark(c, 14, -52, 0.85)}</g>'

    svg = f'<g class="sp-{safe_uid}">{rig.shadow(rx=11.0, ry=2.1, opacity=0.22)}{flick_g}{t1}{t2}{t3}</g>'

    css_body = rig.pose_css(safe_uid, action_seq, POSES, total_s, delay=delay, timing="ease-in-out")
    css_tall = rig.pose_css(safe_uid, TALLY_SEQ, TALLY_POSES, total_s, delay=delay, timing="steps(1,end)")
    css_zap = rig.pose_css(safe_uid, ZAP_SEQ, ZAP_POSES, total_s, delay=delay, timing="steps(1,end)")
    css = "\n".join(part for part in (css_body, css_tall, css_zap) if part)
    return svg, css

"""Classic silver/steel Cyberman sprite module with stiff mechanical gait.

Local units, origin (0, 0) = feet bottom-centre, facing -x.
HEIGHT = 74.0 (~41 px tall at SPRITE = 0.55).
Uses the full jointed walk rig with GAIT = "stiff".
"""

from __future__ import annotations

from typing import Any

from .. import rig

HEIGHT = 74.0
GAIT = "stiff"

COLORS: dict[str, dict[str, str]] = {
    "dark": {
        "cyb_hi": "#dde6f2",
        "cyb_base": "#9aa8ba",
        "cyb_mid": "#6d7b8f",
        "cyb_dark": "#424c5c",
        "cyb_edge": "#1e2430",
        "cyb_under": "#272e3b",
        "cyb_under_rib": "#3b4557",
        "cyb_pipe": "#333c4d",
        "cyb_pipe_hi": "#6e7c91",
        "cyb_eye": "#0e131c",
        "cyb_eye_glint": "#8ce8ff",
        "cyb_unit": "#30394a",
        "cyb_unit_hi": "#78869c",
        "cyb_led_red": "#ff5f56",
        "cyb_led_cyan": "#5ce1ff",
        "cyb_spec": "#f4f8ff",
    },
    "light": {
        "cyb_hi": "#cdd6e3",
        "cyb_base": "#8694a8",
        "cyb_mid": "#5d6a7d",
        "cyb_dark": "#384152",
        "cyb_edge": "#1a202b",
        "cyb_under": "#232a36",
        "cyb_under_rib": "#3a4454",
        "cyb_pipe": "#293140",
        "cyb_pipe_hi": "#606e82",
        "cyb_eye": "#0b0f17",
        "cyb_eye_glint": "#3ab8e6",
        "cyb_unit": "#2a3242",
        "cyb_unit_hi": "#6e7c91",
        "cyb_led_red": "#d93025",
        "cyb_led_cyan": "#168aad",
        "cyb_spec": "#eef4fc",
    },
}


def _arm_svg(
    c: dict[str, str],
    uid: str,
    delay: Any,
    sh_part: str,
    el_part: str,
    sh_xy: tuple[float, float],
    el_xy: tuple[float, float],
    is_back: bool,
) -> str:
    """Build a jointed armoured Cyberman arm hanging straight down from sh_xy."""
    sx, sy = sh_xy
    ex, ey = el_xy
    f = rig.fmt
    base = c["cyb_mid"] if is_back else c["cyb_base"]
    hi = c["cyb_base"] if is_back else c["cyb_hi"]
    dk = c["cyb_dark"]
    edge = c["cyb_edge"]
    under = c["cyb_under"]
    rib = c["cyb_under_rib"]

    # Forearm gauntlet + cyber fist (elbow pivot at ex, ey)
    forearm_inner = (
        # Dark ribbed elbow joint
        f'<circle cx="{f(ex)}" cy="{f(ey)}" r="2.7" fill="{under}" stroke="{edge}" stroke-width="0.45"/>'
        f'<line x1="{f(ex - 2.3)}" y1="{f(ey)}" x2="{f(ex + 2.3)}" y2="{f(ey)}" stroke="{rib}" stroke-width="0.55"/>'
        # Armoured bracer / gauntlet
        f'<path d="M{f(ex - 3.0)} {f(ey + 1.8)}L{f(ex + 2.9)} {f(ey + 1.8)}L{f(ex + 2.5)} {f(ey + 11.2)}L{f(ex - 2.8)} {f(ey + 11.2)}Z" '
        f'fill="{base}" stroke="{edge}" stroke-width="0.55" stroke-linejoin="round"/>'
        f'<rect x="{f(ex - 2.8)}" y="{f(ey + 2.2)}" width="1.8" height="8.6" fill="{hi}" opacity="0.72"/>'
        f'<rect x="{f(ex + 0.9)}" y="{f(ey + 2.2)}" width="1.6" height="8.6" fill="{dk}" opacity="0.55"/>'
        # Wrist cuff band
        f'<rect x="{f(ex - 2.9)}" y="{f(ey + 10.6)}" width="5.5" height="1.5" rx="0.5" fill="{dk}"/>'
        # Heavy clenched cyber fist
        f'<path d="M{f(ex - 2.6)} {f(ey + 11.9)}L{f(ex + 2.2)} {f(ey + 11.9)}L{f(ex + 2.0)} {f(ey + 15.8)}C{f(ex + 1.8)} {f(ey + 16.5)} {f(ex - 2.2)} {f(ey + 16.5)} {f(ex - 2.8)} {f(ey + 15.6)}Z" '
        f'fill="{under}" stroke="{edge}" stroke-width="0.5"/>'
        f'<rect x="{f(ex - 2.4)}" y="{f(ey + 12.6)}" width="2.8" height="1.3" rx="0.4" fill="{hi}" opacity="0.7"/>'
        f'<line x1="{f(ex - 2.4)}" y1="{f(ey + 14.3)}" x2="{f(ex + 1.8)}" y2="{f(ey + 14.3)}" stroke="{rib}" stroke-width="0.5"/>'
    )
    elbow_svg = rig.joint(uid, el_part, delay, el_xy, forearm_inner)

    # Upper arm + domed pauldron (shoulder pivot at sx, sy)
    upper_inner = (
        # Dark ribbed shoulder socket
        f'<circle cx="{f(sx)}" cy="{f(sy + 0.4)}" r="3.4" fill="{under}" stroke="{edge}" stroke-width="0.45"/>'
        # Armoured bicep tube
        f'<path d="M{f(sx - 3.3)} {f(sy + 1.6)}L{f(sx + 3.2)} {f(sy + 1.6)}L{f(sx + 2.8)} {f(ey - 1.2)}L{f(sx - 2.9)} {f(ey - 1.2)}Z" '
        f'fill="{base}" stroke="{edge}" stroke-width="0.55"/>'
        f'<rect x="{f(sx - 3.0)}" y="{f(sy + 2.0)}" width="1.9" height="{f(ey - sy - 3.6)}" fill="{hi}" opacity="0.7"/>'
        f'<rect x="{f(sx + 1.1)}" y="{f(sy + 2.0)}" width="1.6" height="{f(ey - sy - 3.6)}" fill="{dk}" opacity="0.5"/>'
        # Curved shoulder pauldron armour cap
        f'<path d="M{f(sx - 4.4)} {f(sy + 2.2)}C{f(sx - 4.6)} {f(sy - 3.4)} {f(sx - 1.6)} {f(sy - 4.6)} {f(sx + 1.0)} {f(sy - 4.4)}C{f(sx + 3.8)} {f(sy - 4.0)} {f(sx + 4.4)} {f(sy - 1.2)} {f(sx + 4.1)} {f(sy + 2.2)}Z" '
        f'fill="{base}" stroke="{edge}" stroke-width="0.55"/>'
        f'<path d="M{f(sx - 3.6)} {f(sy + 1.4)}C{f(sx - 3.6)} {f(sy - 2.6)} {f(sx - 1.6)} {f(sy - 3.7)} {f(sx + 0.4)} {f(sy - 3.7)}" '
        f'stroke="{hi}" stroke-width="1.0" fill="none" stroke-linecap="round" opacity="0.82"/>'
        + elbow_svg
    )
    return rig.joint(uid, sh_part, delay, sh_xy, upper_inner)


def _leg_svg(
    c: dict[str, str],
    uid: str,
    delay: Any,
    hip_part: str,
    knee_part: str,
    ankle_part: str,
    hip_x: float,
    is_back: bool,
) -> str:
    """Build a jointed armoured Cyberman leg with heavy boot resting flat on y=0.

    Hip pivot: (hip_x, -33.0)
    Knee pivot: (hip_x, -17.0)
    Ankle pivot: (hip_x, -4.0)
    Boot sole bottom: y = 0.0
    """
    f = rig.fmt
    base = c["cyb_mid"] if is_back else c["cyb_base"]
    hi = c["cyb_base"] if is_back else c["cyb_hi"]
    dk = c["cyb_dark"]
    edge = c["cyb_edge"]
    under = c["cyb_under"]
    rib = c["cyb_under_rib"]

    # Heavy armoured boot (ankle pivot at (hip_x, -4.0), sole flush on y = 0.0)
    boot_inner = (
        f'<path d="M{f(hip_x - 3.3)} -5.2L{f(hip_x + 3.1)} -5.2L{f(hip_x + 3.2)} -0.9L{f(hip_x - 6.0)} -0.9C{f(hip_x - 6.2)} -2.8 {f(hip_x - 4.9)} -4.1 {f(hip_x - 3.3)} -5.2Z" '
        f'fill="{base}" stroke="{edge}" stroke-width="0.55" stroke-linejoin="round"/>'
        # Highlight bevel on boot front & instep
        f'<path d="M{f(hip_x - 5.1)} -2.4L{f(hip_x - 3.1)} -4.6L{f(hip_x - 1.2)} -4.6L{f(hip_x - 1.6)} -1.2L{f(hip_x - 5.5)} -1.2Z" '
        f'fill="{hi}" opacity="0.72"/>'
        # Heavy dark rubberized treaded sole ending strictly at y = 0
        f'<path d="M{f(hip_x - 6.1)} -1.4L{f(hip_x + 3.2)} -1.4L{f(hip_x + 3.2)} 0L{f(hip_x - 6.1)} 0Z" '
        f'fill="{under}" stroke="{edge}" stroke-width="0.4"/>'
        f'<path d="M{f(hip_x - 5.5)} -0.4L{f(hip_x + 2.6)} -0.4" stroke="{rib}" stroke-width="0.4" opacity="0.7"/>'
    )
    ankle_svg = rig.joint(uid, ankle_part, delay, (hip_x, -4.0), boot_inner)

    # Shin guard / greave (knee pivot at (hip_x, -17.0))
    shin_inner = (
        # Dark ribbed knee joint behind guard
        f'<circle cx="{f(hip_x)}" cy="-17.0" r="3.4" fill="{under}" stroke="{edge}" stroke-width="0.45"/>'
        f'<line x1="{f(hip_x - 2.9)}" y1="-17.0" x2="{f(hip_x + 2.9)}" y2="-17.0" stroke="{rib}" stroke-width="0.6"/>'
        # Armoured greave
        f'<path d="M{f(hip_x - 3.9)} -15.6L{f(hip_x + 3.8)} -15.6L{f(hip_x + 3.2)} -4.6L{f(hip_x - 3.3)} -4.6Z" '
        f'fill="{base}" stroke="{edge}" stroke-width="0.55" stroke-linejoin="round"/>'
        f'<path d="M{f(hip_x - 3.6)} -15.2L{f(hip_x - 1.4)} -15.2L{f(hip_x - 1.1)} -5.0L{f(hip_x - 3.0)} -5.0Z" '
        f'fill="{hi}" opacity="0.74"/>'
        f'<path d="M{f(hip_x + 1.5)} -15.2L{f(hip_x + 3.4)} -15.2L{f(hip_x + 2.9)} -5.0L{f(hip_x + 1.3)} -5.0Z" '
        f'fill="{dk}" opacity="0.58"/>'
        # Front knee armour cap
        f'<path d="M{f(hip_x - 4.4)} -18.2L{f(hip_x + 0.8)} -18.2L{f(hip_x + 0.6)} -15.0L{f(hip_x - 4.2)} -15.0Z" '
        f'fill="{hi}" stroke="{edge}" stroke-width="0.5" stroke-linejoin="round"/>'
        + ankle_svg
    )
    knee_svg = rig.joint(uid, knee_part, delay, (hip_x, -17.0), shin_inner)

    # Thigh plate (hip pivot at (hip_x, -33.0))
    thigh_inner = (
        f'<path d="M{f(hip_x - 4.4)} -34.2L{f(hip_x + 4.4)} -34.2L{f(hip_x + 3.8)} -18.0L{f(hip_x - 3.9)} -18.0Z" '
        f'fill="{base}" stroke="{edge}" stroke-width="0.55" stroke-linejoin="round"/>'
        f'<path d="M{f(hip_x - 4.0)} -33.6L{f(hip_x - 1.4)} -33.6L{f(hip_x - 1.2)} -18.4L{f(hip_x - 3.5)} -18.4Z" '
        f'fill="{hi}" opacity="0.7"/>'
        f'<path d="M{f(hip_x + 1.6)} -33.6L{f(hip_x + 4.0)} -33.6L{f(hip_x + 3.5)} -18.4L{f(hip_x + 1.4)} -18.4Z" '
        f'fill="{dk}" opacity="0.55"/>'
        # Subtle mid-thigh armour seam
        f'<line x1="{f(hip_x - 4.0)}" y1="-26.2" x2="{f(hip_x + 3.9)}" y2="-26.2" stroke="{edge}" stroke-width="0.45" opacity="0.65"/>'
        + knee_svg
    )
    return rig.joint(uid, hip_part, delay, (hip_x, -33.0), thigh_inner)


def _head_svg(c: dict[str, str], uid: str, delay: Any) -> str:
    """Iconic handlebar Cyberman helmet facing -x (head pivot at (-0.5, -59.0))."""
    hi = c["cyb_hi"]
    base = c["cyb_base"]
    mid = c["cyb_mid"]
    dk = c["cyb_dark"]
    edge = c["cyb_edge"]
    under = c["cyb_under"]
    rib = c["cyb_under_rib"]
    eye = c["cyb_eye"]
    glint = c["cyb_eye_glint"]
    spec = c["cyb_spec"]

    head_inner = (
        # Ribbed dark under-suit neck cylinder
        f'<rect x="-4.0" y="-62.2" width="7.8" height="4.8" fill="{under}" stroke="{edge}" stroke-width="0.45"/>'
        f'<line x1="-3.8" y1="-60.8" x2="3.6" y2="-60.8" stroke="{rib}" stroke-width="0.6"/>'
        f'<line x1="-3.8" y1="-59.2" x2="3.6" y2="-59.2" stroke="{rib}" stroke-width="0.6"/>'
        # Back neck breathing tube
        f'<path d="M2.6-62.2C4.6-61.6 5.2-59.0 4.4-56.8" stroke="{c["cyb_pipe"]}" stroke-width="1.5" fill="none" stroke-linecap="round"/>'
        # Iconic smooth rounded handlebar helmet skull
        f'<path d="M-5.4-61.6C-6.2-62.6 -6.4-65.0 -6.0-67.4C-5.5-70.8 -2.8-72.4 0.2-72.4C3.6-72.4 5.8-70.2 5.9-66.6C6.0-63.8 5.2-61.8 3.6-60.8L-3.8-60.8C-4.5-61.0 -5.0-61.2 -5.4-61.6Z" '
        f'fill="{base}" stroke="{edge}" stroke-width="0.6"/>'
        # Front-left face shading & specular forehead
        f'<path d="M-5.6-66.8C-5.2-70.2 -3.2-71.7 -0.8-71.9C-2.6-69.8 -2.8-65.6 -2.2-61.3L-3.8-61.3C-5.2-62.0 -5.9-64.2 -5.6-66.8Z" '
        f'fill="{hi}" opacity="0.72"/>'
        # Back helmet shadow
        f'<path d="M2.0-71.8C4.4-71.0 5.6-68.8 5.6-66.4C5.7-63.8 4.8-62.0 3.2-61.2L1.2-61.2C2.4-63.4 2.8-67.6 2.0-71.8Z" '
        f'fill="{dk}" opacity="0.6"/>'
        # Handlebar arch rising above top of helmet (the signature Cyberman silhouette!)
        f'<path d="M-3.6-71.2L-3.4-73.2C-3.2-73.9 -0.8-74.1 1.6-73.8C3.2-73.6 4.0-72.2 4.0-69.2L4.0-66.2" '
        f'stroke="{edge}" stroke-width="2.1" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<path d="M-3.6-71.2L-3.4-73.2C-3.2-73.9 -0.8-74.1 1.6-73.8C3.2-73.6 4.0-72.2 4.0-69.2L4.0-66.2" '
        f'stroke="{hi}" stroke-width="1.25" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
        # Iconic side ear-disc cap where handlebar connects
        f'<circle cx="4.0" cy="-65.6" r="2.2" fill="{mid}" stroke="{edge}" stroke-width="0.5"/>'
        f'<circle cx="3.8" cy="-65.8" r="1.0" fill="{hi}" opacity="0.8"/>'
        # Brow ridge glint
        f'<path d="M-4.8-69.4C-3.6-70.8 -1.8-71.5 0.0-71.5" stroke="{spec}" stroke-width="0.7" fill="none" stroke-linecap="round" opacity="0.75"/>'
        # Chin & cheek seam
        f'<path d="M-5.8-64.6L-2.0-64.4L0.2-65.4" stroke="{edge}" stroke-width="0.4" fill="none" opacity="0.65"/>'
        # Blank emotionless hollow dark eye slit (facing -x)
        f'<path d="M-5.9-67.4L-2.2-67.4L-2.4-65.6L-5.8-65.7Z" fill="{eye}"/>'
        f'<rect x="-5.4" y="-66.8" width="1.9" height="0.55" rx="0.2" fill="{glint}" opacity="0.72"/>'
        # Classic rectangular horizontal mouth grille slit
        f'<rect x="-5.8" y="-63.6" width="3.5" height="1.5" rx="0.3" fill="{eye}"/>'
        f'<line x1="-5.2" y1="-63.6" x2="-5.2" y2="-62.1" stroke="{mid}" stroke-width="0.45"/>'
        f'<line x1="-4.3" y1="-63.6" x2="-4.3" y2="-62.1" stroke="{mid}" stroke-width="0.45"/>'
        f'<line x1="-3.4" y1="-63.6" x2="-3.4" y2="-62.1" stroke="{mid}" stroke-width="0.45"/>'
        # Chin strap / lower jaw lip
        f'<path d="M-5.5-61.6L-1.8-61.4" stroke="{hi}" stroke-width="0.5" opacity="0.7"/>'
    )
    return rig.joint(uid, "head", delay, (-0.5, -59.0), head_inner)


def _torso_svg(c: dict[str, str], uid: str, delay: Any) -> str:
    """Broad armoured Cyberman torso with chest control unit, breather pipes, and waist belt."""
    hi = c["cyb_hi"]
    base = c["cyb_base"]
    mid = c["cyb_mid"]
    dk = c["cyb_dark"]
    edge = c["cyb_edge"]
    under = c["cyb_under"]
    rib = c["cyb_under_rib"]
    pipe = c["cyb_pipe"]
    pipe_hi = c["cyb_pipe_hi"]
    unit = c["cyb_unit"]
    unit_hi = c["cyb_unit_hi"]

    torso_inner = (
        # Ribbed dark abdomen under-suit core
        f'<path d="M-6.2-44.0L5.6-44.0L5.0-34.0L-5.6-34.0Z" fill="{under}" stroke="{edge}" stroke-width="0.5"/>'
        f'<line x1="-5.8" y1="-41.4" x2="5.2" y2="-41.4" stroke="{rib}" stroke-width="0.7"/>'
        f'<line x1="-5.6" y1="-39.0" x2="5.0" y2="-39.0" stroke="{rib}" stroke-width="0.7"/>'
        f'<line x1="-5.5" y1="-36.6" x2="4.9" y2="-36.6" stroke="{rib}" stroke-width="0.7"/>'
        # Broad armoured chestplate (imposing classic Cyberman silhouette)
        f'<path d="M-8.6-57.6L8.4-57.6L7.6-43.0L-7.4-43.0Z" '
        f'fill="{base}" stroke="{edge}" stroke-width="0.6" stroke-linejoin="round"/>'
        # Front-left chest lit facet
        f'<path d="M-8.2-57.1L-2.0-57.1L-1.8-43.5L-7.0-43.5Z" fill="{hi}" opacity="0.74"/>'
        # Rear-right chest shadow facet
        f'<path d="M3.6-57.1L8.0-57.1L7.2-43.5L3.0-43.5Z" fill="{dk}" opacity="0.62"/>'
        # Collar rim & neck armour yoke
        f'<path d="M-7.8-58.4L7.8-58.4L8.6-56.2L-8.6-56.2Z" fill="{hi}" stroke="{edge}" stroke-width="0.5"/>'
        # Iconic chest pipes / tubes curving from chest unit along ribs
        f'<path d="M-4.6-48.0C-6.6-44.6 -5.8-40.8 -2.2-39.2" stroke="{pipe}" stroke-width="2.0" fill="none" stroke-linecap="round"/>'
        f'<path d="M-4.6-48.0C-6.6-44.6 -5.8-40.8 -2.2-39.2" stroke="{pipe_hi}" stroke-width="0.65" fill="none" stroke-linecap="round"/>'
        f'<path d="M-2.2-48.0C-2.8-43.6 -0.8-40.4 3.4-39.4" stroke="{pipe}" stroke-width="2.0" fill="none" stroke-linecap="round"/>'
        f'<path d="M-2.2-48.0C-2.8-43.6 -0.8-40.4 3.4-39.4" stroke="{pipe_hi}" stroke-width="0.65" fill="none" stroke-linecap="round"/>'
        f'<path d="M0.8-48.2C2.6-45.0 5.4-43.8 7.0-41.6" stroke="{pipe}" stroke-width="1.6" fill="none" stroke-linecap="round"/>'
        # Prominent chest control unit (protruding slightly forward -x)
        f'<rect x="-9.4" y="-54.4" width="7.2" height="8.4" rx="0.9" fill="{mid}" stroke="{edge}" stroke-width="0.55"/>'
        f'<rect x="-9.0" y="-54.0" width="6.0" height="7.6" rx="0.5" fill="{unit}"/>'
        f'<rect x="-8.8" y="-53.6" width="2.0" height="6.8" fill="{unit_hi}" opacity="0.38"/>'
        # Indicator lights & grilles on chest unit
        f'<rect x="-8.2" y="-53.1" width="4.0" height="1.25" rx="0.3" fill="{c["cyb_led_cyan"]}" opacity="0.92"/>'
        f'<circle cx="-7.5" cy="-50.5" r="0.7" fill="{c["cyb_led_red"]}"/>'
        f'<circle cx="-5.5" cy="-50.5" r="0.7" fill="{hi}"/>'
        f'<line x1="-8.2" y1="-48.4" x2="-4.0" y2="-48.4" stroke="{hi}" stroke-width="0.55" opacity="0.72"/>'
        f'<line x1="-8.2" y1="-47.2" x2="-4.0" y2="-47.2" stroke="{hi}" stroke-width="0.55" opacity="0.72"/>'
        # Side chest harness buckle straps
        f'<rect x="-2.2" y="-52.2" width="9.6" height="1.7" fill="{dk}" opacity="0.78"/>'
        # Heavy armoured waist belt & pelvis block
        f'<path d="M-6.4-35.8L6.0-35.8L6.4-31.6L-6.6-31.6Z" fill="{base}" stroke="{edge}" stroke-width="0.55" stroke-linejoin="round"/>'
        f'<rect x="-7.0" y="-36.2" width="3.6" height="2.4" rx="0.4" fill="{hi}" stroke="{edge}" stroke-width="0.45"/>'
        f'<path d="M-5.8-34.0L-2.0-34.0L-2.0-31.8L-6.0-31.8Z" fill="{hi}" opacity="0.6"/>'
        f'<path d="M2.6-35.5L5.8-35.5L6.1-31.8L2.4-31.8Z" fill="{dk}" opacity="0.65"/>'
        # Head nested inside torso so lean/sway carries it naturally
        + _head_svg(c, uid, delay)
    )
    return rig.joint(uid, "torso", delay, (0.0, -34.0), torso_inner)


def draw(c: dict[str, str], uid: str, delay: Any = 0, **kwargs: Any) -> tuple[str, str]:
    """Render a classic Cyberman facing -x with stiff mechanical walk cycle."""
    walk_intervals = kwargs.get("walk_intervals") or []
    total_s = float(kwargs.get("total_s", 0.0) or 0.0)
    phase = float(kwargs.get("phase", 0.0) or 0.0)
    step = float(kwargs.get("step", 0.44) or 0.44)

    # Exact rig nesting order: body -> hipB, shB, torso(->head), hipF, shF
    body_inner = (
        _leg_svg(c, uid, delay, "hipB", "kneeB", "ankleB", hip_x=1.2, is_back=True)
        + _arm_svg(c, uid, delay, "shB", "elB", sh_xy=(2.0, -54.0), el_xy=(2.0, -42.2), is_back=True)
        + _torso_svg(c, uid, delay)
        + _leg_svg(c, uid, delay, "hipF", "kneeF", "ankleF", hip_x=-0.8, is_back=False)
        + _arm_svg(c, uid, delay, "shF", "elF", sh_xy=(-0.6, -54.0), el_xy=(-0.6, -42.2), is_back=False)
    )
    body_svg = rig.joint(uid, "body", delay, (0.0, 0.0), body_inner)
    svg = rig.shadow(rx=14.0, ry=2.6, opacity=0.25, cx=-0.5, cy=0.0) + body_svg

    css = ""
    if walk_intervals and total_s > 0:
        css = rig.gait_css(
            uid,
            walk_intervals,
            total_s,
            step=step,
            preset=GAIT,
            delay=delay,
            phase=phase,
        )
    return svg, css

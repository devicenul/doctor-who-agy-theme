"""Silurian warrior sprite module for the Doctor Who theme.

Local coordinates: origin (0, 0) = feet bottom-centre, facing -x, ~70 units tall.
Reptilian warrior with scaly olive-green skin, prominent sweeping dorsal head
crest and brow ridge, worn leather tunic & shoulder pauldrons, studded belt,
clawed hands/feet, and crouched predatory posture using the "predatory" gait.
"""

from __future__ import annotations

from typing import Any

try:
    from .. import rig
except ImportError:  # pragma: no cover - direct import fallback
    import rig  # type: ignore[no-redef]

HEIGHT = 70.0
GAIT = "predatory"

COLORS: dict[str, dict[str, str]] = {
    "dark": {
        "silurian_skin": "#5d8c50",
        "silurian_skin_hi": "#8bbd77",
        "silurian_skin_sh": "#36542e",
        "silurian_crest": "#8e7e3c",
        "silurian_crest_hi": "#c2b05b",
        "silurian_leather": "#6e462d",
        "silurian_leather_hi": "#966341",
        "silurian_leather_sh": "#422818",
        "silurian_bronze": "#b38742",
        "silurian_wrap": "#263322",
        "silurian_eye": "#f7c948",
        "silurian_third_eye": "#ff923b",
        "silurian_claw": "#ded7bf",
        "silurian_outline": "#121f11",
    },
    "light": {
        "silurian_skin": "#46703c",
        "silurian_skin_hi": "#6e9e5e",
        "silurian_skin_sh": "#26401f",
        "silurian_crest": "#78692c",
        "silurian_crest_hi": "#a69342",
        "silurian_leather": "#5c3721",
        "silurian_leather_hi": "#805032",
        "silurian_leather_sh": "#361e11",
        "silurian_bronze": "#8c6227",
        "silurian_wrap": "#1e291b",
        "silurian_eye": "#e09f0b",
        "silurian_third_eye": "#e06014",
        "silurian_claw": "#bfb699",
        "silurian_outline": "#131e11",
    },
}


def _draw_foot(c: dict[str, str], cx: float, front: bool) -> str:
    skin = c["silurian_skin"] if front else c["silurian_skin_sh"]
    hi = c["silurian_skin_hi"] if front else c["silurian_skin"]
    claw = c["silurian_claw"]
    out = c["silurian_outline"]
    # Three-toed reptilian clawed foot planted flat on y=0
    return (
        f'<path d="M{rig.fmt(cx-2.4)},-4.8L{rig.fmt(cx+2.6)},-4.6'
        f'L{rig.fmt(cx+4.0)},-1.2L{rig.fmt(cx+3.4)},0L{rig.fmt(cx-7.8)},0'
        f'Q{rig.fmt(cx-7.0)},-2.4 {rig.fmt(cx-2.4)},-4.8Z" '
        f'fill="{skin}" stroke="{out}" stroke-width="0.75" stroke-linejoin="round"/>'
        # Curved toe claws gripping y=0
        f'<path d="M{rig.fmt(cx-7.2)},-0.6L{rig.fmt(cx-10.0)},0L{rig.fmt(cx-6.8)},-1.7Z" '
        f'fill="{claw}" stroke="{out}" stroke-width="0.45"/>'
        f'<path d="M{rig.fmt(cx-5.8)},-2.1L{rig.fmt(cx-8.4)},-1.9L{rig.fmt(cx-4.6)},-3.1Z" '
        f'fill="{claw}" stroke="{out}" stroke-width="0.4"/>'
        f'<path d="M{rig.fmt(cx-6.2)},-2.5L{rig.fmt(cx-2.2)},-4.0" '
        f'stroke="{hi}" stroke-width="0.75" stroke-linecap="round"/>'
    )


def _draw_leg(c: dict[str, str], uid: str, delay: Any, side: str, hip_x: float) -> str:
    front = side == "F"
    skin = c["silurian_skin"] if front else c["silurian_skin_sh"]
    hi = c["silurian_skin_hi"] if front else c["silurian_skin"]
    sh = c["silurian_skin_sh"] if front else c["silurian_wrap"]
    wrap = c["silurian_wrap"]
    leather = c["silurian_leather"] if front else c["silurian_leather_sh"]
    out = c["silurian_outline"]

    # Subtle forward knee crouch while keeping foot bottom strictly at y=0
    knee_x = hip_x - 1.6
    ankle_x = hip_x + 0.6

    ankle_svg = _draw_foot(c, ankle_x, front)
    ankle_g = rig.joint(uid, f"ankle{side}", delay, (ankle_x, -3.0), ankle_svg)

    # Lean muscular scaly shin with curved calf and leather shin-wraps
    shin_svg = (
        f'<path d="M{rig.fmt(knee_x-2.8)},-17.8Q{rig.fmt(knee_x+2.6)},-17.6 {rig.fmt(knee_x+3.4)},-12.8'
        f'Q{rig.fmt(ankle_x+2.8)},-7.6 {rig.fmt(ankle_x+2.2)},-3.2L{rig.fmt(ankle_x-2.0)},-3.2'
        f'Q{rig.fmt(ankle_x-2.6)},-10.2 {rig.fmt(knee_x-2.8)},-17.8Z" '
        f'fill="{skin}" stroke="{out}" stroke-width="0.75" stroke-linejoin="round"/>'
        # Criss-crossed shin strap wrappings
        f'<path d="M{rig.fmt(knee_x-2.1)},-12.6L{rig.fmt(knee_x+2.6)},-11.2'
        f'M{rig.fmt(knee_x-1.6)},-9.2L{rig.fmt(axle_r := ankle_x+2.1)},-8.0'
        f'M{rig.fmt(ankle_x-1.9)},-5.8L{rig.fmt(axle_r)},-5.2" '
        f'stroke="{leather}" stroke-width="1.35" stroke-linecap="round"/>'
        # Scale highlight ridge
        f'<line x1="{rig.fmt(knee_x-2.0)}" y1="-16.2" x2="{rig.fmt(ankle_x-1.2)}" y2="-4.5" '
        f'stroke="{hi}" stroke-width="0.85" stroke-linecap="round"/>'
        + ankle_g
    )
    knee_g = rig.joint(uid, f"knee{side}", delay, (knee_x, -17.0), shin_svg)

    # Muscular curved reptilian thigh
    thigh_svg = (
        f'<path d="M{rig.fmt(hip_x-3.8)},-33.2Q{rig.fmt(hip_x+3.8)},-33.2 {rig.fmt(hip_x+4.2)},-25.8'
        f'Q{rig.fmt(knee_x+3.6)},-20.0 {rig.fmt(knee_x+2.8)},-16.4L{rig.fmt(knee_x-3.0)},-16.8'
        f'Q{rig.fmt(hip_x-4.2)},-24.8 {rig.fmt(hip_x-3.8)},-33.2Z" '
        f'fill="{skin}" stroke="{out}" stroke-width="0.75" stroke-linejoin="round"/>'
        # Reptile thigh mottling/scales
        f'<circle cx="{rig.fmt(hip_x-1.0)}" cy="-26.5" r="0.85" fill="{sh}" opacity="0.75"/>'
        f'<circle cx="{rig.fmt(hip_x+0.8)}" cy="-23.0" r="0.75" fill="{sh}" opacity="0.75"/>'
        f'<circle cx="{rig.fmt(knee_x-0.6)}" cy="-20.2" r="0.7" fill="{sh}" opacity="0.7"/>'
        f'<path d="M{rig.fmt(hip_x-3.0)},-31.2L{rig.fmt(knee_x-2.3)},-18.6" '
        f'stroke="{hi}" stroke-width="0.95" stroke-linecap="round"/>'
        f'<line x1="{rig.fmt(hip_x+2.5)}" y1="-31.4" x2="{rig.fmt(knee_x+1.8)}" y2="-18.0" '
        f'stroke="{wrap}" stroke-width="1.0" opacity="0.55"/>'
        + knee_g
    )
    return rig.joint(uid, f"hip{side}", delay, (hip_x, -32.0), thigh_svg)


def _draw_claws(c: dict[str, str], x: float, y: float, scale: float = 1.0) -> str:
    claw = c["silurian_claw"]
    out = c["silurian_outline"]
    s = scale
    return (
        f'<path d="M{rig.fmt(x)},{rig.fmt(y)}L{rig.fmt(x-4.2*s)},{rig.fmt(y+0.8*s)}'
        f'L{rig.fmt(x-0.6*s)},{rig.fmt(y+1.4*s)}Z" fill="{claw}" stroke="{out}" stroke-width="0.4"/>'
        f'<path d="M{rig.fmt(x+0.2*s)},{rig.fmt(y+1.2*s)}L{rig.fmt(x-4.0*s)},{rig.fmt(y+2.9*s)}'
        f'L{rig.fmt(x+0.4*s)},{rig.fmt(y+2.7*s)}Z" fill="{claw}" stroke="{out}" stroke-width="0.4"/>'
        f'<path d="M{rig.fmt(x+1.0*s)},{rig.fmt(y+2.2*s)}L{rig.fmt(x-2.4*s)},{rig.fmt(y+4.6*s)}'
        f'L{rig.fmt(x+2.0*s)},{rig.fmt(y+3.1*s)}Z" fill="{claw}" stroke="{out}" stroke-width="0.4"/>'
    )


def _draw_back_arm(c: dict[str, str], uid: str, delay: Any) -> str:
    sh = c["silurian_skin_sh"]
    leather_sh = c["silurian_leather_sh"]
    out = c["silurian_outline"]

    fore_svg = (
        f'<path d="M1.2,-41.4L5.6,-40.8L1.8,-31.4L-2.0,-32.6Z" '
        f'fill="{sh}" stroke="{out}" stroke-width="0.7" stroke-linejoin="round"/>'
        # Back wrist bracer
        f'<path d="M0.4,-36.4L4.2,-35.6L2.8,-32.6L-1.0,-33.4Z" '
        f'fill="{leather_sh}" stroke="{out}" stroke-width="0.6"/>'
        # Clawed back hand
        f'<ellipse cx="-0.4" cy="-31.4" rx="2.1" ry="1.8" fill="{sh}" stroke="{out}" stroke-width="0.6"/>'
        + _draw_claws(c, -2.0, -32.2, 0.9)
    )
    el_g = rig.joint(uid, "elB", delay, (3.2, -40.5), fore_svg)

    upper_svg = (
        f'<path d="M1.4,-51.8L6.8,-50.6L5.6,-40.0L1.0,-40.4Z" '
        f'fill="{sh}" stroke="{out}" stroke-width="0.7" stroke-linejoin="round"/>'
        # Back leather pauldron tip
        f'<path d="M1.2,-52.6Q6.4,-53.4 9.0,-48.4L5.4,-45.8L1.2,-47.8Z" '
        f'fill="{leather_sh}" stroke="{out}" stroke-width="0.7"/>'
        + el_g
    )
    return rig.joint(uid, "shB", delay, (3.8, -50.2), upper_svg)


def _draw_front_arm(c: dict[str, str], uid: str, delay: Any) -> str:
    skin = c["silurian_skin"]
    hi = c["silurian_skin_hi"]
    sh = c["silurian_skin_sh"]
    leather = c["silurian_leather"]
    lhi = c["silurian_leather_hi"]
    bronze = c["silurian_bronze"]
    out = c["silurian_outline"]

    fore_svg = (
        f'<path d="M-5.8,-40.8L-1.4,-40.2L-4.4,-30.8L-8.4,-32.0Z" '
        f'fill="{skin}" stroke="{out}" stroke-width="0.75" stroke-linejoin="round"/>'
        f'<line x1="-5.2" y1="-39.8" x2="-7.4" y2="-33.2" stroke="{hi}" stroke-width="0.85" stroke-linecap="round"/>'
        # Worn leather bracer with bronze rivet
        f'<path d="M-6.4,-36.8L-2.6,-36.0L-3.8,-32.2L-7.6,-33.0Z" '
        f'fill="{leather}" stroke="{out}" stroke-width="0.65"/>'
        f'<circle cx="-5.2" cy="-34.4" r="0.6" fill="{bronze}"/>'
        # Splayed clawed reptilian hand
        f'<path d="M-8.4,-32.2Q-9.4,-30.2 -7.4,-29.2L-4.6,-29.8Q-3.8,-31.4 -5.4,-32.4Z" '
        f'fill="{skin}" stroke="{out}" stroke-width="0.65"/>'
        + _draw_claws(c, -8.2, -31.8, 1.05)
    )
    el_g = rig.joint(uid, "elF", delay, (-3.6, -40.2), fore_svg)

    upper_svg = (
        f'<path d="M-5.2,-51.4L0.6,-50.6L-1.2,-39.6L-6.0,-40.0Z" '
        f'fill="{skin}" stroke="{out}" stroke-width="0.75" stroke-linejoin="round"/>'
        f'<line x1="-4.6" y1="-49.0" x2="-5.2" y2="-41.4" stroke="{hi}" stroke-width="0.9" stroke-linecap="round"/>'
        f'<circle cx="-1.6" cy="-45.2" r="0.75" fill="{sh}" opacity="0.7"/>'
        # Layered worn leather shoulder pauldron with bronze studs
        f'<path d="M-8.4,-46.8Q-7.4,-53.4 -1.6,-53.2Q3.2,-53.0 3.8,-47.8Q-1.6,-45.2 -8.4,-46.8Z" '
        f'fill="{leather}" stroke="{out}" stroke-width="0.8" stroke-linejoin="round"/>'
        f'<path d="M-7.2,-48.8Q-5.4,-52.2 -1.2,-52.4" fill="none" stroke="{lhi}" stroke-width="1.0" stroke-linecap="round"/>'
        f'<circle cx="-4.8" cy="-49.2" r="0.7" fill="{bronze}"/>'
        f'<circle cx="-0.4" cy="-49.6" r="0.7" fill="{bronze}"/>'
        + el_g
    )
    return rig.joint(uid, "shF", delay, (-2.2, -50.2), upper_svg)


def _draw_head(c: dict[str, str], uid: str, delay: Any) -> str:
    skin = c["silurian_skin"]
    hi = c["silurian_skin_hi"]
    sh = c["silurian_skin_sh"]
    crest = c["silurian_crest"]
    crest_hi = c["silurian_crest_hi"]
    eye = c["silurian_eye"]
    third_eye = c["silurian_third_eye"]
    claw = c["silurian_claw"]
    out = c["silurian_outline"]

    head_svg = (
        # Sweeping prominent Silurian dorsal head crest / fan (peaks at y=-70!)
        f'<path d="M-5.8,-62.2Q-3.2,-70.4 4.8,-69.4Q10.8,-68.2 13.0,-60.4'
        f'Q11.4,-59.0 9.6,-58.6Q10.6,-55.8 9.2,-52.8L4.6,-53.2Z" '
        f'fill="{crest}" stroke="{out}" stroke-width="0.8" stroke-linejoin="round"/>'
        # Scalloped ridge spines along the crest fan
        f'<path d="M-3.0,-62.4Q0.6,-68.2 3.8,-68.8M-1.2,-60.8Q4.2,-65.2 9.4,-64.4'
        f'M1.0,-58.6Q6.4,-60.8 11.4,-59.4M2.8,-56.4Q6.6,-57.2 9.4,-55.8" '
        f'fill="none" stroke="{crest_hi}" stroke-width="0.95" stroke-linecap="round"/>'
        # Muscular reptilian neck
        f'<path d="M-4.6,-52.2L-3.8,-58.4L3.8,-57.4L4.2,-51.0Z" '
        f'fill="{skin}" stroke="{out}" stroke-width="0.7"/>'
        # Reptilian skull & elongated forward snout (facing -x)
        f'<path d="M-3.2,-64.0Q-8.2,-64.2 -10.8,-60.8L-14.6,-58.4Q-15.2,-56.6 -13.2,-55.8'
        f'L-11.2,-55.4L-13.2,-54.2Q-12.2,-52.4 -7.6,-52.8Q-1.2,-52.6 4.4,-55.4'
        f'Q6.8,-59.6 3.0,-63.2Q0.2,-64.8 -3.2,-64.0Z" '
        f'fill="{skin}" stroke="{out}" stroke-width="0.85" stroke-linejoin="round"/>'
        # Lower jaw shadow & cheek scale texture
        f'<path d="M-12.2,-54.2Q-7.8,-52.8 0.4,-54.8L3.8,-56.6Q0.8,-57.4 -5.4,-56.4Z" '
        f'fill="{sh}" opacity="0.65"/>'
        # Prominent scaly brow ridge & top-head highlight
        f'<path d="M-10.4,-60.6Q-6.8,-63.4 -1.6,-63.4" '
        f'fill="none" stroke="{hi}" stroke-width="1.2" stroke-linecap="round"/>'
        f'<path d="M-11.0,-59.8Q-7.4,-61.6 -4.6,-59.8" '
        f'fill="none" stroke="{sh}" stroke-width="1.25" stroke-linecap="round"/>'
        # Iconic Silurian glowing amber eye with vertical slit pupil
        f'<ellipse cx="-7.8" cy="-58.9" rx="1.65" ry="1.05" fill="{eye}" stroke="{out}" stroke-width="0.45"/>'
        f'<line x1="-8.1" y1="-59.8" x2="-8.1" y2="-58.0" stroke="{out}" stroke-width="0.65"/>'
        # Iconic Silurian third-eye lens glow on forehead
        f'<circle cx="-9.8" cy="-61.0" r="0.95" fill="{third_eye}" stroke="{out}" stroke-width="0.4"/>'
        # Nostril + snarling fang hint
        f'<circle cx="-13.4" cy="-57.4" r="0.45" fill="{out}"/>'
        f'<path d="M-12.4,-55.4L-11.8,-54.3L-11.1,-55.4" fill="{claw}"/>'
        f'<path d="M-13.2,-55.6L-8.8,-55.0" stroke="{out}" stroke-width="0.7" stroke-linecap="round"/>'
    )
    return rig.joint(uid, "head", delay, (-1.8, -53.2), head_svg)


def _draw_torso(c: dict[str, str], uid: str, delay: Any, head_svg: str) -> str:
    skin = c["silurian_skin"]
    leather = c["silurian_leather"]
    lhi = c["silurian_leather_hi"]
    lsh = c["silurian_leather_sh"]
    bronze = c["silurian_bronze"]
    wrap = c["silurian_wrap"]
    out = c["silurian_outline"]

    torso_svg = (
        # Worn leather tunic / jerkin (crouched lean warrior silhouette)
        f'<path d="M-7.8,-51.8Q-0.6,-53.6 7.0,-50.8Q9.4,-41.4 7.0,-32.6L-6.8,-32.4'
        f'Q-9.2,-41.4 -7.8,-51.8Z" '
        f'fill="{leather}" stroke="{out}" stroke-width="0.85" stroke-linejoin="round"/>'
        # Rear tunic shadow
        f'<path d="M1.8,-51.8L7.0,-50.6Q9.2,-41.4 6.8,-32.6L1.4,-32.6Z" '
        f'fill="{lsh}" opacity="0.65"/>'
        # Front edge highlight
        f'<path d="M-6.8,-50.4Q-7.8,-42.2 -6.0,-34.2" fill="none" stroke="{lhi}" stroke-width="1.05" stroke-linecap="round"/>'
        # Scaly chest V-opening at throat
        f'<path d="M-3.6,-52.0L-0.6,-46.4L2.4,-51.2Z" fill="{skin}" stroke="{out}" stroke-width="0.6"/>'
        # Diagonal warrior baldric strap across chest
        f'<path d="M-5.8,-51.2L5.8,-34.6" stroke="{lsh}" stroke-width="2.3" stroke-linecap="round"/>'
        f'<path d="M-5.4,-50.8L5.4,-35.0" stroke="{bronze}" stroke-width="0.6" stroke-dasharray="1.8,2.2"/>'
        # Ornate bronze collar clasp
        f'<circle cx="-0.6" cy="-45.6" r="1.35" fill="{bronze}" stroke="{out}" stroke-width="0.5"/>'
        # Studded belt
        f'<rect x="-7.4" y="-34.4" width="14.8" height="3.2" rx="0.9" '
        f'fill="{wrap}" stroke="{out}" stroke-width="0.7"/>'
        f'<rect x="-2.4" y="-34.2" width="3.6" height="2.8" rx="0.5" '
        f'fill="{bronze}" stroke="{out}" stroke-width="0.45"/>'
        # Scalloped worn leather tunic hip-flaps / tassets hanging below belt
        f'<path d="M-7.2,-31.4L-8.0,-26.6L-3.2,-27.4L-0.4,-25.8L2.8,-27.6L7.6,-26.4L6.8,-31.4Z" '
        f'fill="{leather}" stroke="{out}" stroke-width="0.75" stroke-linejoin="round"/>'
        f'<path d="M-7.2,-27.2L-3.4,-27.8M3.0,-28.0L6.8,-27.0" stroke="{lhi}" stroke-width="0.55" opacity="0.7"/>'
        + head_svg
    )
    return rig.joint(uid, "torso", delay, (0.0, -32.4), torso_svg)


def draw(c: dict[str, str], uid: str, delay: Any = 0, **kwargs: Any) -> tuple[str, str]:
    """Render a Silurian warrior in local units with optional predatory walk cycle."""
    safe_uid = rig.slug(uid)
    walk_intervals = kwargs.get("walk_intervals") or []
    total_s = float(kwargs.get("total_s") or rig.CYCLE)
    phase = float(kwargs.get("phase") or 0.0)
    step = float(kwargs.get("step") or 0.38)

    leg_b = _draw_leg(c, safe_uid, delay, "B", 2.6)
    arm_b = _draw_back_arm(c, safe_uid, delay)
    head_g = _draw_head(c, safe_uid, delay)
    torso_g = _draw_torso(c, safe_uid, delay, head_g)
    leg_f = _draw_leg(c, safe_uid, delay, "F", -1.4)
    arm_f = _draw_front_arm(c, safe_uid, delay)

    body_svg = rig.joint(
        safe_uid,
        "body",
        delay,
        (0.0, 0.0),
        leg_b + arm_b + torso_g + leg_f + arm_f,
    )
    svg = f'<g class="sp-{safe_uid}">{rig.shadow(rx=14.5, ry=2.5, opacity=0.24)}{body_svg}</g>'

    css = ""
    if walk_intervals:
        css = rig.gait_css(
            safe_uid,
            walk_intervals,
            total_s,
            step=step,
            preset=GAIT,
            delay=delay,
            phase=phase,
        )
    return svg, css

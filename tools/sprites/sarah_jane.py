"""Sarah Jane Smith sprite (classic 1970s pink-and-white striped dungarees & red top).

Local units, origin (0, 0) = feet bottom-centre, facing -x, height 68 units.
Uses the full jointed walk rig with GAIT = "natural".
"""

from __future__ import annotations

from typing import Any

try:
    from tools import rig
except ImportError:
    import rig  # type: ignore[no-redef]

HEIGHT = 68.0
GAIT = "natural"

COLORS: dict[str, dict[str, str]] = {
    "dark": {
        "sj_hair": "#6b422a",
        "sj_hair_hi": "#966343",
        "sj_hair_dark": "#422718",
        "sj_skin": "#f2c1a0",
        "sj_skin_shade": "#d49a77",
        "sj_red": "#e63b43",
        "sj_red_shade": "#ad242b",
        "sj_red_hi": "#ff6e75",
        "sj_pink": "#f285ab",
        "sj_pink_shade": "#c45a80",
        "sj_stripe": "#fff2f6",
        "sj_brass": "#f0c954",
        "sj_shoe": "#d94350",
        "sj_sole": "#f0ece4",
        "sj_line": "#2b1d24",
    },
    "light": {
        "sj_hair": "#4a2b1a",
        "sj_hair_hi": "#75482e",
        "sj_hair_dark": "#2e190e",
        "sj_skin": "#e6ae8a",
        "sj_skin_shade": "#bd825e",
        "sj_red": "#c4232c",
        "sj_red_shade": "#8f151c",
        "sj_red_hi": "#e84a52",
        "sj_pink": "#cf5380",
        "sj_pink_shade": "#9e335a",
        "sj_stripe": "#f5e1e8",
        "sj_brass": "#b58518",
        "sj_shoe": "#a82532",
        "sj_sole": "#dbd5ca",
        "sj_line": "#24161c",
    },
}


def _leg_svg(
    c: dict[str, str],
    uid: str,
    delay: Any,
    side: str,
    x_off: float,
    is_back: bool,
) -> str:
    """Build one jointed leg (hip -> knee -> ankle) in pink-and-white striped dungarees."""
    pink = c["sj_pink_shade"] if is_back else c["sj_pink"]
    stripe = c["sj_pink"] if is_back else c["sj_stripe"]
    shoe = c["sj_red_shade"] if is_back else c["sj_shoe"]
    sole = c["sj_sole"]
    line = c["sj_line"]

    # Ankle + 70s canvas trainer (sole planted cleanly on y=0, facing -x)
    foot_inner = (
        f'<path d="M{rig.fmt(x_off + 2.4)},-3.8 L{rig.fmt(x_off - 1.6)},-3.8 '
        f'L{rig.fmt(x_off - 5.2)},-1.6 L{rig.fmt(x_off - 5.0)},-0.8 '
        f'L{rig.fmt(x_off + 2.6)},-0.8 Z" fill="{shoe}" stroke="{line}" stroke-width="0.6" stroke-linejoin="round"/>'
        # White rubber toe cap & flat sole on y=0
        f'<path d="M{rig.fmt(x_off - 5.2)},-1.4 L{rig.fmt(x_off - 3.3)},-2.1 L{rig.fmt(x_off - 3.0)},-0.8 L{rig.fmt(x_off - 5.2)},-0.8 Z" fill="{sole}"/>'
        f'<rect x="{rig.fmt(x_off - 5.2)}" y="-1.1" width="7.8" height="1.1" rx="0.4" fill="{sole}" stroke="{line}" stroke-width="0.45"/>'
    )
    ankle = rig.joint(uid, f"ankle{side}", delay, (x_off, -3.8), foot_inner)

    # Lower leg / flared 70s dungaree cuff (knee y=-18.5 to ankle y=-3.8)
    shin_inner = (
        f'<polygon points="{rig.fmt(x_off - 2.6)},-18.8 {rig.fmt(x_off + 2.7)},-18.8 '
        f'{rig.fmt(x_off + 3.2)},-3.4 {rig.fmt(x_off - 3.1)},-3.4" '
        f'fill="{pink}" stroke="{line}" stroke-width="0.65" stroke-linejoin="round"/>'
        # Vertical white stripes on shin
        f'<line x1="{rig.fmt(x_off - 1.1)}" y1="-18.4" x2="{rig.fmt(x_off - 1.3)}" y2="-3.8" stroke="{stripe}" stroke-width="1.05" opacity="0.9"/>'
        f'<line x1="{rig.fmt(x_off + 1.1)}" y1="-18.4" x2="{rig.fmt(x_off + 1.3)}" y2="-3.8" stroke="{stripe}" stroke-width="1.05" opacity="0.9"/>'
        f"{ankle}"
    )
    knee = rig.joint(uid, f"knee{side}", delay, (x_off, -18.5), shin_inner)

    # Upper leg / thigh (hip y=-34.0 to knee y=-18.5)
    thigh_inner = (
        f'<polygon points="{rig.fmt(x_off - 3.3)},-34.5 {rig.fmt(x_off + 3.5)},-34.5 '
        f'{rig.fmt(x_off + 2.8)},-18.2 {rig.fmt(x_off - 2.7)},-18.2" '
        f'fill="{pink}" stroke="{line}" stroke-width="0.65" stroke-linejoin="round"/>'
        f'<line x1="{rig.fmt(x_off - 1.3)}" y1="-34.0" x2="{rig.fmt(x_off - 1.1)}" y2="-18.6" stroke="{stripe}" stroke-width="1.1" opacity="0.9"/>'
        f'<line x1="{rig.fmt(x_off + 1.2)}" y1="-34.0" x2="{rig.fmt(x_off + 1.1)}" y2="-18.6" stroke="{stripe}" stroke-width="1.1" opacity="0.9"/>'
        f'<circle cx="{rig.fmt(x_off)}" cy="-18.5" r="2.3" fill="{pink}"/>'
        f"{knee}"
    )
    return rig.joint(uid, f"hip{side}", delay, (x_off, -34.0), thigh_inner)


def _arm_svg(
    c: dict[str, str],
    uid: str,
    delay: Any,
    side: str,
    x_off: float,
    is_back: bool,
) -> str:
    """Build one jointed arm (shoulder -> elbow) in bright red long-sleeve top."""
    red = c["sj_red_shade"] if is_back else c["sj_red"]
    hi = c["sj_red"] if is_back else c["sj_red_hi"]
    skin = c["sj_skin_shade"] if is_back else c["sj_skin"]
    line = c["sj_line"]

    # Forearm + hand (elbow y=-41.5 to hand y=-31.5)
    forearm_inner = (
        f'<path d="M{rig.fmt(x_off - 1.6)},-41.8 L{rig.fmt(x_off + 1.6)},-41.8 '
        f'L{rig.fmt(x_off + 1.3)},-33.5 L{rig.fmt(x_off - 1.4)},-33.5 Z" '
        f'fill="{red}" stroke="{line}" stroke-width="0.6" stroke-linejoin="round"/>'
        f'<line x1="{rig.fmt(x_off - 1.0)}" y1="-41.2" x2="{rig.fmt(x_off - 0.9)}" y2="-34.0" stroke="{hi}" stroke-width="0.65" opacity="0.7"/>'
        # Hand
        f'<ellipse cx="{rig.fmt(x_off - 0.3)}" cy="-32.0" rx="1.6" ry="2.0" fill="{skin}" stroke="{line}" stroke-width="0.55"/>'
    )
    elbow = rig.joint(uid, f"el{side}", delay, (x_off, -41.5), forearm_inner)

    # Upper arm (shoulder y=-52.5 to elbow y=-41.5)
    upper_inner = (
        f'<path d="M{rig.fmt(x_off - 2.0)},-52.5 Q{rig.fmt(x_off)},-54.2 {rig.fmt(x_off + 2.0)},-52.5 '
        f'L{rig.fmt(x_off + 1.7)},-41.2 L{rig.fmt(x_off - 1.7)},-41.2 Z" '
        f'fill="{red}" stroke="{line}" stroke-width="0.6" stroke-linejoin="round"/>'
        f'<line x1="{rig.fmt(x_off - 1.1)}" y1="-51.6" x2="{rig.fmt(x_off - 1.1)}" y2="-41.8" stroke="{hi}" stroke-width="0.7" opacity="0.7"/>'
        f"{elbow}"
    )
    return rig.joint(uid, f"sh{side}", delay, (x_off, -52.5), upper_inner)


def draw(c: dict[str, str], uid: str, delay: Any = 0, **kwargs: Any) -> tuple[str, str]:
    """Render Sarah Jane Smith with jointed walk cycle."""
    walk_intervals = kwargs.get("walk_intervals") or []
    total_s = float(kwargs.get("total_s", 0.0))
    phase = float(kwargs.get("phase", 0.0))

    hair = c["sj_hair"]
    hair_hi = c["sj_hair_hi"]
    hair_dark = c["sj_hair_dark"]
    skin = c["sj_skin"]
    skin_shade = c["sj_skin_shade"]
    red = c["sj_red"]
    red_hi = c["sj_red_hi"]
    pink = c["sj_pink"]
    pink_shade = c["sj_pink_shade"]
    stripe = c["sj_stripe"]
    brass = c["sj_brass"]
    line = c["sj_line"]

    ground = rig.shadow(rx=11.5, ry=2.2, opacity=0.22)

    leg_b = _leg_svg(c, uid, delay, "B", 0.9, is_back=True)
    arm_b = _arm_svg(c, uid, delay, "B", 1.8, is_back=True)
    leg_f = _leg_svg(c, uid, delay, "F", -0.8, is_back=False)
    arm_f = _arm_svg(c, uid, delay, "F", -0.4, is_back=False)

    # Head with classic 1970s dark brown feathered bob hair (facing -x)
    head_inner = (
        # Neck
        f'<rect x="-1.6" y="-57.5" width="3.4" height="3.2" rx="1.0" fill="{skin_shade}" stroke="{line}" stroke-width="0.5"/>'
        # Back layer of bob hair behind neck/jaw
        f'<path d="M-3.5,-66.5 C3.5,-68.5 7.4,-63.2 6.8,-57.5 C6.3,-54.8 4.4,-54.2 2.4,-54.8 L-2.0,-55.5 Z" '
        f'fill="{hair_dark}" stroke="{line}" stroke-width="0.6"/>'
        # Face profile (facing -x)
        f'<path d="M-4.6,-62.2 C-4.8,-60.4 -5.6,-59.8 -4.8,-59.0 C-4.5,-58.6 -4.5,-57.4 -3.7,-56.7 '
        f'C-2.5,-55.8 0.8,-55.8 2.2,-57.4 C3.2,-58.8 3.2,-63.2 1.0,-64.8 C-1.6,-65.8 -4.4,-64.4 -4.6,-62.2 Z" '
        f'fill="{skin}" stroke="{line}" stroke-width="0.6"/>'
        # Eye & friendly smile
        f'<circle cx="-3.1" cy="-61.0" r="0.7" fill="{line}"/>'
        f'<path d="M-4.3,-58.0 Q-3.4,-57.4 -2.5,-57.9" fill="none" stroke="{line}" stroke-width="0.5" stroke-linecap="round"/>'
        # Main 70s feathered bob hair crown, bangs, and curved side sweep
        f'<path d="M-5.2,-62.4 C-5.4,-66.2 -2.2,-68.2 1.8,-67.8 C5.6,-67.4 7.0,-63.4 6.2,-58.6 '
        f'C5.6,-55.4 3.4,-54.8 1.4,-55.6 C2.6,-57.4 2.5,-60.2 1.0,-61.6 '
        f'C-0.4,-62.8 -3.0,-62.6 -5.2,-62.4 Z" '
        f'fill="{hair}" stroke="{line}" stroke-width="0.65" stroke-linejoin="round"/>'
        # Hair highlight arc
        f'<path d="M-3.0,-65.6 C-0.6,-67.0 2.6,-66.6 4.4,-64.4" fill="none" stroke="{hair_hi}" stroke-width="1.0" stroke-linecap="round" opacity="0.85"/>'
    )
    head = rig.joint(uid, "head", delay, (0.0, -56.0), head_inner)

    # Torso: bright red top underneath pink-and-white striped dungarees
    torso_inner = (
        # Bright red upper sweater torso
        f'<path d="M-4.6,-53.5 C-2.2,-54.8 2.4,-54.8 4.6,-53.4 L5.2,-42.5 L-5.0,-42.5 Z" '
        f'fill="{red}" stroke="{line}" stroke-width="0.65" stroke-linejoin="round"/>'
        f'<line x1="-3.4" y1="-53.0" x2="-3.6" y2="-45.0" stroke="{red_hi}" stroke-width="0.8" opacity="0.75"/>'
        # Dungaree waist & hip body + front chest bib
        f'<path d="M-4.8,-48.6 L3.6,-48.6 L4.6,-41.5 L5.2,-33.5 L-5.0,-33.5 L-4.8,-41.5 Z" '
        f'fill="{pink}" stroke="{line}" stroke-width="0.65" stroke-linejoin="round"/>'
        # Vertical white stripes on dungarees
        f'<line x1="-3.1" y1="-48.2" x2="-3.2" y2="-33.8" stroke="{stripe}" stroke-width="1.1"/>'
        f'<line x1="-0.8" y1="-48.2" x2="-0.8" y2="-33.8" stroke="{stripe}" stroke-width="1.1"/>'
        f'<line x1="1.6" y1="-48.2" x2="1.8" y2="-33.8" stroke="{stripe}" stroke-width="1.1"/>'
        f'<line x1="3.8" y1="-43.5" x2="4.1" y2="-33.8" stroke="{stripe}" stroke-width="1.0" opacity="0.85"/>'
        # Bib pocket & side seam
        f'<rect x="-3.4" y="-46.2" width="4.4" height="3.6" rx="0.4" fill="{pink_shade}" stroke="{line}" stroke-width="0.45" opacity="0.75"/>'
        f'<line x1="-4.8" y1="-41.6" x2="4.6" y2="-41.6" stroke="{line}" stroke-width="0.5" opacity="0.6"/>'
        # Dungaree shoulder straps & brass buttons
        f'<path d="M-3.5,-53.8 L-2.1,-53.8 L-2.4,-48.4 L-3.8,-48.4 Z" fill="{pink}" stroke="{line}" stroke-width="0.45"/>'
        f'<path d="M1.2,-53.8 L2.6,-53.8 L2.2,-48.4 L0.8,-48.4 Z" fill="{pink}" stroke="{line}" stroke-width="0.45"/>'
        f'<circle cx="-3.1" cy="-48.4" r="0.75" fill="{brass}" stroke="{line}" stroke-width="0.3"/>'
        f'<circle cx="1.5" cy="-48.4" r="0.75" fill="{brass}" stroke="{line}" stroke-width="0.3"/>'
        f"{head}"
    )
    torso = rig.joint(uid, "torso", delay, (0.0, -34.0), torso_inner)

    body = rig.joint(
        uid,
        "body",
        delay,
        (0.0, -34.0),
        f"{leg_b}{arm_b}{torso}{leg_f}{arm_f}",
    )

    svg = f"<g>{ground}{body}</g>"
    css = ""
    if walk_intervals and total_s > 0:
        css = rig.gait_css(
            uid,
            walk_intervals,
            total_s,
            step=0.38,
            preset=GAIT,
            delay=delay,
            phase=phase,
        )
    return svg, css

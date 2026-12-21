"""Missy sprite module for the Doctor Who theme.

Local coordinates: origin (0, 0) = boots bottom-centre, facing -x, ~70 units tall
(open Victorian umbrella canopy arches overhead up to y=-90).
Engine handles vertical float down (2.2..5.2s), land (5.2..9.6s), float up (9.6..12.6s).
Animates subtle skirt/umbrella sway and a cheeky wave during 5.4..9.4s.
"""

from __future__ import annotations

from typing import Any

try:
    from .. import rig
except ImportError:  # pragma: no cover - direct import fallback
    import rig  # type: ignore[no-redef]

HEIGHT = 70.0

COLORS: dict[str, dict[str, str]] = {
    "dark": {
        "missy_dress": "#3d1e42",
        "missy_dress_hi": "#703c78",
        "missy_dress_sh": "#210e24",
        "missy_trim": "#c988db",
        "missy_lace": "#ebe3f0",
        "missy_skin": "#edd0bc",
        "missy_skin_sh": "#c79e86",
        "missy_hair": "#2c2026",
        "missy_umb": "#32233d",
        "missy_umb_hi": "#8c5ea8",
        "missy_boot": "#18141c",
        "missy_lip": "#c93855",
        "missy_outline": "#120b14",
    },
    "light": {
        "missy_dress": "#331638",
        "missy_dress_hi": "#5e2f66",
        "missy_dress_sh": "#1a0a1c",
        "missy_trim": "#8a4699",
        "missy_lace": "#f5f0f7",
        "missy_skin": "#e3bfa6",
        "missy_skin_sh": "#b88f76",
        "missy_hair": "#21171c",
        "missy_umb": "#24182b",
        "missy_umb_hi": "#5e3c75",
        "missy_boot": "#141017",
        "missy_lip": "#ad2843",
        "missy_outline": "#140c17",
    },
}

POSES: dict[str, dict[str, Any]] = {
    "idle": {"body": 0, "umb": 0, "shF": -8, "elF": 18},
    "drift": {"body": 3, "umb": -4, "shF": -4, "elF": 24},
    "wave_a": {"body": -2, "umb": 3, "shF": 78, "elF": 64},
    "wave_b": {"body": 2, "umb": -2, "shF": 92, "elF": 44},
}

ACTION_SEQ: list[tuple[float, str]] = [
    (0.0, "idle"),
    (2.4, "drift"),
    (4.0, "idle"),
    (5.2, "idle"),
    (5.6, "wave_a"),
    (6.2, "wave_b"),
    (6.8, "wave_a"),
    (7.4, "wave_b"),
    (8.0, "wave_a"),
    (8.6, "wave_b"),
    (9.3, "idle"),
    (10.0, "drift"),
    (12.2, "idle"),
]


def draw(c: dict[str, str], uid: str, delay: Any = 0, **kwargs: Any) -> tuple[str, str]:
    """Render Missy floating under her open Victorian umbrella with a cheeky wave."""
    safe_uid = rig.slug(uid)
    total_s = float(kwargs.get("total_s") or rig.CYCLE)
    action_seq = kwargs.get("action_seq")
    timeline = list(action_seq) if action_seq else list(ACTION_SEQ)

    dr = c["missy_dress"]
    dhi = c["missy_dress_hi"]
    dsh = c["missy_dress_sh"]
    tr = c["missy_trim"]
    lace = c["missy_lace"]
    sk = c["missy_skin"]
    sks = c["missy_skin_sh"]
    hr = c["missy_hair"]
    um = c["missy_umb"]
    uhi = c["missy_umb_hi"]
    bt = c["missy_boot"]
    lip = c["missy_lip"]
    out = c["missy_outline"]

    # Rear arm holding open Victorian umbrella overhead!
    umb_svg = (
        f'<line x1="6.4" y1="-44.0" x2="2.6" y2="-91.0" stroke="{out}" stroke-width="1.35" stroke-linecap="round"/>'
        f'<path d="M-21.0,-75.6Q-10.0,-92.2 2.6,-89.4Q16.2,-88.8 25.4,-71.8'
        f'Q19.0,-75.4 13.0,-72.6Q6.8,-76.8 0.8,-73.8Q-6.8,-77.6 -13.6,-74.2Q-17.6,-76.2 -21.0,-75.6Z" '
        f'fill="{um}" stroke="{out}" stroke-width="0.85" stroke-linejoin="round"/>'
        f'<path d="M-19.2,-76.2Q-9.2,-89.6 2.2,-88.2" fill="none" stroke="{uhi}" stroke-width="1.2" stroke-linecap="round"/>'
        f'<path d="M2.6,-89.4Q-4.6,-82.2 -6.8,-75.6M2.6,-89.4Q10.0,-81.8 13.0,-72.6" '
        f'fill="none" stroke="{tr}" stroke-width="0.6" opacity="0.7"/>'
        f'<circle cx="2.6" cy="-91.2" r="1.1" fill="{tr}" stroke="{out}" stroke-width="0.4"/>'
    )
    umb_g = rig.joint(safe_uid, "umb", delay, (6.4, -44.0), umb_svg)

    # Victorian ruffled skirt & boots planted cleanly at y=0
    skirt_svg = (
        f'<rect x="-4.4" y="-3.2" width="4.8" height="3.2" rx="1.2" fill="{bt}" stroke="{out}" stroke-width="0.6"/>'
        f'<rect x="1.0" y="-3.2" width="4.8" height="3.2" rx="1.2" fill="{bt}" stroke="{out}" stroke-width="0.6"/>'
        f'<path d="M-5.2,-39.6L5.4,-39.6Q9.6,-21.4 13.2,-3.2L-12.4,-3.0Q-8.8,-21.2 -5.2,-39.6Z" '
        f'fill="{dr}" stroke="{out}" stroke-width="0.85" stroke-linejoin="round"/>'
        f'<path d="M1.4,-39.6L5.4,-39.6Q9.6,-21.4 13.2,-3.2L3.6,-3.2Q3.8,-21.0 1.4,-39.6Z" '
        f'fill="{dsh}" opacity="0.62"/>'
        f'<path d="M-4.0,-38.0Q-7.4,-20.8 -10.2,-4.6M-1.0,-37.4Q-2.8,-20.6 -3.8,-4.2" '
        f'fill="none" stroke="{dhi}" stroke-width="0.85" stroke-linecap="round"/>'
        f'<path d="M-11.8,-4.8Q0.4,-2.4 12.6,-4.8" fill="none" stroke="{tr}" stroke-width="1.2"/>'
    )

    # Fitted Victorian bodice, lace collar, head with updo bun
    upper_svg = (
        f'<path d="M-5.0,-39.6L-5.8,-53.4Q-0.2,-55.4 5.4,-53.2L5.2,-39.6Z" '
        f'fill="{dr}" stroke="{out}" stroke-width="0.8" stroke-linejoin="round"/>'
        f'<path d="M1.0,-54.2L5.4,-53.2L5.2,-39.6L1.4,-39.6Z" fill="{dsh}" opacity="0.6"/>'
        # Lace trim collar & front button accent
        f'<path d="M-4.4,-53.4Q-0.2,-50.8 4.2,-53.2" fill="none" stroke="{lace}" stroke-width="1.4" stroke-linecap="round"/>'
        f'<line x1="-2.2" y1="-51.4" x2="-2.2" y2="-41.2" stroke="{tr}" stroke-width="0.7" stroke-dasharray="1.2,1.6"/>'
        # Rear holding arm
        f'<path d="M4.2,-51.8L7.6,-44.4L5.2,-42.6L2.0,-49.8Z" fill="{dsh}" stroke="{out}" stroke-width="0.6"/>'
        f'<circle cx="6.4" cy="-44.0" r="1.7" fill="{sks}" stroke="{out}" stroke-width="0.5"/>'
        # Head + Victorian dark hair bun
        f'<rect x="-2.0" y="-57.2" width="4.0" height="4.0" fill="{sks}" stroke="{out}" stroke-width="0.5"/>'
        f'<path d="M-4.6,-63.8Q-4.8,-56.8 -0.2,-56.0Q4.8,-56.2 4.8,-63.4Z" '
        f'fill="{sk}" stroke="{out}" stroke-width="0.75"/>'
        f'<path d="M-5.2,-63.4Q-3.6,-68.8 2.4,-68.2Q6.2,-67.2 6.0,-61.6'
        f'Q3.2,-61.2 1.2,-63.6Q-2.0,-64.4 -5.2,-63.4Z" fill="{hr}" stroke="{out}" stroke-width="0.65"/>'
        f'<circle cx="6.6" cy="-64.2" r="2.8" fill="{hr}" stroke="{out}" stroke-width="0.6"/>'
        f'<circle cx="-2.4" cy="-60.8" r="0.8" fill="{out}"/>'
        # Cheeky Missy smile
        f'<path d="M-4.2,-57.8Q-2.4,-56.8 -1.2,-58.0" fill="none" stroke="{lip}" stroke-width="0.9" stroke-linecap="round"/>'
    )

    # Front waving arm
    fore = (
        f'<path d="M-3.0,-44.0L0.4,-43.4L-2.0,-34.4L-4.8,-35.2Z" '
        f'fill="{dr}" stroke="{out}" stroke-width="0.65" stroke-linejoin="round"/>'
        f'<line x1="-4.4" y1="-35.8" x2="-2.2" y2="-35.0" stroke="{lace}" stroke-width="0.9"/>'
        f'<circle cx="-3.4" cy="-34.2" r="1.9" fill="{sk}" stroke="{out}" stroke-width="0.55"/>'
    )
    el_g = rig.joint(safe_uid, "elF", delay, (-1.4, -43.4), fore)
    arm_f = rig.joint(
        safe_uid, "shF", delay, (-1.6, -52.4),
        f'<path d="M-3.8,-53.4L0.6,-52.6L0.4,-43.0L-3.2,-43.2Z" '
        f'fill="{dr}" stroke="{out}" stroke-width="0.7" stroke-linejoin="round"/>'
        + el_g,
    )

    body_g = rig.joint(safe_uid, "body", delay, (0.0, 0.0), umb_g + skirt_svg + upper_svg + arm_f)
    svg = f'<g class="sp-{safe_uid}">{rig.shadow(rx=12.5, ry=2.2, opacity=0.2)}{body_g}</g>'
    css = rig.pose_css(safe_uid, timeline, POSES, total_s, delay=delay)
    return svg, css

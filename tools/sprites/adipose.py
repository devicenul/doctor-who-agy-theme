"""Adipose sprite module for the Doctor Who theme.

Local coordinates: origin (0, 0) = ground bottom-centre, ~18 units tall each.
Draws 6 tiny white smiling marshmallow blobs with crisp slate outlines (so they
read cleanly on light #f5f2ea AND dark #0b1426!), bouncing out of sync across
the strip, waving tiny arms around 8.5..13.5s, and 3 blobs floating upward
during 11.0..15.2s!
"""

from __future__ import annotations

from typing import Any

try:
    from .. import rig
except ImportError:  # pragma: no cover - direct import fallback
    import rig  # type: ignore[no-redef]

HEIGHT = 18.0

COLORS: dict[str, dict[str, str]] = {
    "dark": {
        "adipose_body": "#f5f8fc",
        "adipose_sh": "#ccd6e3",
        "adipose_outline": "#42526b",
        "adipose_eye": "#1c2430",
        "adipose_blush": "#f2a7b3",
    },
    "light": {
        "adipose_body": "#ffffff",
        "adipose_sh": "#d6dfe8",
        "adipose_outline": "#384861",
        "adipose_eye": "#18202b",
        "adipose_blush": "#e88999",
    },
}

# (local_x, scale, floats_up, bounce_phase_s, wave_offset_s)
_BLOBS = (
    (-44.0, 0.96, False, 0.00, 0.0),
    (-24.0, 1.04, True, 0.18, 0.25),
    (-4.0, 0.90, False, 0.36, 0.1),
    (16.0, 1.02, True, 0.12, 0.35),
    (36.0, 0.94, False, 0.28, 0.15),
    (56.0, 1.00, True, 0.44, 0.4),
)


def _draw_blob(c: dict[str, str], uid: str, delay: Any, idx: int, x: float, s: float) -> str:
    bd = c["adipose_body"]
    sh = c["adipose_sh"]
    out = c["adipose_outline"]
    eye = c["adipose_eye"]
    bl = c["adipose_blush"]

    arms = rig.joint(
        uid, f"arm{idx}", delay, (x, -8.5 * s),
        f'<ellipse cx="{rig.fmt(x-7.2*s)}" cy="{rig.fmt(-9.2*s)}" rx="{rig.fmt(2.5*s)}" ry="{rig.fmt(1.6*s)}" '
        f'fill="{bd}" stroke="{out}" stroke-width="0.9"/>'
        f'<ellipse cx="{rig.fmt(x+7.2*s)}" cy="{rig.fmt(-9.2*s)}" rx="{rig.fmt(2.5*s)}" ry="{rig.fmt(1.6*s)}" '
        f'fill="{bd}" stroke="{out}" stroke-width="0.9"/>',
    )
    body = (
        f'<ellipse cx="{rig.fmt(x-3.0*s)}" cy="{rig.fmt(-1.5*s)}" rx="{rig.fmt(2.2*s)}" ry="{rig.fmt(1.6*s)}" '
        f'fill="{bd}" stroke="{out}" stroke-width="0.9"/>'
        f'<ellipse cx="{rig.fmt(x+3.0*s)}" cy="{rig.fmt(-1.5*s)}" rx="{rig.fmt(2.2*s)}" ry="{rig.fmt(1.6*s)}" '
        f'fill="{bd}" stroke="{out}" stroke-width="0.9"/>'
        + arms
        + f'<path d="M{rig.fmt(x-6.8*s)},{rig.fmt(-8.5*s)}'
        f'Q{rig.fmt(x-6.8*s)},{rig.fmt(-17.8*s)} {rig.fmt(x)},{rig.fmt(-18.0*s)}'
        f'Q{rig.fmt(x+6.8*s)},{rig.fmt(-17.8*s)} {rig.fmt(x+6.8*s)},{rig.fmt(-8.5*s)}'
        f'Q{rig.fmt(x+7.0*s)},{rig.fmt(-1.6*s)} {rig.fmt(x)},{rig.fmt(-1.6*s)}'
        f'Q{rig.fmt(x-7.0*s)},{rig.fmt(-1.6*s)} {rig.fmt(x-6.8*s)},{rig.fmt(-8.5*s)}Z" '
        f'fill="{bd}" stroke="{out}" stroke-width="1.05" stroke-linejoin="round"/>'
        # Soft shaded belly crescent so white marshmallow form pops cleanly
        f'<path d="M{rig.fmt(x-5.4*s)},{rig.fmt(-5.2*s)}'
        f'Q{rig.fmt(x)},{rig.fmt(-1.6*s)} {rig.fmt(x+5.4*s)},{rig.fmt(-5.2*s)}'
        f'Q{rig.fmt(x+4.8*s)},{rig.fmt(-2.4*s)} {rig.fmt(x)},{rig.fmt(-2.4*s)}'
        f'Q{rig.fmt(x-4.8*s)},{rig.fmt(-2.4*s)} {rig.fmt(x-5.4*s)},{rig.fmt(-5.2*s)}Z" fill="{sh}"/>'
        # Cute round eyes, rosy cheeks, tiny cheerful smile!
        f'<circle cx="{rig.fmt(x-2.6*s)}" cy="{rig.fmt(-11.8*s)}" r="{rig.fmt(1.1*s)}" fill="{eye}"/>'
        f'<circle cx="{rig.fmt(x+2.6*s)}" cy="{rig.fmt(-11.8*s)}" r="{rig.fmt(1.1*s)}" fill="{eye}"/>'
        f'<circle cx="{rig.fmt(x-2.9*s)}" cy="{rig.fmt(-12.2*s)}" r="{rig.fmt(0.35*s)}" fill="#ffffff"/>'
        f'<circle cx="{rig.fmt(x+2.3*s)}" cy="{rig.fmt(-12.2*s)}" r="{rig.fmt(0.35*s)}" fill="#ffffff"/>'
        f'<circle cx="{rig.fmt(x-4.2*s)}" cy="{rig.fmt(-10.0*s)}" r="{rig.fmt(0.9*s)}" fill="{bl}" opacity="0.65"/>'
        f'<circle cx="{rig.fmt(x+4.2*s)}" cy="{rig.fmt(-10.0*s)}" r="{rig.fmt(0.9*s)}" fill="{bl}" opacity="0.65"/>'
        f'<path d="M{rig.fmt(x-1.8*s)},{rig.fmt(-9.8*s)}Q{rig.fmt(x)},{rig.fmt(-8.2*s)} {rig.fmt(x+1.8*s)},{rig.fmt(-9.8*s)}" '
        f'fill="none" stroke="{eye}" stroke-width="0.9" stroke-linecap="round"/>'
    )
    return rig.joint(uid, f"blob{idx}", delay, (x, 0.0), body)


def draw(c: dict[str, str], uid: str, delay: Any = 0, **kwargs: Any) -> tuple[str, str]:
    """Render 6 adorable Adipose blobs bouncing, waving, and floating upward."""
    safe_uid = rig.slug(uid)
    total_s = float(kwargs.get("total_s") or rig.CYCLE)

    svgs: list[str] = []
    css_parts: list[str] = []
    for i, (x, s, floats, bph, woff) in enumerate(_BLOBS):
        svgs.append(rig.shadow(rx=7.4 * s, ry=1.8, opacity=0.22, cx=x, cy=0.0))
        svgs.append(_draw_blob(c, safe_uid, delay, i, x, s))

        # Out-of-sync bounce during walk (0..10.5s), then 3 blobs float UP (11.0..15.2s)!
        if floats:
            poses = {
                "rest": {f"blob{i}": {"ty": 0}},
                "hop": {f"blob{i}": {"ty": -5.5}},
                "up": {f"blob{i}": {"ty": -96}},
            }
            tl = [
                (0.0, "rest"),
                (2.2 + bph, "hop"), (2.7 + bph, "rest"),
                (3.6 + bph, "hop"), (4.1 + bph, "rest"),
                (5.0 + bph, "hop"), (5.5 + bph, "rest"),
                (6.4 + bph, "hop"), (6.9 + bph, "rest"),
                (7.8 + bph, "hop"), (8.3 + bph, "rest"),
                (9.6 + bph, "hop"), (10.1 + bph, "rest"),
                (11.0 + woff, "rest"),
                (15.2, "up"),
                (16.6, "up"),
            ]
        else:
            poses = {
                "rest": {f"blob{i}": {"ty": 0}},
                "hop": {f"blob{i}": {"ty": -5.0}},
            }
            tl = [
                (0.0, "rest"),
                (2.4 + bph, "hop"), (2.9 + bph, "rest"),
                (3.8 + bph, "hop"), (4.3 + bph, "rest"),
                (5.2 + bph, "hop"), (5.7 + bph, "rest"),
                (6.6 + bph, "hop"), (7.1 + bph, "rest"),
                (8.2 + bph, "hop"), (8.7 + bph, "rest"),
                (9.8 + bph, "hop"), (10.3 + bph, "rest"),
                (11.4 + bph, "hop"), (11.9 + bph, "rest"),
                (13.0 + bph, "hop"), (13.5 + bph, "rest"),
            ]
        css_parts.append(rig.pose_css(safe_uid, tl, poses, total_s, delay=delay))

        # Happy little arm waves (8.5..13.5s)
        arm_poses = {
            "a0": {f"arm{i}": 0},
            "wu": {f"arm{i}": -24},
            "wd": {f"arm{i}": 24},
        }
        arm_tl = [
            (0.0, "a0"), (8.4 + woff, "a0"),
            (8.8 + woff, "wu"), (9.3 + woff, "wd"),
            (9.8 + woff, "wu"), (10.3 + woff, "wd"),
            (10.8 + woff, "wu"), (11.3 + woff, "wd"),
            (12.2 + woff, "wu"), (12.7 + woff, "wd"),
            (13.4 + woff, "a0"),
        ]
        css_parts.append(rig.pose_css(safe_uid, arm_tl, arm_poses, total_s, delay=delay))

    svg = f'<g class="sp-{safe_uid}">{"".join(svgs)}</g>'
    return svg, "\n".join(p for p in css_parts if p)

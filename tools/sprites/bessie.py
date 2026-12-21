"""Bessie — Third Doctor's yellow Edwardian roadster.

Local units, origin (0, 0) = tyres on ground, cockpit driver seat centered at x=0,
facing -x (bonnet/radiator at -x, trunk at +x), ~46 units tall, ~110 units long.

Exports draw_layers(...) -> (back_svg, front_svg, css) so generate.py can layer
doc03 INSIDE Bessie with Bessie's yellow side body/door rendered OVER his legs.
"""

from __future__ import annotations

from typing import Any

try:
    from tools import rig
except ImportError:
    import rig  # type: ignore[no-redef]

HEIGHT = 46.0

COLORS: dict[str, dict[str, str]] = {
    "dark": {
        "bessie_yellow": "#f0c22e",
        "bessie_yellow_hi": "#ffe169",
        "bessie_yellow_shade": "#c29215",
        "bessie_red": "#c72c3b",
        "bessie_red_shade": "#8a1824",
        "bessie_brass": "#e6b84c",
        "bessie_brass_hi": "#ffdf85",
        "bessie_tyre": "#232833",
        "bessie_tyre_hi": "#434c5e",
        "bessie_fender": "#1b202b",
        "bessie_glass": "#b8e1ff",
        "bessie_lamp": "#fff4b8",
        "bessie_plate_bg": "#111622",
        "bessie_plate_fg": "#f5f7fc",
        "bessie_line": "#181c26",
    },
    "light": {
        "bessie_yellow": "#d9a212",
        "bessie_yellow_hi": "#f2c63d",
        "bessie_yellow_shade": "#a37407",
        "bessie_red": "#a81c2b",
        "bessie_red_shade": "#750f1b",
        "bessie_brass": "#b8871c",
        "bessie_brass_hi": "#deb247",
        "bessie_tyre": "#1f242e",
        "bessie_tyre_hi": "#3c4557",
        "bessie_fender": "#161a24",
        "bessie_glass": "#7db4db",
        "bessie_lamp": "#ffe98a",
        "bessie_plate_bg": "#101521",
        "bessie_plate_fg": "#ffffff",
        "bessie_line": "#141821",
    },
}


def _wheel_svg(c: dict[str, str], uid: str, part: str, delay: Any, cx: float, cy: float) -> str:
    """Build a spoked Edwardian roadster wheel centered at (cx, cy) with outer r=12.5."""
    tyre = c["bessie_tyre"]
    tyre_hi = c["bessie_tyre_hi"]
    brass = c["bessie_brass"]
    yellow = c["bessie_yellow"]
    line = c["bessie_line"]
    r_out = 12.5
    r_rim = 8.4

    # 8 spokes (4 diameter lines at 0, 45, 90, 135 deg)
    spokes = (
        f'<line x1="{rig.fmt(cx - r_rim)}" y1="{rig.fmt(cy)}" x2="{rig.fmt(cx + r_rim)}" y2="{rig.fmt(cy)}" stroke="{brass}" stroke-width="1.05"/>'
        f'<line x1="{rig.fmt(cx)}" y1="{rig.fmt(cy - r_rim)}" x2="{rig.fmt(cx)}" y2="{rig.fmt(cy + r_rim)}" stroke="{brass}" stroke-width="1.05"/>'
        f'<line x1="{rig.fmt(cx - 5.9)}" y1="{rig.fmt(cy - 5.9)}" x2="{rig.fmt(cx + 5.9)}" y2="{rig.fmt(cy + 5.9)}" stroke="{brass}" stroke-width="1.05"/>'
        f'<line x1="{rig.fmt(cx - 5.9)}" y1="{rig.fmt(cy + 5.9)}" x2="{rig.fmt(cx + 5.9)}" y2="{rig.fmt(cy - 5.9)}" stroke="{brass}" stroke-width="1.05"/>'
    )
    inner = (
        f'<circle cx="{rig.fmt(cx)}" cy="{rig.fmt(cy)}" r="{rig.fmt(r_out)}" fill="{tyre}" stroke="{line}" stroke-width="0.7"/>'
        f'<circle cx="{rig.fmt(cx)}" cy="{rig.fmt(cy)}" r="10.4" fill="none" stroke="{tyre_hi}" stroke-width="0.9" stroke-dasharray="4 3"/>'
        f'<circle cx="{rig.fmt(cx)}" cy="{rig.fmt(cy)}" r="{rig.fmt(r_rim)}" fill="{line}" stroke="{yellow}" stroke-width="1.4"/>'
        f"{spokes}"
        f'<circle cx="{rig.fmt(cx)}" cy="{rig.fmt(cy)}" r="2.5" fill="{brass}" stroke="{line}" stroke-width="0.55"/>'
        f'<circle cx="{rig.fmt(cx + 4.0)}" cy="{rig.fmt(cy)}" r="0.9" fill="{yellow}"/>'
    )
    return rig.joint(uid, part, delay, (cx, cy), inner)


def _wheel_spin_css(
    uid: str,
    drive_intervals: list[tuple[float, float]],
    total_s: float,
    delay: Any,
) -> str:
    """Compile counter-clockwise rolling keyframes for wheelF and wheelB during drive_intervals."""
    if total_s <= 0 or not drive_intervals:
        return ""
    sorted_iv = sorted((float(a), float(b)) for a, b in drive_intervals if b > a)
    if not sorted_iv:
        return ""

    frames: list[tuple[float, str]] = [(0.0, "transform:rotate(0deg)")]
    deg_acc = 0.0
    for t0, t1 in sorted_iv:
        t0 = max(0.0, min(total_s, t0))
        t1 = max(t0, min(total_s, t1))
        if t1 - t0 < 0.05:
            continue
        frames.append(((t0 / total_s) * 100.0, f"transform:rotate({rig.fmt(deg_acc, 0)}deg)"))
        # ~216 deg/sec forward (-x) = counter-clockwise (-deg)
        deg_acc -= round((t1 - t0) * 216.0)
        frames.append(((t1 / total_s) * 100.0, f"transform:rotate({rig.fmt(deg_acc, 0)}deg)"))
    frames.append((100.0, f"transform:rotate({rig.fmt(deg_acc, 0)}deg)"))

    d_expr = rig.css_delay(delay)
    dur = rig.fmt(total_s, 3)
    kf = f"k-{rig.slug(uid)}-wheel"
    kf_rule = rig._emit_keyframes(kf, frames)
    cls_f = rig.joint_class(uid, "wheelF")
    cls_b = rig.joint_class(uid, "wheelB")
    return "\n".join(
        [
            kf_rule,
            f".{cls_f},.{cls_b}{{animation:{kf} {dur}s linear {d_expr} infinite both}}",
        ]
    )


def draw_layers(
    c: dict[str, str],
    uid: str,
    delay: Any = 0,
    *,
    drive_intervals: list[tuple[float, float]] | None = None,
    total_s: float = 17.0,
    mirrored: bool = False,
    mode: str = "dark",
    **kwargs: Any,
) -> tuple[str, str, str]:
    """Return (back_svg, front_svg, css) so doc03 can sit between back and front layers."""
    _ = mode
    if drive_intervals is None:
        drive_intervals = [(5.4, 12.2)]

    yellow = c["bessie_yellow"]
    yellow_hi = c["bessie_yellow_hi"]
    yellow_shade = c["bessie_yellow_shade"]
    red = c["bessie_red"]
    red_shade = c["bessie_red_shade"]
    brass = c["bessie_brass"]
    brass_hi = c["bessie_brass_hi"]
    tyre = c["bessie_tyre"]
    fender = c["bessie_fender"]
    glass = c["bessie_glass"]
    lamp = c["bessie_lamp"]
    plate_bg = c["bessie_plate_bg"]
    plate_fg = c["bessie_plate_fg"]
    line = c["bessie_line"]

    # BACK LAYER: ground shadow, far-side tyres, dark footwell, red tufted seat, steering wheel
    back_svg = (
        "<g>"
        + rig.shadow(rx=54.0, ry=3.5, opacity=0.26, cx=-2.0)
        # Far-side wheels peeking slightly behind
        + f'<circle cx="-41.5" cy="-12.5" r="11.5" fill="{line}"/>'
        + f'<circle cx="30.5" cy="-12.5" r="11.5" fill="{line}"/>'
        # Dark interior footwell & cockpit inner wall
        + f'<rect x="-22.0" y="-26.5" width="38.0" height="16.5" fill="{fender}" stroke="{line}" stroke-width="0.6"/>'
        # Red tufted Edwardian leather seat cushion & high backrest
        + f'<rect x="-8.0" y="-23.5" width="20.0" height="5.5" rx="1.6" fill="{red_shade}" stroke="{line}" stroke-width="0.55"/>'
        + f'<path d="M7.5,-22.0 C10.5,-22.0 13.5,-28.0 14.5,-36.8 C15.0,-38.8 11.2,-39.6 9.2,-37.4 '
        + f'C8.2,-33.5 7.4,-27.0 6.5,-22.0 Z" fill="{red}" stroke="{line}" stroke-width="0.65"/>'
        + f'<path d="M9.6,-35.2 L12.8,-34.4 M9.0,-31.4 L12.4,-30.6 M8.4,-27.4 L11.8,-26.6" '
        + f'stroke="{red_shade}" stroke-width="0.85" stroke-linecap="round"/>'
        # Steering column & angled brass/dark rim (positioned right where doc03's hands grip!)
        + f'<line x1="-22.5" y1="-22.0" x2="-14.2" y2="-32.5" stroke="{brass}" stroke-width="1.6" stroke-linecap="round"/>'
        + f'<ellipse cx="-14.2" cy="-32.5" rx="2.0" ry="5.0" transform="rotate(-32 -14.2 -32.5)" '
        + f'fill="none" stroke="{tyre}" stroke-width="1.6"/>'
        + "</g>"
    )

    # FRONT LAYER: opaque yellow roadster body & door (covers doc03's legs!), brass radiator,
    # headlamps, windscreen, fenders, spinning spoked wheels, and non-mirroring "WHO 1" plate
    plate_text = rig.upright_text(
        "WHO 1",
        -4.0,
        -18.2,
        mirrored=mirrored,
        font_size=5.6,
        fill=plate_fg,
        font_weight="700",
        letter_spacing=0.45,
    )
    wheel_f = _wheel_svg(c, uid, "wheelF", delay, -39.0, -12.5)
    wheel_b = _wheel_svg(c, uid, "wheelB", delay, 33.0, -12.5)

    front_svg = (
        "<g>"
        # Rear boot/trunk & spare canvas hood behind seat
        + f'<path d="M13.5,-28.5 L44.5,-26.5 C47.5,-26.0 49.5,-22.5 49.5,-17.5 L48.5,-11.0 L13.5,-11.0 Z" '
        + f'fill="{yellow}" stroke="{line}" stroke-width="0.8" stroke-linejoin="round"/>'
        + f'<path d="M14.0,-30.5 C19.5,-34.5 29.0,-34.0 34.0,-27.5 L14.0,-27.5 Z" '
        + f'fill="{fender}" stroke="{line}" stroke-width="0.7"/>'
        + f'<line x1="15.0" y1="-26.2" x2="45.0" y2="-24.6" stroke="{yellow_hi}" stroke-width="1.2" opacity="0.85"/>'
        # Opaque yellow cockpit side body & door (layers cleanly OVER doc03's legs!)
        + f'<path d="M-21.0,-28.0 L14.5,-28.0 L14.5,-10.5 L-21.0,-10.5 Z" '
        + f'fill="{yellow}" stroke="{line}" stroke-width="0.8"/>'
        + f'<rect x="-20.2" y="-27.2" width="33.8" height="2.4" fill="{yellow_hi}" opacity="0.8"/>'
        + f'<rect x="-20.2" y="-14.2" width="33.8" height="3.2" fill="{yellow_shade}" opacity="0.65"/>'
        # Door panel crease & brass door handle
        + f'<path d="M-15.5,-27.5 L-15.5,-12.5 M8.5,-27.5 L8.5,-12.5" stroke="{yellow_shade}" stroke-width="0.7"/>'
        + f'<rect x="4.5" y="-25.5" width="3.0" height="1.1" rx="0.4" fill="{brass}" stroke="{line}" stroke-width="0.35"/>'
        # Iconic "WHO 1" license plate (NEVER mirrored!)
        + f'<rect x="-15.8" y="-21.9" width="23.6" height="7.4" rx="0.9" fill="{plate_bg}" stroke="{plate_fg}" stroke-width="0.65"/>'
        + plate_text
        # Sloped Edwardian yellow bonnet/hood + engine louvers
        + f'<path d="M-49.5,-27.8 L-20.5,-29.2 L-20.5,-11.0 L-50.5,-11.0 Z" '
        + f'fill="{yellow}" stroke="{line}" stroke-width="0.8" stroke-linejoin="round"/>'
        + f'<line x1="-48.5" y1="-26.6" x2="-21.5" y2="-27.9" stroke="{yellow_hi}" stroke-width="1.4" opacity="0.85"/>'
        + f'<path d="M-38.0,-23.5 V-17.0 M-35.2,-23.6 V-17.0 M-32.4,-23.7 V-17.0 M-29.6,-23.8 V-17.0" '
        + f'stroke="{yellow_shade}" stroke-width="0.9" stroke-linecap="round"/>'
        # Brass radiator grille & cap at nose (-x)
        + f'<rect x="-53.5" y="-28.8" width="4.4" height="17.8" rx="0.8" fill="{brass}" stroke="{line}" stroke-width="0.7"/>'
        + f'<line x1="-51.3" y1="-27.5" x2="-51.3" y2="-12.2" stroke="{brass_hi}" stroke-width="1.0"/>'
        + f'<rect x="-52.6" y="-31.4" width="2.6" height="2.8" rx="0.6" fill="{brass_hi}" stroke="{line}" stroke-width="0.5"/>'
        # Brass headlamp with glowing lens
        + f'<path d="M-54.2,-24.6 L-50.2,-25.6 L-50.2,-20.6 L-54.2,-21.6 Z" fill="{brass}" stroke="{line}" stroke-width="0.55"/>'
        + f'<ellipse cx="-54.4" cy="-23.1" rx="1.2" ry="2.2" fill="{lamp}" stroke="{line}" stroke-width="0.45"/>'
        # Angled brass-framed Edwardian windscreen
        + f'<polygon points="-20.0,-29.2 -16.8,-44.8 -14.2,-44.8 -17.4,-29.2" fill="{glass}" opacity="0.45"/>'
        + f'<line x1="-19.5" y1="-29.0" x2="-16.2" y2="-45.2" stroke="{brass}" stroke-width="1.8" stroke-linecap="round"/>'
        + f'<line x1="-19.5" y1="-29.0" x2="-16.2" y2="-45.2" stroke="{brass_hi}" stroke-width="0.6" stroke-linecap="round"/>'
        # Swept black Edwardian mudguards & running board
        + f'<path d="M-55.5,-13.5 C-54.0,-27.5 -24.5,-27.5 -22.0,-10.0 L18.0,-10.0 '
        + f'C20.0,-27.0 48.0,-27.0 50.5,-12.5" fill="none" stroke="{fender}" stroke-width="3.2" stroke-linecap="round"/>'
        + f'<path d="M-55.2,-13.8 C-53.6,-27.0 -24.8,-27.0 -22.2,-10.5 L17.8,-10.5 '
        + f'C19.8,-26.5 47.6,-26.5 50.0,-12.8" fill="none" stroke="{yellow_hi}" stroke-width="0.6" opacity="0.55"/>'
        # Spinning spoked wheels
        + wheel_f
        + wheel_b
        + "</g>"
    )

    css = _wheel_spin_css(uid, drive_intervals, total_s, delay)
    return back_svg, front_svg, css


def draw(c: dict[str, str], uid: str, delay: Any = 0, **kwargs: Any) -> tuple[str, str]:
    """Standard single-layer draw wrapper returning combined back + front SVG."""
    back_svg, front_svg, css = draw_layers(c, uid, delay=delay, **kwargs)
    return f"<g>{back_svg}{front_svg}</g>", css

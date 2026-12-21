"""K9 Mark I/II robotic dog + Fourth Doctor striped scarf helper.

Local units, origin (0, 0) = wheel skirt bottom-centre, facing -x.
K9 dimensions: ~30 units tall, ~45 units long.
"""

from __future__ import annotations

from typing import Any

try:
    from tools import rig
except ImportError:
    import rig  # type: ignore[no-redef]

HEIGHT = 30.0

COLORS: dict[str, dict[str, str]] = {
    "dark": {
        "k9_body": "#adb8c9",
        "k9_hi": "#dde6f2",
        "k9_shade": "#788496",
        "k9_line": "#2d3748",
        "k9_skirt": "#4c5769",
        "k9_collar": "#d93b48",
        "k9_panel": "#1a2233",
        "k9_visor": "#ff4252",
        "k9_visor_hi": "#ffc4c9",
        "k9_btn_r": "#ff5252",
        "k9_btn_y": "#ffd447",
        "k9_btn_g": "#4ce080",
        "k9_btn_b": "#54b8ff",
        "k9_scarf_burg": "#a82e46",
        "k9_scarf_mustard": "#e6b43c",
        "k9_scarf_olive": "#6d8c3e",
        "k9_scarf_brown": "#7a4d32",
        "k9_scarf_camel": "#d4a96a",
        "k9_scarf_red": "#cc413b",
    },
    "light": {
        "k9_body": "#7d8899",
        "k9_hi": "#a9b4c4",
        "k9_shade": "#535d6e",
        "k9_line": "#1f2736",
        "k9_skirt": "#2f3847",
        "k9_collar": "#b52230",
        "k9_panel": "#161e2e",
        "k9_visor": "#d91e2e",
        "k9_visor_hi": "#ff9ea6",
        "k9_btn_r": "#d92b2b",
        "k9_btn_y": "#c78d12",
        "k9_btn_g": "#1f8c4a",
        "k9_btn_b": "#1c6ec4",
        "k9_scarf_burg": "#7a1b2e",
        "k9_scarf_mustard": "#b58316",
        "k9_scarf_olive": "#4a6324",
        "k9_scarf_brown": "#59341e",
        "k9_scarf_camel": "#9e7238",
        "k9_scarf_red": "#9e2621",
    },
}

# Authentic irregular stripe rhythm inspired by the Fourth Doctor's Season 12 scarf
_SCARF_PATTERN: tuple[tuple[str, float], ...] = (
    ("k9_scarf_burg", 12.0),
    ("k9_scarf_mustard", 7.0),
    ("k9_scarf_camel", 10.0),
    ("k9_scarf_olive", 9.0),
    ("k9_scarf_brown", 11.0),
    ("k9_scarf_red", 6.0),
    ("k9_scarf_mustard", 8.5),
    ("k9_scarf_burg", 9.5),
    ("k9_scarf_camel", 8.0),
    ("k9_scarf_olive", 10.5),
    ("k9_scarf_brown", 7.5),
)


def draw_scarf(c: dict[str, str], uid: str, length: float = 180.0, **kwargs: Any) -> str:
    """Draw the Fourth Doctor's striped scarf from x=0 (TARDIS door) to x=-length.

    Positioned near y=-6 with wool texture ribbing and fringed tassels at x=-length
    so generate.py can slide and clip it cleanly at the TARDIS door edge.
    """
    _ = rig.slug(uid)
    total = max(16.0, float(length))
    top_y = -9.2
    h = 6.2
    bot_y = top_y + h

    pieces: list[str] = [
        # Subtle floor contact shadow beneath the trailing scarf
        f'<rect x="{rig.fmt(-total - 5)}" y="-1.6" width="{rig.fmt(total + 5)}" height="1.6" '
        f'rx="0.8" fill="#000000" opacity="0.16"/>',
    ]

    # Build colour stripes from x=0 outwards toward -total
    x_cur = 0.0
    idx = 0
    while x_cur < total - 0.1:
        key, sw = _SCARF_PATTERN[idx % len(_SCARF_PATTERN)]
        w = min(sw, total - x_cur)
        x_left = -(x_cur + w)
        fill = c[key]
        pieces.append(
            f'<rect x="{rig.fmt(x_left)}" y="{rig.fmt(top_y)}" width="{rig.fmt(w + 0.25)}" '
            f'height="{rig.fmt(h)}" fill="{fill}"/>'
        )
        x_cur += w
        idx += 1

    # Soft knitted edge highlight, lower fold shade, and crisp outline
    pieces.append(
        f'<rect x="{rig.fmt(-total)}" y="{rig.fmt(top_y)}" width="{rig.fmt(total)}" height="1.2" '
        f'fill="#ffffff" opacity="0.22"/>'
        f'<rect x="{rig.fmt(-total)}" y="{rig.fmt(bot_y - 1.3)}" width="{rig.fmt(total)}" height="1.3" '
        f'fill="#000000" opacity="0.22"/>'
        f'<line x1="0" y1="{rig.fmt(top_y + h * 0.5)}" x2="{rig.fmt(-total)}" y2="{rig.fmt(top_y + h * 0.5)}" '
        f'stroke="#000000" stroke-width="0.45" stroke-dasharray="2.4 2.0" opacity="0.18"/>'
        f'<rect x="{rig.fmt(-total)}" y="{rig.fmt(top_y)}" width="{rig.fmt(total)}" height="{rig.fmt(h)}" '
        f'fill="none" stroke="{c["k9_line"]}" stroke-width="0.65" opacity="0.75"/>'
    )

    # Fringed tassel end at x = -total
    tassel_colors = (
        c["k9_scarf_camel"],
        c["k9_scarf_burg"],
        c["k9_scarf_mustard"],
        c["k9_scarf_brown"],
        c["k9_scarf_olive"],
        c["k9_scarf_camel"],
    )
    fringe_parts: list[str] = []
    for i, tc in enumerate(tassel_colors):
        ty = top_y + 0.6 + i * ((h - 1.2) / max(1, len(tassel_colors) - 1))
        tlen = 5.4 + (i % 2) * 1.4
        dy = (i - 2.5) * 0.35
        fringe_parts.append(
            f'<line x1="{rig.fmt(-total)}" y1="{rig.fmt(ty)}" '
            f'x2="{rig.fmt(-total - tlen)}" y2="{rig.fmt(ty + dy)}" '
            f'stroke="{tc}" stroke-width="0.95" stroke-linecap="round"/>'
        )

    return f'<g>{"".join(pieces)}{"".join(fringe_parts)}</g>'


def draw(c: dict[str, str], uid: str, delay: Any = 0, **kwargs: Any) -> tuple[str, str]:
    """Render K9 facing -x with wagging tail antenna and glowing red visor."""
    body = c["k9_body"]
    hi = c["k9_hi"]
    shade = c["k9_shade"]
    line = c["k9_line"]
    skirt = c["k9_skirt"]
    collar = c["k9_collar"]
    panel = c["k9_panel"]
    visor = c["k9_visor"]
    visor_hi = c["k9_visor_hi"]
    btn_r = c["k9_btn_r"]
    btn_y = c["k9_btn_y"]
    btn_g = c["k9_btn_g"]
    btn_b = c["k9_btn_b"]

    ground = rig.shadow(rx=21.5, ry=2.5, opacity=0.22, cx=-0.8)

    # Wagging tail antenna (pivoted at rear upper deck)
    tail_inner = (
        f'<line x1="18.6" y1="-16.8" x2="26.8" y2="-23.4" stroke="{hi}" stroke-width="1.5" stroke-linecap="round"/>'
        f'<line x1="18.6" y1="-16.8" x2="26.8" y2="-23.4" stroke="{line}" stroke-width="0.45" stroke-linecap="round"/>'
        f'<circle cx="27.2" cy="-23.7" r="1.45" fill="{hi}" stroke="{line}" stroke-width="0.5"/>'
    )
    tail = rig.joint(uid, "tail", delay, (18.6, -16.8), tail_inner)

    # Hover / wheel skirt planted cleanly at y=0
    chassis = (
        f'<rect x="-19.0" y="-3.2" width="37.2" height="3.2" rx="1.1" fill="{skirt}" stroke="{line}" stroke-width="0.65"/>'
        f'<rect x="-18.0" y="-2.8" width="35.2" height="0.8" fill="{shade}" opacity="0.7"/>'
        f'<circle cx="-12.5" cy="-1.2" r="1.1" fill="{line}"/>'
        f'<circle cx="11.5" cy="-1.2" r="1.1" fill="{line}"/>'
    )

    # Sloped trapezoidal K9 body
    torso = (
        f'<polygon points="-19.2,-3.2 -19.2,-6.8 -8.2,-18.8 18.6,-18.8 19.2,-3.2" '
        f'fill="{body}" stroke="{line}" stroke-width="0.8" stroke-linejoin="round"/>'
        # Lower bevel shadow
        f'<polygon points="-18.8,-3.5 18.8,-3.5 18.6,-6.8 -18.8,-6.8" fill="{shade}" opacity="0.55"/>'
        # Top metallic highlight edge
        f'<polygon points="-8.2,-18.8 18.6,-18.8 18.2,-16.8 -7.2,-16.8" fill="{hi}" opacity="0.82"/>'
        # Sloped front chest highlight
        f'<line x1="-18.4" y1="-6.8" x2="-8.0" y2="-18.2" stroke="{hi}" stroke-width="1.1" opacity="0.7"/>'
        # Iconic red collar stripe at neck
        f'<polygon points="-10.6,-16.2 -7.8,-19.2 -4.8,-18.6 -7.6,-15.6" fill="{collar}" stroke="{line}" stroke-width="0.45"/>'
    )

    # Side control panel with colourful grid buttons
    ctrl_panel = (
        f'<rect x="-2.2" y="-15.8" width="14.6" height="8.2" rx="1.0" fill="{panel}" stroke="{hi}" stroke-width="0.6"/>'
        # Top row buttons
        f'<rect x="-0.8" y="-14.4" width="2.5" height="2.2" rx="0.3" fill="{btn_r}"/>'
        f'<rect x="2.6" y="-14.4" width="2.5" height="2.2" rx="0.3" fill="{btn_y}"/>'
        f'<rect x="6.0" y="-14.4" width="2.5" height="2.2" rx="0.3" fill="{btn_g}"/>'
        f'<rect x="9.4" y="-14.4" width="2.0" height="2.2" rx="0.3" fill="{btn_b}"/>'
        # Bottom row buttons
        f'<rect x="-0.8" y="-11.2" width="2.5" height="2.2" rx="0.3" fill="{btn_b}"/>'
        f'<rect x="2.6" y="-11.2" width="2.5" height="2.2" rx="0.3" fill="{hi}"/>'
        f'<rect x="6.0" y="-11.2" width="2.5" height="2.2" rx="0.3" fill="{btn_r}"/>'
        f'<rect x="9.4" y="-11.2" width="2.0" height="2.2" rx="0.3" fill="{btn_y}"/>'
    )
    # Pulsing status LED on the side panel
    led = rig.joint(
        uid,
        "led",
        delay,
        (14.8, -13.6),
        f'<circle cx="14.8" cy="-13.6" r="1.1" fill="{btn_g}"/>',
    )

    # Pointed mesh radar ears (back ear shaded, front ear bright)
    ears = (
        # Back ear
        f'<polygon points="-10.8,-24.6 -13.6,-30.2 -8.6,-25.4" fill="{shade}" stroke="{line}" stroke-width="0.65" stroke-linejoin="round"/>'
        f'<line x1="-11.7" y1="-26.5" x2="-9.7" y2="-25.8" stroke="{hi}" stroke-width="0.45" opacity="0.7"/>'
        # Front ear
        f'<polygon points="-8.2,-25.2 -9.4,-31.2 -5.8,-25.2" fill="{body}" stroke="{line}" stroke-width="0.7" stroke-linejoin="round"/>'
        f'<path d="M-8.4,-27.4 H-6.7 M-8.8,-29.2 H-7.4 M-7.7,-25.4 L-8.6,-29.8" '
        f'stroke="{hi}" stroke-width="0.5" opacity="0.8"/>'
    )

    # Sloped dog head, red laser visor, and nose laser emitter
    head = (
        f'<polygon points="-6.0,-17.8 -7.0,-25.4 -23.6,-20.8 -23.6,-18.2 -11.2,-16.6" '
        f'fill="{body}" stroke="{line}" stroke-width="0.8" stroke-linejoin="round"/>'
        # Top snout highlight
        f'<line x1="-7.4" y1="-24.6" x2="-22.8" y2="-20.3" stroke="{hi}" stroke-width="1.1" opacity="0.85"/>'
        # Lower jaw shade
        f'<polygon points="-23.2,-18.4 -11.2,-16.8 -6.4,-17.9 -11.5,-18.6" fill="{shade}" opacity="0.65"/>'
        # Red laser visor eye
        f'<polygon points="-17.6,-22.2 -10.4,-24.0 -9.8,-21.4 -17.0,-20.1" fill="{visor}" stroke="{line}" stroke-width="0.5"/>'
        f'<line x1="-16.4" y1="-21.6" x2="-11.2" y2="-22.9" stroke="{visor_hi}" stroke-width="0.9" stroke-linecap="round"/>'
        # Nose laser emitter nub
        f'<circle cx="-23.6" cy="-19.5" r="1.05" fill="{visor}" stroke="{line}" stroke-width="0.4"/>'
    )

    svg = f"<g>{ground}{tail}{chassis}{torso}{ctrl_panel}{led}{ears}{head}</g>"

    css_parts = [
        rig.loop_css(
            uid,
            "tail",
            [
                (0, "transform:rotate(-15deg)"),
                (50, "transform:rotate(14deg)"),
                (100, "transform:rotate(-15deg)"),
            ],
            period_s=0.46,
            delay=delay,
        ),
        rig.loop_css(
            uid,
            "led",
            [
                (0, "opacity:0.35"),
                (50, "opacity:1"),
                (100, "opacity:0.35"),
            ],
            period_s=1.1,
            delay=delay,
        ),
    ]
    return svg, "\n".join(css_parts)

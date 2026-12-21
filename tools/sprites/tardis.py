"""TARDIS (Classic Police Public Call Box) sprite for the Doctor Who theme.

Local units, origin (0, 0) = base bottom-centre, height ~110 units (lamp cap ~111.5).
Body is fully opaque so Phase 2 characters (e.g. 5th Doctor) can lean out from behind it.
"""

from __future__ import annotations

from typing import Any

try:
    from tools import rig
except ImportError:
    import rig  # type: ignore[no-redef]

HEIGHT = 110.0

COLORS: dict[str, dict[str, str]] = {
    "dark": {
        "tardis_blue": "#265ec4",
        "tardis_hi": "#4d89f0",
        "tardis_deep": "#173c85",
        "tardis_outline": "#0f2759",
        "tardis_win": "#ffe8a3",
        "tardis_win_hi": "#fff7d6",
        "tardis_mullion": "#1e3a6e",
        "tardis_sign_bg": "#0a1324",
        "tardis_sign_fg": "#f5f8ff",
        "tardis_notice_bg": "#eef3fa",
        "tardis_notice_fg": "#1a2840",
        "tardis_badge_bg": "#111b2e",
        "tardis_badge_fg": "#f0f4ff",
        "tardis_brass": "#e6be5c",
        "tardis_lamp": "#fff6cc",
        "tardis_glow": "#6bb6ff",
    },
    "light": {
        "tardis_blue": "#15408f",
        "tardis_hi": "#2a5ec0",
        "tardis_deep": "#0d2961",
        "tardis_outline": "#081a40",
        "tardis_win": "#f5df98",
        "tardis_win_hi": "#fff6d6",
        "tardis_mullion": "#102754",
        "tardis_sign_bg": "#0c1424",
        "tardis_sign_fg": "#ffffff",
        "tardis_notice_bg": "#f7f4ec",
        "tardis_notice_fg": "#1a2538",
        "tardis_badge_bg": "#121c30",
        "tardis_badge_fg": "#f5f7fb",
        "tardis_brass": "#c29228",
        "tardis_lamp": "#ffe999",
        "tardis_glow": "#3a7bd5",
    },
}


def _recessed_panel(
    x: float,
    y: float,
    w: float,
    h: float,
    deep: str,
    main: str,
    hi: str,
) -> str:
    """Draw a recessed Police Box door panel with top/left shadow and bottom/right bevel."""
    ix, iy, iw, ih = x + 1.2, y + 1.2, w - 2.4, h - 2.4
    return (
        f'<rect x="{rig.fmt(x)}" y="{rig.fmt(y)}" width="{rig.fmt(w)}" height="{rig.fmt(h)}" fill="{deep}"/>'
        f'<rect x="{rig.fmt(ix)}" y="{rig.fmt(iy)}" width="{rig.fmt(iw)}" height="{rig.fmt(ih)}" fill="{main}"/>'
        f'<path d="M{rig.fmt(ix)},{rig.fmt(iy + ih)} H{rig.fmt(ix + iw)} V{rig.fmt(iy)}" '
        f'fill="none" stroke="{hi}" stroke-width="0.7" opacity="0.65"/>'
    )


def _window_panel(
    x: float,
    y: float,
    w: float,
    h: float,
    deep: str,
    win: str,
    win_hi: str,
    mullion: str,
    hi: str,
) -> str:
    """Draw a 6-pane lit TARDIS window (3 columns x 2 rows) with frosted top panes."""
    ix, iy, iw, ih = x + 1.1, y + 1.1, w - 2.2, h - 2.2
    c1 = ix + iw / 3.0
    c2 = ix + (2.0 * iw) / 3.0
    r1 = iy + ih * 0.5
    return (
        f'<rect x="{rig.fmt(x)}" y="{rig.fmt(y)}" width="{rig.fmt(w)}" height="{rig.fmt(h)}" fill="{deep}"/>'
        f'<rect x="{rig.fmt(ix)}" y="{rig.fmt(iy)}" width="{rig.fmt(iw)}" height="{rig.fmt(ih)}" fill="{win}"/>'
        f'<rect x="{rig.fmt(ix)}" y="{rig.fmt(iy)}" width="{rig.fmt(iw)}" height="{rig.fmt(ih * 0.5)}" fill="{win_hi}" opacity="0.75"/>'
        f'<path d="M{rig.fmt(c1)},{rig.fmt(iy)} V{rig.fmt(iy + ih)} '
        f'M{rig.fmt(c2)},{rig.fmt(iy)} V{rig.fmt(iy + ih)} '
        f'M{rig.fmt(ix)},{rig.fmt(r1)} H{rig.fmt(ix + iw)}" '
        f'stroke="{mullion}" stroke-width="1.05"/>'
        f'<rect x="{rig.fmt(ix)}" y="{rig.fmt(iy)}" width="{rig.fmt(iw)}" height="{rig.fmt(ih)}" '
        f'fill="none" stroke="{mullion}" stroke-width="0.9"/>'
        f'<path d="M{rig.fmt(x)},{rig.fmt(y + h)} H{rig.fmt(x + w)}" stroke="{hi}" stroke-width="0.7" opacity="0.7"/>'
    )


def draw(c: dict[str, str], uid: str, delay: Any = 0, **kwargs: Any) -> tuple[str, str]:
    """Render the TARDIS with pulsing roof lamp, ambient glow, and non-mirroring header."""
    mirrored = bool(kwargs.get("mirrored", False))
    mode = str(kwargs.get("mode", "dark"))
    u = rig.slug(uid)

    blue = c["tardis_blue"]
    hi = c["tardis_hi"]
    deep = c["tardis_deep"]
    outline = c["tardis_outline"]
    win = c["tardis_win"]
    win_hi = c["tardis_win_hi"]
    mullion = c["tardis_mullion"]
    sign_bg = c["tardis_sign_bg"]
    sign_fg = c["tardis_sign_fg"]
    notice_bg = c["tardis_notice_bg"]
    notice_fg = c["tardis_notice_fg"]
    badge_bg = c["tardis_badge_bg"]
    badge_fg = c["tardis_badge_fg"]
    brass = c["tardis_brass"]
    lamp = c["tardis_lamp"]
    glow = c["tardis_glow"]

    glow_id = f"{u}-glow"
    lamp_id = f"{u}-lampglow"
    glow_peak = "0.38" if mode == "dark" else "0.22"

    defs = (
        f"<defs>"
        f'<radialGradient id="{glow_id}" cx="50%" cy="50%" r="50%">'
        f'<stop offset="0%" stop-color="{glow}" stop-opacity="{glow_peak}"/>'
        f'<stop offset="60%" stop-color="{glow}" stop-opacity="0.12"/>'
        f'<stop offset="100%" stop-color="{glow}" stop-opacity="0"/>'
        f"</radialGradient>"
        f'<radialGradient id="{lamp_id}" cx="50%" cy="50%" r="50%">'
        f'<stop offset="0%" stop-color="{lamp}" stop-opacity="0.95"/>'
        f'<stop offset="45%" stop-color="{win}" stop-opacity="0.45"/>'
        f'<stop offset="100%" stop-color="{win}" stop-opacity="0"/>'
        f"</radialGradient>"
        f"</defs>"
    )

    # Soft radial aura behind the TARDIS (pulses subtly)
    aura_inner = f'<ellipse cx="0" cy="-54" rx="38" ry="60" fill="url(#{glow_id})"/>'
    aura = rig.joint(uid, "aura", delay, (0, -54), aura_inner)

    # Ground shadow
    ground = rig.shadow(rx=28.5, ry=3.6, opacity=0.28)

    # Opaque main box + stepped base plinth
    body_base = (
        # Opaque core silhouette (prevents any bleed-through from characters behind TARDIS)
        f'<rect x="-24.5" y="-96.5" width="49" height="92" fill="{blue}"/>'
        # Lower stepped plinth
        f'<rect x="-27.5" y="-4.2" width="55" height="4.2" rx="0.6" fill="{deep}" stroke="{outline}" stroke-width="0.7"/>'
        f'<rect x="-27" y="-4.2" width="54" height="1" fill="{hi}" opacity="0.55"/>'
        # Upper plinth step
        f'<rect x="-25.8" y="-7.4" width="51.6" height="3.2" fill="{blue}" stroke="{outline}" stroke-width="0.6"/>'
        f'<rect x="-25.3" y="-7.4" width="50.6" height="0.9" fill="{hi}" opacity="0.65"/>'
        # Corner posts (left & right) with 3-tone shading
        f'<rect x="-25" y="-89" width="5.4" height="81.6" fill="{blue}" stroke="{outline}" stroke-width="0.6"/>'
        f'<rect x="-24.7" y="-88.5" width="1.5" height="80.6" fill="{hi}" opacity="0.75"/>'
        f'<rect x="-20.4" y="-88.5" width="0.8" height="80.6" fill="{deep}" opacity="0.7"/>'
        f'<rect x="19.6" y="-89" width="5.4" height="81.6" fill="{blue}" stroke="{outline}" stroke-width="0.6"/>'
        f'<rect x="19.9" y="-88.5" width="1.2" height="80.6" fill="{hi}" opacity="0.45"/>'
        f'<rect x="23.4" y="-88.5" width="1.3" height="80.6" fill="{deep}" opacity="0.75"/>'
        # Centre door stile + subtle seam
        f'<rect x="-1.4" y="-85.5" width="2.8" height="78.1" fill="{blue}"/>'
        f'<line x1="-1.4" y1="-85.5" x2="-1.4" y2="-7.4" stroke="{deep}" stroke-width="0.7"/>'
        f'<line x1="0.2" y1="-85.5" x2="0.2" y2="-7.4" stroke="{hi}" stroke-width="0.6" opacity="0.6"/>'
        f'<line x1="1.4" y1="-85.5" x2="1.4" y2="-7.4" stroke="{deep}" stroke-width="0.7"/>'
    )

    # 8 recessed door panels (2 columns x 4 rows)
    # Row 1: 6-pane lit windows
    win_l = _window_panel(-18.2, -82.5, 15.6, 16.0, deep, win, win_hi, mullion, hi)
    win_r = _window_panel(2.6, -82.5, 15.6, 16.0, deep, win, win_hi, mullion, hi)

    # Row 2: Left = Police Telephone notice plaque, Right = St John Ambulance badge
    p2_l = _recessed_panel(-18.2, -64.0, 15.6, 16.0, deep, blue, hi)
    notice = (
        f'<rect x="-15.8" y="-61.8" width="10.8" height="11.6" rx="0.6" fill="{notice_bg}" stroke="{outline}" stroke-width="0.6"/>'
        f'<rect x="-14.6" y="-60.5" width="8.4" height="1.4" fill="{notice_fg}"/>'
        f'<path d="M-14.4,-57.8 H-6.4 M-14.0,-55.8 H-6.8 M-14.4,-53.8 H-6.4 M-13.6,-51.8 H-7.2" '
        f'stroke="{notice_fg}" stroke-width="0.85" stroke-linecap="round"/>'
    )

    p2_r = _recessed_panel(2.6, -64.0, 15.6, 16.0, deep, blue, hi)
    badge = (
        f'<circle cx="10.4" cy="-56.0" r="4.1" fill="{badge_bg}" stroke="{badge_fg}" stroke-width="0.6"/>'
        f'<circle cx="10.4" cy="-56.0" r="2.9" fill="none" stroke="{badge_fg}" stroke-width="0.45" opacity="0.85"/>'
        f'<path d="M10.4,-58.3 L11.1,-56.7 L12.7,-56.0 L11.1,-55.3 L10.4,-53.7 L9.7,-55.3 L8.1,-56.0 L9.7,-56.7 Z" '
        f'fill="{badge_fg}"/>'
    )

    # Row 3 & Row 4: recessed panels + brass door handle on right door
    p3_l = _recessed_panel(-18.2, -45.5, 15.6, 16.0, deep, blue, hi)
    p3_r = _recessed_panel(2.6, -45.5, 15.6, 16.0, deep, blue, hi)
    p4_l = _recessed_panel(-18.2, -27.0, 15.6, 16.0, deep, blue, hi)
    p4_r = _recessed_panel(2.6, -27.0, 15.6, 16.0, deep, blue, hi)

    handle = (
        f'<rect x="2.1" y="-45.2" width="1.3" height="4.4" rx="0.6" fill="{brass}" stroke="{outline}" stroke-width="0.35"/>'
        f'<circle cx="-2.4" cy="-42.5" r="0.7" fill="{brass}"/>'
    )

    # "POLICE · BOX" header signbox (uses rig.upright_text so it NEVER mirrors)
    sign_text = rig.upright_text(
        "POLICE · BOX",
        0.0,
        -91.8,
        mirrored=mirrored,
        font_size=5.2,
        fill=sign_fg,
        font_weight="700",
        letter_spacing=0.45,
    )
    header = (
        f'<rect x="-26.5" y="-96.6" width="53" height="9.4" rx="0.6" fill="{blue}" stroke="{outline}" stroke-width="0.7"/>'
        f'<rect x="-26.5" y="-97.8" width="53" height="1.6" fill="{hi}" stroke="{outline}" stroke-width="0.5"/>'
        f'<rect x="-25.5" y="-87.4" width="51" height="1.5" fill="{deep}"/>'
        f'<rect x="-24.2" y="-95.4" width="48.4" height="7.0" rx="0.5" fill="{sign_bg}" stroke="{deep}" stroke-width="0.5"/>'
        f"{sign_text}"
    )

    # Stepped roof + lamp housing
    roof = (
        f'<polygon points="-24.8,-97.8 -22.2,-101.2 22.2,-101.2 24.8,-97.8" fill="{blue}" stroke="{outline}" stroke-width="0.6"/>'
        f'<line x1="-22" y1="-100.7" x2="22" y2="-100.7" stroke="{hi}" stroke-width="0.9" opacity="0.75"/>'
        f'<polygon points="-19.5,-101.2 -14.8,-104.6 14.8,-104.6 19.5,-101.2" fill="{deep}" stroke="{outline}" stroke-width="0.6"/>'
        f'<line x1="-14.5" y1="-104.1" x2="14.5" y2="-104.1" stroke="{hi}" stroke-width="0.8" opacity="0.7"/>'
        # Lamp base collar
        f'<rect x="-4.4" y="-106.2" width="8.8" height="1.8" rx="0.4" fill="{blue}" stroke="{outline}" stroke-width="0.5"/>'
    )

    # Pulsing top lantern
    lamp_halo = rig.joint(
        uid,
        "lamphalo",
        delay,
        (0, -108.6),
        f'<circle cx="0" cy="-108.6" r="10.5" fill="url(#{lamp_id})"/>',
    )
    lamp_bulb = rig.joint(
        uid,
        "lamp",
        delay,
        (0, -108.6),
        (
            f'<rect x="-3.0" y="-110.8" width="6.0" height="4.6" rx="1.1" fill="{lamp}" stroke="{outline}" stroke-width="0.55"/>'
            f'<circle cx="0" cy="-108.5" r="1.7" fill="#ffffff" opacity="0.88"/>'
        ),
    )
    lamp_cap = (
        f'<line x1="-1.2" y1="-110.8" x2="-1.2" y2="-106.2" stroke="{deep}" stroke-width="0.55"/>'
        f'<line x1="1.2" y1="-110.8" x2="1.2" y2="-106.2" stroke="{deep}" stroke-width="0.55"/>'
        f'<polygon points="-4.2,-110.8 0,-112.6 4.2,-110.8" fill="{deep}" stroke="{outline}" stroke-width="0.5"/>'
    )

    svg = (
        f"<g>"
        f"{defs}"
        f"{ground}"
        f"{aura}"
        f"{body_base}"
        f"{win_l}{win_r}"
        f"{p2_l}{notice}{p2_r}{badge}"
        f"{p3_l}{p3_r}{p4_l}{p4_r}"
        f"{handle}"
        f"{header}"
        f"{roof}"
        f"{lamp_halo}{lamp_bulb}{lamp_cap}"
        f"</g>"
    )

    css_parts = [
        rig.loop_css(
            uid,
            "lamphalo",
            [
                (0, "transform:scale(0.82);opacity:0.42"),
                (50, "transform:scale(1.18);opacity:0.95"),
                (100, "transform:scale(0.82);opacity:0.42"),
            ],
            period_s=1.8,
            delay=delay,
        ),
        rig.loop_css(
            uid,
            "lamp",
            [
                (0, "opacity:0.74"),
                (50, "opacity:1"),
                (100, "opacity:0.74"),
            ],
            period_s=1.8,
            delay=delay,
        ),
        rig.loop_css(
            uid,
            "aura",
            [
                (0, "transform:scale(0.95);opacity:0.65"),
                (50, "transform:scale(1.05);opacity:1"),
                (100, "transform:scale(0.95);opacity:0.65"),
            ],
            period_s=3.4,
            delay=delay,
        ),
    ]
    return svg, "\n".join(css_parts)

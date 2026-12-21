"""Third Doctor (Jon Pertwee) sprite for the Doctor Who theme.

Local units, origin (0, 0) = feet bottom-centre, facing -x, height 72 units.
Features white bouffant hair, velvet smoking jacket, frilled white shirt,
swinging red-lined opera cape, jointed walk rig, and seated pose for Bessie.
"""

from __future__ import annotations

from typing import Any

try:
    from tools import rig
except ImportError:
    import rig  # type: ignore[no-redef]

HEIGHT = 72.0
GAIT = "natural"

COLORS: dict[str, dict[str, str]] = {
    "dark": {
        "doc03_hair": "#e8edf5",
        "doc03_hair_hi": "#ffffff",
        "doc03_hair_shade": "#b4bfcf",
        "doc03_skin": "#f0c2a2",
        "doc03_skin_shade": "#cf9978",
        "doc03_jacket": "#8f2745",
        "doc03_jacket_hi": "#ba3c60",
        "doc03_jacket_shade": "#61172d",
        "doc03_lapel": "#252936",
        "doc03_frill": "#f7f9fc",
        "doc03_frill_shade": "#ced6e3",
        "doc03_cape": "#2b3040",
        "doc03_cape_red": "#e03647",
        "doc03_trouser": "#363d4f",
        "doc03_trouser_shade": "#232836",
        "doc03_shoe": "#1c202b",
        "doc03_brass": "#ebc352",
        "doc03_line": "#141824",
    },
    "light": {
        "doc03_hair": "#cfd6e0",
        "doc03_hair_hi": "#edf1f7",
        "doc03_hair_shade": "#9ba5b5",
        "doc03_skin": "#e3ae8a",
        "doc03_skin_shade": "#bd8460",
        "doc03_jacket": "#6e1932",
        "doc03_jacket_hi": "#99294a",
        "doc03_jacket_shade": "#4a0e20",
        "doc03_lapel": "#1c202b",
        "doc03_frill": "#e8ecf2",
        "doc03_frill_shade": "#bcc5d4",
        "doc03_cape": "#202433",
        "doc03_cape_red": "#bd1e2e",
        "doc03_trouser": "#292f40",
        "doc03_trouser_shade": "#191d29",
        "doc03_shoe": "#141720",
        "doc03_brass": "#b88918",
        "doc03_line": "#11141f",
    },
}

POSES: dict[str, dict[str, Any]] = {
    "idle": {
        "body": {"ty": 0.0},
        "torso": 0.0,
        "head": 0.0,
        "hipF": 0.0,
        "kneeF": 0.0,
        "ankleF": 0.0,
        "hipB": 0.0,
        "kneeB": 0.0,
        "ankleB": 0.0,
        "shF": 0.0,
        "elF": 6.0,
        "shB": 0.0,
        "elB": 6.0,
        "cape": 0.0,
    },
    "cape_a": {"cape": -14.0},
    "cape_b": {"cape": -7.0},
    "seated": {
        "body": {"ty": 11.0},
        "torso": 5.0,
        "head": -5.0,
        "hipF": 95.0,
        "kneeF": -125.0,
        "ankleF": 20.0,
        "hipB": 95.0,
        "kneeB": -125.0,
        "ankleB": 20.0,
        "shF": 50.0,
        "elF": 24.0,
        "shB": 46.0,
        "elB": 22.0,
        "cape": -24.0,
    },
}

ACTION_SEQ: list[tuple[float, str]] = [
    (0.0, "idle"),
    (2.2, "idle"),
    (2.7, "cape_a"),
    (3.4, "cape_b"),
    (4.1, "cape_a"),
    (4.4, "idle"),
    (5.1, "seated"),
    (12.6, "seated"),
    (13.2, "idle"),
]


def _leg_svg(c: dict[str, str], uid: str, delay: Any, side: str, x_off: float, is_back: bool) -> str:
    trouser = c["doc03_trouser_shade"] if is_back else c["doc03_trouser"]
    shoe = c["doc03_shoe"]
    line = c["doc03_line"]

    foot_inner = (
        f'<path d="M{rig.fmt(x_off + 2.5)},-3.8 L{rig.fmt(x_off - 1.6)},-3.8 '
        f'L{rig.fmt(x_off - 5.6)},-1.4 L{rig.fmt(x_off - 5.4)},0 L{rig.fmt(x_off + 2.6)},0 Z" '
        f'fill="{shoe}" stroke="{line}" stroke-width="0.55" stroke-linejoin="round"/>'
    )
    ankle = rig.joint(uid, f"ankle{side}", delay, (x_off, -3.8), foot_inner)

    shin_inner = (
        f'<polygon points="{rig.fmt(x_off - 2.6)},-19.8 {rig.fmt(x_off + 2.6)},-19.8 '
        f'{rig.fmt(x_off + 2.3)},-3.4 {rig.fmt(x_off - 2.4)},-3.4" '
        f'fill="{trouser}" stroke="{line}" stroke-width="0.6" stroke-linejoin="round"/>'
        f"{ankle}"
    )
    knee = rig.joint(uid, f"knee{side}", delay, (x_off, -19.5), shin_inner)

    thigh_inner = (
        f'<polygon points="{rig.fmt(x_off - 3.2)},-36.5 {rig.fmt(x_off + 3.4)},-36.5 '
        f'{rig.fmt(x_off + 2.7)},-19.2 {rig.fmt(x_off - 2.7)},-19.2" '
        f'fill="{trouser}" stroke="{line}" stroke-width="0.6" stroke-linejoin="round"/>'
        f"{knee}"
    )
    return rig.joint(uid, f"hip{side}", delay, (x_off, -36.0), thigh_inner)


def _arm_svg(c: dict[str, str], uid: str, delay: Any, side: str, x_off: float, is_back: bool) -> str:
    jacket = c["doc03_jacket_shade"] if is_back else c["doc03_jacket"]
    hi = c["doc03_jacket"] if is_back else c["doc03_jacket_hi"]
    frill = c["doc03_frill_shade"] if is_back else c["doc03_frill"]
    skin = c["doc03_skin_shade"] if is_back else c["doc03_skin"]
    line = c["doc03_line"]

    forearm_inner = (
        f'<polygon points="{rig.fmt(x_off - 1.7)},-44.2 {rig.fmt(x_off + 1.7)},-44.2 '
        f'{rig.fmt(x_off + 1.4)},-35.8 {rig.fmt(x_off - 1.5)},-35.8" '
        f'fill="{jacket}" stroke="{line}" stroke-width="0.55" stroke-linejoin="round"/>'
        # Frilled white shirt cuff
        f'<rect x="{rig.fmt(x_off - 1.7)}" y="-36.2" width="3.3" height="1.8" rx="0.5" fill="{frill}" stroke="{line}" stroke-width="0.4"/>'
        f'<ellipse cx="{rig.fmt(x_off - 0.3)}" cy="-33.4" rx="1.6" ry="1.9" fill="{skin}" stroke="{line}" stroke-width="0.5"/>'
    )
    elbow = rig.joint(uid, f"el{side}", delay, (x_off, -44.0), forearm_inner)

    upper_inner = (
        f'<path d="M{rig.fmt(x_off - 2.2)},-55.0 Q{rig.fmt(x_off)},-56.8 {rig.fmt(x_off + 2.2)},-55.0 '
        f'L{rig.fmt(x_off + 1.8)},-43.6 L{rig.fmt(x_off - 1.8)},-43.6 Z" '
        f'fill="{jacket}" stroke="{line}" stroke-width="0.6" stroke-linejoin="round"/>'
        f'<line x1="{rig.fmt(x_off - 1.2)}" y1="-54.0" x2="{rig.fmt(x_off - 1.1)}" y2="-44.2" stroke="{hi}" stroke-width="0.7" opacity="0.75"/>'
        f"{elbow}"
    )
    return rig.joint(uid, f"sh{side}", delay, (x_off, -55.0), upper_inner)


def draw(c: dict[str, str], uid: str, delay: Any = 0, **kwargs: Any) -> tuple[str, str]:
    """Render Third Doctor with swinging opera cape, walk rig, and Bessie seated pose."""
    walk_intervals = kwargs.get("walk_intervals")
    if walk_intervals is None:
        walk_intervals = [(2.2, 4.4)]
    action_seq = kwargs.get("action_seq") or ACTION_SEQ
    total_s = float(kwargs.get("total_s", 17.0))
    phase = float(kwargs.get("phase", 0.0))

    hair = c["doc03_hair"]
    hair_hi = c["doc03_hair_hi"]
    hair_shade = c["doc03_hair_shade"]
    skin = c["doc03_skin"]
    skin_shade = c["doc03_skin_shade"]
    jacket = c["doc03_jacket"]
    jacket_hi = c["doc03_jacket_hi"]
    lapel = c["doc03_lapel"]
    frill = c["doc03_frill"]
    frill_shade = c["doc03_frill_shade"]
    cape_c = c["doc03_cape"]
    cape_red = c["doc03_cape_red"]
    brass = c["doc03_brass"]
    line = c["doc03_line"]

    ground = rig.shadow(rx=11.0, ry=2.1, opacity=0.20)

    # Swinging red-lined opera cape behind the torso
    cape_inner = (
        f'<path d="M1.2,-55.8 L5.4,-54.8 L10.8,-22.5 L2.2,-20.5 L0.6,-38.0 Z" '
        f'fill="{cape_c}" stroke="{line}" stroke-width="0.65" stroke-linejoin="round"/>'
        f'<path d="M1.4,-54.0 L3.8,-53.2 L4.4,-21.4 L1.4,-21.8 Z" fill="{cape_red}"/>'
    )
    cape = rig.joint(uid, "cape", delay, (2.2, -55.0), cape_inner)

    leg_b = _leg_svg(c, uid, delay, "B", 0.9, is_back=True)
    arm_b = _arm_svg(c, uid, delay, "B", 1.8, is_back=True)
    leg_f = _leg_svg(c, uid, delay, "F", -0.8, is_back=False)
    arm_f = _arm_svg(c, uid, delay, "F", -0.4, is_back=False)

    # Head with iconic white bouffant hair & distinguished Pertwee profile
    head_inner = (
        f'<rect x="-1.6" y="-60.0" width="3.4" height="3.2" rx="0.9" fill="{skin_shade}" stroke="{line}" stroke-width="0.5"/>'
        # Face profile (facing -x)
        f'<path d="M-4.6,-65.6 L-5.8,-62.6 L-4.8,-62.0 L-4.8,-59.8 C-3.6,-58.4 0.8,-58.4 2.4,-59.8 '
        f'C3.6,-61.2 3.2,-66.0 0.8,-67.6 C-1.8,-68.4 -4.4,-67.2 -4.6,-65.6 Z" '
        f'fill="{skin}" stroke="{line}" stroke-width="0.6"/>'
        f'<circle cx="-3.1" cy="-64.2" r="0.65" fill="{line}"/>'
        f'<line x1="-4.4" y1="-61.0" x2="-2.6" y2="-61.0" stroke="{line}" stroke-width="0.5" stroke-linecap="round"/>'
        # Classic white bouffant hair swept back with sideburn
        f'<path d="M-4.8,-65.4 C-5.4,-69.4 -1.6,-72.2 3.0,-71.6 C7.0,-71.0 8.2,-66.4 6.6,-61.2 '
        f'C5.6,-58.6 3.0,-58.2 1.2,-59.6 C2.2,-61.6 1.8,-64.4 0.2,-65.4 '
        f'C-1.4,-66.2 -3.4,-66.0 -4.8,-65.4 Z" '
        f'fill="{hair}" stroke="{line}" stroke-width="0.65" stroke-linejoin="round"/>'
        f'<path d="M-2.8,-69.6 C0.2,-71.0 3.8,-70.4 5.6,-67.6" fill="none" stroke="{hair_hi}" stroke-width="1.1" stroke-linecap="round"/>'
        f'<path d="M1.4,-65.2 C3.4,-65.0 4.6,-62.8 4.4,-60.4" fill="none" stroke="{hair_shade}" stroke-width="0.9" stroke-linecap="round"/>'
    )
    head = rig.joint(uid, "head", delay, (0.0, -58.5), head_inner)

    # Velvet smoking jacket + frilled white jabot shirt
    torso_inner = (
        f'<path d="M-5.2,-55.8 C-2.4,-57.2 2.6,-57.2 5.2,-55.6 L5.6,-35.5 L-5.4,-35.5 Z" '
        f'fill="{jacket}" stroke="{line}" stroke-width="0.65" stroke-linejoin="round"/>'
        f'<line x1="-3.8" y1="-54.8" x2="-4.0" y2="-37.0" stroke="{jacket_hi}" stroke-width="0.85" opacity="0.75"/>'
        # Frilled white shirt V-front
        f'<polygon points="-4.6,-56.0 -0.6,-56.0 -2.6,-46.8 -4.8,-48.0" fill="{frill}" stroke="{frill_shade}" stroke-width="0.45"/>'
        f'<path d="M-4.4,-54.0 L-1.8,-53.2 M-4.4,-51.8 L-2.0,-51.0 M-4.4,-49.6 L-2.4,-49.0" '
        f'stroke="{frill_shade}" stroke-width="0.65" stroke-linecap="round"/>'
        # Black satin shawl lapel & brass buttons
        f'<path d="M-0.4,-56.2 L1.4,-55.6 L-2.4,-45.6 L-3.4,-46.6 Z" fill="{lapel}"/>'
        f'<circle cx="-2.4" cy="-42.5" r="0.7" fill="{brass}"/>'
        f'<circle cx="-2.4" cy="-39.0" r="0.7" fill="{brass}"/>'
        # High opera cape collar clasp
        f'<rect x="-1.2" y="-56.8" width="5.8" height="2.2" rx="0.6" fill="{cape_c}" stroke="{line}" stroke-width="0.45"/>'
        f'<circle cx="-1.2" cy="-55.6" r="0.8" fill="{brass}"/>'
        f"{head}"
    )
    torso = rig.joint(uid, "torso", delay, (0.0, -36.0), torso_inner)

    body = rig.joint(
        uid,
        "body",
        delay,
        (0.0, -36.0),
        f"{cape}{leg_b}{arm_b}{torso}{leg_f}{arm_f}",
    )

    svg = f"<g>{ground}{body}</g>"
    css = rig.actor_css(
        uid,
        walk_intervals,
        action_seq,
        POSES,
        total_s,
        step=0.38,
        preset=GAIT,
        delay=delay,
        phase=phase,
    )
    return svg, css

"""The Master (Delgado & Ainley) + 3 Disguised TARDISes + Impact Sparks.

Exports:
- draw(c, uid, delay=0, *, variant="delgado"|"ainley", ...) -> (svg, css)
  In "aim" pose (4.7..7.8s), the tissue-compression emitter tip sits at local (-18, -48).
- draw_disguise(c, uid, disguise="column"|"clock"|"maiden", ...) -> (svg, css)
- draw_sparks(c, uid, delay=0, ...) -> (svg, css) centered at (0, 0).
"""

from __future__ import annotations

from typing import Any

try:
    from tools import rig
except ImportError:
    import rig  # type: ignore[no-redef]

HEIGHT = 72.0
GAIT = "natural"
VARIANTS = ("delgado", "ainley")
DISGUISES = ("column", "clock", "maiden")

COLORS: dict[str, dict[str, str]] = {
    "dark": {
        "master_suit": "#2a2f3d",
        "master_suit_hi": "#4b5369",
        "master_suit_shade": "#191c26",
        "master_velvet": "#261f33",
        "master_crimson": "#c92a42",
        "master_skin": "#e8ba9b",
        "master_skin_shade": "#c49374",
        "master_hair": "#252833",
        "master_silver": "#bcc6d9",
        "master_tce": "#c9d4e6",
        "master_beam": "#ff4778",
        "master_spark": "#ffe47a",
        "master_line": "#11141d",
        # Disguises
        "master_stone": "#d6d1c4",
        "master_stone_hi": "#f0ece1",
        "master_stone_shade": "#9e988a",
        "master_wood": "#7d4a2a",
        "master_wood_hi": "#a6683f",
        "master_wood_shade": "#4f2c16",
        "master_brass": "#e6bc4e",
        "master_clock_face": "#f7f1de",
        "master_iron": "#5b6475",
        "master_iron_hi": "#838fa3",
        "master_iron_shade": "#383f4d",
    },
    "light": {
        "master_suit": "#212530",
        "master_suit_hi": "#3f4659",
        "master_suit_shade": "#14171f",
        "master_velvet": "#1f182b",
        "master_crimson": "#a3182e",
        "master_skin": "#dea987",
        "master_skin_shade": "#b88160",
        "master_hair": "#1c1f29",
        "master_silver": "#8c97ab",
        "master_tce": "#7a8699",
        "master_beam": "#d9164d",
        "master_spark": "#e69512",
        "master_line": "#0e1017",
        # Disguises
        "master_stone": "#b5afa0",
        "master_stone_hi": "#d4cec0",
        "master_stone_shade": "#7d776a",
        "master_wood": "#63381c",
        "master_wood_hi": "#87502c",
        "master_wood_shade": "#3d200e",
        "master_brass": "#b58719",
        "master_clock_face": "#ebe3cc",
        "master_iron": "#474f5e",
        "master_iron_hi": "#6b768a",
        "master_iron_shade": "#2a303b",
    },
}

POSES: dict[str, dict[str, Any]] = {
    "idle": {
        "torso": 0.0,
        "head": 0.0,
        "shF": 0.0,
        "elF": 8.0,
        "shB": 0.0,
        "elB": 6.0,
        "tceglow": {"o": 0.0},
    },
    # shF=73.5, elF=0 places TCE emitter tip at exact local (-18.0, -48.0)
    "aim": {
        "torso": -2.0,
        "head": 2.0,
        "shF": 73.5,
        "elF": 0.0,
        "shB": -10.0,
        "elB": 14.0,
        "tceglow": {"o": 1.0},
    },
    "fist_up": {
        "torso": -4.0,
        "head": -3.0,
        "shF": 124.0,
        "elF": 42.0,
        "shB": -14.0,
        "elB": 18.0,
        "tceglow": {"o": 0.0},
    },
    "fist_dn": {
        "torso": -1.0,
        "head": 2.0,
        "shF": 96.0,
        "elF": 28.0,
        "shB": -8.0,
        "elB": 12.0,
        "tceglow": {"o": 0.0},
    },
}

ACTION_SEQ: list[tuple[float, str]] = [
    (0.0, "idle"),
    (4.5, "idle"),
    (4.75, "aim"),
    (7.8, "aim"),
    (8.05, "fist_up"),
    (8.35, "fist_dn"),
    (8.65, "fist_up"),
    (8.95, "fist_dn"),
    (9.25, "fist_up"),
    (9.55, "fist_dn"),
    (9.85, "fist_up"),
    (10.1, "idle"),
]


def _leg_svg(c: dict[str, str], uid: str, delay: Any, side: str, x_off: float, is_back: bool) -> str:
    suit = c["master_suit_shade"] if is_back else c["master_suit"]
    line = c["master_line"]

    foot_inner = (
        f'<path d="M{rig.fmt(x_off + 2.5)},-3.8 L{rig.fmt(x_off - 1.6)},-3.8 '
        f'L{rig.fmt(x_off - 5.6)},-1.4 L{rig.fmt(x_off - 5.4)},0 L{rig.fmt(x_off + 2.6)},0 Z" '
        f'fill="{line}" stroke="{c["master_suit_hi"]}" stroke-width="0.35" stroke-linejoin="round"/>'
    )
    ankle = rig.joint(uid, f"ankle{side}", delay, (x_off, -3.8), foot_inner)

    shin_inner = (
        f'<polygon points="{rig.fmt(x_off - 2.6)},-19.8 {rig.fmt(x_off + 2.6)},-19.8 '
        f'{rig.fmt(x_off + 2.2)},-3.4 {rig.fmt(x_off - 2.4)},-3.4" '
        f'fill="{suit}" stroke="{line}" stroke-width="0.6" stroke-linejoin="round"/>'
        f"{ankle}"
    )
    knee = rig.joint(uid, f"knee{side}", delay, (x_off, -19.5), shin_inner)

    thigh_inner = (
        f'<polygon points="{rig.fmt(x_off - 3.2)},-36.5 {rig.fmt(x_off + 3.4)},-36.5 '
        f'{rig.fmt(x_off + 2.7)},-19.2 {rig.fmt(x_off - 2.7)},-19.2" '
        f'fill="{suit}" stroke="{line}" stroke-width="0.6" stroke-linejoin="round"/>'
        f"{knee}"
    )
    return rig.joint(uid, f"hip{side}", delay, (x_off, -36.0), thigh_inner)


def _arm_svg(
    c: dict[str, str],
    uid: str,
    delay: Any,
    side: str,
    x_off: float,
    is_back: bool,
    with_tce: bool = False,
) -> str:
    suit = c["master_suit_shade"] if is_back else c["master_suit"]
    hi = c["master_suit"] if is_back else c["master_suit_hi"]
    skin = c["master_skin_shade"] if is_back else c["master_skin"]
    line = c["master_line"]

    # Front arm shoulder pivot is (0.0, -53.5), elbow at (0.0, -43.0), TCE tip at (0.0, -34.6)
    # so shF=73.5 deg, elF=0 deg puts emitter tip at exact local (-18.1, -48.1)
    tce_svg = ""
    if with_tce:
        tce_glow = rig.joint(
            uid,
            "tceglow",
            delay,
            (x_off, -34.6),
            f'<circle cx="{rig.fmt(x_off)}" cy="-34.6" r="2.6" fill="{c["master_beam"]}" opacity="0.9"/>'
            f'<circle cx="{rig.fmt(x_off)}" cy="-34.6" r="1.1" fill="#ffffff"/>',
        )
        tce_svg = (
            f'<rect x="{rig.fmt(x_off - 0.75)}" y="-38.8" width="1.5" height="4.2" rx="0.5" '
            f'fill="{c["master_tce"]}" stroke="{line}" stroke-width="0.35"/>'
            f"{tce_glow}"
        )

    forearm_inner = (
        f'<polygon points="{rig.fmt(x_off - 1.6)},-43.2 {rig.fmt(x_off + 1.6)},-43.2 '
        f'{rig.fmt(x_off + 1.3)},-36.8 {rig.fmt(x_off - 1.4)},-36.8" '
        f'fill="{suit}" stroke="{line}" stroke-width="0.55" stroke-linejoin="round"/>'
        f'<ellipse cx="{rig.fmt(x_off)}" cy="-36.2" rx="1.5" ry="1.6" fill="{skin}" stroke="{line}" stroke-width="0.45"/>'
        f"{tce_svg}"
    )
    elbow = rig.joint(uid, f"el{side}", delay, (x_off, -43.0), forearm_inner)

    upper_inner = (
        f'<path d="M{rig.fmt(x_off - 2.1)},-53.5 Q{rig.fmt(x_off)},-55.3 {rig.fmt(x_off + 2.1)},-53.5 '
        f'L{rig.fmt(x_off + 1.7)},-42.6 L{rig.fmt(x_off - 1.7)},-42.6 Z" '
        f'fill="{suit}" stroke="{line}" stroke-width="0.6" stroke-linejoin="round"/>'
        f'<line x1="{rig.fmt(x_off - 1.1)}" y1="-52.5" x2="{rig.fmt(x_off - 1.0)}" y2="-43.2" stroke="{hi}" stroke-width="0.65" opacity="0.75"/>'
        f"{elbow}"
    )
    return rig.joint(uid, f"sh{side}", delay, (x_off, -53.5), upper_inner)


def draw(c: dict[str, str], uid: str, delay: Any = 0, **kwargs: Any) -> tuple[str, str]:
    """Render The Master (variant='delgado' or 'ainley') with TCE aim & fist shake."""
    variant = str(kwargs.get("variant", "delgado")).lower()
    if variant not in VARIANTS:
        variant = "delgado"
    walk_intervals = kwargs.get("walk_intervals")
    if walk_intervals is None:
        walk_intervals = [(2.5, 4.5), (10.2, 12.1)]
    action_seq = kwargs.get("action_seq") or ACTION_SEQ
    total_s = float(kwargs.get("total_s", 17.0))
    phase = float(kwargs.get("phase", 0.0))

    suit = c["master_velvet"] if variant == "ainley" else c["master_suit"]
    suit_hi = c["master_suit_hi"]
    crimson = c["master_crimson"]
    skin = c["master_skin"]
    skin_shade = c["master_skin_shade"]
    hair = c["master_hair"]
    silver = c["master_silver"]
    line = c["master_line"]

    ground = rig.shadow(rx=11.0, ry=2.1, opacity=0.22)

    leg_b = _leg_svg(c, uid, delay, "B", 0.9, is_back=True)
    arm_b = _arm_svg(c, uid, delay, "B", 1.8, is_back=True, with_tce=False)
    leg_f = _leg_svg(c, uid, delay, "F", -0.8, is_back=False)
    arm_f = _arm_svg(c, uid, delay, "F", 0.0, is_back=False, with_tce=True)

    # Head: Delgado (silver temples + neat goatee) vs Ainley (swept dark hair + pointed beard)
    if variant == "ainley":
        beard_svg = (
            f'<path d="M-4.6,-61.6 L-5.2,-59.8 L-4.1,-57.5 L-2.6,-58.8 L-3.6,-61.2 Z" fill="{hair}"/>'
            f'<line x1="-4.9" y1="-61.4" x2="-3.1" y2="-61.2" stroke="{hair}" stroke-width="0.9"/>'
        )
        hair_svg = (
            f'<path d="M-4.6,-66.2 C-4.8,-70.0 -1.0,-72.2 3.2,-71.2 C6.4,-70.2 6.8,-65.8 5.2,-61.4 '
            f'C4.4,-59.6 2.8,-59.2 1.8,-60.4 C2.6,-62.4 2.0,-65.2 0.0,-66.0 '
            f'C-1.8,-66.4 -3.4,-66.2 -4.6,-66.2 Z" fill="{hair}" stroke="{line}" stroke-width="0.6"/>'
            f'<path d="M-2.2,-69.6 C0.4,-70.8 3.2,-70.0 4.6,-67.8" fill="none" stroke="{suit_hi}" stroke-width="0.85" stroke-linecap="round"/>'
        )
    else:
        beard_svg = (
            f'<path d="M-4.6,-61.6 L-4.8,-59.2 L-3.4,-58.6 L-2.8,-59.8 L-3.6,-61.4 Z" fill="{hair}"/>'
            f'<line x1="-4.9" y1="-61.4" x2="-3.2" y2="-61.3" stroke="{hair}" stroke-width="0.85"/>'
        )
        hair_svg = (
            f'<path d="M-4.4,-66.2 C-4.6,-69.8 -1.0,-71.6 2.8,-70.8 C5.8,-70.0 6.2,-65.6 4.8,-61.8 '
            f'C3.8,-60.2 2.4,-60.0 1.6,-61.2 C2.4,-63.0 1.8,-65.2 -0.2,-65.8 '
            f'C-1.8,-66.2 -3.2,-66.2 -4.4,-66.2 Z" fill="{hair}" stroke="{line}" stroke-width="0.6"/>'
            # Iconic Delgado silver temple streak
            f'<path d="M-0.6,-65.4 C0.8,-65.4 2.0,-64.4 2.4,-62.6" fill="none" stroke="{silver}" stroke-width="1.05" stroke-linecap="round"/>'
        )

    head_inner = (
        f'<rect x="-1.6" y="-60.0" width="3.4" height="3.4" rx="0.9" fill="{skin_shade}" stroke="{line}" stroke-width="0.5"/>'
        f'<path d="M-4.5,-65.6 L-5.6,-62.6 L-4.7,-62.0 L-4.6,-59.6 C-3.4,-58.4 0.8,-58.4 2.4,-59.8 '
        f'C3.5,-61.4 3.0,-66.0 0.6,-67.4 C-1.8,-68.2 -4.2,-67.0 -4.5,-65.6 Z" '
        f'fill="{skin}" stroke="{line}" stroke-width="0.6"/>'
        # Piercing brow & eye
        f'<line x1="-4.1" y1="-65.0" x2="-2.2" y2="-64.4" stroke="{hair}" stroke-width="0.65" stroke-linecap="round"/>'
        f'<circle cx="-3.1" cy="-63.9" r="0.65" fill="{line}"/>'
        f"{beard_svg}"
        f"{hair_svg}"
    )
    head = rig.joint(uid, "head", delay, (0.0, -58.5), head_inner)

    # Torso: Nehru suit (Delgado) vs high-collar velvet suit with crimson trim (Ainley)
    if variant == "ainley":
        collar_svg = (
            f'<path d="M-3.0,-55.8 L-1.6,-59.6 L4.8,-59.2 L3.8,-55.2 Z" fill="{suit}" stroke="{line}" stroke-width="0.55"/>'
            f'<polygon points="-3.6,-55.6 -0.8,-55.6 -2.2,-47.2" fill="{crimson}"/>'
            f'<circle cx="-2.2" cy="-54.0" r="0.85" fill="{silver}"/>'
        )
    else:
        collar_svg = (
            f'<rect x="-2.4" y="-57.6" width="5.2" height="2.4" rx="0.6" fill="{suit}" stroke="{suit_hi}" stroke-width="0.45"/>'
            f'<line x1="-2.2" y1="-55.0" x2="-2.2" y2="-36.2" stroke="{suit_hi}" stroke-width="0.6" opacity="0.7"/>'
        )

    torso_inner = (
        f'<path d="M-5.0,-55.5 C-2.4,-56.8 2.6,-56.8 5.0,-55.2 L5.4,-35.5 L-5.2,-35.5 Z" '
        f'fill="{suit}" stroke="{line}" stroke-width="0.65" stroke-linejoin="round"/>'
        f'<line x1="-3.6" y1="-54.4" x2="-3.8" y2="-37.0" stroke="{suit_hi}" stroke-width="0.8" opacity="0.7"/>'
        f"{collar_svg}"
        f"{head}"
    )
    torso = rig.joint(uid, "torso", delay, (0.0, -36.0), torso_inner)

    body = rig.joint(
        uid,
        "body",
        delay,
        (0.0, -36.0),
        f"{leg_b}{arm_b}{torso}{leg_f}{arm_f}",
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


def draw_disguise(
    c: dict[str, str],
    uid: str,
    disguise: str = "column",
    delay: Any = 0,
    *,
    mode: str = "dark",
    mirrored: bool = False,
    total_s: float = 17.0,
    **kwargs: Any,
) -> tuple[str, str]:
    """Render one of the Master's 3 TARDIS disguises: 'column', 'clock', or 'maiden'."""
    _ = (mode, mirrored, total_s)
    kind = str(disguise).lower()
    line = c["master_line"]

    if kind == "clock":
        wood = c["master_wood"]
        wood_hi = c["master_wood_hi"]
        wood_sh = c["master_wood_shade"]
        brass = c["master_brass"]
        face = c["master_clock_face"]

        pend_inner = (
            f'<line x1="0" y1="-67.0" x2="0" y2="-33.0" stroke="{brass}" stroke-width="1.2"/>'
            f'<circle cx="0" cy="-32.0" r="4.0" fill="{brass}" stroke="{wood_sh}" stroke-width="0.6"/>'
            f'<circle cx="-1.1" cy="-33.1" r="1.2" fill="#ffffff" opacity="0.6"/>'
        )
        pendulum = rig.joint(uid, "pendulum", delay, (0.0, -67.0), pend_inner)

        svg = (
            "<g>"
            + rig.shadow(rx=22.0, ry=3.0, opacity=0.25)
            # Stepped mahogany base plinth
            + f'<rect x="-18.5" y="-5.0" width="37.0" height="5.0" rx="0.6" fill="{wood_sh}" stroke="{line}" stroke-width="0.7"/>'
            + f'<rect x="-16.0" y="-19.5" width="32.0" height="14.5" fill="{wood}" stroke="{line}" stroke-width="0.7"/>'
            + f'<rect x="-12.5" y="-17.0" width="25.0" height="9.5" fill="{wood_sh}" stroke="{wood_hi}" stroke-width="0.6"/>'
            # Waist trunk + recessed dark pendulum bay
            + f'<rect x="-12.8" y="-76.0" width="25.6" height="56.5" fill="{wood}" stroke="{line}" stroke-width="0.75"/>'
            + f'<rect x="-11.6" y="-75.0" width="2.0" height="54.5" fill="{wood_hi}" opacity="0.65"/>'
            + f'<rect x="-8.2" y="-71.0" width="16.4" height="46.5" rx="1.2" fill="{line}" stroke="{brass}" stroke-width="0.7"/>'
            + pendulum
            # Subtle glass sheen over pendulum door
            + f'<line x1="-6.0" y1="-66.0" x2="4.5" y2="-52.0" stroke="#ffffff" stroke-width="0.9" opacity="0.16"/>'
            # Ornate hood, swan-neck pediment, and brass finial
            + f'<rect x="-16.5" y="-100.5" width="33.0" height="24.5" rx="1.0" fill="{wood}" stroke="{line}" stroke-width="0.75"/>'
            + f'<path d="M-17.5,-100.5 C-14.0,-107.5 -5.0,-107.5 -2.2,-101.0 L2.2,-101.0 '
            + f'C5.0,-107.5 14.0,-107.5 17.5,-100.5 Z" fill="{wood_sh}" stroke="{line}" stroke-width="0.7"/>'
            + f'<circle cx="0" cy="-105.5" r="2.2" fill="{brass}" stroke="{line}" stroke-width="0.5"/>'
            + f'<line x1="0" y1="-107.7" x2="0" y2="-109.2" stroke="{brass}" stroke-width="1.0"/>'
            # Brass clock dial & hands
            + f'<circle cx="0" cy="-88.5" r="9.6" fill="{face}" stroke="{brass}" stroke-width="1.6"/>'
            + f'<circle cx="0" cy="-88.5" r="7.8" fill="none" stroke="{wood_sh}" stroke-width="0.5" stroke-dasharray="1.0 3.08"/>'
            + f'<line x1="0" y1="-88.5" x2="-4.2" y2="-91.8" stroke="{line}" stroke-width="1.15" stroke-linecap="round"/>'
            + f'<line x1="0" y1="-88.5" x2="5.0" y2="-93.0" stroke="{line}" stroke-width="0.85" stroke-linecap="round"/>'
            + f'<circle cx="0" cy="-88.5" r="1.1" fill="{brass}"/>'
            + "</g>"
        )
        css = rig.loop_css(
            uid,
            "pendulum",
            [
                (0, "transform:rotate(-10deg)"),
                (50, "transform:rotate(10deg)"),
                (100, "transform:rotate(-10deg)"),
            ],
            period_s=1.6,
            delay=delay,
        )
        return svg, css

    if kind == "maiden":
        iron = c["master_iron"]
        iron_hi = c["master_iron_hi"]
        iron_sh = c["master_iron_shade"]

        svg = (
            "<g>"
            + rig.shadow(rx=21.0, ry=3.0, opacity=0.26)
            # Heavy iron base feet
            + f'<rect x="-13.5" y="-5.5" width="27.0" height="5.5" rx="0.8" fill="{iron_sh}" stroke="{line}" stroke-width="0.75"/>'
            # Anthropomorphic iron sarcophagus body
            + f'<path d="M-10.5,-5.5 L-13.0,-42.0 L-17.2,-74.0 C-17.0,-80.0 -11.5,-83.5 -9.5,-85.5 '
            + f'L-10.5,-96.0 C-9.5,-103.0 -4.8,-105.5 0,-105.5 C4.8,-105.5 9.5,-103.0 10.5,-96.0 '
            + f'L9.5,-85.5 C11.5,-83.5 17.0,-80.0 17.2,-74.0 L13.0,-42.0 L10.5,-5.5 Z" '
            + f'fill="{iron}" stroke="{line}" stroke-width="0.85" stroke-linejoin="round"/>'
            # 3-tone shading (left highlight, right shade)
            + f'<path d="M-9.5,-7.0 L-11.8,-42.0 L-15.6,-73.5 C-15.4,-78.2 -10.6,-81.4 -8.4,-83.4 L-6.2,-83.4 '
            + f'L-11.0,-73.0 L-8.0,-42.0 L-6.2,-7.0 Z" fill="{iron_hi}" opacity="0.55"/>'
            + f'<path d="M9.5,-7.0 L11.8,-42.0 L15.6,-73.5 C15.4,-78.2 10.6,-81.4 8.4,-83.4 L6.0,-83.4 '
            + f'L10.5,-73.0 L7.8,-42.0 L6.0,-7.0 Z" fill="{iron_sh}" opacity="0.55"/>'
            # Central vertical door split & gothic rib bands
            + f'<line x1="0" y1="-84.0" x2="0" y2="-5.5" stroke="{line}" stroke-width="1.2"/>'
            + f'<path d="M-15.6,-68.0 H15.6 M-14.2,-46.0 H14.2 M-11.8,-24.0 H11.8" stroke="{iron_sh}" stroke-width="2.2"/>'
            + f'<path d="M-15.6,-68.0 H15.6 M-14.2,-46.0 H14.2 M-11.8,-24.0 H11.8" stroke="{iron_hi}" stroke-width="0.6" opacity="0.7"/>'
            # Rivets along door seam
            + f'<path d="M-3.5,-74 V-73 M3.5,-74 V-73 M-3.5,-56 V-55 M3.5,-56 V-55 M-3.5,-34 V-33 M3.5,-34 V-33 M-3.5,-14 V-13 M3.5,-14 V-13" '
            + f'stroke="{iron_hi}" stroke-width="1.5" stroke-linecap="round"/>'
            # Sculpted medieval iron face mask
            + f'<path d="M-6.2,-96.5 Q0,-99.0 6.2,-96.5" fill="none" stroke="{iron_sh}" stroke-width="1.1"/>'
            + f'<rect x="-5.2" y="-95.2" width="3.4" height="1.5" rx="0.5" fill="{line}"/>'
            + f'<rect x="1.8" y="-95.2" width="3.4" height="1.5" rx="0.5" fill="{line}"/>'
            + f'<line x1="0" y1="-94.8" x2="0" y2="-90.5" stroke="{iron_hi}" stroke-width="1.0"/>'
            + f'<line x1="-3.2" y1="-88.4" x2="3.2" y2="-88.4" stroke="{line}" stroke-width="1.1" stroke-linecap="round"/>'
            + "</g>"
        )
        return svg, ""

    # Default: "column" — fluted classical Ionic column (~105 units tall)
    stone = c["master_stone"]
    stone_hi = c["master_stone_hi"]
    stone_sh = c["master_stone_shade"]

    svg = (
        "<g>"
        + rig.shadow(rx=24.0, ry=3.2, opacity=0.25)
        # Stepped pedestal plinth & Attic torus base
        + f'<rect x="-21.0" y="-5.0" width="42.0" height="5.0" rx="0.5" fill="{stone_sh}" stroke="{line}" stroke-width="0.7"/>'
        + f'<rect x="-17.5" y="-11.5" width="35.0" height="6.5" fill="{stone}" stroke="{line}" stroke-width="0.7"/>'
        + f'<rect x="-15.0" y="-16.0" width="30.0" height="4.5" rx="1.8" fill="{stone_hi}" stroke="{line}" stroke-width="0.65"/>'
        # Fluted classical column shaft
        + f'<polygon points="-12.4,-16.0 12.4,-16.0 11.2,-89.0 -11.2,-89.0" fill="{stone}" stroke="{line}" stroke-width="0.75"/>'
        + f'<rect x="-11.2" y="-88.5" width="3.2" height="72.0" fill="{stone_hi}" opacity="0.75"/>'
        + f'<rect x="7.6" y="-88.5" width="3.6" height="72.0" fill="{stone_sh}" opacity="0.65"/>'
        # Vertical flutes
        + f'<path d="M-7.2,-87.0 V-18.0 M-3.6,-87.0 V-18.0 M0,-87.0 V-18.0 M3.6,-87.0 V-18.0 M7.2,-87.0 V-18.0" '
        + f'stroke="{stone_sh}" stroke-width="1.35" stroke-linecap="round"/>'
        + f'<path d="M-6.4,-87.0 V-18.0 M-2.8,-87.0 V-18.0 M0.8,-87.0 V-18.0 M4.4,-87.0 V-18.0" '
        + f'stroke="{stone_hi}" stroke-width="0.6" opacity="0.7"/>'
        # Ionic capital with scrolled volutes & abacus cornice
        + f'<rect x="-15.5" y="-98.5" width="31.0" height="9.5" rx="1.2" fill="{stone}" stroke="{line}" stroke-width="0.7"/>'
        + f'<circle cx="-15.5" cy="-93.5" r="5.6" fill="{stone_hi}" stroke="{line}" stroke-width="0.7"/>'
        + f'<circle cx="-15.5" cy="-93.5" r="3.1" fill="none" stroke="{stone_sh}" stroke-width="1.0"/>'
        + f'<circle cx="-15.5" cy="-93.5" r="1.1" fill="{stone_sh}"/>'
        + f'<circle cx="15.5" cy="-93.5" r="5.6" fill="{stone}" stroke="{line}" stroke-width="0.7"/>'
        + f'<circle cx="15.5" cy="-93.5" r="3.1" fill="none" stroke="{stone_sh}" stroke-width="1.0"/>'
        + f'<circle cx="15.5" cy="-93.5" r="1.1" fill="{stone_sh}"/>'
        + f'<rect x="-21.5" y="-105.0" width="43.0" height="6.5" rx="0.6" fill="{stone_hi}" stroke="{line}" stroke-width="0.75"/>'
        + f'<rect x="-21.0" y="-100.5" width="42.0" height="1.8" fill="{stone_sh}" opacity="0.6"/>'
        + "</g>"
    )
    return svg, ""


def draw_sparks(
    c: dict[str, str],
    uid: str,
    delay: Any = 0,
    *,
    mode: str = "dark",
    total_s: float = 17.0,
    **kwargs: Any,
) -> tuple[str, str]:
    """Render crackling beam-impact sparks centered at local (0, 0)."""
    _ = (mode, total_s)
    beam = c["master_beam"]
    spark = c["master_spark"]

    burst_a = rig.joint(
        uid,
        "sparka",
        delay,
        (0.0, 0.0),
        (
            f'<path d="M-12,-4 L-4,-1 L-9,8 L-1,3 L6,12 L4,2 L13,-2 L4,-4 L9,-12 L1,-4 L-6,-11 L-3,-3 Z" '
            f'fill="{beam}" opacity="0.88"/>'
            f'<circle cx="-11" cy="-9" r="1.3" fill="{spark}"/>'
            f'<circle cx="12" cy="7" r="1.2" fill="{spark}"/>'
            f'<circle cx="-8" cy="11" r="1.1" fill="{beam}"/>'
        ),
    )
    burst_b = rig.joint(
        uid,
        "sparkb",
        delay,
        (0.0, 0.0),
        (
            f'<path d="M-8,0 L0,-2 L2,-10 L3,-2 L10,1 L3,3 L1,10 L-2,3 Z" fill="{spark}"/>'
            f'<circle cx="0" cy="0" r="3.2" fill="#ffffff" opacity="0.95"/>'
            f'<circle cx="10" cy="-8" r="1.1" fill="#ffffff"/>'
            f'<circle cx="-12" cy="4" r="1.0" fill="{spark}"/>'
        ),
    )

    svg = f"<g>{burst_a}{burst_b}</g>"
    css = "\n".join(
        [
            rig.loop_css(
                uid,
                "sparka",
                [
                    (0, "transform:scale(0.8) rotate(0deg);opacity:0.8"),
                    (50, "transform:scale(1.22) rotate(22deg);opacity:1"),
                    (100, "transform:scale(0.8) rotate(0deg);opacity:0.8"),
                ],
                period_s=0.36,
                delay=delay,
            ),
            rig.loop_css(
                uid,
                "sparkb",
                [
                    (0, "transform:scale(1.15) rotate(0deg);opacity:1"),
                    (50, "transform:scale(0.75) rotate(-28deg);opacity:0.75"),
                    (100, "transform:scale(1.15) rotate(0deg);opacity:1"),
                ],
                period_s=0.28,
                delay=delay,
            ),
        ]
    )
    return svg, css

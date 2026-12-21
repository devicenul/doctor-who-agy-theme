"""Fourteenth Doctor (David Tennant) sprite module for the Doctor Who theme.

Local coordinates: origin (0, 0) = feet bottom-centre, facing -x, ~72 units tall.
Spiky brown hair, navy tartan suit (subtle plaid lines), cool blue-grey long
coat (distinct from Tenth's brown trench), and dark trainers. Action (4.4..9.8s):
surprised double-take recoil, then extends hand to project a glowing cyan
hard-light hex shield arc in front of him.
"""

from __future__ import annotations

from typing import Any

try:
    from .. import rig
except ImportError:  # pragma: no cover - direct import fallback
    import rig  # type: ignore[no-redef]

HEIGHT = 72.0
GAIT = "natural"

COLORS: dict[str, dict[str, str]] = {
    "dark": {
        "doc14_skin": "#edd0b6",
        "doc14_skin_sh": "#c49a78",
        "doc14_hair": "#593822",
        "doc14_hair_hi": "#875a3a",
        "doc14_hair_sh": "#362012",
        "doc14_coat": "#5c708a",
        "doc14_coat_hi": "#88a0bd",
        "doc14_coat_sh": "#374659",
        "doc14_suit": "#1f2e4a",
        "doc14_suit_sh": "#141f33",
        "doc14_tartan": "#4f6f9e",
        "doc14_tartan_r": "#8c3d4c",
        "doc14_shirt": "#d4e3f5",
        "doc14_tie": "#162238",
        "doc14_shoe": "#202530",
        "doc14_sole": "#aeb8c7",
        "doc14_shield": "#38e8ff",
        "doc14_shield_hi": "#ccf9ff",
        "doc14_outline": "#101520",
    },
    "light": {
        "doc14_skin": "#e0b998",
        "doc14_skin_sh": "#b38764",
        "doc14_hair": "#472b19",
        "doc14_hair_hi": "#6e462b",
        "doc14_hair_sh": "#29180d",
        "doc14_coat": "#465870",
        "doc14_coat_hi": "#6b819e",
        "doc14_coat_sh": "#2a3647",
        "doc14_suit": "#1a2740",
        "doc14_suit_sh": "#101829",
        "doc14_tartan": "#426391",
        "doc14_tartan_r": "#7d3240",
        "doc14_shirt": "#dce8f5",
        "doc14_tie": "#121b2e",
        "doc14_shoe": "#1a1e26",
        "doc14_sole": "#8d98a8",
        "doc14_shield": "#0082a3",
        "doc14_shield_hi": "#00b8d9",
        "doc14_outline": "#141924",
    },
}

# Action: surprised double-take (4.4..5.1s), then brace & project cyan hard-light shield (5.2..9.2s).
POSES: dict[str, dict[str, Any]] = {
    "idle": {
        "torso": 0, "head": 0, "shF": -6, "elF": 14, "shB": -2, "elB": 10,
        "shield": {"sx": 0.25, "sy": 0.25, "o": 0.0},
    },
    "recoil": {
        "torso": 6, "head": 15, "shF": 42, "elF": 54, "shB": -12, "elB": 28,
        "shield": {"sx": 0.25, "sy": 0.25, "o": 0.0},
    },
    "snap": {
        "torso": -3, "head": -9, "shF": 62, "elF": 36, "shB": -10, "elB": 24,
        "shield": {"sx": 0.4, "sy": 0.4, "o": 0.0},
    },
    "brace": {
        "torso": -5, "head": -2, "shF": 74, "elF": 16, "shB": -16, "elB": 26,
        "shield": {"sx": 1.0, "sy": 1.0, "o": 0.95},
    },
    "pulse": {
        "torso": -4, "head": -3, "shF": 76, "elF": 14, "shB": -14, "elB": 24,
        "shield": {"sx": 1.07, "sy": 1.05, "o": 1.0},
    },
    "drop": {
        "torso": -2, "head": -1, "shF": 50, "elF": 28, "shB": -6, "elB": 14,
        "shield": {"sx": 0.35, "sy": 0.35, "o": 0.0},
    },
}

ACTION_SEQ: list[tuple[float, str]] = [
    (0.0, "idle"),
    (4.3, "idle"),
    (4.6, "recoil"),
    (4.95, "snap"),
    (5.3, "brace"),
    (6.0, "pulse"),
    (6.7, "brace"),
    (7.4, "pulse"),
    (8.1, "brace"),
    (8.7, "pulse"),
    (9.2, "drop"),
    (9.6, "idle"),
    (9.9, "idle"),
    (10.1, "idle"),
    (12.2, "idle"),
]


def _draw_leg(c: dict[str, str], uid: str, delay: Any, side: str, cx: float) -> str:
    front = side == "F"
    suit = c["doc14_suit"] if front else c["doc14_suit_sh"]
    tartan = c["doc14_tartan"]
    tr_r = c["doc14_tartan_r"]
    sh = c["doc14_shoe"]
    sole = c["doc14_sole"]
    out = c["doc14_outline"]

    ankle_svg = (
        f'<path d="M{rig.fmt(cx-2.3)},-3.6h4.7l.6,2.5l-.2,1.1h-9.6q.6-2.4,4.5-3.6Z" '
        f'fill="{sh}" stroke="{out}" stroke-width=".65" stroke-linejoin="round"/>'
        f'<line x1="{rig.fmt(cx-6.6)}" y1="-.6" x2="{rig.fmt(cx+2.6)}" y2="-.6" stroke="{sole}" stroke-width=".9"/>'
    )
    ankle_g = rig.joint(uid, f"ankle{side}", delay, (cx, -3.0), ankle_svg)

    plaid_s = (
        f'<path d="M{rig.fmt(cx-2.3)},-14h4.6M{rig.fmt(cx-2.2)},-9h4.4M{rig.fmt(cx-.6)},-18.8v15" '
        f'stroke="{tartan}" stroke-width=".45" opacity=".65"/>'
        f'<line x1="{rig.fmt(cx+.9)}" y1="-18.6" x2="{rig.fmt(cx+.9)}" y2="-4" stroke="{tr_r}" stroke-width=".35" opacity=".45"/>'
        if front else ""
    )
    shin_svg = (
        f'<path d="M{rig.fmt(cx-2.6)},-19.2h5.2l-.4,16h-4.5Z" fill="{suit}" stroke="{out}" stroke-width=".65"/>'
        + plaid_s + ankle_g
    )
    knee_g = rig.joint(uid, f"knee{side}", delay, (cx, -18.8), shin_svg)

    plaid_t = (
        f'<path d="M{rig.fmt(cx-2.8)},-29h5.6M{rig.fmt(cx-2.8)},-24h5.6M{rig.fmt(cx-.6)},-35v16" '
        f'stroke="{tartan}" stroke-width=".45" opacity=".65"/>'
        if front else ""
    )
    thigh_svg = (
        f'<path d="M{rig.fmt(cx-3.1)},-35.6h6.2l-.3,17.4h-5.6Z" fill="{suit}" stroke="{out}" stroke-width=".65"/>'
        + plaid_t + knee_g
    )
    return rig.joint(uid, f"hip{side}", delay, (cx, -35.0), thigh_svg)


def _draw_back_arm(c: dict[str, str], uid: str, delay: Any) -> str:
    csh = c["doc14_coat_sh"]
    skin_sh = c["doc14_skin_sh"]
    out = c["doc14_outline"]
    fore = (
        f'<path d="M1.2,-43.8L4.8,-43.4L4.2,-33.4L0.8,-33.8Z" '
        f'fill="{csh}" stroke="{out}" stroke-width="0.6" stroke-linejoin="round"/>'
        f'<circle cx="2.2" cy="-32.8" r="1.9" fill="{skin_sh}" stroke="{out}" stroke-width="0.5"/>'
    )
    el_g = rig.joint(uid, "elB", delay, (3.0, -43.2), fore)
    upper = (
        f'<path d="M1,-54.8L5.4,-54L5,-43L1.2,-43.4Z" '
        f'fill="{csh}" stroke="{out}" stroke-width="0.6" stroke-linejoin="round"/>'
        + el_g
    )
    return rig.joint(uid, "shB", delay, (3.2, -53.8), upper)


def _draw_front_arm(c: dict[str, str], uid: str, delay: Any) -> str:
    ct = c["doc14_coat"]
    chi = c["doc14_coat_hi"]
    skin = c["doc14_skin"]
    out = c["doc14_outline"]
    fore = (
        f'<path d="M-3.2,-43.8L0.6,-43.2L-0.8,-33.4L-4.2,-34Z" '
        f'fill="{ct}" stroke="{out}" stroke-width="0.65" stroke-linejoin="round"/>'
        f'<line x1="-2.8" y1="-42.6" x2="-3.6" y2="-34.8" stroke="{chi}" stroke-width="0.65"/>'
        f'<circle cx="-2.4" cy="-32.8" r="2" fill="{skin}" stroke="{out}" stroke-width="0.55"/>'
    )
    el_g = rig.joint(uid, "elF", delay, (-1.4, -43.2), fore)
    upper = (
        f'<path d="M-4,-54.8L0.8,-54L0.6,-42.8L-3.4,-43Z" '
        f'fill="{ct}" stroke="{out}" stroke-width="0.65" stroke-linejoin="round"/>'
        f'<line x1="-3.2" y1="-53.2" x2="-2.8" y2="-44.2" stroke="{chi}" stroke-width="0.7"/>'
        + el_g
    )
    return rig.joint(uid, "shF", delay, (-1.6, -53.8), upper)


def _draw_shield(c: dict[str, str], uid: str, delay: Any) -> str:
    shd = c["doc14_shield"]
    hi = c["doc14_shield_hi"]
    # Translucent glowing cyan hard-light energy arc right in front of extended palm (-22, -51)
    inner = (
        f'<path d="M-24,-67q-12,19,0,38l3-3q-10-16,0-32Z" fill="{shd}" fill-opacity=".3" stroke="{shd}" stroke-width="1.1"/>'
        f'<path d="M-24,-67q-12,19,0,38" fill="none" stroke="{hi}" stroke-width="1.35" stroke-linecap="round"/>'
        f'<path d="M-24,-55l-3-2v-4l3-2l3,2v4ZM-27,-49l-3-2v-4l3-2l3,2v4ZM-24,-43l-3-2v-4l3-2l3,2v4Z" '
        f'fill="{shd}" fill-opacity=".24" stroke="{hi}" stroke-width=".65"/>'
        f'<path d="M-27,-62q-10,14,0,28" fill="none" stroke="{shd}" stroke-width=".7" opacity=".75"/>'
        f'<circle cx="-22" cy="-50.5" r="2.5" fill="{hi}" opacity=".6"/>'
    )
    return rig.joint(uid, "shield", delay, (-22.0, -49.0), inner)


def _draw_head(c: dict[str, str], uid: str, delay: Any) -> str:
    skin = c["doc14_skin"]
    skin_sh = c["doc14_skin_sh"]
    hair = c["doc14_hair"]
    hhi = c["doc14_hair_hi"]
    hsh = c["doc14_hair_sh"]
    out = c["doc14_outline"]

    inner = (
        f'<rect x="-2.1" y="-57.6" width="4.2" height="4.2" fill="{skin_sh}" stroke="{out}" stroke-width="0.5"/>'
        f'<path d="M-4.6,-64.6Q-5,-57.2 -0.2,-56.4Q4.6,-56.6 4.8,-64Z" '
        f'fill="{skin}" stroke="{out}" stroke-width="0.65"/>'
        # Spiky Tennant brown hair (top spikes reach ~-72)
        f'<path d="M-5.2,-63.6L-6.4,-66.2L-4.2,-66.6L-4.4,-70.4L-1.8,-68.2'
        f'L-0.6,-72L1.6,-68.4L3.8,-70.2L4.2,-66.4L6.4,-65.6L5.4,-60.4'
        f'L3.4,-60.8Q3.6,-63.8 1.2,-64.6Q-2.2,-64.4 -5.2,-63.6Z" '
        f'fill="{hair}" stroke="{out}" stroke-width="0.6" stroke-linejoin="round"/>'
        f'<path d="M-3.6,-68.8L-2.2,-66.4M-0.4,-70.6L0.6,-67.6M2.8,-68.6L2.4,-66" '
        f'stroke="{hhi}" stroke-width="0.85" stroke-linecap="round"/>'
        f'<path d="M2.6,-64.6L4.6,-62.2" stroke="{hsh}" stroke-width="0.7"/>'
        # Alert eye, nose & surprised "o" mouth
        f'<circle cx="-2.6" cy="-61.4" r="0.85" fill="{out}"/>'
        f'<path d="M-3.9,-62.8Q-2.6,-63.5 -1.4,-62.6" fill="none" stroke="{hsh}" stroke-width="0.55" stroke-linecap="round"/>'
        f'<path d="M-4.7,-60.4Q-5.4,-59.6 -4.4,-59.1" fill="{skin}" stroke="{skin_sh}" stroke-width="0.45"/>'
        f'<ellipse cx="-2.8" cy="-58.0" rx="1.0" ry="0.65" fill="{out}" opacity="0.8"/>'
    )
    return rig.joint(uid, "head", delay, (0.0, -56.4), inner)


def _draw_torso(c: dict[str, str], uid: str, delay: Any, head_g: str) -> str:
    ct = c["doc14_coat"]
    chi = c["doc14_coat_hi"]
    csh = c["doc14_coat_sh"]
    suit = c["doc14_suit"]
    tartan = c["doc14_tartan"]
    tr_r = c["doc14_tartan_r"]
    shirt = c["doc14_shirt"]
    tie = c["doc14_tie"]
    out = c["doc14_outline"]

    inner = (
        # Cool blue-grey flared coat (clearly distinct from 10th's brown trench!)
        f'<path d="M-5.8,-55Q-0.2,-56.4 5.6,-54.6L8.2,-24.6L4,-24L-5.6,-26.8Z" '
        f'fill="{ct}" stroke="{out}" stroke-width="0.7" stroke-linejoin="round"/>'
        f'<path d="M2,-55L5.6,-54.6L8.2,-24.6L4,-24L2.2,-35.6Z" fill="{csh}" opacity="0.5"/>'
        # Open front showing navy tartan suit/waistcoat
        f'<path d="M-4,-54.8L1.6,-54.6L1,-33.8L-4.4,-34Z" '
        f'fill="{suit}" stroke="{out}" stroke-width="0.5"/>'
        f'<path d="M-4,-49h5.3M-4.2,-44h5.3M-4.3,-39h5.3M-2.2,-54v19M0.1,-54v19" '
        f'stroke="{tartan}" stroke-width="0.45" opacity="0.75"/>'
        f'<line x1="-1.1" y1="-53" x2="-1.1" y2="-35" stroke="{tr_r}" stroke-width="0.35" opacity="0.55"/>'
        # Pale blue shirt V + narrow navy tie
        f'<path d="M-2.8,-54.8L0.2,-54.8L-1.3,-46.8Z" fill="{shirt}"/>'
        f'<path d="M-1.7,-54.2h0.9l0.2,6.4l-0.65,1.4l-0.65,-1.4Z" fill="{tie}"/>'
        # Coat lapel + front rim highlight
        f'<path d="M-4.4,-54.6L-5.4,-45.2L-4.2,-34" fill="none" stroke="{chi}" stroke-width="0.85"/>'
        f'<line x1="-5.2" y1="-53.4" x2="-5" y2="-28.6" stroke="{chi}" stroke-width="0.8"/>'
        + head_g
    )
    return rig.joint(uid, "torso", delay, (0.0, -35.4), inner)


def draw(c: dict[str, str], uid: str, delay: Any = 0, **kwargs: Any) -> tuple[str, str]:
    """Render the Fourteenth Doctor with double-take and glowing cyan hard-light shield."""
    safe_uid = rig.slug(uid)
    walk_intervals = kwargs.get("walk_intervals")
    if walk_intervals is None:
        walk_intervals = [(2.1, 4.3), (10.1, 12.2)]
    action_seq = kwargs.get("action_seq")
    timeline = list(action_seq) if action_seq else list(ACTION_SEQ)
    total_s = float(kwargs.get("total_s") or rig.CYCLE)
    phase = float(kwargs.get("phase") or 0.0)
    step = float(kwargs.get("step") or 0.4)

    leg_b = _draw_leg(c, safe_uid, delay, "B", 1.8)
    arm_b = _draw_back_arm(c, safe_uid, delay)
    head_g = _draw_head(c, safe_uid, delay)
    torso_g = _draw_torso(c, safe_uid, delay, head_g)
    leg_f = _draw_leg(c, safe_uid, delay, "F", -1.4)
    arm_f = _draw_front_arm(c, safe_uid, delay)
    shield_g = _draw_shield(c, safe_uid, delay)

    body_svg = rig.joint(
        safe_uid, "body", delay, (0.0, 0.0),
        leg_b + arm_b + leg_f + torso_g + arm_f + shield_g,
    )
    svg = f'<g class="sp-{safe_uid}">{rig.shadow(rx=12.0, ry=2.3, opacity=0.22)}{body_svg}</g>'

    css = rig.actor_css(
        safe_uid,
        walk_intervals,
        timeline,
        POSES,
        total_s,
        step=step,
        preset=GAIT,
        delay=delay,
        phase=phase,
    )
    return svg, css

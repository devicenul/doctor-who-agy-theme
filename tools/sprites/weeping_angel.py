"""Weeping Angel statue sprite module for the Doctor Who theme.

Local coordinates: origin (0, 0) = feet/hem bottom-centre, facing -x, ~72 units tall.
Stone-textured winged classical statue with two distinct poses swapped
instantaneously on every quantum-locked teleport jump using steps(1,end):
  - "weep": head bowed slightly, both hands raised covering face, wings folded.
  - "attack": head up with glaring eyes and bared fangs, arms lunging forward
    with outstretched clawed hands, feathered stone wings flared wide.
"""

from __future__ import annotations

from typing import Any

try:
    from .. import rig
except ImportError:  # pragma: no cover - direct import fallback
    import rig  # type: ignore[no-redef]

HEIGHT = 72.0

COLORS: dict[str, dict[str, str]] = {
    "dark": {
        "weeping_angel_stone": "#9ba6b5",
        "weeping_angel_hi": "#d6e0ec",
        "weeping_angel_sh": "#5f6a78",
        "weeping_angel_deep": "#39414d",
        "weeping_angel_wing": "#7e8999",
        "weeping_angel_crack": "#1c222e",
        "weeping_angel_fang": "#f2f5fa",
        "weeping_angel_outline": "#222936",
    },
    "light": {
        "weeping_angel_stone": "#727c8a",
        "weeping_angel_hi": "#acb6c4",
        "weeping_angel_sh": "#49525e",
        "weeping_angel_deep": "#2d343e",
        "weeping_angel_wing": "#5c6573",
        "weeping_angel_crack": "#191f28",
        "weeping_angel_fang": "#f4f6fa",
        "weeping_angel_outline": "#232a34",
    },
}

POSES: dict[str, dict[str, dict[str, float]]] = {
    "weep": {
        "weep": {"o": 1.0},
        "attack": {"o": 0.0},
    },
    "attack": {
        "weep": {"o": 0.0},
        "attack": {"o": 1.0},
    },
}

# Default irregular jump/swap timeline (8 swaps ending in "attack")
ACTION_SEQ: list[tuple[float, str]] = [
    (0.0, "weep"),
    (2.6, "attack"),
    (4.4, "weep"),
    (6.7, "attack"),
    (8.0, "weep"),
    (9.9, "attack"),
    (11.1, "weep"),
    (12.2, "attack"),
]

_POSE_ALIASES = {
    "weep": "weep",
    "weeping": "weep",
    "attack": "attack",
    "attacking": "attack",
}


def _draw_skirt_base(c: dict[str, str]) -> str:
    """Shared classical draped stone robe anchored solidly on y=0."""
    st = c["weeping_angel_stone"]
    hi = c["weeping_angel_hi"]
    sh = c["weeping_angel_sh"]
    dp = c["weeping_angel_deep"]
    cr = c["weeping_angel_crack"]
    out = c["weeping_angel_outline"]

    return (
        # Flowing classical marble skirt (-42 down to y=0)
        f'<path d="M-6.4,-42.5L6.8,-42.5Q9.8,-22.0 13.8,-2.0Q14.0,0 11.4,0'
        f'L-11.8,0Q-14.0,0 -13.2,-2.2Q-9.4,-22.4 -6.4,-42.5Z" '
        f'fill="{st}" stroke="{out}" stroke-width="0.85" stroke-linejoin="round"/>'
        # Back-side shadowed plane
        f'<path d="M2.2,-42.5L6.8,-42.5Q9.8,-22.0 13.6,-1.6Q13.8,0 11.2,0L3.8,0Q4.2,-21.4 2.2,-42.5Z" '
        f'fill="{sh}" opacity="0.72"/>'
        # Sculpted vertical drapery flutes (deep grooves + crisp ridge highlights)
        f'<path d="M-3.6,-40.0Q-5.4,-21.0 -8.2,-1.2M-0.4,-40.0Q-1.2,-20.0 -2.4,-1.0'
        f'M3.2,-39.5Q5.2,-20.0 7.6,-1.0" '
        f'fill="none" stroke="{dp}" stroke-width="1.05" stroke-linecap="round" opacity="0.72"/>'
        f'<path d="M-5.2,-38.8Q-7.4,-21.4 -10.8,-2.0M-2.2,-38.2Q-3.6,-20.4 -5.4,-1.8'
        f'M1.0,-38.0Q0.8,-20.2 1.2,-1.8" '
        f'fill="none" stroke="{hi}" stroke-width="0.95" stroke-linecap="round" opacity="0.8"/>'
        # Tiny bare carved stone toes peeking at front hem edge on y=0
        f'<ellipse cx="-7.6" cy="-0.8" rx="2.0" ry="0.85" fill="{hi}" stroke="{out}" stroke-width="0.45"/>'
        # Subtle classical marble waist tie / girdle
        f'<path d="M-6.8,-41.8Q0.2,-39.8 7.2,-41.8" fill="none" stroke="{dp}" stroke-width="1.2"/>'
        f'<path d="M-6.4,-42.6Q0.2,-40.8 6.8,-42.6" fill="none" stroke="{hi}" stroke-width="0.75"/>'
        # Weathered stone cracks
        f'<path d="M-7.2,-18.5L-5.4,-15.8L-6.6,-13.4M4.8,-29.2L6.2,-26.4" '
        f'fill="none" stroke="{cr}" stroke-width="0.55" opacity="0.55"/>'
    )


def _draw_weeping_pose(c: dict[str, str]) -> str:
    """Bowed head, hands covering face, stone wings folded gently downward."""
    st = c["weeping_angel_stone"]
    hi = c["weeping_angel_hi"]
    sh = c["weeping_angel_sh"]
    dp = c["weeping_angel_deep"]
    wg = c["weeping_angel_wing"]
    out = c["weeping_angel_outline"]

    return (
        # Rear folded stone wing (furled softly down back)
        f'<path d="M3.8,-54.8Q14.2,-55.8 18.6,-43.4Q21.2,-31.2 15.6,-17.8'
        f'Q12.0,-22.4 9.8,-29.4L4.8,-42.0Z" '
        f'fill="{sh}" stroke="{out}" stroke-width="0.8" stroke-linejoin="round"/>'
        # Near folded stone wing with layered carved feathers
        f'<path d="M2.2,-54.2Q11.4,-55.4 15.6,-45.2Q18.0,-34.8 12.8,-21.4'
        f'Q10.4,-23.6 9.8,-27.4Q7.8,-29.2 6.8,-33.4L2.6,-43.8Z" '
        f'fill="{wg}" stroke="{out}" stroke-width="0.85" stroke-linejoin="round"/>'
        f'<path d="M4.8,-52.2Q10.8,-50.6 13.8,-43.2M5.4,-48.0Q11.4,-44.4 13.8,-35.6'
        f'M6.2,-42.6Q10.8,-38.0 12.2,-28.2" '
        f'fill="none" stroke="{hi}" stroke-width="0.85" stroke-linecap="round" opacity="0.82"/>'
        f'<path d="M4.2,-49.8Q11.2,-47.0 14.4,-39.2M5.2,-44.8Q10.6,-40.8 13.0,-31.8" '
        f'fill="none" stroke="{dp}" stroke-width="0.7" opacity="0.75"/>'
        # Upright sculpted classical torso / chiton bodice (softly tapered shoulders)
        f'<path d="M-6.4,-42.2Q-8.2,-48.4 -6.6,-53.8Q-0.4,-56.6 6.2,-53.6Q7.8,-48.2 6.6,-42.2Z" '
        f'fill="{st}" stroke="{out}" stroke-width="0.8" stroke-linejoin="round"/>'
        f'<path d="M1.4,-54.6L6.2,-53.6Q7.6,-48.2 6.6,-42.2L2.0,-42.2Z" fill="{sh}" opacity="0.65"/>'
        f'<path d="M-5.4,-52.2L2.2,-43.4M-2.2,-54.2L4.8,-45.2" '
        f'fill="none" stroke="{dp}" stroke-width="0.75" opacity="0.6"/>'
        # Bowed classical head tucked downward into hands
        f'<path d="M-6.8,-60.8Q-6.2,-68.2 0.8,-68.0Q6.6,-67.2 6.8,-60.6'
        f'Q6.2,-55.8 0.8,-55.2Q-6.0,-55.4 -6.8,-60.8Z" '
        f'fill="{st}" stroke="{out}" stroke-width="0.8"/>'
        # Sculpted classical wavy hair & low stone bun at nape
        f'<path d="M-6.4,-62.2Q-3.2,-69.6 4.4,-67.4Q8.2,-65.4 8.6,-60.2'
        f'Q6.2,-58.6 3.6,-60.0Q1.4,-61.8 -1.2,-61.2Q-3.8,-63.6 -6.4,-62.2Z" '
        f'fill="{sh}" stroke="{out}" stroke-width="0.65"/>'
        f'<circle cx="7.4" cy="-59.8" r="2.6" fill="{wg}" stroke="{out}" stroke-width="0.65"/>'
        f'<path d="M-3.8,-66.6Q0.4,-68.0 4.0,-66.2" fill="none" stroke="{hi}" stroke-width="0.9" stroke-linecap="round"/>'
        # Rear raised arm cupping far side of face
        f'<path d="M-3.4,-53.4L-9.2,-48.8Q-11.0,-47.8 -10.8,-50.6L-8.8,-61.4L-5.4,-61.0L-6.8,-52.0Z" '
        f'fill="{sh}" stroke="{out}" stroke-width="0.7" stroke-linejoin="round"/>'
        # Near raised arm with elbow bent tightly, hand raised clearly across eyes/face!
        f'<path d="M-2.2,-54.0Q-5.4,-48.4 -8.8,-49.2Q-11.6,-50.2 -10.0,-53.6'
        f'L-7.2,-62.4L-3.6,-61.2L-5.8,-53.2L-1.4,-50.6Z" '
        f'fill="{st}" stroke="{out}" stroke-width="0.8" stroke-linejoin="round"/>'
        f'<path d="M-9.2,-53.2L-6.8,-60.8" stroke="{hi}" stroke-width="0.9" stroke-linecap="round"/>'
        # Cupped marble hand pressed directly across front of face/eyes
        f'<path d="M-7.8,-62.0Q-5.2,-64.4 -1.4,-62.8L-2.0,-58.6Q-5.6,-57.6 -7.8,-62.0Z" '
        f'fill="{hi}" stroke="{out}" stroke-width="0.65" stroke-linejoin="round"/>'
        f'<path d="M-6.4,-62.2L-2.8,-61.6M-6.2,-60.8L-2.8,-60.2M-5.8,-59.6L-3.0,-59.2" '
        f'stroke="{dp}" stroke-width="0.5"/>'
    )


def _draw_attack_pose(c: dict[str, str]) -> str:
    """Snarling head up with bared fangs, lunging clawed arms, flared wings."""
    st = c["weeping_angel_stone"]
    hi = c["weeping_angel_hi"]
    sh = c["weeping_angel_sh"]
    dp = c["weeping_angel_deep"]
    wg = c["weeping_angel_wing"]
    cr = c["weeping_angel_crack"]
    fang = c["weeping_angel_fang"]
    out = c["weeping_angel_outline"]

    return (
        # Rear widely flared stone wing sweeping high & back
        f'<path d="M2.2,-52.0Q10.8,-70.4 26.8,-71.6Q23.4,-62.8 18.8,-56.4'
        f'Q22.4,-55.8 25.0,-52.2Q19.8,-46.8 13.8,-44.4L3.8,-43.4Z" '
        f'fill="{sh}" stroke="{out}" stroke-width="0.8" stroke-linejoin="round"/>'
        # Near HUGE flared feathered stone wing spanning high (y=-72) and wide (+x)
        f'<path d="M0.6,-51.2Q8.2,-67.8 23.4,-69.8Q19.6,-62.2 15.2,-57.2'
        f'Q20.4,-55.6 24.4,-51.6Q18.8,-47.8 13.8,-46.4'
        f'Q17.6,-44.0 19.6,-40.6Q12.2,-39.0 3.0,-42.2Z" '
        f'fill="{wg}" stroke="{out}" stroke-width="0.85" stroke-linejoin="round"/>'
        # Individual carved stone wing feather lines & bright leading edge
        f'<path d="M2.0,-52.8Q9.8,-66.2 21.8,-68.8" '
        f'fill="none" stroke="{hi}" stroke-width="1.25" stroke-linecap="round"/>'
        f'<path d="M4.6,-54.8Q12.6,-61.6 18.8,-62.8M4.8,-51.6Q13.2,-54.8 21.8,-51.8'
        f'M5.2,-48.2Q12.4,-48.2 17.8,-42.8" '
        f'fill="none" stroke="{hi}" stroke-width="0.8" stroke-linecap="round" opacity="0.82"/>'
        f'<path d="M3.8,-52.6Q11.4,-58.4 16.4,-57.6M4.4,-49.6Q12.2,-51.4 15.6,-46.6'
        f'M4.8,-46.2Q10.8,-44.8 14.0,-41.2" '
        f'fill="none" stroke="{dp}" stroke-width="0.7" opacity="0.78"/>'
        # Rear lunging arm outstretched toward -x with splayed stone claws
        f'<path d="M-3.6,-51.6L-15.2,-53.4L-24.2,-54.8L-24.2,-51.4L-14.6,-49.6L-3.2,-47.6Z" '
        f'fill="{sh}" stroke="{out}" stroke-width="0.75" stroke-linejoin="round"/>'
        f'<path d="M-23.6,-54.8L-28.4,-57.0L-24.4,-53.4L-29.2,-53.6L-24.4,-52.2L-27.8,-49.6L-23.2,-51.4Z" '
        f'fill="{sh}" stroke="{out}" stroke-width="0.6" stroke-linejoin="round"/>'
        # Forward-lunging sculpted torso
        f'<path d="M-6.4,-42.0L-9.8,-53.4Q-3.4,-57.2 4.6,-53.6L6.6,-42.0Z" '
        f'fill="{st}" stroke="{out}" stroke-width="0.85" stroke-linejoin="round"/>'
        f'<path d="M-0.2,-54.8L4.6,-53.6L6.6,-42.0L1.4,-42.0Z" fill="{sh}" opacity="0.65"/>'
        f'<path d="M-8.6,-52.4L-2.6,-43.4M-5.2,-54.6L1.8,-44.4" '
        f'fill="none" stroke="{dp}" stroke-width="0.75" opacity="0.65"/>'
        # Head snapped upright & thrust forward toward -x
        f'<path d="M-11.2,-61.8Q-10.2,-68.8 -3.4,-68.8Q2.6,-68.2 3.2,-61.6'
        f'Q2.6,-56.4 -3.2,-55.4Q-9.2,-55.8 -11.2,-61.8Z" '
        f'fill="{st}" stroke="{out}" stroke-width="0.85"/>'
        # Windswept wilder classical stone hair curling backward
        f'<path d="M-9.8,-63.4Q-6.6,-69.8 1.6,-68.0Q6.8,-66.0 7.6,-60.8'
        f'Q4.4,-59.8 1.8,-61.4Q-1.2,-63.6 -4.0,-62.6Q-7.0,-65.0 -9.8,-63.4Z" '
        f'fill="{sh}" stroke="{out}" stroke-width="0.65"/>'
        f'<path d="M-7.2,-67.6Q-2.8,-69.0 1.4,-67.4" fill="none" stroke="{hi}" stroke-width="0.9" stroke-linecap="round"/>'
        # Hollow dark fierce eye socket with cold glint
        f'<path d="M-10.4,-63.2L-6.8,-62.2L-7.4,-60.4L-10.2,-61.4Z" fill="{cr}"/>'
        f'<circle cx="-8.8" cy="-61.8" r="0.55" fill="{fang}" opacity="0.9"/>'
        # Wide open snarling roaring mouth with jagged bared stone fangs!
        f'<path d="M-10.8,-59.4Q-8.2,-59.8 -5.8,-58.4Q-5.8,-56.4 -7.0,-55.4Q-9.2,-55.2 -10.8,-56.4Z" '
        f'fill="{cr}" stroke="{out}" stroke-width="0.55" stroke-linejoin="round"/>'
        f'<path d="M-10.4,-59.1L-9.5,-57.5L-8.6,-59.0L-7.6,-57.2L-6.5,-58.5" '
        f'fill="{fang}"/>'
        f'<path d="M-10.2,-56.5L-9.3,-57.6L-8.1,-56.0L-7.1,-57.3" '
        f'fill="{fang}"/>'
        # Near lunging arm sweeping powerfully forward with huge clawed outstretched hand
        f'<path d="M-4.6,-52.0L-15.4,-49.4L-25.2,-47.8L-24.8,-44.0L-14.2,-45.2L-3.8,-47.2Z" '
        f'fill="{st}" stroke="{out}" stroke-width="0.8" stroke-linejoin="round"/>'
        f'<path d="M-6.0,-51.0L-24.0,-47.2" stroke="{hi}" stroke-width="1.0" stroke-linecap="round"/>'
        # Draped sleeve fold hanging slightly beneath forearm
        f'<path d="M-9.2,-46.4L-13.6,-43.4L-16.4,-45.4Z" fill="{wg}" stroke="{out}" stroke-width="0.5"/>'
        # Giant splayed clawed stone hand lunging at viewer/TARDIS
        f'<path d="M-24.4,-47.8L-29.8,-50.6L-25.6,-46.4L-31.0,-46.4L-25.4,-45.0'
        f'L-30.0,-42.2L-24.6,-44.2L-26.6,-40.6L-23.2,-44.0Z" '
        f'fill="{hi}" stroke="{out}" stroke-width="0.65" stroke-linejoin="round"/>'
    )


def draw(c: dict[str, str], uid: str, delay: Any = 0, **kwargs: Any) -> tuple[str, str]:
    """Render a Weeping Angel statue with instant step-end pose swapping."""
    safe_uid = rig.slug(uid)
    total_s = float(kwargs.get("total_s") or rig.CYCLE)
    raw_seq = kwargs.get("action_seq")
    timeline: list[tuple[float, str]] = []
    if raw_seq:
        for t, pname in raw_seq:
            key = _POSE_ALIASES.get(str(pname).lower(), "weep")
            timeline.append((float(t), key))
    else:
        timeline = list(ACTION_SEQ)

    base_svg = _draw_skirt_base(c)
    weep_g = rig.joint(
        safe_uid,
        "weep",
        delay,
        (0.0, -42.0),
        _draw_weeping_pose(c),
    )
    attack_g = rig.joint(
        safe_uid,
        "attack",
        delay,
        (0.0, -42.0),
        _draw_attack_pose(c),
    )

    svg = (
        f'<g class="sp-{safe_uid}">'
        f'{rig.shadow(rx=16.5, ry=2.6, opacity=0.25)}'
        f"{base_svg}{weep_g}{attack_g}"
        f"</g>"
    )

    css = rig.pose_css(
        safe_uid,
        timeline,
        POSES,
        total_s,
        delay=delay,
        timing="steps(1,end)",
    )
    return svg, css

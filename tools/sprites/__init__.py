"""Dynamic sprite loader and contract helpers for tools/generate.py.

Every sprite module under tools/sprites/<name>.py must export:
  COLORS: dict[str, dict[str, str]]  -- {"dark": {...}, "light": {...}}, keys prefixed with module name
  HEIGHT: float                      -- nominal height in local sprite units
  draw(c, uid, delay=0, **kwargs) -> tuple[str, str]
      Returns (svg_markup, css_rules) in local units, origin (0, 0) = feet/base bottom-centre, facing -x.
      Must accept **kwargs gracefully (mode, mirrored, total_s, walk_intervals, action_seq, variant, phase).

Optional exports:
  GAIT: str
  POSES: dict
  ACTION_SEQ: list[tuple[float, str]]
  VARIANTS: tuple[str, ...]
"""

from __future__ import annotations

import importlib
from types import ModuleType, SimpleNamespace
from typing import Any

from . import __name__ as _PKG_NAME

PHASE1_SPRITES = (
    "tardis",
    "k9",
    "sarah_jane",
    "dalek",
    "cyberman",
    "sontaran",
    "silurian",
    "weeping_angel",
)

PHASE2_SPRITES = (
    "doc02",
    "doc03",
    "bessie",
    "doc05",
    "doc07",
    "doc11",
    "doc12",
    "master",
)

PHASE3_CORE_SPRITES = (
    "doc01",
    "doc04",
    "doc06",
    "doc08",
    "doc_war",
    "doc09",
    "doc10",
    "doc13",
    "doc14",
    "doc15",
    "doc_fugitive",
    "davros",
    "missy",
    "vashta",
    "adipose",
    "ice_warrior",
    "ood",
)

PHASE3_STRETCH_SPRITES = (
    "silence",
    "zygon",
)

ALL_SPRITES = PHASE1_SPRITES + PHASE2_SPRITES + PHASE3_CORE_SPRITES + PHASE3_STRETCH_SPRITES


def _make_stub(name: str) -> SimpleNamespace:
    height = 110.0 if name == "tardis" else (30.0 if name == "k9" else 70.0)
    width = 48.0 if name == "tardis" else (42.0 if name == "k9" else 24.0)
    fill_dark = "#2f64c4" if name == "tardis" else "#8dbaff"
    fill_light = "#123f8f" if name == "tardis" else "#3a5a99"
    colors = {
        "dark": {f"{name}_stub": fill_dark},
        "light": {f"{name}_stub": fill_light},
    }

    def draw(c: dict[str, str], uid: str, delay: Any = 0, **kwargs: Any) -> tuple[str, str]:
        fill = c.get(f"{name}_stub", fill_dark)
        svg = (
            f'<g data-stub="{name}">'
            f'<rect x="{-width/2:.1f}" y="{-height:.1f}" width="{width:.1f}" height="{height:.1f}" '
            f'rx="4" fill="{fill}" opacity="0.85"/>'
            f"</g>"
        )
        return svg, ""

    return SimpleNamespace(
        NAME=name,
        IS_STUB=True,
        COLORS=colors,
        HEIGHT=height,
        draw=draw,
    )


def load_sprite(name: str) -> ModuleType | SimpleNamespace:
    """Import tools.sprites.<name>, falling back to a clean placeholder stub if not yet written."""
    try:
        mod = importlib.import_module(f"{_PKG_NAME}.{name}")
        return mod
    except ModuleNotFoundError as exc:
        # Only stub if the sprite module itself is missing, not an inner broken import
        if exc.name in (f"{_PKG_NAME}.{name}", name):
            return _make_stub(name)
        raise


def load_all(names: tuple[str, ...] = ALL_SPRITES) -> dict[str, ModuleType | SimpleNamespace]:
    """Load all named sprites (with stub fallback for missing modules)."""
    return {name: load_sprite(name) for name in names}


def collect_colors(mode: str, sprites: dict[str, Any]) -> dict[str, str]:
    """Merge COLORS[mode] across all loaded sprite modules."""
    merged: dict[str, str] = {}
    for mod in sprites.values():
        palette = getattr(mod, "COLORS", {}).get(mode, {})
        merged.update(palette)
    return merged

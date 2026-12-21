"""Jointed SVG character rig and CSS keyframe compiler for the Doctor Who theme.

Coordinate system for all sprites:
- Local units, origin (0, 0) = feet/base bottom-centre.
- Character stands upwards into negative y (e.g. 70-unit human top at y=-70).
- Default facing direction is -x (left).
  - Positive SVG rotate(+deg) rotates CLOCKWISE:
    - Downward limb (thigh/shin/arm): +deg swings FORWARD (-x), -deg swings BACKWARD (+x).
    - Upward torso/head: -deg leans FORWARD (-x), +deg leans BACKWARD (+x).
  - Anatomical constraints (facing -x):
    - Knees (kneeF, kneeB) flex ONLY backwards: ALWAYS <= 0 deg.
    - Elbows (elF, elB) flex ONLY forwards: ALWAYS >= 0 deg.
- Rendered at SPRITE = 0.55 scale by the scene composer.
"""

from __future__ import annotations

import math
import re
from xml.sax.saxutils import escape as _xml_escape

# Scene constants shared with tools/generate.py
SPRITE = 0.55
BASELINE = 170
INSET = 46
ENTRY = 30
GAP = 105
CYCLE = 17.0

# Standard anatomical joint part names (arbitrary prop parts also supported)
STANDARD_PARTS = (
    "body",
    "torso",
    "head",
    "hipF",
    "kneeF",
    "ankleF",
    "hipB",
    "kneeB",
    "ankleB",
    "shF",
    "elF",
    "shB",
    "elB",
)

# Gait presets for rig.gait_css().
# All knee angles are magnitudes applied as NEGATIVE (backwards flexion only).
# All elbow angles are POSITIVE (forwards flexion only).
# World foot angles (world_heel, world_toe, world_swing) define the foot's pitch
# relative to the ground (+ = toe up / heel strike, 0 = flat, - = heel up / toe-off),
# so ankle angles automatically compensate for hip + knee.
GAIT_PRESETS: dict[str, dict[str, float]] = {
    "natural": {
        "hip_f": 22.0,
        "hip_b": 20.0,
        "hip_pass": 4.0,
        "knee_contact": 4.0,
        "knee_stance": 2.0,
        "knee_push": 14.0,
        "knee_swing": 38.0,
        "world_heel": 10.0,
        "world_toe": -18.0,
        "world_swing": -10.0,
        "arm_f": 18.0,
        "arm_b": 16.0,
        "el_back": 8.0,
        "el_mid": 18.0,
        "el_fwd": 32.0,
        "bob": 1.3,
        "torso_lean": -2.0,
        "torso_sway": 1.4,
        "head_bob": 1.2,
    },
    "stiff": {
        "hip_f": 18.0,
        "hip_b": 16.0,
        "hip_pass": 3.0,
        "knee_contact": 2.0,
        "knee_stance": 1.0,
        "knee_push": 8.0,
        "knee_swing": 24.0,
        "world_heel": 6.0,
        "world_toe": -12.0,
        "world_swing": -8.0,
        "arm_f": 14.0,
        "arm_b": 14.0,
        "el_back": 4.0,
        "el_mid": 8.0,
        "el_fwd": 14.0,
        "bob": 1.0,
        "torso_lean": 0.0,
        "torso_sway": 0.5,
        "head_bob": 0.4,
    },
    "stomp": {
        "hip_f": 16.0,
        "hip_b": 14.0,
        "hip_pass": 5.0,
        "knee_contact": 6.0,
        "knee_stance": 4.0,
        "knee_push": 12.0,
        "knee_swing": 34.0,
        "world_heel": 6.0,
        "world_toe": -10.0,
        "world_swing": -6.0,
        "arm_f": 15.0,
        "arm_b": 13.0,
        "el_back": 14.0,
        "el_mid": 22.0,
        "el_fwd": 34.0,
        "bob": 0.8,
        "torso_lean": -3.5,
        "torso_sway": 2.0,
        "head_bob": 1.0,
    },
    "predatory": {
        "hip_f": 25.0,
        "hip_b": 22.0,
        "hip_pass": 6.0,
        "knee_contact": 10.0,
        "knee_stance": 7.0,
        "knee_push": 18.0,
        "knee_swing": 44.0,
        "world_heel": 6.0,
        "world_toe": -18.0,
        "world_swing": -10.0,
        "arm_f": 16.0,
        "arm_b": 12.0,
        "el_back": 24.0,
        "el_mid": 34.0,
        "el_fwd": 46.0,
        "bob": 1.6,
        "torso_lean": -7.0,
        "torso_sway": 2.0,
        "head_bob": 2.8,
    },
}

_SLUG_RE = re.compile(r"[^a-z0-9_-]+")


def slug(text: str) -> str:
    """Convert any identifier to strictly lowercase [a-z0-9_-]."""
    out = _SLUG_RE.sub("-", str(text).lower()).strip("-")
    if not out or out[0].isdigit():
        out = f"s{out}"
    return out


def fmt(val: float, decimals: int = 1) -> str:
    """Format a number compactly without trailing .0 or -0."""
    rounded = round(float(val), decimals)
    if rounded == 0:
        return "0"
    if decimals == 0 or rounded == int(rounded):
        return str(int(rounded))
    s = f"{rounded:.{decimals}f}".rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s


def px(val: float, decimals: int = 1) -> str:
    """Format a CSS px length (omitting unit for 0)."""
    s = fmt(val, decimals)
    return "0" if s == "0" else f"{s}px"


def pct(val: float) -> str:
    """Format a CSS keyframe percentage with up to 2 decimals."""
    return f"{fmt(val, 2)}%"


def css_delay(delay: float | int | str | None) -> str:
    """Convert a delay value into a CSS animation-delay expression.

    - None / 0 / 0.0 -> 'var(--d,0s)' (inherits visit delay --d, defaults to 0s)
    - str            -> returned as-is (e.g. 'var(--d)' or 'calc(var(--d) + 0.4s)')
    - float / int    -> 'calc(var(--d,0s) + Ns)' (relative offset on top of --d)
    """
    if delay is None:
        return "var(--d,0s)"
    if isinstance(delay, str):
        return delay.strip() or "var(--d,0s)"
    d = float(delay)
    if abs(d) < 1e-6:
        return "var(--d,0s)"
    if d > 0:
        return f"calc(var(--d,0s) + {fmt(d, 3)}s)"
    return f"calc(var(--d,0s) - {fmt(-d, 3)}s)"


def joint_class(uid: str, part: str) -> str:
    """Canonical lowercase CSS class name for a sprite's joint."""
    return f"j-{slug(uid)}-{slug(part)}"


def base_css() -> str:
    """Shared base CSS rule for all rig joints."""
    return ".j{transform-box:view-box}"


def joint(
    uid: str,
    part: str,
    delay: float | int | str | None,
    pivot_xy: tuple[float, float],
    inner_svg: str,
    extra_cls: str = "",
    style: str = "",
) -> str:
    """Wrap inner_svg in a <g> joint with explicit view-box pivot.

    Pivots are specified in the sprite's local user-space units (origin at feet
    bottom-centre (0, 0)) so they never depend on bounding boxes.
    """
    cls = joint_class(uid, part)
    classes = f"j {cls}" + (f" {extra_cls.strip()}" if extra_cls.strip() else "")
    ox, oy = px(pivot_xy[0]), px(pivot_xy[1])
    styles = [f"transform-origin:{ox} {oy}"]
    if delay is not None:
        d_expr = css_delay(delay)
        if d_expr not in ("var(--d,0s)", "var(--d)"):
            styles.append(f"animation-delay:{d_expr}")
    if style:
        styles.append(style.strip().rstrip(";"))
    style_attr = ";".join(styles)
    return f'<g class="{classes}" style="{style_attr}">{inner_svg}</g>'


def _collapse_frames(frames: list[tuple[float, str]]) -> list[tuple[float, str]]:
    """Collapse redundant plateau keyframes while preserving transition edges."""
    if len(frames) <= 2:
        return frames
    out: list[tuple[float, str]] = [frames[0]]
    for i in range(1, len(frames) - 1):
        prev_decl = out[-1][1]
        cur_p, cur_decl = frames[i]
        next_decl = frames[i + 1][1]
        if cur_decl == prev_decl and cur_decl == next_decl:
            continue
        out.append((cur_p, cur_decl))
    out.append(frames[-1])
    return out


def _emit_keyframes(kf_name: str, frames: list[tuple[float, str]]) -> str:
    collapsed = _collapse_frames(frames)
    # Deduplicate identical timestamp strings (keep last declaration for same pct)
    dedup: list[tuple[str, str]] = []
    for p, decl in collapsed:
        ps = pct(max(0.0, min(100.0, p)))
        if dedup and dedup[-1][0] == ps:
            dedup[-1] = (ps, decl)
        else:
            dedup.append((ps, decl))
    # Group identical declarations into comma-separated keyframe selectors (4-6x smaller!)
    groups: dict[str, list[str]] = {}
    for ps, decl in dedup:
        groups.setdefault(decl, []).append(ps)
    body = "".join(f"{','.join(pcts)}{{{decl}}}" for decl, pcts in groups.items())
    return f"@keyframes {kf_name}{{{body}}}"


def _sample_gait_phase(p: dict[str, float], ph: float) -> dict[str, str]:
    """Return CSS declarations for each gait part at stride phase ph in [0, 1).

    Cardinal phases:
      0.00 -> F heel-strike / B toe-off (double support, body low)
      0.25 -> F mid-stance / B swing-through (passing, body high)
      0.50 -> B heel-strike / F toe-off (double support, body low)
      0.75 -> B mid-stance / F swing-through (passing, body high)
    """
    q = int(round(ph * 4)) % 4

    hip_f = p["hip_f"]
    hip_b = p["hip_b"]
    hip_pass = p["hip_pass"]
    k_con = -abs(p["knee_contact"])
    k_sta = -abs(p["knee_stance"])
    k_psh = -abs(p["knee_push"])
    k_swg = -abs(p["knee_swing"])

    # Ankle angles computed from world foot angles: world = hip + knee + ankle
    a_con = p["world_heel"] - (hip_f + k_con)
    a_sta = -(0.0 + k_sta)
    a_psh = p["world_toe"] - (-hip_b + k_psh)
    a_swg = p["world_swing"] - (hip_pass + k_swg)

    arm_f = p["arm_f"]
    arm_b = p["arm_b"]
    el_bk = max(0.0, p["el_back"])
    el_md = max(0.0, p["el_mid"])
    el_fw = max(0.0, p["el_fwd"])

    bob = p["bob"]
    lean = p["torso_lean"]
    sway = p["torso_sway"]
    hbob = p["head_bob"]

    if q == 0:
        vals = {
            "body": (0.0, bob),
            "torso": lean - sway,
            "head": -lean * 0.5 + hbob,
            "hipF": hip_f,
            "kneeF": k_con,
            "ankleF": a_con,
            "hipB": -hip_b,
            "kneeB": k_psh,
            "ankleB": a_psh,
            "shF": -arm_b,
            "elF": el_bk,
            "shB": arm_f,
            "elB": el_fw,
        }
    elif q == 1:
        vals = {
            "body": (0.0, 0.0),
            "torso": lean,
            "head": -lean * 0.5 - hbob * 0.5,
            "hipF": 0.0,
            "kneeF": k_sta,
            "ankleF": a_sta,
            "hipB": hip_pass,
            "kneeB": k_swg,
            "ankleB": a_swg,
            "shF": 0.0,
            "elF": el_md,
            "shB": 0.0,
            "elB": el_md,
        }
    elif q == 2:
        vals = {
            "body": (0.0, bob),
            "torso": lean + sway,
            "head": -lean * 0.5 + hbob,
            "hipF": -hip_b,
            "kneeF": k_psh,
            "ankleF": a_psh,
            "hipB": hip_f,
            "kneeB": k_con,
            "ankleB": a_con,
            "shF": arm_f,
            "elF": el_fw,
            "shB": -arm_b,
            "elB": el_bk,
        }
    else:
        vals = {
            "body": (0.0, 0.0),
            "torso": lean,
            "head": -lean * 0.5 - hbob * 0.5,
            "hipF": hip_pass,
            "kneeF": k_swg,
            "ankleF": a_swg,
            "hipB": 0.0,
            "kneeB": k_sta,
            "ankleB": a_sta,
            "shF": 0.0,
            "elF": el_md,
            "shB": 0.0,
            "elB": el_md,
        }

    decls: dict[str, str] = {}
    for part, v in vals.items():
        if part == "body":
            _, ty = v  # type: ignore[misc]
            decls[part] = f"transform:translateY({px(ty)})"
        else:
            decls[part] = f"transform:rotate({fmt(v, 1)}deg)"  # type: ignore[arg-type]
    return decls


def _idle_gait_decls(p: dict[str, float]) -> dict[str, str]:
    lean = p["torso_lean"] * 0.4
    el_rest = max(0.0, p["el_back"] * 0.5)
    return {
        "body": "transform:translateY(0)",
        "torso": f"transform:rotate({fmt(lean, 1)}deg)",
        "head": f"transform:rotate({fmt(-lean * 0.5, 1)}deg)",
        "hipF": "transform:rotate(0deg)",
        "kneeF": "transform:rotate(0deg)",
        "ankleF": "transform:rotate(0deg)",
        "hipB": "transform:rotate(0deg)",
        "kneeB": "transform:rotate(0deg)",
        "ankleB": "transform:rotate(0deg)",
        "shF": "transform:rotate(0deg)",
        "elF": f"transform:rotate({fmt(el_rest, 1)}deg)",
        "shB": "transform:rotate(0deg)",
        "elB": f"transform:rotate({fmt(el_rest, 1)}deg)",
    }


def gait_css(
    uid: str,
    intervals: list[tuple[float, float]],
    total_s: float,
    step: float = 0.4,
    preset: str | dict[str, float] = "natural",
    delay: float | int | str | None = 0,
    phase: float = 0.0,
    parts: tuple[str, ...] | None = None,
) -> str:
    """Compile a two-segment anatomically correct walk cycle over walk intervals.

    - Knees flex ONLY backwards (<= 0 deg for facing -x).
    - Elbows flex ONLY forwards (>= 0 deg for facing -x).
    - Body bobs down slightly at double support so stance feet stay planted on y=0.
    - Stands still outside walk intervals.
    """
    if isinstance(preset, str):
        if preset not in GAIT_PRESETS:
            raise ValueError(f"Unknown gait preset {preset!r}; expected one of {list(GAIT_PRESETS)}")
        p = GAIT_PRESETS[preset]
    else:
        base = dict(GAIT_PRESETS["natural"])
        base.update(preset)
        p = base

    if total_s <= 0 or not intervals:
        return ""

    active_parts = parts or STANDARD_PARTS
    idle = _idle_gait_decls(p)
    stride = max(0.2, float(step) * 2.0)
    quarter = stride / 4.0

    part_frames: dict[str, list[tuple[float, str]]] = {
        pt: [(0.0, idle[pt])] for pt in active_parts if pt in idle
    }

    sorted_iv = sorted((float(a), float(b)) for a, b in intervals if b > a)
    for t0, t1 in sorted_iv:
        t0 = max(0.0, min(total_s, t0))
        t1 = max(t0, min(total_s, t1))
        if t1 - t0 < 0.05:
            continue
        # Hold standing up to t0
        p0 = (t0 / total_s) * 100.0
        for pt in part_frames:
            part_frames[pt].append((p0, idle[pt]))

        # Walk quarter-stride steps inside (t0, t1)
        ramp_in = min(quarter * 0.6, (t1 - t0) * 0.25)
        ramp_out = min(quarter * 0.7, (t1 - t0) * 0.25)
        t = t0 + ramp_in
        q_idx = int(round(phase * 4)) % 4
        while t < t1 - ramp_out * 0.5:
            sample = _sample_gait_phase(p, (q_idx % 4) / 4.0)
            pt_pct = (t / total_s) * 100.0
            for pt in part_frames:
                part_frames[pt].append((pt_pct, sample[pt]))
            t += quarter
            q_idx += 1

        # Settle smoothly back to standing at t1
        p1 = (t1 / total_s) * 100.0
        for pt in part_frames:
            part_frames[pt].append((p1, idle[pt]))

    for pt in part_frames:
        part_frames[pt].append((100.0, idle[pt]))

    d_expr = css_delay(delay)
    dur = fmt(total_s, 3)
    rules: list[str] = []
    for pt, frames in part_frames.items():
        # Skip parts whose frames are completely constant
        if len({decl for _, decl in frames}) <= 1:
            continue
        cls = joint_class(uid, pt)
        kf = f"k-{cls}"
        rules.append(_emit_keyframes(kf, frames))
        rules.append(f".{cls}{{animation:{kf} {dur}s linear {d_expr} infinite both}}")
    return "\n".join(rules)


def _norm_pose_spec(spec: float | int | dict[str, float]) -> dict[str, float]:
    if isinstance(spec, (int, float)):
        return {"r": float(spec)}
    return {k: float(v) for k, v in spec.items()}


def pose_css(
    uid: str,
    timeline: list[tuple[float, str]],
    poses: dict[str, dict[str, float | int | dict[str, float]]],
    total_s: float,
    delay: float | int | str | None = 0,
    timing: str = "ease-in-out",
) -> str:
    """Compile POSES and ACTION_SEQ = [(t, pose_name), ...] into per-part CSS keyframes.

    POSES format: {pose_name: {part: deg | {'r', 'tx', 'ty', 'sx', 'sy', 'o'}}}
    Pass timing='steps(1,end)' or 'step-end' for instant pose swaps (e.g. Weeping Angel).
    """
    if total_s <= 0 or not timeline or not poses:
        return ""

    # Collect all parts referenced by timeline poses
    parts_order: list[str] = []
    part_flags: dict[str, dict[str, bool]] = {}
    for _, pname in timeline:
        if pname not in poses:
            raise KeyError(f"Pose {pname!r} not found in poses dict")
        for pt, raw in poses[pname].items():
            if pt not in part_flags:
                parts_order.append(pt)
                part_flags[pt] = {"t": False, "r": False, "s": False, "o": False}
            spec = _norm_pose_spec(raw)
            if "tx" in spec or "ty" in spec:
                part_flags[pt]["t"] = True
            if "r" in spec:
                part_flags[pt]["r"] = True
            if "sx" in spec or "sy" in spec:
                part_flags[pt]["s"] = True
            if "o" in spec:
                part_flags[pt]["o"] = True

    def make_decl(pt: str, pname: str) -> str:
        flags = part_flags[pt]
        raw = poses[pname].get(pt, {})
        spec = _norm_pose_spec(raw)
        tf_bits: list[str] = []
        if flags["t"]:
            tf_bits.append(f"translate({px(spec.get('tx', 0.0))},{px(spec.get('ty', 0.0))})")
        if flags["r"]:
            tf_bits.append(f"rotate({fmt(spec.get('r', 0.0), 1)}deg)")
        if flags["s"]:
            sx = fmt(spec.get("sx", 1.0), 3)
            sy = fmt(spec.get("sy", 1.0), 3)
            tf_bits.append(f"scale({sx},{sy})")
        decls: list[str] = []
        if tf_bits:
            decls.append("transform:" + " ".join(tf_bits))
        if flags["o"]:
            decls.append(f"opacity:{fmt(spec.get('o', 1.0), 3)}")
        return ";".join(decls)

    ordered = sorted(timeline, key=lambda item: float(item[0]))
    d_expr = css_delay(delay)
    dur = fmt(total_s, 3)
    rules: list[str] = []

    for pt in parts_order:
        frames: list[tuple[float, str]] = []
        first_t, first_pose = ordered[0]
        if float(first_t) > 0.0:
            frames.append((0.0, make_decl(pt, first_pose)))
        for t, pname in ordered:
            p_val = max(0.0, min(100.0, (float(t) / total_s) * 100.0))
            frames.append((p_val, make_decl(pt, pname)))
        if frames[-1][0] < 100.0:
            frames.append((100.0, frames[-1][1]))
        if len({d for _, d in frames}) <= 1:
            # Constant non-identity pose still needs a static rule!
            static_decl = frames[0][1]
            if static_decl:
                cls = joint_class(uid, pt)
                rules.append(f".{cls}{{{static_decl}}}")
            continue
        cls = joint_class(uid, pt)
        kf = f"k-{cls}"
        rules.append(_emit_keyframes(kf, frames))
        rules.append(f".{cls}{{animation:{kf} {dur}s {timing} {d_expr} infinite both}}")

    return "\n".join(rules)


def actor_css(
    uid: str,
    walk_intervals: list[tuple[float, float]] | None,
    timeline: list[tuple[float, str]] | None,
    poses: dict[str, dict[str, float | int | dict[str, float]]] | None,
    total_s: float,
    step: float = 0.4,
    preset: str | dict[str, float] = "natural",
    delay: float | int | str | None = 0,
    phase: float = 0.0,
) -> str:
    """Unified compiler combining gait_css (during walk_intervals) and pose_css (outside them).

    Use this for characters that BOTH walk AND perform scripted poses (e.g. Doctors 2, 3, 7,
    11, 12 and the Master) so a joint's gait and pose keyframes never overwrite each other.
    Prop parts not in STANDARD_PARTS (recorder, umbrella, fez, tassel, guitar, cape, device)
    are animated from timeline/poses across the full cycle.
    """
    if total_s <= 0:
        return ""
    walk_iv = sorted((float(a), float(b)) for a, b in (walk_intervals or []) if b > a)
    tl = sorted((float(t), pname) for t, pname in (timeline or []))
    poses = poses or {}

    if not walk_iv and not tl:
        return ""
    if not tl:
        return gait_css(uid, walk_iv, total_s, step=step, preset=preset, delay=delay, phase=phase)
    if not walk_iv:
        return pose_css(uid, tl, poses, total_s, delay=delay)

    if isinstance(preset, str):
        if preset not in GAIT_PRESETS:
            raise ValueError(f"Unknown gait preset {preset!r}")
        p = GAIT_PRESETS[preset]
    else:
        base = dict(GAIT_PRESETS["natural"])
        base.update(preset)
        p = base

    # Collect all parts referenced by poses + standard gait parts
    pose_parts: dict[str, dict[str, bool]] = {}
    for _, pname in tl:
        if pname not in poses:
            raise KeyError(f"Pose {pname!r} not found in poses dict")
        for pt, raw in poses[pname].items():
            flags = pose_parts.setdefault(pt, {"t": False, "r": False, "s": False, "o": False})
            spec = _norm_pose_spec(raw)
            if "tx" in spec or "ty" in spec:
                flags["t"] = True
            if "r" in spec:
                flags["r"] = True
            if "sx" in spec or "sy" in spec:
                flags["s"] = True
            if "o" in spec:
                flags["o"] = True

    all_parts: list[str] = list(STANDARD_PARTS)
    for pt in pose_parts:
        if pt not in all_parts:
            all_parts.append(pt)

    # Determine unified transform flags per part
    part_flags: dict[str, dict[str, bool]] = {}
    for pt in all_parts:
        fl = dict(pose_parts.get(pt, {"t": False, "r": False, "s": False, "o": False}))
        if pt == "body":
            fl["t"] = True
        elif pt in STANDARD_PARTS:
            fl["r"] = True
        part_flags[pt] = fl

    def _fmt_spec(pt: str, spec: dict[str, float]) -> str:
        fl = part_flags[pt]
        tf_bits: list[str] = []
        if fl["t"]:
            tx, ty = spec.get("tx", 0.0), spec.get("ty", 0.0)
            if pt == "body" and not pose_parts.get("body", {}).get("t", False):
                tf_bits.append(f"translateY({px(ty)})")
            else:
                tf_bits.append(f"translate({px(tx)},{px(ty)})")
        if fl["r"]:
            tf_bits.append(f"rotate({fmt(spec.get('r', 0.0), 1)}deg)")
        if fl["s"]:
            tf_bits.append(f"scale({fmt(spec.get('sx', 1.0), 3)},{fmt(spec.get('sy', 1.0), 3)})")
        decls: list[str] = []
        if tf_bits:
            decls.append("transform:" + " ".join(tf_bits))
        if fl["o"]:
            decls.append(f"opacity:{fmt(spec.get('o', 1.0), 3)}")
        return ";".join(decls)

    def _gait_sample_specs(ph: float) -> dict[str, dict[str, float]]:
        q = int(round(ph * 4)) % 4
        hip_f, hip_b, hip_pass = p["hip_f"], p["hip_b"], p["hip_pass"]
        k_con, k_sta = -abs(p["knee_contact"]), -abs(p["knee_stance"])
        k_psh, k_swg = -abs(p["knee_push"]), -abs(p["knee_swing"])
        a_con = p["world_heel"] - (hip_f + k_con)
        a_sta = -k_sta
        a_psh = p["world_toe"] - (-hip_b + k_psh)
        a_swg = p["world_swing"] - (hip_pass + k_swg)
        arm_f, arm_b = p["arm_f"], p["arm_b"]
        el_bk, el_md, el_fw = max(0.0, p["el_back"]), max(0.0, p["el_mid"]), max(0.0, p["el_fwd"])
        bob, lean, sway, hbob = p["bob"], p["torso_lean"], p["torso_sway"], p["head_bob"]

        if q == 0:
            raw = {"body": {"ty": bob}, "torso": {"r": lean - sway}, "head": {"r": -lean * 0.5 + hbob},
                   "hipF": {"r": hip_f}, "kneeF": {"r": k_con}, "ankleF": {"r": a_con},
                   "hipB": {"r": -hip_b}, "kneeB": {"r": k_psh}, "ankleB": {"r": a_psh},
                   "shF": {"r": -arm_b}, "elF": {"r": el_bk}, "shB": {"r": arm_f}, "elB": {"r": el_fw}}
        elif q == 1:
            raw = {"body": {"ty": 0.0}, "torso": {"r": lean}, "head": {"r": -lean * 0.5 - hbob * 0.5},
                   "hipF": {"r": 0.0}, "kneeF": {"r": k_sta}, "ankleF": {"r": a_sta},
                   "hipB": {"r": hip_pass}, "kneeB": {"r": k_swg}, "ankleB": {"r": a_swg},
                   "shF": {"r": 0.0}, "elF": {"r": el_md}, "shB": {"r": 0.0}, "elB": {"r": el_md}}
        elif q == 2:
            raw = {"body": {"ty": bob}, "torso": {"r": lean + sway}, "head": {"r": -lean * 0.5 + hbob},
                   "hipF": {"r": -hip_b}, "kneeF": {"r": k_psh}, "ankleF": {"r": a_psh},
                   "hipB": {"r": hip_f}, "kneeB": {"r": k_con}, "ankleB": {"r": a_con},
                   "shF": {"r": arm_f}, "elF": {"r": el_fw}, "shB": {"r": -arm_b}, "elB": {"r": el_bk}}
        else:
            raw = {"body": {"ty": 0.0}, "torso": {"r": lean}, "head": {"r": -lean * 0.5 - hbob * 0.5},
                   "hipF": {"r": hip_pass}, "kneeF": {"r": k_swg}, "ankleF": {"r": a_swg},
                   "hipB": {"r": 0.0}, "kneeB": {"r": k_sta}, "ankleB": {"r": a_sta},
                   "shF": {"r": 0.0}, "elF": {"r": el_md}, "shB": {"r": 0.0}, "elB": {"r": el_md}}
        return raw

    idle_specs: dict[str, dict[str, float]] = {
        "body": {"ty": 0.0},
        "torso": {"r": p["torso_lean"] * 0.4},
        "head": {"r": -p["torso_lean"] * 0.2},
        "hipF": {"r": 0.0}, "kneeF": {"r": 0.0}, "ankleF": {"r": 0.0},
        "hipB": {"r": 0.0}, "kneeB": {"r": 0.0}, "ankleB": {"r": 0.0},
        "shF": {"r": 0.0}, "elF": {"r": max(0.0, p["el_back"] * 0.5)},
        "shB": {"r": 0.0}, "elB": {"r": max(0.0, p["el_back"] * 0.5)},
    }

    def _in_walk(t: float) -> bool:
        return any(a < t < b for a, b in walk_iv)

    stride = max(0.2, float(step) * 2.0)
    quarter = stride / 4.0

    # Build time-sorted events per part
    part_events: dict[str, list[tuple[float, str]]] = {pt: [] for pt in all_parts}

    # 1. Seed pose timeline events (for prop parts everywhere; for gait parts outside walk intervals)
    first_pose = tl[0][1]
    for pt in all_parts:
        is_gait_pt = pt in STANDARD_PARTS
        if is_gait_pt and pt not in pose_parts:
            part_events[pt].append((0.0, _fmt_spec(pt, idle_specs[pt])))
            continue
        if tl[0][0] > 0.0:
            raw0 = poses[first_pose].get(pt, idle_specs.get(pt, {}))
            part_events[pt].append((0.0, _fmt_spec(pt, _norm_pose_spec(raw0))))
        for t, pname in tl:
            if is_gait_pt and _in_walk(t):
                continue
            raw_v = poses[pname].get(pt, idle_specs.get(pt, {}))
            part_events[pt].append((t, _fmt_spec(pt, _norm_pose_spec(raw_v))))

    # 2. Inject gait walk-cycle events for STANDARD_PARTS inside each walk interval
    for t0, t1 in walk_iv:
        t0 = max(0.0, min(total_s, t0))
        t1 = max(t0, min(total_s, t1))
        if t1 - t0 < 0.05:
            continue
        for pt in STANDARD_PARTS:
            part_events[pt].append((t0, _fmt_spec(pt, idle_specs[pt])))
        ramp_in = min(quarter * 0.6, (t1 - t0) * 0.25)
        ramp_out = min(quarter * 0.7, (t1 - t0) * 0.25)
        t = t0 + ramp_in
        q_idx = int(round(phase * 4)) % 4
        while t < t1 - ramp_out * 0.5:
            g_specs = _gait_sample_specs((q_idx % 4) / 4.0)
            for pt in STANDARD_PARTS:
                part_events[pt].append((t, _fmt_spec(pt, g_specs[pt])))
            t += quarter
            q_idx += 1
        for pt in STANDARD_PARTS:
            part_events[pt].append((t1, _fmt_spec(pt, idle_specs[pt])))

    d_expr = css_delay(delay)
    dur = fmt(total_s, 3)
    rules: list[str] = []
    for pt in all_parts:
        evs = sorted(part_events[pt], key=lambda item: item[0])
        if not evs:
            continue
        frames = [((max(0.0, min(total_s, t)) / total_s) * 100.0, decl) for t, decl in evs]
        if frames[0][0] > 0.0:
            frames.insert(0, (0.0, frames[0][1]))
        if frames[-1][0] < 100.0:
            frames.append((100.0, frames[-1][1]))
        if len({d for _, d in frames}) <= 1:
            static_decl = frames[0][1]
            # Only emit static rule if non-default pose
            if static_decl and pt in pose_parts:
                cls = joint_class(uid, pt)
                rules.append(f".{cls}{{{static_decl}}}")
            continue
        cls = joint_class(uid, pt)
        kf = f"k-{cls}"
        rules.append(_emit_keyframes(kf, frames))
        rules.append(f".{cls}{{animation:{kf} {dur}s linear {d_expr} infinite both}}")
    return "\n".join(rules)


def loop_css(
    uid: str,
    part: str,
    frames: list[tuple[float, str]],
    period_s: float,
    delay: float | int | str | None = 0,
    timing: str = "ease-in-out",
) -> str:
    """Helper for short-period ambient animations on prop joints (e.g. K9 tail wag, Dalek lights).

    frames: list of (percent_0_to_100, css_declarations), e.g.
      [(0, 'transform:rotate(-14deg)'), (50, 'transform:rotate(14deg)'), (100, 'transform:rotate(-14deg)')]
    """
    if period_s <= 0 or not frames:
        return ""
    cls = joint_class(uid, part)
    kf = f"k-{cls}"
    d_expr = css_delay(delay)
    return "\n".join(
        [
            _emit_keyframes(kf, frames),
            f".{cls}{{animation:{kf} {fmt(period_s, 3)}s {timing} {d_expr} infinite both}}",
        ]
    )


def upright_text(
    text: str,
    x: float,
    y: float,
    mirrored: bool = False,
    font_size: float = 5.5,
    fill: str = "#ffffff",
    font_family: str = "system-ui,-apple-system,sans-serif",
    font_weight: str = "700",
    letter_spacing: float = 0.4,
    anchor: str = "middle",
    baseline: str = "central",
    cls: str = "",
) -> str:
    """Render SVG <text> that stays left-to-right even inside a scale(-1,1) mirrored parent."""
    esc = _xml_escape(text)
    attrs = [
        f'font-family="{font_family}"',
        f'font-size="{fmt(font_size, 2)}"',
        f'font-weight="{font_weight}"',
        f'fill="{fill}"',
        f'text-anchor="{anchor}"',
        f'dominant-baseline="{baseline}"',
    ]
    if letter_spacing:
        attrs.append(f'letter-spacing="{fmt(letter_spacing, 2)}"')
    if cls:
        attrs.append(f'class="{slug(cls)}"')
    if mirrored:
        tf = f"translate({fmt(x)},{fmt(y)}) scale(-1,1)"
        return f'<text transform="{tf}" x="0" y="0" {" ".join(attrs)}>{esc}</text>'
    return f'<text x="{fmt(x)}" y="{fmt(y)}" {" ".join(attrs)}>{esc}</text>'


def shadow(rx: float = 14.0, ry: float = 2.6, opacity: float = 0.22, cx: float = 0.0, cy: float = 0.0) -> str:
    """Soft elliptical ground shadow anchored at y=0."""
    return (
        f'<ellipse cx="{fmt(cx)}" cy="{fmt(cy)}" rx="{fmt(rx)}" ry="{fmt(ry)}" '
        f'fill="#000000" opacity="{fmt(opacity, 2)}"/>'
    )

# Doctor Who UI Theme Plugin

A light & dark UI theme plugin featuring WCAG-verified TARDIS-blue & parchment palettes paired with a pure SVG+CSS animated bottom wallpaper strip of the TARDIS, all incarnations of the Doctor, K9 & Sarah Jane Smith (with the Fourth Doctor's scarf), Bessie, the Master (with three disguised TARDISes), Missy, Davros, and classic & modern Doctor Who monsters.

## What's Included

- **`themes/doctor-who-dark.json`** — Deep TARDIS-night dark theme (`#0b1426` background, `#e6ebf5` foreground, warm gold strings & cyan functions).
- **`themes/doctor-who-light.json`** — Warm parchment light theme (`#f5f2ea` background, `#14213d` foreground, TARDIS-blue accents).
- **`assets/tardis-strip-{dark,light}.svg`** — Self-contained animated SVG wallpapers (zero JavaScript, zero external references, responsive across any chat column width).
- **`tools/`** — Stdlib-only Python generator (`tools/generate.py`), jointed character rig (`tools/rig.py`), and modular sprite library (`tools/sprites/*.py`).

## Installing & Applying

1. Place this directory at `~/.gemini/config/plugins/doctor-who/`.
2. Restart or reload the app if the plugin list is cached.
3. Open **Settings → Appearance → Theme** and select **Doctor Who** (automatically uses the dark or light variant matching your appearance mode).
4. **Reverting to Default**: Open **Settings → Appearance → Theme** and select **Default** (or disable/remove the `doctor-who` plugin directory).

## Regenerating Themes & SVGs

Requires Python 3 (standard library only, no third-party packages):

```bash
python3 -B tools/generate.py
```

The generator writes both theme JSON files and both minified SVG wallpaper strips, prints a full WCAG contrast audit for dark and light palettes, and reports exact SVG byte sizes (with and without stretch visits). Optional CLI flags:

- `python3 -B tools/generate.py --mode=auto` (default: includes stretch visits if both SVGs stay under 400 KiB)
- `python3 -B tools/generate.py --mode=core` (32 core visits only)
- `python3 -B tools/generate.py --mode=stretch` (all 34 visits including The Silence & Zygons)

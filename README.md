# Doctor Who Theme

A Doctor Who light and dark theme plugin for Antigravity, complete with a pure SVG+CSS animated TARDIS strip along the bottom of the chat column.

Dark mode leans into deep TARDIS-blue (`#0b1426`) with warm gold strings and cyan accents; light mode swaps to warm parchment (`#f5f2ea`) with ink-blue highlights. Both palettes are checked against WCAG contrast thresholds so code and UI text stay comfortable to read.

## Who drops by

Every 17 seconds the TARDIS materialises on the left or right edge of the column for a short cameo. Everything runs on plain CSS animations inside the SVG (no JavaScript, no external assets), looping through 34 visits across any column width:

- **All the Doctors** — Hartnell tapping his cane, Troughton on his recorder, Pertwee driving off in Bessie (`WHO 1`), Tom Baker tossing a jelly baby, Davison leaning out from behind the door to tip his panama hat, Colin Baker admiring himself in a mirror, McCoy twirling his umbrella, McGann with his pocket watch, Hurt hesitating over the Moment, Eccleston with a banana, Tennant in 3D glasses, Matt Smith fiddling with his fez, Capaldi playing a guitar riff, Whittaker crouching with sonic sparks, Tennant's Fourteenth projecting a hard-light shield, Gatwa's Fifteenth grooving to music, and Jo Martin's Fugitive Doctor sweeping a blaster rifle.
- **Companions** — K9 rolling out trailing the Fourth Doctor's scarf while Sarah Jane Smith walks over to meet him before they head back inside.
- **Monsters & Masters** — Daleks with swiveling domes, Davros and his Dalek escort, Cybermen, Sontarans, Silurians, a quantum-locked Weeping Angel, Ice Warriors, red-eyed Ood, Vashta Nerada (complete with two shadows and a skull visor flash), Missy floating down under her umbrella, bouncing Adipose, the Silence with tally marks, a morphing Zygon, and the Master (both Delgado and Ainley) showing up across the column in a disguised ionic column, grandfather clock, or iron maiden.

## Installing

Download the pre-built `doctor-who-theme.zip` from the [Releases](https://github.com/devicenul/doctor-who-agy-theme/releases) page and unzip it into `~/.gemini/config/plugins/`, or clone the repo straight into your plugins folder:

```bash
git clone https://github.com/devicenul/doctor-who-agy-theme.git ~/.gemini/config/plugins/doctor-who
```

Reload or restart Antigravity if it's already open, then go to **Settings → Appearance → Theme** and pick **Doctor Who**. It follows your dark or light appearance mode automatically.

To switch back at any time, select **Default** in the theme picker (or remove `~/.gemini/config/plugins/doctor-who`).

## Tweaking & regenerating

Both the theme JSON files (`themes/`) and the animated SVGs (`assets/`) are generated from Python using only the standard library — no dependencies to install.

- `tools/sprites/*.py` — individual character, monster, and prop modules (local coordinates, jointed limbs, dark/light palettes)
- `tools/rig.py` — jointed walk-cycle and pose keyframe compiler
- `tools/generate.py` — puts the visit sequence together, runs the WCAG contrast check, and minifies/deduplicates the SVGs

After editing colours, sprites, or the visit order in `SEQ`, rebuild everything with:

```bash
python3 -B tools/generate.py
```

By default it ships all 34 visits (`--mode=auto`) as long as both SVGs stay under 400 KiB. You can also pass `--mode=core` (32 visits, skipping the Silence and Zygon) or `--mode=stretch` (all 34).

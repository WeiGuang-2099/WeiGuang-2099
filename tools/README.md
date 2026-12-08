# Profile images

`build_profile.py` draws the images on the profile page: the sky header (`assets/sky.svg`) and the four star cards (`assets/card-*.svg`). GitHub serves README images through `<img>`, which cannot load web fonts, so `glyphs.py` turns their text into glyph outlines.

## Regenerate

```powershell
python tools/build_profile.py
```

Needs Python 3 with fontTools (`pip install fonttools`) and two SIL OFL fonts installed: Noto Serif SC (the variable font) and LXGW WenKai. Their paths are at the top of `glyphs.py`. The same input always gives the same files, so an unchanged rerun leaves `git status` clean.

## What to edit

All in `build_profile.py`:

- `STARS`: one row per project, giving its name, the date its repository began, its height in the sky, the side its label sits on, and, for the brightest four, the number they are known for.
- `THREADS`: the faint lines, each joining the stars of one line of work.
- `CARDS`: the four cards under the sky.
- `START`, `END`, `NOW`: the year the sky covers and where now sits. A star outside that window stops the script.

After changing a number, update the matching `alt` text in `README.md` as well: screen readers, and anyone whose images don't load, get that text, not the SVG.

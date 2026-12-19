# Rune reader references (Dec 18, v12)

The reader (`glyphDesc` / `glyphNcc` in app/index.html) cuts each rune's white symbol to its own outline, scales it
to 32x32 and compares it with `app/rune-glyphs.png`. `gd.py` is the same cut in Python (keep the two in step).

Rebuild: run tools/rune-icons/build.py first (samples), then `relabel.py` (renames a sample only when the old popup
references match another rune at >= 0.9 and beat its label by >= 0.1), `gd_eval.py` (makes the templates and scores
them on the saved slots), `export.py` (writes rune-glyphs.png/json).

Check: `run.py out.json` reads the test stills plus the Dec 18 preset-video frames with the app; `score.py out.json`
compares against the stored presets. Dec 18: old reader 1,184 right / 3 wrong / 14 unsure of 1,201; new 1,198 / 1 / 2
(the 1 "wrong" is a frame grouped with the wrong player, the reader was right).

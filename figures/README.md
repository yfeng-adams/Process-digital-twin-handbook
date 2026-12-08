# Figures

The 54 figures in this book were drawn once, in Chinese, as editable SVG.
Each is reproduced here with English labels.

- `*.png` — the version the book links to. A PNG is already rasterised,
  so it renders identically everywhere; an SVG rendered inline would
  depend on the fonts installed on the reader's machine.
- `svg/*.svg` — the editable sources, with English labels applied and the
  font stack changed to a Latin one. These are the sources of truth:
  edit the SVG, then re-render the PNG.

## Naming

Figures are named by the part of the book they belong to and their original
number in that part:

| Prefix | Part |
|---|---|
| `core-` | Chapter 1 |
| `foundations-` | Chapter 2 |
| `industry-` | Chapter 3 |
| `twins-` | Chapters 4–8 (the technical line) |
| `micro-` | Chapter 9 |
| `worldmodels-` | Chapter 10 |
| `worldview-` | Chapter 11 |
| `worldview2-` | Chapter 12 |
| `worldview3-` | Chapter 13 |
| `futures-` | Chapter 14 |
| `special-` | Chapter 15 |
| `guide-` | The preface |

## Labels

The label translations are kept as provenance in two maps:

- [`../build/figure-labels.txt`](../build/figure-labels.txt) —
  `Chinese label||English label` for the terms that recur across figures.
- [`../build/figure-label-overrides.txt`](../build/figure-label-overrides.txt) —
  `figure||Chinese label||English label` for the per-figure labels, which
  are the bulk of the text in the drawings. The overrides exist because
  English is roughly twice as wide as Chinese for the same content, so a
  label that fits in one figure may not fit in another.
- [`../build/figure-label-positions.txt`](../build/figure-label-positions.txt) —
  the labels that were moved or resized to fit their panels.

The Chinese SVG sources are not part of this repository; the maps record
what each English label was translated from.

## Regenerating

The SVG files are the sources. After editing one, re-render its PNG:

```
python3 build/render_figures.py   # figures/svg/*.svg -> figures/*.png (needs cairosvg)
```

Re-render in your own environment before committing: PNG bytes depend on
the cairo version and the fonts installed on the rendering machine, so a
re-render elsewhere will not match byte-for-byte. CI does not compare
PNG bytes; it runs `python3 build/check_figures.py`, which verifies that
every SVG has a PNG of the size its viewBox implies, and vice versa.

The drawings ask for Inter first. Install it (`fonts-inter` on Debian
and Ubuntu) before rendering: with Inter present the figures are
reproduced exactly, and without it the labels fall back to Arial, whose
metrics differ, so every label shifts.

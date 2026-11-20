import glob, os

import cairosvg

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIG = os.path.join(ROOT, "figures")
SVG = os.path.join(FIG, "svg")
WIDTH = 1800


def main():
    ok = 0
    for path in sorted(glob.glob(os.path.join(SVG, "*.svg"))):
        name = os.path.splitext(os.path.basename(path))[0]
        out = os.path.join(FIG, name + ".png")
        cairosvg.svg2png(url=path, write_to=out,
                         output_width=WIDTH, background_color="white")
        ok += 1
    print("rendered", ok, "PNGs from", SVG)


if __name__ == "__main__":
    main()

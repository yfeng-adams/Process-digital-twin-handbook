#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Check that the committed figures are structurally consistent.

    python3 build/check_figures.py

The PNGs are committed rendering artefacts. Their bytes depend on the
cairo version and the fonts installed on the machine that rendered
them, so they cannot be compared byte-for-byte across environments.
This check verifies what can be verified without re-rendering:

  - every SVG is well-formed XML and carries a viewBox;
  - every SVG has a PNG of the same name, and vice versa;
  - every PNG is 1800 px wide (the width render_figures.py uses) and
    its height matches the SVG viewBox aspect ratio.

Re-rendering the PNGs after editing an SVG stays a local step
(python3 build/render_figures.py, needs cairosvg), because the
rendering must happen in the author's environment to match the
committed style.
"""
import glob
import os
import struct
import sys
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIG = os.path.join(ROOT, "figures")
SVG = os.path.join(FIG, "svg")
WIDTH = 1800


def png_size(path):
    with open(path, "rb") as fh:
        head = fh.read(24)
    if head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        return None
    w, h = struct.unpack(">II", head[16:24])
    return w, h


def svg_viewbox(path):
    root = ET.parse(path).getroot()
    vb = root.attrib.get("viewBox")
    if not vb:
        return None
    parts = vb.replace(",", " ").split()
    if len(parts) != 4:
        return None
    return float(parts[2]), float(parts[3])


def main():
    errors = []
    svgs = sorted(glob.glob(os.path.join(SVG, "*.svg")))
    pn_gs = sorted(glob.glob(os.path.join(FIG, "*.png")))

    for path in svgs:
        name = os.path.splitext(os.path.basename(path))[0]
        vb = svg_viewbox(path)
        if vb is None:
            errors.append(name + ": SVG has no usable viewBox")
            continue
        png = os.path.join(FIG, name + ".png")
        if not os.path.exists(png):
            errors.append(name + ": no PNG next to the SVG")
            continue
        size = png_size(png)
        if size is None:
            errors.append(name + ": PNG is not a valid PNG file")
            continue
        w, h = size
        if w != WIDTH:
            errors.append("%s: PNG width %d, expected %d" % (name, w, WIDTH))
        expect_h = round(WIDTH * vb[1] / vb[0])
        if abs(h - expect_h) > 1:
            errors.append("%s: PNG height %d, expected about %d "
                          "(viewBox aspect)" % (name, h, expect_h))

    svg_names = {os.path.splitext(os.path.basename(p))[0] for p in svgs}
    for p in pn_gs:
        name = os.path.splitext(os.path.basename(p))[0]
        if name not in svg_names:
            errors.append(name + ": PNG has no SVG source")

    if errors:
        for e in errors:
            print("ERROR:", e, file=sys.stderr)
        sys.exit(1)
    print("figures OK:", len(svgs), "SVG sources,", len(pn_gs), "PNGs")


if __name__ == "__main__":
    main()
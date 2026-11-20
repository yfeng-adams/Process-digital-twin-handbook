#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate INDEX.md: where each named concept is discussed.

    python3 build/make_index.py

The index is built from the chapter files, so it cannot drift away from the
text. Every entry is a term the book actually uses; the reference is the
section number the term appears in, in the form used in the text.
"""
import glob
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHAP = os.path.join(ROOT, "chapters")
OUT = os.path.join(ROOT, "INDEX.md")

# display name -> list of regex patterns that mean the same thing
TERMS = {
    "adaptive control": [r"\badaptive\b"],
    "agent, industrial": [r"\bindustrial agents?\b", r"\bAgent\b"],
    "Arrhenius equation": [r"Arrhenius"],
    "asset administration shell (AAS)": [r"Asset Administration Shell", r"\bAAS\b"],
    "autonomy grading L1-L5": [r"autonomy grad", r"L1 Assist", r"L4 Controlled autonomy"],
    "Box, George": [r"\bBox\b"],
    "Boltzmann equation": [r"Boltzmann"],
    "bullwhip effect": [r"bullwhip"],
    "Catena-X": [r"Catena-X"],
    "Chapman-Enskog expansion": [r"Chapman-Enskog"],
    "closed loop": [r"closed loop", r"closed-loop"],
    "coupled cluster CCSD(T)": [r"CCSD"],
    "Danckwerts": [r"Danckwerts"],
    "data assimilation": [r"data assimilation", r"assimilat"],
    "data governance": [r"data governance"],
    "data reconciliation": [r"data reconciliation", r"reconcil"],
    "data space": [r"data space"],
    "Darcy's law": [r"Darcy"],
    "deep learning": [r"deep learning", r"deep network"],
    "density functional theory (DFT)": [r"density functional theory", r"\bDFT\b"],
    "digital thread": [r"digital thread"],
    "Dirac": [r"Dirac"],
    "discrete-event simulation": [r"discrete-event", r"discrete event"],
    "emergence": [r"emergen"],
    "entropy production and exergy": [r"entropy production", r"exergy"],
    "detailed balance": [r"detailed balance"],
    "Eyring": [r"Eyring"],
    "first-principles": [r"first-principles", r"first principles"],
    "fluid mechanics": [r"fluid mechanics"],
    "Forrester": [r"Forrester"],
    "four-part unit": [r"four-part", r"four parts"],
    "Goodhart's law": [r"Goodhart"],
    "HAZOP": [r"HAZOP"],
    "historian": [r"historian"],
    "Isett": [r"Isett"],
    "Jarzynski": [r"Jarzynski"],
    "Kalman filter": [r"Kalman"],
    "knowledge network": [r"knowledge network"],
    "ladder of causation": [r"ladder of causation", r"causal level"],
    "LOPA": [r"LOPA"],
    "lumping": [r"\blump", r"lumped"],
    "machine-learning potential (MLIP)": [r"machine-learning potential", r"\bMLIP"],
    "materials genome": [r"materials genome", r"Materials Project"],
    "Metcalfe trap": [r"Metcalfe"],
    "model predictive control (MPC)": [r"\bMPC\b"],
    "Navier-Stokes equations": [r"Navier-Stokes", r"Navier–Stokes"],
    "Norskov": [r"Nørskov"],
    "Onsager": [r"Onsager"],
    "OPC UA": [r"OPC UA"],
    "operando": [r"operando"],
    "Pearl, Judea": [r"Pearl"],
    "PINN": [r"\bPINN"],
    "process package": [r"process package"],
    "quantum chemistry": [r"quantum chemistry"],
    "real-time optimisation (RTO)": [r"\bRTO\b"],
    "reduced-order model (ROM)": [r"reduced-order", r"\bROM\b"],
    "reflexivity": [r"reflexiv"],
    "Reynolds averaging (RANS)": [r"\bRANS\b"],
    "residual compensation": [r"residual"],
    "shielding": [r"[Ss]hielding"],
    "Simpson's paradox": [r"Simpson"],
    "soft sensor": [r"soft sensor"],
    "standardisation": [r"standardis", r"standardiz"],
    "state estimation": [r"state estimation"],
    "stochastic twin": [r"stochastic twin"],
    "surrogate model": [r"surrogate"],
    "swarm of twins": [r"swarm of twins"],
    "Thiele modulus": [r"Thiele"],
    "uncertainty quantification (UQ)": [r"uncertainty quantification", r"\bUQ\b"],
    "verification and validation (V&V)": [r"\bV&V\b", r"Verification and validation"],
    "world model": [r"world model"],
    "world model, Dreamer": [r"Dreamer"],
    "world model, Cosmos": [r"Cosmos"],
}


def anchor(text):
    """GitHub's heading anchor rule: lowercase, drop punctuation, spaces to dashes."""
    text = text.lower()
    out = []
    for ch in text:
        if ch.isalnum() or ch in " -_":
            out.append(ch)
    return re.sub(r"\s+", "-", "".join(out).strip())


def load():
    """Return [(slug, section_number, section_title, text)] in reading order."""
    blocks = []
    for path in sorted(glob.glob(os.path.join(CHAP, "*.md"))):
        slug = os.path.basename(path)[:-3]
        lines = open(path, encoding="utf-8").read().split("\n")
        num, title = "", ""
        for line in lines:
            if line.startswith("# "):
                num, title = "", line[2:].strip()
                continue
            m = re.match(r"^(#{2,3})\s+([0-9.]+)\s+(.*)$", line)
            if m:
                num, title = m.group(2), m.group(3).strip()
                continue
            if line.strip():
                blocks.append((slug, num, title, line))
    return blocks


def main():
    blocks = load()
    hits = {}
    for name, pats in TERMS.items():
        found = []
        for slug, num, title, line in blocks:
            for pat in pats:
                if re.search(pat, line):
                    key = (slug, num, title)
                    if key not in found:
                        found.append(key)
                    break
        if found:
            hits[name] = found
    out = ["# Index", "",
           "Where each named concept in the book is discussed. Section numbers",
           "are the ones used in the text; the chapter is the file the section",
           "lives in. Generated from the chapter files by `build/make_index.py`.",
           ""]
    letter = None
    for name in sorted(hits, key=lambda s: s.lower()):
        first = name[0].upper()
        if first != letter:
            letter = first
            out.append("")
            out.append("## " + letter)
            out.append("")
        refs = []
        for slug, num, title in hits[name]:
            if not num:
                continue
            refs.append("[%s](chapters/%s.md#%s)"
                        % (num, slug, anchor(num + " " + title)))
        if not refs:
            continue
        out.append("- **%s** — %s" % (name, ", ".join(refs)))
    out.append("")
    open(OUT, "w", encoding="utf-8").write("\n".join(out))
    print("INDEX.md: %d terms" % len(hits))


if __name__ == "__main__":
    main()

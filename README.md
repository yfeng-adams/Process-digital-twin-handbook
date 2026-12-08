# Process Digital Twins

**What they are, how they break, and what it costs to build one.**

A practitioner's book in fifteen chapters, written from twenty years on the
process side of the chemical industry. Originally serialised in Chinese on
WeChat; this repository is the continuous English edition — one book, not a
feed of posts.

> **Status — complete.** All fifteen chapters and the preface are
> translated, with all 54 figures re-labelled in English and re-rendered.
> The whole book reads as one continuous document in
> [`BOOK.md`](BOOK.md). Method and conventions:
> [`TRANSLATION.md`](TRANSLATION.md).

---

## The argument of the book

A large share of what is sold as a digital twin is a three-dimensional screen
that moves. It is not wrong to build one, and it is not nothing — but it is
not a twin either, and the gap between the two is where the money, the
schedule and the reputation go.

This book works through that gap in five movements:

1. **Foundations (Ch. 1–2).** Where the idea came from — process control,
   process simulation and plant data, three strands that only converged in the
   2010s. What the smallest indivisible unit of a twin actually is. Where
   time comes from. Why fluid mechanics is the only two-way bridge in the
   whole multi-scale chain.
2. **The industry (Ch. 3).** Who is actually building these things: the
   product portfolios, the M&A lineage, and where the Chinese vendors sit.
   Facts only, no scorecards.
3. **Technology (Ch. 4–9).** The two halves of a working twin — mechanistic
   technology and data technology — then the three supplements that sit
   underneath them, and the microscopic end of the ladder.
4. **Worldview (Ch. 10–13).** What a twin is when it is not a mirror:
   world models, emergence and organicity, and the statistical layer every
   engineer actually lives in.
5. **Futures (Ch. 14–15).** Three scenarios rather than one roadmap, and a
   special appendix on what happens to the discipline if a claimed
   Navier–Stokes proof turns out to be real.

---

## Contents

| # | Chapter | What it settles |
|---|---|---|
| — | [Preface — How to Read This Book](chapters/00-preface.md) | The five lines, the three reading paths, and the citation convention used throughout |
| 1 | [Before the Twin: Three Strata That Converged into a Living Model](chapters/01-strata.md) | Simulation vs. twin; the four constituents of "process"; the architecture that actually matters |
| 2 | [The Lay of the Land: Basic Unit, Time, the Two-Way Bridge, and the Territory We Have Not Touched](chapters/02-foundations.md) | The twin as a four-part atom; thermodynamics as the asymptote of kinetics; what is still unmapped |
| 3 | [The Industry Map: Product Portfolios and the Acquisition Lineage of the Major Vendors (as of 2026-09)](chapters/03-industry-map.md) | Who builds what, and how the assets moved between owners |
| 4 | [Mechanistic Technology](chapters/04-mechanistic-technology.md) | Sequential modular vs. equation-oriented; the thermodynamic floor; bringing a heavy model online |
| 5 | [Data Technology](chapters/05-data-technology.md) | Acquisition, compression, governance, contextualisation; data debt |
| 6 | [Supplement I: Data-Driven Modelling](chapters/06-data-driven-modelling.md) | Feature engineering, tree models, sequence models, RL, and the boundary where they fail |
| 7 | [Supplement II: Quantum Chemistry, the Deepest Foundation](chapters/07-quantum-chemistry.md) | The deepest foundation; the parameter long march; ML potentials |
| 8 | [Supplement III: Reaction Kinetics and the Three Transports](chapters/08-reaction-kinetics.md) | The waist and the heart; four coupling layers; where the accuracy bottleneck usually is |
| 9 | [Micro-Twins: From Ensemble Observation to Nested Evolution](chapters/09-micro-twins.md) | Why you cannot put a sensor on a molecule; operando as a molecular-level DCS |
| 10 | [World Models: The Twin That Can Imagine](chapters/10-world-models.md) | The two bloodlines; the twin as a tethered world model; four hard problems |
| 11 | [A Worldview for Twins: Individual, Emergence, Truth, Ecology](chapters/11-worldview.md) | Why 98% accurate units do not give an accurate plant; the two identities of error; the commercial loop |
| 12 | [Emergence and Organicity: LLMs Hold Up a Mirror to the Twin](chapters/12-emergence-and-organicity.md) | A five-layer test for emergence; is a twin alive?; running a twin with vital signs |
| 13 | [The Constitution of Statistics: One Language, Three Bridges](chapters/13-constitution-of-statistics.md) | Dirac vs. Anderson; Onsager; why every rate you report is an ensemble average |
| 14 | [Three Futures for Process Digital Twins](chapters/14-three-futures.md) | Three waves, three spillover channels, three scenarios and their observation signals |
| 15 | [Special: If Navier–Stokes Were Solved](chapters/15-if-ns-were-solved.md) | Four branches, one baseline fact, three signals you can check yourself |

---

## Three ways through

- **Straight through** (~41,000 words). Ch. 1 → 15. The book is written as a
  single argument; the cross-references all point backwards, so nothing is
  pre-announced.
- **Process engineer** — 1, 2, 4, 5, 8, 14. The discriminators, the
  foundations, the mechanism / data / kinetics substance, and the closing
  scenarios.
- **Manager** — 1, 3, 11, 14, 15. What the technology is, who is building it,
  why the commercial loop breaks differently from the technical one, and what
  to watch for.
- **Software or data engineer** — 5, 6, 2, 10, 14. Data technology, data
  modelling, the basic unit, world models, and the coordinates of what comes
  next.

---

## How the book handles sources

Every chapter ends with its own reference list, and the provenance of each
entry is stated there rather than left to the reader: a citation that was
checked against Crossref, DataCite or OpenAlex says so and gives the DOI;
a figure that rests on industry consensus is called a consensus figure;
and the frameworks the book introduces are marked as the author's own, in
the text and again in the glossary, where every coinage carries
**[synthesis]**.

[`references.md`](references.md) consolidates the chapter lists and names
the three grades — **[DOI]**, **[Consensus]**, **[Synthesis]** — in one
place.

This matters more in English than it did in Chinese, because the English
reader cannot easily tell a synthesis from a citation. Nothing in this book
is presented as literature when it is not.

The consolidated reference list is in [`references.md`](references.md). The
English rendering of every technical term, with the Chinese original, is in
[`glossary.md`](glossary.md), and an index of where each named concept is
discussed is in [`INDEX.md`](INDEX.md).

---

## Figures

Figures are shipped as PNG because a PNG does not depend on the reader's
installed fonts. Editable SVG sources live in [`figures/svg/`](figures/svg/),
with English labels already applied.

---

## Reading the book

| File | What it is |
|---|---|
| [`BOOK.md`](BOOK.md) | The whole book in one document |
| [`chapters/`](chapters) | One file per chapter, for reading and diffing |
| [`INDEX.md`](INDEX.md) | Where each named concept is discussed |
| [`glossary.md`](glossary.md) | Every term, Chinese original against the English rendering |
| [`references.md`](references.md) | The consolidated reference list, graded by provenance |
| [`TRANSLATION.md`](TRANSLATION.md) | How the English edition was made from the Chinese serial |
| [`figures/`](figures) | The 54 figures, as PNG for reading and SVG for editing |

---

## Building the book

Four scripts; only the figure renderer needs a third-party package
(`cairosvg`), the rest are plain Python:

```
python3 build/make_book.py        # chapters/ -> BOOK.md
python3 build/make_index.py       # chapters/ -> INDEX.md
python3 build/build_book.py       # chapters/ -> book.html + book.epub
python3 build/render_figures.py   # figures/svg/*.svg -> figures/*.png (needs cairosvg)
```

`build/check_figures.py` verifies the committed figures are structurally
consistent with their SVG sources; CI runs it instead of re-rendering,
because PNG bytes depend on the cairo version and fonts of the machine
that rendered them.

`book.html` is a single self-contained file with every figure inlined as
base64, styled for reading on screen and for printing to PDF from a browser.
`book.epub` is an EPUB 3 with one XHTML file per chapter and the figures
inside the archive, for reading on a phone or an e-reader.

Both are build products and are not committed. To publish them, attach them
to a GitHub Release.

---

## About the author

Z. Adams is a process engineer with about twenty years in the chemical
industry, working on mechanistic models and industrial software.

The series was written in Chinese and serialised on WeChat. The English
edition was translated and reorganised as a single book. The credibility of
the book rests on the sourcing convention above rather than on anything
said here: every citation was checked against the publisher's record, and
every framework the book introduces is marked as the author's own synthesis
rather than as an established result.

---

## Provenance and disclosure

The Chinese serial edition was written with AI assistance. Every citation was
checked against the publisher's record by hand; every framework that the book
introduces is marked as the author's synthesis rather than as established
result. The English edition was translated with the same level of scrutiny:
no claim was carried across without checking it against the Chinese source.

The translation was deliberately not a sentence-by-sentence rendering. See
[`TRANSLATION.md`](TRANSLATION.md) for what was kept verbatim, what was
adapted, and which stylistic habits were removed on purpose.

---

## Licence

Content is released under
[CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/).
You may read it, quote it with attribution, and link to it. You may copy
and redistribute it verbatim for non-commercial purposes with attribution;
the ND term means adapted versions — including translations — may not be
shared, and commercial use requires permission.

The full legal code is in [`LICENSE`](LICENSE).

## How to cite

```
Adams, Z. Process Digital Twins: What They Are, How They Break, and What
It Costs to Build One. Version 0.2.0, 2026. https://github.com/yfeng-adams/Process-digital-twin-handbook
```

A machine-readable `CITATION.cff` is included. Individual chapters are
numbered and can be cited separately (e.g. "Ch. 8, §8.3").

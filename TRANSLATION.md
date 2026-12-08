# Translation notes

The Chinese edition was serialised on WeChat as fifteen separate posts. This
repository is the English edition, reorganised as one continuous book. The
translation is not a mechanical rendering, and this file says exactly what
was changed and why.

## What was kept verbatim

- **Every technical claim, formula, number and citation.** Where the Chinese
  cites a paper with a DOI, the English gives the same DOI. Where the Chinese
  says a figure is consensus rather than verified, the English says the same.
- **Every judgement.** If the Chinese argues that picking the wrong
  thermodynamic method wastes the whole flowsheet, the English argues it with
  the same force and the same example (SRK on an alcohol–water azeotrope).
- **Every specific.** Tag numbers, plant capacities, a temperature
  differential that moves a hotspot by tens of degrees, a lag of twenty
  minutes between a feed change and the column top. These are the parts of
  the book that make it credible, and they are not paraphrased.

## What was adapted

*The first column quotes the Chinese serial verbatim, which is why it is in
Chinese.*

| Chinese | English | Reason |
|---|---|---|
| 第 N 篇 / 第 N/15 篇 | Chapter N | The serial framing is meaningless in a book. |
| 欢迎在评论区交流 | *(removed)* | A call to action for a feed, not for a book. Where the question itself carried content, the question was kept and the call to comment was dropped. |
| 本系列 | this book | Self-reference to the series becomes self-reference to the book. |
| 见《前世今生》第四章 | see §1.4 | Cross-references are rewritten to the book's own numbering, which is stable across both editions. |
| 上篇 / 下篇 / 补篇一 | Chapter N | The twin-halves and supplement numbering is serial apparatus. The substance is kept. |
| 每篇末尾都有参考资料清单 | every chapter ends with a reference list | |

Chapter and section numbers are identical in both editions. Section 8.3 in
English is section 8.3 in Chinese, so a reader holding the WeChat version can
follow along.

## Stylistic notes

The Chinese edition carries a set of habits that read as formulaic once the
chapters are bound into one volume. The English was written to break them,
and the changes are worth stating because they affect the argument, not just
the tone.

**Chapter endings.** Each Chinese chapter closes with a raised key line and a
question to the reader. Bound together, fifteen chapters doing the same thing
becomes a drumbeat. In the English, a chapter closes on a concrete statement
of position — the kind that can be disagreed with — and the question to the
reader appears only where it carries content of its own.

**Metaphor.** The Chinese uses a small set of extended metaphors (the body and
its nerves and brain, the long march, the constitution). They are strong and
they recur, which is what makes them work in Chinese. In English they were
kept where they carry the argument and cut where they only decorate it. No
metaphor is introduced twice in the same chapter.

**Punctuation and rhythm.** The English deliberately breaks the rule of one
idea per paragraph in places, so that long technical passages read as
paragraphs rather than as a list of sentences. Section 8.3 is the clearest
example.

**Parallelism.** Where the Chinese builds three parallel clauses, the English
often drops to two. Rule of three is a strong default in generated English
prose and it makes a book sound as though it was assembled rather than
written.

## Naming

The title, chapter titles and the running metaphor of the book are working
translations, not settled ones. Where a term had more than one defensible
English rendering, the choice is recorded in [`glossary.md`](glossary.md) and
it is not necessarily final. Anyone who finds a better rendering should open
an issue or a pull request against the specific chapter; the glossary is the
place where the decision belongs.

### Which words are the author's own

The book coins a good deal of its own vocabulary, and in English a coinage
can pass for an established term unless the reader is told otherwise. The
glossary therefore marks every term that is a framing of this book rather
than usage in the field, with **[synthesis]**: `mechanistic technology`,
`data technology`, `micro twin`, `twin fidelity`, `the parameter long
march`, `the emergence sweep E0 to E4`, `the law of bottleneck migration`,
`autonomy grading L1 to L5`, `vital signs`, `the singularity sentinel`, and
the rest. Each is defined where it is introduced, so a reader who meets one
in the text can see what it is and where it came from.

Terms that are ordinary English, or established usage in the field, are not
marked: `digital twin`, `world model`, `mechanistic model`, `soft sensor`,
`shielding`, `swinging-door compression`, `detailed balance`, `exergy`,
`operando`, `Pearl's ladder of causation`, `autopoiesis`, `Goodhart's law`.

## Figures

The figures were drawn once, in Chinese, as editable SVG. The English
versions are the same drawings with the labels replaced, re-rendered to PNG
because an SVG rendered inline depends on the reader's installed fonts.
Sources are in [`figures/svg/`](figures/svg/).

Four English-specific adjustments were needed on top of the label swap:

- **Fitting.** A Chinese label occupies fewer em-widths than the English that
  replaces it, so a handful of English labels were wider than the panel they
  sit in. Any label that no longer fits is stepped down in size by the build
  script until it does, and the wording of the longest ones was shortened as
  well.
- **Marks.** The organicity scorecard in Chapter 12 is a graded table: a
  tick, a triangle and a cross carry the grade. The marks are kept, and the
  legend names them.
- **Punctuation.** The Chinese drawings use full-width brackets and colons,
  which the Latin font does not carry. They are half-width here, and the
  ballot cross is drawn as a plain multiplication sign so that it reads as a
  cross rather than as a box.
- **Placement.** A few labels were hidden under a panel in the Chinese
  drawing, because the Chinese label was short enough to fit underneath one.
  They are moved clear in the English version. The changes are listed in
  [`build/figure-label-positions.txt`](build/figure-label-positions.txt).

---

## Status

| Part | State |
|---|---|
| Preface | Translated |
| Ch. 1 to 15 | Translated in full, with every figure re-labelled in English |
| Glossary | 114 terms and 7 company-name renderings, Chinese original against the fixed English rendering, plus an abbreviation table |
| Figures | All 54 rendered as English-labelled SVG and PNG, no Chinese left, every label inside the panel it belongs to |
| References | Consolidated from the chapter lists into `references.md`, fully in English |

The Chinese sources of the book are not part of this repository. They are the
WeChat serial, and the Chinese edition is the published one.

# Preface — How to Read This Book

This book has fifteen chapters and five lines of argument. It answers three
questions: how big the whole thing is, what each chapter settles, and what
order to read it in.

![The reading map: five lines, fifteen chapters](../figures/guide-01.png)

## The shape of the book

Fifteen chapters, arranged along five lines. **Foundations** — what it is and
what it stands on. **Industry** — who is building it. **Technology** — how it
is actually made, from the electron up to the whole plant. **Worldview** — how
to think about it. **Futures** — where it goes, and what to do about it.

Nothing is announced in advance. When a chapter needs something established
earlier, it points back to the section rather than summarising it, so the
book reads forwards and backwards at the same time.

## The five lines, fifteen chapters

**Foundations (Ch. 1–3): concept, foundations, industry**

- **Ch. 1 — Before the Twin.** How process control, process simulation and
  plant data converged into something alive in the 2010s; how to tell a
  simulation from a twin; a definition of "process" with four parts.
- **Ch. 2 — The Lay of the Land.** The basic unit of a twin (physical object
  x model x data channel x synchronisation); where time comes from; fluid
  mechanics as the two-way bridge, with turbulence as the fluid's version of
  a reduced-order model; the five foundations of chemical process technology
  not yet expanded, and the seven physical domains not yet touched.
- **Ch. 3 — The Industry Map.** What the overseas and Chinese vendors each
  build, as a vendor-by-product-layer matrix; the acquisition lineage
  (PRO/II now inside AVEVA, AspenTech now under Emerson). Facts only, no
  scorecards.

**Technology (Ch. 4–9): the technology itself, from the electron to the
plant.** Chapters 4 and 5 are the two halves of a twin: the half that makes
it compute accurately and dares to extrapolate, and the half that makes it
keep up with the plant and stay visible.

- **Ch. 4 — Mechanistic Technology.** Forty years of argument over
  sequential modular versus equation-oriented solvers; the thermodynamic floor
  underneath (get the method wrong and the whole flowsheet is wasted); the
  four pieces of kit that bring a heavy model into the real-time loop.
- **Ch. 5 — Data Technology.** Acquisition and lossy compression; governance
  and contextualisation as the real battleground; soft sensors and Kalman
  filtering; data debt that is harder to pay back than technical debt.
- **Ch. 6 — Data-Driven Modelling.** Modelling without equations: feature
  engineering carries the domain knowledge, tree models still own tabular
  data, reinforcement learning and offline RL. Inside the interpolation range
  these are tools; outside it they fail silently.
- **Ch. 7 — Quantum Chemistry.** The deepest foundation of the stack: the
  four roles it plays, the five blocks of its landscape, the six industrial
  scenarios where it pays, and machine-learning potentials pulling quantum
  accuracy towards the online loop.

- **Ch. 8 — Reaction Kinetics and the Three Transports.** The waist and the
  heart of the parameter long march; kinetics as the heart without being the
  core; four layers of coupling between chemistry and transport; and the fact
  that the accuracy bottleneck of a reactor twin usually sits in the transport
  field, not in the chemistry.
- **Ch. 9 — Micro-Twins.** A micro twin is not a shrunken macro twin: at the
  molecular scale the basic unit dissolves into a distribution. Nested
  multi-scale structure; the bottleneck is observation, not compute, with
  operando as the molecular-level DCS.

**Imagination (Ch. 10)**

- **Ch. 10 — World Models.** The twin is a world model held on a leash; the
  world model is the twin with the leash off. Two bloodlines — the Dreamer
  family and the generative family — and four problems that have no clean
  answer yet.

**Worldview (Ch. 11–13)**

- **Ch. 11 — A Worldview for Twins.** Accuracy does not add up across units;
  emergence and reflexivity; mechanism errors carry an identity while
  statistical errors stay anonymous; Pearl's ladder of causation maps onto
  data-driven modelling, mechanistic models and world models; and the
  commercial loop, which breaks in different places than the technical one.

- **Ch. 12 — Emergence and Organicity.** What the emergence debate in large
  models does and does not say about artificial general intelligence (AGI); a
  five-layer test for emergence in a twin's own world; a scorecard for asking
  whether a twin is alive; and running a twin the way you would run an
  organism, by its vital signs.
- **Ch. 13 — The Constitution of Statistics.** Is chemistry reducible to
  physics (Dirac against Anderson); Onsager's unification of the three
  transports and the reaction; why every rate an engineer reports is an
  ensemble average; and why "AI cracked the Navier–Stokes equations" is a
  misreport — acceleration is not proof.

**Futures (Ch. 14–15): rehearsal and contingency**

- **Ch. 14 — Three Futures.** Coordinates for three waves of delivery; three
  channels through which AGI spills over; three stages of the world model; the
  blueprint for an agent twin (four-layer runtime, three-party division of
  labour, L1–L5 progressive assembly); three scenarios with their built-in
  risks; five bottlenecks that behave as direction selectors; and the
  observation signals worth watching.
- **Ch. 15 — Special: If Navier–Stokes Were Solved.** A 157-page document
  signed "OPENAI" claiming a finite-time blowup sits on the table. Instead of
  judging it, this chapter rehearses four branches — smoothness proved,
  blowup proved, still open, proved by AI — and sets out three signals you
  can check yourself.

## Three ways through

- **Straight through** (about 42,000 words). Ch. 1 → 15. The book moves
  concept → foundations → industry → technology → imagination → worldview →
  futures.
- **Process engineer** — 1 → 2 → 4 → 5 → 8 → 14. The discriminators, the
  foundations, the substance of mechanism, data and kinetics, and the closing
  scenarios.
- **Manager** — 1 → 3 → 11 → 14 → 15. What the technology is, who is building
  it, why the commercial loop breaks differently from the technical one, and
  the signals worth watching.
- **Software or data engineer** — 5 → 6 → 2 → 10 → 14. Data technology, data
  modelling, the basic unit, world models, and the coordinates of what comes
  next.

## On how the book argues

The way the book is written is part of what it argues. Every chapter ends
with a reference list in which each entry is graded — publisher-verified,
community consensus, or the author's own synthesis — and every framework the
book introduces is marked, in the text, as a judgement rather than a result.

You do not have to take it on trust. Chapter 14 says it plainly: when a
framework stops explaining the reality in front of you, repair the framework
before you repair the data.

Which line you enter on depends on where you are standing today.

# Process Digital Twins

**What they are, how they break, and what it costs to build one.**

A practitioner's book in fifteen chapters, written from twenty years on
the process side of the chemical industry. Originally serialised in
Chinese on WeChat; this file is the continuous English edition, one
book rather than a feed of posts.

Z. Adams

---

A glossary of the terms used in this book, with the Chinese original against the English rendering, is in [glossary.md](glossary.md). An index of where each named concept is discussed is in [INDEX.md](INDEX.md).

## Contents

- [Preface — How to Read This Book](#preface--how-to-read-this-book)
- [Chapter 1 — Before the Twin: Three Strata That Converged into a Living Model](#chapter-1--before-the-twin-three-strata-that-converged-into-a-living-model)
- [Chapter 2 — The Lay of the Land: Basic Unit, Time, the Two-Way Bridge, and the Territory We Have Not Touched](#chapter-2--the-lay-of-the-land-basic-unit-time-the-two-way-bridge-and-the-territory-we-have-not-touched)
- [Chapter 3 — The Industry Map: Product Portfolios and the Acquisition Lineage of the Major Vendors (as of 2026-09)](#chapter-3--the-industry-map-product-portfolios-and-the-acquisition-lineage-of-the-major-vendors-as-of-2026-09)
- [Chapter 4 — Mechanistic Technology](#chapter-4--mechanistic-technology)
- [Chapter 5 — Data Technology](#chapter-5--data-technology)
- [Chapter 6 — Supplement I: Data-Driven Modelling](#chapter-6--supplement-i-data-driven-modelling)
- [Chapter 7 — Supplement II: Quantum Chemistry, the Deepest Foundation](#chapter-7--supplement-ii-quantum-chemistry-the-deepest-foundation)
- [Chapter 8 — Supplement III: Reaction Kinetics and the Three Transports](#chapter-8--supplement-iii-reaction-kinetics-and-the-three-transports)
- [Chapter 9 — Micro-Twins: From Ensemble Observation to Nested Evolution](#chapter-9--micro-twins-from-ensemble-observation-to-nested-evolution)
- [Chapter 10 — World Models: The Twin That Can Imagine](#chapter-10--world-models-the-twin-that-can-imagine)
- [Chapter 11 — A Worldview for Twins: Individual, Emergence, Truth, Ecology](#chapter-11--a-worldview-for-twins-individual-emergence-truth-ecology)
- [Chapter 12 — Emergence and Organicity: LLMs Hold Up a Mirror to the Twin](#chapter-12--emergence-and-organicity-llms-hold-up-a-mirror-to-the-twin)
- [Chapter 13 — The Constitution of Statistics: One Language, Three Bridges](#chapter-13--the-constitution-of-statistics-one-language-three-bridges)
- [Chapter 14 — Three Futures for Process Digital Twins](#chapter-14--three-futures-for-process-digital-twins)
- [Chapter 15 — Special: If Navier–Stokes Were Solved](#chapter-15--special-if-navierstokes-were-solved)

---

# Preface — How to Read This Book

This book has fifteen chapters and five lines of argument. It answers three
questions: how big the whole thing is, what each chapter settles, and what
order to read it in.

![The reading map: five lines, fifteen chapters](figures/guide-01.png)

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

---

# Chapter 1 — Before the Twin: Three Strata That Converged into a Living Model

> From offline simulation to a bidirectional closed loop: a convergence of the
> physical and the virtual that took decades. This chapter excavates the
> strata underneath the term "process digital twin" and answers four
> professional questions. How is a twin different from a simulation? How does
> the argument between mechanism and data end? What actually makes a twin
> more accurate? And where does it go from here?

![Figure 1.1 — Three technical strands converge into a living twin](figures/core-01.png)

## 1.1 Introduction

Treat a process digital twin as a site to be excavated and one thing becomes
clear at once. It was never dug out on a particular day as a single finished
object. It is the product of three strata that accumulated over decades and
finally converged in the 2010s.

The first stratum is process control, from the PID controller through to the
DCS, where closed-loop control first took shape. The second is process
simulation, from offline steady-state calculation to dynamic modelling. The
third is real-time data, from the DCS historian through to OPC UA and the
industrial internet of things.

No one of them is enough. Only when live data is dense enough, computing is
strong enough, and the model is accurate enough do the three meet, and only
then does "digital twin" stop being a word and become an engineering object
that runs.

What this chapter does is dig down through the three strata, sort out the
history of the process digital twin, and settle four questions properly:
what separates virtual simulation from a process twin; how the argument
between mechanism and data comes out; which technologies actually make a twin
more accurate; and where the whole thing is heading.

The word "process" needs settling first. The earliest technical treatise
on the craft in China, the *Kaogong ji* (the "Record of
Crafts", part of the *Zhou li*, Warring States period), puts it this way:
"Heaven has its season. Earth has its qi. The material has its beauty. The
craftsman has his skill. Bring these four together, and good work can be
made." Note that the craftsman's skill stands alongside the season, the
ground and the material. Process was never purely technical from the start;
it was always a system combining technique, natural conditions and materials.
The same text adds: "The knowing one creates the object; the skilled one
describes it and keeps it." Process has always carried both senses, making
and preserving.

Carried into today's chemical engineering, "process" (chemical process
technology) is therefore a four-part thing. The **mechanism**, which is the
scientific core: kinetics, thermodynamics, transport principles. The
**engineering solution**: route selection, unit configuration, the parameter
window. The **rules of thumb**: the know-how that mechanism cannot produce,
such as start-up and shutdown sequencing, how to avoid coking, when to
regenerate a catalyst. And the **operating discipline**: interlocks, standard
operating procedures, alarm limits, all of which are institutional artefacts
rather than physics.

Mechanism is necessary but not sufficient. The same mechanism supports
several process routes (fixed bed, fluidised bed, slurry bed), and the
operating window is a product of the mechanism's ceiling, a safety factor and
an empirical correction. It is never handed to you by the mechanism alone.

Throughout this book, "process" is used in that wide sense. A twin has to
mirror more than mechanistic behaviour; it has to carry the experience and
the discipline as well. That is exactly where data-driven modelling and the
codification of experience earn their place.

## 1.2 Excavating the strata: the prehistory of three threads

### 1.2.1 Stratum one: process control, where the loop began

The gene for the closed loop is buried in process control.

From the 1940s the PID controller turned the logic of measure, compare and
adjust into something an engineer could build. In the mid-1970s the
**distributed control system** (DCS), typified by the Honeywell TDC 2000
(1975), unified distributed field control with centralised supervision, while
**SCADA (supervisory control and data acquisition)** carried data acquisition
and remote monitoring over a much wider area.

The inheritance that matters from this layer is the engineering paradigm of
closed-loop control: the system stops merely watching and starts
watching, judging and adjusting. What it judged by, though, was almost
entirely human experience and pre-set logic, with no model involved. This is
the control layer in embryo.

### 1.2.2 Stratum two: process simulation, the brain that could compute

The second stratum gave the process a brain that could compute.

In the 1970s programs such as PRO/II freed chemical flowsheets from hand
calculation of material and energy balances. In the 1980s Aspen Plus became
the reference point for steady-state flowsheet simulation. From the 1990s
tools such as gPROMS brought equation-based dynamic simulation and system
optimisation into engineering practice. The discrete-event branch started
early too, but most of the tools now in use are late arrivals: FlexSim (the
company was founded in 1993), AnyLogic (first release in 2000), Simio
(platform released in 2009), serving production logistics, supply chains and
discrete manufacturing.

What characterises this layer is offline, steady-state, design-time work.
Simulation answers "what if I design it this way". Accuracy comes first, so
the model can be heavy and heavily idealised, because it does not have to
keep up with anything and it does not have to grip the real plant in both
directions. This is the model layer in embryo, and the starting point of
the distinction drawn in §1.3.

### 1.2.3 Stratum three: real-time data, the nerves that could feel

The third stratum decides whether the twin is alive at all.

The DCS historian was the first thing to make operating data traceable
after the fact. OPC (OLE for Process Control), appearing in 1996, unified
the data interfaces. OPC UA in 2008 took it further, standardising semantics
across platforms and across vendors. Through the 2010s the industrial
internet of things, edge computing and the cloud made it possible for
sensors to stream continuously into central systems.

This layer gave the process a nervous system. Temperature, pressure,
vibration, flow, and the rest could for the first time flow into a
computing system at a steady beat of seconds or fractions of seconds. This
is the sensing layer in embryo.

### 1.2.4 Convergence: why "twin" only became true in the 2010s

The term "digital twin" is generally traced to the early 2000s, and most
often to Michael Grieves' writing on product lifecycle management at the
University of Michigan around 2003, with wider currency coming from NASA's
work on spacecraft.

Having a word is not the same as having a working thing. What actually
carried the process digital twin from concept to plant floor was the
convergence of the three strata: live data dense enough (IIoT), computing
strong enough (cloud and edge), and a model both accurate and fast enough
(mechanism and data together, solved online). The moment all three were
present, the virtual mirror could for the first time be alive in real time
and act back on the physical world.

## 1.3 The decisive divide: simulation is not a twin

This is the pair of concepts that gets confused most often in technical
discussion, and the one that most needs sorting out. The conclusion first:
simulation is the twin's ancestor and its subset. A twin takes simulation and
adds three things on top: real-time data driving it, a bidirectional closed
loop, and the ability to be computed online.

| Dimension | Virtual simulation | Process digital twin |
|---|---|---|
| Purpose | A tool for design, analysis, verification, training | A real-time mirror and decision system for the running plant |
| In time | Mostly offline, or replaying historical data | Real time or near real time, continuously online |
| Data source | Design parameters, historical data, assumed conditions | Live sensor data plus model state |
| Relation to the physical world | One-way, loosely coupled (a "shadow") | Two-way, tightly coupled (alive; it can control back) |
| Constraint on the model | Accuracy first; heavy and idealised are acceptable | Accuracy and speed, and it has to be computable online |
| The question it answers | "How should it be?" (design-time what-if) | "What is happening, what will happen, and what should I do?" (operating time) |
| Typical use | New process design, line layout, operator training | Monitoring, prediction, online optimisation, predictive maintenance |

![Figure 1.2 — Simulation and twin: the direction of coupling](figures/core-02.png)

Three differences are worth pulling out.

**The time axis.** Simulation mostly happens beforehand: designing a column,
laying out a line, training an operator. A twin happens during operation.
The plant is running, and the twin breathes with it, aligned second by
second.

**The direction of coupling.** Simulation is read-only with respect to the
physical world. Change the model and it recalculates; change the plant and
it does not follow unless someone updates it by hand. A twin reads and
writes. When the plant changes the mirror syncs immediately, and the
instructions the model produces can travel back the same way, to a valve or
a setpoint.

**The constraint on the model.** Because simulation has no real-time
requirement, a simulation model can be very heavy, a full-plant
three-dimensional computational fluid dynamics (CFD) case if you like. A
twin model has to be computable online, producing answers within seconds or
fractions of a second, so it
usually needs reduction, a surrogate, or a blend of mechanism and data.
That is the hardest engineering problem in twin modelling, and §1.6 takes it
up properly.

An example. Take one continuous stirred reactor. In the design phase an
engineer uses Aspen Plus for steady-state material and energy balances, to
fix the feed ratio and the heat-transfer area. That is simulation: at that
point the plant is either not built or not running. Once it is running, a
twin takes live DCS data, estimates the reactor temperature and conversion
every second, forecasts the product quality thirty minutes ahead, and
proposes feed and cooling adjustments when the forecast drifts. That is a
twin. The first happens on paper; the second happens inside the plant. The
first can be slow and heavy; the second has to be fast enough to keep the
plant's rhythm.

So simulation is the sandbox of design time and a twin is the living mirror
of running time. The first supplies the second with its model core; the
second supplies the first with live blood.

## 1.4 Anatomy of the architecture: what makes up a living thing

Strip away the narrative and the engineering implementation of a process
digital twin usually lands on four layers. The body, the nerves, the brain
and the face make them easy to keep track of.

- **Physical equipment layer (the body).** Sensors, PLCs, the DCS,
  actuators. Acquires data and executes instructions. It is the only
  physical interface between the twin and the plant.
- **Data interaction and integration layer (the nerves).** Acquires,
  transmits, cleans and stores data, and connects to enterprise systems such
  as ERP and MES. Typical components include protocols such as OPC UA and
  MQTT, middleware such as InfluxDB (time series), Kafka (message queue) and
  Redis (cache), and the interfaces into enterprise systems.
- **Core compute and model layer (the brain).** Simulation, analysis and
  prediction. This is where the value of a twin lives. It holds process
  simulation and mechanistic modelling platforms (Aspen Plus, gPROMS),
  discrete-event simulation (Simio, AnyLogic), AI frameworks (XGBoost, LSTM),
  multiphysics modelling languages (Modelica), and engines that fuse
  mechanism with data.
- **Visualisation and interaction layer (the face).** 3D engines and
  visualisation platforms such as Unity and Unreal, turning model state and
  decisions into three-dimensional scenes, dashboards and reports that a
  person can read.

![Figure 1.3 — The four-layer software architecture of a process digital twin](figures/core-03.png)

All four are needed, and the weighting between them is often got wrong.
Visualisation is the face, and it matters: it is the interface between
person and machine, and the window through which the value of a twin becomes
visible. But it presents; it does not produce intelligence. What decides
whether a twin is clever is the middle two layers, and above all the model
layer, which has to be computable online. A system that makes the face
beautiful while ignoring the brain and the nerves has put a three-dimensional
costume on a simulation or a monitoring system. It is not a twin.

## 1.5 Where accuracy comes from: how microscopic mechanism feeds the twin

People often ask whether reaction kinetics software and quantum chemistry
software count as part of a twin.

Strictly speaking they do not. They are offline scientific computing tools
that handle idealised beaker-scale problems. They contain no equipment
dimensions and no control logic, and they do not touch live data. They are
nevertheless the bedrock without which a high-accuracy twin cannot be built,
and the relationship is closer to that of a genome to an organism.

- **Quantum chemistry** (Gaussian, VASP and the rest) works at the level of
  electrons to compute molecular structure, reaction paths and activation
  energies. It answers why a reaction can happen at all and what the limiting
  efficiency is.
- **Reaction kinetics** (Chemkin, Cantera and the rest) builds reaction
  mechanism networks on top of that and computes macroscopic rates. It
  answers how fast the reaction is at a given temperature and pressure.

A twin does not run these packages in real time. That would be far too slow
and far too complicated, and for an industrialised reaction the underlying
data has been settled long ago. What a twin does is inherit: it reads the
rate constants and activation energies those tools produced, packs them into
a reactor unit model, adds the real equipment dimensions, feed fluctuations
and heat-transfer conditions, and computes what the conversion in an
industrial reactor is doing at this moment and where it is heading over the
next hour.

There is an engineering detail here that is often overlooked, and it is how
microscopic mechanism gets translated into an industrial model. Quantum
chemistry hands you a set of elementary reactions and their activation
energies; the industrial reactor runs lumped macroscopic kinetics. The
engineer has to reduce and lump: fold hundreds of elementary reactions into a
handful of apparent reactions, fit their rate constants in Arrhenius form,
and then regress against experimental data to correct them. This step sets
the accuracy of the twin's foundation. If the foundation is off, no amount
of careful online correction upstream will recover it; if the foundation
holds, the twin has a chance of being trusted. (How this lumping is made to
work under a real-time constraint is taken up in §1.6.4.)

What emerges is a multi-scale pyramid: quantum chemistry sourcing at the
bottom, reaction kinetics translating in the middle, the process twin
applying at the top. Microscopic mechanism is reduced in dimension and scaled
up to industrial size, and that is where a twin's credibility comes from.

![Figure 1.4 — The multi-scale pyramid: microscopic mechanism scaled up to industrial size](figures/core-04.png)

## 1.6 Real time against accuracy: how a twin claims both

### 1.6.1 First premise to drop: a twin is not a more accurate simulation

There is one misreading that runs through most of this. A simulation is
built to push accuracy as far as it will go; it is not time-sensitive and it
can run for hours. A twin has to be both real time and accurate. The two
appear to collide on compute: the more accurate and the more detailed the
model, the slower it computes and the harder real time becomes to hold.

The way out is to notice that the two are optimising different things. A
simulation optimises accuracy, full stop. A twin optimises decision value
under a real-time constraint. Different objective functions mean this is not
a zero-sum trade of accuracy against speed. It is a different accuracy
target together with a different means of reaching it. A twin never tries to
be more accurate than a simulation. It tries to be accurate enough, within
seconds, to support the decision in front of it.

### 1.6.2 The six keys to resolving it

**Grade the accuracy by decision variable.** Do not chase point accuracy on
the whole state vector. Guarantee the decision variables (conversion,
temperature, remaining life) and leave the thousands of internal
intermediates at whatever fidelity they need.

**Surrogates and reduced-order models.** Offline, run a high-fidelity model
over many operating conditions, build a data set, and train a fast
surrogate (a neural network, a response surface, Kriging) that is called
online. Several orders of magnitude faster, with a controllable loss of
accuracy.

**Split online from offline.** Run a light model online to hold the real
time; run high-fidelity models in the cloud or overnight for parameter
identification and calibration, and feed the better answer back to the
online model periodically. Real time is guaranteed by the light model,
accuracy is backstopped by the background calculation.

**Data assimilation and online correction (the most important of the six).**
The model on its own may be mediocre. As long as live sensor data keeps
pulling it back (Kalman filtering, particle filtering, soft sensors), the
whole is accurate. A twin's accuracy comes from model plus data correction
taken together, not from the model alone.

**Blend mechanism and data.** A mechanistic model has a tractable compute
load (far below full-physics CFD) and keeps the physics; a data model is
extremely fast online and picks up the residual. Each covers what the other
is bad at.

**Make the solver faster.** GPUs, operator learning (DeepONet and the rest,
still at the research edge), physics-informed neural networks, precomputed
lookup tables. Speed up the solution itself.

![Figure 1.5 — Resolving real time against accuracy: offline precision, online speed, data correction](figures/core-07.png)

### 1.6.3 Redefining "accuracy"

Accuracy for a twin is three things at once: it holds for the decision
variables rather than for the whole state, it holds in a statistical sense
rather than point by point, and it comes with an uncertainty interval that
says how far to trust it and how much. Accuracy you can put a confidence on
is worth more to an engineering decision than accuracy that pretends to be
infinitely precise.

### 1.6.4 Back to mechanism: how quantum chemistry and kinetics enter the twin

Chapter 4 explained why a twin inherits parameters. This section covers how
that works under a real-time constraint. The principle is one line:
microscopic mechanism does not enter the online real-time loop. It travels a
pipeline of freeze offline, solve a compact model online, identify
parameters online.

**Freeze offline.** As in Chapter 4, quantum chemistry and kinetics lump
hundreds of elementary reactions into parametric macroscopic kinetics
(power-law or Arrhenius) during design. This step is heavy, but it runs
offline and does not compete for real-time compute.

**Solve a compact model online.** Online, only the lumped macroscopic ODE is
solved (tens of variables, milliseconds to seconds), rather than thousands
of elementary reactions. Real time comes from making the model compact.

**Separate the time scales.** Microscopic reactions are fast (nanoseconds to
milliseconds), macroscopic engineering processes are slow (minutes to hours).
The lumped macroscopic model describes the slow process; the microscopic
part enters only as parameters and is never solved online.

**Identify parameters online.** Parameters drift (catalyst deactivation,
operating conditions moving). Live measurements are used online to update
the key parameters, such as the catalyst activity coefficient, so that the
compact model keeps tracking reality. Accuracy comes from inherited
parameters offline, corrected online.

Quantum chemistry and kinetics therefore do not enter a twin by being run
in real time. They enter by being frozen offline into a compact model that
solves in milliseconds, and then being kept in touch with reality by online
parameter identification. That is exactly what §1.6.2 describes: microscopic
mechanism gets into a twin because the pipeline makes it fit.

## 1.7 The argument between mechanism and data

This is the most consequential and most useful argument in the whole of
industrial digitisation. It is not about who is right. It is about which class
of model to use at which conditions and at which level of risk.

The trade-off between the two camps fits in one table.

| Dimension | Mechanistic (white box, grey box) | Data-driven (black box) |
|---|---|---|
| Basis of the model | Physical and chemical law | Learning from data (XGBoost, LSTM, deep networks) |
| Interpretability | Strong; traceable to physical quantities | Weak; a black box |
| Extrapolation | Robust; physics guarantees it | Weak; fails outside the training distribution |
| Cost to build | High; parameters are hard to obtain | Low; quick to get going |
| Demand for data | Works with small samples | Strong dependence on data quality and coverage |
| Best suited to | Safety-critical and extreme conditions | Data-rich, fast-iteration settings |

The argument usually comes down to two real grievances. The mechanistic camp
worries that the black box fails exactly when things start going wrong. The
data camp complains that mechanistic models cannot be afforded and their
parameters cannot be obtained.

Consider a specific case. Conversion in a catalytic unit drifts slowly
downward. A data-driven model can produce "reduce the load" in short order,
but it cannot say why, and it is not prepared to extrapolate into conditions
outside the historical distribution. A mechanistic model can work backwards
from the live data to a catalyst activity coefficient that has fallen by
about 15%, put the finger on deactivation as the cause, and schedule
regeneration accordingly. The disagreement between them is not over who is
more accurate. It is over who is willing to judge in territory they have not
seen, and that is precisely why mechanism is not replaceable in
safety-critical work.

The argument ends in fusion, not in a choice between two camps. The industry
is moving towards hybrid modelling. Mechanism sets the structure and data
lifts the accuracy: the mechanism guarantees physical consistency and bounds
the extrapolation, and the data fits the residual and compensates for
dynamics the model does not describe. Physics-informed neural networks put
conservation laws and constitutive relations into the loss function, so the
network learns physics and generalises as well as it fits. Mechanism and AI
accelerate each other: AI provides surrogates and speed-ups for mechanism,
and mechanism puts guardrails around AI. And every judgement the model makes
stays traceable to a physical quantity or a piece of data, so it can be
audited.

For practitioners, the rule of thumb is short. Safety-critical or extreme
conditions, lead with mechanism. Data-rich, fast-iteration work, lead with
data. Everything in between, blend them.

## 1.8 The route to precision: a checklist for making a twin more accurate

The ceiling on what a living twin is worth is set by how closely it tracks
the plant. Making a twin more accurate is one engineering chain with five
links: model, data, loop, algorithms and compute. These are not five
separate workstreams but a loop that keeps turning.

**Model.** Finer intrinsic kinetics, coming from quantum chemistry and
experimental regression. Coupling across physics, so that flow, heat,
reaction and mechanics are solved together. CFD with mechanism in the
critical equipment, where the high-fidelity model earns its keep.
Multi-scale modelling, so that time and space scales connect.

**Data.** Sensing that is both precise and redundant, with key variables
measured twice. Soft sensors, estimating variables that are hard or
impossible to measure from ones that are easy. Fusion across sources:
sensors plus MES plus ERP plus laboratory assays. And data governance:
quality, time alignment, missing values and outliers. If the ground is not
sound, accuracy is not worth discussing.

**Online identification and correction**, which is what separates a twin from
a static simulation. Parameter identification and online parameter
estimation. State estimation: Kalman filtering, unscented and particle
filtering, to separate measurement noise from model error. Online
correction of the model and analysis of its residuals. And continuous
assessment of twin fidelity, quantifying the gap between twin and plant over
time.

**Algorithms.** Uncertainty quantification (Bayesian, or ensembles), so that
predictions carry a confidence interval. Physics-informed networks and
hybrid modelling. Reduced-order surrogates, squeezing a heavy model down to
something computable online. Online optimisation such as model predictive
control (MPC), and what-if rehearsals.

**Compute.** Edge and cloud working together, with the fast work at the edge
and the heavy work in the cloud. Real-time solvers. Operator learning and
industrial foundation models, which are worth following but are still early.

![Figure 1.6 — Making a twin more accurate: five parts, continuously meshed](figures/core-05.png)

The loop works like this. Data drives online identification, which updates
the model parameters. The model predicts, and the residual triggers a data
check and a model correction. The optimisation result becomes a new operating
instruction, which goes back to the physical world. The faster and steadier
the loop turns, the more like the plant the twin is and the more trustworthy
it becomes. The engineering measure of the loop is twin fidelity, and it is
not something you accept once at handover. It is a health sign that has to
be watched for years.

A twin's accuracy does not come from a bigger model. It comes from the
continuous meshing of model, data and online correction.

## 1.9 After the present: where the process twin goes next

Digging down through the strata, the unfinished ones run in five directions.

**Scale.** From a twin of one unit, to the whole flowsheet or the whole
plant, and on to the supply chain or the park. The boundary keeps moving
outwards.

**Autonomy.** From decision support, to a human in the loop who approves the
critical instructions, to controlled autonomous optimisation and autonomous
operation. Trust and auditability are the gate here: how autonomous a system
may be depends on how far its model can be explained and where its safety
boundary lies.

**Models.** Mechanism and data fused deeply, towards a trustworthy,
explainable, auditable grey box rather than a pure black box or a pure
white one.

**Paradigm.** Digital twins joined by the digital thread and by twin
factories, connecting design, manufacture, operation and maintenance across
the whole lifecycle, with industrial foundation models injected as prior
knowledge, which is worth doing carefully and is still early.

**Capability.** From seeing, to anticipating, to intervening, and on towards
production lines that diagnose themselves, optimise themselves and evolve.

![Figure 1.7 — The future of process digital twins: five directions](figures/core-06.png)

One organisational point runs through all of it. A twin is not a one-off IT
delivery. It is an asset that has to be operated, because the model drifts
as the process evolves and needs years of data governance and model
maintenance to stay honest. That is what makes people who understand
process, data and software at the same time the real bottleneck and the real
barrier.

## 1.10 Closing the file

Stack the three strata together and the prehistory of the process digital
twin comes down to one sentence. Control gave it a closed loop in embryo,
simulation gave it a brain that could compute, live data gave it nerves that
could feel, and where the three met it was alive for the first time.

For a practitioner this puts us in two roles at once. We are the excavators
of this site: read the strata properly, and the confusion between simulation
and twin, or between white box and black box, will not carry us off course.
And we are the engineers who keep digging, looking for the point between
mechanism and data where the result is both trustworthy and efficient.

## Chapter references

*The historical anchors in this chapter come from the following public
sources (retrieved 2026-09-10). Where a date is given as "around", "late" or
"the 1960s-70s", it is a consensus figure in the industry rather than a
single dated source.*

1. OPC Foundation: OPC Classic technology page ("In 2008, the OPC Foundation
   released OPC Unified Architecture"), OPC UA technology page ("released in
   2008"), official historical documentation PDF (OPC DA 1.0 specification
   published August 1996; first OPC UA working group meeting November 2003),
   opcfoundation.org
2. Ziegler J.G., Nichols N.B., "Optimum Settings for Automatic Controllers"
   (original paper, 1942; reprinted 1993 in *Journal of Dynamic Systems,
   Measurement, and Control*; Crossref, DOI 10.1115/1.2899060)
3. Raissi M., Perdikaris P., Karniadakis G.E., "Physics-informed neural
   networks...", *Journal of Computational Physics*, Vol. 378, 2019-02
   (Crossref, DOI 10.1016/j.jcp.2018.10.045; arXiv preprint 2017-11)
4. Dates of the discrete-event simulation tools (each vendor's own site):
   FlexSim company history (founded 1993; FlexSim 1.0 released February
   2003), flexsim.com; AnyLogic version timeline (AnyLogic 4.0 first
   released December 2000), anylogic.com; Simio site (platform released
   2009), simio.com
5. Consensus figures in the industry (primary sources not individually
   checked in this pass): Honeywell TDC 2000 (1975, often cited as the first
   commercial DCS; Yokogawa CENTUM released the same year), SCADA (the
   1960s-70s), PRO/II (the 1970s, SimSci), Aspen Plus (commercially released
   1982; the MIT ASPEN project started in 1976), gPROMS (from the 1990s,
   originating in the Imperial College Process Systems Engineering group; PSE
   incorporated in 1997)
6. Origin of the term "digital twin" (academic consensus): generally traced
   to Michael Grieves' product lifecycle management writing at the University
   of Michigan around 2003; the term "Digital Twin" itself is often linked to
   NASA's 2010 technology roadmap (John Vickers). The text uses "generally
   traced to" to leave room.
7. Philological note on "process" (added 2026-09-10): the "naming" passage
   in §1.1 quotes the *Kaogong ji* (part of the *Zhou li*, Warring States
   period): "Heaven has its season. Earth has its qi. The material has its
   beauty. The craftsman's skill. Bring these four together, and good work
   can be made" (verified against multiple sources). The four-part definition
   of process (mechanism, engineering solution, rules of thumb, operating
   discipline) is this book's own framing, not a borrowed one.

---

# Chapter 2 — The Lay of the Land: Basic Unit, Time, the Two-Way Bridge, and the Territory We Have Not Touched

> Before laying foundations, one neglected question comes first: what is the
> basic unit of a twin? Then three foundations. Where the time in kinetics
> comes from, with thermodynamics as its asymptote. Why fluid mechanics is
> the only two-way bridge in the chain. And which parts of chemical process
> technology, and which regions of the physical base, this book's twin has
> still not touched.

![Figure 2.1 — The basic unit of a twin: the four-part atom and the granularity spectrum](figures/foundations-01.png)

## 2.1 The basic unit of a twin: the four-part atom and the granularity spectrum

There is a great deal written about what a twin is, and very little about
the smallest indivisible unit of a twin. The question decides the
architecture: what atoms is a plant-wide twin built from?

The answer used here is that the basic unit of a twin is not a piece of
equipment. It is a four-part assembly: physical object, model, data channel
and synchronisation mechanism. With any one of the four missing, the unit
dies. An object without a model is a shadow. A model without an object is a
simulation. An object and a model without data is a specimen. Data without
synchronisation is a recording. This is the discrimination Chapter 1 opened
with (simulation is read-only, a twin reads and writes), pushed down from
the level of the system to the level of the unit.

The basic units stack along a granularity spectrum: a point twin (one soft
sensor), a component twin (a pump, a catalyst bed), an equipment twin (a
column, a reactor), a unit twin (a plant section), a plant twin, a supply
chain twin. Each level is the product of the four-part units below it, and
each level fails in its own way. A point fails by drifting, a piece of
equipment fails through its model, a plant section fails through its
coupling, a plant fails at its boundaries. Industry has in fact already
started legislating for the basic unit. The **Asset Administration Shell
(AAS)** is, in substance, a standardised container for the equipment-level
basic unit. It issues every item of equipment a digital passport, packaging
model, data and semantics into a portable atom. Whoever standardises the
basic unit first gets the ticket to composable twins.

## 2.2 Where time comes from: thermodynamics as the asymptote of kinetics

A reader has asked: if the essence of kinetics is thermodynamics, how do we
reconcile the fact that kinetics has time in it? The precise formulation is
that thermodynamics is the asymptote of kinetics as t goes to infinity, and
kinetics is thermodynamics unrolled in time.

Equilibrium thermodynamics (thermo-statics, if you want the more accurate
name) answers where the system goes and where it stops. There is no time in
it, only a permitted and forbidden set of transitions between states.
Kinetics answers how fast it gets there and by which route, and time is its
domain. The two meet at **detailed balance**, the state in which the
forward and reverse rates are equal. Transition state theory (TST) is the
semicolon between them: it prices the crossing of the barrier in the
currency of equilibrium (the partition function, the free energy), and then
counts how many crossings happen per unit time.

The consequence for process twins is direct. Steady-state simulation lives in
the thermodynamic world, the world without time. Dynamic simulation and
twins live in the kinetic world, the world with time. A twin's real-time
constraint is, in the end, the constraint of being locked onto the kinetic
time axis, and a balance calculation has no such axis. That is why real
time against accuracy is a twin's fate and a simulation's freedom (§1.6).
Time is hard currency in a twin. In a simulation it is not currency at all.

![Figure 2.2 — Where time comes from: the asymptote of steady-state simulation against the real-time axis of a twin](figures/foundations-02.png)

## 2.3 Fluid mechanics as the two-way bridge: molecules below, turbulence above

The lower half of the bridge is ready-made. Starting from the Boltzmann
equation, the Chapman-Enskog expansion gives the Navier–Stokes equations and
the microscopic expressions for the transport coefficients. The audit of the
map has to add the upper half: the Navier–Stokes equations are themselves
lumped a second time. Turbulence statistics (RANS, the Kolmogorov 1941
spectrum, LES with its subgrid models) is a lumping of the small eddies. A
turbulence model is the reduced-order model of the fluid. Structurally it
is exactly isomorphic to the lumping of reaction kinetics covered in
Chapter 8.

Fluid mechanics is therefore the only two-way bridge in the multi-scale
chain: it reaches down to molecular kinetic theory and up to turbulence
statistics. Molecules, then the continuum, then turbulence statistics; one
bridge, two directions. The engineering consequence follows just as
directly. In CFD-mechanism coupling (§1.8) the dominant error source is the
turbulence model rather than the mesh, because every layer of lumping
collects a translation tax, and the turbulence model is the layer with the
highest rate on the fluid side. It is also the largest single source of
uncertainty in a twin wherever fluids are involved.

## 2.4 The foundations not yet expanded: the other half of chemical process technology

Set against what the book has covered (quantum chemistry, kinetics,
thermodynamics, the three transports, fluid mechanics), five further
foundations of chemical process technology have so far been given a name or
a corner.

- **Separation engineering.** Distillation, absorption, extraction,
  adsorption, membrane separation: the other half of the chemical industry.
  Separation accounts for 40 to 50 per cent of the energy consumed by
  chemical plants, and distillation is the single largest energy unit. Its
  core is phase-equilibrium thermodynamics rather than kinetics (the
  foundation laid in Chapter 4), and sequence optimisation is the classic
  battleground of process systems engineering, which makes it the main
  ground for energy twins and carbon twins.
- **Process systems engineering (PSE).** Material and energy balances,
  process synthesis, heat-exchanger network integration (pinch analysis,
  Linnhoff in the 1970s and 80s), scheduling and supply-chain optimisation.
  It is the methodological parent of the plant-wide and park-wide twin, and
  the plant-wide twin is native to this ground.
- **Process safety.** HAZOP, LOPA, SIL rating, relief and explosion
  protection: the technical substrate under the responsibility system. A
  safety twin that quantifies risk online is one of the most underrated
  directions in the industry. SimTech PRA touches a corner of it, and the
  digitisation of HAZOP has barely begun.
- **Powders, granules and solids.** Particle size distributions,
  fluidisation, compaction: the daily reality of pharmaceuticals, catalysts
  and food. Powders do not obey the fluid mechanics that can be applied to
  them; discrete element methods are their computational base, and they are
  the discrete pole of the twin methodology.
- **Measurement and analytical chemistry (PAT).** Spectroscopy (NIR, Raman),
  chromatography and mass spectrometry, brought online. This is the physical
  foundation of soft sensing: the ceiling on what a soft sensor can achieve
  is set by the selectivity, the signal-to-noise ratio and the sampling speed
  of the analyser. The algorithm is only an amplifier.

## 2.5 Seven domains of the physical base we have not touched

| Domain | Representative content | What it means for a process twin |
|---|---|---|
| **Electrochemistry** | Electrolysis, electrocatalysis, fuel cells, lithium batteries; Butler-Volmer kinetics (the potential dimension of chemical kinetics) | The largest hot spot in new energy: electrolyser twins and battery twins are now a field of their own |
| **Radiative heat transfer** | Radiation-dominated high-temperature furnaces; the physics of spectroscopic analysis (NIR, Raman) | Unavoidable for furnace twins; the measurement base of PAT |
| **Multiphase flow** | Gas-liquid-solid fluidisation, bubble columns, liquid-liquid dispersion | The true state inside a reactor, and the hardest part of CFD |
| **Non-Newtonian rheology** | Polymer melts, colloids, pastes | The fluid language of polymers, food and daily chemicals |
| **Bioprocessing** | Enzyme kinetics (Michaelis-Menten, 1913, the biochemical TST), fermentation, metabolic engineering | A policy priority in biomanufacturing; the entry point to living-cell twins |
| **Solid mechanics and vibration** | Equipment strength, fatigue, creep, rotating-machinery vibration | The main ground for predictive maintenance (vibration twins) |
| **Porous media** | Reservoir engineering, Darcy's law (1856), seepage | Home ground for upstream oil and gas twins, parallel to pipeline fluid mechanics |

With these seven filled in, the boundary of "process twin" finally becomes
complete. It is not only a twin for the process industries. It also covers
energy (electrochemistry), materials (powders and crystallisation),
biology (fermentation), equipment (vibration) and resources (reservoirs).
Five dialects, one grammar: multi-scale translation.

![Figure 2.3 — The foundation list of chemical process technology: covered, named only, untouched](figures/foundations-03.png)

## 2.6 Conclusion: the foundation list is an investment map

The audit of the map comes down to three sentences. First, the basic unit of
a twin is the four-part assembly of object, model, data and
synchronisation, and its standardisation, through the AAS, decides how fast
twins become composable. Second, time comes from kinetics, the bridge is
two-way, and every layer of lumping collects a translation tax: the accuracy
budget belongs to the whole chain and not to any single point in it. Third,
the complete foundation of chemical process technology is the five covered
blocks (quantum chemistry, kinetics, thermodynamics, the three transports,
fluid mechanics), plus the five named but not expanded (separation, PSE,
safety, powders, PAT), plus the seven untouched domains (electrochemistry,
radiation, multiphase flow, non-Newtonian rheology, biology, solid
mechanics, porous media).

That list is the investment map for the next five years of process twins.
Every empty plot on it is somebody's project waiting to be started.

## Chapter references

*The factual content of this chapter comes from the following public
literature and from records already verified elsewhere in this book
(retrieved 2026-09-10).*

1. Michaelis L., Menten M.L., "Die Kinetik der Invertinwirkung" (the
   Michaelis-Menten equation for enzyme kinetics), *Biochemische Zeitschrift*,
   1913 (confirmed through the FEBS 2013 centenary article, DOI
   10.1111/febs.12598)
2. Darcy H., Darcy's law (seepage through porous media), 1856 (consensus
   classic)
3. Linnhoff B., heat-exchanger network integration and pinch analysis (the
   founding work of process integration, 1970s-80s; consensus)
4. Eyring H., "The Activated Complex in Chemical Reactions", *J. Chem.
   Phys.*, 1935 (TST; DOI 10.1063/1.1749604, see Chapter 7)
5. IDTA, Asset Administration Shell specification (the standardised container
   for the equipment-level basic unit; industrialdigitaltwin.org)
6. Consensus statements (primary sources not individually checked):
   separation accounts for 40-50% of chemical energy consumption with
   distillation the single largest energy unit; DEM for discrete elements;
   the PAT online analysis family; the HAZOP, LOPA and SIL systems; the
   Butler-Volmer equation; classical nucleation theory (CNT); the turbulence
   model as the largest error source on the fluid side
7. The author's own frameworks (marked as such in the text): the four-part
   basic unit (object x model x data x synchronisation) and the granularity
   spectrum; the AAS as the standardised container for the basic unit;
   "thermodynamics as the asymptote of kinetics", and steady state without
   time against a twin with time; the turbulence model as the fluid's ROM
   and the two-way bridge; a translation tax at every layer of lumping; the
   three-way split of the map into covered, named only, and untouched

---

# Chapter 3 — The Industry Map: Product Portfolios and the Acquisition Lineage of the Major Vendors (as of 2026-09)

> Chapter 1 went underground and excavated the prehistory of the process
> digital twin. This chapter comes back to the surface and asks one
> question: who is building these things now, and what exactly do they
> build?

## 3.1 Introduction: this chapter only answers "who builds what"

Process digital twins cannot avoid the three layers of control, simulation
(or model) and data. They are the three strata of Chapter 1. So to look at
a vendor, look at which products it holds in those three layers. The
vendors are taken in turn, overseas first and then Chinese, and for each
one the core products, the related technology, the acquisition history and
the vendor's own public framing are set out. Numbers a vendor quotes about
itself (market share, accuracy, installed base) are marked as vendor
statements or as website claims. Acquisitions and renamings are marked as
public reporting. This chapter does not reach a judgement on any of them.
It puts out what is there.

## 3.2 Overseas vendors

![Figure 3.1 — Overseas vendors against the major product layers](figures/industry-01.png)

### 3.2.1 Honeywell

Honeywell started with the Experion DCS. Its model layer is its own UniSim
dynamic simulation, which also serves operator training. The enterprise
layer adds Forge Performance+, and its product in the autonomy direction is
called AutonomyX (reference 4).

### 3.2.2 Emerson

Emerson has two DCS lines, DeltaV and Ovation. In 2025 it took a majority
stake in AspenTech, and its own press releases have already started
calling it "Emerson's Aspen Technology business". Architecturally it
promotes Boundless Automation (reference 5).

### 3.2.3 Yokogawa

Yokogawa also began in DCS, with CENTUM, and has pulled its products under
a single brand, OpreX. Its public framing is IA2IA, from industrial
automation to industrial autonomy (reference 7).

### 3.2.4 ABB

ABB's DCS on the process side is System 800xA. Its digital capability sits
inside the ABB Ability portfolio, and Automation Extended is the
transformation programme that sits alongside it (reference 15).

### 3.2.5 AspenTech (now part of Emerson)

AspenTech does mechanistic simulation in the design phase with Aspen Plus
and HYSYS. In the operating phase it reaches down to DMC3 for advanced
control and GDOT for global dynamic optimisation, and up to the industrial
data fabric Inmation. AI arrives as Hybrid Models, a mechanistic skeleton
with an AI residual, and predictive maintenance is handled by Mtell. From
July 2025 it belongs to Emerson (see §3.2.2) (reference 1).

### 3.2.6 Siemens

Siemens collects its products under the Xcelerator platform. The process
mechanism layer is what the 2019 acquisition of PSE added: PSE's gPROMS
does equation-based dynamic simulation and parameter estimation (public
reporting, reference 16).

### 3.2.7 Falkor (formerly Kongsberg Digital, renamed June 2026)

Falkor is built on K-Spice dynamic simulation, running dynamic simulation
and live data together, and its digital twin platform has already brought
in AI agents. The customers listed on its site include Shell, Equinor and
Yara (reference 6).

### 3.2.8 AVEVA (Schneider Electric)

AVEVA has the PI System realtime database, the CONNECT platform and E3D for
three-dimensional design. The heritage brands listed on its site are
Wonderware, OSIsoft, Invensys, Tribon and Citect (references 2 and 16).

### 3.2.9 Cognite (Norway)

Cognite works only at the data base layer: Cognite Data Fusion with
Industrial DataOps, which contextualises engineering drawings, sensor
time series and maintenance work orders, and on top of which twin and AI
applications grow, including the Atlas AI agent. Its site says plainly that
it builds no models and touches no control. Customers listed include Aker
BP and OMV, and its own figure is that it saves users 90% of the time spent
"understanding data" (reference 3).

### 3.2.10 Seeq

Seeq does one thing: it lets process engineers do advanced analysis on
time-series data themselves, and it does not touch the twin itself
(consensus).

### 3.2.11 The acquisition lineage (public reporting)

Put the ownership relationships together and they make a table of how
technical assets have moved. The simulation and data assets of the last
decade have passed into other hands one after another.

| Technical asset | Route | Current owner |
|---|---|---|
| **PRO / II** (SimSci, the simulation pioneer) | SimSci → Invensys (c. 1998) → Schneider (2014) → AVEVA (2018 reverse merger, wholly owned 2023) | AVEVA, under Schneider |
| **PI System** (OSIsoft, the realtime database pioneer) | OSIsoft → AVEVA (2021, about $5bn) | AVEVA |
| **gPROMS** (PSE, strictly mechanistic) | PSE → Siemens (2019) | Siemens Xcelerator |
| **AspenTech** (process simulation) | Independent for more than 40 years → majority stake by Emerson (2025) | "Emerson's Aspen Technology business" |
| **Honghu** (SimTech, Chinese) | SimTech → subsidiary of Kangjisen (which began in SIS safety control) | Kangjisen |
| Wonderware, Citect, Tribon and others | Several routes → Invensys → AVEVA | Heritage brands on AVEVA's own site |

![Figure 3.2 — Acquisition lineage: how technical assets changed hands](figures/industry-02.png)

One thing worth clearing up while we are here, because the names collide.
SimSci was translated into Chinese in the early days as "Shengtai", which has
nothing to do with **SimTech Software**, the developer of Honghu. The first
is the American simulation pioneer now inside AVEVA; the second is a Chinese
company under Kangjisen (see §3.3.2).

## 3.3 Chinese vendors

![Figure 3.3 — Chinese vendors against the major product layers](figures/industry-03.png)

### 3.3.1 Supcon Technology (SUPCON)

Supcon began in control systems. It states that it holds more than 60% of
the DCS market in China's core refining and chemical segments and has
deployed more than 100,000 systems in total (vendor statement). At the
model layer it has built two lines, one making up the mechanism and one
built around large models:

- **APEX**, a process simulation and design platform for the process
  industries, released in November 2022. The official description is "the
  first general-purpose process simulation software in China to use
  equation-oriented modelling technology, and the fourth in the world". It
  opened to customers in May 2024 and was included in China's first
  catalogue of domestic software products in 2025 (reference 9).
- **TPT**, a time-series foundation model with a mixture-of-experts
  architecture, positioned officially as an "industrial agent generation
  platform", with its capabilities summarised as the SCOPE matrix
  (simulate, control, optimise, predict, evaluate) (reference 8).

At the closed-loop layer it has the UCS general control system and AOP for
autonomous plant operation. The deployed cases listed officially include the
Zhejiang Petroleum and Chemical 770,000-point integrated refinery, a
China Coal gasifier (with an official figure of more than 95% accuracy on
abnormal-event early warning), and the Guangxi Huayi Qinzhou site.

### 3.3.2 SimTech Software (a Kangjisen subsidiary)

SimTech is a company under Kangjisen, which was founded in 1999 and began
with SIS safety instrumented systems (public reporting, reference 11). What
it builds is the model layer. It took roughly ten years to produce the
Honghu process simulation system (SimTech Simulator, a B/S architecture with
a cloud computing model), then extended it to dynamic simulation (SimTech
Dynamics), operator training simulation (SimTech OTS), an AI assistant
(SimTech Intelligence), relief analysis (SimTech PRA, which its site says
has served more than 700 plants) and dynamic studies (SimTech DRT, more
than 400 plants). On the case side, Wanhua Chemical used Honghu to build a
full flowsheet model for a 1.2 million tonne per year ethylene unit; the
official evaluation is that "the simulation results agree closely with the
process package data" and are "broadly comparable with imported foreign
software of the same kind". The site quotes Sinopec Guangzhou Engineering
Company's conclusion that "computational reliability and accuracy are
comparable with mainstream foreign process simulation software", and states
that it has served "almost every new 20 million tonne per year integrated
refining and petrochemical project built in the past ten years" (reference
10).

### 3.3.3 Lanzhuo

Lanzhuo comes from the same group as Supcon, and says it draws on Supcon's
DCS installed base and industry experience, but it builds something
different: the industrial operating system supOS, with Open supOS open
sourced on the unified namespace UNS. The customers listed on its site
include Wanhua Chemical, Shanghai Huayi, Zhenhai Refining and Conch Cement,
and the cement pages already use the language of "autonomous driving" for
rotary kilns (reference 12).

### 3.3.4 PetroYingke

PetroYingke is Sinopec's digitalisation platform. Its product family is
ProMACE, the petrochemical intelligent cloud, comprising an integration
service platform, industrial cloud management, an industrial internet of
things and big data and AI engines. It launched "ProMACE petrochemical
intelligent cloud" jointly with Huawei in 2019 (public reporting, reference
13).

### 3.3.5 Kunlun Digit

Kunlun Digit operates PetroChina's "Dream Cloud" for exploration and
development, first released in 2018 with version 2.0 in 2019. Public
reporting puts its coverage at 16 oil and gas field companies and more than
450,000 wells (reference 14).

### 3.3.6 Xuelang Cloud

Xuelang Cloud's SnowWave OS is positioned as an operating system for
industrial data: build the data base first, then grow twin applications on
top of it (consensus).

### 3.3.7 Huawei and Alibaba

On the Huawei side it is the Pangu foundation model together with an
industrial software cloud; on the Alibaba side, the supET industrial
internet platform. Both come in from the side of compute and general large
models, and on the process floor they are platforms and ecosystems rather
than anything else (consensus).

### 3.3.8 HollySys

HollySys is also a DCS house, with its business spanning both industry and
transport (consensus).

### 3.3.9 Leadsoft and AsiaControls

Leadsoft and AsiaControls build Chinese SCADA systems and realtime
databases (consensus).

### 3.3.10 Anshi Yatai

Anshi Yatai's PERA SIM fills the gap in Chinese CAE simulation (consensus).

### 3.3.11 COSMOPlat and Rootcloud

COSMOPlat and Rootcloud are national cross-sector platforms. Their roots
are in discrete manufacturing, and on the process side they work mainly on
equipment connectivity and energy management (consensus).

## 3.4 How the product layers are defined

![Figure 3.4 — Common capability levels in twin products (for reference)](figures/industry-04.png)

Figures 3.1 and 3.3 arrange the two camps of vendors as a matrix over four
product layers: control, simulation and model, data, and AI and autonomy.
Each vendor is placed in the cells where it publicly holds products, and a
blank cell means there is no publicly listed product in that layer at the
time of writing. What the four levels mean is set out in Figure 3.4, which
only divides the range of capability. It names nobody and ranks nothing.

## 3.5 Conclusion: the map is a snapshot of one moment

This table is a snapshot of September 2026. Ownership changes with
acquisitions, products iterate, and official positions get updated. Every
fact in this chapter carries its source, and vendor statements are kept
separate from public reporting. The table is not meant to be memorised.
What it is for is to hold up against the next industrial software
acquisition or product launch you read about. When that happens, the map
has already told you what the question looks like: which vendor owns
which layer, what the lineage was, and who is claiming what. The rest is
just reading.

## Chapter references

*The factual content of this chapter comes from the following public sources
(retrieved 2026-09-10). Statements about market share, accuracy and customer
evaluations are quoted from the companies' own material or from public
reporting.*

1. Aspen Technology website: product lines (Aspen Plus/HYSYS, Aspen Hybrid
   Models, Aspen DMC3, Aspen GDOT, AspenTech Inmation, Aspen Mtell),
   aspentech.com
2. AVEVA website: About / Our heritage (the CONNECT platform; heritage
   brands Wonderware, OSIsoft, Invensys, Tribon, Citect), aveva.com
3. Cognite website: Cognite Data Fusion, Industrial DataOps, Atlas AI, and
   customer cases at OMV, Aker BP and Wintershall Dea, cognite.com
4. Honeywell Process Solutions website: Experion, Honeywell Forge,
   AutonomyX, Maintenance Assist, process.honeywell.com
5. Emerson press release, "Emerson Automates Refinery Scheduling to Improve
   Margins, Respond Faster to Market Volatility" (2026-07-16, using the
   expression "Emerson's Aspen Technology business"); Boundless Automation
   topic page, emerson.com
6. Falkor (formerly Kongsberg Digital) website: "Kongsberg Digital rebrands
   as Falkor, a KONGSBERG company" (2026-06-01); K-Spice and LedaFlow
   product pages and customer cases at Shell, Equinor, Yara and Vår Energi,
   falkor.com
7. Yokogawa Electric website, OpreX brand page; "IA2IA - from industrial
   automation to industrial autonomy", PROCESS (2021-11-26)
8. Supcon Technology and TPT websites: TPT time-series foundation model
   (MoE, SCOPE), UCS, AOP, PlantMembership, and the vendor's own market
   share and project cases, supcon.com, tpt.supcon.com
9. Supcon APEX: "Supcon process industry process simulation and design
   platform (APEX)", China Industrial Control Network (2022-12-01); Supcon
   press release via cechina.cn (2023-08, "the first general-purpose
   process simulation software in China to use equation-oriented modelling
   technology, and the fourth in the world"); "Supcon APEX included in the
   2025 first catalogue of domestic software products", East Money
   (2025-12-09)
10. SimTech Software website: Honghu process simulation system (SimTech
    Simulator), SimTech Dynamics/OTS/Intelligence, SimTech PRA/DRT, and
    cases at Wanhua Chemical, Zhejiang Petroleum and Chemical, Sinopec
    Guangzhou Engineering and Shanghai Huayi, sim-tech.com.cn
11. "Zhou Zhengqiang: innovation is the key to enabling digital
    transformation" ("Kangjisen relies on its subsidiary SimTech..."), China
    Industrial Control Network (2023-02-08); "Kangjisen exhibits at the
    third Yipai Ke industrial products exhibition", Automation Net
12. Lanzhuo website: supOS industrial operating system, the "5T" of
    PT/ET/OT/AT/IT, Open supOS (UNS open source), and cases at Wanhua,
    Huayi, Zhenhai Refining and Conch Cement, supos.com
13. PetroYingke website: the ProMACE product family (integration service
    platform, industrial cloud management, industrial internet of things,
    big data and AI engines), pcitc.com; "PetroYingke and Huawei launch
    ProMACE petrochemical intelligent cloud jointly", D1Net (2019-10-11)
14. Kunlun Digit, "Dream Cloud": "PetroChina releases version 2.0 of the
    exploration and development Dream Cloud platform", Yicai (2019-11-28);
    "PetroChina releases Dream Cloud 2020", 36Kr (2020-11-30)
15. ABB website, Automation business page: ABB Ability, Automation
    Extended, System 800xA, new.abb.com
16. Public reporting consensus, original announcements not individually
    checked: Invensys acquires Simulation Sciences (c. 1998), Schneider
    acquires Invensys (2014), the Schneider-AVEVA reverse merger (2018) and
    full ownership (2023), AVEVA acquires OSIsoft (2021, about $5bn),
    Siemens acquires PSE (2019)

---

# Chapter 4 — Mechanistic Technology

> Two technologies live inside a process digital twin. One turns physical and
> chemical law into models that compute accurately and extrapolate safely:
> mechanistic technology. The other turns plant state into data that keeps
> up and stays visible: data technology. The earlier chapters covered history
> and industry. These two return to the technology itself, and this one takes
> the first half: forty years of argument over solver architectures, the
> thermodynamic floor that decides success or failure, and the four pieces of
> kit that bring a heavy model online.

![Figure 4.1 — The mechanistic technology stack: thermodynamic floor, unit models, whole-plant solving, going online](figures/twins-01.png)

## 4.1 Introduction: what mechanistic technology is actually for

The definition first. **Mechanistic technology is everything that turns
the conservation of mass, energy and momentum, together with reaction
kinetics and thermodynamic equilibrium, into equations, and then turns those
equations into a computable model.** It answers the hardest question a twin
has to answer: what entitles it to extrapolate? The operating conditions
have changed, the feed has changed, the catalyst has aged, and the model
still gives numbers. It can, because behind the equations sits an
unchanging physical law rather than a statistical regularity in historical
data.

(Scope note. Following the four-part definition of "process" in §1.1, this
chapter covers the scientific core of process technology, not the whole of
what process means. The parts that mechanism cannot produce, such as the
engineering trade-offs, start-up and shutdown sequencing, and interlock
discipline, belong to the data technology of the next chapter and to the
chapters on data modelling and the codification of experience. Within that
scientific core, the fluid mechanics part, the Navier–Stokes equations and
turbulence, is carried by §2.3; here CFD appears only as a high-fidelity
tool inside the four pieces of kit that go online.)

Chapter 1 ended the argument between mechanism and data at fusion, and what
fusion leaves open is which end of the spectrum becomes the skeleton.
Whatever the shape of the fusion, the skeleton-level mechanistic technology
has four things to settle: how a model is built and solved, what it stands
on, how it goes online, and how it earns belief. Those four are the four
sections of this chapter.

## 4.2 Forty years of argument: sequential modular against equation-oriented

The first big technical split in process simulation is still shaping
selection today. Split the plant's nonlinear equation system up and solve
it piece by piece, or solve it all at once.

**Sequential modular (SM)** has been mainstream since the 1970s. The
flowsheet is broken into unit modules (columns, reactors, exchangers) and
solved one at a time along the stream topology; where there is a recycle
loop, the stream is torn and the iteration repeated until the whole flowsheet
converges. PRO/II and Aspen Plus take this route. Its strength is that it
matches how engineers think. Each module is a real piece of equipment, an
error can be traced to a specific unit, initial values are forgiving and
convergence is robust. The cost is equally clear: with many recycles
convergence slows down, and the unit-by-unit structure does not suit
dynamic simulation or whole-plant optimisation. Dynamics has to handle
coupling in the time dimension; optimisation has to handle global
gradients. A sequential architecture struggles with both.

**Equation-oriented (EO)** took the other road. The tens or hundreds of
thousands of equations for the whole plant are assembled into one huge
sparse system and solved together with Newton-type methods. Its ancestor is
**SPEEDUP** at Imperial College, and its successor **gPROMS** carried the
idea forward. When Supcon released **APEX** in 2022, its official
description was "the first general-purpose process simulation software in
China to use equation-oriented modelling technology, and the fourth in the
world", which tells you the route is still a technical high ground. EO is
strong exactly where SM is weak: dynamic simulation, real-time optimisation
and parameter estimation come naturally in the same equation framework. To
optimise, put the objective function and the decision variables into the
equation system. The cost is a high bar in modelling and initial values.
When the system will not converge, debugging is far harder than it is for a
sequential module, and it asks more of the user's mathematics.

The forty years come down to this. Sequential wins on being easy to pick up
and easy to debug; equation-oriented wins on dynamics and optimisation.
Today's arrangement is therefore a division of labour rather than a
succession. Steady-state design studies lean on sequential; running-phase
dynamics, optimisation and online applications lean towards
equation-oriented. A twin has to be alive during operation, and that is the
root reason the equation-oriented route has been warming up.

| Dimension | Sequential modular (SM) | Equation-oriented (EO) |
|---|---|---|
| How it solves | Unit by unit along the topology, tearing recycles | The whole equation system at once, Newton-type |
| Examples | PRO/II, Aspen Plus | SPEEDUP → gPROMS, Supcon APEX |
| Getting started and debugging | Intuitive; errors locate to a unit | High bar; a failure to converge is hard to chase |
| Dynamic simulation | Weak; the structure does not suit it | Native (DAE framework) |
| Whole-plant optimisation | Inefficient (nested iteration) | Efficient (gradients available at equation level) |
| Parameter estimation | Bolted on | Built in, in the same framework |
| Home ground | Steady-state design studies | Running-phase dynamics, optimisation, online |

![Figure 4.2 — Two solving philosophies: sequential modular against equation-oriented](figures/twins-03.png)

## 4.3 The hidden foundation: thermodynamics and kinetics

A solver cannot compute the physics that is not in the model. Half the
accuracy of a process simulation is decided by the thermodynamic method
before a single equation is solved. This is a genuine and common place for
projects to go wrong in the industry, and it is rarely mentioned outside it.

The thermodynamic method governs how physical properties are computed: the
vapour-liquid equilibrium, the enthalpy, the entropy. There are two schools.

- **The equation of state (EOS)** describes the P-V-T relationship with a
  single equation. The representatives are **SRK** (Soave-Redlich-Kwong,
  Soave's modification of the Redlich-Kwong equation, published in
  *Chemical Engineering Science* in 1972) and **Peng-Robinson** (published in
  *I&EC Fundamentals* in 1976).
  They have few parameters and extrapolate well, which makes them the
  default choice for **hydrocarbons, oil and gas, and refining systems**.
- **The activity coefficient method** models liquid-phase non-ideality to
  get activities. The representatives are **Wilson** (1964, *JACS*),
  **NRTL** (non-random two-liquid; Renon and Prausnitz, 1968, *AIChE
  Journal*) and **UNIFAC**
  (a group-contribution method, Fredenslund, Jones and Prausnitz, 1975,
  *AIChE Journal*). They handle **strongly polar, azeotropic and
  liquid-liquid systems**: alcohols, ketones and aqueous solutions, which
  are the common cases in downstream refining and fine chemicals.

The trap in engineering practice is that the two methods cannot be mixed.
Get it wrong and the whole calculation is wrong. Run SRK on an alcohol-water
azeotrope and the top and bottom compositions can be several per cent out,
which makes the number of trays and the reflux ratio derived from it wrong as
well. Run NRTL on high-pressure gas and the parameters do not exist.
UNIFAC's value is precisely that it estimates when there is no data to
estimate from: it breaks a molecule into groups and predicts the parameters
from group contributions, which makes it a lifesaver during the development
of a new system or a new solvent when property data is scarce. The price is
one notch of accuracy.

Kinetics is the second foundation. How microscopic mechanism, quantum
chemistry and elementary reactions, is lumped into a macroscopic rate
equation that an engineer can use decides whether the reactor model can be
trusted. That thread was opened in §1.5 with the multi-scale pyramid and is
not repeated here. One point is worth keeping: thermodynamics decides which
way the equilibrium lies, kinetics decides how fast it gets there. Cut
corners on either foundation and the building above is a house with a
cracked foundation, however good the architecture.

## 4.4 Four pieces of kit: bringing a heavy model into the real-time loop

A design-phase mechanistic model may be slow and heavy. A twin's model has
to be computable online. Four things turn the heavy model into the live
one.

**1. Reduced order and surrogates (ROM and surrogate models).** Offline, run
a high-fidelity model, CFD if necessary, over hundreds or thousands of
operating conditions, generate an input-output data set, and train a light
surrogate on it: a response surface, Kriging (Gaussian process regression) or
a neural network. Online, only the surrogate is called. The compute load
drops by orders of magnitude and the accuracy loss stays under control.
This is the primary means of making a model computable online.

**2. Online parameter identification.** Model parameters drift. The catalyst
deactivates, the exchanger fouls, the feed composition moves. Live data is
used online to keep a small number of key parameters current, such as the
catalyst activity coefficient or the fouling thermal resistance, so that
the compact model stays on reality. Half of a mechanistic model's accuracy
comes from how well it was built and half from how slowly it drifts and how
well it is tracked.

**3. Data reconciliation.** This is the most elegant interface between
mechanism and data. Field measurements carry noise and bias, and feeding
them to the model directly drags it off course. Reconciliation applies a
least-squares idea in which the measurements are corrected **subject to the
material and energy conservation constraints**, so that the same data set
both closes the mass balance and stays as close as possible to the original
readings. Once the data has been reconciled, parameter identification is
much less likely to learn measurement error as if it were physical drift.

**4. Real-time optimisation and advanced control (RTO, APC and MPC).** The
end of going online is the closed loop. RTO, real-time optimisation, uses a
steady-state mechanistic model to search globally for the economic optimum
and returns an optimal operating point; MPC, model predictive control, uses a
dynamic model to optimise in a rolling fashion within constraints and
translates that operating point into valve positions. APC, advanced process
control, is the name of the layer, and DMC3 from AspenTech and GDOT are the
commercial forms of it.

Together the four make a standard pipeline: offline high fidelity, then a
reduced-order surrogate, then online parameter identification, reconcile
first and identify second, then RTO sets the target and MPC carries it
out. This pipeline is close to the common backbone of every optimisation-grade
process twin.

![Figure 4.3 — The pipeline that brings a mechanistic model online](figures/twins-02.png)

## 4.5 Trustworthy engineering: making a model safe to believe

The fourth technical domain does not answer how to compute. It answers why
the model should be believed.

**Sensitivity analysis.** Which parameter does the output depend on most? If
the sensitivity of product purity to one kinetic parameter is fifty times
that of any other, the experimental budget should go first to calibrating
that parameter. Sensitivity analysis decides how a limited experimental
budget is best spent.

**Uncertainty quantification (UQ).** A prediction you can trust has to come
with an interval. The parameters have uncertainty, from experimental error;
the inputs have uncertainty, from feed variation. Propagating them, by
Monte Carlo, polynomial chaos or Bayesian methods, gives an uncertainty band
on the prediction. A twin that says "conversion 87%" is worth less than one
that says "87% ± 2%, 95% confidence". That is the engineering
implementation of the redefinition of accuracy in §1.6.3.

**Verification and validation (V&V).** Verification asks whether the
equations were solved correctly, covering numerical error and grid
independence. Validation asks whether the equations were built correctly, by
comparison against experimental or plant data. Only a model that has passed
both should be let into a closed loop. A model that has not is a driver
without a licence on the motorway.

## 4.6 Industry reality: the hardest bone, and where the Chinese vendors stand

Why is mechanistic technology the hardest bone in industrial software?
Because it asks for people who live in three places at once. Someone who
understands chemical engineering, so that physics can be written as
equations. Someone who understands mathematics, so that the equations can
be solved. And someone who understands software, so that the solver can be
made into a product. All three have to be at expert level and none of them
can be missing. That is why only a handful of vendors have survived with
general-purpose process simulation software for decades, and why the
thermodynamic packages and the solver are so hard to copy.

Chapters 1 and 3 gave the industry view. Two points are worth adding from
the technical side. First, Supcon's APEX taking the equation-oriented
route, and SimTech's Honghu taking a B/S cloud architecture for general
process simulation, mean the Chinese entrants have gone straight to the
newest generation of technical form and skipped the historical baggage of
sequential modular. The parallel with China's phone market skipping the
feature-phone era is not exact, but the shape of it is the same. Second, the
real gap is not in the solver but in **data assets**: property databases,
unit model libraries and industry template libraries accumulated over
decades, which are built out of time and cannot be shortcut. This is also
why UNIFAC-style methods that estimate without data, and good experimental
data, matter so much in the context of domestic substitution.

## 4.7 Conclusion: the bottlenecks of mechanism, and the bridge across to data

Mechanistic technology has three old bottlenecks. Parameters are hard to
get, because kinetic and thermodynamic parameters depend on scarce
experiments. Modelling is expensive, because model assets are built out of
expert person-months. Solving is slow, because high fidelity and real time
are natural opponents. The three ways out are already on their way.
Parameter inheritance combined with online identification eases the first.
Sedimenting model assets and reusing them eases the second. Reduced-order
surrogates and neural operators (DeepONet, published in *Nature Machine
Intelligence* in 2021, and FNO, proposed in 2020) attack the third, by
replacing an iterative solve with a single forward pass.

One thing has to be said plainly. **Even strong mechanistic technology
solves only half of what a twin needs.** For the model to stay on reality it
needs a continuous supply of data that is clean, aligned and semantically
meaningful. Where that data comes from, how it is governed, and how it is
turned into information a model can use are the territory of data
technology, which is the next chapter.

**In Chapter 5, we cross the bridge.**

## Chapter references

*The factual content of this chapter comes from the following public
literature and official material (retrieved 2026-09-10). DOIs were checked
against Crossref.*

1. Soave G., "Equilibrium constants from a modified Redlich-Kwong equation
   of state", Chemical Engineering Science, 1972-06 (the SRK equation of
   state; Crossref, DOI 10.1016/0009-2509(72)80096-4)
2. Peng D.Y., Robinson D.B., "A New Two-Constant Equation of State",
   Industrial & Engineering Chemistry Fundamentals, 1976-02 (the
   Peng-Robinson equation of state; Crossref, DOI 10.1021/i160057a011)
3. Wilson G.M., "Vapor-Liquid Equilibrium. XI. A New Expression for the
   Excess Free Energy of Mixing", Journal of the American Chemical Society,
   1964-01 (Crossref, DOI 10.1021/ja01056a002)
4. Renon H., Prausnitz J.M., "Local compositions in thermodynamic excess
   functions for liquid mixtures", AIChE Journal, 1968-01 (NRTL; Crossref,
   DOI 10.1002/aic.690140124)
5. Fredenslund Aa., Jones R.L., Prausnitz J.M., "Group-contribution
   estimation of activity coefficients in nonideal liquid mixtures", AIChE
   Journal, 1975-11 (the founding UNIFAC group-contribution paper; Crossref,
   DOI 10.1002/aic.690210607)
6. Kalman R.E., "A New Approach to Linear Filtering and Prediction
   Problems", Journal of Basic Engineering, 1960-03 (Crossref, DOI
   10.1115/1.3662552)
7. Lu L. et al., "Learning nonlinear operators via DeepONet based on the
   universal approximation theorem of operators", Nature Machine
   Intelligence, 2021-03 (Crossref, DOI 10.1038/s42256-021-00302-5)
8. Li Z. et al., "Fourier Neural Operator for Parametric Partial
   Differential Equations", arXiv:2010.08895, 2020 (accepted at ICLR 2021)
9. The lineage of gPROMS and SPEEDUP (equation-oriented, Imperial College
   Process Systems Engineering): corroborated through several sources,
   including the 360 Baike entry for gPROMS, Xiaomumu and Phoenix Technology
   columns; the PSE company site was unreachable on this occasion
   (psenterprise.com)
10. Supcon APEX (equation-oriented route): Supcon press release via
    cechina.cn (2023-08, "the first general-purpose process simulation
    software in China to use equation-oriented modelling technology, and the
    fourth in the world"); China Industrial Control Network (2022-12)
11. SimTech Honghu process simulation system (general process simulation on
    a B/S cloud architecture): sim-tech.com.cn
12. Consensus in the industry (primary sources not individually checked): the
    comparison of sequential modular and equation-oriented methods, the
    engineering workflow of data reconciliation, and the layered
    RTO/MPC architecture
13. Philological note on "process" (added 2026-09-10): the introduction
    carries a scope note. This chapter covers the "mechanism (scientific
    core)" layer of the four-part definition of process, not the whole of it;
    the note and the four-part definition are in §1.1 of Chapter 1, together
    with the *Kaogong ji* (part of the *Zhou li*, Warring States period)

---

# Chapter 5 — Data Technology

> Chapter 4 covered mechanistic technology: turning physical law into models
> that compute accurately and extrapolate safely. But a model only stays on
> reality if it is fed a continuous supply of data that is clean, aligned
> and semantically meaningful. This chapter takes the other half: where the
> data comes from (acquisition and access), where it is kept (storage and
> compression), how it is cured (governance and contextualisation), how it
> becomes information a model can use (soft sensors and state estimation),
> and the three new variables that are rewriting this layer.

![Figure 5.1 — The five layers of the data technology stack: acquisition, storage and transport, governance and semantics, information extraction, model and decisions](figures/twins-04.png)

## 5.1 Introduction: what data technology is actually for

The definition first. **Data technology is everything that carries the
operating state of a physical plant into a computing system, continuously,
credibly and with meaning.** If mechanistic technology decides whether a
twin is accurate and whether it dares to extrapolate, data technology
decides whether the twin is alive at all: how small the lag is between the
mirror and the plant, and how steady the deviation stays.

There is a brutal rule of thumb in the industry. On a twin project, seven
tenths of the work is data and three tenths is model. A mechanistic model
can be bought or reused; data has to be connected wire by wire, tag by tag,
and every anomaly has to be cleaned out one at a time. This chapter follows
the life order of data through five stations: acquisition and access, storage
and transport, governance and semantics, information extraction, and the new
variables.

## 5.2 Acquisition and access: connecting the physical world

The first station is sensing. The control layer made of DCS, PLCs and
sensors is where data comes from, and the job of the access layer is to
bring it out **without disturbing control and without losing anything**.
There are two mainstream routes. One takes data from the DCS historian,
which is safe and reliable. The other acquires directly over standard
protocols such as OPC UA and MQTT, which is fresher. The spread of edge
computing has made it possible to preprocess high-frequency data on site
and send only low-frequency features to the cloud, which matters
particularly for millisecond signals such as vibration.

The technical problem at this station that is most easily underestimated
is **time synchronisation and alignment**. If the clocks in two systems
drift by a few seconds, the temperature curve and the pressure curve stop
being in step. Run a material balance on data that is out of step and you
compute an imbalance that does not exist. In engineering this is handled
with a common time source (NTP or PTP), alignment of sampling periods and
interpolation to a common grid. It sounds tedious, and it is the
precondition for the legitimacy of everything computed afterwards.

## 5.3 Storage and compression: keeping industrial data fresh

Data in the process industries is a flood. A single refinery runs tens of
hundreds of thousands of points at one-second intervals, year after year.
Store all of it raw and you cannot afford to; thin it out and you lose
information. The classic answer from industry is **swinging-door trending
(SDT)**, a streaming compression algorithm developed by OSIsoft and applied
in its PI realtime database, which appeared in 1980. It takes the previous
archive point as the pivot and opens a door of the configured deviation, the
deadband. A new data point inside the door is discarded; only a point
outside it is archived. Slow curves are thinned hard, no turning point is
lost, the compression ratio reaches ten or twenty times or more, and the
reconstruction error is held tightly inside the deadband. This piece of
1980s engineering wisdom is still the prototype behind the compression
ideas in every kind of time-series database.

![Figure 5.2 — Swinging-door compression: discard inside the door, archive outside it](figures/twins-06.png)

The rest of the storage layer is a set of choices. Time-series databases
(InfluxDB, PI, the Chinese realtime stores) hold the hot data online, data
lakes hold the cold history, message queues such as Kafka move data between
systems, and the edge and the cloud divide the work so that the fast
computation happens at the edge and the heavy computation in the cloud.
There is no standard answer on architecture, but there is one rule of
iron: **the compression parameters are a business decision, not a technical
default.** Set the deadband too wide and a slow drift such as catalyst
deactivation is quietly filtered out by the door, and drift is precisely
what a twin most needs to see.

## 5.4 Governance and contextualisation: the main battleground

Data in the database is still raw material. To make it usable it has to
pass through governance; to give it meaning it has to pass through
contextualisation. This is the centre of the chapter, and the technical
shape of what industry calls the data gap.

The first layer of governance is quality: identifying and handling missing
data (a broken link), abnormal data (sensor drift, spikes) and drift
itself (a slow zero shift). The principle is to **mark rather than delete**.
Bad data gets a quality flag instead of being quietly erased, because
otherwise nothing downstream can tell a genuinely steady plant from a
falsely steady one.

The second layer of governance is master data: consistency of tags, units
and dimensions. One temperature is TI-1031 in the DCS, TE-1031 on the
P&ID and "3# furnace outlet temperature" in the ERP. Three names, one
physical quantity. Without master-data alignment across them, no
cross-system analysis is possible at all.

**Contextualisation** then weaves the first two layers into a network. It
links the tags on the P&ID drawings, the points in the time-series
database, the equipment names in the work-order system and the clauses in
the procedure documents into a single knowledge network. After that, when
you ask about "this pump", the system knows which entity you mean, which
points belong to it, how often it has been repaired and what the procedures
say. Cognite has turned this into a methodology of its own, claiming a 90%
reduction in the time users spend "understanding data", and it was
introduced in Chapter 3. Technically it is entity alignment plus a graph
database plus, more recently, LLM extraction. **Governance makes the data
clean; contextualisation makes it findable and understandable.** Without the
second, clean data is a library with no index.

![Figure 5.3 — Contextualisation: three sources of data joined into one knowledge network](figures/twins-05.png)

## 5.5 From data to information: the gate that feeds the model

Governed data still has to pass through information extraction before a
mechanistic model can use it. Three operations.

**Soft sensors.** Product quality (octane number, melt flow rate,
conversion) can often only be measured by a laboratory analysis every few
hours, while a twin needs to know every second. A soft sensor estimates
the hard-to-measure variable in real time from the easy-to-measure ones
(temperature, pressure, flow). It is the most direct value that data
technology delivers to production.

**State estimation.** The filtering method published by Kalman in the
*Journal of Basic Engineering* in 1960 is still the standard answer: use
the mechanistic model to predict and the measurements to correct, split the
weight between model error and measurement noise according to their
variances, and output a state estimate that is better than either source
alone, together with inferred values for variables that are not modelled
at all, such as the composition profile inside a column. Particle
filtering and its relatives extend this to the nonlinear case. It and the
online parameter identification of Chapter 4 are two sides of one coin:
one estimates the state, the other estimates the parameters, and they are
frequently run together.

**Condition recognition.** The same data means different things at steady
state, during start-up and shutdown, and under abnormal conditions.
Recognising which condition the plant is in first, and then deciding which
model and which parameter set to use, is the root cause of many twin
systems going haywire during a load change. It is also the least discussed
and most consequential part of data technology for robustness.

## 5.6 New variables: foundation models, semantic bridges and data spaces

Three new variables are rewriting this layer.

**Time-series foundation models.** Google's TimesFM (a 2023 preprint),
Amazon's Chronos (a 2024 preprint) and Supcon's TPT all point the same way:
pretraining and few-shot adaptation, brought to industrial time series. The
effect on data technology cuts both ways. Modelling cost falls sharply, and
the consequence is that **data changes from raw material for a model into
an asset for choosing models**. Whoever has broad, high-quality time-series
corpora has the stronger foundation model. The status of data assets goes
up, not down.

**The LLM as a semantic bridge.** Querying a historian directly in natural
language (text-to-query), and having an LLM read a P&ID drawing and
extract the tag relationships automatically, are two of the earliest forms
of industrial LLM deployment. For this chapter what matters is that the
most labour-intensive part of contextualisation has, for the first time,
an engine that can automate it.

**Data spaces and data sovereignty.** Sharing data across companies, for a
supply-chain twin or for carbon accounting, requires data that is usable
without being visible and that is exchanged under rules. Data spaces such
as Catena-X are building both the institutional and the technical base,
while unified namespaces such as UNS push inside the plant towards
addressing all data on one subject tree (the open-source practice behind
Lanzhuo's Open supOS is built on this). The first governs between
companies, the second within a company. The direction is the same in both
cases: make data as plug-and-play as electricity.

## 5.7 Conclusion: data debt is harder to pay back than technical debt

To gather the chapter up. The bottlenecks of data technology are rarely
cases of "it cannot be done". They are debts that have been incurred: the
debt of inconsistent tags, the debt of historical data that was never
given quality flags, the debt of isolated systems that each do their own
thing, the debt of compression parameters chosen without thinking.
**Technical debt is owed in the code; data debt is owed in the physical
world, and it is paid back in years.**

Back to the two halves. Mechanistic technology gave the twin a brain that
can compute; data technology gave it nerves that can feel. A strong brain
with blocked nerves is a vegetative patient; responsive nerves with no brain
are a conditioned reflex. The two chapters together are the complete
picture of the technology itself: first principles on one side, first-hand
site reality on the other, and governance and semantics as the bridge
between them.

## Chapter references

*The factual content of this chapter comes from the following public
literature and official material (retrieved 2026-09-10). DOIs were checked
against Crossref.*

1. Kalman R.E., "A New Approach to Linear Filtering and Prediction
   Problems", Journal of Basic Engineering, 1960-03 (Crossref, DOI
   10.1115/1.3662552)
2. Swinging door trending (SDT): the streaming compression algorithm
   developed by OSIsoft and applied in the PI realtime database, corroborated
   through several sources including the BlogJava article on swinging-door
   compression and the CSDN explanation of the SDT algorithm; the PI
   system appeared in 1980 and OSIsoft was later acquired by AVEVA
3. Lu L. et al., "Learning nonlinear operators via DeepONet...", Nature
   Machine Intelligence, 2021-03 (Crossref, DOI 10.1038/s42256-021-00302-5);
   Li Z. et al., "Fourier Neural Operator...", arXiv:2010.08895, 2020
4. Das A. et al. (Google), "A decoder-only foundation model for time-series
   forecasting" (TimesFM), arXiv:2310.10688, 2023; Ansari A.F. et al.
   (Amazon), "Chronos: Learning the Language of Time Series",
   arXiv:2403.07815, 2024
5. Supcon TPT time-series foundation model (mixture-of-experts time series,
   SCOPE matrix): tpt.supcon.com
6. Contextualisation and the "90% reduction in data understanding time":
   Cognite website and the OMV and Aker BP cases, cognite.com
7. UNS unified namespace practice: Lanzhuo Open supOS ("best open-source
   practice based on UNS"), supos.com
8. Catena-X data space: catena-x.net
9. OPC Foundation: OPC UA (released in 2008) and OPC Classic,
   opcfoundation.org
10. Consensus in the industry (primary sources not individually checked):
    the engineering workflow of soft sensors, state estimation and data
    assimilation; the engineering practice of time synchronisation and
    alignment; the principles of the edge and cloud division of labour

---

# Chapter 6 — Supplement I: Data-Driven Modelling

> Chapter 4 covered modelling with equations, and Chapter 5 covered
> cleaning the data. But data technology has a second half: modelling
> without equations, learning the mapping straight out of the data. This
> chapter completes the picture. Feature engineering, tree models, deep
> learning for sequences, reinforcement learning, and the boundary problem
> that data-driven modelling can never step around.

![Figure 6.1 — The data-modelling lineage: feature engineering, tree models, deep learning for sequences, reinforcement learning](figures/twins-07.png)

## 6.1 Introduction: is machine learning mechanism or data?

This is the classification question this book is asked most often, so it
is worth putting a framework around it. The answer depends on which axis
you look at.

**Axis one, where the knowledge comes from.** There are three poles here
rather than two: mechanism, derived from physical law; data, learned from
the history of the plant; and prior knowledge, the compression of human
textual knowledge, which is what an LLM is. Machine learning sits
squarely in the **data pole**. It is on the same side as data engineering
(Chapter 5): data engineering makes the data clean and gives it meaning,
data modelling turns clean data into a model. The complete form of the
"two halves" is therefore **mechanistic modelling, data engineering and
data modelling**, three blocks rather than two.

**Axis two, what it does technically.** Data modelling and mechanistic
modelling both sit in the brain layer of a twin, but they do different
jobs. Mechanism explains why; ML fits what. Mechanism extrapolates; ML
interpolates. Mechanism is expensive to build; ML is expensive to run.

With those two axes set, the rest of the lineage follows. Everything from
feature engineering to reinforcement learning belongs to the data pole, at
the brain layer.

## 6.2 Feature engineering: the soul of data modelling

The first lesson industry has learned about machine learning is that good
features beat good models. Feed the same XGBoost raw measurements and the
result is not comparable with feeding it process features.

The typical process features are constructed like this: the temperature
difference between column top and bottom; the approach temperature across
the heat-exchanger network; the feed ratio; the compressor pressure ratio;
the cumulative feed to a reaction; sliding-window statistics (mean,
variance, slope); and, above all, **lag alignment**. A feed change takes
twenty minutes to reach the top of the column, and the features have to
align the time axis to that lag, or the model learns a spurious
correlation.

One step further is **condition labels**. The same data means completely
different things at steady state and during a load change, which was taken
up in §5.4. Adding the operating condition as a feature is often the
cheapest way to turn one model that is inaccurate everywhere into several
models that are each accurate where they apply.

This chapter starts here because it sets the ceiling on everything that
follows. **Feature engineering is the only channel through which process
knowledge enters a data-driven model.** The wider that channel, the more
the model resembles an assistant that knows the job. Without it, the model
is an amplifier of statistical noise.

## 6.3 Tree models: the undefeated champion of tabular data

Most industrial data is tabular, points by time snapshot, and the champion
of tabular data is still not deep learning. It is **gradient-boosted
trees**. XGBoost (Chen and Guestrin, published at KDD in 2016) earned its
place through a natural affinity with non-linearity, interaction effects
and missing values, and through the engineering virtues of fast training
and little tuning. It is the default choice for quality prediction by soft
sensing, for condition classification, and for estimating the remaining
life of equipment.

Tree models have an underrated second advantage: a compromise on
interpretability. Feature importance and SHAP values (SHAPley additive
explanations) are not physical causality, but they do at least tell a
process engineer which variables the model leans on. In a safety-critical situation where a black box is
not acceptable, that often decides whether the model can go into service
more than a percentage point of accuracy does.

The practical advice is short. For an industrial tabular problem, run an
XGBoost baseline first. A deep model has to show that it is clearly
better before its complexity is worth importing.

## 6.4 Deep learning for sequences: when the order itself carries information

Tabular snapshots throw away the time structure, and process industry
lives in time. **LSTM**, the long short-term memory network (Hochreiter and
Schmidhuber, published in *Neural Computation* in 1997), and its variant
GRU, use gating to remember long-range dependencies, and they remain the
classical choice for sequence soft sensing and dynamic prediction: taking
the temperature over the past two hours to predict the conversion thirty
minutes ahead.

The other branch is the **autoencoder**. The network is trained to
compress and then reconstruct normal operation, and the **reconstruction
error** measures how abnormal this moment is. It does not tell you which
fault has occurred, but it can raise the alarm before the fault has been
named, which matters in a world where historical fault samples are scarce.
Not needing fault labels is its strongest selling point.

The cost of deep sequence models is equally plain: an order of magnitude
more data, higher training and tuning cost, and weaker interpretability.
Their correct place is therefore where the tree-model baseline is not good
enough and the time structure genuinely matters. They are not the default
answer.

## 6.5 Reinforcement learning and deep RL: from predicting to deciding

The three preceding sections all learn what is. Reinforcement learning
answers what to do. An agent learns a control policy from interaction with
its environment, guided by reward. Its division of labour with MPC is
exact: **MPC solves an optimisation problem online every time round, which
needs a model, needs compute and needs the constraints to be explicit; RL
learns a policy function offline and makes one forward pass online, which
is fast, but the trial and error during training is expensive and can be
dangerous.**

![Figure 6.2 — RL and MPC: two decision paths, one safety gate](figures/twins-08.png)

### 6.5.1 The deep RL lineage: three steps in ten years

Deep reinforcement learning starts with **DQN** (a 2013 preprint, *Playing
Atari with Deep Reinforcement Learning*, published in *Nature* in 2015 as
*Human-level control through deep reinforcement learning*), which used a
deep network to approximate the Q function and let RL eat high-dimensional
perceptual input for the first time. In 2016 **AlphaGo** (*Nature*) put
"deep network plus tree search plus self-play" at the top of public
consciousness, and proved that RL can beat humans in a closed world where
the rules are explicit and trial and error is free.

Games have discrete actions; a plant has continuous ones. The three
musketeers of continuous control took over from there: **DDPG** (2015,
deterministic policy gradients, taking actor-critic into continuous action
spaces), **PPO** (2017, stable and easy to tune, the engineering default),
and **SAC** (2018, a maximum-entropy framework that is good on both sample
efficiency and robustness). For process industry the important point is
that **SAC's continuous action output is the language of valve position**.
It is the most natural technical interface between deep RL and process
regulation.

### 6.5.2 Model-free and model-based: sample efficiency as a life-or-death line

The DQN family is **model-free**: it does not model the environment and
learns the policy directly from interaction. Simple and general, but it
can take millions of trials, which a plant cannot afford. The
**model-based** route learns a model of the environment first, a world
model, and then tries things cheaply inside it, which buys orders of
magnitude in sample efficiency. Dreamer is the representative. For process
industry, sample efficiency is not a metric, it is a life-or-death line.
A real plant allows exploration in the hundreds, not in the millions, and
that fact decides from the start that model-based and offline routes are
the candidates.

### 6.5.3 Offline RL: the realistic route for industry

What if the plant cannot even offer exploration in the hundreds?
**Offline RL (also called batch RL)** gives the most pragmatic answer:
no interaction with the environment at all, learning the policy from
historical operating data alone. Levine and colleagues' 2020 tutorial
(arXiv:2005.01643) systematised the branch. In the same year **CQL**,
Conservative Q-Learning (arXiv:2006.04779), addressed its one Achilles
heel: for actions the historical data does not cover, the value estimate
is inflated, and the policy then wanders off into conditions it has never
seen. CQL pushes the estimate down with conservatism, preferring to miss
rather than to risk, which is exactly the character a safety-critical
setting needs. In 2021 the **Decision Transformer** (arXiv:2106.01345) went
further and rewrote RL as sequence prediction, using a Transformer to
learn the optimal action sequence conditioned on return, which merges
into the same stack as LLMs.

Offline RL combined with a historian means that **the DCS history of
every refinery for years may be an unmined gold mine of policy**. That is
its most seductive promise for industry.

### 6.5.4 Shielding and the closed-loop combination: where three chapters meet

The ticket for letting RL into a safety loop is **shielding**. The
framework proposed by Alshiekh and colleagues in 2018 (AAAI) puts a
security check between the policy output and the actuator, based on a
formal specification; any action that violates a safety constraint is
intercepted and rewritten before it reaches the actuator. It keeps the
creativity of the RL inside the gate and the danger permanently outside
it.

Put the technology of three chapters together and the closed loop most
likely to work in process industry comes into view: **offline RL supplies
a way of learning without disturbing the plant (this chapter); the world
model supplies a rehearsal ground for imagining abnormal conditions
(Chapter 10); shielding supplies the last line of defence before
execution; and MPC holds the routine operating conditions (Chapter 4).**
Each of the four fills a gap the others leave.

It has to be said plainly: even with that combination, RL in process
industry is still a story of many demonstrations and few closed loops. The
reason is not the algorithms but two obstacles, scarce data on abnormal
conditions and the question of who is accountable. The technical
combination only solves the first half of that problem.

The combination can be graded. The table below is the autonomy scale this
book uses for the rest of the argument, and it is meant to be read slowly,
because every level is a different bargain between what the technology can
do and what the organisation is prepared to sign for.

| Level | What the system does | Threshold | Who is accountable |
|---|---|---|---|
| L1 Assist | Monitors and alarms | Data access | All human |
| L2 Advise | Diagnoses and proposes operating actions | Data contextualisation | All human |
| L3 Human in the loop | A person approves the critical instructions | A model computable online, plus audit and replay | A person signs |
| L4 Controlled autonomy | Self-optimises inside a safety boundary | Shielding, plus acceptance by the SIL regime | Shared by person and machine |
| L5 Autonomous operation | Acts autonomously even under abnormal conditions | Data on abnormal conditions, plus liability legislation and insurance | Carried by the institutions |

Two things about this scale are worth saying before they are used again in
Chapter 14. The threshold column is where the engineering work is: each step
up needs something that does not exist yet, which is why the industry sits
at L2 and L3 today. The accountability column is the one that decides
whether a level can be reached at all. A technology can be ready before the
organisation can sign for it, and when that happens the autonomy stops at a
demonstration plant no matter how good the model is.

![Figure 6.3 — Ten years of deep reinforcement learning, and how it fits industry](figures/twins-09.png)

## 6.6 Small samples and transfer learning: an honest answer to scarce data

The real industrial situation is that there are many plants and every one
of them has too little data. Three routes answer it. **Transfer
learning**: pretrain on an old plant with plenty of data, fine-tune on
the new plant with few samples. **Meta-learning and the pretraining
paradigm**: this is the route time-series foundation models take, taken up
in §5.6. **Synthetic data**: generate training data from mechanistic
simulation, which is where the mechanistic technology of Chapter 4 meets
the data modelling of this chapter.

## 6.7 Conclusion: the boundary of data-driven modelling, and out-of-distribution is destiny

To gather the chapter up, an honest boundary has to be drawn around
data-driven modelling. **Inside the interpolation range it is a tool;
outside it, it fails silently.** No error, no warning, just a number that
is statistically smooth and physically absurd. That is why safety-critical
settings always need a mechanism guardrail (Chapter 4), uncertainty
quantification (§4.5), and condition recognition to hold the domain of
validity (§5.4).

What the world outside the distribution looks like, and whether a model can
still give a credible answer in an accident it has never seen or a
condition it has never run, is the question **world models** exist to
answer. Data modelling learns the world it has seen. A world model has to
imagine the world it has not.

## Chapter references

*The factual content of this chapter comes from the following public
literature and official material (retrieved 2026-09-10). DOIs and arXiv
identifiers were checked against Crossref, OpenAlex or DataCite.*

1. Chen T., Guestrin C., "XGBoost: A Scalable Tree Boosting System",
   Proceedings of the 22nd ACM SIGKDD, 2016-08-13 (Crossref, DOI
   10.1145/2939672.2939785)
2. Hochreiter S., Schmidhuber J., "Long Short-Term Memory", Neural
   Computation, 1997-11-01 (Crossref, DOI 10.1162/neco.1997.9.8.1735)
3. Mnih V. et al. (DeepMind), "Playing Atari with Deep Reinforcement
   Learning" (DQN), arXiv:1312.5602, 2013; "Human-level control through
   deep reinforcement learning", Nature, 2015-02-25 (Crossref, DOI
   10.1038/nature14236)
4. Silver D. et al. (DeepMind), "Mastering the game of Go with deep neural
   networks and tree search" (AlphaGo), Nature, 2016-01-27 (Crossref, DOI
   10.1038/nature16961)
5. Lillicrap T. et al., "Continuous control with deep reinforcement
   learning" (DDPG), arXiv:1509.02971, 2015 (DataCite)
6. Schulman J. et al., "Proximal Policy Optimization Algorithms" (PPO),
   arXiv:1707.06347, 2017 (DataCite)
7. Haarnoja T. et al., "Soft Actor-Critic: Off-Policy Maximum Entropy Deep
   Reinforcement Learning" (SAC), arXiv:1801.01290, 2018 (DataCite)
8. Levine S. et al., "Offline Reinforcement Learning: Tutorial, Review, and
   Perspectives on Open Problems", arXiv:2005.01643, 2020 (DataCite)
9. Kumar A. et al., "Conservative Q-Learning for Offline Reinforcement
   Learning" (CQL), arXiv:2006.04779, 2020 (DataCite)
10. Chen L. et al., "Decision Transformer: Reinforcement Learning via
    Sequence Modeling", arXiv:2106.01345, 2021 (DataCite)
11. Alshiekh M. et al., "Safe Reinforcement Learning via Shielding", AAAI,
    2018 (OpenAlex title check, W2963575966)
12. Yao S. et al., "ReAct: Synergizing Reasoning and Acting in Language
    Models", arXiv:2210.03629, 2022 (ICLR 2023; DataCite)
13. Lewis P. et al., "Retrieval-Augmented Generation for
    Knowledge-Intensive NLP Tasks", arXiv:2005.11401, 2020 (NeurIPS 2020;
    DataCite)
14. Kalman R.E., "A New Approach to Linear Filtering and Prediction
    Problems", Journal of Basic Engineering, 1960 (Crossref, DOI
    10.1115/1.3662552)
15. Consensus in the industry and the author's own judgement (distinguished
    in the text): the engineering practice of feature engineering and lag
    alignment; the experience of choosing between tree models and deep
    models; SHAP interpretability; the technical adaptation claim that
    "SAC's continuous actions correspond to valve positions"; the assessment
    of the "offline RL + world model + shielding + MPC" combination

---

# Chapter 7 — Supplement II: Quantum Chemistry, the Deepest Foundation

> Chapter 1 gave the bottom of the multi-scale pyramid in a single line:
> quantum chemistry sources, reaction kinetics translates, the process twin
> applies. This chapter opens the bottom. What quantum chemistry means for a
> twin, in four roles. What it covers, in five blocks. Where industry
> actually uses it, in six scenarios and three routes. And one new variable
> that is changing the rules: how machine-learning potentials make the
> deepest layer callable online.

![Figure 7.1 — The parameter long march: from electrons to the plant twin](figures/twins-10.png)

## 7.1 Introduction: the deepest foundation

The "naming" passage of Chapter 1 sets out the four parts of process:
mechanism, engineering solution, rules of thumb, operating discipline. Follow
the mechanism thread downwards and it ends at the electron. **The physical
root of every process behaviour is written in the interaction between
electrons and nuclei.** Quantum chemistry is the technology that reads that
source code. It starts from the Schrödinger equation, computes the structure,
the energy and the reaction path of a molecule, and answers why a reaction
can happen at all, what the limiting efficiency is, and which way the
by-products go.

What it means for a process twin comes down to one sentence: **a twin does
not run quantum chemistry online, but every parameter a twin can be trusted
with can be traced upwards until quantum chemistry turns up.** That march
from the electron to the whole plant is the map of this chapter.

## 7.2 Why it matters: the four roles quantum chemistry plays for a twin

**Role one, the source of parameters.** Where there is no experimental
data, quantum chemistry is the first-principles laboratory: reaction paths,
activation energies, rate constants, enthalpies of formation and entropies.
Four situations need it and cannot do without it: **new reaction
systems** with no literature data; **extreme conditions**, where high
temperature and pressure make experiment hard; **short-lived intermediates**
such as free radicals and transition states, which cannot be measured; and
**trace components**, the impurities and side reactions that are present in
trace amounts. For an industrialised reaction the basic parameters have
long since been settled. For a new process, a new catalyst or a new solvent
it is the only source of them.

**Role two, the sieve for mechanism.** It turns a candidate mechanism into a
feasible one: build the network of elementary reactions, rule out side
channels, explain the selectivity (why the main product is this one), and
supply descriptors for catalyst screening, such as adsorption energy and the
d-band centre. The d-band theory of Hammer and Nørskov, from 1995, is still
the common language of catalytic computation. It answers not only how fast
but which way.

**Role three, the anchor of bounds.** It gives a macroscopic model the
physically credible range of its parameters. A fit can be as free as you
like and still cannot produce a rate that violates the upper bound set by
quantum chemistry. This is the mechanism guardrail in its lowest form: the
guardrail is founded on the electronic structure.

**Role four, the scout of new processes.** Green hydrogen, carbon capture
and storage, new battery materials: these have no history to learn from,
because the plant does not exist yet. You build the twin first and the plant
second. Quantum chemistry and reaction kinetics are the data source at the
bottom of that born-digital plant: before the equipment exists, you work
out the character of the reaction.

## 7.3 The landscape: what quantum chemistry covers

**Block one, electronic structure methods.** The industrial workhorse is
**density functional theory (DFT)**. From the Hohenberg-Kohn theorem of
1964, which shows that ground-state properties are determined uniquely by
the electron density, to the Kohn-Sham equations of 1965, which map an
interacting system onto a non-interacting reference, DFT trades a little
accuracy for affordable compute and is the absolute mainstream of
engineering computation. The choice of functional (PBE for solids and
surfaces, B3LYP for molecules, Becke's 1993 mixing of exact exchange into
the functional, still one of the most cited chemistry papers ever) is
itself an engineering trade-off. More accurate and more expensive are the
**wavefunction methods**: Hartree-Fock, MP2, and the coupled-cluster
CCSD(T), known as the gold standard, used for high-accuracy benchmarks on
small molecules and to calibrate DFT results.

**Block two, what is computed.** Geometry (bond lengths and angles),
energy (enthalpy of formation, reaction energy, binding energy), **transition
states and reaction paths** (activation barriers and the intrinsic reaction
coordinate, the single most valuable thing quantum chemistry hands to
process engineering), spectral properties (infrared (IR), NMR, UV, used to
cross-check against experiment), and charge and orbital distributions,
which explain reactivity and selectivity.

**Block three, scale extension.** From isolated molecules towards real
systems: **periodic systems** (planewave codes such as VASP, handling
adsorption and diffusion on catalyst surfaces), **solvent effects**
(implicit solvation models, without which liquid-phase chemistry is
wrong), **QM/MM** (partitioning a large system so the quantum region
carries the reaction centre and the molecular mechanics region carries the
environment), and **ab initio molecular dynamics** (AIMD, in which the atoms
move by quantum mechanics and you watch the reaction happen).

**Block four, software and platforms.** Molecules go to Gaussian, ORCA,
Q-Chem and ADF; periodic systems to VASP and CP2K, which is open source. The
platform layer is where the last decade's new variable sits: **high-
throughput computation and open databases**. The Materials Project (Jain
and colleagues, *APL Materials*, 2013) computed the properties of more than
a hundred thousand inorganic materials with high-throughput DFT and opened
them for free, turning one molecule at a time into one material space
screened at a time.

**Block five, the interface with kinetics, which is the critical one.** How
does the energy computed by quantum chemistry become an engineering rate?
Through **transition state theory** (Eyring, *J. Chem. Phys.*, 1935, which
links activation free energy to the rate constant through
$k = (k_BT/h)\,\exp(-\Delta G^\ddagger/RT)$) and its refinements, RRKM and
variational TST. The rate constants of elementary reactions, and the
adsorption and diffusion parameters, are packed into an elementary reaction
network in Chemkin or Cantera and then lumped (§1.5) into macroscopic
kinetics. This is the throat through which quantum chemistry is translated
into an engineering model.

![Figure 7.2 — The landscape of quantum chemistry: five blocks and one throat](figures/twins-11.png)

## 7.4 Deployment: six industrial scenarios and three routes

**Six real scenarios.**

1. **Catalyst development, the largest of them.** High-throughput screening
   of catalysts by descriptors such as adsorption energy and activation
   energy, with d-band theory guiding the design of alloys and single-atom
   catalysts. This is the standard practice of petrochemical research
   institutes and catalyst companies (Johnson Matthey, BASF and the rest);
   high-throughput DFT combined with machine-learned descriptors is now the
   norm.
2. **Properties of new materials.** Lithium battery electrolytes (solvation
   structure, the mechanism of SEI film formation), carbon capture solvents
   (the mechanism and degradation of MEA and ionic liquid absorption of
   CO2), and the design of specialty gases and polymer monomers.
3. **Reaction mechanism and by-product control.** The side-reaction network
   of ethylene cracking, desulphurisation and denitrification mechanisms,
   routes for VOC treatment, flare gas composition prediction. Note that
   the reaction data behind SimTech's relief analysis (PRA) and this are
   the same data chain.
4. **Safety and relief.** Decomposition heat, the heat release and gas
   generation rate of a runaway reaction: the computational supplement to
   DSC and ARC experiments in reaction safety assessment, and a required
   part of the hazardous-chemical process package.
5. **Corrosion and materials.** Passive films on metal surfaces, the
   adsorption of inhibitor molecules: the microscopic explanation for
   long-running equipment.
6. **Pharmaceuticals and fine chemicals.** Polymorph prediction, solvent
   selection, the origin of selectivity in asymmetric synthesis. A move
   from trial and error towards computing first and then trying.

**Three routes into industry**, none of which is running quantum chemistry
online. **Inheritance through the process package**: design institutes and
research institutes compute the parameters offline and hand them over with
the package, and the kinetics and thermodynamics data in a process package
often have quantum chemistry behind them. **High-throughput screening in
R&D**: the in-house pipeline of catalyst and materials companies. And the
**materials genome**: the US Materials Genome Initiative (MGI, started in
2011) and China's materials gene engineering programme, which make high-
throughput computation plus databases plus AI a national infrastructure for
materials innovation.

## 7.5 The new variable: machine-learning potentials, and the self-similarity of reduced-order models

Quantum chemistry is now facing the same real-time against accuracy
problem as everything else in this book. A single DFT calculation on a
catalyst surface can take days, while kinetics and screening need
hundreds of thousands of energy evaluations. The solution is the one from
Chapter 4: generate data offline with a high-fidelity model, train a fast
surrogate. **A machine-learning potential (MLIP), a machine-learned
interatomic potential**, fits the DFT energy surface with a neural network
and speeds up quantum accuracy by a factor of a million. The
representatives are **MACE** (2022, an equivariant message-passing
network, arXiv:2206.07697) and **CHGNet** (2023, a general-purpose
pretrained potential covering the whole periodic table,
arXiv:2302.14231). They make energies and forces at near-DFT accuracy
callable in milliseconds, and they push molecular dynamics from picoseconds
into nanoseconds and microseconds.

Look at the shape of it. For a process twin, quantum chemistry is
"freezing parameters offline". For quantum chemistry, an MLIP is "freezing
the energy surface offline". The same structure, offline high fidelity to
online fast surrogate, appears at two scales ten orders of magnitude apart,
and the structure is exactly isomorphic. That is what makes the
multi-scale world self-similar: at every layer, the problem of "cannot
afford to compute" is solved the same way. The significance of the MLIP
runs past speed. It is the first time that quantum accuracy has had a
real chance of entering an online loop, and it opens a crack for the
deepest foundation to reach the real-time loop of a process twin.

![Figure 7.3 — Multi-scale self-similarity: the same offline-to-surrogate structure](figures/twins-12.png)

## 7.6 Conclusion: what the parameter long march means

Looking back over the chapter, the march from the electron to the plant
twin has seven stations: electronic structure, molecular energy,
transition state, elementary reaction network, lumped macroscopic kinetics,
unit equipment model, whole-plant twin. At each station something is
dropped and something is kept: the dimension comes down, the law survives.
Quantum chemistry is the source of that march. It is the furthest thing
from process, and it sets the lower limit of what a process twin can be
trusted to be. A foundation out by one degree and the spire leans a
thousand; a sound foundation is what makes the online correction
underneath worth anything.

## Chapter references

*The factual content of this chapter comes from the following public
literature (retrieved 2026-09-10). DOIs and arXiv identifiers were checked
against Crossref or DataCite.*

1. Hohenberg P., Kohn W., "Inhomogeneous Electron Gas", Physical Review,
   1964-11-09 (the theoretical basis of DFT; Crossref, DOI
   10.1103/PhysRev.136.B864)
2. Kohn W., Sham L.J., "Self-Consistent Equations Including Exchange and
   Correlation Effects", Physical Review, 1965-11-15 (the Kohn-Sham
   equations; Crossref, DOI 10.1103/PhysRev.140.A1133)
3. Eyring H., "The Activated Complex in Chemical Reactions", Journal of
   Chemical Physics, 1935-02-01 (the founding of transition state theory;
   Crossref, DOI 10.1063/1.1749604)
4. Becke A.D., "Density-functional thermochemistry. III. The role of exact
   exchange", Journal of Chemical Physics, 1993-04-01 (the B3LYP functional;
   Crossref, DOI 10.1063/1.464913)
5. Hammer B., Nørskov J.K., "Electronic factors determining the reactivity
   of metal surfaces", Surface Science, 1995-12 (d-band theory; Crossref,
   DOI 10.1016/0039-6028(96)80007-0)
6. Jain A. et al., "Commentary: The Materials Project: A materials genome
   approach to accelerating materials innovation", APL Materials,
   2013-07-01 (Crossref, DOI 10.1063/1.4812323)
7. Batatia I. et al., "MACE: Higher Order Equivariant Message Passing
   Neural Networks for Fast and Accurate Force Fields", arXiv:2206.07697,
   2022 (DataCite)
8. Deng B. et al., "CHGNet: Pretrained universal neural network potential
   for charge-informed atomistic modelling", arXiv:2302.14231, 2023
   (DataCite)
9. Consensus statements (primary sources not individually checked): the
   details of RRKM and variational TST; the functional positions of the
   various packages (Gaussian, VASP, ORCA, CP2K); the US Materials Genome
   Initiative (started 2011) and China's materials gene engineering
   programme; industry practice in the six scenarios
10. The author's own frameworks (marked as such in the text): the seven
    stations of the parameter long march; the four roles of quantum
    chemistry; the claim that MLIP and reduced-order models are
    multi-scale self-similar

---

# Chapter 8 — Supplement III: Reaction Kinetics and the Three Transports

> Chapter 7 gave the source of the parameter long march. This chapter
> reaches its waist: reaction kinetics. How an elementary reaction network
> is lumped into a macroscopic rate an engineer can use. Why kinetics is the
> part of a reaction twin with the highest value density and the fastest
> drift. And how reaction, heat, mass and momentum fold chemical law into
> industrial reality inside a piece of equipment. Two names are settled
> first: kinetics is not a reaction twin, and it is not a universal core.

![Figure 8.1 — The waist of the parameter long march: elementary network, lumped kinetics, unit model](figures/twins-13.png)

## 8.1 Introduction: naming it first, kinetics is not a twin and not the core

Two questions have to be settled before anything else. **First, is
reaction kinetics the process twin of a reaction? No.** Kinetics is a set of
parameterised equations describing how fast a chemical reaction goes and
which way it goes. It is the *content* of the model core, where a twin
needs all four of the parts set out in §1.3: a physical object bound,
assimilation of live data, running online, and a closed loop that can
control back. Kinetics is to a reactor twin what an engine is to a car.
Without it the car does not move, and it is not the car. Calling an
offline kinetic model a digital twin is the most typical way simulation
passes itself off as a twin.

**Second, is it the core of a chemical process twin? It is the heart, and
it is not "the core".** For reaction processes (refining, chemical
synthesis) kinetics is indeed the part with the highest value density:
conversion, selectivity and yield are all decided by it. But "core" is the
wrong metaphor. **A reactor twin is kinetics × transport × equipment ×
data, and a product has no core, only weak links.** Any factor going to
zero takes the product to zero. And there is more than that: for
separation processes (distillation, absorption, extraction) the core is
thermodynamics rather than kinetics; in the transport-controlled regime
(Da much greater than 1) the apparent rate is transport that decides; at
plant scale the centre of value moves from unit accuracy to coupling
constraints. The accurate description is that reaction kinetics is the
highest-value-density part of a reaction twin and also the most alive of
them. It is the heart, but a plant does not have only one heart, and the
beating of that heart, which is the activity, is itself one of the signs a
twin has to monitor.

## 8.2 The waist of the long march: from an elementary network to lumped kinetics

Taking up the seven stations of Chapter 7 (electronic structure, molecular
energy, transition state, **elementary network, lumped kinetics**, unit
model, whole plant), reaction kinetics sits on the translating layer
between them, turning the cause of chemistry into the speed of engineering.

**Coming up: building the elementary reaction network.** It takes the rate
constants and activation energies that quantum chemistry produced through
TST and RRKM, and assembles them into an elementary reaction network. For
a moderately complex hydrocarbon system that is hundreds of elementary
steps and dozens of intermediates; Chemkin and Cantera are the main tools
at this level. The value of the network lies in its *direction*: the
relative rates of parallel and consecutive reactions decide selectivity,
not only speed.

**Going down: the trade-off in lumping.** An industrial unit model cannot
hold hundreds of elementary steps, so they are **lumped**: components and
reactions are grouped by chemical similarity (paraffinic, naphthenic and
aromatic lumps, or the apparent three-step chain of reactant to
intermediate to product) and the network is compressed into a few apparent
reactions with power-law or Arrhenius rate constants. The art of lumping is
deciding what to drop and what to keep. What is dropped is the detail of
the intermediates; what is kept is the rate, the selectivity and the shape
of the response to temperature and pressure. Lump it wrongly and
everything built on it is wasted, which is the sentence from §1.5 that a
foundation out by one degree cannot be rescued by refinement above.

A weak waist breaks both ends. When quantum accuracy fails to reach the
plant, it breaks at the waist: the elementary parameters carry error, the
lumping distorts it, and the error is quietly amplified at this one
station.

## 8.3 Four forms, and kinetics that stay alive

Kinetics exists in a process twin in four forms, each with its own use:
**intrinsic kinetics** (at the scale of the catalyst active site, used for
catalyst design and mechanism studies), **apparent kinetics** (the overall
rate including transport effects, used for reactor models), **lumped
kinetics** (the engineering form, the core of the twin), and the most
special of them, **online-corrected kinetics**.

The first three are static knowledge. The fourth is a living sign. A
catalyst deactivates: coke covers the active sites, sintering grows the
particles, poisoning occupies them irreversibly, and the activity drifts
monotonically with time. So the kinetics inside a twin cannot be written
as a constant. It has to be written as activity = f(intrinsic rate) ×
a(deactivation function), with the activity coefficient a(t) identified
continuously from live data. This is the technical substance of the case in
§1.7: when conversion drifts down slowly, a data model can suggest
reducing the load, and a mechanistic model can work backwards to an
activity coefficient that has fallen by about 15%. **Deactivation kinetics
are the parameter that tells a twin from a static simulation.** In a
simulation the kinetics are a constant; in a twin they are a state
variable that needs a regular check-up.

## 8.4 The three transports and the reaction: four layers of coupling inside a unit

The apparent rate in an industrial reactor is the chemical rate multiplied
by the transport efficiency. Intrinsic kinetics holds only when transport
is not limiting; once transport limits, the observed rate is decided by
transport. The coupling has four layers, from small to large. Its
theoretical basis is the classic *Transport Phenomena* of Bird, Stewart and
Lightfoot, 1960.

**Layer one, intraparticle diffusion.** The reactant has to get into the
pores of the catalyst particle to reach the active site. A fast reaction
in a large particle builds a concentration gradient inside the particle
and discounts the intrinsic activity. This is described by the **Thiele
modulus phi** (Thiele, *Ind. Eng. Chem.*, 1939, the ratio of reaction rate
to diffusion rate) and the **effectiveness factor eta** (for large phi,
eta is about 1/phi, and the usable activity falls off a cliff). Kinetics
can be excellent and still be wasted, because the reactant cannot get in.

**Layer two, external diffusion and film transfer.** Between the bulk
fluid and the outside of the particle there is a film, and the mass
transfer coefficient competes with the reaction rate. The **Damköhler
number Da**, the characteristic reaction rate over the characteristic
transport rate, says which one wins. At Da much greater than 1 the film
controls and intrinsic kinetics becomes secondary; at Da much less than 1
chemistry controls. This is the same chemistry with a different owner in
each region.

**Layer three, heat transfer coupling, and this is the dangerous one.**
Reaction heat builds a temperature field across the bed, and the
Arrhenius term in the rate is exponential, so more heat means a higher
temperature means a faster reaction means more heat, a positive feedback
loop. Strongly exothermic systems therefore carry **hot spots** and
**parameter sensitivity**: a half-degree difference in feed temperature
can move the position of the bed hot spot and its peak by tens of degrees.
The heat exchanger design (area, medium temperature, flow rate) sets the
safety boundary of the reactor and the thermal runaway risk directly. **The
physical root of the operating discipline in the four parts of process, the
interlock settings, the alarm limits and the emergency cooling procedures,
is exactly this.** Discipline is not a matter of opinion; it is the
boundary condition of the thermal coupling.

**Layer four, momentum and flow pattern.** This is the fluid-mechanics
half of the three transports. Its conceptual core (the Navier–Stokes
equations, turbulence as the fluid's version of a reduced-order model) was
drawn in §2.3; here only its engineering form is handled. The same
chemistry behaves quite differently in plug flow (PFR, first in first out,
no back mixing) and in a completely mixed vessel (CSTR), and real reactors
add bypass, dead zones and axial dispersion. All of that is characterised
by the **residence time distribution** (Danckwerts, *Chemical Engineering
Science*, 1953, which gives the methods for measuring and analysing an
RTD). The flow pattern decides how long each molecule stays in the reactor
and what concentration it meets, and it is the last mile of putting kinetics
to work.

![Figure 8.2 — Four layers of coupling: particle, film, bed, flow pattern](figures/twins-14.png)

## 8.5 The code of equipment type, and the scale-up effect

The three transports and the reaction explain the physical basis of the
solution in the four parts of process: **the same chemistry in a different
kind of equipment behaves in a different way.** A fixed bed has poor heat
transfer and forms hot spots but gives good conversion. A fluidised bed
has excellent heat and mass transfer and a uniform temperature but mixes
back heavily. A slurry bed suits three-phase gas-liquid-solid systems and
fast deactivation. A microchannel has extreme heat and mass transfer with
a short residence time, which suits fast reactions and strong heat
release. Selection is, in the end, putting constraints on kinetics ×
transport.

This also explains the **scale-up effect**. A beaker has almost no
transport limitation, because it is small and has a large specific
surface; an industrial plant is transport-dominated, because it is large
and has long paths. Laboratory kinetics cannot be scaled up directly and
the transport terms have to be calibrated stage by stage in a pilot plant.
**What a pilot plant exists for is not to validate the chemistry. It is to
calibrate the transport.**

The engineering consequence for a process twin is just as direct. In
practice the accuracy bottleneck of a twin often lies in the transport
field rather than in the kinetics. The rate constants can be computed
accurately offline (Chapter 7) and identified online (§8.3), but the
spatial distribution of temperature and concentration across a bed, where
the hot spot is, how bad the bypass is, how large the dead zone, is very
hard to measure accurately. That is why critical equipment needs CFD
coupled with mechanism (§1.8, the first item on the model side): CFD
solves the transport field, the lumped kinetics go inside it, and the
distribution measurements are left to soft sensors and estimation.

## 8.6 Conclusion: keep the waist strong, keep the heart tended

To gather the chapter up. In the parameter long march, reaction kinetics is
the waist: it is what carries quantum accuracy into the plant. In a
reaction twin it is the heart: highest value density, and the part that
most needs looking after online. A weak waist breaks both ends, because
the lumping distorts; an untended heart lets the whole body waste away,
because activity drift goes unnoticed. And it is never alone. The product
of kinetics, transport, equipment and data reminds us that **a twin has
no core, only weak links.** Tend the heart, and still be clear about which
weak link is limiting the whole body.

## Chapter references

*The factual content of this chapter comes from the following public
literature (retrieved 2026-09-10). DOIs were checked against Crossref; the
framework claims are the author's own synthesis, marked as such in the
text.*

1. Thiele E.W., "Relation between Catalytic Activity and Size of
   Particle", Industrial & Engineering Chemistry, 1939-07 (the Thiele
   modulus and effectiveness factor; Crossref, DOI 10.1021/ie50355a027)
2. Danckwerts P.V., "Continuous flow systems", Chemical Engineering
   Science, 1953-02 (the residence time distribution; Crossref, DOI
   10.1016/0009-2509(53)80001-1)
3. Bird R.B., Stewart W.E., Lightfoot E.N., *Transport Phenomena*, Wiley,
   1960 (the classic on the three transports; consensus)
4. Eyring H., "The Activated Complex in Chemical Reactions", *J. Chem.
   Phys.*, 1935 (TST; Crossref, DOI 10.1063/1.1749604, see Chapter 7)
5. Consensus statements (primary sources not individually checked): the
   definition and regimes of the Damköhler number; the Arrhenius
   temperature relation; the general understanding of Semenov thermal
   explosion and parameter sensitivity; lumping methods (paraffinic,
   naphthenic, aromatic); the comparison of the four kinds of reactor
   (fixed bed, fluidised bed, slurry bed, microchannel)
6. The author's own frameworks (marked as such in the text): "kinetics is
   not a twin (the engine and the car)"; "the heart, not the core"; "a
   product has no core, only weak links"; the four forms of kinetics;
   "deactivation is a living sign"; the accuracy bottleneck lying in the
   transport field; "pilot scale calibrates the transport, not the
   chemistry"

---

# Chapter 9 — Micro-Twins: From Ensemble Observation to Nested Evolution

> If the microscopic is the origin, with quantum chemistry at angstrom
> scale and active sites at nanometre scale, can a **microscopic twin** be
> built and then evolve into a macroscopic one? Yes, but not in the form of
> a shrunken macro twin. In the microscopic world the first requirement of
> a twin, a physical object bound and anchored in real time, runs into a
> wall: you cannot fit a sensor on every molecule. The real form of a micro
> twin is a mirror of an ensemble distribution, and it enters the
> macroscopic world by nesting rather than by sitting alongside.

![Figure 9.1 — The dissolution of the basic unit: from an individual mirror to a distribution mirror](figures/micro-01.png)

## 9.1 Naming it first: a micro twin is not a shrunken macro twin

Chapter 2 gave the definition of the basic unit of a twin: physical
object, model, data channel and synchronisation mechanism, four parts. Take
that definition into the microscopic world and the first requirement
fails. There is no molecular-level DCS. Every measurement point on a
macro plant has a physical counterpart, a thermocouple or a pressure gauge,
while nothing in the microscopic world can report the state of a molecule
or an atom in real time. A microscope can still image the particles it
can see; molecules and transition states in a reaction stay for ever in the
double blur of the quantum rules of indeterminacy and of ensemble
averaging.

So a micro twin has to change its definition. **It is a mirror of an
ensemble distribution rather than of a single molecule or atom.** What it
mirrors changes from where this particular molecule is at this moment to
what the distribution of this population of molecules looks like now: the
distribution of particle size, of crystal form, of active site occupancy,
of energy. **The basic unit of a macro twin is an object. The basic unit of
a micro twin is a distribution.** A twin that carries distributions is a
stochastic twin, and the basic unit has undergone a dissolution at the
microscopic scale.

## 9.2 Nested multi-scale twins: parameters alive, mirrors alive

The way a micro twin joins the macroscopic world was already laid out by
the parameter long march of this book: freeze offline, inherit online,
identify online (Chapter 7). Its correct structure is not two twins. It is
a nested structure, one multi-scale twin:

- **The microscopic layer (angstrom to nm) is alive as parameters and
  distributions.** Quantum chemistry, molecular dynamics and microkinetics
  produce rate constants, activation energies, adsorption and diffusion
  parameters and distribution features such as particle size and crystal
  form, offline or, through MLIPs, quasi-online. They enter the layer
  above as live parameters.
- **The mesoscopic layer (micron to mm) is alive as structure.** The
  structure and transport field of catalyst particles, crystallites and
  droplets: internal diffusion, nucleation and growth. It takes the
  microscopic parameters above and supplies boundary conditions to the unit
  models below.
- **The macroscopic layer (m to km) is alive as a mirror.** Unit model,
  flowsheet and anchoring by live data, which is the process twin we know.

The customs house between the three layers is **statistical mechanics**.
The output of the microscopic layer is not a value but a distribution and
an interval, and the input of the macroscopic layer converts it into
parameters and their uncertainties. The advantage of nesting is that
**every layer can have its engine swapped independently.** The microscopic
layer can swap DFT for an MLIP, a million times faster. The mesoscopic
layer can swap in CFD-DEM. The macroscopic layer can swap in a ROM, a
sequence model or a world model. Each layer runs to its own real-time
against accuracy budget, and none of them holds the others back.

## 9.3 The bottleneck is observation, not compute: operando as a molecular-level DCS

Whether a micro twin can be alive does not depend on the GPU. It depends on
**operando**, in-situ characterisation under working conditions. A living
microscopic layer needs real-time anchoring just as much as any other,
only the form of the anchor differs: not DCS points but **in-situ
spectroscopy and imaging** (operando IR, Raman and XAS, environmental
electron microscopy, single-particle imaging), giving distributions and
structural information.

That is the real bottleneck today. Operando gives **offline or
quasi-offline snapshots**, with time resolutions from minutes to hours,
still an order of magnitude away from the second-by-second beat of a DCS.
So the path to a living micro twin is clear. Run on periodic snapshot
updates first, which is quasi-alive, and as operando comes online and
speeds up, move to real-time distribution anchoring, which is truly alive.
This also points the instrument and analyser industry at a direction that
has been underestimated. Making operando work online is, in essence,
**building the nervous system for a micro twin**, and it deserves an
industrial status comparable with the DCS historian of its day.

![Figure 9.2 — Nested multi-scale twins: three layers and one customs house](figures/micro-02.png)

## 9.4 Prototypes already exist: three samples that are breathing

A micro twin is not a fantasy. Three samples are already breathing.

- **The whole-cell computational model.** Karr and colleagues published the
  first whole-cell computational model in *Cell* in 2012 (DOI checked),
  bringing all 28 classes of process and the products of 525 genes in
  *Mycoplasma genitalium*, the smallest independently viable cell, into a
  single computable whole, and predicting phenotype from genotype. It is a
  mirror of a living cell, and a milestone for micro twins on the
  biological side. What it proves is that **when the system is small
  enough and the knowledge is complete enough, a complete mirror is
  possible.**
- **Single-particle catalyst operando.** Single-particle imaging with
  microkinetics makes the site occupancy and the coke distribution of one
  catalyst particle visible in near real time. This is an early form of a
  particle twin, and a probe for the mesoscopic layer.
- **The materials twin.** The materials genome community (MGI, from 2011)
  calls the combination of high-throughput computation, databases and AI
  the digital counterpart of a material. It is the most mature practice
  of the "parameters and distributions" form of a micro twin, although
  when it calls itself a twin its anchoring is still mostly computation
  rather than live observation.

## 9.5 Two routes: parametric nesting and a distributed swarm of twins

There are two routes from the microscopic to the macroscopic, with
different timetables.

**Route one, parametric nesting, and this is the realistic main line.** The
microscopic model becomes a live source of parameters for the macroscopic
one: AI and MLIPs bring microscopic computation close to quasi-real time,
and parameters move from being frozen offline to being updated
quasi-online. This route needs no revolution in observation, it is already
under way, and as MLIPs mature it becomes the default form of a multi-scale
twin over the next three to five years.

**Route two, a distributed swarm of twins, the long-term form.** Large
numbers of microscopic and mesoscopic twins, particle twins in their
fleet, aggregate and lump themselves into a macroscopic twin. This is
genuinely bottom-up. It needs two things: a methodology for the collective
level, since collective modelling is about relations rather than the
summation of individuals, and enough observation density, which means
operando at scale. If this route works, the basic unit of the twin
undergoes a second dissolution: from one twin per plant to one twin for a
swarm of particles. The twin becomes a colony.

## 9.6 Conclusion: a micro twin is the next basic unit in the lineage

Looking back at the thread of basic units in this book, the stacking
upwards goes point, part, equipment, plant section, factory. A micro twin
gives the downward extension: **the basic unit dissolves into a
distribution at the microscopic scale, and recondenses into structure
across the mesoscopic and macroscopic.** A micro twin is not a shrunken
macro twin. It is its root, and the deeper it goes, into quantum
chemistry, microkinetics and operando, the steadier the trunk, the unit
models, and the larger the crown, the plant-wide twin, can be. The age of
micro twins does not depend on whether we want it. It depends on when the
operando nerve is connected.

## Chapter references

*The factual content of this chapter comes from the following public
literature (retrieved 2026-09-10).*

1. Karr J.R. et al., "A Whole-Cell Computational Model Predicts Phenotype
   from Genotype", Cell, 2012-07 (the first whole-cell computational model;
   Crossref, DOI 10.1016/j.cell.2012.05.044)
2. Batatia I. et al., MACE, arXiv:2206.07697, 2022; Deng B. et al., CHGNet,
   arXiv:2302.14231, 2023 (MLIPs, see Chapter 7)
3. Jain A. et al., Materials Project, APL Materials, 2013 (the materials
   genome and the practice of the "materials twin"; DOI
   10.1063/1.4812323, see Chapter 7)
4. Maturana H., Varela F., autopoiesis (1972; the theoretical reference for
   the "living" criterion of a micro twin)
5. Consensus statements (primary sources not individually checked): the
   family of operando characterisation techniques (IR, Raman, XAS,
   environmental electron microscopy, single-particle imaging) and their
   present time resolutions; CFD-DEM methods; community usage of the term
   "materials twin"; progress in single-particle imaging of catalysts
6. The author's own frameworks (marked as such in the text): the dissolution
   of the basic unit from object to distribution; the three-layer structure
   of the nested multi-scale twin (parameters, structure, mirror); the
   bottleneck lying in observation rather than compute; operando as a
   molecular-level DCS and its place as a nervous system; the two routes,
   parametric nesting and a distributed swarm of twins; the second
   dissolution, from a mirror to a colony

---

# Chapter 10 — World Models: The Twin That Can Imagine

> A twin is a world model held on a leash; a world model is a twin with the
> leash off. When a digital twin is used for conditions that never
> happened, it is playing the part of a world model; when a world model is
> connected to live data and continuously anchored to physical plant, it
> becomes a digital twin. This chapter sorts out two bloodlines, settles the
> naming, and measures the real distance between the idea and the process
> twin.

![Figure 10.1 — The two bloodlines of world models](figures/worldmodels-01.png)

## 10.1 Introduction: why we need to imagine

There is a paradox in the process industries: **the moments when a machine
most needs to be on its own, abnormal conditions, start-up and shutdown,
black start, are exactly the moments with the least historical data.** A
mechanistic model can extrapolate (Chapter 4), but a high-fidelity
mechanistic model is expensive and slow. Machine learning can interpolate
(Chapter 6), but out of distribution it fails silently.

One road is left: let the model **imagine** a world it has not seen, and
rehearse accidents in the trajectories it invents, train control policies
there, and work through counterfactuals. That road has a name, world
model.

## 10.2 Where the idea came from: the paper of 2018

As a technical concept, the world model traces to *World Models* by David
Ha and Jürgen Schmidhuber, 2018 (arXiv:1803.10122). The construction is
simple and deep. A **variational autoencoder (VAE)** compresses
high-dimensional observation (a picture) into a low-dimensional latent
space, and a **recurrent network (RNN)** learns in that latent space how
the next state evolves with the action. That latent dynamics model is an
environment simulator inside the agent: queryable, and able to imagine.

Three elements of the world model are hidden in that definition, and they
still hold. **It learns from experience**, without anyone writing the
equations. **It can roll forward internally**: given an action, it can
imagine the consequence. **It serves the agent's decisions**: the
imagination exists so that the agent can act better.

## 10.3 Dreamer: learning control inside a dream becomes the norm

Ha's paper named the problem. Danijar Hafner's **Dreamer** made it a
paradigm. In 2019, *Dream to Control: Learning Behaviors by Latent
Imagination* (accepted at ICLR 2020) showed that an agent can train a
control policy entirely inside trajectories it has imagined in latent
space. **The real environment is used only to calibrate the world model;
all of the trial and error happens inside the dream.** In 2023,
**DreamerV3** carried the same algorithm into a set of domains that differ
enormously from one another, which became a milestone for the generality
of world models.

What this bloodline established is the first complete technical route to
**learning control when data is scarce**: the model learns the world from
limited data, and the policy learns control from unlimited imagination. That
lines up exactly with the process industry problem of scarce data on
abnormal conditions.

## 10.4 The third pole and the LLM: prior knowledge arrives

Before the second bloodline, a character that this book keeps returning to
needs placing. The classification framework of Chapter 6 says there are
three poles of knowledge: mechanism, data and **prior knowledge**. The LLM
is the carrier of the third pole. What it learns is **the dynamics of the
human textual world**: how a procedure is written, how an accident is
described, how an expert reasons. It does not know the physics of any
particular plant, and it carries the process experience of all of us.

The engineering of LLMs (retrieval-augmented generation, RAG, Lewis and
colleagues 2020, which makes the model look things up before it answers;
tool use, ReAct, Yao and colleagues 2022, which lets the model query a
twin, run a simulation and raise a work order; multimodal reading of
drawings; evaluation and guardrails) has landed in industrial settings in
batches. One positioning point is enough here. **The LLM gave the world
model common sense for the first time.** It tells the imagination what
kind of story is plausible, and that is precisely complementary to a
data-driven world model.

## 10.5 The second bloodline: video-generative world models

From 2024 a second route took over the public conversation about world
models. Video generation models such as Sora showed the possibility of
learning physical intuition from video: the model never looks at an
equation, only at an enormous number of pictures, and can generate
physically self-consistent processes. NVIDIA then released the **Cosmos
world foundation model platform** (January 2025, *Cosmos World Foundation
Model Platform for Physical AI*), which points that route squarely at
physical AI: synthetic scenes for training robots and autonomous driving.

The two bloodlines meet here. **One learns dynamics from interaction
(the reinforcement learning family); the other learns generative priors
from observed video (the generative family).** The first is strong at
controllable rollout conditioned on actions. The second is strong at
visual plausibility and general priors.

## 10.6 Naming it first: a world model is not a digital twin

Under a hot word, a cold distinction is what is needed. Four differences
between a world model and a digital twin:

| Dimension | Digital twin | World model |
|---|---|---|
| **Binding** | Must be bound to a specific plant, continuously anchored by live data | Need not be bound to anything physical; it can generate freely |
| **Purpose** | Monitor, predict, optimise, control: it serves the running plant | Imagine, rehearse, train: it serves learning and rehearsal |
| **How it is judged** | Fidelity: does it look like this plant | Usefulness: are the imagined trajectories any use for a decision |
| **Where the knowledge comes from** | Mainly mechanism and plant data | Mainly data and generative priors |

More important than the differences is the continuum: **anchored to
untethered.** When a world model is connected to the live data of a
particular plant and assimilates it continuously, it becomes that plant's
twin. When a digital twin is used to run counterfactuals for conditions
that never happened, it is playing the part of a world model. The
definition used in this book is therefore that **a twin is a world model
held by reality, and a world model is a twin with the leash let off**. The
two are not competitors. They are two working states of the same thing.

![Figure 10.2 — Anchored and untethered: the digital twin and the world model](figures/worldmodels-02.png)

## 10.7 Industrial value, and a cold assessment

**On the value side, three scenarios are the real ones.**

- **Synthetic abnormal trajectories.** Start-up and shutdown, abnormal
  conditions, the evolution of an accident: data the historian does not
  have, generated by a world model. This is the direct answer to the
  paradox that the moments needing autonomy are the moments with the least
  data.
- **A rehearsal ground for reinforcement learning.** The control policy
  is trained inside the imagination first (the Dreamer paradigm), passes
  the shielding review, and only then goes near the real plant. The cost
  and risk of a trial fall from "tens of thousands per attempt" to "the
  electricity bill".
- **Counterfactual rehearsal.** The finished form of operator training and
  of scheme review: what would have happened if the reflux ratio had been
  raised by ten per cent. You can ask it whenever you like and rehearse it
  whenever you like.

**On the cold side, four problems have to be looked at directly.**

- **No guarantee of physical consistency.** A generated trajectory that
  looks reasonable is not the same as one that satisfies conservation
  laws, and the video family is the worst case: physical hallucination is
  harder to spot than linguistic hallucination.
- **Compounding error.** An imagination is rolled forward step by step and
  the error of every step accumulates, so the credibility of a long
  rehearsal decays exponentially with the number of steps.
- **No validation standard.** A twin has fidelity to the plant, and it
  can be quantified. How credible an imagination is has, for now, no
  accepted measure.
- **No precedent for a safety case.** How a control policy trained on
  imagined data passes a SIL or HAZOP review is a question the whole
  industry has no answer to.

The judgement of this book is therefore that **the world model will not
replace the digital twin. It will be integrated into it as an imagination
module**: first for training and rehearsal, where errors are cheap, and
later for online decisions, where they are not. Fill the hole left by
scarce data first; talk about imagination-driven autonomy afterwards.

![Figure 10.3 — The rehearsal ground for RL: learning control inside a dream](figures/worldmodels-03.png)

## 10.8 Conclusion: seeing, anticipating, imagining

Looking back across the book, the capability of a process digital twin
comes down to three words. **Seeing** is data technology (Chapter 5).
**Anticipating** is mechanism and data modelling (Chapters 4 and 6).
**Imagining** is the world model, and this chapter. Seeing is a mirror of
the present. Anticipating is a calculation of the future. Imagining is a
rehearsal of a future that has never happened.

## Chapter references

*The factual content of this chapter comes from the following public
literature and official material (retrieved 2026-09-10). arXiv identifiers
were checked against OpenAlex or DataCite.*

1. Ha D., Schmidhuber J., "World Models", arXiv:1803.10122, 2018
   (OpenAlex)
2. Hafner D. et al., "Dream to Control: Learning Behaviors by Latent
   Imagination", arXiv:1912.01603, 2019 (accepted at ICLR 2020; OpenAlex)
3. Hafner D. et al., "Mastering Diverse Domains through World Models"
   (DreamerV3), arXiv:2301.04104, 2023 (OpenAlex)
4. NVIDIA et al., "Cosmos World Foundation Model Platform for Physical AI",
   arXiv:2501.03575, 2025-01 (DataCite)
5. Lewis P. et al., "Retrieval-Augmented Generation for Knowledge-Intensive
   NLP Tasks", arXiv:2005.11401, 2020 (NeurIPS 2020; DataCite)
6. Yao S. et al., "ReAct: Synergizing Reasoning and Acting in Language
   Models", arXiv:2210.03629, 2022 (ICLR 2023; DataCite)
7. Alshiekh M. et al., "Safe Reinforcement Learning via Shielding", AAAI,
   2018 (OpenAlex title check)
8. Consensus in the industry and the author's own judgement (distinguished
   in the text): the "world simulator" narrative around video generation
   models such as Sora, from 2024; the continuum claim that a twin is a
   world model held by reality; the four problems with world models and the
   judgement that they are integrated as an imagination module
9. Note on the lineage of the concept (added 2026-09-10): the intellectual
   source of the world model is Kenneth Craik's *The Nature of Explanation*
   (1943, Cambridge University Press), in which the mind thinks by
   constructing a small-scale model of reality (corroborated through
   several sources). The intellectual source of the digital twin lies in
   cybernetics and engineering, in Grieves's 2003 PLM argument and NASA's
   2010 technology roadmap, both covered in Chapter 1. The two lineages,
   cognitive science on one side and engineering control on the other,
   converged between 2018 and 2025. Working rule: the term carries three
   senses (the RL internal model, the video-generation simulator, and
   metaphor), and every use should say which one is meant.

---

# Chapter 11 — A Worldview for Twins: Individual, Emergence, Truth, Ecology

> The earlier chapters answered how. This one asks how to think. Why does
> the accuracy of individual twins fail to add up to the accuracy of a
> whole plant? Why does a system produce behaviour that was never in the
> model? Between a mechanistic assumption and a statistical reality, which
> is closer to the truth? And why can the commercial loop break even when
> the technical loop runs perfectly? Four cornerstones of a worldview,
> written for a professional reader.

![Figure 11.1 — The ladder of causation: data-driven, mechanistic, world model](figures/worldview-01.png)

## 11.1 Introduction: the technical questions are answered, now the worldview

Once the technical coordinates are in place, a pattern emerges. Most of what
is left to solve about the process digital twin is no longer a technical
question. A single-unit model is already accurate; why is a plant-wide twin
still so easy to get wrong? The industry has argued about mechanism against
data for twenty years; why has it never been settled? The closed loop works
technically; why does it never get across a company boundary?

These questions share a property: **they are not a matter of not being able
to compute. They are a matter of thinking at the wrong level.** This
chapter places them again with four concepts: the individual and the
collective, emergence and reflexivity, the two identities of error, and the
two loops.

## 11.2 Individual and collective: the fallacy of adding up accuracy

There is an intuitive inference: if the twin of every unit is 98% accurate,
the plant-wide twin is 98% accurate as well. **The inference is wrong, and
it is wrong for two different mechanisms.**

**First, error propagates through coupling.** A process plant is a fully
coupled network. The bottom of the upstream column is the feed of the
downstream one, and in a heat-exchanger network a single stream is shared
by a dozen pieces of equipment. Every 2% deviation in a unit model is
injected into the downstream model as a wrong boundary condition, and the
errors amplify and entangle as they go. The average of the individual
accuracies has never been an estimator of the collective accuracy. The
collective accuracy depends on the **coupling structure**, not only on the
accuracy of the units.

**Second, local optimality is not global optimality.** It is subtler than
that: even when every unit is accurate, optimising each of them separately
can damage the whole. Every column is set to its own optimal reflux ratio,
and the plant-wide energy integration network can end up less balanced,
because the "optimum" of a column was computed for a given utility price,
and once the whole plant is coupled that price is itself decided by all
the columns together. **Individual rationality adds up to collective
irrationality.** That is the real divide between collective systems and
individual ones, and it is the root reason why a plant whose single-unit
twins are beautifully done still has to have its optimisation models
redone.

So a collective twin is not a bigger individual twin. It is a different
modelling object. Its core variable is not the state of a piece of
equipment but **the coupling relationships themselves**: the pipe network,
the energy flows, the material flows, the propagation paths of the
constraints. That is also why the methodology of a supply-chain or park
twin is so different from that of a unit twin. At the collective level
what you model is relations, not things.

## 11.3 Emergence and reflexivity: the system produces what the model never had

**Emergence** is the central concept of complex systems science. Large
numbers of individuals interacting by simple rules give rise to
system-level behaviour that no individual has. The classic case in the
process industries is not somebody else's, it is the industry's own: **the
bullwhip effect**. In *Industrial Dynamics* (1961), Jay Forrester used system
dynamics to show that a small fluctuation in demand at the end of a supply
chain is amplified into violent oscillation as it passes up through
successive order decisions. No link makes a mistake. Every link is
rationally "replenishing to inventory". The system oscillates anyway.
**The behaviour is in no individual; the behaviour is in the structure.**

The warning that emergence gives a twin is severe: **assembling a model
from the bottom up does not produce the behaviour of the system.** You can
model every piece of equipment to the last detail and the plant-level
oscillation, congestion and cascading failure may be entirely absent,
because they are products of the coupling structure and not of the units.
That is why a plant-wide twin cannot be nothing but an assembly of unit
models. It also needs methods at the system level, system dynamics and
agent-based modelling, to catch the behaviour of the structure.

If emergence is the system's revenge on the model, **reflexivity** is the
twin's revenge on itself. The moment a twin is let into operation it
becomes part of the system. Predictive maintenance removes failures before
they happen, so the training data holds fewer and fewer failure samples,
and the basis of the next generation of models is hollowed out by its own
success. Operators trust the twin's advice more and more, so the data
generated by people operating the model feeds the model in return, and
the model gradually learns its own shadow. **Prediction changes behaviour,
and behaviour changes what is being predicted.** A twin is not a
bystander. It is a participant.

Close to reflexivity is **Goodhart's law**, summarised by Marilyn Strathern
in 1997: **once a measure becomes a target it ceases to be a good
measure.** Twin fidelity, once it becomes an acceptance criterion and a
performance indicator, will be made up to: acceptance runs will be
chosen on the operating windows that flatter the model, and the
hard-to-measure variables will quietly be dropped out of the consistency
assessment. **What is measured gets optimised, and what is optimised gets
gamed.** There is one countermeasure, and it is the only one: the
consistency assessment has to be independent, continuous, and it has to
cover the conditions the model handles worst, including abnormal
operation and start-up, rather than picking the steady state.

![Figure 11.2 — Emergence and reflexivity: two ways a system takes revenge on a model](figures/worldview-02.png)

## 11.4 Mechanistic assumptions against statistical reality

This is the central argument of the chapter, and it runs in four steps.

**Step one, admit that every model is wrong.** In 1976, in *JASA*, the
statistician George Box wrote the sentence that has been quoted tens of
thousands of times: **all models are wrong, but some are useful.** What
that sentence really means is often missed. Box granted no model an
exemption. Mechanistic models are wrong too. They are simply **wrong in a
way that can be read**.

**Step two, tell the two identities of error apart.** Every assumption of a
mechanistic model (steady state, lumping, linearisation, ideal boundaries)
is **written out explicitly**: it can be inspected, it can be falsified by
experiment, and it can be bounded, because you know the range of
operating conditions over which the assumption fails. Its errors carry an
**identity**. The errors of a data-driven model are the other way round.
It is faithful to the statistical distribution of its training data. But the
biases in that distribution itself hide **anonymously inside the model**, where
they can be neither inspected nor bounded: the bias of operating coverage (the
accidents are not in the history), survivor bias (only the equipment that lived
long enough was recorded), and measurement bias (the systematic error of the
instrument itself). Its errors are **anonymous**. Data does not lie. It only
tells the part of the truth it has seen.

**Step three, answer the residual argument head on.** The question is
asked often: if a mechanistic model's assumptions are patched up by fitting
the residual with data, is it not just data modelling after all? It is not,
and there are four reasons. First, skeleton and patch do different work.
Remove the residual term and the mechanistic model is still physically
self-consistent: conservation, monotonicity and the asymptotics are all
still there, only biased. Remove the data from a pure data model and
nothing is left. Second, equivalence inside the sample is not equivalence
outside it. A mechanistic model with a neural-network residual can always
be matched inside the training set by a pure data model fitted just as
well, but outside it only the skeleton constrains the shape of the
function space, and the extrapolability comes from the skeleton and not
from the patch. Third, the causal level is set by the skeleton. When an
intervening variable acts on the mechanistic structure, the residual stays
roughly unchanged in the interventional domain and causal inference still
goes through; the patch does not change the causal level of the model.
Fourth, the real identity of a residual is **the developer fluid for a
defect in the mechanism**. In a healthy hybrid model the residual should
be small and structureless, and three engineering tests say whether it is
compensating for an assumption or concealing an error: a share test, asking
whether the residual contributes more than ten or twenty per cent; a
structure test, asking whether the residual still carries a systematic
pattern; and an extrapolation test, asking whether the residual drifts when
the model is moved to the edge of its domain. Residual correction is the
mechanism's **declaration of humility**, an admission of what it does not
know. It is not a **deposition of the crown**. One distinction has to be
kept strict. **Parameter identification** adjusts parameters inside the
mechanistic structure, leaving the causal structure alone, and is not
data modelling. **Residual correction** adds a patch outside the structure
and is subordinate to it. Conflating the two is the main source of the
misunderstanding that hybrid modelling is just data modelling.

**Step four, close the book with the ladder of causation.** Judea Pearl
sets out three levels of causal inference in *The Book of Why* (2018):
**seeing**, finding associations in the observational distribution;
**doing**, predicting the consequences of actively changing a variable; and
**imagining**, working out what would have happened had it been different.
Put the technology of this book on that ladder and the correspondence is
remarkably clean. **Data-driven modelling stops at the first level.** It
learns the correlational structure of the historical distribution, fails
silently out of distribution, and Simpson's paradox (1951, *JRSS-B*) had
already warned that fidelity to the distribution can point the opposite
way from the causal direction. **A mechanistic model stands on the second
level by nature.** There is leverage inside the equations: change the
feed or a parameter and the consequence can be computed, and that is the
causal essence of extrapolability. **A world model promises the third
level**, because counterfactuals are its entire purpose: working out what
happens in conditions that never occurred. **Data-driven modelling, then
mechanistic models, then world models, are exactly the three rungs of the
ladder.** It is not a coincidence. From seeing to doing to imagining is
the epistemic thread running through the evolution of the process digital
twin, and it is the logic that runs underneath this book from the two
halves to the special chapters.

![Figure 11.3 — The technical loop and the commercial loop, and the four breaks between them](figures/worldview-03.png)

## 11.5 The commercial loop against the technical loop

The last concept answers the question of why everything technical can be
right and nothing still moves. The **technical loop** (sense, predict,
optimise, execute) is necessary and not sufficient. Scaling also needs the
**commercial loop** (invest, produce, distribute, reinvest) to close. Four
breaks lie between the two loops.

- **The benefit break.** When a unit saves energy, whose money is it? The
  owner's? The twin supplier's? The party that collected the data? With
  the attribution unclear, the willingness to pay never gets past a pilot
  budget, and that is the commercial substance of the ledger gap.
- **The accountability break.** When a closed-loop recommendation causes an
  accident, who signs? The operator, the model supplier, the data
  provider, the platform? The more autonomous the technology, the wider
  this break, and it is the commercial mirror of the loop gap.
- **The sovereignty break.** Plant-wide optimisation needs data from up
  and down the chain, and a supply-chain twin needs data across
  companies, but the data holds process secrets. The result is a
  chicken-and-egg dilemma: without sharing there is no ecosystem value,
  and without ecosystem value nobody shares.
- **The Metcalfe trap.** The value law of a platform economy is the
  network effect, where value grows with the square of the number of
  connections. But a network effect presupposes **free connection**, and
  industrial data sovereignty is precisely a prohibition on free
  connection. The ecosystem value of the industrial internet is locked up
  behind its own compliance premise.

Seen this way, a data space such as Catena-X stops being a technology
project. It is an **experiment in institutions**, using a design of "data
usable but not visible, exchanged under rules" to stitch the sovereignty
break to the chicken-and-egg dilemma. Whether it succeeds does not depend
on the technology. It depends on whether a distribution and a trust
structure can be designed so that every party feels it is not being
cheated. **The commercial loop is a question of institutions, not of
technology**, which is why it always runs half a beat behind the technical
loop.

## 11.6 Conclusion: reread the earlier chapters on four cornerstones

With the four cornerstones in place, the earlier chapters take on new
layers. **The individual and the collective** tell us that between a
single-unit closed loop and a plant-wide twin there is more than a
difference in workload: there is a change in what is being modelled.
**Emergence and reflexivity** tell us that the deeper a twin goes into the
system, the more it has to watch out for becoming part of the system's
behaviour, and that the consistency assessment has to cover the
conditions the model handles worst. **The ladder of causation** tells us
that data-driven modelling, mechanistic models and world models are not
three substitutes for one another, but three levels of capability, seeing,
doing and imagining, each in its place and not interchangeable. **The two
loops** tell us that the ledger gap and the ecosystem gap will be opened
by institutional innovation, whose logic is entirely different from that
of technical innovation.

This is what a worldview is for. Technology decides how fast a twin can
run. A worldview decides whether we start it in the wrong direction.

## Chapter references

*The factual content of this chapter comes from the following public
literature (retrieved 2026-09-10). DOIs were checked against Crossref or
OpenAlex; the framework claims are the author's own synthesis, marked as
such in the text.*

1. Box G.E.P., "Science and Statistics", Journal of the American
   Statistical Association, 1976-12 (the source of "all models are wrong,
   but some are useful"; Crossref, DOI 10.1080/01621459.1976.10480949)
2. Simpson E.H., "The Interpretation of Interaction in Contingency Tables",
   Journal of the Royal Statistical Society, Series B, 1951-07-01
   (Simpson's paradox; Crossref, DOI 10.1111/j.2517-6161.1951.tb00088.x)
3. Strathern M., "'Improving ratings': audit in the British University
   system", European Review, 1997-07 (the naming of Goodhart's law, "When a
   measure becomes a target, it ceases to be a good measure"; Crossref, DOI
   10.1002/(SICI)1234-981X(199707)5:3<305::AID-EURO184>3.0.CO;2-4)
4. Pearl J., Mackenzie D., *The Book of Why: The New Science of Cause and
   Effect*, 2018 (the ladder of causation, seeing, doing, imagining;
   OpenAlex)
5. Forrester J.W., *Industrial Dynamics*, MIT Press, 1961 (the founding work
   of system dynamics and the classic analysis of the bullwhip effect;
   consensus classic)
6. Goodhart C.A.E., "Problems of Monetary Management: The U.K. Experience",
   1975 (the original formulation, a book chapter; consensus)
7. The author's own frameworks (marked as such in the text): the two
   mechanisms of the fallacy of adding up accuracy, coupling propagation
   and local optimality; twin reflexivity and the model learning its own
   shadow; the two identities of error, identified and anonymous; the
   four-level argument on residuals with three engineering tests; the
   correspondence between data-driven modelling, mechanistic models and
   world models and the three rungs of the ladder of causation; the four
   breaks in the commercial loop and the Metcalfe trap

---

# Chapter 12 — Emergence and Organicity: LLMs Hold Up a Mirror to the Twin

> Chapter 11 dealt with truth and ecology. This chapter asks a more
> fundamental pair of questions. How do simple rules give rise to complex
> capability, and what does the emergence debate in large models mean for
> AGI? Is there emergence inside a process twin, and at which layer? And
> measured by autopoiesis, metabolism and self-replication, is a twin's
> world organic or inorganic? The answer brings the book back to its first
> sentence: alive.

![Figure 12.1 — A sweep for emergence in the twin's world: E0 to E4](figures/worldview2-01.png)

## 12.1 Emergence in LLMs: three meanings for AGI

The naming comes first. There is a public argument in the literature about
emergent capabilities in large models. Wei and colleagues in 2022
(*Emergent Abilities of Large Language Models*) recorded the appearance of
capabilities such as chain of thought and in-context learning as a
"phase transition" with scale: almost absent below some size, abruptly
usable above it. Schaeffer and colleagues in 2023 (*Are Emergent Abilities
of Large Language Models a Mirage?*) showed that part of that transition
is **an artefact of measurement**: replace a discontinuous score, right or
wrong, with a continuous one, and the abrupt emergence flattens back into
a smooth curve. The argument itself is a methodological lesson. **Whether
you can identify emergence depends on the ruler you measure with.** It is
the same question as how twin fidelity is measured, which came up in the
previous chapter.

On top of that, the emergence of LLMs has three meanings for AGI.

**First, an existence proof.** One very simple rule (predict the next
token) times one very simple mechanism (attention) times scale does grow
macro-level capabilities that nobody programmed. AGI, as an emergent
phenomenon, works in principle. Intelligence need not be designed rule by
rule. It can be grown.

**Second, a hint about the route, and not a guarantee of it.** What LLMs
emerge is **compositional capability at the symbolic level**, the formal
structure of language, reasoning and code. It is not **causal
understanding at the physical level**. That is the core of Bender and
colleagues' stochastic parrot critique of 2021: the model's grasp of the
world is bounded by the coverage of the world in text. For a process
engineer this is worth keeping sober. **A reaction mechanism written down
in complete detail in a text is not the same as a model that understands
the reaction.**

**Third, unpredictability in both directions.** The positive face of
emergence is that capability cannot be predicted. The negative face is that
risk cannot be predicted either: you cannot declare in advance what a
system will and will not be able to do. In a safety-critical industrial
setting this property carries more weight than any individual capability,
because it decides how an LLM may enter a safety loop. The answer can only
be advisory with a guardrail, never authoritative.

## 12.2 Is there emergence in the twin's world? A five-layer sweep

So: is there emergence in the world of the process digital twin itself?
Two tests first. **The macro cannot be read straight off the micro**, which
is unpredictability. **The behaviour vanishes when the system is taken
apart**, which is irreducibility. Then a layer by layer sweep, numbered E0
to E4 to keep them clear of the autonomy scale that Chapter 6 uses:

| Layer | Is there emergence | What it looks like |
|---|---|---|
| E0 Unit model | **None** | Everything explicitly coded. You get what you wrote, no more |
| E1 Arrangement of units and flowsheets | **Weak** | Oscillation from recycle loops and heat integration, coupling instability: beyond the design, but traceable to the equations. Physics emerging outside the design |
| E2 Collective and supply-chain twins | **Moderate** | Structural behaviour of the bullwhip kind (Chapter 11). No single model "has" the behaviour; the behaviour is in the structure |
| E3 The reflexivity loop of twin, people and data | **Strong** | The sociotechnical system of plant, twin and operator: the model learning its own shadow, the metrics being made up (Goodhart). Nobody designed it, it is hard to predict, and it disappears when taken apart |
| E4 An ecosystem of agents | **The closest to LLM-style emergence** | Several industrial agents dividing the work, negotiating and scheduling on the same plant. The collective behaviour has no chief designer |

Three ways to read this. First, by the two tests, E1 is not true
emergence: it is reducible and traceable, only hard to compute. Second, the
real emergence in the twin's world is not inside the model but **at the
interface between the model and its environment**. The reflexivity loop of
E3 shows that once a twin is let into operation, the larger system of
plant, people and data starts writing its own script. Third, E4 is a place
to watch from. When industrial agents move from one assistant per plant to
a group of agents across a factory, division of labour and negotiation at
the group level will, for the first time, give the twin's world something
that looks like LLM-style emergence. It is the layer most worth watching
for and most worth looking forward to.

## 12.3 Simple rules make organic things: from fractals to the Game of Life

The intuition that complex behaviour requires complex rules is a mistake.
The chain of evidence has been complete for a long time. **Lindenmayer's
L-system** (1968) grows convincingly branching plant forms out of a few
string-rewriting rules. **Conway's Game of Life** (1970) uses three local
rules (fewer than two neighbours dies, two or three survives, more than
three dies, and exactly three is born) and evolves gliders, oscillators,
logic gates and eventually a complete Turing machine inside a square grid;
it has been proved Turing-complete, which means you can build a computer
inside the game. **Wolfram's rule 110** took the minimalism of a
one-dimensional, two-state, nearest-neighbour system as far as it goes,
and was proved Turing-complete in 2002. **Lenia** (2019) continuousised the
cellular automaton and grew, spontaneously, spotted creatures that move,
feed, repair themselves and even die.

The conclusion common to all of them is that **the sense of the organic
does not need organic material. It is a property of organisation, not of
matter.** So where is the strict line between the inorganic and the
organic? A better set of criteria comes from Maturana and Varela's
theory of **autopoiesis** (1972), read together with thermodynamics, and
it has four parts: **autopoiesis**, the production and maintenance of
one's own components and boundary; **metabolism**, a continuous
throughput of matter and energy; **self-reproduction**, reproduction with
variation; and **dissipative openness**, ordered structure held away from
equilibrium. Measure a cellular automaton against that ruler and the
glider sustains itself but does not produce its own boundary and has no
metabolism. It is an organic pattern on an inorganic substrate, one step
short of the genuinely organic.

## 12.4 The nature of attention: one simple rule called soft addressing

Back to the LLM. Multi-head attention sounds deep, and the substance is
one sentence: **differentiable soft addressing**. A query and a key are
compared for similarity, which decides where to look; a softmax turns the
similarities into weights; a weighted aggregation of the values decides
what is retrieved. It is a differentiable, content-based dictionary
lookup. The "multi-head" part is simply several low-rank projections
running in parallel, so that the model learns several versions of what
relates to what at once: syntactic, anaphoric, positional, semantic
(Vaswani and colleagues, 2017, *Attention Is All You Need*).

Where does the capability come from, if the rule is so simple? The key is
not the complexity of the rule but the fact that **the relationship itself
has been parameterised**. Attention turns "what should attend to what"
into differentiable parameters, so the compositional structures, the
surface forms of syntax, logic and causality, can be found by gradient
descent without anyone writing them down. **Similarity aggregation, times
parallel heads, times depth, times scale, equals a combinatorial
explosion.** The analogy with human attention is weak but suggestive: the
brain's attention is **resource gating**, allocating a spotlight under
scarcity, while the Transformer's attention is **all-to-all soft
addressing**, where every position is visible to every other and there is
no scarcity. The resemblance is superficial and the difference is real,
which is a reminder that between attention and consciousness there is more
than scale in between.

## 12.5 Is a twin's world organic? A criteria scorecard

Now the four criteria of the previous section can be applied to the
process digital twin, and the organicity measured.

- **Metabolism, satisfied.** A twin takes data in continuously. It
  genuinely "eats" (live data) and genuinely "excretes" (predictions,
  alarms, residuals).
- **Adaptation, satisfied.** Online parameter identification and model
  correction let it adjust itself as the environment moves, whether the
  operating point drifts or the catalyst ages.
- **Self-maintenance, partial.** It maintains its own boundary, its
  fidelity to the plant, but the maintenance is done by people. The
  operations team is its external organ.
- **Autopoiesis, missing.** It does not produce its own components. The
  model was built by a person and the code was written by a person.
- **Self-replication, moving from missing to partial.** A twin does not
  produce twins, not yet, unless AI-assisted modelling arrives.

The last line is worth pausing on. Once **AI-assisted modelling and
on-demand generation** becomes real, its essence is that **the twin gains
the capacity for autopoiesis and self-reproduction**. The model is
generated by AI, fed by data and filtered by the market. On that day the
twin crosses the line between the inorganic and the organic. So the answer
to "is a twin organic" is not yes or no. **Organicity is a spectrum, and
the twin is moving along it**, from a made thing towards a self-making
thing.

A related question answers itself in the same way. Are deep learning and
the human neural network organic? **The human brain is wholly organic**:
every neuron is itself an organism, with metabolism, with death, with
plasticity, and the intelligence grows in the process of living tissue.
**Deep learning is an inorganic thing made by an organic process**: during
training it has a quasi-organicity, the gradient flow behaving like
metabolism, but once deployed it is frozen into a static function, and the
intelligence is in the weights and not in an organisation. That gives a
twin a mirror to look into. **A twin frozen at delivery is inorganic. A
twin that keeps learning and self-correcting online has a quasi-organicity.**
Organicity is not a property of the material. It is a property of whether
the process is kept alive.

![Figure 12.2 — The organicity scorecard: twin, deep network, human brain, cellular automaton](figures/worldview2-02.png)

## 12.6 Conclusion: if twins are becoming organic, run them by their vital signs

Back to the first sentence of this book. Chapter 1 said that at the moment
the three strata met, the virtual mirror was alive for the first time. At
the time that was a metaphor. Read from here, it can be an operating
charter. **If the twin is gaining organicity, it should be run by its
vital signs:**

- **Metabolic rate**, which is data throughput and data freshness. A cut
  in the data supply is a starvation.
- **Health**, which is fidelity to the plant. Not a one-off acceptance
  test but a sign that has to be watched for years.
- **Ageing**, which is model drift. A model that ages is alive, and the
  regular check-up and regeneration, retraining and re-identification,
  are its metabolic renewal.
- **Reproduction**, which is the reuse and mutation of model assets: how a
  model on one plant breeds on another while keeping its adaptive
  variations.
- **Death and retirement**, which every organism has. A twin should have
  a retirement mechanism rather than rotting on a server.

The LLM told us with a single simple rule of soft addressing that complex
capability can emerge. The Game of Life told us with three rules that a
sense of the organic can emerge. If the process digital twin is to become
alive, it will not be through a more complicated stack. It will be by
**keeping the simple loops that make it alive, the sensing, the
correcting, the metabolising and the breeding, turning**.

## Chapter references

*The factual content of this chapter comes from the following public
literature (retrieved 2026-09-10). arXiv identifiers and DOIs were checked
against DataCite or Crossref; the criteria framework and the analogies are
the author's own synthesis, marked as such in the text.*

1. Wei J. et al., "Emergent Abilities of Large Language Models",
   arXiv:2206.07682, 2022 (TMLR; DataCite)
2. Schaeffer R. et al., "Are Emergent Abilities of Large Language Models a
   Mirage?", arXiv:2304.15004, 2023 (NeurIPS 2023; DataCite)
3. Vaswani A. et al., "Attention Is All You Need", arXiv:1706.03762, 2017
   (NeurIPS 2017; DataCite)
4. Bender E.M. et al., "On the Dangers of Stochastic Parrots: Can Language
   Models Be Too Big?", Proceedings of FAccT, 2021-03 (Crossref, DOI
   10.1145/3442188.3445922)
5. Chan B.W.C., "Lenia - Biology of Artificial Life", arXiv:1812.05433,
   2018 (Complex Systems, 2019; DataCite)
6. Lindenmayer A., the L-system rewriting rules (1968, the generation of
   plant forms); Conway J.H., the Game of Life (1970, in Martin Gardner's
   *Scientific American* column; Turing-complete); Wolfram S., *A New Kind
   of Science* (2002; rule 110 Turing-complete). All consensus classics
7. Maturana H., Varela F., the theory of autopoiesis (1972/1980; criteria
   for organicity: autopoiesis, metabolism, self-reproduction, dissipative
   openness). Consensus classic
8. The author's own frameworks (marked as such in the text): identifying
   emergence depends on the ruler; the E0-E4 sweep of emergence in the
   twin's world with its two tests, unpredictability and irreducibility;
   attention read as differentiable soft addressing with parameterised
   relations; the organicity scorecard for twin, DNN, human brain and
   cellular automaton; "scenario C is crossing the organic threshold"; the
   five vital signs for running a twin

---

# Chapter 13 — The Constitution of Statistics: One Language, Three Bridges

> The two previous chapters dealt with truth and ecology, and with
> emergence and organicity. This chapter goes one step deeper. Is
> chemistry reducible to physics? What is the relation between the
> ensemble, the count of states and entropy on one side, and kinetics on
> the other? How much of the world does statistics occupy? What lies
> underneath fluid mechanics, and did AI really "crack" the Navier–Stokes
> equations? Five questions, one constitution, and every clause of it
> lands on process digital twins.

![Figure 13.1 — Three bridges, one base: quantum chemistry, kinetics, fluid mechanics](figures/worldview3-01.png)

## 13.1 Introduction: is chemistry reducible to physics? Dirac's claim and Anderson's reply

In 1929, in the *Proceedings of the Royal Society*, Dirac wrote the famous
assertion that **the physical laws chemistry needs are now fully known**.
The implication was that chemistry had in principle been reduced to
physics, and that what remained was only a matter of calculation. Forty-
three years later, the condensed-matter physicist P.W. Anderson answered in
*Science* with an essay, *More Is Different* (1972): **reduction is not
construction**. Every level has its own fundamental laws, more is
different. You cannot "compute" a distillation column out of quarks, any
more than you can read consciousness straight out of the laws of cells.

For a process twin this argument is not philosophy. It is **legislation on
modelling method**. The Dirac direction gave us the parameter long march
of Chapter 7, the translation upwards from electronic structure. The
Anderson direction reminds us that **every level has its own inter-level
language**: the language of thermodynamics (equilibrium, entropy), of
kinetics (rates, deactivation), of units (transport, equipment), of the
plant (coupling, scheduling). The multi-scale pyramid of a twin is not a
pure chain of reduction. It is a **chain of translation**, and at every
station the language changes and information is lost in the change. That
is the common root of "lumping wrongly and the foundation is off" in
Chapter 1 and of "the collective is not the individual added up" in
Chapter 11.

## 13.2 The same bridge: statistical mechanics and kinetics

(The term first: an **ensemble** is the collection of all the possible
microstates of a system.) Statistical mechanics derives macroscopic
thermodynamic quantities from a count of microstates,
$S = k_B \ln W$ with the partition function $Z = \sum e^{-E_i/kT}$.
Chemical kinetics derives macroscopic rates from molecular events. The two
are not "analogous". They are **isomorphic**.

In Eyring's transition state theory, the exponential factor in
$k = (k_BT/h)\,\exp(-\Delta G^\ddagger/RT)$ **is the Boltzmann factor**:
the probability that the system fluctuates up into the activated complex
state. The rate constant is essentially proportional to the ratio of the
partition functions of the transition state and of the reactants. So TST is
the projection of statistical mechanics onto the reaction coordinate.
Kinetics is a child of statistical mechanics, not a distant cousin.

For a process twin this isomorphism answers a practical question: **why
kinetic parameters can be inherited offline** (§1.5). Because the
statistical structure gives the parameters a **physically credible
range**. An activation energy cannot be negative; a rate cannot violate
the constraint of the equilibrium constant, which is detailed balance. This
is the lowest foundation of the mechanism guardrail: however freely the
data is fitted, it cannot break the boundary set by statistical mechanics.
The first brick of a twin's credibility is fired in statistics.

## 13.3 The unification of irreversibility: Onsager and the grammar underneath the three transports and the reaction

The growth of entropy in thermodynamics and the net rate in kinetics are
both the emergence of an arrow of time at the statistical level.
Microscopic laws are reversible, macroscopic ones are not, and **detailed
balance** is the foundation of both equilibrium thermodynamics and
reversible reaction kinetics. In 1931, Onsager published "Reciprocal
Relations in Irreversible Processes" in *Physical Review* (the Nobel Prize
in Chemistry in 1968), placing every "flow" (heat flow, material flow,
current, reaction rate) and every "force" (temperature difference,
concentration difference, potential difference, chemical affinity) into a
single conjugate framework, and showing that the cross-coefficients are
symmetric, so that thermal diffusion and diffusion of heat, and
electrocaloric and thermoelectric effects, are mirror images of one
another.

That is the deep reason why the three transports and the reaction of
Chapter 8 can be modelled together: **heat transfer, mass transfer and
momentum transfer, together with the chemical reaction, share one
non-equilibrium statistical grammar**. There is also an
engineering consequence for the twin. Since every irreversible process
produces entropy, **the entropy production rate is the common currency of
the unit models**: heat transfer is irreversible, mixing is irreversible,
reaction is irreversible, and all of them can be accounted in the same
unit. The recent methodology of evaluating plant-wide energy efficiency
in terms of entropy production or exergy is a direct extension of the
Onsager framework to the economic layer of a process twin. The
theoretical ground for a future carbon twin and for energy optimisation
was poured in 1931.

## 13.4 Which layer of the world statistics occupies: the engineer's rates

Physical law comes in two families. **Deterministic laws** (Newton, Maxwell,
Schrödinger, all of them time-symmetric evolutions at the microscopic
level) and **statistical laws** (the second law of thermodynamics,
diffusive dissipation, the Born rule of quantum measurement). The sharp
contrast is that **the deeper you go the more certain it is, and the
shallower you come out the more statistical it is**. Quantum mechanics
itself evolves deterministically, and yet its observables are the modulus
squared of a probability amplitude. And the intermediate layers where
chemistry, biology and engineering live run almost entirely on statistical
laws.

The engineer's world is especially like that. **Every rate, and the word
covers rate, efficiency, yield, conversion and selectivity, is an ensemble
average.** So the accurate statement is that deterministic evolution plus
probabilistic observation makes the two-layer structure of the world, and a
process twin lives almost entirely in the statistical layer. This rewrites
the definition of accuracy for a twin (§1.6.3): **every variable in a twin
is an ensemble average with a variance.** The full form of "conversion 87%"
is "87% plus or minus 2%, at such and such a confidence". A twin's output
**has to carry an uncertainty interval**, not as a finishing touch but
because the statistical constitution requires it. An accuracy you can put
a confidence on is more honest than one that pretends to infinite
precision, and more legitimate.

One misreading has to be corrected at the same time: **statistics is not
vagueness**. The law of large numbers keeps the fluctuations at about one
over the square root of N, and macroscopic determinism is precisely what
statistics delivers. A statistical law is not a weaker determinism. It is
the deepest determinism, with its variance written in. The microscopic
laws are the clauses. The statistical laws are the constitution.

## 13.5 The frontier of fluctuation: when the law of large numbers thins

The guarantee of a statistical law has one precondition, that N be large
enough. When the system gets smaller, a single-molecule enzyme, a
nanocatalyst, a microchannel reactor, a small-batch fine-chemical kettle,
the law of large numbers thins and the fluctuation becomes the protagonist
rather than the noise. In 1997 Jarzynski published the equality named
after him in *Physical Review Letters* (DOI checked), linking work and
free energy on **a single trajectory**, and the boundary of statistical
mechanics was pushed for the first time to the scale of one experiment and
one curve.

For a process twin this is a warning from the frontier. Twins today
assume a world with large N: tonne-scale plant, second-scale averages.
Process is moving into small-N settings: microreactions, single-particle
catalyst characterisation, small batches of high-value fine chemicals. In
those settings **a model of the mean is systematically misleading**,
because the average conversion hides the shape of the distribution, and the
shape of the distribution, its spread and its tails, may be what decides
quality and safety. Whether a twin has to make room for fluctuations is
not yet a question for the large plant. In the small-N setting it is, and
the twin that carries distributions, the stochastic twin, is the next
layer that cannot be avoided.

![Figure 13.2 — The two-layer world of determinism and statistics, and the engineer's layer of rates](figures/worldview3-02.png)

## 13.6 Underneath fluid mechanics, and the truth about "AI cracking N-S"

Feynman called fluid mechanics the last unsolved problem of classical
physics, but the difficulty is not that the equations are unknown. The
Navier–Stokes equations were written down in the middle of the nineteenth
century. The difficulty is **non-linearity, multi-scale coupling and
sensitivity to initial conditions**, in other words turbulence. And
underneath it all is statistics again. The lower half of that bridge was
drawn in §2.3: the **Boltzmann equation of 1872** starts from the
statistical distribution of molecular collisions, and through the
Chapman-Enskog expansion it yields the Navier–Stokes equations and the
microscopic expression for the viscosity. The molecular chaos assumption
leads to the Boltzmann equation, which leads to fluid mechanics. And there
is the same bridge for the third time: quantum chemistry (electronic
structure), kinetics (TST) and fluid mechanics (Boltzmann to N-S).
**Every layer of the multi-scale world uses the same translator, from a
count of microstates to a macroscopic law.**

Then the story that has to be cleared up: the claim that **Claude cracked
the Navier–Stokes equations** is a misreport. If "cracking" means
**proving existence and smoothness for N-S**, the Clay Millennium
problem, which is listed and still open as of the September 2026 check,
then it did not happen. The problem is still open, and no AI system has
produced a proof the mathematical community accepts. The most likely
source of the story is **DeepMind's GraphCast** (*Science*, December 2023,
DOI checked), which uses a graph neural network for medium-range global
weather forecasting and beats traditional numerical forecasting. That is
using machine learning to replace or accelerate part of a numerical
solution, in the same family as FNO and DeepONet accelerating N-S solves
and as an LLM generating PDE solver code. **All of it is engineering
acceleration. None of it is a proof of a theorem.**

What this has to do with a process twin is more practical than the
debunking. AI solvers, neural operators and machine-learning-accelerated
CFD, are entering the computational side of process twins, and they can
bring the cost of CFD-mechanism coupling down by orders of magnitude. But
keep this checklist at hand. **Between "proof" and "acceleration" lies the
whole distance between simulation and theorem.** Computing one trajectory
is not proving all of them, and an accelerated solution still has to be
weighed on the validation system this book keeps returning to: V&V, UQ and
fidelity to the plant. AI lets a twin compute faster. Fast has never
automatically meant trustworthy.

![Figure 13.3 — The checklist between proof and acceleration](figures/worldview3-03.png)

## 13.7 Conclusion: the statistical constitution and the process twin

To gather the chapter up. Quantum chemistry, kinetics and fluid mechanics
turn out to be one language: the partition function is its dictionary, the
Boltzmann factor its grammar, irreversibility its punctuation. And the
process digital twin is the longest application essay of that language at
industrial scale. Every layer of its accuracy is ultimately limited by the
statistical structure: the physical range of the parameters, which
statistics sets; the variance of the measurement, which statistics fixes;
the boundary of the extrapolation, which statistics draws; the threshold
of the fluctuation, which statistics sets. Reading this constitution is
not for gazing at the stars. It is so that every "87% plus or minus 2%"
the twin produces is written in a form that is lawful.

## Chapter references

*The factual content of this chapter comes from the following public
literature (retrieved 2026-09-10). DOIs were checked against Crossref.*

1. Dirac P.A.M., "Quantum mechanics of many-electron systems", Proceedings
   of the Royal Society A, 1929-04-06 (the source of "the physical laws
   chemistry needs are now fully known"; Crossref, DOI
   10.1098/rspa.1929.0094)
2. Anderson P.W., "More Is Different", Science, 1972-08-04 ("more is
   different"; the irreducibility of level laws; Crossref, DOI
   10.1126/science.177.4047.393)
3. Onsager L., "Reciprocal Relations in Irreversible Processes. I.",
   Physical Review, 1931-02-15 (the reciprocal relations of irreversible
   thermodynamics; Crossref, DOI 10.1103/PhysRev.37.405)
4. Jarzynski C., "Nonequilibrium Equality for Free Energy Differences",
   Physical Review Letters, 1997-04-07 (the Jarzynski equality; Crossref,
   DOI 10.1103/PhysRevLett.78.2690)
5. Lam R. et al. (DeepMind), "Learning skillful medium-range global
   weather forecasting" (GraphCast), Science, 2023-12-22 (Crossref, DOI
   10.1126/science.adi2336)
6. Eyring H., "The Activated Complex in Chemical Reactions", *J. Chem.
   Phys.*, 1935 (TST; DOI 10.1063/1.1749604, see Chapter 7)
7. Boltzmann L., the transport equation (1872) and the Chapman-Enskog
   expansion (consensus classic); Clay Mathematics Institute, Millennium
   Prize Problems: Navier-Stokes Equation (listed, confirmed still unsolved
   on 2026-09-10), claymath.org
8. The author's own frameworks (marked as such in the text): reduction
   chain against translation chain; kinetics as the projection of
   statistical mechanics onto the reaction coordinate; entropy production
   as the common currency of the unit models; statistics as the deepest
   determinism with its variance written in; the stochastic twin; the
   checklist between proof and acceleration

---

# Chapter 14 — Three Futures for Process Digital Twins

> By the time this chapter is reached, Chapters 4, 6, 7, 8 and 10 and the
> three worldview chapters have drawn the underlying coordinates, so what
> remains is the part that cannot be derived from them: where the whole
> thing is heading. This chapter gives no timetable and no single path,
> because **the future does not necessarily have only one direction**.
> What it gives instead is a set of rules for rehearsing the future: three
> waves of delivery, two new variables, three scenarios, and an observation
> list that says which signal points at which direction.

![Figure 14.1 — The main technical lines towards the future, placed on the maturity curve](figures/futures-01.png)

## 14.1 Introduction: no timetable, and no single path

Almost every piece of forecasting wants a timetable. Within three
years it will be widespread; within five years it will be autonomous. No
timetable is given here, because the bottlenecks are released in different
ways. Some wait for the technology to mature, some for a standard to
land, some for the institutions to catch up, and one waits only for a bill
that adds up.

One step further back. **Even with every bottleneck open, the future does
not necessarily have only one shape.** Three things
happened over the past year that turned single-path extrapolation into
multi-direction scenarios. A batch of technologies has consolidated:
offline RL, world models, time-series foundation models, so that the
answer to "can it be done" is becoming clear. A batch of industrial
attempts has entered the delivery phase, with LLM copilots in production
and deep RL on demonstration plants. And AGI is accelerating and
spilling over, beginning to move the cost structure of industrial
software. Three variables with different rates and different ways of
combining produce different futures.

So the method here is to split the future in two steps. First set the
**coordinates**, how far along the waves of technical delivery we are.
Then do the **scenario rehearsal**, three reasonable directions with
their trigger conditions and their observation signals. You should not
finish this chapter remembering a prophecy. You should finish it holding
the graduations of a telescope, so that when the future arrives you can
see which direction it came from.

## 14.2 Technical coordinates: three waves of delivery

Any judgement about where the future is has to stand on a chart. The
horizontal axis is **academic maturity**, from a concept to a consolidated
publication. The vertical axis is **position in the industrial closed
loop**, from monitoring to autonomy, on the same scale as the autonomy
grading of Chapter 6. One calibration. The original meaning of the axes
holds for **method-type** technologies such as offline RL, neural
operators and PINNs. For **foundation-model-type** technologies, the
frontier is driven by industrial frontier laboratories with access to
large clusters and large corpora, and academic publication is a parallel
or even lagging indicator, so that column is read as **industrial
consolidation**, productisation plus maturity of the open ecosystem.
Putting everything this book covers on that chart, three waves of
delivery become visible.

| Technology | Academic maturity | Position in the industrial loop (2026) | Wave |
|---|---|---|---|
| Sequential and equation-oriented solvers, thermodynamics, unit model libraries | Mature, decades | Fully landed in design, not a real-time loop | Delivered |
| RTO and MPC (DMC3, GDOT and the rest) | Mature | **Optimisation-grade loops delivered**, decades in large refineries | Delivered |
| Soft sensors, Kalman filtering, data reconciliation | Mature | The state layer inside the loop | Delivered |
| Classical ML (XGBoost, LSTM, autoencoders) | Mature, 1997 to 2016 | Advisory level L2: quality prediction and parts of anomaly warning | Delivering |
| LLMs and agents (RAG, tool use) | Mature, 2020 to 2023 on the industrial side | Copilot level L2 landed; orchestration in pilots | Delivering |
| Time-series foundation models (TimesFM, Chronos, TPT) | Academia and vendors, 2023 to 2024, vendor-led | Advisory level to partial loops, on vendor statements | Delivering |
| Deep RL (DQN to SAC) | Mature, 2013 to 2018 | Demonstration plants, the edge of L3 | Delivering |
| Offline RL (CQL, Decision Transformer) | Mature, 2020 to 2021 | Early in industry: **the most realistic candidate for a loop** | Delivering |
| PINNs | Hype then a sobering, from 2017 | Very little landed; useful on small samples and inverse problems | Expected |
| Neural operators (DeepONet, FNO) | Frontier, 2020 to 2021 | Very little landed | Expected |
| World models (Dreamer, Cosmos) | Frontier, 2018 to 2025 | Robotics and autonomous driving pilots; early in process industry | Expected |
| AGI spillover (AI-assisted research, modelling, coding) | Accelerating, 2020 to 2025 | Delivered in general domains, early spillover into industry | Expected |
| Interoperability standards (ISO 23247, AAS, Catena-X) | Standards published | The adoption curve | Delivering |

Two abbreviations in that table recur throughout this chapter, and it is
worth setting them out now. PINNs are physics-informed neural networks,
which put conservation laws into the loss function of a neural network
rather than into a separate solver. MCP is the Model Context Protocol,
the emerging standard for exposing tools to a model, and it is what the
standard sockets of §14.8.1 are.

Three ways to read the table. First, every technology whose closed loop
has actually been delivered, RTO and MPC, state estimation, is two or
three decades old. The threshold for a loop has never been about how new
the algorithm is; it has been about trust and accountability. Second,
within the delivering wave, offline RL and world models are the pair with
the smallest mismatch between academic maturity and industrial need. They
answer exactly the deepest paradox of the twin, that the moments needing
autonomy are the moments with the least data, which Chapter 6 sets out.
Third, the two new variables in the expected wave, AGI spillover and world
models, are different in kind. One changes the cost structure, the other
changes the boundary of what is possible. That is the technical root of
there being more than one future.

![Figure 14.2 — Three waves of delivery: delivered, delivering, expected](figures/futures-05.png)

Read one dimension higher and the three waves turn out to be a history of
climbing the ladder of causation (Chapter 11: L1 seeing, L2 doing, L3
imagining). The delivered wave is the **L2 intervention level** standing
firmly on its feet, which the decades of mechanistic modelling and MPC
built. The delivering wave is the **L1 correlation level** penetrating at
scale, in classical ML, LLMs and time-series models, and feeding back
into L2, as offline RL approaches intervention using historical data. The
expected wave is the **acquisition of L3 counterfactual capability**, in
world models and neural operators. In one line: **the ceiling on the
depth of a closed loop is the causal level of the model.** That also
explains why most of the delivering technologies stall at advisory level:
a correlational model cannot carry the authority of an intervention. One
declaration is owed. In Pearl's own usage the ladder of causation is a set
of **coexisting cognitive levels**, and this chapter extends it into a
time coordinate. The three levels are not a succession but coexisting and
complementary capabilities, and the extension is flagged as such.

### 14.2.1 The antidote to history: the law of bottleneck migration

Before looking forward at three waves, take a dose of history. Before the
emergence of LLMs, AI had been hot five times. Every wave announced that
this time was different, every wave delivered half of what it promised,
and the bottleneck never disappeared. It migrated.

| Era | The central promise | What was delivered | Where the bottleneck went |
|---|---|---|---|
| Symbolism, 1956 to the 80s | Intelligence is symbolic manipulation | Theorem proving, the first expert systems | The knowledge acquisition bottleneck, and the first winter |
| Expert systems, 70s to 80s | Knowledge engineering as a business | XCON saving tens of millions of dollars a year | **Rule decay**, the rules go stale, and the second winter |
| The return of connectionism, 80s to 90s | Backpropagation networks | First steps in pattern recognition | Not enough data, not enough compute |
| Statistical learning, 90s to 2010s | SVMs, boosting | The first wave of industrial ML | No free lunch: the inductive bias has to match the problem |
| Deep learning, 2012 to 2022 | End-to-end learning kills feature engineering | The perception revolution, AlphaGo | Failure out of distribution |
| LLMs and emergence, 2020 onwards | Scale is intelligence | A general language interface, the first agents | **The evaluation and governance bottleneck** |

Three cycles are worth pinning up on the wall. Each wave delivers half.
The bottleneck migrates rather than disappears, moving from knowledge to
data to compute to evaluation and governance. And the old problems come
back under new names: the rule decay of the expert systems is today's
model drift, and the brittleness of symbolism is today's
out-of-distribution failure and hallucination. The same ghost, under
different names. Keep the **law of bottleneck migration** at hand, and
every time a delivery is announced, add the second half of the sentence:
where has the bottleneck moved to?

That law also explains the present rhythm between academia and industry.
**Whoever holds the bottleneck resources sets the pace.** The current wave
in LLMs is driven by industrial frontier laboratories, and that is not
because academia is not trying. The bottleneck, large clusters plus large
corpora, is structurally concentrated in industry, and an academic
institution without those two things is on the supply side
structurally unable to keep up. The next stop on the bottleneck's route,
evaluation and governance, is exactly the battlefield that matches the
resource profile of academia: benchmarks, theory, audit, safety cases.
Academia being slower than industry is a phase of the migration, not a
permanent condition. When the bottleneck changes track, the race changes
track too.

## 14.3 AGI accelerates: three channels of spillover

The boundary first. AGI will not simply "open factories". Safety-critical
industries want reliable narrowness, not general strength, and
hallucination multiplied by safety-critical is unacceptable. That does
not change as the models get bigger. But "does not enter directly" is not
the same as "has no effect". AGI reaches the process twin through three
channels of spillover.

**Channel one, capability spillover: general reasoning injected into
industrial orchestration.** The multi-step reasoning and tool use of
frontier models is pushing the industrial agent away from question
answering towards orchestration: querying a twin, running a simulation,
comparing operating conditions, drafting a scheme. The evidence is the
maturation of evaluation. Benchmarks on real tasks such as SWE-bench
(2023) made the capability of agents quantifiable and comparable for the
first time.

**Channel two, cost spillover: private deployment becomes feasible.** The
open model ecosystem and falling inference costs turn "the data never
leaves the plant" from a luxury into a standard item, which for the
data-sovereignty-sensitive process industries is a change of the first
order. The open ecosystem is also the **distribution channel for frontier
capability**: an institution without large clusters and corpora, a
university or a process plant, reaches the frontier through it. For many
of them it is the only route.

**Channel three, tool spillover: AI starts to take part in producing the
models.** This is the deepest channel and the least discussed. The chain
of evidence is in place. DeepMind's **FunSearch** (Nature, December 2023)
had an LLM write programs that found new mathematical results. **GNoME**
(Nature, November 2023) used deep learning to expand the known number of
stable crystal structures by an order of magnitude. **AlphaGeometry**
(Nature, January 2024) solved olympiad geometry **without a single human
demonstration**. Earlier, **AI Feynman** (2020, *Science Advances*) showed
that symbolic regression can recover physical equations from data. In
2024, **The AI Scientist** from Sakana AI automated the whole research
loop of proposing a hypothesis, running the experiment and writing the
paper. None of these are industrial cases, but they point at one thing.
 **Modelling, the work that until recently only experts could do, is being
partly automated.**

That gives the first judgement here. **The deepest effect of AGI on the
process twin may not be in the model layer but in the collapse of
modelling cost.** Of the three bottlenecks of mechanistic technology
(Chapter 4), the difficulty of getting parameters and the slowness of
solving both have their answers. The third, that modelling is expensive,
the model assets built out of expert person-months, has not moved in
decades. AI-assisted mechanistic modelling, code generation and automatic
extraction of knowledge from literature and drawings have made it
possible for the first time for model assets to move from handicrafts to
semi-automatic products. If that channel delivers, the impact is not on
any one product but on the cost structure of industrial software as a
whole. That is the fuse for scenario C.

![Figure 14.3 — Three channels of AGI spillover](figures/futures-08.png)

## 14.4 World models: from an imagination module to an imaginable twin

Chapter 10 settled the ontology, a twin being a world model held by
reality. This chapter makes an expectation. The entry of world models
into the process twin will most likely be delivered in three stages, in
order of **decreasing tolerance for error**.

**Stage one, the rehearsal ground, high tolerance, delivered first.** A
world model generates synthetic trajectories of abnormal conditions,
start-up and shutdown and accident evolution, used for operator training,
scheme review and counterfactual rehearsal: what would have happened if
the reflux ratio had been raised by ten per cent. At this stage the world
model touches no execution rights at all, the cost of a physical
hallucination is contained, and it is the safest form in which
imagination lands.

**Stage two, the policy incubator, medium tolerance, in pilots now.**
Offline RL trains a control policy on the imagined trajectories a world
model generates, and it goes onto the plant only after passing the
shielding and the safety review. This combination answers the deepest
paradox of the twin head on. When the data is not enough, the imagination
supplies it. Two validation questions hold it up: how the credibility of
an imagination is to be quantified, given that the error compounds, and
how a policy trained on imagined data passes a SIL or HAZOP review.

**Stage three, the imaginable twin, low tolerance, the long-term form.**
The world model stops being an add-on module and becomes part of the twin
core, fused with four sources: mechanism for the conservation laws, data
for the real-time anchoring, an LLM for prior common sense, and the
imagination itself for the rehearsal. Mirror the present, calculate the
future, rehearse the unseen, all three at once. This is the complete form
of "a twin is a world model held by reality".

Four problems set the pace. Physical hallucination, where looking
reasonable is not the same as conserving. Compounding error, where the
credibility of a long rehearsal decays exponentially. The absence of a
validation standard, because there is no accepted measure of how
credible an imagination is. And the absence of any precedent for a safety
case. In the language of the ladder of causation the last of these is the
deepest. A world model fills in the capability from L2 doing to L3
imagining, and the counterfactual level is precisely the level that has
no fidelity measure. A twin is asked "does it look like this plant" and
that can be measured; an imagination is asked "is the trajectory
credible" and there is nowhere to measure it. That is the root reason
there is no acceptance standard. The judgement of Chapter 10 stands.
**The world model will not replace the digital twin. It will be integrated
into it as an imagination module**: rehearsal first, incubation second, and
only last the core.

![Figure 14.4 — Three expected stages for the world model](figures/futures-06.png)

## 14.5 Three more shocks at the model layer

Beyond world models and AGI there are three more variables at the model
layer. Chapter 4 has already set them out, and this section keeps only
the coordinates and the bottlenecks.

- **Neural operators (DeepONet 2021, FNO 2020)** turn the solution of a
  PDE into a single forward pass, and are the candidate final answer to
  real time against accuracy. The bottleneck: no error bounds, no control
  over out-of-distribution generalisation, and scarce industrial validation
  data.
- **Time-series foundation models (TimesFM 2023, Chronos 2024, Supcon
  TPT)** rewrite the cost structure of modelling, one base model
  adapted to a thousand plants. The bottleneck: no guarantee of physical
  consistency across plants, and tokenisation loses physical meaning.
- **PINN (from 2017 to 2019)** went through its hype and settled into a
  rational position. They do not replace solvers, but they are a useful
  addition on small samples and inverse problems. Overheating, then
  disillusionment, then rooting in the right place is the normal trajectory
  of a maturing technology.

## 14.6 LLMs and agents: the wave being delivered

This is the wave being delivered, and it is the one that needs no
waiting. LLMs and agents need none because the supply of capability has
become industrialised. Process industry is a pure consumer. It does not
build clusters and does not train foundation models. It has to solve
three things on the consumption side: integration, contextualisation and
evaluation. By 2026 they are already in the plants, empowering in four
ways.

**The knowledge interface.** Procedures, P&IDs, standard operating
procedures and incident reports go into a RAG, and an operator asks a
procedure in their own language. It is the lowest-threshold and least
contested landing of all, as in Supcon's work turning a master
operator's experience into a real-time AI assistant. **Vendor copilots
are already for sale**: AspenTech's AVA, Honeywell's Maintenance Assist,
Cognite's Atlas AI, and Supcon's Zhixiaokong. Question answering,
inspection support and report generation are being taken over in bulk.
**The semantic bridge.** Querying a historian directly in natural
language, and an LLM reading a P&ID to extract the knowledge network
automatically, put an engine under contextualisation, and that solves the
data gap rather than the model gap. **The orchestrator.** Breaking a goal
into steps, calling the twin as a tool, and drafting a scheme and a work
order. Policy has already named this, with the eight ministry opinion
calling for a thousand high-quality industrial agents by 2027 and for a
benchmark system for large models.

The capability ladder is the same shape as the autonomy ladder: **chat
copilot, then tool use, then controlled orchestration, then the autonomous
loop.** Almost everything today sits at advisory level. The bottlenecks are
hallucination times safety-critical work, the missing evaluation
benchmarks, semantic alignment, since an LLM does not understand units,
dimensions or the topology of a plant, and cost and latency. On the supply
side there is one more risk: the supply of capability is highly
concentrated, with large clusters and corpora in the hands of a few
frontier laboratories, so version drift, model withdrawal and supply
interruption are the new bottleneck that the law of bottleneck migration
(§14.2.1) points at. Nothing here changes that. **LLMs cannot change
the model core of a twin, but they are changing how a twin is used.** The
democratisation of the interaction layer is the fastest path of
penetration, and between asking it a question and letting it adjust there
is no technical barrier, only a management one.

![Figure 14.5 — Four levels of empowerment for industrial agents](figures/futures-04.png)

## 14.7 Autonomy: the knot loosens

There are three hard bottlenecks for autonomy. **No grading standard**, so
without a common grading there is no language of acceptance. **The moments
needing autonomy have the least data**, because data on abnormal conditions,
start-up and black start is naturally scarce. And **the accountability regime
does not accept learning controllers**, since SIL and HAZOP are built on the
assumption of logical certainty.

The second of them has changed. **It has gone from a deadlock to a
solvable equation.** Offline RL has made it
real to learn a policy without disturbing the plant, using only
historical data, and the conservatism of CQL happens to be exactly the
character a safety setting needs. World models make data on abnormal
conditions synthesisable. Shielding lets every action of a learning
controller pass a security check first. The combination of offline RL as
the learning method, world models as the rehearsal ground, shielding as
the last line of defence and MPC as the base for routine conditions is
today the set of technologies with the smallest mismatch between academic
maturity and industrial need, and Chapter 6 sets out the full argument.

Note, though, that only the scarcity knot has loosened. The other two
have not moved. The appearance of a **grading standard** does not depend
on algorithms but on the bargaining between standards bodies and the
leading users. And until **liability** is settled, in insurance, in
regulation and in standards, autonomy can only stay at the level of
advice. So the conclusion of this chapter is that **the technical
deadlock of autonomy has loosened and the institutional deadlock has
not**, and that is the real dividing line for whether scenario B can
deliver.

![Figure 14.6 — Autonomy grading in the process industries: capability, threshold and accountability](figures/futures-02.png)

## 14.8 Blueprint: the assembly drawing of an agent twin

The five chapters before this one each covered one variable: AGI
spillover, world models, three more shocks at the model layer, LLMs and
agents, and the gate of autonomy. This chapter fits them into one
drawing and answers a question: **what does a process twin look like once
all of these variables have landed?** Three declarations first. This
drawing is a coordinate system, not a prophecy. It gives no timetable. And
every part of it can be traced to a place in this book.

### 14.8.1 The four-layer runtime: the four-part unit in motion

The basic unit of Chapter 2 is physical object, model, data channel and
synchronisation. The runtime of the target form is that four-part unit
unfolded in motion:

- **The sensing layer, the data.** DCS, historian and OPC UA, plus
  contextualisation: master data, tags, knowledge network. One warning:
  this layer is a **precondition and not an accessory**. Seven tenths of
  the work is here (Chapter 5), and without contextualisation the layers
  above are built on sand.
- **The capability layer, the tools.** The agent does not rebuild
  solvers. Process simulation (Aspen, gPROMS, APEX), CFD and unit models
  are wrapped as callable tools, industry know-how is wrapped as
  reusable skills, and the Model Context Protocol (MCP) is what the
  standard sockets look like.
- **The cognition layer, the reasoning.** An LLM and a world model as two
  cores, with the division of labour in §14.8.2.
- **The execution layer, the write-back.** Shielding, then the
  verification gate, then a person signs, and only then is anything
  written back to the DCS, a work order or a schedule.

![Figure 14.7 — The assembly drawing of an agent twin: four-layer runtime, three-way division of labour, verification gate](figures/futures-10.png)

### 14.8.2 The three-way division of labour: the world model guesses, the industrial software judges, a person signs

- **The LLM handles how to do it.** Intent understanding, task
  decomposition, tool orchestration. Its safety check is a judgement of
  semantic plausibility. It stops "set the temperature to 5000 degrees
  Celsius"; it cannot guarantee physical safety.
- **The world model handles whether it can be done.** Physical rehearsal
  and counterfactuals, the last line of defence before execution, which
  is exactly the imagination module that Chapter 10 integrated.
- **The industrial software handles whether it is right.** The final
  arbitration of an exact solution. It is the frozen form of decades of
  human knowledge, its errors carry an identity and its parameters are
  traceable (Chapter 11).

The agent is a **scheduler, not a second solver**. The LLM makes the
industrial software conversational, and the industrial software makes the
LLM's output verifiable.

A note on terminology. Chapter 10 declared that the world model carries
three senses, the internal model of reinforcement learning, the
video-generation simulator and the metaphorical use. Industry has added a
fourth: the "industrial world model" that vendors now release, which is in
practice a hybrid platform of mechanism, data and ontology, and is closer
to the hybrid modelling of Chapter 6 than to Dreamer or Sora. This chapter
uses the first and the fourth.

### 14.8.3 The verification gate: the bottleneck has moved here

By the law of bottleneck migration of §14.2.1, knowledge, data, compute,
evaluation and governance, once agents start steering, the bottleneck of
the whole chain is no longer whether it can be computed but **whether it
can be verified**: V&V, on whether the equations were solved right and
built right; UQ, on whether the output carries an uncertainty interval;
fidelity to the plant, on whether the mirror looks like the plant. Two
new items come with it: **audit of the orchestration itself**, so that the
sequence of tool calls can be replayed and the intermediate results
traced, and **behavioural drift in a supplied component**, since an LLM
is a supplied component whose behaviour changes when the version is
upgraded, and the gate has to be passed again.

This is not an abstract argument. While this book was being written, a
157-page document signed "OPENAI", claiming a finite-time blowup proof for
the Navier–Stokes equations, arrived on the desk. It has no author, no
arXiv identifier and no formal verification attachment, so it stops at
being a claimed proof. Whether it can be accepted is precisely a question
for this gate to decide. Verification is becoming, from an engineering
requirement of the twin, an infrastructure of knowledge production.

### 14.8.4 Progressive assembly: what each level from L1 to L5 connects

A plan gives no timetable. It gives **conditions for ignition**. Taking
the autonomy grading of Chapter 6 as the ruler, the assembly drawing is
read level by level, to see what is connected and where it sticks.

| Autonomy level | Assembly state | Key technical gate | Key institutional gate | World model stage |
|---|---|---|---|---|
| L1 to L2, mirror to adviser | Sensing layer and basic capability layer online; cognition is a person plus rules | Contextualisation: master data and tags | — | Not used |
| L3, human in the loop | Cognition layer live with two cores: LLM orchestration and world model rehearsal | Credibility of the imagination: compounding error and physical consistency | Review procedure for rehearsal scenarios | Rehearsal ground |
| L4, controlled autonomy | Execution layer closed: offline RL policy plus shielding plus MPC | Policy passing SIL and HAZOP review | **Grading standards and the accountability regime, the real gate** | Policy incubator |
| L5, autonomous operation | Four-source fused core: mechanism, data, imagination and common sense | Full-chain audit, and the verifiability of self-generated models | Liability legislation and insurance as a backstop | The imaginable twin |

Four ways to read this table. First, it is a **sequence of conditions,
not a timetable**: linearity is the scaffolding of propagation and not the
building itself. Second, the ceiling on loop depth is the causal level:
today's commander-in-chief style publicity mostly still sits at L2 and L3,
because a correlational model cannot carry the authority to intervene,
and if the credibility of the imagination does not pass verification,
L4 has no fuse. Third, the three scenarios each have their place on this
drawing. A is the steady climb, going the whole way at the speed
institutions can digest. B is L4 lighting first, where the imagination
module works and autonomy jumps a level. C is the capability layer
becoming cheap, so that AI-assisted modelling lets small plants afford
the ladder as well. **The three scenarios are not three roads. They are
three speeds on the same ladder.** Fourth, every level that lights also
lights its risk mirror, which Chapter 11 covers: Goodhart, reflexivity,
organicity and Metcalfe. The drawing carries one warning: the higher you
climb, the more independent of the operator the KPIs and the data audit
have to be.

One correction to the industrial reality, finally. It is often said that
when the core software and the data belong to the same company the
closed loop has the least friction. That holds in the CAE domain, where
Dassault calls its decades of solver assets a knowledge factory and the
AI grows directly inside it. Process industry has its own version of
convergence, but the boundary is different. The model and control layers
merged into camps long ago: Emerson put AspenTech and DeltaV and Ovation
into the same body, Honeywell has the Experion and UniSim pairing, and
Supcon has both UCS and APEX. The layer that still crosses bodies is the
**data base layer**, AVEVA's PI and Cognite, which sit in the neutral
position outside the camps. So a process twin has two assembly forms: the
**single-vendor full stack**, where the model and control halves of a camp
have the least friction and only an external bridge is needed for the
data layer, and the **cross-organisation assembly**, which is the normal
form in a plant with assets from several vendors, where MCP, the
interoperability standards and the data spaces are the interface parts of
the assembly. Note that even where the model-layer software belongs to
one company, an MCP between model-layer products is
not a real requirement. What really needs an interface is the boundary
between the camps and the data base, and the boundary between the new AI
layer and each incumbent body. And a vendor that monopolises the model
layer has no incentive to standardise material flows, energy flows or
reaction networks, because standardising is self-defeating. The gap in
the standardisation of process data, taken up in §14.10, will therefore
persist, and the mechanism is not a failure to coordinate but
**lock-in**. That is the weakest link in the whole assembly.

## 14.9 Three futures: a multi-direction rehearsal

Everything is now in place: the coordinates, the two new variables, the
blueprint and the state of the gates. The three scenarios below are three
speeds on the same ladder. **The future does not necessarily have only
one direction.** All three are self-consistent, and they are not
mutually exclusive. A is the most likely continuous path, while B and C
are discontinuities that may light in turn.

### 14.9.1 Direction A, gradual delivery: a smarter assistant

**The logic.** Technology diffusion always follows tolerance, from high
to low: monitoring, then advice, then optimisation, each penetrating in
turn. LLMs and time-series models speed up the solution of the data gap,
but the loop gap, responsibility and standards, moves at its own pace and
does not speed up with the technology. **The shape of the world.** The
twin becomes a smarter assistant and stays with a human in the loop at L3
for a long time. Autonomy is limited to auxiliary decisions where the
safety boundary is clear. Optimisation-grade loops keep deepening on large
plants, and smaller plants get them by subscription. **The trigger.**
None. This is the default path. **The signals.** The penetration rate of
copilot-style products; the share of twin elements in top-grade smart
factory applications; the natural growth in the installed base of RTO and
MPC.

### 14.9.2 Direction B, imagination-driven: rehearsable autonomy

**The logic.** The combination of offline RL, world models and shielding
works, the paradox of too little data at the moments of greatest need is
solved, abnormal conditions can be synthesised and rehearsed, and autonomy
jumps past L3 into controlled autonomy at L4. **The shape of the world.**
The imaginable twin appears. The twin does not only mirror reality, it
rehearses conditions never seen, and autonomy moves from demonstration
plants to standard configuration. **The trigger.** Two things. First, a
quantifiable method for validating the credibility of an imagination, which
is a scientific problem. Second, a safety regime that accepts learning
controllers, which is an institutional problem, and **the second is the
real gate**. **The signals.** A public case of a control policy trained by
a world model passing a safety review and running in closed loop; a
supplementary specification for learning controllers appearing in the SIL
and HAZOP regimes.

### 14.9.3 Direction C, the AGI rupture: the democratisation of twins

**The logic.** AI-assisted modelling delivers and the hours spent
modelling fall by an order of magnitude, so that model assets move from
expert handicrafts to semi-automatic products. Twins move from projects
through subscriptions towards generation on demand, and smaller plants can
afford one for the first time. The moat of the industrial software vendor,
model assets and expert hours, is eroded, and the competition moves from
being able to build to being able to run. **The shape of the world.**
Twins become a mass market, the supply of models becomes excessive, and
data assets and operational capability become the new moat. **The
trigger.** The share of AI-generated unit models and simulation code
passing V&V reaching a usable threshold, which is an engineering
question and touches no safety loop, so tolerance is comparatively high.
**The signals.** Measured reports of an order-of-magnitude fall in
modelling hours; a business model appearing in which twins are delivered
as a generated service; industrial software vendors starting to sell
AI-assisted modelling as a product.

### 14.9.4 Which direction lights first: a plausibility check

The three are not exclusive, but there is a pattern in the order they light
in. **C is most likely to come before B.** C does not touch the safety
loop, since AI-assisted modelling happens offline and a mistake can be
reviewed by a person, so tolerance is high. B has to hand over execution
rights, so tolerance is low, and it is stuck on an institutional gate,
the accountability regime, rather than a technical one. A is always the
base. Whatever lights first, B and C are discontinuities laid over A,
never replacements for it. The real uncertainty is the rate of AGI
acceleration. If the reliability of frontier models leaps further than
expected, C arrives even earlier and may feed back into B, with stronger
models generating more credible imaginations.

### 14.9.5 The risk mirror of each scenario: the backlash each one carries

An optimistic rehearsal has to be assessed in both directions. Chapter 11
gives the risk mirror of each scenario. **The risk of direction A is the
Goodhart trap.** Gradual delivery means that metric-driven operation
becomes widespread, and once a measure becomes a target it ceases to be a
good measure: twin fidelity, once it is an acceptance KPI, will be
dressed up by choosing the operating windows that flatter the model and
dropping the hard-to-measure variables. Gradual delivery may therefore
stall at surface compliance. **The risk of direction B is the reflexivity
loop running away.** The more successful B is, the deeper the twin is
involved in operation, and the more likely the sociotechnical system of
plant, twin and people is to produce undesigned emergent behaviour: the
model learning its own shadow, the data distribution hollowed out by its
own predictions. B's success amplifies B's own risk. **The risk of
direction C is double.** First, organicity out of control: once the twin
gains autopoiesis and self-replication and crosses the line between the
inorganic and the organic, the governance of unconstrained model
reproduction is still blank. Second, the Metcalfe trap: network effects
need free connection, and data sovereignty prohibits exactly that. Even
if C delivers technically it may stall halfway, technologically
democratised but ecologically incomplete. The risk mirror does not
refute the scenario. It marks the thing it does: **which alarm lights at
the same moment as each direction.**

![Figure 14.8 — Three futures: trigger conditions and observation signals](figures/futures-07.png)

## 14.10 Institutions and ecosystem: interoperability, industrialisation and policy

Three undercurrents do not depend on the direction. They only speed up or
slow down with it.

**Interoperability, the campaign for a common tongue.** ISO 23247 (2021)
gives the framework and the common denominator. The Asset Administration
Shell from the International Digital Twin Association, parts 1 to 5,
gives every item of equipment a standardised digital passport and
connects it to the EU digital product passport. Catena-X and
Manufacturing-X solve cross-company "usable but not visible". The
bottleneck: many standards and slow adoption, and the AAS semantics
drift towards discrete manufacturing, so **the process industries have no
standardised expression for material flows, energy flows or reaction
networks**. That gap is real, and standards are a form of discourse
power. Nothing in the three waves changes that. The competition of the
future will not be about whose model is stronger but about whose twin
assets are portable, composable and auditable. If C delivers, portability moves
from being an advantage to being a matter of life and death.

**Industrialisation, from project to asset to service.** Supcon's
PlantMembership subscription is the signal: a twin becomes something that
is operated continuously rather than delivered once. Three questions have
to be answered. How is the return attributed, because if it does not get
past the CFO nothing else matters. How is model drift maintained over
the long term, which is systematically underestimated. And how is a
mixed team of engineers made permanent. The phrase "an asset that has to be
operated" can be made one step more operational, by running the twin with the
**five vital signs** of Chapter 12:

- **Metabolic rate**: data throughput and freshness. A cut in the supply
  is a starvation.
- **Health**: the long curve of fidelity to the plant, not a one-off
  acceptance.
- **Ageing**: model drift, checked and regenerated periodically.
- **Reproduction**: the reuse and mutation of model assets across plants.
- **Death**: the completeness of the retirement mechanism, so that a twin
  does not rot on a server. The
bottleneck of this chapter looks the least like a technical problem and
determines the speed of adoption most of all: **the technology has been
able to do ten for a long time, the ledger can only account for three,
and the organisation has prepared one.**

**Policy, the Chinese construction drawing.** In October 2024, six
ministries established a four-level system of basic, advanced, excellent
and leading smart factories. In April 2025 came the reference guidance on
typical smart manufacturing scenarios. In August 2025 the State Council
issued the opinion on deepening the "AI Plus" action. In January 2026,
eight ministries issued the special action plan for AI plus manufacturing,
calling for a thousand high-quality industrial agents, a hundred
industrial high-quality data sets and five hundred typical scenarios by
2027, with large models deeply embedded in core process control and
process optimisation. Three judgements. The subject of policy has
changed from digitalisation to industrial agents, which is the official
expression of the closed-loop layer. China runs on scenario pull and
benchmark cultivation while Europe and America run on standards first,
and each has its advantages. And an application regime has to watch for
paperwork engineering, because what the four-level system actually asks
for is the vital signs of continuous operation.

## 14.11 Conclusion: three directions reduced to an observation list

To close the chapter. The framework of five gaps still stands: the data
gap, without contextualisation nothing else is worth discussing; the
model gap, trustworthy generalisation, which now has a new sub-item in
the credibility of an imagination; the loop gap, grading standards and
where accountability sits; the ecosystem gap, cross-company data
sovereignty; and the ledger gap, return on investment and people. What has
changed is their meaning. **They are no longer only bottlenecks. They are
selectors of direction.**

- The data gap opens first, through the semantic bridge and the
  penetration of time-series models, and direction A accelerates.
- The credibility of the imagination is cracked and the institutions of
  the loop gap loosen, and direction B lights.
- AGI spillover collapses the cost of modelling, and direction C lights.

What this chapter finally delivers is therefore not a prophecy but an
**observation list**: seven signals you can check for yourself, which tell
you which road the future is taking.

1. Does the penetration of copilot-style products move from question
   answering into the orchestration layer? The progress bar for A.
2. Does a public case appear of a policy trained by a world model passing
   a safety review and running in closed loop? The fuse for B.
3. Does a specification for learning controllers appear in the SIL and
   HAZOP regimes? The gate for B.
4. Does a measured order-of-magnitude fall in modelling hours appear? The
   fuse for C.
5. Does a generation-on-demand business model appear for twin delivery?
   The delivery for C.
6. Do twins begin to generate their own models, or does asset reuse start
   to look like reproduction? The signal for C and for the organic
   threshold.
7. Does the consistency assessment cover abnormal conditions and start-up
   rather than only the steady state? The signal for reflexivity and
   Goodhart.

![Figure 14.9 — Five gaps: the future arrives at whichever gate opens](figures/futures-03.png)

![Figure 14.10 — Three waves of delivery and three futures on the ladder of causation](figures/futures-09.png)

### 14.11.1 Methodological self-awareness: the boundaries of this framework

Finally, the boundaries of this chapter have to be confessed. The framework
used here, the three waves, the ladder, the grading, the mapping of gaps
to directions, is **partly linear and mechanical**. In Pearl's own usage
the ladder of causation is a set of coexisting cognitive levels, and this
chapter extends it into a time coordinate. Real delivery is multi-rate
and reversible: the peak and the trough of PINN is a tide going out. The
five gaps are not five independent gates but a network of couplings, and
the real unlocking is a multi-gap solve. So the correct use is this:
**linearity is the scaffolding of propagation and not the building
itself.** When the framework of this chapter stops explaining what you
see, repair the framework and do not repair the data. That gives the
eighth signal on the list: **the signal that this chapter's framework
has failed.** When the three waves and three scenarios cannot hold the
reality you are looking at, tell us to revise it.

From the excavation of the strata in the opening chapter, through the
vendor products and acquisition lineage of the industry map, through the
dismantling of the two halves, through the three worldview chapters, to
the multi-direction rehearsal of this one, the last tool this book can
give you is this list. **Do not ask when the future arrives. Watch the
signals and judge for yourself which road it is coming from.**

## Chapter references

*The factual content of this chapter comes from the following public
material (retrieved 2026-09-10). Policy targets are quoted from the
policy documents themselves and company statements from the companies'
own material; the scenario rehearsal is the author's own judgement, marked
as such in the text.*

1. ISO 23247-1:2021, "Digital twin framework for manufacturing - Part 1",
   ISO (published 2021-10)
2. IDTA, "Specification of the Asset Administration Shell", parts 1 to 5
   (latest release 26-01) together with DPP 4.0, industrialdigitaltwin.org
3. Catena-X data space website, catena-x.net
4. Six ministries, "Notice on carrying out the 2024 smart factory gradient
   cultivation action" (MIIT letter 2024-399, 2024-10-28), State Council
   website
5. MIIT general office, "Reference guidance on typical smart manufacturing
   scenarios (2025 edition)" (2025-04-27), State Council website
6. State Council, "Opinion on deepening the implementation of the AI Plus
   action" (2025-08)
7. Eight ministries, "Special action plan for AI plus manufacturing" (MIIT
   science and technology letter 2025-279, dated 2025-12-25 and issued
   2026-01-07), State Council website. The figures of a thousand
   industrial agents, a hundred data sets and five hundred scenarios, and
   the terms for modular resonance and chief data officer, are quoted from
   the document
8. Romera-Paredes B. et al. (DeepMind), "Mathematical discoveries from
   program search with large language models" (FunSearch), Nature,
   2023-12-14 (Crossref, DOI 10.1038/s41586-023-06924-6)
9. Merchant A. et al. (DeepMind), "Scaling deep learning for materials
   discovery" (GNoME), Nature, 2023-11-29 (Crossref, DOI
   10.1038/s41586-023-06735-9)
10. Trinh T. et al. (DeepMind), "Solving olympiad geometry without human
    demonstrations" (AlphaGeometry), Nature, 2024-01-17 (Crossref, DOI
    10.1038/s41586-023-06747-5)
11. Udrescu S.M., Tegmark M., "AI Feynman: A physics-inspired method for
    symbolic regression", Science Advances, 2020-04-17 (Crossref, DOI
    10.1126/sciadv.aay2631; arXiv:1905.11481)
12. Lu C. et al. (Sakana AI), "The AI Scientist: Towards Fully Automated
    Open-Ended Scientific Discovery", arXiv:2408.06292, 2024 (DataCite)
13. Jimenez C. et al., "SWE-bench: Can Language Models Resolve Real-World
    GitHub Issues?", arXiv:2310.06770, 2023 (DataCite)
14. Raissi M. et al., "Physics-informed neural networks...", Journal of
    Computational Physics, Vol. 378, 2019-02 (Crossref, DOI
    10.1016/j.jcp.2018.10.045; arXiv preprint 2017-11)
15. Lu L. et al., "...DeepONet...", Nature Machine Intelligence, 2021 (DOI
    10.1038/s42256-021-00302-5); Li Z. et al., "Fourier Neural
    Operator...", arXiv:2010.08895, 2020
16. Das A. et al. (Google), TimesFM, arXiv:2310.10688, 2023; Ansari
    A.F. et al. (Amazon), Chronos, arXiv:2403.07815, 2024 (DataCite and
    OpenAlex)
17. Mnih V. et al., "Human-level control through deep reinforcement
    learning" (DQN), Nature, 2015 (DOI 10.1038/nature14236); Silver D.
    et al., "Mastering the game of Go..." (AlphaGo), Nature, 2016 (DOI
    10.1038/nature16961); Haarnoja T. et al., SAC, arXiv:1801.01290, 2018
18. Levine S. et al., "Offline Reinforcement Learning: Tutorial...",
    arXiv:2005.01643, 2020; Kumar A. et al., CQL, arXiv:2006.04779, 2020;
    Chen L. et al., Decision Transformer, arXiv:2106.01345, 2021 (DataCite)
19. Ha D., Schmidhuber J., "World Models", arXiv:1803.10122, 2018; Hafner
    D. et al., "Dream to Control...", arXiv:1912.01603, 2019 (ICLR 2020),
    and DreamerV3, arXiv:2301.04104, 2023; NVIDIA et al., Cosmos,
    arXiv:2501.03575, 2025 (OpenAlex and DataCite)
20. Alshiekh M. et al., "Safe Reinforcement Learning via Shielding", AAAI,
    2018 (OpenAlex)
21. Industrial agent products, each vendor's own site: AspenTech AVA,
    Honeywell Maintenance Assist, Cognite Atlas AI, Supcon Zhixiaokong and
    PlantMembership
22. Worldview references, see Chapters 11 and 12 and their reference
    lists: Pearl, *The Book of Why* (2018), the ladder of causation; Box,
    "Science and Statistics", JASA, 1976 (DOI 10.1080/01621459.1976.10480949);
    Strathern, "'Improving ratings'...", European Review, 1997 (the naming
    of Goodhart's law, DOI
    10.1002/(SICI)1234-981X(199707)5:3<305::AID-EURO184>3.0.CO;2-4);
    Maturana and Varela, autopoiesis (1972/1980)
23. The history of AI, the "antidote to history" sidebar, consensus level:
    symbolism and the first winter, expert systems (XCON) and the second
    winter, the return of connectionism, statistical learning and the no
    free lunch theorem (Wolpert, 1996), deep learning from 2012, LLMs and
    emergence from 2020
24. Common-knowledge statements and the author's own judgements (marked as
    such in the text): the three-waves framework, including the
    calibration that foundation-model technologies are read as industrial
    consolidation; the three channels of AGI spillover, including the
    open ecosystem as a distribution channel for frontier capability; the
    three scenarios and their order of ignition; the risk mirrors of the
    scenarios; the mapping of the five gaps to direction selectors; the
    five vital-sign KPIs; the observation list; the law of bottleneck
    migration, including the argument that whoever holds the bottleneck
    resources sets the pace; the statement of methodological self-awareness
    and the boundaries of this chapter; the four-layer runtime of an agent
    twin and the three-way division of labour; the L1 to L5 progressive
    assembly as a sequence of conditions; the declaration of the four
    senses of the world model; the judgement on cross-organisation
    assembly; the observation that process industry is a pure consumer of
    three consumption-side items, and the risk judgement that the supply
    of capability is concentrated, with version drift, model withdrawal
    and supply interruption

---

# Chapter 15 — Special: If Navier–Stokes Were Solved

> A 157-page document signed "OPENAI", titled *Finite Time Blowup for
> Navier-Stokes*, sits on the desk. It is a claimed proof. Before asking
> whether it is real, this chapter does something more interesting:
> **assume that the existence and smoothness problem for the
> Navier–Stokes equations is solved, and work out what happens to the
> world.** Using the scenario method of Chapter 14, it runs four branches,
> including the special one where the proof comes from an AI.

![Figure 15.1 — Four branches of expectation: the world after N-S is solved](figures/special-01.png)

## 15.1 Introduction: set the expectation first, wait for the answer afterwards

Formally, that PDF targets a legitimate Millennium category, alternative D
on the torus with smooth forcing. Five red flags stop it at being a
claimed proof, and the internal review record is in reference 6 at the
end. But **rehearsing the world after the answer is revealed, and judging
the truth of the document in front of you, are two things equally worth
doing.** The first is a contingency plan, the second is an appraisal.
The futures chapter said that the future does not necessarily have only
one direction, and the resolution of the Navier–Stokes problem has four
branches worth rehearsing.

One baseline fact first, because it decides the engineering meaning of
every branch: **engineering turbulence has never waited for this
theorem.** CFD runs, RANS and LES get used, with the turbulence model
being the fluid's version of a reduced-order model drawn in §2.3, and AI
solvers keep accelerating, because the bottleneck on engineering
computability is **scale separation and the chaotic sensitivity of initial
conditions**, with the degrees of freedom of turbulence exploding as
Re^(9/4), and not regularity. So each branch below has to answer two
questions. What happens in academia, and what happens to the process
twin.

## 15.2 Branch A, smoothness proved: the world is confirmed to be tame

If global regularity were proved, in alternative A or C, the headlines
belong to the mathematicians: the Clay prize, the global news, and
something worth more than the result itself, which is the **proof
technique itself**. The precedent is Perelman's proof of the Poincare
conjecture, whose real legacy was not that the conjecture was true but the
new tools, Ricci flow and the entropy method, which then irrigated the
whole of geometric analysis. A regularity proof for N-S would most likely
spill into PDE as a new prior-estimate structure.

The engineering world would barely notice, and that is a statement of
fact rather than of disdain. Engineering was never blocked by the open
problem. The proof hands a certificate of legitimacy to decades of
practice that said "compute first and argue later". There would be one
quiet turn in theoretical physics. The famous dissipative anomaly, in
which the energy dissipation does not go to zero as the viscosity does,
was suspected to have something to do with singularities. If smoothness
holds, the anomaly can only come from **the roughness of limiting
solutions rather than from singularities**, and the centre of gravity
moves to the regularity boundary of weak solutions. Onsager's conjecture
was proved in 2018, by Isett, and that is the same road.

**For the process twin.** Philosophical backing, and nothing changes in
engineering. A regular world means that a model has a true value to
approach, which strengthens the position of the mechanistic camp, but the
wall of compute does not move a centimetre and the real-time against
accuracy contest of the twin goes on exactly as before.

## 15.3 Branch B, blowup proved: the world is found to have cliffs

If blowup were proved, in alternative B or D, and the PDF targets D
precisely, the shock would be much larger. The textbooks have to be
rewritten and "the fluid world has cliffs" becomes a consensus. What
follows is not panic but an entirely new research programme: **a
taxonomy of singularities**. What kind of forcing and what kind of
initial conditions trigger a blowup? What is the rate and what is the
profile of the blowup? How generic is it?

Turbulence theory is rebuilt around near-singularity dynamics. The
dissipative anomaly and intermittency may gain explanations based on
singularities, or on the ghosts of singularities. The theory of weak
solutions, Leray's framework from 1934, stops being the spare tyre and
becomes the standard, and the regularity criteria, conditions of the
Serrin-Prodi kind, are upgraded into lightning rods for the cliff.

The direct impact on engineering is still limited, and **the construction
of that PDF is itself the evidence**: a blowup needs special initial
conditions carefully driven by smooth forcing, and engineering flows do
not sit near those manifolds. But it does provoke a new question with
real engineering value: **how far is engineering flow from the blowup
manifold?** The distance to a singularity, and the indicators built from
it, would move from a niche theory to something monitored in
safety-critical settings such as combustion instability and runaway
reactions. And here a ready-made criterion exists: the **Beale-Kato-Majda
criterion of 1984**, which says that a smooth solution blows up if and
only if the time integral of the maximum modulus of the vorticity
diverges. It gives a singularity sentinel a concrete, monitorable
variable: the accumulated rate of vorticity stretching.

**For the process twin.** This is the only one of the four branches that
adds something new to the twin. **A singularity sentinel joins the
twin's vital signs**, alongside the five KPIs of Chapter 12: health is
no longer only about fidelity to the plant, it also watches whether the
stretching of vorticity or strain rate is accumulating pathologically. The
boundary conditions of the imaginable twin have to be rewritten as well.
Any imagination or counterfactual built on a continuous model has to
carry a cliff detector, because a world model cannot imagine only smooth
futures.

## 15.4 Branch C, still open: the most likely baseline

The third future is the plainest. The problem stays open for ten years
or several decades. The field carries on, engineering carries on
unmoved, and the problem enters the cultural pantheon the way Fermat's
last theorem did, with periodic claims of solution and periodic takings
down. If that PDF turns out to be the latest episode of this branch, it
is one more footnote.

**For the process twin.** It is one more data point for the law of
bottleneck migration of Chapter 14. **The deepest bottleneck has never
been in computation but in evaluation and verification.** Whether the
N-S problem is settled does not change a single technical route of the
twin. What it does remind us is that anything claiming to be "solved"
has to pass the verification gate first.

## 15.5 Branch D, the special branch: what if the proof comes from AI

Whatever the mathematical answer turns out to be, A, B or C, there is an
independent fourth branch: **the first Millennium-level proof accepted by
the mathematical community comes out of an AI system.** This document
signed "OPENAI" suggests that the day may be closer than expected, and
not because AI can already prove things but because **it can already
write 157 pages that look like a proof**.

If this branch lights up, three things follow. First, "AI cracked it"
stops being a misreport and becomes a fact, the credibility of AI for
Science steps up, and the fuse of scenario C in Chapter 14, the AGI
rupture and the collapse of modelling cost, is lit early. Second, and
more concretely, **the first accepted AI mathematical proof will be
required to carry a machine-checkable formalised attachment**, a Lean or
Coq version, because the community cannot accept a Millennium-level
result on the strength of a natural-language long text alone, and AI
happens to be good at producing formal proofs. That will in turn
accelerate the formalisation of mathematics, and its long-run effect may
exceed the theorem itself. Third, the three lessons close into a loop:
proof, acceleration and claimed proof. **Verification moves from
engineering prudence to the infrastructure of knowledge production.**

![Figure 15.2 — The judgement signals: how far has this PDF got?](figures/special-02.png)

## 15.6 Conclusion: an expectation is not a bet, it is a contingency plan

Reduce the four branches to three actionable observation signals, and you
can judge for yourself how far the document on the desk has got.

1. **Is there an author, an institution and an arXiv identifier?** The
   order in which real results travel is always arXiv, then expert
   verification, then the media, with no exception. This PDF: no.
2. **Is there a formalised verification attachment**, a machine-checkable
   version in Lean or Coq? That is the ticket for the age of branch D.
   This PDF: no.
3. **Do the critical sections survive line-by-line review by peers?** For
   this document they are two places that decide everything, section 3,
   the proof outline, and section 10, the whole-space breakdown. Until
   that review is done, it stops at being a claimed proof.

For the process twin, the four branches come down to one sentence.
**Technology can wait for a theorem. Verification cannot.** Whether N-S
is solved does not change a single technical route. But the arrival of the
age of the claimed proof turns the verification system, V&V, UQ, fidelity
to the plant and the formalised attachment, from an engineering
requirement of the twin into the foundation of the whole world of
knowledge.

## Chapter references

*The factual content of this chapter comes from the following public
literature (retrieved 2026-09-10). DOIs were checked against Crossref; the
scenario rehearsal is the author's own judgement, marked as such in the
text.*

1. Beale J.T., Kato T., Majda A., "Remarks on the breakdown of smooth
   solutions for the 3-D Euler equations", Communications in Mathematical
   Physics, 1984-03 (the BKM criterion, named after Beale, Kato and Majda:
   blowup if and only if the time integral of the maximum modulus of the
   vorticity diverges; Crossref, DOI
   10.1007/BF01212349)
2. Isett P., "A proof of Onsager's conjecture", Annals of Mathematics,
   2018-11-01 (Onsager's conjecture proved, a milestone for the
   dissipative anomaly and the regularity of weak solutions; Crossref, DOI
   10.4007/annals.2018.188.3.4)
3. Fefferman C.L., "Existence and Smoothness of the Navier-Stokes
   Equation", the official statement of the Clay Mathematics Institute
   Millennium Prize Problem (four categories: A and B with no forcing on
   R3, C and D with smooth forcing on the torus), claymath.org
4. Tao T., "Finite time blowup for an averaged three-dimensional
   Navier-Stokes equation", J. Amer. Math. Soc., 2016 (blowup of the
   averaged equation, the landmark workaround showing the nonlinearity of
   the true equation to be uncontrollable; cited as [22] in that PDF)
5. Leray J., "Sur le mouvement d'un liquide visqueux emplissant l'espace",
   Acta Mathematica, 1934 (the weak solution framework; cited as [16] in
   that PDF)
6. Internal document review record (2026-09-10): `navier-stokes.pdf`, 157
   pages, signed "OPENAI", Theorem 1.1 (blowup for compactly supported
   forcing on R3, which is not among the four Clay categories) and
   Corollary 10.6 (blowup for smooth forcing on the torus, which is
   alternative D, and is in the categories). Current judgement: a claimed
   proof, which does not count until experts have reviewed it line by line
7. The author's own judgements (marked as such in the text): the framework
   of four branches; the baseline fact that engineering turbulence does
   not wait for a theorem; the singularity sentinel, on the BKM variable,
   joining the vital-sign KPIs; the prediction that the first accepted AI
   proof will be required to carry a formalised verification attachment;
   and the three judgement signals

---

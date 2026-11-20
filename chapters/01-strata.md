# Chapter 1 — Before the Twin: Three Strata That Converged into a Living Model

> From offline simulation to a bidirectional closed loop: a convergence of the
> physical and the virtual that took decades. This chapter excavates the
> strata underneath the term "process digital twin" and answers four
> professional questions. How is a twin different from a simulation? How does
> the argument between mechanism and data end? What actually makes a twin
> more accurate? And where does it go from here?

![Figure 1.1 — Three technical strands converge into a living twin](../figures/core-01.png)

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

![Figure 1.2 — Simulation and twin: the direction of coupling](../figures/core-02.png)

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

![Figure 1.3 — The four-layer software architecture of a process digital twin](../figures/core-03.png)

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

![Figure 1.4 — The multi-scale pyramid: microscopic mechanism scaled up to industrial size](../figures/core-04.png)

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

![Figure 1.5 — Resolving real time against accuracy: offline precision, online speed, data correction](../figures/core-07.png)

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

![Figure 1.6 — Making a twin more accurate: five parts, continuously meshed](../figures/core-05.png)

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

![Figure 1.7 — The future of process digital twins: five directions](../figures/core-06.png)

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

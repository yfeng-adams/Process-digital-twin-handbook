# Chapter 2 — The Lay of the Land: Basic Unit, Time, the Two-Way Bridge, and the Territory We Have Not Touched

> Before laying foundations, one neglected question comes first: what is the
> basic unit of a twin? Then three foundations. Where the time in kinetics
> comes from, with thermodynamics as its asymptote. Why fluid mechanics is
> the only two-way bridge in the chain. And which parts of chemical process
> technology, and which regions of the physical base, this book's twin has
> still not touched.

![Figure 2.1 — The basic unit of a twin: the four-part atom and the granularity spectrum](../figures/foundations-01.png)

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

![Figure 2.2 — Where time comes from: the asymptote of steady-state simulation against the real-time axis of a twin](../figures/foundations-02.png)

## 2.3 Fluid mechanics as the two-way bridge: molecules below, turbulence above

The lower half of the bridge is ready-made. Starting from the Boltzmann
equation, the Chapman-Enskog expansion gives the Navier-Stokes equations and
the microscopic expressions for the transport coefficients. The audit of the
map has to add the upper half: the Navier-Stokes equations are themselves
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

![Figure 2.3 — The foundation list of chemical process technology: covered, named only, untouched](../figures/foundations-03.png)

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

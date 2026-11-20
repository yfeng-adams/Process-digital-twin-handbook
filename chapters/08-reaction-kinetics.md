# Chapter 8 — Supplement III: Reaction Kinetics and the Three Transports

> Chapter 7 gave the source of the parameter long march. This chapter
> reaches its waist: reaction kinetics. How an elementary reaction network
> is lumped into a macroscopic rate an engineer can use. Why kinetics is the
> part of a reaction twin with the highest value density and the fastest
> drift. And how reaction, heat, mass and momentum fold chemical law into
> industrial reality inside a piece of equipment. Two names are settled
> first: kinetics is not a reaction twin, and it is not a universal core.

![Figure 8.1 — The waist of the parameter long march: elementary network, lumped kinetics, unit model](../figures/twins-13.png)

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
half of the three transports. Its conceptual core (the Navier-Stokes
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

![Figure 8.2 — Four layers of coupling: particle, film, bed, flow pattern](../figures/twins-14.png)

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

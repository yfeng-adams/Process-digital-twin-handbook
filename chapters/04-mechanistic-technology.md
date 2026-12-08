# Chapter 4 — Mechanistic Technology

> Two technologies live inside a process digital twin. One turns physical and
> chemical law into models that compute accurately and extrapolate safely:
> mechanistic technology. The other turns plant state into data that keeps
> up and stays visible: data technology. The earlier chapters covered history
> and industry. These two return to the technology itself, and this one takes
> the first half: forty years of argument over solver architectures, the
> thermodynamic floor that decides success or failure, and the four pieces of
> kit that bring a heavy model online.

![Figure 4.1 — The mechanistic technology stack: thermodynamic floor, unit models, whole-plant solving, going online](../figures/twins-01.png)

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

![Figure 4.2 — Two solving philosophies: sequential modular against equation-oriented](../figures/twins-03.png)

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

![Figure 4.3 — The pipeline that brings a mechanistic model online](../figures/twins-02.png)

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

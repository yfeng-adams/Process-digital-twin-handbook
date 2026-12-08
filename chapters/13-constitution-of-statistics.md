# Chapter 13 — The Constitution of Statistics: One Language, Three Bridges

> The two previous chapters dealt with truth and ecology, and with
> emergence and organicity. This chapter goes one step deeper. Is
> chemistry reducible to physics? What is the relation between the
> ensemble, the count of states and entropy on one side, and kinetics on
> the other? How much of the world does statistics occupy? What lies
> underneath fluid mechanics, and did AI really "crack" the Navier–Stokes
> equations? Five questions, one constitution, and every clause of it
> lands on process digital twins.

![Figure 13.1 — Three bridges, one base: quantum chemistry, kinetics, fluid mechanics](../figures/worldview3-01.png)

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

![Figure 13.2 — The two-layer world of determinism and statistics, and the engineer's layer of rates](../figures/worldview3-02.png)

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

![Figure 13.3 — The checklist between proof and acceleration](../figures/worldview3-03.png)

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

# Chapter 7 — Supplement II: Quantum Chemistry, the Deepest Foundation

> Chapter 1 gave the bottom of the multi-scale pyramid in a single line:
> quantum chemistry sources, reaction kinetics translates, the process twin
> applies. This chapter opens the bottom. What quantum chemistry means for a
> twin, in four roles. What it covers, in five blocks. Where industry
> actually uses it, in six scenarios and three routes. And one new variable
> that is changing the rules: how machine-learning potentials make the
> deepest layer callable online.

![Figure 7.1 — The parameter long march: from electrons to the plant twin](../figures/twins-10.png)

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

![Figure 7.2 — The landscape of quantum chemistry: five blocks and one throat](../figures/twins-11.png)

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

![Figure 7.3 — Multi-scale self-similarity: the same offline-to-surrogate structure](../figures/twins-12.png)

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

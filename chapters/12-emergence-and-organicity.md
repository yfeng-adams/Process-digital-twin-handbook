# Chapter 12 — Emergence and Organicity: LLMs Hold Up a Mirror to the Twin

> Chapter 11 dealt with truth and ecology. This chapter asks a more
> fundamental pair of questions. How do simple rules give rise to complex
> capability, and what does the emergence debate in large models mean for
> AGI? Is there emergence inside a process twin, and at which layer? And
> measured by autopoiesis, metabolism and self-replication, is a twin's
> world organic or inorganic? The answer brings the book back to its first
> sentence: alive.

![Figure 12.1 — A sweep for emergence in the twin's world: E0 to E4](../figures/worldview2-01.png)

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

![Figure 12.2 — The organicity scorecard: twin, deep network, human brain, cellular automaton](../figures/worldview2-02.png)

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

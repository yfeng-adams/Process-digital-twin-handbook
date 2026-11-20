# Chapter 11 — A Worldview for Twins: Individual, Emergence, Truth, Ecology

> The earlier chapters answered how. This one asks how to think. Why does
> the accuracy of individual twins fail to add up to the accuracy of a
> whole plant? Why does a system produce behaviour that was never in the
> model? Between a mechanistic assumption and a statistical reality, which
> is closer to the truth? And why can the commercial loop break even when
> the technical loop runs perfectly? Four cornerstones of a worldview,
> written for a professional reader.

![Figure 11.1 — The ladder of causation: data-driven, mechanistic, world model](../figures/worldview-01.png)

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

![Figure 11.2 — Emergence and reflexivity: two ways a system takes revenge on a model](../figures/worldview-02.png)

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
It is faithful to the statistical distribution of its training data, but
the biases in that distribution itself, the bias of operating coverage
(the accidents are not in the history), survivor bias (only the equipment
that lived long enough was recorded), and measurement bias (the systematic
error of the instrument itself), all hide **anonymously inside the model**,
where they can be neither inspected nor bounded. Its errors are
**anonymous**. Data does not lie. It only tells the part of the truth it
has seen.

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

![Figure 11.3 — The technical loop and the commercial loop, and the four breaks between them](../figures/worldview-03.png)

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

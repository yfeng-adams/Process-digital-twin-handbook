# Chapter 14 — Three Futures for Process Digital Twins

> By the time this chapter is reached, Chapters 4, 6, 7, 8 and 10 and the
> three worldview chapters have drawn the underlying coordinates, so what
> remains is the part that cannot be derived from them: where the whole
> thing is heading. This chapter gives no timetable and no single path,
> because **the future does not necessarily have only one direction**.
> What it gives instead is a set of rules for rehearsing the future: three
> waves of delivery, two new variables, three scenarios, and an observation
> list that says which signal points at which direction.

![Figure 14.1 — The main technical lines towards the future, placed on the maturity curve](../figures/futures-01.png)

## 14.1 Introduction: no timetable, and no single path

Almost every piece of future-casting wants a timetable. Within three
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

![Figure 14.2 — Three waves of delivery: delivered, delivering, expected](../figures/futures-05.png)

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

![Figure 14.3 — Three channels of AGI spillover](../figures/futures-08.png)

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

![Figure 14.4 — Three expected stages for the world model](../figures/futures-06.png)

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

![Figure 14.5 — Four levels of empowerment for industrial agents](../figures/futures-04.png)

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

![Figure 14.6 — Autonomy grading in the process industries: capability, threshold and accountability](../figures/futures-02.png)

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

![Figure 14.7 — The assembly drawing of an agent twin: four-layer runtime, three-way division of labour, verification gate](../figures/futures-10.png)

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
the Navier-Stokes equations, arrived on the desk. It has no author, no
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
the assembly. It is worth noticing that even where the model-layer
software belongs to one company, an MCP between model-layer products is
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

![Figure 14.8 — Three futures: trigger conditions and observation signals](../figures/futures-07.png)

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
mixed team of engineers made permanent. The phrase "an asset that has to
be operated" can be made one step more operational, by running the twin
with the **five vital signs** of Chapter 12: metabolic rate, which is
data throughput and freshness, a cut in supply being starvation; health,
which is the long curve of fidelity to the plant rather than a one-off
acceptance; ageing, which is model drift, checked and regenerated
periodically; reproduction, which is the reuse and mutation of model
assets across plants; and death, which is the completeness of the
retirement mechanism, so that a twin does not rot on a server. The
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

![Figure 14.9 — Five gaps: the future arrives at whichever gate opens](../figures/futures-03.png)

![Figure 14.10 — Three waves of delivery and three futures on the ladder of causation](../figures/futures-09.png)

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

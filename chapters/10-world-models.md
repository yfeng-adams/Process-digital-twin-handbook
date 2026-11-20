# Chapter 10 — World Models: The Twin That Can Imagine

> A twin is a world model held on a leash; a world model is a twin with the
> leash off. When a digital twin is used for conditions that never
> happened, it is playing the part of a world model; when a world model is
> connected to live data and continuously anchored to physical plant, it
> becomes a digital twin. This chapter sorts out two bloodlines, settles the
> naming, and measures the real distance between the idea and the process
> twin.

![Figure 10.1 — The two bloodlines of world models](../figures/worldmodels-01.png)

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

![Figure 10.2 — Anchored and untethered: the digital twin and the world model](../figures/worldmodels-02.png)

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

![Figure 10.3 — The rehearsal ground for RL: learning control inside a dream](../figures/worldmodels-03.png)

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

# Chapter 6 — Supplement I: Data-Driven Modelling

> Chapter 4 covered modelling with equations, and Chapter 5 covered
> cleaning the data. But data technology has a second half: modelling
> without equations, learning the mapping straight out of the data. This
> chapter completes the picture. Feature engineering, tree models, deep
> learning for sequences, reinforcement learning, and the boundary problem
> that data-driven modelling can never step around.

![Figure 6.1 — The data-modelling lineage: feature engineering, tree models, deep learning for sequences, reinforcement learning](../figures/twins-07.png)

## 6.1 Introduction: is machine learning mechanism or data?

This is the classification question this book is asked most often, so it
is worth putting a framework around it. The answer depends on which axis
you look at.

**Axis one, where the knowledge comes from.** There are three poles here
rather than two: mechanism, derived from physical law; data, learned from
the history of the plant; and prior knowledge, the compression of human
textual knowledge, which is what an LLM is. Machine learning sits
squarely in the **data pole**. It is on the same side as data engineering
(Chapter 5): data engineering makes the data clean and gives it meaning,
data modelling turns clean data into a model. The complete form of the
"two halves" is therefore **mechanistic modelling, data engineering and
data modelling**, three blocks rather than two.

**Axis two, what it does technically.** Data modelling and mechanistic
modelling both sit in the brain layer of a twin, but they do different
jobs. Mechanism explains why; ML fits what. Mechanism extrapolates; ML
interpolates. Mechanism is expensive to build; ML is expensive to run.

With those two axes set, the rest of the lineage follows. Everything from
feature engineering to reinforcement learning belongs to the data pole, at
the brain layer.

## 6.2 Feature engineering: the soul of data modelling

The first lesson industry has learned about machine learning is that good
features beat good models. Feed the same XGBoost raw measurements and the
result is not comparable with feeding it process features.

The typical process features are constructed like this: the temperature
difference between column top and bottom; the approach temperature across
the heat-exchanger network; the feed ratio; the compressor pressure ratio;
the cumulative feed to a reaction; sliding-window statistics (mean,
variance, slope); and, above all, **lag alignment**. A feed change takes
twenty minutes to reach the top of the column, and the features have to
align the time axis to that lag, or the model learns a spurious
correlation.

One step further is **condition labels**. The same data means completely
different things at steady state and during a load change, which was taken
up in §5.4. Adding the operating condition as a feature is often the
cheapest way to turn one model that is inaccurate everywhere into several
models that are each accurate where they apply.

This chapter starts here because it sets the ceiling on everything that
follows. **Feature engineering is the only channel through which process
knowledge enters a data-driven model.** The wider that channel, the more
the model resembles an assistant that knows the job. Without it, the model
is an amplifier of statistical noise.

## 6.3 Tree models: the undefeated champion of tabular data

Most industrial data is tabular, points by time snapshot, and the champion
of tabular data is still not deep learning. It is **gradient-boosted
trees**. XGBoost (Chen and Guestrin, published at KDD in 2016) earned its
place through a natural affinity with non-linearity, interaction effects
and missing values, and through the engineering virtues of fast training
and little tuning. It is the default choice for quality prediction by soft
sensing, for condition classification, and for estimating the remaining
life of equipment.

Tree models have an underrated second advantage: a compromise on
interpretability. Feature importance and SHAP values (SHAPley additive
explanations) are not physical causality, but they do at least tell a
process engineer which variables the model leans on. In a safety-critical situation where a black box is
not acceptable, that often decides whether the model can go into service
more than a percentage point of accuracy does.

The practical advice is short. For an industrial tabular problem, run an
XGBoost baseline first. A deep model has to show that it is clearly
better before its complexity is worth importing.

## 6.4 Deep learning for sequences: when the order itself carries information

Tabular snapshots throw away the time structure, and process industry
lives in time. **LSTM**, the long short-term memory network (Hochreiter and
Schmidhuber, published in *Neural Computation* in 1997), and its variant
GRU, use gating to remember long-range dependencies, and they remain the
classical choice for sequence soft sensing and dynamic prediction: taking
the temperature over the past two hours to predict the conversion thirty
minutes ahead.

The other branch is the **autoencoder**. The network is trained to
compress and then reconstruct normal operation, and the **reconstruction
error** measures how abnormal this moment is. It does not tell you which
fault has occurred, but it can raise the alarm before the fault has been
named, which matters in a world where historical fault samples are scarce.
Not needing fault labels is its strongest selling point.

The cost of deep sequence models is equally plain: an order of magnitude
more data, higher training and tuning cost, and weaker interpretability.
Their correct place is therefore where the tree-model baseline is not good
enough and the time structure genuinely matters. They are not the default
answer.

## 6.5 Reinforcement learning and deep RL: from predicting to deciding

The three preceding sections all learn what is. Reinforcement learning
answers what to do. An agent learns a control policy from interaction with
its environment, guided by reward. Its division of labour with MPC is
exact: **MPC solves an optimisation problem online every time round, which
needs a model, needs compute and needs the constraints to be explicit; RL
learns a policy function offline and makes one forward pass online, which
is fast, but the trial and error during training is expensive and can be
dangerous.**

![Figure 6.2 — RL and MPC: two decision paths, one safety gate](../figures/twins-08.png)

### 6.5.1 The deep RL lineage: three steps in ten years

Deep reinforcement learning starts with **DQN** (a 2013 preprint, *Playing
Atari with Deep Reinforcement Learning*, published in *Nature* in 2015 as
*Human-level control through deep reinforcement learning*), which used a
deep network to approximate the Q function and let RL eat high-dimensional
perceptual input for the first time. In 2016 **AlphaGo** (*Nature*) put
"deep network plus tree search plus self-play" at the top of public
consciousness, and proved that RL can beat humans in a closed world where
the rules are explicit and trial and error is free.

Games have discrete actions; a plant has continuous ones. The three
musketeers of continuous control took over from there: **DDPG** (2015,
deterministic policy gradients, taking actor-critic into continuous action
spaces), **PPO** (2017, stable and easy to tune, the engineering default),
and **SAC** (2018, a maximum-entropy framework that is good on both sample
efficiency and robustness). For process industry the important point is
that **SAC's continuous action output is the language of valve position**.
It is the most natural technical interface between deep RL and process
regulation.

### 6.5.2 Model-free and model-based: sample efficiency as a life-or-death line

The DQN family is **model-free**: it does not model the environment and
learns the policy directly from interaction. Simple and general, but it
can take millions of trials, which a plant cannot afford. The
**model-based** route learns a model of the environment first, a world
model, and then tries things cheaply inside it, which buys orders of
magnitude in sample efficiency. Dreamer is the representative. For process
industry, sample efficiency is not a metric, it is a life-or-death line.
A real plant allows exploration in the hundreds, not in the millions, and
that fact decides from the start that model-based and offline routes are
the candidates.

### 6.5.3 Offline RL: the realistic route for industry

What if the plant cannot even offer exploration in the hundreds?
**Offline RL (also called batch RL)** gives the most pragmatic answer:
no interaction with the environment at all, learning the policy from
historical operating data alone. Levine and colleagues' 2020 tutorial
(arXiv:2005.01643) systematised the branch. In the same year **CQL**,
Conservative Q-Learning (arXiv:2006.04779), addressed its one Achilles
heel: for actions the historical data does not cover, the value estimate
is inflated, and the policy then wanders off into conditions it has never
seen. CQL pushes the estimate down with conservatism, preferring to miss
rather than to risk, which is exactly the character a safety-critical
setting needs. In 2021 the **Decision Transformer** (arXiv:2106.01345) went
further and rewrote RL as sequence prediction, using a Transformer to
learn the optimal action sequence conditioned on return, which merges
into the same stack as LLMs.

Offline RL combined with a historian means that **the DCS history of
every refinery for years may be an unmined gold mine of policy**. That is
its most seductive promise for industry.

### 6.5.4 Shielding and the closed-loop combination: where three chapters meet

The ticket for letting RL into a safety loop is **shielding**. The
framework proposed by Alshiekh and colleagues in 2018 (AAAI) puts a
security check between the policy output and the actuator, based on a
formal specification; any action that violates a safety constraint is
intercepted and rewritten before it reaches the actuator. It keeps the
creativity of the RL inside the gate and the danger permanently outside
it.

Put the technology of three chapters together and the closed loop most
likely to work in process industry comes into view: **offline RL supplies
a way of learning without disturbing the plant (this chapter); the world
model supplies a rehearsal ground for imagining abnormal conditions
(Chapter 10); shielding supplies the last line of defence before
execution; and MPC holds the routine operating conditions (Chapter 4).**
Each of the four fills a gap the others leave.

It has to be said plainly: even with that combination, RL in process
industry is still a story of many demonstrations and few closed loops. The
reason is not the algorithms but two obstacles, scarce data on abnormal
conditions and the question of who is accountable. The technical
combination only solves the first half of that problem.

The combination can be graded. The table below is the autonomy scale this
book uses for the rest of the argument, and it is meant to be read slowly,
because every level is a different bargain between what the technology can
do and what the organisation is prepared to sign for.

| Level | What the system does | Threshold | Who is accountable |
|---|---|---|---|
| L1 Assist | Monitors and alarms | Data access | All human |
| L2 Advise | Diagnoses and proposes operating actions | Data contextualisation | All human |
| L3 Human in the loop | A person approves the critical instructions | A model computable online, plus audit and replay | A person signs |
| L4 Controlled autonomy | Self-optimises inside a safety boundary | Shielding, plus acceptance by the SIL regime | Shared by person and machine |
| L5 Autonomous operation | Acts autonomously even under abnormal conditions | Data on abnormal conditions, plus liability legislation and insurance | Carried by the institutions |

Two things about this scale are worth saying before they are used again in
Chapter 14. The threshold column is where the engineering work is: each step
up needs something that does not exist yet, which is why the industry sits
at L2 and L3 today. The accountability column is the one that decides
whether a level can be reached at all. A technology can be ready before the
organisation can sign for it, and when that happens the autonomy stops at a
demonstration plant no matter how good the model is.

![Figure 6.3 — Ten years of deep reinforcement learning, and how it fits industry](../figures/twins-09.png)

## 6.6 Small samples and transfer learning: an honest answer to scarce data

The real industrial situation is that there are many plants and every one
of them has too little data. Three routes answer it. **Transfer
learning**: pretrain on an old plant with plenty of data, fine-tune on
the new plant with few samples. **Meta-learning and the pretraining
paradigm**: this is the route time-series foundation models take, taken up
in §5.6. **Synthetic data**: generate training data from mechanistic
simulation, which is where the mechanistic technology of Chapter 4 meets
the data modelling of this chapter.

## 6.7 Conclusion: the boundary of data-driven modelling, and out-of-distribution is destiny

To gather the chapter up, an honest boundary has to be drawn around
data-driven modelling. **Inside the interpolation range it is a tool;
outside it, it fails silently.** No error, no warning, just a number that
is statistically smooth and physically absurd. That is why safety-critical
settings always need a mechanism guardrail (Chapter 4), uncertainty
quantification (§4.5), and condition recognition to hold the domain of
validity (§5.4).

What the world outside the distribution looks like, and whether a model can
still give a credible answer in an accident it has never seen or a
condition it has never run, is the question **world models** exist to
answer. Data modelling learns the world it has seen. A world model has to
imagine the world it has not.

## Chapter references

*The factual content of this chapter comes from the following public
literature and official material (retrieved 2026-09-10). DOIs and arXiv
identifiers were checked against Crossref, OpenAlex or DataCite.*

1. Chen T., Guestrin C., "XGBoost: A Scalable Tree Boosting System",
   Proceedings of the 22nd ACM SIGKDD, 2016-08-13 (Crossref, DOI
   10.1145/2939672.2939785)
2. Hochreiter S., Schmidhuber J., "Long Short-Term Memory", Neural
   Computation, 1997-11-01 (Crossref, DOI 10.1162/neco.1997.9.8.1735)
3. Mnih V. et al. (DeepMind), "Playing Atari with Deep Reinforcement
   Learning" (DQN), arXiv:1312.5602, 2013; "Human-level control through
   deep reinforcement learning", Nature, 2015-02-25 (Crossref, DOI
   10.1038/nature14236)
4. Silver D. et al. (DeepMind), "Mastering the game of Go with deep neural
   networks and tree search" (AlphaGo), Nature, 2016-01-27 (Crossref, DOI
   10.1038/nature16961)
5. Lillicrap T. et al., "Continuous control with deep reinforcement
   learning" (DDPG), arXiv:1509.02971, 2015 (DataCite)
6. Schulman J. et al., "Proximal Policy Optimization Algorithms" (PPO),
   arXiv:1707.06347, 2017 (DataCite)
7. Haarnoja T. et al., "Soft Actor-Critic: Off-Policy Maximum Entropy Deep
   Reinforcement Learning" (SAC), arXiv:1801.01290, 2018 (DataCite)
8. Levine S. et al., "Offline Reinforcement Learning: Tutorial, Review, and
   Perspectives on Open Problems", arXiv:2005.01643, 2020 (DataCite)
9. Kumar A. et al., "Conservative Q-Learning for Offline Reinforcement
   Learning" (CQL), arXiv:2006.04779, 2020 (DataCite)
10. Chen L. et al., "Decision Transformer: Reinforcement Learning via
    Sequence Modeling", arXiv:2106.01345, 2021 (DataCite)
11. Alshiekh M. et al., "Safe Reinforcement Learning via Shielding", AAAI,
    2018 (OpenAlex title check, W2963575966)
12. Yao S. et al., "ReAct: Synergizing Reasoning and Acting in Language
    Models", arXiv:2210.03629, 2022 (ICLR 2023; DataCite)
13. Lewis P. et al., "Retrieval-Augmented Generation for
    Knowledge-Intensive NLP Tasks", arXiv:2005.11401, 2020 (NeurIPS 2020;
    DataCite)
14. Kalman R.E., "A New Approach to Linear Filtering and Prediction
    Problems", Journal of Basic Engineering, 1960 (Crossref, DOI
    10.1115/1.3662552)
15. Consensus in the industry and the author's own judgement (distinguished
    in the text): the engineering practice of feature engineering and lag
    alignment; the experience of choosing between tree models and deep
    models; SHAP interpretability; the technical adaptation claim that
    "SAC's continuous actions correspond to valve positions"; the assessment
    of the "offline RL + world model + shielding + MPC" combination

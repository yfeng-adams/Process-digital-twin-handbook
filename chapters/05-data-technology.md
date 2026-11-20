# Chapter 5 — The Two Halves, Part II: Data Technology

> Chapter 4 covered mechanistic technology: turning physical law into models
> that compute accurately and extrapolate safely. But a model only stays on
> reality if it is fed a continuous supply of data that is clean, aligned
> and semantically meaningful. This chapter takes the other half: where the
> data comes from (acquisition and access), where it is kept (storage and
> compression), how it is cured (governance and contextualisation), how it
> becomes information a model can use (soft sensors and state estimation),
> and the three new variables that are rewriting this layer.

![Figure 5.1 — The five layers of the data technology stack: acquisition, storage and transport, governance and semantics, information extraction, model and decisions](../figures/twins-04.png)

## 5.1 Introduction: what data technology is actually for

The definition first. **Data technology is everything that carries the
operating state of a physical plant into a computing system, continuously,
credibly and with meaning.** If mechanistic technology decides whether a
twin is accurate and whether it dares to extrapolate, data technology
decides whether the twin is alive at all: how small the lag is between the
mirror and the plant, and how steady the deviation stays.

There is a brutal rule of thumb in the industry. On a twin project, seven
tenths of the work is data and three tenths is model. A mechanistic model
can be bought or reused; data has to be connected wire by wire, tag by tag,
and every anomaly has to be cleaned out one at a time. This chapter follows
the life order of data through five stations: acquisition and access, storage
and transport, governance and semantics, information extraction, and the new
variables.

## 5.2 Acquisition and access: connecting the physical world

The first station is sensing. The control layer made of DCS, PLCs and
sensors is where data comes from, and the job of the access layer is to
bring it out **without disturbing control and without losing anything**.
There are two mainstream routes. One takes data from the DCS historian,
which is safe and reliable. The other acquires directly over standard
protocols such as OPC UA and MQTT, which is fresher. The spread of edge
computing has made it possible to preprocess high-frequency data on site
and send only low-frequency features to the cloud, which matters
particularly for millisecond signals such as vibration.

The technical problem at this station that is most easily underestimated
is **time synchronisation and alignment**. If the clocks in two systems
drift by a few seconds, the temperature curve and the pressure curve stop
being in step. Run a material balance on data that is out of step and you
compute an imbalance that does not exist. In engineering this is handled
with a common time source (NTP or PTP), alignment of sampling periods and
interpolation to a common grid. It sounds tedious, and it is the
precondition for the legitimacy of everything computed afterwards.

## 5.3 Storage and compression: keeping industrial data fresh

Data in the process industries is a flood. A single refinery runs tens of
hundreds of thousands of points at one-second intervals, year after year.
Store all of it raw and you cannot afford to; thin it out and you lose
information. The classic answer from industry is **swinging-door trending
(SDT)**, a streaming compression algorithm developed by OSIsoft and applied
in its PI realtime database, which appeared in 1980. It takes the previous
archive point as the pivot and opens a door of the configured deviation, the
deadband. A new data point inside the door is discarded; only a point
outside it is archived. Slow curves are thinned hard, no turning point is
lost, the compression ratio reaches ten or twenty times or more, and the
reconstruction error is held tightly inside the deadband. This piece of
1980s engineering wisdom is still the prototype behind the compression
ideas in every kind of time-series database.

![Figure 5.2 — Swinging-door compression: discard inside the door, archive outside it](../figures/twins-06.png)

The rest of the storage layer is a set of choices. Time-series databases
(InfluxDB, PI, the Chinese realtime stores) hold the hot data online, data
lakes hold the cold history, message queues such as Kafka move data between
systems, and the edge and the cloud divide the work so that the fast
computation happens at the edge and the heavy computation in the cloud.
There is no standard answer on architecture, but there is one rule of
iron: **the compression parameters are a business decision, not a technical
default.** Set the deadband too wide and a slow drift such as catalyst
deactivation is quietly filtered out by the door, and drift is precisely
what a twin most needs to see.

## 5.4 Governance and contextualisation: the main battleground

Data in the database is still raw material. To make it usable it has to
pass through governance; to give it meaning it has to pass through
contextualisation. This is the centre of the chapter, and the technical
shape of what industry calls the data gap.

The first layer of governance is quality: identifying and handling missing
data (a broken link), abnormal data (sensor drift, spikes) and drift
itself (a slow zero shift). The principle is to **mark rather than delete**.
Bad data gets a quality flag instead of being quietly erased, because
otherwise nothing downstream can tell a genuinely steady plant from a
falsely steady one.

The second layer of governance is master data: consistency of tags, units
and dimensions. One temperature is TI-1031 in the DCS, TE-1031 on the
P&ID and "3# furnace outlet temperature" in the ERP. Three names, one
physical quantity. Without master-data alignment across them, no
cross-system analysis is possible at all.

**Contextualisation** then weaves the first two layers into a network. It
links the tags on the P&ID drawings, the points in the time-series
database, the equipment names in the work-order system and the clauses in
the procedure documents into a single knowledge network. After that, when
you ask about "this pump", the system knows which entity you mean, which
points belong to it, how often it has been repaired and what the procedures
say. Cognite has turned this into a methodology of its own, claiming a 90%
reduction in the time users spend "understanding data", and it was
introduced in Chapter 3. Technically it is entity alignment plus a graph
database plus, more recently, LLM extraction. **Governance makes the data
clean; contextualisation makes it findable and understandable.** Without the
second, clean data is a library with no index.

![Figure 5.3 — Contextualisation: three sources of data joined into one knowledge network](../figures/twins-05.png)

## 5.5 From data to information: the gate that feeds the model

Governed data still has to pass through information extraction before a
mechanistic model can use it. Three operations.

**Soft sensors.** Product quality (octane number, melt flow rate,
conversion) can often only be measured by a laboratory analysis every few
hours, while a twin needs to know every second. A soft sensor estimates
the hard-to-measure variable in real time from the easy-to-measure ones
(temperature, pressure, flow). It is the most direct value that data
technology delivers to production.

**State estimation.** The filtering method published by Kalman in the
*Journal of Basic Engineering* in 1960 is still the standard answer: use
the mechanistic model to predict and the measurements to correct, split the
weight between model error and measurement noise according to their
variances, and output a state estimate that is better than either source
alone, together with inferred values for variables that are not modelled
at all, such as the composition profile inside a column. Particle
filtering and its relatives extend this to the nonlinear case. It and the
online parameter identification of Chapter 4 are two sides of one coin:
one estimates the state, the other estimates the parameters, and they are
frequently run together.

**Condition recognition.** The same data means different things at steady
state, during start-up and shutdown, and under abnormal conditions.
Recognising which condition the plant is in first, and then deciding which
model and which parameter set to use, is the root cause of many twin
systems going haywire during a load change. It is also the least discussed
and most consequential part of data technology for robustness.

## 5.6 New variables: foundation models, semantic bridges and data spaces

Three new variables are rewriting this layer.

**Time-series foundation models.** Google's TimesFM (a 2023 preprint),
Amazon's Chronos (a 2024 preprint) and Supcon's TPT all point the same way:
pretraining and few-shot adaptation, brought to industrial time series. The
effect on data technology cuts both ways. Modelling cost falls sharply, and
the consequence is that **data changes from raw material for a model into
an asset for choosing models**. Whoever has broad, high-quality time-series
corpora has the stronger foundation model. The status of data assets goes
up, not down.

**The LLM as a semantic bridge.** Querying a historian directly in natural
language (text-to-query), and having an LLM read a P&ID drawing and
extract the tag relationships automatically, are two of the earliest forms
of industrial LLM deployment. For this chapter what matters is that the
most labour-intensive part of contextualisation has, for the first time,
an engine that can automate it.

**Data spaces and data sovereignty.** Sharing data across companies, for a
supply-chain twin or for carbon accounting, requires data that is usable
without being visible and that is exchanged under rules. Data spaces such
as Catena-X are building both the institutional and the technical base,
while unified namespaces such as UNS push inside the plant towards
addressing all data on one subject tree (the open-source practice behind
Lanzhuo's Open supOS is built on this). The first governs between
companies, the second within a company. The direction is the same in both
cases: make data as plug-and-play as electricity.

## 5.7 Conclusion: data debt is harder to pay back than technical debt

To gather the chapter up. The bottlenecks of data technology are rarely
cases of "it cannot be done". They are debts that have been incurred: the
debt of inconsistent tags, the debt of historical data that was never
given quality flags, the debt of isolated systems that each do their own
thing, the debt of compression parameters chosen without thinking.
**Technical debt is owed in the code; data debt is owed in the physical
world, and it is paid back in years.**

Back to the two halves. Mechanistic technology gave the twin a brain that
can compute; data technology gave it nerves that can feel. A strong brain
with blocked nerves is a vegetative patient; responsive nerves with no brain
are a conditioned reflex. The two chapters together are the complete
picture of the technology itself: first principles on one side, first-hand
site reality on the other, and governance and semantics as the bridge
between them.

## Chapter references

*The factual content of this chapter comes from the following public
literature and official material (retrieved 2026-09-10). DOIs were checked
against Crossref.*

1. Kalman R.E., "A New Approach to Linear Filtering and Prediction
   Problems", Journal of Basic Engineering, 1960-03 (Crossref, DOI
   10.1115/1.3662552)
2. Swinging door trending (SDT): the streaming compression algorithm
   developed by OSIsoft and applied in the PI realtime database, corroborated
   through several sources including the BlogJava article on swinging-door
   compression and the CSDN explanation of the SDT algorithm; the PI
   system appeared in 1980 and OSIsoft was later acquired by AVEVA
3. Lu L. et al., "Learning nonlinear operators via DeepONet...", Nature
   Machine Intelligence, 2021-03 (Crossref, DOI 10.1038/s42256-021-00302-5);
   Li Z. et al., "Fourier Neural Operator...", arXiv:2010.08895, 2020
4. Das A. et al. (Google), "A decoder-only foundation model for time-series
   forecasting" (TimesFM), arXiv:2310.10688, 2023; Ansari A.F. et al.
   (Amazon), "Chronos: Learning the Language of Time Series",
   arXiv:2403.07815, 2024
5. Supcon TPT time-series foundation model (mixture-of-experts time series,
   SCOPE matrix): tpt.supcon.com
6. Contextualisation and the "90% reduction in data understanding time":
   Cognite website and the OMV and Aker BP cases, cognite.com
7. UNS unified namespace practice: Lanzhuo Open supOS ("best open-source
   practice based on UNS"), supos.com
8. Catena-X data space: catena-x.net
9. OPC Foundation: OPC UA (released in 2008) and OPC Classic,
   opcfoundation.org
10. Consensus in the industry (primary sources not individually checked):
    the engineering workflow of soft sensors, state estimation and data
    assimilation; the engineering practice of time synchronisation and
    alignment; the principles of the edge and cloud division of labour

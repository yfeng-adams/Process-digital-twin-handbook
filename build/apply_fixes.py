#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Apply the reader-review fixes to the chapter files.

    python3 build/apply_fixes.py

Idempotent: every replacement is checked, and a replacement that is
already in place is skipped.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CH = os.path.join(ROOT, "chapters")
report = []


def edit(name, pairs, regex=None):
    path = os.path.join(CH, name)
    s = open(path, encoding="utf-8").read()
    before = s
    for a, b in pairs:
        if a in s:
            s = s.replace(a, b)
            report.append("%s: applied" % name)
        elif b in s:
            report.append("%s: already applied" % name)
        else:
            report.append("%s: MISSING -> %s" % (name, a[:60].replace("\n", " ")))
    if regex:
        s2 = re.sub(regex[0], regex[1], s)
        if s2 != s:
            report.append("%s: regex applied" % name)
        s = s2
    if s != before:
        open(path, "w", encoding="utf-8").write(s)


# ---- Chapter 1 ------------------------------------------------------------
edit("01-strata.md", [
    ('Before writing any of it, the word "process" needs settling. The earliest\n'
     'technical treatise on the craft in China, the *Kaogong ji*',
     'The word "process" needs settling first. The earliest technical treatise\n'
     'on the craft in China, the *Kaogong ji*'),
    ('What it judged with, though, was almost\nentirely human experience',
     'What it judged by, though, was almost\nentirely human experience'),
    ('This is\nthe control germ of the twin.',
     'This is\nthe control layer in embryo.'),
    ('This is the model germ of the twin, and the starting point of\nthe distinction drawn in §1.3.',
     'This is the model layer in embryo, and the starting point of\nthe distinction drawn in §1.3.'),
    ('is the sensing germ of the twin.', 'is the sensing layer in embryo.'),
    ('Control gave it the germ of a closed loop,', 'Control gave it a closed loop in embryo,'),
    ('This is the most real and most useful argument in the whole of industrial\ndigitisation.',
     'This is the most consequential and most useful argument in the whole of\nindustrial digitisation.'),
    ('lookup tables. Speed up the solution itself.\n\n\n![Figure 1.5',
     'lookup tables. Speed up the solution itself.\n\n![Figure 1.5'),
    ('](../figures/core-07.png)\n### 1.6.3', '](../figures/core-07.png)\n\n### 1.6.3'),
])

# ---- Chapter 3 ------------------------------------------------------------
edit("03-industry-map.md", [
    ('acquisition or product launch you read about. The next edition refreshes it\non the same basis.',
     'acquisition or product launch you read about. When that happens, the map\n'
     'has already told you what the question looks like: which vendor owns\n'
     'which layer, what the lineage was, and who is claiming what. The rest is\n'
     'just reading.'),
])

# ---- Chapter 4 and 5: titles ----------------------------------------------
edit("04-mechanistic-technology.md", [
    ("# Chapter 4 — The Two Halves, Part I: Mechanistic Technology",
     "# Chapter 4 — Mechanistic Technology"),
])
edit("05-data-technology.md", [
    ("# Chapter 5 — The Two Halves, Part II: Data Technology",
     "# Chapter 5 — Data Technology"),
])

# ---- Chapter 6: the autonomy scale ----------------------------------------
edit("06-data-driven-modelling.md", [
    ("""It has to be said plainly: even with that combination, RL in process
industry is still a story of many demonstrations and few closed loops. The
reason is not the algorithms but two obstacles, scarce data on abnormal
conditions and the question of who is accountable. The technical
combination only solves the first half of that problem.
""",
     """It has to be said plainly: even with that combination, RL in process
industry is still a story of many demonstrations and few closed loops. The
reason is not the algorithms but two obstacles, scarce data on abnormal
conditions and the question of who is accountable. The technical
combination only solves the first half of that problem.

The combination can be graded. The table below is the autonomy scale this
book uses for the rest of the argument, and it is worth reading slowly,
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
organisation is able to sign for it, and when that happens the autonomy
stops at a demonstration plant no matter how good the model is.
"""),
])

# ---- Chapter 12: E0-E4 ---------------------------------------------------
edit("12-emergence-and-organicity.md", [],
     (re.compile(r"\bL([0-4])\b"), r"E\1"))
edit("12-emergence-and-organicity.md", [
    ("""apart**, which is irreducibility. Then a layer by layer sweep:""",
     """apart**, which is irreducibility. Then a layer by layer sweep, numbered E0
to E4 to keep them clear of the autonomy scale that Chapter 6 uses:"""),
])

# ---- Chapter 14 -----------------------------------------------------------
edit("14-three-futures.md", [
    ("""> The first version of this chapter was written before the technical line
> was finished. Now that Chapters 4, 6, 7, 8 and 10 and the three
> worldview chapters have drawn the underlying coordinates, this chapter
> sits at the closing end of the book. It gives no timetable and no single
> path, because **the future does not necessarily have only one
> direction**. What it gives instead is a set of rules for rehearsing the
> future: three waves of delivery, two new variables, three scenarios, and
> an observation list that says which signal points at which direction.""",
     """> By the time this chapter is reached, Chapters 4, 6, 7, 8 and 10 and the
> three worldview chapters have drawn the underlying coordinates, so what
> remains is the part that cannot be derived from them: where the whole
> thing is heading. This chapter gives no timetable and no single path,
> because **the future does not necessarily have only one direction**.
> What it gives instead is a set of rules for rehearsing the future: three
> waves of delivery, two new variables, three scenarios, and an observation
> list that says which signal points at which direction."""),
    ("""Almost every piece of future-casting wants a timetable. Within three
years it will be widespread; within five years it will be autonomous. The
first version of this chapter already explained why no timetable was
given: the bottlenecks are released in different ways. Some wait for the
technology to mature, some for a standard to land, some for the
institutions to catch up, and one waits only for a bill that adds up.

This revision takes one step further back. **Even with every bottleneck
open, the future does not necessarily have only one shape.**""",
     """Almost every piece of future-casting wants a timetable. Within three
years it will be widespread; within five years it will be autonomous. No
timetable is given here, because the bottlenecks are released in different
ways. Some wait for the technology to mature, some for a standard to
land, some for the institutions to catch up, and one waits only for a bill
that adds up.

One step further back. **Even with every bottleneck open, the future does
not necessarily have only one shape.**"""),
    ("""| PINN | Hype then a sobering, from 2017 |""",
     """| PINNs | Hype then a sobering, from 2017 |"""),
    ("""Three ways to read the table. First, every technology whose closed loop
has actually been delivered, RTO and MPC, state estimation, is two or""",
     """Two abbreviations in that table recur throughout this chapter, and it is
worth setting them out now. PINNs are physics-informed neural networks,
which put conservation laws into the loss function of a neural network
rather than into a separate solver. MCP is the Model Context Protocol,
the emerging standard for exposing tools to a model, and it is what the
standard sockets of §14.8.1 are.

Three ways to read the table. First, every technology whose closed loop
has actually been delivered, RTO and MPC, state estimation, is two or"""),
    ("""That gives the first judgement of this revision. **The deepest effect of
AGI on the process twin may not be in the model layer but in the collapse
of modelling cost.**""",
     """That gives the first judgement here. **The deepest effect of AGI on the
process twin may not be in the model layer but in the collapse of
modelling cost.**"""),
    ("""there is no acceptance standard. The judgement of this revision is
unchanged. **The world model will not replace the digital twin. It will be
integrated into it as an imagination module**: rehearsal first,
incubation second, and only last the core.""",
     """there is no acceptance standard. The judgement of Chapter 10 stands.
**The world model will not replace the digital twin. It will be integrated
into it as an imagination module**: rehearsal first, incubation second, and
only last the core."""),
    ("""This chapter is the main text of the wave being delivered, and the body
of version 1.0 is kept. LLMs and agents are the only future that needs
no waiting, and they need none because the supply of capability has
become industrialised.""",
     """This is the wave being delivered, and it is the one that needs no
waiting. LLMs and agents need none because the supply of capability has
become industrialised."""),
    ("""There are three hard bottlenecks for autonomy.""",
     """There are three hard bottlenecks for autonomy."""),
    ("""The first version of this chapter named three hard bottlenecks for
autonomy.""",
     """There are three hard bottlenecks for autonomy."""),
    ("""What has to be updated in this revision is the second of them. **It has
gone from a deadlock to a solvable equation.**""",
     """The second of them has changed. **It has gone from a deadlock to a
solvable equation.**"""),
    ("""reaction networks, because standardising is self-defeating. The vacuum
described in Chapter 9 will therefore persist, and the mechanism is not a
failure to coordinate but **lock-in**. That is the weakest link in the
whole assembly.""",
     """reaction networks, because standardising is self-defeating. The gap in
the standardisation of process data, taken up in §14.10, will therefore
persist, and the mechanism is not a failure to coordinate but
**lock-in**. That is the weakest link in the whole assembly."""),
    ("""  reusable skills, and protocols of the MCP kind are the standard sockets.""",
     """  reusable skills, and the Model Context Protocol (MCP) is what the
  standard sockets look like."""),
    ("""**observation list**: five signals you can check for yourself, which tell""",
     """**observation list**: seven signals you can check for yourself, which tell"""),
    ("""sovereignty; and the ledger gap, return on investment and people. But
after the revision their meaning has changed. **They are no longer only
bottlenecks. They are selectors of direction.**""",
     """sovereignty; and the ledger gap, return on investment and people. What has
changed is their meaning. **They are no longer only bottlenecks. They are
selectors of direction.**"""),
    ("""(§14.2.1) points at. The judgement does not change. **LLMs cannot change""",
     """(§14.2.1) points at. Nothing here changes that. **LLMs cannot change"""),
    ("""networks**. That vacuum is real, and standards are a form of discourse
power. The judgement does not change. The competition of the future will
not be about whose model is stronger but about whose twin assets are
portable, composable and auditable.""",
     """networks**. That gap is real, and standards are a form of discourse
power. Nothing in the three waves changes that. The competition of the
future will not be about whose model is stronger but about whose twin
assets are portable, composable and auditable."""),
])

# ---- Preface --------------------------------------------------------------
edit("00-preface.md", [
    ("""**Technology (Ch. 4–9): the technology itself, from the electron to the plant**""",
     """**Technology (Ch. 4–9): the technology itself, from the electron to the
plant.** Chapters 4 and 5 are the two halves of a twin: the half that makes
it compute accurately and dares to extrapolate, and the half that makes it
keep up with the plant and stay visible."""),
])

for line in report:
    print("   ", line)

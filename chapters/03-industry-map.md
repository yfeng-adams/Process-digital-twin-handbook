# Chapter 3 — The Industry Map: Product Portfolios and the Acquisition Lineage of the Major Vendors (as of 2026-09)

> Chapter 1 went underground and excavated the prehistory of the process
> digital twin. This chapter comes back to the surface and asks one
> question: who is building these things now, and what exactly do they
> build?

## 3.1 Introduction: this chapter only answers "who builds what"

Process digital twins cannot avoid the three layers of control, simulation
(or model) and data. They are the three strata of Chapter 1. So to look at
a vendor, look at which products it holds in those three layers. The
vendors are taken in turn, overseas first and then Chinese, and for each
one the core products, the related technology, the acquisition history and
the vendor's own public framing are set out. Numbers a vendor quotes about
itself (market share, accuracy, installed base) are marked as vendor
statements or as website claims. Acquisitions and renamings are marked as
public reporting. This chapter does not reach a judgement on any of them.
It puts out what is there.

## 3.2 Overseas vendors

![Figure 3.1 — Overseas vendors against the major product layers](../figures/industry-01.png)

### 3.2.1 Honeywell

Honeywell started with the Experion DCS. Its model layer is its own UniSim
dynamic simulation, which also serves operator training. The enterprise
layer adds Forge Performance+, and its product in the autonomy direction is
called AutonomyX (reference 4).

### 3.2.2 Emerson

Emerson has two DCS lines, DeltaV and Ovation. In 2025 it took a majority
stake in AspenTech, and its own press releases have already started
calling it "Emerson's Aspen Technology business". Architecturally it
promotes Boundless Automation (reference 5).

### 3.2.3 Yokogawa

Yokogawa also began in DCS, with CENTUM, and has pulled its products under
a single brand, OpreX. Its public framing is IA2IA, from industrial
automation to industrial autonomy (reference 7).

### 3.2.4 ABB

ABB's DCS on the process side is System 800xA. Its digital capability sits
inside the ABB Ability portfolio, and Automation Extended is the
transformation programme that sits alongside it (reference 15).

### 3.2.5 AspenTech (now part of Emerson)

AspenTech does mechanistic simulation in the design phase with Aspen Plus
and HYSYS. In the operating phase it reaches down to DMC3 for advanced
control and GDOT for global dynamic optimisation, and up to the industrial
data fabric Inmation. AI arrives as Hybrid Models, a mechanistic skeleton
with an AI residual, and predictive maintenance is handled by Mtell. From
July 2025 it belongs to Emerson (see §3.2.2) (reference 1).

### 3.2.6 Siemens

Siemens collects its products under the Xcelerator platform. The process
mechanism layer is what the 2019 acquisition of PSE added: PSE's gPROMS
does equation-based dynamic simulation and parameter estimation (public
reporting, reference 16).

### 3.2.7 Falkor (formerly Kongsberg Digital, renamed June 2026)

Falkor is built on K-Spice dynamic simulation, running dynamic simulation
and live data together, and its digital twin platform has already brought
in AI agents. The customers listed on its site include Shell, Equinor and
Yara (reference 6).

### 3.2.8 AVEVA (Schneider Electric)

AVEVA has the PI System realtime database, the CONNECT platform and E3D for
three-dimensional design. The heritage brands listed on its site are
Wonderware, OSIsoft, Invensys, Tribon and Citect (references 2 and 16).

### 3.2.9 Cognite (Norway)

Cognite works only at the data base layer: Cognite Data Fusion with
Industrial DataOps, which contextualises engineering drawings, sensor
time series and maintenance work orders, and on top of which twin and AI
applications grow, including the Atlas AI agent. Its site says plainly that
it builds no models and touches no control. Customers listed include Aker
BP and OMV, and its own figure is that it saves users 90% of the time spent
"understanding data" (reference 3).

### 3.2.10 Seeq

Seeq does one thing: it lets process engineers do advanced analysis on
time-series data themselves, and it does not touch the twin itself
(consensus).

### 3.2.11 The acquisition lineage (public reporting)

Put the ownership relationships together and they make a table of how
technical assets have moved. The simulation and data assets of the last
decade have passed into other hands one after another.

| Technical asset | Route | Current owner |
|---|---|---|
| **PRO / II** (SimSci, the simulation pioneer) | SimSci → Invensys (c. 1998) → Schneider (2014) → AVEVA (2018 reverse merger, wholly owned 2023) | AVEVA, under Schneider |
| **PI System** (OSIsoft, the realtime database pioneer) | OSIsoft → AVEVA (2021, about $5bn) | AVEVA |
| **gPROMS** (PSE, strictly mechanistic) | PSE → Siemens (2019) | Siemens Xcelerator |
| **AspenTech** (process simulation) | Independent for more than 40 years → majority stake by Emerson (2025) | "Emerson's Aspen Technology business" |
| **Honghu** (SimTech, Chinese) | SimTech → subsidiary of Kangjisen (which began in SIS safety control) | Kangjisen |
| Wonderware, Citect, Tribon and others | Several routes → Invensys → AVEVA | Heritage brands on AVEVA's own site |

![Figure 3.2 — Acquisition lineage: how technical assets changed hands](../figures/industry-02.png)

One thing worth clearing up while we are here, because the names collide.
SimSci was translated into Chinese in the early days as "Shengtai", which has
nothing to do with **SimTech Software**, the developer of Honghu. The first
is the American simulation pioneer now inside AVEVA; the second is a Chinese
company under Kangjisen (see §3.3.2).

## 3.3 Chinese vendors

![Figure 3.3 — Chinese vendors against the major product layers](../figures/industry-03.png)

### 3.3.1 Supcon Technology (SUPCON)

Supcon began in control systems. It states that it holds more than 60% of
the DCS market in China's core refining and chemical segments and has
deployed more than 100,000 systems in total (vendor statement). At the
model layer it has built two lines, one making up the mechanism and one
built around large models:

- **APEX**, a process simulation and design platform for the process
  industries, released in November 2022. The official description is "the
  first general-purpose process simulation software in China to use
  equation-oriented modelling technology, and the fourth in the world". It
  opened to customers in May 2024 and was included in China's first
  catalogue of domestic software products in 2025 (reference 9).
- **TPT**, a time-series foundation model with a mixture-of-experts
  architecture, positioned officially as an "industrial agent generation
  platform", with its capabilities summarised as the SCOPE matrix
  (simulate, control, optimise, predict, evaluate) (reference 8).

At the closed-loop layer it has the UCS general control system and AOP for
autonomous plant operation. The deployed cases listed officially include the
Zhejiang Petroleum and Chemical 770,000-point integrated refinery, a
China Coal gasifier (with an official figure of more than 95% accuracy on
abnormal-event early warning), and the Guangxi Huayi Qinzhou site.

### 3.3.2 SimTech Software (a Kangjisen subsidiary)

SimTech is a company under Kangjisen, which was founded in 1999 and began
with SIS safety instrumented systems (public reporting, reference 11). What
it builds is the model layer. It took roughly ten years to produce the
Honghu process simulation system (SimTech Simulator, a B/S architecture with
a cloud computing model), then extended it to dynamic simulation (SimTech
Dynamics), operator training simulation (SimTech OTS), an AI assistant
(SimTech Intelligence), relief analysis (SimTech PRA, which its site says
has served more than 700 plants) and dynamic studies (SimTech DRT, more
than 400 plants). On the case side, Wanhua Chemical used Honghu to build a
full flowsheet model for a 1.2 million tonne per year ethylene unit; the
official evaluation is that "the simulation results agree closely with the
process package data" and are "broadly comparable with imported foreign
software of the same kind". The site quotes Sinopec Guangzhou Engineering
Company's conclusion that "computational reliability and accuracy are
comparable with mainstream foreign process simulation software", and states
that it has served "almost every new 20 million tonne per year integrated
refining and petrochemical project built in the past ten years" (reference
10).

### 3.3.3 Lanzhuo

Lanzhuo comes from the same group as Supcon, and says it draws on Supcon's
DCS installed base and industry experience, but it builds something
different: the industrial operating system supOS, with Open supOS open
sourced on the unified namespace UNS. The customers listed on its site
include Wanhua Chemical, Shanghai Huayi, Zhenhai Refining and Conch Cement,
and the cement pages already use the language of "autonomous driving" for
rotary kilns (reference 12).

### 3.3.4 PetroYingke

PetroYingke is Sinopec's digitalisation platform. Its product family is
ProMACE, the petrochemical intelligent cloud, comprising an integration
service platform, industrial cloud management, an industrial internet of
things and big data and AI engines. It launched "ProMACE petrochemical
intelligent cloud" jointly with Huawei in 2019 (public reporting, reference
13).

### 3.3.5 Kunlun Digit

Kunlun Digit operates PetroChina's "Dream Cloud" for exploration and
development, first released in 2018 with version 2.0 in 2019. Public
reporting puts its coverage at 16 oil and gas field companies and more than
450,000 wells (reference 14).

### 3.3.6 Xuelang Cloud

Xuelang Cloud's SnowWave OS is positioned as an operating system for
industrial data: build the data base first, then grow twin applications on
top of it (consensus).

### 3.3.7 Huawei and Alibaba

On the Huawei side it is the Pangu foundation model together with an
industrial software cloud; on the Alibaba side, the supET industrial
internet platform. Both come in from the side of compute and general large
models, and on the process floor they are platforms and ecosystems rather
than anything else (consensus).

### 3.3.8 HollySys

HollySys is also a DCS house, with its business spanning both industry and
transport (consensus).

### 3.3.9 Leadsoft and AsiaControls

Leadsoft and AsiaControls build Chinese SCADA systems and realtime
databases (consensus).

### 3.3.10 Anshi Yatai

Anshi Yatai's PERA SIM fills the gap in Chinese CAE simulation (consensus).

### 3.3.11 COSMOPlat and Rootcloud

COSMOPlat and Rootcloud are national cross-sector platforms. Their roots
are in discrete manufacturing, and on the process side they work mainly on
equipment connectivity and energy management (consensus).

## 3.4 How the product layers are defined

![Figure 3.4 — Common capability levels in twin products (for reference)](../figures/industry-04.png)

Figures 3.1 and 3.3 arrange the two camps of vendors as a matrix over four
product layers: control, simulation and model, data, and AI and autonomy.
Each vendor is placed in the cells where it publicly holds products, and a
blank cell means there is no publicly listed product in that layer at the
time of writing. What the four levels mean is set out in Figure 3.4, which
only divides the range of capability. It names nobody and ranks nothing.

## 3.5 Conclusion: the map is a snapshot of one moment

This table is a snapshot of September 2026. Ownership changes with
acquisitions, products iterate, and official positions get updated. Every
fact in this chapter carries its source, and vendor statements are kept
separate from public reporting. The table is not meant to be memorised.
What it is for is to hold up against the next industrial software
acquisition or product launch you read about. When that happens, the map
has already told you what the question looks like: which vendor owns
which layer, what the lineage was, and who is claiming what. The rest is
just reading.

## Chapter references

*The factual content of this chapter comes from the following public sources
(retrieved 2026-09-10). Statements about market share, accuracy and customer
evaluations are quoted from the companies' own material or from public
reporting.*

1. Aspen Technology website: product lines (Aspen Plus/HYSYS, Aspen Hybrid
   Models, Aspen DMC3, Aspen GDOT, AspenTech Inmation, Aspen Mtell),
   aspentech.com
2. AVEVA website: About / Our heritage (the CONNECT platform; heritage
   brands Wonderware, OSIsoft, Invensys, Tribon, Citect), aveva.com
3. Cognite website: Cognite Data Fusion, Industrial DataOps, Atlas AI, and
   customer cases at OMV, Aker BP and Wintershall Dea, cognite.com
4. Honeywell Process Solutions website: Experion, Honeywell Forge,
   AutonomyX, Maintenance Assist, process.honeywell.com
5. Emerson press release, "Emerson Automates Refinery Scheduling to Improve
   Margins, Respond Faster to Market Volatility" (2026-07-16, using the
   expression "Emerson's Aspen Technology business"); Boundless Automation
   topic page, emerson.com
6. Falkor (formerly Kongsberg Digital) website: "Kongsberg Digital rebrands
   as Falkor, a KONGSBERG company" (2026-06-01); K-Spice and LedaFlow
   product pages and customer cases at Shell, Equinor, Yara and Vår Energi,
   falkor.com
7. Yokogawa Electric website, OpreX brand page; "IA2IA - from industrial
   automation to industrial autonomy", PROCESS (2021-11-26)
8. Supcon Technology and TPT websites: TPT time-series foundation model
   (MoE, SCOPE), UCS, AOP, PlantMembership, and the vendor's own market
   share and project cases, supcon.com, tpt.supcon.com
9. Supcon APEX: "Supcon process industry process simulation and design
   platform (APEX)", China Industrial Control Network (2022-12-01); Supcon
   press release via cechina.cn (2023-08, "the first general-purpose
   process simulation software in China to use equation-oriented modelling
   technology, and the fourth in the world"); "Supcon APEX included in the
   2025 first catalogue of domestic software products", East Money
   (2025-12-09)
10. SimTech Software website: Honghu process simulation system (SimTech
    Simulator), SimTech Dynamics/OTS/Intelligence, SimTech PRA/DRT, and
    cases at Wanhua Chemical, Zhejiang Petroleum and Chemical, Sinopec
    Guangzhou Engineering and Shanghai Huayi, sim-tech.com.cn
11. "Zhou Zhengqiang: innovation is the key to enabling digital
    transformation" ("Kangjisen relies on its subsidiary SimTech..."), China
    Industrial Control Network (2023-02-08); "Kangjisen exhibits at the
    third Yipai Ke industrial products exhibition", Automation Net
12. Lanzhuo website: supOS industrial operating system, the "5T" of
    PT/ET/OT/AT/IT, Open supOS (UNS open source), and cases at Wanhua,
    Huayi, Zhenhai Refining and Conch Cement, supos.com
13. PetroYingke website: the ProMACE product family (integration service
    platform, industrial cloud management, industrial internet of things,
    big data and AI engines), pcitc.com; "PetroYingke and Huawei launch
    ProMACE petrochemical intelligent cloud jointly", D1Net (2019-10-11)
14. Kunlun Digit, "Dream Cloud": "PetroChina releases version 2.0 of the
    exploration and development Dream Cloud platform", Yicai (2019-11-28);
    "PetroChina releases Dream Cloud 2020", 36Kr (2020-11-30)
15. ABB website, Automation business page: ABB Ability, Automation
    Extended, System 800xA, new.abb.com
16. Public reporting consensus, original announcements not individually
    checked: Invensys acquires Simulation Sciences (c. 1998), Schneider
    acquires Invensys (2014), the Schneider-AVEVA reverse merger (2018) and
    full ownership (2023), AVEVA acquires OSIsoft (2021, about $5bn),
    Siemens acquires PSE (2019)

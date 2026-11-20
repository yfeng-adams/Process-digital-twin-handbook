# Glossary

Every technical term used in this book, with the Chinese original and the
English rendering fixed by the translation. Where a term has no established
English equivalent, the note says so rather than inventing one.

Terms marked **[synthesis]** are the author's own coinages. They are named
things in this book and not standard usage in the field; they are listed here
so that a reader who meets one in the text can see at once that it is a
framing rather than a citation.

## Core vocabulary

| Chinese | English | Note |
|---|---|---|
| 工艺数字孪生 | process digital twin | The book's subject. "Process" in the wide sense defined in §1.1. |
| 数字孪生 | digital twin | |
| 孪生 | twin | Used on its own where the context is unambiguous. |
| 仿真 / 虚拟仿真 | simulation / virtual simulation | The book treats these as one thing: read-only, not write-back. |
| 机理 | mechanism | |
| 机理模型 | mechanistic model | A model whose structure comes from physical and chemical law. |
| 机理技术 | mechanistic technology | The book's name for the half of a twin that writes the equations down. **[synthesis]** |
| 数据技术 | data technology | The book's name for the half that keeps up with the plant. **[synthesis]** |
| 数据建模 | data-driven modelling | Modelling by learning the mapping from data, without writing the equations. |
| 世界模型 | world model | |
| 智能体孪生 | agent twin | A twin that carries an agent runtime. **[synthesis]** |
| 微观孪生 | micro twin | A twin at the molecular scale, where the basic unit dissolves into a distribution. **[synthesis]** |
| 带分布的孪生 | stochastic twin | A twin whose outputs carry distributions rather than point values. **[synthesis]** |

## The basic unit and its parts

| Chinese | English | Note |
|---|---|---|
| 基本单元 | basic unit | The smallest indivisible unit of a twin. |
| 四位一体 | the four-part unit | Physical object × model × data channel × synchronisation. **[synthesis]** |
| 粒度谱 | granularity spectrum | The ladder from measurement point up to supply chain. **[synthesis]** |
| 实物对象 | physical object | |
| 数据通道 | data channel | |
| 同步机制 | synchronisation mechanism | |
| 时间轴 | time axis | |
| 实时锚定 | real-time anchoring | Live data is what binds a twin to a plant; anchoring is what makes it a twin rather than a model. **[synthesis]** |
| 虚实一致性 | twin fidelity | The agreement between twin state and plant state. |
| 健康体征 | health sign | Twin fidelity watched over years rather than accepted once. **[synthesis]** |

## Scales and the multi-scale chain

| Chinese | English | Note |
|---|---|---|
| 多尺度金字塔 | the multi-scale pyramid | Quantum chemistry → kinetics → process twin. **[synthesis]** |
| 参数长征 | the parameter long march | The path of parameters from electronic structure up to the plant. **[synthesis]** |
| 翻译税 | the translation tax | The information lost at every layer of lumping. **[synthesis]** |
| 翻译链 | translation chain | Contrasted with a reduction chain. **[synthesis]** |
| 集总 | lumping | Collapsing a detailed description into a coarser one. |
| 降维放大 | reduced in dimension and scaled up | The step that carries microscopic mechanism to industrial size. **[synthesis]** |
| 降阶模型 | reduced-order model (ROM) | |
| 代理模型 / 降阶代理 | surrogate model | A cheap model trained on a high-fidelity one. |
| 系综 | ensemble | |

## Thermodynamics and kinetics

| Chinese | English | Note |
|---|---|---|
| 状态方程法 | equation of state (EOS) | The thermodynamic method for vapour–liquid systems. |
| 活度系数法 | activity coefficient method | |
| 热力学地基 | the thermodynamic floor | Below it every number is wrong; the method has to be right first. **[synthesis]** |
| 渐近态 | asymptote | Thermodynamics as the t→∞ limit of kinetics. **[synthesis]** |
| 细致平衡 | detailed balance | |
| 过渡态理论 | transition state theory (TST) | |
| 本征动力学 | intrinsic kinetics | Kinetics free of transport limitation. |
| 表观动力学 | apparent kinetics | |
| 集总动力学 | lumped kinetics | |
| 在线修正动力学 | online-corrected kinetics | Kinetics corrected against live data while the twin runs. **[synthesis]** |
| 失活动力学 | deactivation kinetics | |
| 反应动力学 | reaction kinetics | |
| 三传一反 | the three transports and the reaction | Heat transfer, mass transfer and momentum transfer, plus the reaction. |
| 传热 / 传质 / 动量传递 | heat / mass / momentum transfer | |
| 达西数 | Damköhler number (Da) | |
| 席勒模数 | Thiele modulus | |
| 停留时间分布 | residence time distribution (RTD) | |
| 放大效应 | scale-up effect | |
| 飞温 | thermal runaway | |

## Solvers, thermodynamics in practice, and trust

| Chinese | English | Note |
|---|---|---|
| 序贯模块法 | sequential modular (SM) | |
| 联立方程法 | equation-oriented (EO) | |
| 流程模拟 | process simulation | |
| 单元模型 | unit model | The model of one piece of equipment. |
| 数据整定 | data reconciliation | |
| 在线参数辨识 | online parameter identification | |
| 实时优化 | real-time optimisation (RTO) | |
| 模型预测控制 | model predictive control (MPC) | |
| 不确定性量化 | uncertainty quantification (UQ) | |
| 验证与确认 | verification and validation (V&V) | |
| 敏感性分析 | sensitivity analysis | |
| 机器学习势函数 | machine-learning potential (MLIP) | |
| 代理 / 降阶 | surrogate / reduced order | |

## Data

| Chinese | English | Note |
|---|---|---|
| 上下文化 | contextualisation | Attaching meaning and relationships to raw data. |
| 主数据 | master data | |
| 数据治理 | data governance | |
| 旋转门压缩 | swinging-door compression | |
| 死区 | deadband | |
| 时间对齐 / 滞后对齐 | time alignment / lag alignment | |
| 数据债 | data debt | **[synthesis]** |
| 技术债 | technical debt | |
| 软测量 | soft sensor | |
| 卡尔曼滤波 | Kalman filtering | |
| 特征工程 | feature engineering | |
| 树模型 | tree models | |
| 离线强化学习 | offline reinforcement learning | |
| 护栏 / 安全屏蔽 | shielding | |
| 迁移学习 | transfer learning | |
| 分布外 | out-of-distribution | |
| 插值 | interpolation | |

## Worldview, futures and verification

| Chinese | English | Note |
|---|---|---|
| 涌现 | emergence | |
| 涌现排查 E0–E4 | emergence sweep E0 to E4 | The five layers of §12.2. Lettered E so they cannot be confused with the autonomy scale L1 to L5 of §6.5.4. **[synthesis]** |
| 反身性 | reflexivity | The twin changes the system it models, and is changed by it. |
| 自创生 | autopoiesis | |
| 有机性 | organicity | A property of organisation, not of matter. **[synthesis]** |
| 生命体征 | vital signs | |
| 因果阶梯 | ladder of causation | After Pearl. |
| 概率性观测 | probabilistic observation | Deterministic evolution underneath, probabilistic observation on top. **[synthesis]** |
| 大数定律 | law of large numbers | |
| 瓶颈迁移律 | law of bottleneck migration | The bottleneck moves; whoever holds it sets the pace. **[synthesis]** |
| 自治分级 | autonomy grading | The scale of §6.5.4. **[synthesis]** |
| 验证闸门 | verification gate | The gate between a rehearsal and the plant. **[synthesis]** |
| 场景推演 | scenario rehearsal | Rehearsing a scenario before it is live. **[synthesis]** |
| 声称的证明 | claimed proof | A proof that has been asserted but not accepted. **[synthesis]** |
| 形式化验证 | formal verification | |
| 确定性演化 + 概率性观测 | deterministic evolution plus probabilistic observation | **[synthesis]** |

## Chinese company names and how they are rendered

Several Chinese vendors have no official English name. Rather than invent
a translation the company does not use, they are romanised here and given
in that form in the English text.

| Chinese | Gloss | Note |
|---|---|---|
| 蓝卓 | Lanzhuo | Product: supOS. |
| 石化盈科 | PetroYingke | Product: ProMACE. |
| 昆仑数智 | Kunlun Digit | Product: Dream Cloud (梦想云). |
| 雪浪云 | Xuelang Cloud | Product: SnowWave OS. |
| 力控 | Leadsoft | |
| 亚控 | AsiaControls | |
| 安世亚太 | Anshi Yatai | Romanised: the company has no official English name. Product: PERA SIM. Not to be confused with ANSYS Inc. (安世). |

Where an official English name does exist, it is used: Supcon (中控技术),
HollySys (和利时), SimTech (圣泰软件科技), Honeywell, Emerson, Yokogawa,
ABB, AspenTech, Siemens, AVEVA, Cognite, Seeq, Falkor, COSMOPlat, Rootcloud.

## Concepts introduced later in the book

| Chinese | English | Note |
|---|---|---|
| 带分布的孪生 | stochastic twin | A twin whose outputs carry distributions rather than point values. Chapter 9. **[synthesis]** |
| 系综 | ensemble | The collection of all possible microstates of a system. |
| 细致平衡 | detailed balance | Forward and reverse rates are equal at equilibrium. |
| 熵产率 | entropy production rate | The common currency of the unit models, in Onsager's framework. |
| 㶲 / 火用 | exergy | |
| 过渡态理论 | transition state theory (TST) | |
| 机器学习势函数 | machine-learning potential (MLIP) | |
| 操作态表征 / 原位表征 | operando characterisation | In-situ characterisation under working conditions. The molecular-level DCS. |
| 嵌套式多尺度孪生 | nested multi-scale twin | Parameters alive, structure alive, mirror alive. Chapter 9. **[synthesis]** |
| 统计海关 | the customs house | Where a distribution from one layer is valued and turned into the parameters of the next. Chapter 9. **[synthesis]** |
| 分布式孪生群 | a distributed swarm of twins | The long-term form: many particle twins aggregating bottom-up. **[synthesis]** |
| 世界模型 | world model | Three senses in this book; industry has added a fourth. Chapter 10 |
| 世界模型专篇 | Chapter 10, World Models | The title this chapter carries in the English edition. |
| 锚定 / 解缰 | anchored / untethered | The continuum between a digital twin and a world model. **[synthesis]** |
| 因果阶梯 | ladder of causation | Seeing, doing, imagining, after Pearl. |
| 相关 / 干预 / 反事实 | seeing / doing / imagining | The three rungs. |
| 带身份证的错误 | errors that carry an identity | Explicit assumptions, inspectable and falsifiable. **[synthesis]** |
| 匿名的错误 | anonymous errors | Biases hidden in the training distribution. **[synthesis]** |
| 牛鞭效应 | the bullwhip effect | |
| 反身性 | reflexivity | The twin becomes part of the system it models. |
| 古德哈特定律 | Goodhart's law | Once a measure becomes a target it ceases to be a good measure. |
| 涌现 | emergence | |
| 自创生 | autopoiesis | |
| 有机性 | organicity | A property of organisation, not of matter. **[synthesis]** |
| 生命体征 | vital signs | The five KPIs for running a twin. **[synthesis]** |
| 护栏 / 安全屏蔽 | shielding | A formal safety check between policy and actuator. |
| 离线强化学习 | offline reinforcement learning | |
| 因果阶梯三级 | the three rungs of the ladder | |
| 瓶颈迁移律 | law of bottleneck migration | The bottleneck moves house instead of disappearing. **[synthesis]** |
| 不可约性 / 不可还原性 | irreducibility | One of the two tests for emergence. |
| 自治分级 L1–L5 | autonomy grading L1 to L5 | The scale of §6.5.4: assist, advise, human in the loop, controlled autonomy, autonomous operation. **[synthesis]** |
| 奇异性哨兵 | singularity sentinel | The BKM variable, promoted into the twin's vital signs. **[synthesis]** |
| 声称的证明 | claimed proof | A proof that has been asserted but not accepted. **[synthesis]** |
| 形式化验证 | formal verification | |

---

## Abbreviations

| Short form | Long form | First used |
|---|---|---|
| AAS | Asset Administration Shell | §2.1 |
| AGI | artificial general intelligence | §12.1 |
| APC | advanced process control | §4.4 |
| BKM | Beale-Kato-Majda (criterion) | §15.3 |
| CFD | computational fluid dynamics | §1.3 |
| CQL | Conservative Q-Learning | §6.5.3 |
| DCS | distributed control system | §1.2.1 |
| DT | Decision Transformer | §6.5.3 |
| IIoT | industrial internet of things | §1.2.4 |
| IR | infrared | §7.3 |
| LLM | large language model | §5.4 |
| LSTM | long short-term memory network | §1.4 |
| MCP | Model Context Protocol | §14.2 |
| MLIP | machine-learning potential | §7.5 |
| MPC | model predictive control | §1.8 |
| NRTL | non-random two-liquid | §4.3 |
| PINN | physics-informed neural network | §14.2 |
| RAG | retrieval-augmented generation | §10.4 |
| RL | reinforcement learning | §6.1 |
| RTO | real-time optimisation | §4.4 |
| SCADA | supervisory control and data acquisition | §1.2.1 |
| SHAP | SHapley Additive exPlanations | §6.3 |
| SIS | safety instrumented system | §3.2 |
| SRK | Soave-Redlich-Kwong (equation of state) | §4.3 |
| TST | transition state theory | §2.2 |
| UNIFAC | UNiversal Functional group Activity Coefficient | §4.3 |
| V&V | verification and validation | §4.5 |
| UQ | uncertainty quantification | §4.5 |

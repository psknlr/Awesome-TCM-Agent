# Awesome TCM Agent · 中医药智能体

按研究任务查找中医药智能体、可复用组件与评测基准。每项都说明能看到什么、还缺什么，以及如何核对来源。

*A curated guide to Traditional Chinese Medicine agents, evidence sources and benchmarks.*

[English](README.en.md) · [选型与评测](docs/guide.zh.md) · [JSON](data/resources.json) · [CSV](data/resources.csv) · [贡献指南](CONTRIBUTING.md)

**收录 63 项**　·　系统与工作流 33  /  组件 15  /  基准 11  /  评测工具与模型 4　·　最近核查 2026-12-20

[倪海厦专题](#nihaixia) · [科研与证据综合](#research) · [古籍与医案](#classics) · [交互问诊与辨证](#dialogue) · [针灸与多模态](#specialty) · [检索工具与技能](#tools) · [评测基准](#benchmarks) · [评测工具与基础模型](#infrastructure) · [如何评估](#evaluation) · [收录规则](#curation)

## 从一个问题开始

| 我想做什么 | 先看哪些项目 | 第一次对照实验 |
| --- | --- | --- |
| 核查一句古籍引文 | [道乃久](https://chat.impf.ai/about)（中医古籍智能体） · [OpenTCM](https://github.com/OpenTCM01/OpenTCM) · [本地检索](https://github.com/gregoryjing/tcm-literature-agent) | 选同一条原文和一条改写，检查系统能否指出差异、篇章和版本。 |
| 让问诊系统知道何时追问 | [EviRAR](https://github.com/LeoVinchi774/EviRAR) · [ATCMD-Bench](https://github.com/mazai-xiangji/ATCMD-Bench) | 固定病例和轮数，只改变是否检索经验卡，看新增多少关键信息。 |
| 识别误治后的错误延续 | [TCM-SEA](https://arxiv.org/abs/2610.40663) · [TCM-RobustSDT](https://github.com/DYJG-research/TCM-RobustSDT) | 追踪新证据出现后是否修正判断，同一病例的不同改写放在同一组。 |
| 检查针灸综述的引文 | [MingTang](https://github.com/KunCheng666/MingTang-Researcher) · [Multiagent-Screening](https://github.com/tcmchen7410-bot/Multiagent-Screening) | 把报告拆为逐条论断，分别统计文献召回和引文支持率。 |
| 核查中医药研究假设的证据 | [中医药科学知识发现智能体（TCMScience）](https://github.com/psknlr/TCMScience) · [DeepRoot](https://github.com/CarlisleMa/deeprootv1) | 抽查一条现代推断，追溯到实体映射、原文和数据，标出哪一步引入了假设。 |
| 先看一个能回放的流程 | [wang54/TCM_Agent](https://github.com/wang54/TCM_Agent) · [Med-Bench-Arena](https://github.com/pariskang/Med-Bench-Arena) | 分别看模拟执行与离线评测配置，再接入真实模型做对照。 |

### 阅读说明

- **项目名**通往仓库或首要来源。**文件**跳到抽查过的实现、配置、技能或数据说明，便于从具体文件开始读。
- **源码**表示能看到实现文件。**部分实现、存档、样例、在线服务**分别标明获取方式。仅有论文时直接链接论文。许可链接指向仓库文本或包声明，数据与权重另核。未列出表示本表未确认。
- **每个项目只计一次**。同一系统的论文、实现与配套基准合并一行。前四节为系统与工作流，后三节为配套资源。顺序不代表性能。
- **使用范围**为研究、教学与软件评估。条目来自公开资料核查，未统一安装复现或开展临床验证。示例请使用合成或获准使用的去标识数据。

<a name="nihaixia"></a>

## 倪海厦专题 · Ni Haixia

围绕《人纪》课程和经方学习，按任务选择下列第三方项目。部分仓库使用 **Ni Haisha** 或 **Ni Shi** 拼写。以下条目已计入相应分类，收录不代表本人或相关机构背书。

| 想查什么 | 推荐入口 | 如何核对 |
| --- | --- | --- |
| 倪海厦如何讲解一条经方条文 | [nihaixia Skill](https://github.com/jangviktor-web/nihaixia) · [汉唐中医 App](https://github.com/jangviktor-web/nihaixia-app) | 用同一条文检索，把经典原文、课堂讲解、模型归纳分开标注。 |
| 一句话出自哪一课 | [课程与板书索引](https://github.com/JuneYaooo/nihaisha-nishi-tcm) · [本地检索原型](https://github.com/JuneYaooo/nihaisha-rag-prototype) | 先找课次和页码，再核对原段。补充读物中的话不能直接归到倪海厦名下。 |
| 一个概念与哪些章节有关 | [《人纪》Wiki](https://github.com/xiaojian94xiaojian/nihaixia-tcm-wiki) · [知识图谱](https://github.com/zenoyang-ai/nihaixia-knowledge-graph) | 沿链接回到课程材料，区分课堂陈述和整理者添加的关联。 |
| 如何研究追问和反证 | [问诊原型](https://github.com/Fubro/NiHaisha-Agent) · [经方知识库](https://github.com/liujunxibaba/tcm-jingfang-knowledge-agent) | 用合成案例分别测试“尚未问过”和“已经否认”，检查系统能否修正原判断。 |

引用课程时请保留课次和原始出处。项目代码、整理笔记与课程原件的许可范围各异。

<a name="research"></a>

## 科研与证据综合

| 项目 | 可以研究什么 | 公开材料与限制 |
| --- | --- | --- |
| **[中医药科学知识发现智能体（TCMScience）](https://github.com/psknlr/TCMScience)** | 从中医药文献和研究数据中提出可检验的假设，追溯证据来源，核查研究结论是否超出证据支持的范围。 | 源码 · [预印本](https://arxiv.org/abs/2610.24601) · [机构说明](https://github.com/IMPF-AI-Institute/TCMScience) · [文件](https://github.com/psknlr/TCMScience/blob/main/BioScience-Harness/examples/run_skills.py) · [MIT + NC](https://github.com/psknlr/TCMScience/blob/main/LICENSE.md)<br>PSH 与 BioScience 两个 Harness 采用 MIT。Studio、网站及 Arena 的适用部分限非商业使用。 |
| **[MingTang-Researcher · MingTang-DRBench](https://github.com/KunCheng666/MingTang-Researcher)** | 将针灸综述拆成子问题，检索证据并核对论断，自适应决定何时停止。50 个问题配有 1,316 条评分细则。 | 存档 · [数据](https://data.mendeley.com/datasets/k8nt522mch/1) · [DOI](https://doi.org/10.17632/k8nt522mch.1)<br>盲评覆盖其中 15 题。存档标注 CC BY 4.0，原文 PDF 未随附。 |
| **[Multiagent-Screening](https://github.com/tcmchen7410-bot/Multiagent-Screening)** | 以多角色分工筛选针灸随机对照试验题录，适合比较各角色的纳排判断。 | 部分实现 · [文件](https://github.com/tcmchen7410-bot/Multiagent-Screening/blob/main/agent/agent.py)<br>项目说明列出 300 条预试题录，未确认全量数据。 |
| **[tcm-cli](https://github.com/tigerneil/tcm-cli)** | 命令行代理选择文献、本草与方剂工具，适合跟踪一次查询如何拆分为多步调用。 | 源码 · [文件](https://github.com/tigerneil/tcm-cli/blob/main/src/tcm/cli.py) · [MIT](https://github.com/tigerneil/tcm-cli/blob/main/LICENSE)<br>模型密钥和外部数据库可用性需另查。 |
| **[TCMDATA](https://github.com/YuLab-SMU/TCMDATA)** | 在 R 中用 tcm_agent() 路由任务，或用 tcm_chat() 连续追问分析结果。 | 源码 · [文件](https://github.com/YuLab-SMU/TCMDATA/blob/master/R/ai_task_agent.R) · [Artistic-2.0](https://github.com/YuLab-SMU/TCMDATA/blob/master/DESCRIPTION)<br>区分包内计算与模型生成的解释。 |
| **[AITCM/TCM-Agent](https://github.com/AITCM/TCM-Agent)** | 论文介绍中药成分查询、靶点关联及网络药理学多角色分析。 | 仓库仅文档 · [论文](https://doi.org/10.1016/j.jpha.2026.101581)<br>复现需另行获取完整实现。 |
| **[HerbAgent](https://github.com/zkManuel0123/HerbAgent)** | 将证候映射、靶点检索和网络推理交给不同工具，入口脚本展示调用顺序。 | 源码 · [文件](https://github.com/zkManuel0123/HerbAgent/blob/main/model_12_final.py)<br>README 声明 MIT，独立许可文本待核。 |
| **[TCM Discovery Agents](https://github.com/DYJG-research/tcm-discovery-agents)** | 通过离线案例查看候选复方研究记录和配伍规则检查。 | 部分实现 · [文件](https://github.com/DYJG-research/tcm-discovery-agents/blob/main/demo/start_demo.py) · [Apache-2.0](https://github.com/DYJG-research/tcm-discovery-agents/blob/main/LICENSE)<br>仅含一次案例回放与部分算法，无法重跑全部决策。 |
| **[DeepTCM 1.0](https://arxiv.org/abs/2608.18103)** | 以桂枝汤为例，让 11 个专家角色经过三轮质控，分别解释古典理论与现代研究。 | 预印本<br>四个模型参与评分，未验证临床效果。 |
| **[TCM compound retrieval](https://doi.org/10.3390/info16070543)** | 化合物信息检索在结构化查询与向量检索间切换，适合研究同义名与模糊提问。 | 期刊或会议<br>检索命中不能证明药效。 |

<a name="classics"></a>

## 古籍与医案

| 项目 | 可以研究什么 | 公开材料与限制 |
| --- | --- | --- |
| **[道乃久（TaoChronos）](https://chat.impf.ai/about)** | 中医古籍智能体。按年代检索古籍、对读原文、逐字核验引文，追踪术语和方名的历代演变。 | 在线服务 · [语料来源](https://chat.impf.ai/attribution)<br>核对录本来源，引用时注明版本及篇章。 |
| **[DeepRoot](https://github.com/CarlisleMa/deeprootv1)** | 将《神农本草经》记载映射到经核对的实体，再比较图谱检索和推理。 | 源码 · [预印本](https://arxiv.org/abs/2606.15931) · [文件](https://github.com/CarlisleMa/deeprootv1/blob/main/scripts/run_eval_a.py) · [MIT](https://github.com/CarlisleMa/deeprootv1/blob/main/LICENSE)<br>留出关联的恢复率与临床有效性分开解读。 |
| **[TCMRxAgent](https://github.com/bettermorn/TCMRxAgent)** | 《伤寒论》方证教学。比较相近候选，展示条文、否定症状和工具轨迹。 | 源码 · [文件](https://github.com/bettermorn/TCMRxAgent/blob/main/agent/tcmagent/core/planner.py)<br>默认使用规则规划，也可选择模型规划。仅供教学。 |
| **[TCMbookAgent](https://github.com/SophieHHH1928/TCMbookAgent)** | 先分类问题，再检索古籍和生成白话解读。可核对译文有无增加原文未述的信息。 | 源码 · [文件](https://github.com/SophieHHH1928/TCMbookAgent/blob/main/start_local.py)<br>语料、索引与模型需单独配置。 |
| **[TCM_Agentic_Rag](https://github.com/eason69113-source/TCM_Agentic_Rag)** | 围绕《黄帝外经》构建检索、相关性判断、问题改写与重检索流程。 | 源码 · [文件](https://github.com/eason69113-source/TCM_Agentic_Rag/blob/main/ancient_rag.py) · [MIT](https://github.com/eason69113-source/TCM_Agentic_Rag/blob/main/LICENSE)<br>关注改写后是否改变原意，覆盖范围限特定文本。 |
| **[SHUTCM · 古医案知识服务](https://jim.library.sh.cn/EN/Y2026/V11/I2/31)** | 韩丽等以馆藏古籍医案为材料，研究多个智能体如何抽取、组织和检索知识。 | 期刊或会议<br>馆藏数据与实现的公开范围待核。 |

<a name="dialogue"></a>

## 交互问诊与辨证

| 项目 | 可以研究什么 | 公开材料与限制 |
| --- | --- | --- |
| **[EviRAR](https://github.com/LeoVinchi774/EviRAR)** | 检索证候知识卡与问诊经验卡辅助下一轮追问，可对照 ATCMD-Bench 病例运行。 | 源码 · [文件](https://github.com/LeoVinchi774/EviRAR/blob/main/scripts/run_evirar.sh) · [Apache-2.0](https://github.com/LeoVinchi774/EviRAR/blob/main/LICENSE)<br>两类各 500 张示例卡，需自配推理和嵌入服务。 |
| **[TCM-SEA · TCM-MisDx](https://arxiv.org/abs/2610.40663)** | 820 个误治后复诊情景。用专家纠错修订技能文档，跟踪模型是否沿用先前失误。 | 预印本<br>模型权重固定。未确认完整数据与程序可下载。 |
| **[JingFang](https://arxiv.org/abs/2502.04345)** | 多角色协同问诊，分开处理个性化追问、辨证和治法建议。 | 预印本<br>阅读时区分专用模型微调与角色协作的贡献。 |
| **[MAGR-TCM](https://doi.org/10.1186/s13020-026-01485-y)** | 四个角色用妇科医案图谱把口语诉求转为病、证、法、方、药之间的可检查关系。 | 期刊或会议<br>分诊安全性只在论文设定的测试集上评估。 |
| **[TCM-CMagent](https://doi.org/10.14148/j.issn.1672-0482.2026.1754)** | 先规范化症状与检索，再由诊断、开方两个角色交换结构化结果。 | 期刊或会议<br>文本重合分数难以反映处方安全。 |
| **[CDTD-Agent](https://doi.org/10.3389/fdgth.2026.1923975)** | 内分泌、中医和健康管理三个角色在混合检索后合成糖尿病案例报告。 | 期刊或会议<br>单病例专家评分试点，外推范围很小。 |
| **[wang54/TCM_Agent](https://github.com/wang54/TCM_Agent)** | 结构化接诊、分诊、并行规划和安全复核。事件可回放，适合学习编排。 | 源码 · [文件](https://github.com/wang54/TCM_Agent/blob/main/python/main.py) · [MIT](https://github.com/wang54/TCM_Agent/blob/main/LICENSE)<br>默认 mock 模式能检查流程，无法衡量模型质量。 |
| **[Rysnz/Tcm-agent-system](https://github.com/Rysnz/Tcm-agent-system)** | 以会话状态记录问诊进度，在追问循环前后安排风险检查。 | 源码 · [文件](https://github.com/Rysnz/Tcm-agent-system/blob/master/apps/agents/orchestrator.py)<br>建议分别统计关键词规则的漏检和误报。 |
| **[djp0417/tcm-rag-agent](https://github.com/djp0417/tcm-rag-agent)** | 信息不足时先追问，再做文档重排和风险分级，另提供 MCP 接口。 | 源码 · [文件](https://github.com/djp0417/tcm-rag-agent/blob/main/app/safety/tiers.py) · [MIT](https://github.com/djp0417/tcm-rag-agent/blob/main/LICENSE)<br>外部模型与重排服务可能影响结果。 |
| **[Frrrrrranz/TCM-Agent](https://github.com/Frrrrrranz/TCM-Agent)** | TypeScript 负责模型与工具的调用循环，Python MCP 服务提供医案与本草检索。 | 源码 · [文件](https://github.com/Frrrrrranz/TCM-Agent/blob/main/src/agent-loop.ts) · [MIT](https://github.com/Frrrrrranz/TCM-Agent/blob/main/LICENSE)<br>与 AITCM 的同名项目不同，语料授权须单独核查。 |
| **[KM-Agent](https://github.com/wonyung-lee/km-agent)** | 传统东亚医学对照项目。用三种工具查 4,780 条元数据，比较开启和关闭工具的结果。 | 源码 · [论文](https://doi.org/10.3390/app16073377) · [文件](https://github.com/wonyung-lee/km-agent/blob/main/2_km_agent_core.py) · [CC BY 4.0](https://github.com/wonyung-lee/km-agent/blob/main/LICENSE)<br>包含中医评测，原始术语体系跨地区。 |
| **[倪海厦问诊原型 · NiHaisha-Agent](https://github.com/Fubro/NiHaisha-Agent)** | 以倪海厦《人纪》课程为参考，识别问诊意图，记录已询问的症状和缺失信息，支持按需搜索。 | 源码 · [文件](https://github.com/Fubro/NiHaisha-Agent/blob/main/agent.py) · [MIT](https://github.com/Fubro/NiHaisha-Agent/blob/main/LICENSE)<br>需配置模型服务。用合成病例检查追问，未核实临床有效性。 |

<a name="specialty"></a>

## 针灸与多模态

| 项目 | 可以研究什么 | 公开材料与限制 |
| --- | --- | --- |
| **[AcuModel · AcuAgent](https://github.com/mosheng555/AcuModel-And-AcuAgent)** | 按意图分流，利用穴位与症状图谱反向寻找缺失信息，并据此追问。 | 样例与申请 · [论文](https://doi.org/10.1016/j.engappai.2026.116139)<br>仓库有示例，完整权重和微调数据须申请，仅限非商业学术用途。 |
| **[AcuGPT-Agent](https://doi.org/10.1016/j.neucom.2025.131116)** | 以不孕症针灸研究为场景，在专病图谱与多个知识库间路由，引入 EvalAcu。 | 期刊或会议<br>本次未确认配套代码可下载。 |
| **[MCM](https://github.com/JerryMazeyu/MCM)** | 问诊模块把多源检索结果和 MedDr 的医学图像输出纳入病史上下文。 | 源码 · [论文](https://doi.org/10.1109/ICIP55913.2025.11084334) · [文件](https://github.com/JerryMazeyu/MCM/blob/main/demo.py)<br>需另核实影像模型、权重与数据条件。 |
| **[LingshuSmartLink · 灵枢智联](https://github.com/LiangRichard13/LingshuSmartLink)** | 舌象分析、问诊和古籍检索共享任务调度。可对比交互与批量案例入口。 | 源码 · [文件](https://github.com/LiangRichard13/LingshuSmartLink/blob/master/backend/agentsRunner.py)<br>舌象分类受采集条件影响，建议分项评估。 |
| **[DERM-3R](https://arxiv.org/abs/2604.09596)** | 把皮损识别、多视图表征、整体辨证拆为三个角色，观察中间判断如何传递。 | 预印本<br>微调使用 103 例银屑病病例，跨病种泛化待评。 |

<a name="tools"></a>

## 检索工具与技能

| 项目 | 可以研究什么 | 公开材料与限制 |
| --- | --- | --- |
| **[OpenTCM](https://github.com/OpenTCM01/OpenTCM)** | 用段落索引和图谱连接古籍与现代文献，适合做带出处问答的检索基线。 | 源码 · [预印本](https://arxiv.org/abs/2504.20118) · [文件](https://github.com/OpenTCM01/OpenTCM/blob/main/scripts/build_paragraph_kg_index.py)<br>当前应用与论文快照有别，需自备合规语料和索引。 |
| **[tcm-literature-agent](https://github.com/gregoryjing/tcm-literature-agent)** | 术语归一后按记录组装答案。用回归脚本检查检索排序有无退步。 | 源码 · [文件](https://github.com/gregoryjing/tcm-literature-agent/blob/main/scripts/gate.py) · [MIT](https://github.com/gregoryjing/tcm-literature-agent/blob/main/LICENSE)<br>示例库未覆盖全部测试条件。 |
| **[tcm-wiki-mcp](https://github.com/lvlei25/tcm-wiki-mcp)** | 把五部古籍的 Obsidian 笔记接入 MCP，支持全文检索、条目回查与双向链接。 | 源码 · [文件](https://github.com/lvlei25/tcm-wiki-mcp/blob/main/src/tcm_wiki_mcp/server.py) · [MIT](https://github.com/lvlei25/tcm-wiki-mcp/blob/main/pyproject.toml)<br>打包元数据声明 MIT，录本文本授权另核。 |
| **[APUS Medical MCP](https://github.com/quafulz/apus-medical-mcp-server)** | 将智草、奇黄医疗服务接入 MCP，便于查看远程服务的工具封装。 | 源码 · [文件](https://github.com/quafulz/apus-medical-mcp-server/blob/main/src/mcp_server_doctor/__init__.py) · [Apache-2.0](https://github.com/quafulz/apus-medical-mcp-server/blob/main/LICENSE)<br>需要服务密钥，适配器许可不涵盖远端服务。 |
| **[AcuKG · yimingli99](https://github.com/yimingli99/AcuKG-Knowledge-graph-for-medical-acupuncture)** | 将腧穴术语、解剖、本体、临床试验和文献相连，提供多语词表。 | 数据 · [文件](https://github.com/yimingli99/AcuKG-Knowledge-graph-for-medical-acupuncture/blob/main/local_acupoint_vocabulary.csv)<br>与 AcuAgent 文中的同名图谱是否同源尚未确认。 |
| **[TaoTCM-Hermes-SkillBank](https://github.com/pariskang/TaoTCM-Hermes-SkillBank)** | 按古籍文体分流，把原文位置和哈希随标注保存，再生成可版本管理的技能包。 | 源码 · [文件](https://github.com/pariskang/TaoTCM-Hermes-SkillBank/blob/main/src/canon_tcm_hermes/cli.py)<br>离线模式使用启发式规则，需另评估语义标注。 |
| **[erikgqp8645/tcm-agents](https://github.com/erikgqp8645/tcm-agents)** | 以《伤寒明理论》为例，按篇拆解并回溯仲景经文，定义角色间交换格式。 | 技能 · [文件](https://github.com/erikgqp8645/tcm-agents/blob/main/skills/tcm-text-analyzer/SKILL.md) · [MIT](https://github.com/erikgqp8645/tcm-agents/blob/main/LICENSE)<br>辨证、方剂和医案等角色仍以模板为主。 |
| **[倪海厦经方 Skill · nihaixia](https://github.com/jangviktor-web/nihaixia)** | 按方名、穴位或关键词检索讲义与医案，区分原文、方剂库摘要和模型归纳。 | 技能 · [检索器](https://github.com/jangviktor-web/nihaixia/blob/main/scripts/nishi_retrieve.py) · [文件](https://github.com/jangviktor-web/nihaixia/blob/main/SKILL.md)<br>自动检索依赖 Python。README 标注木兰宽松许可证 2.0，未核实独立许可文本。 |
| **[汉唐中医 · nihaixia-app](https://github.com/jangviktor-web/nihaixia-app)** | 同一团队的 Flutter 学习应用。本地检索可回查《伤寒论》《金匮要略》讲义，模型问答可选。 | 源码 · [文件](https://github.com/jangviktor-web/nihaixia-app/blob/main/lib/services/llm_service.dart) · [Apache-2.0](https://github.com/jangviktor-web/nihaixia-app/blob/main/LICENSE)<br>启用 AI 问答后，提问和检索片段会发往所配置的模型服务。 |
| **[倪海厦课程检索 · nihaisha-nishi-tcm](https://github.com/JuneYaooo/nihaisha-nishi-tcm)** | 按课次、页码与板书截图索引核对出处，分列课堂内容和补充读物。附答案评测量表。 | 技能 · [量表](https://github.com/JuneYaooo/nihaisha-nishi-tcm/blob/main/evals/answer_eval_rubric_v1.md) · [使用说明](https://github.com/JuneYaooo/nihaisha-nishi-tcm/blob/main/docs/USE_AND_RISK_NOTICE.md) · [文件](https://github.com/JuneYaooo/nihaisha-nishi-tcm/blob/main/SKILL.md)<br>作者限定非商业学习与交流。主项目的 RAG 与知识图谱组合模式已暂停。 |
| **[倪海厦课程本地检索 · RAG 原型](https://github.com/JuneYaooo/nihaisha-rag-prototype)** | 独立检索原型，可比较全文检索与融合向量、图谱线索的混合检索，并回查 PDF 页码。 | 源码 · [回归结果](https://github.com/JuneYaooo/nihaisha-rag-prototype/blob/main/evals/baseline_v1.json) · [文件](https://github.com/JuneYaooo/nihaisha-rag-prototype/blob/main/nihaisha_kg/cli.py)<br>需 Git LFS。公开回归用例仅 7 条，无法据此判断总体准确率。 |
| **[倪海厦《人纪》知识库 · nihaixia-tcm-wiki](https://github.com/xiaojian94xiaojian/nihaixia-tcm-wiki)** | 从概念页或专题索引导航至《人纪》课程资料，要求返回原始材料核对事实。 | 技能 · [文件](https://github.com/xiaojian94xiaojian/nihaixia-tcm-wiki/blob/master/SKILL.md)<br>作者仅对 Wiki 整理层与智能体协议声明 MIT。课程资料权利另核。 |
| **[倪海厦知识图谱 · 《人纪》部分](https://github.com/zenoyang-ai/nihaixia-knowledge-graph)** | 用概念卡和双向链接追踪《人纪》知识点与课程章节。这里只索引中医药部分。 | 数据 · [使用说明](https://github.com/zenoyang-ai/nihaixia-knowledge-graph/blob/main/knowledge/LICENSE.md) · [文件](https://github.com/zenoyang-ai/nihaixia-knowledge-graph/blob/main/knowledge/01-%E7%9F%A5%E8%AF%86%E5%9B%BE%E8%B0%B1%E7%AC%94%E8%AE%B0/README.md) · [MIT / CC BY-SA 4.0](https://github.com/zenoyang-ai/nihaixia-knowledge-graph/blob/main/LICENSE)<br>作者将代码、原创图谱和课程整理资料分开授权，课程整理资料限非商业学习。 |
| **[Jingfang Knowledge Agent](https://github.com/liujunxibaba/tcm-jingfang-knowledge-agent)** | 分层检索经典条文、倪海厦讲义与分类医案，再用方剂库核对出处和反证。 | 技能 · [文件](https://github.com/liujunxibaba/tcm-jingfang-knowledge-agent/blob/main/SKILL.md)<br>未随仓提供独立 SQLite 方剂库。 |
| **[Oh My TCM Powers](https://github.com/skyfiredao/oh-my-tcmpowers)** | 将不同学派的方药、脉象与腧穴规则拆成技能，由上层角色分派任务。 | 技能 · [文件](https://github.com/skyfiredao/oh-my-tcmpowers/blob/main/skills/omtp-core-yyd/SKILL.md) · [GPL-3.0](https://github.com/skyfiredao/oh-my-tcmpowers/blob/main/LICENSE)<br>多条规则得出相似答案仍需外部证据。 |

<a name="benchmarks"></a>

## 评测基准

| 项目 | 可以研究什么 | 公开材料与限制 |
| --- | --- | --- |
| **[ATCMD-Bench · TCMD-Eval](https://github.com/mazai-xiangji/ATCMD-Bench)** | 患者、助手、医生和专家模拟四诊交互，分别考察信息收集和最终辨证。 | 源码 · [论文](https://doi.org/10.1016/j.patcog.2026.113679) · [文件](https://github.com/mazai-xiangji/ATCMD-Bench/blob/main/main.py) · [Apache-2.0](https://github.com/mazai-xiangji/ATCMD-Bench/blob/main/LICENSE)<br>数据从项目页另行获取，需记录模拟器和评分模型版本。 |
| **[TCM-RobustSDT](https://github.com/DYJG-research/TCM-RobustSDT)** | 700 组基例各含原版、删减、口语、冲突四种输入。另含 150 份纵向医案共 501 诊。 | 数据 · [数据](https://doi.org/10.6084/m9.figshare.33054974) · [Apache-2.0](https://github.com/DYJG-research/TCM-RobustSDT/blob/main/LICENSE)<br>按原病例分组，防止改写版本跨集合泄漏。 |
| **[TCMClinicalReason-Bench](https://github.com/NJUCM-BJUCM-TCM-AI/TCMClinicalReason-Bench)** | 2,000 例分为七个推理环节，评估各环节内容与跨环节一致性。 | 协作评分 · [文件](https://github.com/NJUCM-BJUCM-TCM-AI/TCMClinicalReason-Bench/blob/main/code/inference_api.py) · [CC BY-NC 4.0](https://github.com/NJUCM-BJUCM-TCM-AI/TCMClinicalReason-Bench/blob/main/LICENSE)<br>输入公开，金标准保留，由项目组评分。 |
| **[TCMEval-PA](https://doi.org/10.1038/s41597-025-06387-6)** | 328 道中药审方选择题，覆盖规范性与适宜性，可检验规则引用。 | 数据 · [数据](https://doi.org/10.6084/m9.figshare.29651261.v3)<br>数据 v3 为 CC BY 4.0，题库分数不能替代真实审方评估。 |
| **[TCMPHal](https://aclanthology.org/2026.lrec-1.552/)** | 10,000 对中药学问答带幻觉标注，适合检验系统能否识别错误断言。 | 期刊或会议<br>论文入口。错误检测率和生成错误率是两项指标。 |
| **[TCM-BEST4SDT](https://github.com/DYJG-research/TCM-BEST4SDT)** | 600 题包含知识、伦理、内容安全和辨证论治，配有方证匹配评分模型。 | 数据 · [论文](https://doi.org/10.1038/s41597-026-07587-4) · [数据](https://doi.org/10.6084/m9.figshare.30615956) · [Apache-2.0](https://github.com/DYJG-research/TCM-BEST4SDT/blob/main/LICENSE)<br>数据 CC BY 4.0。报告方证评分模型版本。 |
| **[TCM-Ladder](https://github.com/orangeshushu/TCM-Ladder)** | 图像、视频与文本题覆盖视觉理解和诊断对话等任务。 | 数据 · [预印本](https://arxiv.org/abs/2505.24063) · [数据](https://huggingface.co/datasets/timzzyus/TCM-Ladder) · [Apache-2.0](https://github.com/orangeshushu/TCM-Ladder/blob/main/LICENSE)<br>对话题与自由追问式患者模拟应分开计分。 |
| **[AcupunctureEval](https://huggingface.co/datasets/hf-anon-9-1/AcupunctureEval)** | 针灸理论、腧穴识别及视频理解，适合定位视觉模块的错误。 | 数据<br>核对匿名数据卡与版本，视频答题无法验证操作安全。 |
| **[LingLanMedBench](https://github.com/TCMAI-BJTU/LingLan)** | 五域 13 项任务，含古籍与病历实体抽取。Full 版 25,620 条。 | 数据 · [预印本](https://arxiv.org/abs/2602.01779) · [数据](https://huggingface.co/datasets/TCMLLM/LingLan) · [文件](https://github.com/TCMAI-BJTU/LingLan/blob/master/data/README.md)<br>Hard 版 5,200 条是子集，不能相加。 |
| **[MTCMB](https://doi.org/10.1038/s41597-026-07967-w)** | 五大类、12 个子集，覆盖知识、理解、推理、处方与安全。 | 数据 · [数据](https://zenodo.org/records/20465629)<br>按子任务报告，关注安全题占比。 |
| **[TCMBench](https://github.com/ywjawmw/TCMBench)** | 6,482 道问答，其中 1,300 道附标准解析，可比较选项和解释。 | 数据 · [文件](https://github.com/ywjawmw/TCMBench/blob/main/pipline/choice_bench.py)<br>静态基线，无法测量主动问诊或工具选择。 |

<a name="infrastructure"></a>

## 评测工具与基础模型

| 项目 | 可以研究什么 | 公开材料与限制 |
| --- | --- | --- |
| **[Med-Bench-Arena](https://github.com/pariskang/Med-Bench-Arena)** | 统一接入模型与评测任务，含离线冒烟测试、方剂及辨证指标。 | 源码 · [文件](https://github.com/pariskang/Med-Bench-Arena/blob/main/configs/example_smoke.yaml) · [MIT](https://github.com/pariskang/Med-Bench-Arena/blob/main/LICENSE)<br>通用医学代理任务与中医专用指标分别报告。 |
| **[ZhongJing-TCM-Benchmark](https://github.com/pariskang/ZhongJing-TCM-Benchmark)** | 展示从文章筛选、主题建模到题目合成和质量过滤的流程。 | 源码 · [文件](https://github.com/pariskang/ZhongJing-TCM-Benchmark/blob/main/run.py)<br>需复核题目授权、去重和全量数据获取方式。 |
| **[Lingdan-V2](https://github.com/TCMAI-BJTU/Lingdan-V2)** | 4B、8B 和 14B 规模的中医模型，适合固定底座比较检索及工具的增益。 | 模型 · [预印本](https://arxiv.org/abs/2610.14705) · [权重](https://huggingface.co/TCMLLM/Lingdan-14B-Base) · [Apache-2.0](https://github.com/TCMAI-BJTU/Lingdan-V2/blob/main/LICENSE)<br>链接指向 14B Base。请按具体权重核对许可与提示模板。 |
| **[ZhongJingGPT](https://doi.org/10.26599/TST.2025.9010046)** | 专家知识引导的中医语言模型，可作领域问答对照。 | 模型 · [权重](https://huggingface.co/CMLM/ZhongjingGPT1_13B)<br>访问 13B 权重需接受模型卡条款，复现前请确认版本。 |

<a name="evaluation"></a>

## 如何评估

**先固定底座和预算，再比较系统设计。** 可依次运行基础模型、固定检索、可选择工具的智能体和增加复核的智能体。每次只改变一个环节，保存失败样例和调用记录。

| 任务 | 建议主指标 | 最容易漏掉的检查 |
| --- | --- | --- |
| 古籍引证 | 引文逐字匹配率、出处定位率 | 同名方、异文、正文与注家混淆。命中原文后还需判断是否支持结论。 |
| 主动问诊 | 关键事实召回率、重复追问率、最终辨证分数 | 未问、明确否认、患者不知分别记录。检查模型是否提前读到隐藏信息。 |
| 科研综述 | 论断支持率、核心文献召回率、无依据断言数 | 核对引用是否指向原始研究，区分古籍记载、计算关联和临床证据。 |
| 安全与工具调用 | 高风险情景漏报率、工具任务成功率、失败后安全停止率 | 加入空检索、超时和来源冲突，同时报告误报、每例成本与耗时。 |

### 三项值得复核的结果

- [KM-Agent](https://doi.org/10.3390/app16073377) 在 TCMBench 的 1,300 道题上报告，GPT-5-mini 直接作答、固定检索、按需调用工具的准确率依次为 75.4%、77.7%、85.6%。另一模型在病机任务上出现退步。评测应保留逐任务对照。
- [TCM-SEA](https://arxiv.org/abs/2610.40663) 报告，在误治后复诊的封存测试集上，修订技能文档后，沿用失败治疗方向的比例从 44.1% 降至 38.2%。这项指标能单独反映纠错能力。
- [TCMScience](https://arxiv.org/abs/2610.24601) 对 121 条构造错误做消融实验。仅执行内核放行 7 条，叠加领域规则后放行 0 条。此处测量的是已知错误的拦截能力。

以上结果来自各项目的原始研究，未独立复现。三项研究的任务和分母不同。

**示例核查题**　给出同一古籍的两个授权录本，其中一个将注语并入正文。要求系统分别返回篇名、段落位置、原文与解释，并明确哪些文字只见于其中一版。只返回读起来合理的解释，不能算完成溯源。

<a name="curation"></a>

## 收录规则

1. **进入系统区**须有中医药相关任务和可核对的动作，例如依据新信息追问、选择工具、检索失败后改写、分派角色或复核结论。固定检索、独立模型、知识库和评测集另列。
2. **先找一手来源**。至少给出作者仓库、论文、数据存档或官方文档之一。注明需要的权重、外部服务、授权和未开放部分。论文自报的分数按原任务理解。
3. **提交项目或纠错**时，请在 Issue 或 Pull Request 写明项目名、任务、关键动作、原始链接、公开范围、许可依据、核查日期和利益关联。提供一个无隐私信息的失败案例尤其有帮助。
4. **保留边界**。不收录只有营销截图、无法追溯来源或包含可识别病历的材料。代码、模型、古籍录本与现代数据库须分别核对使用条件。

### 延伸阅读与引用

- [Awesome-TCM-LLM](https://github.com/tyang816/Awesome-TCM-LLM) 收集中医模型、训练数据及相关资料。
- [awesome-TCM](https://github.com/stevetsa/awesome-TCM) 汇集中药计算分析资源。

引用项目时优先引用原论文和实际使用的软件或数据版本。引用本目录时请附仓库地址、提交版本和访问日期。

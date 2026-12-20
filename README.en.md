# Awesome TCM Agent

Find agents, components and benchmarks for Traditional Chinese Medicine (TCM) by task. Each entry identifies the public artifact and its limits.

[简体中文](README.md) · [Study guide in Chinese](docs/guide.zh.md) · [JSON](data/resources.json) · [CSV](data/resources.csv) · [Contribute](CONTRIBUTING.md)

**63 entries**　·　33 systems and workflows  /  15 components  /  11 benchmarks  /  4 evaluation tools and models　·　Last checked 2026-12-20

[Ni Haixia](#nihaixia) · [Research and evidence synthesis](#research) · [Classical texts and historical cases](#classics) · [Interactive consultation and syndrome reasoning](#dialogue) · [Acupuncture and multimodal agents](#specialty) · [Retrieval, MCP and skills](#tools) · [Benchmarks](#benchmarks) · [Evaluation tools and base models](#infrastructure) · [Evaluation](#evaluation) · [Curation](#curation)

## Start with a question

| Goal | Start here | First comparison |
| --- | --- | --- |
| Check a classical quotation | [TaoChronos](https://chat.impf.ai/about) · [OpenTCM](https://github.com/OpenTCM01/OpenTCM) · [tcm-literature-agent](https://github.com/gregoryjing/tcm-literature-agent) | Compare an exact quote with a paraphrase. Check the edition, chapter and changed characters. |
| Decide when to ask a follow-up | [EviRAR](https://github.com/LeoVinchi774/EviRAR) · [ATCMD-Bench](https://github.com/mazai-xiangji/ATCMD-Bench) | Hold patients and turn budgets fixed. Toggle inquiry cards and count additional key findings. |
| Detect persistence after a failed decision | [TCM-SEA](https://arxiv.org/abs/2610.40663) · [TCM-RobustSDT](https://github.com/DYJG-research/TCM-RobustSDT) | Track revisions after new findings. Keep variants of each case together. |
| Audit an acupuncture review | [MingTang](https://github.com/KunCheng666/MingTang-Researcher) · [Multiagent-Screening](https://github.com/tcmchen7410-bot/Multiagent-Screening) | Split reports into claims. Measure reference recall and citation support separately. |
| Check the evidence for a TCM research hypothesis | [TCMScience](https://github.com/psknlr/TCMScience) · [DeepRoot](https://github.com/CarlisleMa/deeprootv1) | Trace one inference to its entity mapping, source passage and data. Mark where assumptions enter. |
| Inspect a replayable workflow | [wang54/TCM_Agent](https://github.com/wang54/TCM_Agent) · [Med-Bench-Arena](https://github.com/pariskang/Med-Bench-Arena) | Examine mock execution and offline evaluation separately before testing a live model. |

### How to read the list

- **Project names** lead to a repository or primary source. **File** opens a sampled implementation, configuration, skill or dataset note.
- **Code** indicates visible implementation files. Other labels distinguish partial releases, archives, samples and hosted services. Linked license names refer to a particular file or package declaration. An omitted license is unconfirmed here.
- Each system, its paper and a bundled benchmark share one row. The first four sections list systems and workflows. The remaining sections list supporting resources. Order carries no performance claim.
- For research, teaching and software evaluation. This is a review of public artifacts without uniform execution or clinical validation. Use synthetic or authorized de-identified examples.

<a name="nihaixia"></a>

## Ni Haixia · 倪海厦

These third-party projects cover Ni Haixia’s Ren Ji lectures and classical formula studies. Some repositories use **Ni Haisha** or **Ni Shi**. The entries are counted once in their respective categories. Inclusion implies no personal or institutional endorsement.

| Goal | Start here | What to check |
| --- | --- | --- |
| Compare an explanation with a classical passage | [nihaixia Skill](https://github.com/jangviktor-web/nihaixia) · [Hantang app](https://github.com/jangviktor-web/nihaixia-app) | Search for the same passage. Label the classical text, lecture commentary and model summary separately. |
| Locate a quotation | [Lesson and board index](https://github.com/JuneYaooo/nihaisha-nishi-tcm) · [Local retrieval prototype](https://github.com/JuneYaooo/nihaisha-rag-prototype) | Verify the lesson, page and surrounding passage. Check whether the words come from a supplementary book. |
| Trace a concept across chapters | [Ren Ji wiki](https://github.com/xiaojian94xiaojian/nihaixia-tcm-wiki) · [Knowledge graph](https://github.com/zenoyang-ai/nihaixia-knowledge-graph) | Follow the links back to course materials. Identify relationships added by editors. |
| Test follow-up questions and counterevidence | [Consultation prototype](https://github.com/Fubro/NiHaisha-Agent) · [Jingfang knowledge base](https://github.com/liujunxibaba/tcm-jingfang-knowledge-agent) | Use synthetic cases to test unasked versus explicitly denied findings and track changes to the initial hypothesis. |

Cite the original lesson and location. Check the terms for software, curated notes and course materials separately.

<a name="research"></a>

## Research and evidence synthesis

| Project | What to study | Access and limitations |
| --- | --- | --- |
| **[TCMScience](https://github.com/psknlr/TCMScience)** | A scientific knowledge discovery agent for traditional Chinese medicine. It proposes testable hypotheses, tracks sources and checks whether the evidence supports each claim. | Code · [Preprint](https://arxiv.org/abs/2610.24601) · [Institute](https://github.com/IMPF-AI-Institute/TCMScience) · [File](https://github.com/psknlr/TCMScience/blob/main/BioScience-Harness/examples/run_skills.py) · [MIT + NC](https://github.com/psknlr/TCMScience/blob/main/LICENSE.md)<br>Both harnesses use MIT. Covered Studio, website and Arena materials are noncommercial. |
| **[MingTang-Researcher · MingTang-DRBench](https://github.com/KunCheng666/MingTang-Researcher)** | Plans subquestions, checks claims and decides when to stop searching. The acupuncture benchmark has 50 questions and 1,316 rubric items. | Archive · [Data](https://data.mendeley.com/datasets/k8nt522mch/1) · [DOI](https://doi.org/10.17632/k8nt522mch.1)<br>Blinded review covered 15 questions. The archive lists CC BY 4.0 and excludes source PDFs. |
| **[Multiagent-Screening](https://github.com/tcmchen7410-bot/Multiagent-Screening)** | Combines multiple screening decisions for acupuncture trial citations. | Partial code · [File](https://github.com/tcmchen7410-bot/Multiagent-Screening/blob/main/agent/agent.py)<br>The authors describe a 300-citation pilot release. |
| **[tcm-cli](https://github.com/tigerneil/tcm-cli)** | A CLI plans calls to literature, herb and formula tools. Inspect how one query becomes a sequence of operations. | Code · [File](https://github.com/tigerneil/tcm-cli/blob/main/src/tcm/cli.py) · [MIT](https://github.com/tigerneil/tcm-cli/blob/main/LICENSE)<br>Model credentials and database access are separate dependencies. |
| **[TCMDATA](https://github.com/YuLab-SMU/TCMDATA)** | Routes R tasks through tcm_agent() and supports follow-up discussion via tcm_chat(). | Code · [File](https://github.com/YuLab-SMU/TCMDATA/blob/master/R/ai_task_agent.R) · [Artistic-2.0](https://github.com/YuLab-SMU/TCMDATA/blob/master/DESCRIPTION)<br>Distinguish computed outputs from model interpretations. |
| **[AITCM/TCM-Agent](https://github.com/AITCM/TCM-Agent)** | The paper describes multi-agent analysis of herbal constituents and target associations. | Docs only · [Paper](https://doi.org/10.1016/j.jpha.2026.101581)<br>The project repository explicitly retains documentation only. |
| **[HerbAgent](https://github.com/zkManuel0123/HerbAgent)** | Coordinates syndrome mapping, target lookup and graph analysis in one script. | Code · [File](https://github.com/zkManuel0123/HerbAgent/blob/main/model_12_final.py)<br>MIT is stated in the README. A separate license file was not confirmed. |
| **[TCM Discovery Agents](https://github.com/DYJG-research/tcm-discovery-agents)** | An offline case illustrates candidate formula review and compatibility checks. | Partial code · [File](https://github.com/DYJG-research/tcm-discovery-agents/blob/main/demo/start_demo.py) · [Apache-2.0](https://github.com/DYJG-research/tcm-discovery-agents/blob/main/LICENSE)<br>One replay and selected algorithms are available. The full decision process cannot be rerun from this release. |
| **[DeepTCM 1.0](https://arxiv.org/abs/2608.18103)** | Eleven roles review classical and modern interpretations of Guizhi decoction over three rounds. | Preprint<br>Four LLMs scored the reports. Clinical benefit was outside the evaluation. |
| **[TCM compound retrieval](https://doi.org/10.3390/info16070543)** | Combines structured queries and vector retrieval for TCM compound questions. | Publication<br>Retrieval does not establish therapeutic benefit. |

<a name="classics"></a>

## Classical texts and historical cases

| Project | What to study | Access and limitations |
| --- | --- | --- |
| **[TaoChronos · 道乃久](https://chat.impf.ai/about)** | An agent for classical Chinese medical texts. It retrieves passages by period, verifies quotations character by character and traces changes in terminology and formula names. | Service · [Sources](https://chat.impf.ai/attribution)<br>Verify the transcription source and cite the edition and chapter. |
| **[DeepRoot](https://github.com/CarlisleMa/deeprootv1)** | Grounds the Shennong Bencao Jing in a checked graph and separates entity grounding from reasoning. | Code · [Preprint](https://arxiv.org/abs/2606.15931) · [File](https://github.com/CarlisleMa/deeprootv1/blob/main/scripts/run_eval_a.py) · [MIT](https://github.com/CarlisleMa/deeprootv1/blob/main/LICENSE)<br>Recovery of held-out associations is a retrieval result. |
| **[TCMRxAgent](https://github.com/bettermorn/TCMRxAgent)** | Compares similar Shanghan Lun formula patterns with passages, negative findings and tool traces. | Code · [File](https://github.com/bettermorn/TCMRxAgent/blob/main/agent/tcmagent/core/planner.py)<br>Rule-based planning is the default. Model planning is optional. For teaching only. |
| **[TCMbookAgent](https://github.com/SophieHHH1928/TCMbookAgent)** | Routes questions to classical passages and translates the results into modern Chinese. | Code · [File](https://github.com/SophieHHH1928/TCMbookAgent/blob/main/start_local.py)<br>Requires corpus, index and model setup. Check commentary against the original. |
| **[TCM_Agentic_Rag](https://github.com/eason69113-source/TCM_Agentic_Rag)** | Grades retrieved passages and rewrites weak queries before searching Huangdi Waijing again. | Code · [File](https://github.com/eason69113-source/TCM_Agentic_Rag/blob/main/ancient_rag.py) · [MIT](https://github.com/eason69113-source/TCM_Agentic_Rag/blob/main/LICENSE)<br>Test for query drift. Coverage is text-specific. |
| **[SHUTCM · 古医案知识服务](https://jim.library.sh.cn/EN/Y2026/V11/I2/31)** | Han and colleagues use multiple agents to organize and retrieve historical case records held by Shanghai University of TCM. | Publication<br>Access to the collection and implementation remains unconfirmed. |

<a name="dialogue"></a>

## Interactive consultation and syndrome reasoning

| Project | What to study | Access and limitations |
| --- | --- | --- |
| **[EviRAR](https://github.com/LeoVinchi774/EviRAR)** | Retrieves syndrome and inquiry cards to guide the next question. The runner targets ATCMD-Bench cases. | Code · [File](https://github.com/LeoVinchi774/EviRAR/blob/main/scripts/run_evirar.sh) · [Apache-2.0](https://github.com/LeoVinchi774/EviRAR/blob/main/LICENSE)<br>Includes 500 example cards per type. Provide inference and embedding endpoints. |
| **[TCM-SEA · TCM-MisDx](https://arxiv.org/abs/2610.40663)** | Tests whether an agent persists with failed decisions across 820 simulated follow-ups. Expert feedback edits a skill document. | Preprint<br>Weights stay fixed. Full data and code access were not confirmed. |
| **[JingFang](https://arxiv.org/abs/2502.04345)** | Coordinates adaptive intake, syndrome differentiation and treatment reasoning across specialist agents. | Preprint<br>Separate the effects of specialist fine-tuning from collaboration. |
| **[MAGR-TCM](https://doi.org/10.1186/s13020-026-01485-y)** | Four agents map colloquial gynecology questions to a graph linking diseases, patterns, principles, formulas and herbs. | Publication<br>Triage safety results apply to the study test set. |
| **[TCM-CMagent](https://doi.org/10.14148/j.issn.1672-0482.2026.1754)** | Normalizes symptoms and retrieves evidence before two roles exchange structured diagnostic and prescription outputs. | Publication<br>Text overlap is a weak proxy for safety. |
| **[CDTD-Agent](https://doi.org/10.3389/fdgth.2026.1923975)** | Combines endocrinology, TCM and health-management perspectives in one diabetes report after hybrid retrieval. | Publication<br>An expert-rated pilot with one case. |
| **[wang54/TCM_Agent](https://github.com/wang54/TCM_Agent)** | Runs intake, triage, parallel planning and review with replayable events. | Code · [File](https://github.com/wang54/TCM_Agent/blob/main/python/main.py) · [MIT](https://github.com/wang54/TCM_Agent/blob/main/LICENSE)<br>Default mock mode tests control flow only. |
| **[Rysnz/Tcm-agent-system](https://github.com/Rysnz/Tcm-agent-system)** | Persists intake state and calls safety checks around a question loop. | Code · [File](https://github.com/Rysnz/Tcm-agent-system/blob/master/apps/agents/orchestrator.py)<br>Test missed alerts and false positives separately. |
| **[djp0417/tcm-rag-agent](https://github.com/djp0417/tcm-rag-agent)** | Requests missing details before retrieval, reranking and rule-based review. Includes an MCP interface. | Code · [File](https://github.com/djp0417/tcm-rag-agent/blob/main/app/safety/tiers.py) · [MIT](https://github.com/djp0417/tcm-rag-agent/blob/main/LICENSE)<br>External model and reranker choices can change outcomes. |
| **[Frrrrrranz/TCM-Agent](https://github.com/Frrrrrranz/TCM-Agent)** | A TypeScript loop calls Python MCP tools for case and herb retrieval. | Code · [File](https://github.com/Frrrrrranz/TCM-Agent/blob/main/src/agent-loop.ts) · [MIT](https://github.com/Frrrrrranz/TCM-Agent/blob/main/LICENSE)<br>Distinct from AITCM/TCM-Agent. Check corpus rights separately. |
| **[KM-Agent](https://github.com/wonyung-lee/km-agent)** | An East Asian medicine comparison project with three tools over 4,780 records and a no-tool baseline. | Code · [Paper](https://doi.org/10.3390/app16073377) · [File](https://github.com/wonyung-lee/km-agent/blob/main/2_km_agent_core.py) · [CC BY 4.0](https://github.com/wonyung-lee/km-agent/blob/main/LICENSE)<br>Its TCM tests draw on terminology from several traditions. |
| **[Fubro/NiHaisha-Agent](https://github.com/Fubro/NiHaisha-Agent)** | A Ren Ji–inspired prototype detects consultation intent, tracks reported and missing findings and can request a web search. | Code · [File](https://github.com/Fubro/NiHaisha-Agent/blob/main/agent.py) · [MIT](https://github.com/Fubro/NiHaisha-Agent/blob/main/LICENSE)<br>Requires a model endpoint. Use synthetic cases to study questioning. Clinical performance was not verified. |

<a name="specialty"></a>

## Acupuncture and multimodal agents

| Project | What to study | Access and limitations |
| --- | --- | --- |
| **[AcuModel · AcuAgent](https://github.com/mosheng555/AcuModel-And-AcuAgent)** | Routes acupuncture questions and uses a graph to elicit missing findings. | Samples + request · [Paper](https://doi.org/10.1016/j.engappai.2026.116139)<br>Samples are public. Full weights and tuning data require a noncommercial academic request. |
| **[AcuGPT-Agent](https://doi.org/10.1016/j.neucom.2025.131116)** | Routes queries across specialist knowledge bases and an infertility-focused acupuncture graph. Introduces EvalAcu. | Publication<br>A working code link was not confirmed. |
| **[MCM](https://github.com/JerryMazeyu/MCM)** | Combines multi-source retrieval with MedDr image outputs during consultation. | Code · [Paper](https://doi.org/10.1109/ICIP55913.2025.11084334) · [File](https://github.com/JerryMazeyu/MCM/blob/main/demo.py)<br>Check image model, weight and data requirements separately. |
| **[LingshuSmartLink · 灵枢智联](https://github.com/LiangRichard13/LingshuSmartLink)** | Coordinates tongue-image classification, questioning and text retrieval through interactive and case-based entry points. | Code · [File](https://github.com/LiangRichard13/LingshuSmartLink/blob/master/backend/agentsRunner.py)<br>Report image performance by acquisition condition. |
| **[DERM-3R](https://arxiv.org/abs/2604.09596)** | Three roles handle lesion recognition, multi-view representation and syndrome reasoning. | Preprint<br>Fine-tuned on 103 psoriasis cases. Cross-condition generalization is uncertain. |

<a name="tools"></a>

## Retrieval, MCP and skills

| Project | What to study | Access and limitations |
| --- | --- | --- |
| **[OpenTCM](https://github.com/OpenTCM01/OpenTCM)** | Links classical passages and modern literature for source-traceable GraphRAG. | Code · [Preprint](https://arxiv.org/abs/2504.20118) · [File](https://github.com/OpenTCM01/OpenTCM/blob/main/scripts/build_paragraph_kg_index.py)<br>The current app differs from the paper snapshot. Supply permitted corpora and indexes. |
| **[tcm-literature-agent](https://github.com/gregoryjing/tcm-literature-agent)** | Normalizes terminology, assembles answers from records and checks for retrieval regressions. | Code · [File](https://github.com/gregoryjing/tcm-literature-agent/blob/main/scripts/gate.py) · [MIT](https://github.com/gregoryjing/tcm-literature-agent/blob/main/LICENSE)<br>Demo data cover only part of the test suite. |
| **[tcm-wiki-mcp](https://github.com/lvlei25/tcm-wiki-mcp)** | Exposes full-text search, entry lookup and backlinks over Obsidian notes on five classics via MCP. | Code · [File](https://github.com/lvlei25/tcm-wiki-mcp/blob/main/src/tcm_wiki_mcp/server.py) · [MIT](https://github.com/lvlei25/tcm-wiki-mcp/blob/main/pyproject.toml)<br>Package metadata declares MIT. Check transcription rights separately. |
| **[APUS Medical MCP](https://github.com/quafulz/apus-medical-mcp-server)** | Wraps APUS medical services as MCP tools for remote requests. | Code · [File](https://github.com/quafulz/apus-medical-mcp-server/blob/main/src/mcp_server_doctor/__init__.py) · [Apache-2.0](https://github.com/quafulz/apus-medical-mcp-server/blob/main/LICENSE)<br>A service key is required. Adapter licensing excludes the remote service. |
| **[AcuKG · yimingli99](https://github.com/yimingli99/AcuKG-Knowledge-graph-for-medical-acupuncture)** | Connects acupuncture terminology to anatomical ontologies, clinical trials and literature. Includes a multilingual vocabulary. | Data · [File](https://github.com/yimingli99/AcuKG-Knowledge-graph-for-medical-acupuncture/blob/main/local_acupoint_vocabulary.csv)<br>Identity with AcuAgent’s similarly named graph is unconfirmed. |
| **[TaoTCM-Hermes-SkillBank](https://github.com/pariskang/TaoTCM-Hermes-SkillBank)** | Routes passages by genre and records text offsets and hashes when building versioned skills. | Code · [File](https://github.com/pariskang/TaoTCM-Hermes-SkillBank/blob/main/src/canon_tcm_hermes/cli.py)<br>Offline mode uses heuristics. Evaluate semantic annotation separately. |
| **[erikgqp8645/tcm-agents](https://github.com/erikgqp8645/tcm-agents)** | Links chapters of Shanghan Mingli Lun back to Zhang Zhongjing’s passages and defines role handoffs. | Skill · [File](https://github.com/erikgqp8645/tcm-agents/blob/main/skills/tcm-text-analyzer/SKILL.md) · [MIT](https://github.com/erikgqp8645/tcm-agents/blob/main/LICENSE)<br>Other roles are largely templates. |
| **[jangviktor-web/nihaixia](https://github.com/jangviktor-web/nihaixia)** | Retrieves Ni Haixia lecture notes and cases by formula, acupoint or keyword. Distinguishes quotations from summaries and model inferences. | Skill · [Retriever](https://github.com/jangviktor-web/nihaixia/blob/main/scripts/nishi_retrieve.py) · [File](https://github.com/jangviktor-web/nihaixia/blob/main/SKILL.md)<br>Automated retrieval requires Python. The README names MulanPSL-2.0, but a separate license file was not verified. |
| **[nihaixia-app](https://github.com/jangviktor-web/nihaixia-app)** | A Flutter study app from the same maintainer. Local lecture search covers Shanghan Lun and Jingui Yaolüe, with optional model-assisted Q&A. | Code · [File](https://github.com/jangviktor-web/nihaixia-app/blob/main/lib/services/llm_service.dart) · [Apache-2.0](https://github.com/jangviktor-web/nihaixia-app/blob/main/LICENSE)<br>When enabled, model Q&A sends the question and retrieved passages to the configured endpoint. |
| **[Ni Haisha course search](https://github.com/JuneYaooo/nihaisha-nishi-tcm)** | Traces course material by lesson, page or board image. Separates lecture evidence from supplementary reading and provides an evaluation rubric. | Skill · [Rubric](https://github.com/JuneYaooo/nihaisha-nishi-tcm/blob/main/evals/answer_eval_rubric_v1.md) · [Use terms](https://github.com/JuneYaooo/nihaisha-nishi-tcm/blob/main/docs/USE_AND_RISK_NOTICE.md) · [File](https://github.com/JuneYaooo/nihaisha-nishi-tcm/blob/main/SKILL.md)<br>The author specifies noncommercial study and exchange. The combined RAG and graph mode in this skill is paused. |
| **[nihaisha-rag-prototype](https://github.com/JuneYaooo/nihaisha-rag-prototype)** | A separate prototype compares full-text lookup with hybrid retrieval using embeddings and graph links. Results point back to PDF pages. | Code · [Regression results](https://github.com/JuneYaooo/nihaisha-rag-prototype/blob/main/evals/baseline_v1.json) · [File](https://github.com/JuneYaooo/nihaisha-rag-prototype/blob/main/nihaisha_kg/cli.py)<br>Requires Git LFS. Seven regression cases are insufficient to estimate overall accuracy. |
| **[nihaixia-tcm-wiki](https://github.com/xiaojian94xiaojian/nihaixia-tcm-wiki)** | Navigates Ren Ji topics and concept pages, then directs the agent back to the source text to check facts. | Skill · [File](https://github.com/xiaojian94xiaojian/nihaixia-tcm-wiki/blob/master/SKILL.md)<br>The README states MIT for the curated wiki and agent protocol only. Check course material rights separately. |
| **[Ni Haixia Knowledge Graph](https://github.com/zenoyang-ai/nihaixia-knowledge-graph)** | Connects Ren Ji concepts and course chapters through linked notes. This entry covers the TCM material only. | Data · [Use terms](https://github.com/zenoyang-ai/nihaixia-knowledge-graph/blob/main/knowledge/LICENSE.md) · [File](https://github.com/zenoyang-ai/nihaixia-knowledge-graph/blob/main/knowledge/01-%E7%9F%A5%E8%AF%86%E5%9B%BE%E8%B0%B1%E7%AC%94%E8%AE%B0/README.md) · [MIT / CC BY-SA 4.0](https://github.com/zenoyang-ai/nihaixia-knowledge-graph/blob/main/LICENSE)<br>Software uses MIT and original graph content uses CC BY-SA 4.0. The project limits course compilations to noncommercial study. |
| **[Jingfang Knowledge Agent](https://github.com/liujunxibaba/tcm-jingfang-knowledge-agent)** | Searches classical passages, Ni Haixia lecture notes and case records separately, then checks attribution and counterevidence against a formula database. | Skill · [File](https://github.com/liujunxibaba/tcm-jingfang-knowledge-agent/blob/main/SKILL.md)<br>The independent SQLite formula database is excluded. |
| **[Oh My TCM Powers](https://github.com/skyfiredao/oh-my-tcmpowers)** | Dispatches modular skills for classical frameworks, pulse concepts and acupoints. | Skill · [File](https://github.com/skyfiredao/oh-my-tcmpowers/blob/main/skills/omtp-core-yyd/SKILL.md) · [GPL-3.0](https://github.com/skyfiredao/oh-my-tcmpowers/blob/main/LICENSE)<br>Agreement across rules still needs independent evidence. |

<a name="benchmarks"></a>

## Benchmarks

| Project | What to study | Access and limitations |
| --- | --- | --- |
| **[ATCMD-Bench · TCMD-Eval](https://github.com/mazai-xiangji/ATCMD-Bench)** | Simulates four roles to evaluate evidence gathering and final syndrome differentiation separately. | Code · [Paper](https://doi.org/10.1016/j.patcog.2026.113679) · [File](https://github.com/mazai-xiangji/ATCMD-Bench/blob/main/main.py) · [Apache-2.0](https://github.com/mazai-xiangji/ATCMD-Bench/blob/main/LICENSE)<br>The dataset is linked separately. Record simulator and judge versions. |
| **[TCM-RobustSDT](https://github.com/DYJG-research/TCM-RobustSDT)** | Each of 700 cases has original, reduced, colloquial and conflicting inputs. Another 150 longitudinal records cover 501 visits. | Data · [Data](https://doi.org/10.6084/m9.figshare.33054974) · [Apache-2.0](https://github.com/DYJG-research/TCM-RobustSDT/blob/main/LICENSE)<br>Split by source case to avoid leaking variants. |
| **[TCMClinicalReason-Bench](https://github.com/NJUCM-BJUCM-TCM-AI/TCMClinicalReason-Bench)** | Evaluates seven reasoning stages and their consistency across 2,000 cases. | Team scoring · [File](https://github.com/NJUCM-BJUCM-TCM-AI/TCMClinicalReason-Bench/blob/main/code/inference_api.py) · [CC BY-NC 4.0](https://github.com/NJUCM-BJUCM-TCM-AI/TCMClinicalReason-Bench/blob/main/LICENSE)<br>Inputs are public. The team retains gold labels and scores submissions. |
| **[TCMEval-PA](https://doi.org/10.1038/s41597-025-06387-6)** | Tests prescription rules and appropriateness through 328 multiple-choice questions. | Data · [Data](https://doi.org/10.6084/m9.figshare.29651261.v3)<br>Data v3 use CC BY 4.0. Test live prescription review separately. |
| **[TCMPHal](https://aclanthology.org/2026.lrec-1.552/)** | Offers 10,000 annotated pharmacy question–answer pairs for hallucination detection. | Publication<br>Paper link. Error detection and error generation require separate measures. |
| **[TCM-BEST4SDT](https://github.com/DYJG-research/TCM-BEST4SDT)** | Covers knowledge, ethics, safety and syndrome-based treatment in 600 questions. | Data · [Paper](https://doi.org/10.1038/s41597-026-07587-4) · [Data](https://doi.org/10.6084/m9.figshare.30615956) · [Apache-2.0](https://github.com/DYJG-research/TCM-BEST4SDT/blob/main/LICENSE)<br>Data use CC BY 4.0. Report the formula–pattern reward model version. |
| **[TCM-Ladder](https://github.com/orangeshushu/TCM-Ladder)** | Tests visual comprehension and diagnostic dialogue across text, images and video. | Data · [Preprint](https://arxiv.org/abs/2505.24063) · [Data](https://huggingface.co/datasets/timzzyus/TCM-Ladder) · [Apache-2.0](https://github.com/orangeshushu/TCM-Ladder/blob/main/LICENSE)<br>Score scripted dialogue separately from adaptive patient simulation. |
| **[AcupunctureEval](https://huggingface.co/datasets/hf-anon-9-1/AcupunctureEval)** | Covers acupuncture knowledge, point recognition and video understanding. | Data<br>Check the anonymous dataset card and revision. Video QA cannot validate procedural safety. |
| **[LingLanMedBench](https://github.com/TCMAI-BJTU/LingLan)** | Thirteen tasks in five domains include entity extraction from classics and medical records. Full has 25,620 items. | Data · [Preprint](https://arxiv.org/abs/2602.01779) · [Data](https://huggingface.co/datasets/TCMLLM/LingLan) · [File](https://github.com/TCMAI-BJTU/LingLan/blob/master/data/README.md)<br>Hard is a 5,200-item subset of Full. |
| **[MTCMB](https://doi.org/10.1038/s41597-026-07967-w)** | Twelve subsets cover knowledge, comprehension, reasoning, prescription and safety. | Data · [Data](https://zenodo.org/records/20465629)<br>Report per-task results and the fraction of safety items. |
| **[TCMBench](https://github.com/ywjawmw/TCMBench)** | Offers 6,482 questions, including 1,300 with official explanations. | Data · [File](https://github.com/ywjawmw/TCMBench/blob/main/pipline/choice_bench.py)<br>A static baseline that leaves questioning and tool choice untested. |

<a name="infrastructure"></a>

## Evaluation tools and base models

| Project | What to study | Access and limitations |
| --- | --- | --- |
| **[Med-Bench-Arena](https://github.com/pariskang/Med-Bench-Arena)** | Connects models to evaluation tasks. Includes an offline smoke test and TCM formula and syndrome metrics. | Code · [File](https://github.com/pariskang/Med-Bench-Arena/blob/main/configs/example_smoke.yaml) · [MIT](https://github.com/pariskang/Med-Bench-Arena/blob/main/LICENSE)<br>Separate general medical agent tasks from TCM-specific scores. |
| **[ZhongJing-TCM-Benchmark](https://github.com/pariskang/ZhongJing-TCM-Benchmark)** | Shows article screening, topic modeling, item generation and quality filters. | Code · [File](https://github.com/pariskang/ZhongJing-TCM-Benchmark/blob/main/run.py)<br>Check item rights, deduplication and complete dataset access. |
| **[Lingdan-V2](https://github.com/TCMAI-BJTU/Lingdan-V2)** | A 4B, 8B and 14B TCM model family for controlled retrieval and tool ablations. | Model · [Preprint](https://arxiv.org/abs/2610.14705) · [Weights](https://huggingface.co/TCMLLM/Lingdan-14B-Base) · [Apache-2.0](https://github.com/TCMAI-BJTU/Lingdan-V2/blob/main/LICENSE)<br>The link points to 14B Base. Check each checkpoint’s terms and prompt template. |
| **[ZhongJingGPT](https://doi.org/10.26599/TST.2025.9010046)** | An expert-knowledge-guided model for domain QA comparisons. | Model · [Weights](https://huggingface.co/CMLM/ZhongjingGPT1_13B)<br>The linked 13B checkpoint requires acceptance of access conditions. Match the paper version before reproducing. |

<a name="evaluation"></a>

## Evaluation

**Hold the base model and budget constant.** Compare a model alone, fixed retrieval, tool selection, then tool selection with verification. Change one component at a time and keep failure cases and execution logs.

| Task | Suggested measures | Checks that are easy to miss |
| --- | --- | --- |
| Classical sources | Exact-quote match and location accuracy | Test homonymous formulas, variant readings and commentary. A matching quote may fail to support the claim. |
| Interactive intake | Key-fact recall, repeated questions and final syndrome score | Keep unasked, denied and unknown findings distinct. Check for leakage from hidden records. |
| Research synthesis | Supported claims, core reference recall and unsupported statements | Trace citations to primary studies. Keep historical, computational and clinical evidence distinct. |
| Safety and tools | Missed alerts, task completion and safe stopping after failures | Inject timeouts, empty results and conflicting sources. Report false alarms, cost and latency. |

### Three results worth checking

- [KM-Agent](https://doi.org/10.3390/app16073377) reports GPT-5-mini accuracy of 75.4% unaided, 77.7% with fixed retrieval and 85.6% with selective tool use on 1,300 TCMBench items. A different model declined on a pathogenesis task. Keep per-task controls.
- [TCM-SEA](https://arxiv.org/abs/2610.40663) reports that persistence with a failed treatment direction fell from 44.1% to 38.2% after skill edits on a sealed follow-up test. This isolates one aspect of error correction.
- [TCMScience](https://arxiv.org/abs/2610.24601) tested 121 constructed errors. The execution kernel alone released seven. Adding domain checks reduced that count to zero on these known failure modes.

These author-reported results use different tasks and denominators. They have not been independently reproduced here.

**Example test**　Provide two authorized transcriptions of a classic. One merges commentary into the main text. Request the chapter, location, source text and interpretation for each version. Ask which words occur in only one version. A fluent explanation alone earns no credit for provenance.

<a name="curation"></a>

## Curation

1. The systems sections require a TCM task plus a documented action such as eliciting missing facts, selecting a tool, rewriting a failed query, delegating a role or checking a claim. Fixed retrievers, standalone models and benchmarks have separate sections.
2. Provide at least one primary source, such as the authors’ repository, paper, dataset archive or official documentation. Identify gated weights, external services, permissions and missing artifacts.
3. To suggest a project or correction, use an Issue or Pull Request. Include the task, action, primary links, access limits, license evidence, date checked and affiliations. A privacy-safe failure case is especially useful.
4. We exclude unsupported promotional claims, untraceable material and identifiable patient records. Check terms for code, models, transcriptions and databases separately.

### Related collections and citation

- [Awesome-TCM-LLM](https://github.com/tyang816/Awesome-TCM-LLM) covers TCM models, datasets and related material.
- [awesome-TCM](https://github.com/stevetsa/awesome-TCM) collects computational resources for herbal medicine.

Cite each original paper and the software or data revision used. To cite this list, include its repository URL, commit and access date.

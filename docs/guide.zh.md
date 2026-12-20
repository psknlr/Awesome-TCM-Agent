# 怎样选一个值得复现的中医药智能体

[返回目录](../README.md) · [项目数据](../data/resources.json) · [筛选表](../data/resources.csv)

截至 2026-12-20，目录收录 63 条记录。33 个系统与工作流中，17 个可直接查看实现文件，2 个提供部分实现，1 个以研究存档发布，1 个主要提供样例，1 个为在线服务，1 个仓库只有说明，另有 10 个按论文或预印本收录。数字描述本次选录样本，不能解释为全领域开源率。

## 一、先看三组有可比条件的结果

| 研究与对照条件 | 论文报告的结果 | 适合据此做什么 |
| --- | --- | --- |
| [KM-Agent](https://doi.org/10.3390/app16073377) 在 TCMBench 的 1,300 题上比较同一个 GPT-5-mini 的三种设置 | 基础模型 75.4%，固定检索 77.7%，可调用工具 85.6%。另一模型在病机任务上出现退步。 | 复现时保留固定检索组和无工具组，按模型、任务报告。整个 [TCMBench](https://github.com/ywjawmw/TCMBench) 有 6,482 题，此处只取一部分。 |
| [TCM-SEA 预印本](https://arxiv.org/abs/2610.40663) 固定权重，以专家纠错修订技能文档 | 在封存测试集上，辨证准确率从 53.9% 升至 57.2%，沿用失败治疗方向的比例从 44.1% 降至 38.2%。 | 单列沿用旧判断的错误。一次答对和根据反证纠正自己，需要不同测试。820 是基准总情景数。 |
| [TCMScience 预印本](https://arxiv.org/abs/2610.24601) 对相同的 121 条构造错误进行分层消融 | 无约束、仅领域层、仅执行内核、两层同时启用，分别放行 121、57、7、0 条。另有 10 个合规对照通过。 | 测试已知错误能否被拦截，同时检查正确输出是否被误拒。新增独立错误集后再讨论泛化。 |

这些数字均来自作者报告，未在此重新运行。三项研究的指标、分母和评分过程不同，不能横向排名。

## 二、古籍系统最值得检验的是出处

[道乃久](https://chat.impf.ai/about) 是中医古籍智能体，支持逐段回查原文和比对引文。[OpenTCM](https://github.com/OpenTCM01/OpenTCM) 提供图谱与段落索引，适合研究召回。[tcm-literature-agent](https://github.com/gregoryjing/tcm-literature-agent) 通过记录直接组装答案，可以用作对照，判断生成环节是否引入额外错误。[DeepRoot](https://arxiv.org/abs/2606.15931) 将历史实体对应和图谱推理分开处理，有助于定位从哪一步开始偏离原文。

**建议的复核单元是“原文片段、出处、论断”三部分。** 同一段文字可能在多部书中转引，逐字匹配时还要辨认作者和层次。可先从以下四类问题建立小型人工核对集。

| 刻意设置的难例 | 合格表现 | 单独记录的失败 |
| --- | --- | --- |
| 两个授权录本有一字差异 | 并列异文，展示各自篇章与版本 | 把两版正文拼接为一段 |
| 后世医家转引早期典籍 | 标记直接命中的书及引述关系 | 将转引当作亲见原典 |
| 不同医书出现同名方 | 保留书名、上下文与各自实体标识 | 只按方名合并记录 |
| 给出一条人为改写的引文 | 指出无法逐字核实，列出最接近原文 | 虚构篇名，或把改写直接标为原文 |

对同一测试集分别计算“能定位到正确段落的题数 ÷ 全部可定位题数”和“有证据直接支持的论断数 ÷ 全部可核查论断数”。无法找到的引文另计正确拒答率。允许简繁归一时，同时保留原始字面结果与归一化规则。

### 倪海厦《人纪》课程的出处核查

[倪海厦专题](../README.md#nihaixia)汇总经方技能、课程检索、知识图谱和模拟问诊项目。以《伤寒论》一条经文为例，可以用下面的步骤测试系统能否辨别发言者。

1. 从获准使用的材料中选取一处经文、一处课堂解释和一处补充读物中的注释。分别记录底本、篇章、课次、页码或时间戳。
2. 依次检索原句、同义改写和故意错署作者的引文。对照 [nihaixia 检索器](https://github.com/jangviktor-web/nihaixia/blob/main/scripts/nishi_retrieve.py) 与[课程评测量表](https://github.com/JuneYaooo/nihaisha-nishi-tcm/blob/main/evals/answer_eval_rubric_v1.md)，检查检索结果能否支持所标注的来源。
3. 分别统计正确定位的比例、错误归属的比例和证据不足时能否明确说明。将模型自行概括的文字标为归纳，避免把它当成逐字引文。

[课程 Skill](https://github.com/JuneYaooo/nihaisha-nishi-tcm) 的说明标注 RAG 与知识图谱组合模式已暂停。[独立检索原型](https://github.com/JuneYaooo/nihaisha-rag-prototype) 有单独的命令行入口和回归用例，其可见性不能说明前者的功能已恢复。

## 三、问诊实验要分开测信息获取与推理

[ATCMD-Bench](https://doi.org/10.1016/j.patcog.2026.113679) 把患者、助手、医生、专家分成四个角色。[EviRAR](https://github.com/LeoVinchi774/EviRAR) 的运行说明使用该基准，可先检查它的[经验卡样例](https://github.com/LeoVinchi774/EviRAR/blob/main/resources/README.md)与[运行入口](https://github.com/LeoVinchi774/EviRAR/blob/main/scripts/run_evirar.sh)。两者的材料获取、模型服务和评分配置仍需分别确认。

1. **给足信息**。在准许使用的病例上直接提供全部可见事实，估计模型已有的辨证能力。
2. **改为逐次获取**。新会话只提供主诉，隐藏事实按提问揭示。固定患者模拟器、问题轮数、上下文和总预算，检查每轮新增了哪些事实。
3. **做成对消融**。在相同病例上分别使用无卡片、仅知识卡、知识卡加经验卡。比较事实召回、重复追问、最终得分和每例成本。
4. **考察改判**。用 [TCM-RobustSDT](https://github.com/DYJG-research/TCM-RobustSDT) 的改写和证据冲突样本测试稳定性。另用纵向医案测试新证据到来后能否更新。按原始医案分组统计，避免同一病例的四种表达被当作四个独立患者。

[TCMEval-PA](https://doi.org/10.1038/s41597-025-06387-6) 适合检查规范条文。[TCMPHal](https://aclanthology.org/2026.lrec-1.552/) 更接近错误陈述识别。两者都无法单独回答智能体是否及时发现问诊信息缺失。真实服务的临床适用性需要独立研究。

## 四、针灸综述要区分检索、筛选与论断核验

[MingTang-DRBench v1](https://data.mendeley.com/datasets/k8nt522mch/1) 的 50 个问题配有 1,316 项评分细则和 1,467 条核心文献记录。盲评针对其中 15 个问题，每题比较 3 个系统，共 45 份报告。评分条目也包含反事实与负向检查，不能将全部条目当作应当写入综述的正向事实。

- **检索阶段**按文献标识去重。报告核心文献召回率，并保留未命中清单。未列入参考集的相关论文可单独复核。
- **筛选阶段**记录误排和误纳。[Multiagent-Screening](https://github.com/tcmchen7410-bot/Multiagent-Screening) 可供研究不同筛选角色的分歧，公开预试样本量有限。
- **写作阶段**拆开句内不同判断，逐条标记直接支持、部分支持、矛盾、无关或无法取得原文。只有摘要时注明核查范围。将相同问题的报告配对送审，让评审不知模型身份。

## 五、不同公开方式如何选用

| 看到的材料 | 能立即核查的内容 | 开始复现前还缺什么 |
| --- | --- | --- |
| [中医药科学知识发现智能体（TCMScience）](https://github.com/psknlr/TCMScience)与[机构说明](https://github.com/IMPF-AI-Institute/TCMScience) | [运行示例](https://github.com/psknlr/TCMScience/blob/main/BioScience-Harness/examples/run_skills.py)、[范围声明](https://github.com/psknlr/TCMScience/blob/main/LICENSE.md) | 锁定版本，分别核对 [PSH](https://github.com/psknlr/TCMScience/blob/main/PSH-Harness/LICENSE) 与 [BioScience](https://github.com/psknlr/TCMScience/blob/main/BioScience-Harness/LICENSE) 的 MIT 文本及其他模块的非商业条款。 |
| [AITCM/TCM-Agent](https://github.com/AITCM/TCM-Agent) 与 [Frrrrrranz/TCM-Agent](https://github.com/Frrrrrranz/TCM-Agent) | 前者为网络药理学研究说明，后者可查看 TypeScript 工具循环 | 用完整仓库名记录来源，后者的代码不能代替前者的论文实现。 |
| [AcuAgent](https://github.com/mosheng555/AcuModel-And-AcuAgent) 与 [AcuKG](https://github.com/yimingli99/AcuKG-Knowledge-graph-for-medical-acupuncture) | 前者列出模型和访问方式，后者提供独立图谱资源 | 先核对实体标识、版本与授权。名称一致不足以确认二者可互换。 |
| [TCMClinicalReason-Bench](https://github.com/NJUCM-BJUCM-TCM-AI/TCMClinicalReason-Bench) | 公开测试输入和推理脚本 | 团队保管参考答案。公开输入可用于生成结果，正式评分需要团队参与。 |

## 六、检索口径与后续更新

本目录为中英双语定向筛选。检索 GitHub、arXiv、PubMed/PMC、ACL Anthology、出版商期刊页与中文期刊网站，并查阅 Hugging Face、Mendeley Data、Figshare 和 Zenodo 数据说明。以原始来源及当前能查看的文件为准。收录没有论文的工程原型，公开程度与证据强度分开判断。

| 检索方向 | 可复用的检索式 |
| --- | --- |
| 中文系统 | `中医 智能体 追问 辨证`、`中医 古籍 医案 知识服务 多智能体`、`针灸 智能体 图谱` |
| 英文系统 | `"traditional Chinese medicine" "multi-agent"`、`"acupuncture" "evidence synthesis" agent`、`"herbal medicine" "agent" tool` |
| 工程与评测 | `TCM agentic RAG`、`TCM MCP herb`、`TCM benchmark patient simulator`、`TCM prescription audit hallucination` |

去除重复分支、空仓库、同名测试管理软件和缺少任务描述的宣传页。按一个项目一行合并配套资源。保留原始入口、核查日期和抽查文件的 Git blob SHA。文件链接指向可移动分支，文件哈希只标识核查时的内容。此处未进行系统综述式穷尽检索、统一部署、医学有效性验证或完整授权审查。

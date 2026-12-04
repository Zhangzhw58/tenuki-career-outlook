# 类似项目调研：AI 算力供需 / 芯片产能 / 技能缺口

调研时间：2026-12-04（UTC+8）。方法：WebSearch + GitHub API 按 star 排序检索（关键词：gpu supply demand、cowos、hbm capacity、semiconductor supply chain、chokepoint、gpu price index、skill gap job postings、ai talent 等），再读候选仓库的 README。
star 数、更新时间均为调研当天读到的数。

## 结论先说

1. **数据层已经有人做得很好，不必重复造**：Epoch AI 的一组开放数据集（芯片销量、芯片组件即 CoWoS/HBM/晶圆、前沿数据中心、芯片进口）是目前最好的免费来源，CC-BY 授权，CSV 可下载，季度级、带置信区间；GPU 租价有好几个开放指数（含免费 API）。
2. **“找卡脖子环节”的方法论项目也有了**：2026 年 5–6 月冒出一批 Claude Skill（Serenity 系列、紫苏叶），把“沿资本开支往上游找窄节点”的投资方法写成提示词和评分表。但它们**面向选股**，数据靠手填、没有时间线，也不管人。
3. **就业侧只有“AI 岗位占比”这种粗指标**（Indeed、OWID/Lightcast），中国没有开放的招聘数据，只有猎聘、脉脉的年度报告。
4. **空白**：没有一个开源项目把「供给侧产能与投产时间线 → 哪个环节在哪个时间窗口缺 → 缺口对应什么岗位和技能 → 会不会被基础模型吃掉」串起来，**站在个人职业选择的角度**，并且**有中国视角**。这正是我们要做的。

## 一、供需与产能数据（可直接当数据源用）

| 项目 | 做了什么 | 更新频率 | 缺什么 |
|---|---|---|---|
| [Epoch AI · AI Chip Sales](https://epoch.ai/data/ai-chip-sales) | 估算 Nvidia、AMD、Google TPU、Amazon、华为旗舰 AI 芯片的季度出货量、算力（H100e）、成本、功耗，带 90% 置信区间。到 2025Q4 五大厂累计约 2000 万颗，Nvidia 占 68%、Google 占 19% | 持续更新，下载页显示 2026-11-24 有更新 | 只有华为一家国产厂商；不覆盖寒武纪、海光、摩尔、沐曦；不给前瞻预测 |
| [Epoch AI · AI Chip Components](https://epoch.ai/data/ai-chip-components) | 估算各设计方消耗的逻辑晶圆、CoWoS 封装、HBM。结论：四大厂 2025 年吃掉全球 >90% 的 CoWoS 和 HBM（按价值），但只占先进逻辑晶圆约 12% | 覆盖 2024Q1–2025Q4，季度 | 只到 2025 年底，没有 2026–2028 的产能规划和投产节点；文档自己说单季度数字不可靠 |
| [Epoch AI · Frontier Data Centers](https://epoch.ai/data/frontier-data-centers) | 用卫星图和审批文件核实大型 AI 数据中心的容量和建设进度；2026-09 版覆盖 86 个站点、约占全球 AI 算力 44% | 不定期，按站点更新 | 基本是美国站点，中国几乎没有 |
| [Epoch AI · GPU Clusters](https://epoch.ai/data/gpu-clusters)（已弃用） | 500+ 个 GPU 集群 | 已停更 | 被上一项取代 |
| [Epoch AI · AI Chip Imports](https://epoch.ai/data/ai-chip-imports) | 用海关数据把季度出货分摊到各国 | 2026-10-27 更新 | — |
| [Epoch AI · ML Hardware](https://epoch.ai/data/machine-learning-hardware) | 180+ 款加速器的规格库 | 持续 | 只有规格，没有产量 |
| [AI 2027 · Compute Forecast](https://ai-2027.com/supplements/compute-forecast) | 把晶圆（N5/N3）和 CoWoS 产能当约束，预测 2027-12 全球 AI 算力约 1 亿 H100e（相对 2025-03 增长 10 倍） | 一次性发布 | 静态报告，不更新，不对照实际 |
| [IEA · Energy and AI Observatory](https://www.iea.org/news/as-energy-and-ai-links-grow-new-iea-observatory-provides-latest-data-and-analysis) | 数据中心用电：2025 年 485 TWh，增长 17%，AI 数据中心 +50%；2030 年约 950 TWh | 年度 + 不定期 | 电力只是一个约束，不连芯片 |
| [ETO · Chip Explorer / 先进半导体供应链数据集](https://eto.tech/dataset-docs/chipexplorer) | 设备、材料、工艺、国家、企业的关系，CSV 在 GitHub 上 | 基本停留在 CSET 2021 年的报告 | 过时，没有产能和时间 |
| [aolofsson/awesome-semiconductor-startups](https://github.com/aolofsson/awesome-semiconductor-startups)（803★，2026-12 仍在更新） | 半导体初创公司开放数据库 + 交互看板 | 持续，接受 PR | 是名录，不是供需 |
| 中国信通院算力报告（[例：2026 绿色算力报告](https://www.news.cn/tech/20260822/c2ed1d77f03a421d85c064f39536fa88/c.html)） | 中国智能算力 2025 年 1590 EFLOPS，2026-06 达到 2185 EFLOPS；“十五五”目标 2030 年 9800 EFLOPS | 每年几份 PDF | 只有总量，没有分厂商产量和产能；PDF 需要人工摘录 |

**商业付费的（拿不到数据，但能看到公开摘要）**：[SemiAnalysis Accelerator & HBM Model / Datacenter Model](https://semianalysis.com/semianalysis-models/)（22 家厂商、85+ 款 SKU、预测到 2030 年，机构价格不公开）、TrendForce（CoWoS 新闻可免费看，比如 [2026-06 报道 CoWoS 供需缺口到 2026 年底从 20% 收窄到 10%](https://www.trendforce.com/news/2026/06/15/news-tsmc-cowos-supply-demand-gap-reportedly-seen-narrowing-from-20-to-10-by-end-2026-as-capacity-expands)）、[Futurum Silicon Tracker](https://futurumgroup.com/?p=76500)、[SEMI Conductor 看板](https://www.semi.org/en/industry-groups/supply-chain-management/conductor-dashboard)（年费约 9600–12000 美元）。

## 二、“缺不缺”的价格信号

| 项目 | 做了什么 | 更新频率 | 缺什么 |
|---|---|---|---|
| [getcomputable/gpu-index](https://github.com/getcomputable/gpu-index)（27★，Apache-2.0，数据 CC BY-NC） | 开放、可复算的 GPU 租价指数（H100/H200/B200/B300），**免费 REST API、无需密钥**，还有 MCP 服务 | 每日 | 只有美元云厂商报价，没有国产卡和国内云 |
| [SemiAnalysis GPU 指数](https://gpu-index.semianalysis.com/) | H100/A100/B200 现货与合约综合指数，H100 一年合约价从 2025-10 的 1.70 美元涨到 2026-03 的 2.35 美元 | 每小时/每日 | 部分公开 |
| Silicon Data SDH100RT | H100 租价指数，2026-10-24 为 2.88 美元/卡时，比 2025-12 高 44% | 每日 | 商业 |
| AIMultiple / GetDeploying / Uvik | 云 GPU 挂牌价指数，部分可下载 | 每周/每月 | 挂牌价不等于成交价 |

这些是判断“现在缺不缺卡”最快的信号：**租价涨就是还缺**。2026 年下半年 H100 租价比一年前高四成多，说明至少到 2026 年底仍是供不应求。

## 三、找卡脖子环节的方法论项目（最接近我们的想法）

| 项目 | 做了什么 | 更新 | 缺什么 |
|---|---|---|---|
| [videGavin/serenity-analyst](https://github.com/videGavin/serenity-analyst)（36★）、[zongmin-yu/serenity-skills](https://github.com/zongmin-yu/serenity-skills)（34★）、[leslieyeo/serenity-reply](https://github.com/leslieyeo/serenity-reply)（131★）等 | 把 X 上投资者 Serenity 的 1000+ 条帖子蒸馏成 Claude Skill：沿超大厂资本开支往上游找“人人都要、没人能造、扩产要好几年”的窄节点；带 12 层 AI 硬件链 JSON 图谱和供应商边 | 2026-05 发布后基本没再更新 | 面向美股选股；知识是一次性蒸馏的，不跟踪产能时间线；不管就业；没有中国厂商 |
| [AmberQian/perilla-leaf-chokepoint-skills](https://github.com/AmberQian/perilla-leaf-chokepoint-skills)（5★，中文） | “紫苏叶理论”咽喉节点研究工作台：7 问筛选、0–100 评分、证据分级、GitHub Pages 网页工作台 | 2026-06 | 同样面向选股，数据靠手动录入，没有时间维度 |
| [koala73/worldmonitor](https://github.com/koala73/worldmonitor)（9.1 万★） | 实时全球情报看板（地缘、航运咽喉、市场、能源），带 API 和 MCP | 每日 | 太宽，不深入半导体产能，也不管职业 |
| Project Sentinel（论文 [arXiv 2605.15842](https://arxiv.org/pdf/2605.15842) 相关，仓库已 404） | 用 OSINT 评估半导体卡脖子风险的原型 | — | 仓库已经找不到 |

## 四、技能与岗位缺口

| 项目 | 做了什么 | 更新频率 | 缺什么 |
|---|---|---|---|
| [hiring-lab/ai-tracker](https://github.com/hiring-lab/ai-tracker)（Indeed，CC-BY） | 各国 AI / GenAI 岗位占全部招聘的比例，日度 | 每月刷新 | 不含中国；只有“AI 占比”，不分细方向 |
| [OWID · AI 岗位占比](https://ourworldindata.org/grapher/share-artificial-intelligence-job-postings)（数据来自 Lightcast / AI Index） | 年度 AI 岗位占比 | 年度 | 粗 |
| [Datamata Skill Scarcity Index](https://huggingface.co/datasets/datamatastudios/skill-scarcity-index) | 用招聘时长、薪资溢价、重复发帖给技能打“稀缺分” | 不明 | 不针对 AI 硬件链 |
| Qarera 36 万条招聘数据（CC BY 4.0，[介绍](https://dev.to/nitin_singh_44dfd28c4929f/we-counted-the-skills-in-360000-job-postings-ai-was-the-most-requested-hard-skill-1146)） | 2025-12 到 2026-06 的岗位技能抽取 | 一次性 | 海外为主 |
| [lizzyzbrzbt-creator/ai-talent-tracker](https://github.com/lizzyzbrzbt-creator/ai-talent-tracker)（0★） | 标题就是“跟踪中美 AI 产业链人才需求” | 2026-06 建仓后只有一行 README | 空壳，说明有人想到了但没做 |
| 猎聘《[2026 人工智能行业人才供需趋势洞察](https://news.qq.com/rain/a/20260718A0002E00)》、脉脉《[2026 年 1–2 月中高端人才洞察](https://cn.chinadaily.com.cn/a/202603/11/WS69b14058a310942cc49a2a17.html)》 | 中国侧：需求从纯算法转向“软硬融合 + 产业落地”，架构、硬件、嵌入式成为新紧缺方向；AI 岗位平均月薪 60738 元 | 年度 / 季度 PDF 或新闻稿 | 不开放原始数据，口径不一 |
| 各类求职清单（[SimplifyJobs/Summer2027-Internships](https://github.com/SimplifyJobs/Summer2027-Internships) 4.8 万★、[speedyapply/2027-AI-College-Jobs](https://github.com/speedyapply/2027-AI-College-Jobs) 6.7k★） | 每日更新的岗位清单 | 每日 | 是名单不是分析，但说明“给求职者用的、每天更新”的仓库很受欢迎 |

## 五、我们项目的差异化设计建议

**定位一句话**：一个给理工科研究生/工程师用的“未来 2–3 年缺口雷达”（项目后来定名为“脱先 / Tenuki”）——把 AI 硬件链每个环节的**产能时间线**和**岗位技能**接起来，回答“哪里会缺人、什么时候缺、会不会被基础模型吃掉”，中国视角优先。

和现有项目比，差在这五点：

1. **时间线是一等公民**（别人都没有）。每个环节记录：现有产能 → 已宣布扩产 → 开工 → 设备进场 → 量产爬坡 → 集中释放的季度。缺口不是一个数，而是“某个窗口缺、某个窗口可能过剩”。比如 CoWoS 2026 年底缺口收窄，HBM、ABF 基板、电力、液冷可能接力成为瓶颈。数据源直接接 Epoch CSV + TrendForce/公司财报的公开数字，每条带来源和日期。
2. **供给缺口 → 岗位技能映射**（就业侧没人做）。每个节点挂上对应的岗位族（如“先进封装良率/量检测算法”“HBM 测试”“液冷/电力工程”“国产卡软件栈适配”“推理系统优化”），给出：需求信号（招聘量、薪资、扩产带来的人头）、供给信号（对口专业毕业生、转行门槛）、证据等级。
3. **“会不会被基础模型吃掉”评分**。对每个岗位族单独评：工作里有多少是“通用模型 + 少量数据就能做”的，有多少依赖物理成像、产线数据、工艺知识、硬件接触这些模型拿不到的东西。这是做工业检测的人最关心、也是所有现有项目都不碰的问题。
4. **中国厂商和国产替代单列**。Epoch 只有华为；我们补上昇腾、寒武纪、海光、摩尔线程、沐曦，以及中芯先进制程、长鑫 HBM、盛合/长电/通富先进封装，信源用财报、招股书、信通院报告。
5. **预测账本，可证伪**。每个判断写成“到某日期，某指标会到某范围”，到期自动回查打分（像 AI 2027 但持续对账）。这让项目不是一次性的观点文章，而是越跑越可信。

**实现上建议的形态**（不重复造轮子）：

- 数据：`data/*.csv`（节点、产能事件、价格信号、岗位信号、预测账本），全部带 `source_url` 和 `as_of`；Epoch 和 CGI 指数用脚本定期拉取，PDF 报告人工或用模型摘录后人工核对。
- 方法：借用 Serenity / 紫苏叶的“窄节点”筛选问题，但改成面向职业的版本（这个环节缺的是钱、设备还是人？缺人的话缺什么人？）。
- 输出：GitHub Pages 静态看板 + 每月一份 Markdown 简报；可选做成 Claude Skill / MCP，让人直接问“我做缺陷检测，2027 年去哪”。
- 更新：GitHub Actions 每周拉数据、每月让模型起草简报、人工审核后合并。

**可以直接复用、需要注明来源的**：Epoch 全部数据（CC-BY）、Indeed ai-tracker（CC-BY）、CGI GPU 指数（API 免费，数据 CC BY-NC，只能非商业用）、IEA 公开数字。SemiAnalysis、TrendForce 的付费内容只能引用公开新闻里的数字。

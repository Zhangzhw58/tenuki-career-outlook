# AI 算力供需：截至 2026-12-03 的数据与判断

> 说明：数字多来自新闻/券商/机构转述，不是公司官方披露的会标「（转述）」；口径不一致的并列给出。日期为报道日期。
> 「判断」小节是基于这些数据的推断，不是来源原话。

## 1. 先进封装（CoWoS）——GPU 产量的第一道闸

| 指标 | 数字 | 来源 / 日期 |
|---|---|---|
| 台积电 CoWoS 月产能 2026 | 12–14 万片/月（台媒）；高盛口径全年 127.5 万片≈10.6 万/月 | TrendForce 2026-06-15（转述） |
| 加上 OSAT（日月光、Amkor 等） | 另 5–6 万片/月，行业合计近 20 万片/月 | 同上 |
| 2026 年底 | ≈13 万片/月 | TrendForce 2026-09-14（转述 Commercial Times） |
| 2027 | 目标 20 万/月；高盛 22.75 万/月（全年 273 万片，+114%） | TrendForce 2026-06-15、2026-09-14 |
| 2028 年底 | ≈26 万片/月（较 2026 年底翻倍）；高盛 29 万/月 | TrendForce 2026-09-14 |
| 供需缺口 | 2026 年中约 20%，预计 2026 年底收窄到约 10%，2027 进一步改善；TrendForce 预期 2.5D 封装短缺 2027 年开始缓解 | TrendForce 2026-06-15 |
| 价格 | 2026-10 传台积电 CoWoS 再涨价 10–20% | TrendForce 2026-10-27 |
| 新产能地点 | AP7（嘉义）、亚利桑那 | TrendForce 2026-09-14 |
| 下一代 | CoPoS（面板级）2027 年中试产，Feynman 2028–29 量产首发 | TrendForce 2026-06-15 |
| 竞争产能 | Intel EMIB-T：2027 年 1.5–2 万、2028 年 4–4.5 万（CoWoS 等效片/月，分析师估计） | TrendForce 2026-09-14 |
| 台积电 2026 资本开支 | 600–640 亿美元，70–80% 用于先进制程 | 同上 |

- https://www.trendforce.com/news/2026/06/15/news-tsmc-cowos-supply-demand-gap-reportedly-seen-narrowing-from-20-to-10-by-end-2026-as-capacity-expands
- https://www.trendforce.com/news/2026-09-14/news-tsmc-reportedly-targets-22-2nm-16-3nm-capacity-boost-by-mid-2027-cowos-to-double-by-2028/
- https://trendforce.com/news/2026/10/27/news-tsmc-reportedly-eyes-20-cowos-price-hike-skips-equipment-price-renegotiations-amid-ai-demand-surge

## 2. HBM / DRAM——2027 年最紧的一环

- SK 海力士：2026 年 DRAM、NAND、HBM 已售罄（公司高管原话）；CEO 称 2027 年将是「史上最严重的存储短缺」；SK 集团会长崔泰源预计短缺持续到 2030 年。（Notebookcheck、igor'sLAB，2026）
- DigiTimes（转述）：三星、SK 海力士、美光已基本谈完 2027 年几乎全部 DRAM+HBM 产能。（TweakTown、PCGamesN，2026-08）
- 分析师普遍认为大规模新存储产能 2028 年以后才释放；也有人提醒多家同时建厂、2028 后需求走弱就会反转成过剩。（igor'sLAB）
- 英伟达 FY27Q3 供应承诺从 2790 亿美元升到 3900 亿美元，主要用来锁多年的存储。（Futurum，2026-11）
- 国内：长鑫存储 HBM3E 计划 2026 年内有限量产，路透称良率约 20–30%（SK 海力士约 70%）；寒武纪、平头哥在测试长鑫 HBM，最快 2027 年导入。4 月外媒「12 层 HBM 大规模量产」说法与此不一致，以官方为准。长鑫 DRAM 全球份额升到 9.5%。
- 链接：https://www.tweaktown.com/news/113004/ ；https://www.igorslab.de/en/sk-hynix-warns-of-the-industrys-worst-memory-shortage-in-2027/ ；https://www.tomshardware.com/tech-industry/artificial-intelligence/samsung-and-sk-hynix-warn-ai-driven-memory-shortages-could-last-until-2027-and-beyond-as-hbm-demand-explodes-customers-already-reserving-supply-years-ahead-while-the-wider-dram-market-begins-to-tighten ；https://www.rootdata.com/news/830731 ；https://finance.technews.tw/2026/04/09/chinas-cxmt-begins-mass-production-of-12-layer-stacked-hbms/

## 3. 英伟达 / AMD 出货与指引

**英伟达 FY2027 Q3（截至 2026-10-25，2026-11-17 发布）**
- 营收 1158 亿美元（+103%），数据中心 1076 亿美元（+110%）；Q4 指引 1300 亿 ±3%，毛利率 71–72%。
- Vera Rubin 首季出货约 200 亿美元，最快的产品爬坡。
- 指引不含中国数据中心收入；Q3 对华 Hopper 出货 24 亿美元，已停止发运获许可的 Hopper。
- 来源：https://www.guru3d.com/story/nvidia-q3-fy2027-usd-1158-billion-revenue-data-center-usd-1076-billion-usd-130-billion-q4/ ；https://futurumgroup.com/?p=98250 ；https://www.fierce-network.com/newswire/nvidia-revenue-more-doubles-vera-rubin-ramps

**AMD 2026 Q3（2026-11-03 发布）**
- 营收 134 亿美元（+45%），数据中心约 85 亿美元（+97%）；Q4 指引约 170 亿美元，数据中心环比约 +50%。
- Q3 开始 MI455X 量产出货，Helios 整机柜 Q4 由 HPE、Dell 出货；存货环比 +35%（有人视为现金流隐患）。
- 来源：https://www.constellationr.com/insights/news/amd-q3-shines-data-center-revenue-nearly-doubles ；https://247wallst.com/cards/amd-q3-2026-earnings-amd-01m6hmj4zqap5g5ben7dy2zv78

## 4. 国内：芯片、制造、封装

**国产 AI 芯片 2026 前三季度营收（财报 / 预告，2026-10 下旬）**

| 公司 | 前三季度营收 | 同比 | 备注 |
|---|---|---|---|
| 海光信息 | 149.55 亿元 | +57.6% | Q3 58.56 亿 |
| 寒武纪 | 95.26 亿元 | +106.8% | 归母净利 37.15 亿，反超海光 |
| 摩尔线程 | 32.89 亿元 | +319% | Q3 15.52 亿，扣非转正；S5000 放量 |
| 沐曦 | 25.4–31.1 亿元（预告） | +106–151% | |

来源：https://finance.eastmoney.com/a/202610283910684441.html ；https://www.caiwennews.com/article/1673165.shtml ；https://wap.eastmoney.com/a/202610233906597312.html

**华为昇腾**
- 2026 全联接大会：徐直军称昇腾国内份额已超英伟达，国内需求都满足不了，所以不全面拓展海外。950PR（推理）可供量不大；950DT 训练超节点大规模供应在 2026 年底或 2027 年初。（腾讯新闻 2026-10-03）
- 早先预测：2026 年目标最多约 160 万颗 die（2025 年约 100 万）；950 疑用中芯 N+3。（DigiTimes 2025-09、TechNews，均为预测/推断）
- 来源：https://news.qq.com/rain/a/20261003A09FST00 ；https://technews.tw/?p=1483821 ；https://epoch.ai/publications/huaweis-roadmap-to-2031

**中芯国际 2026 Q3（2026-11-12）**
- 营收 219.83 亿元（+28.1%），归母净利 28.47 亿（+87.6%）；产能利用率 97.3%；月产能 111.68 万片（8 英寸当量）。
- Q4 指引营收环比 +4–6%，毛利率回落到 26–28%；摩根大通预计 2026/27 折旧 +30%/+20%，快于营收。
- 财报没有公开 7nm/5nm 的产能细节。
- 来源：https://stock.10jqka.com.cn/20261113/c681813350.shtml ；https://tech.ifeng.com/c/8xzpuqkfXBD

**国内先进封装扩产**
- 2026 上半年国内封测扩产投资近 400 亿元（另一口径：四家龙头超 270 亿）。长电 2026 固定资产预算约 100 亿，投 2.5D/3D；盛合晶微 2026-04 科创板上市，临港 3DIC 一期约 100 亿 2026-06 开工，江阴+上海合计规划 198 亿；通富定增 42.2 亿。（21 世纪经济报道 2026-07-13、凤凰网）
- 国产设备/材料验证周期长，封测厂对国产设备可靠性仍有顾虑。
- 来源：https://finance.eastmoney.com/a/202607133803982388.html ；https://finance.ifeng.com/c/8uvQewUL69i

**国内需求侧**
- Rhodium：中国 AI 资本开支 2026 年约翻倍至 9320 亿元（约 1390 亿美元），2027 年超 1.2 万亿元；阿里、腾讯、百度 2026 上半年合计自由现金流 −160 亿元（2025 年 +1700 亿）；约束是融资和芯片两头。（2026-09-10）
- 腾讯国产芯片采购占比可能超 65%（训练燧原、推理寒武纪）；字节 2026 资本开支上调（至少 +25%，另说 2000 亿元），国产芯片份额上升。
- H200 对华：美方 2026-01 起逐案审批，约 10 家获批；中方逐单放行，发货时断时续；英伟达 FY27Q3 称已停止发运。Blackwell 仍禁。
- 来源：https://rhg.com/research/examining-chinas-ai-financing/ ；https://thenextweb.com/news/china-ai-financing-139bn-capex-rhodium-deepseek ；https://www.scmp.com/tech/article/3352906/ ；https://thenextweb.com/news/nvidia-h200-china-licences-huang-beijing-trip

## 5. 数据中心电力与资本开支

- 美国四大云厂 2026 资本开支合计约 7000–7250 亿美元（Yahoo Finance 2026-10/11）；Moody's 预计 2027 年接近 1 万亿美元（DCD）。S&P 对 2027 的估计：Alphabet 3570 亿、Amazon 3191 亿、Microsoft 1890 亿、Meta 1640 亿美元（第三方估计，非公司指引）。
- 电力是美国最硬的约束：大型变压器交期约 128 周、升压变压器约 144 周（WoodMac，2025Q2）；燃气轮机交期 2–4 年，订单排到 2028–2030；PJM 大负荷并网排队部分超 8 年；有分析称约一半规划中的美国数据中心延期或取消；2026 年美国约 12 GW 数据中心投运（Sightline/Bloomberg）。
- 来源：https://finance.yahoo.com/markets/article/magnificent-7-earnings-rush-reveals-ai-spending-surge-with-hyperscaler-capex-set-to-reach-725-billion-in-2026-224901707.html ；https://datacenterdynamics.com/en/news/moodys-hyperscaler-capex-forecasts-marked-up-by-85bn-to-close-in-on-1trn-by-2027/ ；https://www.tomshardware.com/tech-industry/artificial-intelligence/half-of-planned-us-data-center-builds-have-been-delayed-or-canceled-growth-limited-by-shortages-of-power-infrastructure-and-parts-from-china-the-ai-build-out-flips-the-breakers ；https://fortune.com/2026/09/03/ai-data-centers-demand-electric-grid/ ；https://www.foley.com/insights/publications/2026/02/the-great-power-up-navigating-americas-surging-demand-for-electricity/

## 6. 过剩 / 泡沫信号

- GPU 租金：H100 2025 年跌了 60% 以上（新云厂商扩张）；2025-10 低点约 1.70 美元/卡时，2026-03 一年期合约约 2.35（SemiAnalysis）；2026 年 5 月冲高后回落，9 月又涨，10-01 Ornn 指数 2.92 美元，Silicon Data 10 月中位数约 3.70。**目前租金不是过剩的样子**。
- 财务端：S&P 预计大云厂 2026–2027 年自由经营现金流为负，2028–29 才拐头；摩根士丹利估计到 2028 年约 3 万亿美元 AI 基础设施投入，自有现金流只够一半；Burry 认为 2026–28 年折旧被少计约 1760 亿美元；Blackwell 被 Rubin 替代后使用寿命可能不到 3 年；英伟达–OpenAI 循环融资；有投资人预警 2027–28 年投机性数据中心项目会出现融资危机。
- 国内：阿里腾讯百度现金流转负；中芯折旧增速快于营收；国产 AI 芯片公司存货偏高（寒武纪存货超百亿元的报道）；AMD 存货环比 +35%。
- 来源：https://newsletter.semianalysis.com/p/the-great-gpu-shortage-rental-capacity ；https://cryptobriefing.com/h100-rental-prices-slide-ornn-ai/ ；https://fortune.com/2025/12/30/ai-data-center-bust-financial-crisis-alex-davis-nvidia-groq/ ；https://fortune.com/2025/11/13/the-big-short-investor-closing-scion-ai-bubble-depreciation-explained ；https://techblog.comsoc.org/category/ai-investments/ ；https://stock.10jqka.com.cn/20261023/c681044124.shtml

## 7. 量检测设备市场（和缺陷检测方向直接相关）

- Yole：2025 年全球量检测设备超 180 亿美元，约占晶圆厂设备的 14%，2031 年约 250 亿美元；另一口径 2025 年 171.75 亿 → 2026 年 212.43 亿美元。
- KLA：2026 年先进封装设备约 120 亿美元（核心 WFE 约 1200 亿出头）；先进封装业务增速 70–80%（KLA 和 Onto 的数字来源有混淆）。
- 驱动力：HBM 堆叠后任何一层坏了整颗报废，必须 KGD（已知良品裸片）全检；混合键合要求更小缺陷的检出灵敏度；检测步骤数随堆叠层数上升。（TrendForce 研报）
- 国内：半导体设备整体国产化率约 29%，零部件仅 7.1%（观点网 2026-11-20）；膜厚、CD 量测国产化最快，套刻最难。中科飞测 2026 前三季度营收 16.14 亿元（+34.3%），合同负债 14.30 亿（+151.7%），订单充足但还没盈利。
- 来源：https://www.yolegroup.com/press-release/15-in-2025-metrology-inspection-accelerate-semiconductor-innovation/ ；https://www.nasdaq.com/articles/kla-gains-advanced-packaging-can-it-outpace-amat ；https://www.trendforce.com/research/download/RP261013WG3 ；https://www.guandian.cn/article/20261120/630694.html ；https://data.eastmoney.com/report/info/AP202611031831355756.html

---

## 判断（推断，非来源原话）

**时间线：缺口从哪里移到哪里**

| 时间 | 最紧的环节 | 依据 |
|---|---|---|
| 2025–2026H1 | CoWoS | 缺口约 20% |
| 2026H2–2027 | HBM/DRAM、电力/变压器 | CoWoS 缺口收窄到约 10%，2027 年开始缓解；存储 2027 年售罄；变压器交期 2–3 年 |
| 2028+ | 可能转向过剩：CoWoS 翻倍到 26 万/月、存储新厂投产、云厂现金流压力在 2027–28 到顶 | 是否过剩取决于 AI 收入能否跟上 |

**国外 vs 国内**
- 国外：2027 年前仍然缺（存储和电力），过剩风险集中在 2028 年以后，表现是租金跌、折旧变短、投机性数据中心融资断。
- 国内：明确缺供给，瓶颈在先进制程（中芯 N+2/N+3 产能）、国产 HBM（良率 20–30%）和先进封装良率；华为自己说需求满足不了。2027 年 950DT 大规模供应、长鑫 HBM 导入、盛合/长电扩产集中释放，**2027–2028 是国内产能集中爬坡期**，良率和检测是爬坡的关键。

**对缺陷检测方向**
- 封装和 HBM 越复杂，检测步骤越多、每颗片子的价值越高，检测是「产能 × 良率」里的良率那一项；国内量检测设备国产化率低、订单在涨。这是 2–3 年内确定性较高的需求。
- 基础模型会吃掉「为每条产线调一个分类器」的通用视觉活，但半导体检测的瓶颈在光学成像、亚像素精度、缺陷样本极少、物理先验（上海精测「物理融合 AI」岗就是这样写的），通用模型短期替代不了，反而是这类岗位的工具。

**最值得盯的未来 2–3 年缺口**
1. HBM/先进封装良率与检测（KGD、混合键合、TSV）——国内尤甚。
2. 国产量检测设备的算法与软件（光学+AI，国产化率低）。
3. 数据中心电力设备（变压器、燃机、电源）——偏电气，离缺陷检测较远，但缺口最硬。
4. 国产芯片的推理软件栈与适配（昇腾/寒武纪生态）。

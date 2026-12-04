# 脱先

<sub>Leave the local fight. Take the bigger point.</sub>

**中文** | [English](README_EN.md)

> 面向**就业、职业发展和行业前景**：未来 2–3 年，AI 算力链和具身智能链上**哪里缺人、什么时候缺、雇主稳不稳、会不会被基础模型吃掉**。

[![每周更新](https://github.com/Zhangzhw58/tenuki-career-outlook/actions/workflows/weekly-update.yml/badge.svg)](https://github.com/Zhangzhw58/tenuki-career-outlook/actions/workflows/weekly-update.yml)
代码 MIT · 数据 CC BY 4.0 · [在线看板](https://zhangzhw58.github.io/tenuki-career-outlook/) · [最新月报](reports/2026-12.md) · [用自己的简历算路径](#用自己的简历算路径)

> **为什么叫“脱先”**：围棋里，“脱先”是对手在局部落子后暂且不应，抢先落到别处更大的地方。前提是看清全局，判断局部可以先放一放。选方向也一样：不必在眼前一个岗位、一个热词上纠缠，先看清整条产业链哪里更大、哪里会缺人。

> ⚠️ **本项目不构成投资建议。** 它回答的是“去哪个方向、哪家雇主工作更稳”，不评价任何公司的股价，也不提供买卖建议。

## 为什么做这个

市面上“AI 芯片供需”的分析大多面向选股。对一个要选方向、选雇主的人来说，真正要回答的是另外几件事：

1. **缺口时间线**：每个环节在哪个半年缺、哪个半年可能过剩（产能、扩产、投产、集中释放）；
2. **缺口 → 岗位**：缺口对应缺什么岗位、什么技能，薪资大致多少；
3. **风口阶段**：这个方向处在技术触发、资本高峰、招聘高峰、缩招还是洗牌，以往风口资本高峰之后多久开始缩招；
4. **基础模型变强的影响**：按基模能力进展慢 / 中 / 快三种情景，每类岗位的替代风险怎么变；哪些岗位会被替代，哪些反而因为模型变强而更需要；
5. **雇主经营风险**：上市雇主用财报算 Z''、现金跑道、经营现金流和在手订单；未上市公司看融资间隔、欠薪、社保、破产记录。

并且**中国视角优先**。

## 现在的结论（2026 年 12 月）

![岗位评分卡](docs/charts/jobs_scorecard.png)

- **缺口在往后移，也在往“人”身上移。** 2027 年前全球仍缺卡，瓶颈从先进封装转到存储和电力；国内的制造产能、HBM、量检测缺口持续更久；具身智能硬件 2027 年起可能过剩，缺的是真机数据和现场交付。
- **AI 芯片 / 半导体处在招聘高峰，缩招领先信号还没出现；具身智能资本高峰已在 2026 年上半年过去**，融资环比下滑、订单跟不上融资两个信号已经出现。按以往风口规律，2027 年可能出现缩招。
- **基模越强，越需要的是可靠性、安全闸门、数据质量和领域工艺；最先被替代的是通用视觉调试、低门槛应用开发和人工数据采集。**
- **雇主要分开看**：设备厂订单大增但不少还在烧钱（如精测电子现金跑道约 7 个月），封测厂 Z'' 在灰色区间但现金流为正，未上市具身公司欠薪、破产个案在增多。

![风口周期对照](docs/charts/hype_timeline.png)

详见 [2026 年 12 月月报](reports/2026-12.md) 和 [在线看板](https://zhangzhw58.github.io/tenuki-career-outlook/)。

## 用自己的简历算路径

```bash
pip install -r requirements.txt
python tools/career_path.py resumes/我的简历.pdf --out out/report.md
python tools/career_path.py resumes/我的简历.pdf --scenario fast   # 看基模“快”情景
```

- 输出：识别到的技能、到每类岗位的**技能距离**、2–3 条路径（**现在 → 1 年 → 2–3 年**，每步要补什么）、每条路径的**数据依据**和**风险条件**（含基模慢 / 中 / 快情景）。各项分列，不给总分。
- **隐私**：只在本机运行，不联网、不上传。`resumes/` 和 `out/` 已写进 `.gitignore`。
- 在 Claude Code 里打开本仓库，说“分析我的简历”即可使用 [`career-path` Skill](.claude/skills/career-path/SKILL.md)，它会调用同一个工具并结合全部数据解读。
- 示例：[虚构简历](examples/resume_example.md) → [分析报告](examples/resume_example_report.md)。

## 仓库结构

```
data/
  nodes.yaml / gap_timeline.csv   产业链节点；各节点 2025H2–2028H2 缺口等级与依据
  capacity_events.csv             产能、扩产、投产事件
  jobs.csv                        岗位评分卡：缺口、替代风险（现在 + 2028 慢/中/快）、模型变强后、雇主风险、薪资、数据质量
  fm_scenarios.yaml               基模能力情景定义
  capability_milestones.csv       能力里程碑（METR 任务时长、SWE-bench、OSWorld、机器人基准）
  hype_stage.csv                  各方向所处风口阶段
  hype_history.csv                以往风口（CV、L4、基模、区块链、O2O、Agent）的时间节点
  leading_signals.csv             缩招领先信号及当前状态
  industry_climate.csv            行业景气（SEMI 设备出货、产能利用率、合同负债、融资）
  employer_financials.csv         上市雇主经营风险（AKShare 自动更新）
  employer_unlisted.csv           未上市雇主风险信号
  employer_events.csv             雇主事件及其对就业的含义
  hiring_metrics.csv              招聘平台数字（口径分开标注）
  policy_events.csv / price_signals.csv / practitioner_notes.csv / predictions.csv
  skills.yaml / paths.yaml        简历工具用的技能词典和路径模板
  external/                       自动拉取的外部数据（Epoch AI、GPU 租价指数）
research/    调研原文（每条带来源和日期）     reports/   月报
scripts/     检查、拉取、出图、生成看板       tools/     简历分析工具
docs/        GitHub Pages 看板               examples/  虚构示例
```

**每条数据都带来源和日期，并标注数据质量**：A 官方 / 结构化可自动抓取，B 有固定网页或 PDF，C 人工摘录或推断为主。招聘平台的数字口径不同（猎聘紧缺指数越大越缺，脉脉供需比越小越缺），在 `hiring_metrics.csv` 里分开标注，不混比。

## 本地运行

```bash
pip install -r requirements.txt
python scripts/validate.py                    # 检查数据表
python scripts/fetch_epoch.py                 # Epoch AI 芯片出货
python scripts/fetch_gpu_index.py             # GPU 租价指数
pip install akshare && python scripts/fetch_employer_financials.py   # 上市雇主财报
python scripts/build_charts.py && python scripts/build_site.py
```

GitHub Actions 每周一自动拉取外部数据、重画图表、更新看板。

## 预测账本

每个判断都写成“到某日期、某指标会到某范围”，附写下时的主观概率，到期改成 `hit` / `miss`。见 [data/predictions.csv](data/predictions.csv)。

## 参与贡献

- **补数据**：在对应 CSV 里加一行，来源链接和日期必填；跑 `python scripts/validate.py` 再提 PR。
- **改判断**：改评分时在同一行写清理由和来源。
- **补技能别名、路径模板**：`data/skills.yaml`、`data/paths.yaml`。
- **一线信息**：在 `practitioner_notes.csv` 补公开可查的从业者说法，注明是个例、挂牌价还是报告。

## 数据来源与类似项目

- [Epoch AI 数据](https://epoch.ai/data)（CC BY 4.0）；[Computable GPU Index](https://github.com/getcomputable/gpu-index)（数据 CC BY-NC 4.0）；[AKShare](https://github.com/akfamily/akshare)（东方财富财报接口）；[METR](https://metr.org/time-horizons/) 任务时长。
- 面向选股的“卡脖子环节”Claude Skill（Serenity、紫苏叶）；Indeed Hiring Lab [ai-tracker](https://github.com/hiring-lab/ai-tracker)。完整对比见 [research/similar_projects.md](research/similar_projects.md)。

## 声明

**不构成投资建议，也不构成职业建议。** 数据多来自公开报道和平台统计，口径不一，引用前请核对原始来源。评分是基于公开资料的判断，欢迎提 issue 质疑。

## 许可

代码 [MIT](LICENSE)；本项目整理的数据与报告 [CC BY 4.0](LICENSE-DATA.md)；`data/external/` 以[各自来源的许可](data/external/README.md)为准。

# 缺口雷达 · AI Gap Radar

**中文** | [English](README_EN.md)

> 未来 2–3 年，AI 算力链和具身智能链上**哪里缺、什么时候缺、缺什么人、会不会被基础模型吃掉**。

[![每周更新](https://github.com/Zhangzhw58/ai-gap-radar/actions/workflows/weekly-update.yml/badge.svg)](https://github.com/Zhangzhw58/ai-gap-radar/actions/workflows/weekly-update.yml)
代码 MIT · 数据 CC BY 4.0 · [在线看板](https://zhangzhw58.github.io/ai-gap-radar/) · [最新月报](reports/2026-12.md)

市面上有很多“AI 芯片供需”的分析，但大多面向选股，数据靠手填，没有时间线，也不管人。这个项目站在**个人做职业选择**的角度，把三件事接起来：

1. **产能时间线**：每个环节的现有产能、扩产、开工、量产爬坡、集中释放分别在哪个季度；
2. **缺口 → 岗位**：哪个环节在哪个时间窗口缺，对应缺什么岗位和技能；
3. **被基础模型吞噬的风险**：这些岗位里有多少活是“通用模型 + 少量数据”就能做的。

并且**中国视角优先**：昇腾、寒武纪、海光、摩尔线程、沐曦，中芯、长鑫、长电、通富、盛合单独成表。

## 现在的结论（2026 年 12 月）

![缺口时间线](docs/charts/gap_timeline.png)

- **缺口在往后移。** 先进封装（CoWoS）缺口 2026 年底收窄到约 10%，2027 年开始缓解；存储是 2027 年最紧的一环，但价格拐点也最早出现（NAND 2027Q1、DRAM 2027 下半年走平）；美国最硬的约束是电力。
- **国内缺口持续更久。** 政策把需求锁定在国产芯片上，供给受先进制程、HBM 良率和先进封装限制；2027–2028 年是国内产能集中爬坡期，**良率和量检测**是关键。
- **具身智能的硬件 2027 年起可能过剩，缺的是真机数据和现场交付能力。**
- **过剩风险主要在 2028 年以后**，信号目前在财务端（云厂现金流、折旧），不在价格端（GPU 租价还在涨）。

![岗位方向](docs/charts/jobs_matrix.png)

详见 [2026 年 12 月月报](reports/2026-12.md)。

## 仓库结构

```
data/
  nodes.yaml               产业链节点（算力链 / 具身链，国内单列）
  gap_timeline.csv         各节点 2025H2–2028H2 的缺口等级（-2 过剩 … +2 短缺）与依据
  capacity_events.csv      产能、扩产、投产事件（带状态：已确认 / 报道 / 预测 / 未证实）
  jobs.csv                 岗位方向：缺口分、被替代风险分、薪资区间、证据等级
  policy_events.csv        政策时间线（中美）
  market_events.csv        融资、IPO、财报、治理事件
  price_signals.csv        价格信号（GPU 租价、存储合约价、零部件价格）
  practitioner_notes.csv   从业者说法（标注个例 / 挂牌 / 报告 / 评论）
  predictions.csv          预测账本：可对账的判断，到期打分
  external/                自动拉取的外部数据（Epoch AI、GPU 租价指数）
research/                  调研原文（每条带来源和日期）
reports/                   月报
scripts/                   数据检查、拉取、出图、生成看板
docs/                      GitHub Pages 看板
```

**每条数据都带来源链接和日期**，并标明来源类型（官方 / 媒体 / 券商机构）。缺口等级和岗位评分是**判断**，依据写在同一行，欢迎来改。

## 本地运行

```bash
pip install -r requirements.txt
python scripts/validate.py         # 检查数据表
python scripts/fetch_epoch.py      # 拉取 Epoch AI 数据
python scripts/fetch_gpu_index.py  # 拉取 GPU 租价指数
python scripts/build_charts.py     # 出图到 docs/charts/
python scripts/build_site.py       # 生成 docs/index.html
```

GitHub Actions 每周一自动拉取外部数据、重画图表、更新看板。

## 预测账本

每个判断都写成“到某日期、某指标会到某范围”，并给出写下时的主观概率，到期后把 `status` 改成 `hit` / `miss`。时间一长，账本本身就能说明这套判断靠不靠谱。当前 12 条，见 [data/predictions.csv](data/predictions.csv)。

## 参与贡献

- **补数据**：在对应 CSV 里加一行，`source_url` 和日期必填；跑一遍 `python scripts/validate.py` 再提 PR。
- **改判断**：修改 `gap_timeline.csv` 或 `jobs.csv` 的评分时，请在 `basis` / `rationale` 里写清理由和来源。
- **一线信息**：在 `practitioner_notes.csv` 里补充公开可查的从业者说法，注明是个例、挂牌价还是报告。
- 欢迎补充新的产业链（如光模块、液冷、电力设备）。

## 类似项目与数据来源

- [Epoch AI 数据](https://epoch.ai/data)：AI 芯片出货、CoWoS/HBM 消耗、前沿数据中心（CC BY 4.0，本项目直接使用）。
- [Computable GPU Index](https://github.com/getcomputable/gpu-index)：开放的 GPU 租价指数（数据 CC BY-NC 4.0）。
- Serenity 系列、紫苏叶等“卡脖子环节”Claude Skill：面向选股的方法论。
- Indeed Hiring Lab [ai-tracker](https://github.com/hiring-lab/ai-tracker)：各国 AI 岗位占比。

更完整的对比见 [research/similar_projects.md](research/similar_projects.md)。

## 声明

数据多来自公开报道和机构转述，口径不一，引用前请核对原始来源。本项目不构成投资或职业建议。

## 许可

代码采用 [MIT](LICENSE)；本项目整理的数据与报告采用 [CC BY 4.0](LICENSE-DATA.md)；`data/external/` 中的外部数据以[各自来源的许可](data/external/README.md)为准（Epoch AI 为 CC BY 4.0，GPU 租价指数为 CC BY-NC 4.0）。

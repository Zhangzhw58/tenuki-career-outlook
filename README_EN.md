# AI Gap Radar · 缺口雷达

[中文](README.md) | **English**

> Where will the AI compute and embodied-AI supply chains be short over the next 2–3 years — **when, of what, of whom, and will foundation models eat those jobs?**

[![Weekly update](https://github.com/Zhangzhw58/ai-gap-radar/actions/workflows/weekly-update.yml/badge.svg)](https://github.com/Zhangzhw58/ai-gap-radar/actions/workflows/weekly-update.yml)
Code MIT · Data CC BY 4.0 · [Dashboard](https://zhangzhw58.github.io/ai-gap-radar/) · [Latest report (Chinese)](reports/2026-12.md)

Most "AI chip supply/demand" trackers are built for stock picking: hand-entered data, no timeline, and nothing about people. This project takes the angle of **an individual choosing a career** and links three things:

1. **Capacity timelines** — for each supply-chain node, when capacity is announced, broken ground, ramped and released, by quarter;
2. **Gaps → jobs** — which node is short in which window, and which roles and skills that implies;
3. **Foundation-model risk** — how much of each role can be done by a general model plus a little data.

It is **China-first**: Huawei Ascend, Cambricon, Hygon, Moore Threads, MetaX, SMIC, CXMT, JCET, TFME and SJSemi are tracked separately.

## Current view (December 2026)

![Gap timeline](docs/charts/gap_timeline.png)

- **The bottleneck is moving later.** TSMC's CoWoS gap narrows to ~10% by end-2026 and eases in 2027; memory is the tightest link in 2027 but also turns first (NAND prices fall from 2027Q1, DRAM flattens in 2H27); power is the hardest constraint in the US.
- **China's gap lasts longer.** Policy locks demand onto domestic chips while supply is limited by leading-edge logic, HBM yield and advanced packaging. 2027–28 is China's ramp window, where **yield and metrology/inspection** matter most.
- **Embodied-AI hardware may be oversupplied from 2027; what's scarce is real-robot data and field deployment.**
- **Overcapacity risk is mostly after 2028.** Today's warning signs are financial (hyperscaler cash flow, depreciation), not prices (GPU rental prices are still rising).

![Jobs matrix](docs/charts/jobs_matrix.png)

Charts and the monthly report are in Chinese; data columns include English names (`name_en`, `statement_en`).

## Layout

```
data/
  nodes.yaml               supply-chain nodes (compute / embodied; China listed separately)
  gap_timeline.csv         gap level per node, 2025H2–2028H2 (-2 surplus … +2 shortage), with rationale
  capacity_events.csv      capacity / expansion / ramp events (confirmed / reported / forecast / unverified)
  jobs.csv                 role families: gap score, FM-replacement risk, salary range, evidence grade
  policy_events.csv        US–China policy timeline
  market_events.csv        funding, IPOs, earnings, governance events
  price_signals.csv        price signals (GPU rental, memory contract prices, component prices)
  practitioner_notes.csv   practitioner voices (anecdote / listing / report / commentary)
  predictions.csv          falsifiable forecasts, scored when due
  external/                auto-fetched data (Epoch AI, GPU rental index)
research/                  source notes (every item dated and linked)
reports/                   monthly reports
scripts/                   validation, fetching, charts, dashboard
docs/                      GitHub Pages dashboard
```

Every row carries a source URL, a date and a source type (official / media / broker-analyst). Gap levels and job scores are **judgements** with their rationale on the same row — PRs welcome.

## Run locally

```bash
pip install -r requirements.txt
python scripts/validate.py
python scripts/fetch_epoch.py
python scripts/fetch_gpu_index.py
python scripts/build_charts.py
python scripts/build_site.py
```

A GitHub Actions workflow refreshes external data, charts and the dashboard every Monday.

## Forecast ledger

Each judgement is written as "by date X, metric Y will be in range Z" with a subjective probability, and marked `hit` / `miss` when due. See [data/predictions.csv](data/predictions.csv).

## Contributing

Add a row to the relevant CSV (source URL and date required), run `python scripts/validate.py`, and open a PR. When changing a score, explain why in `basis` / `rationale`.

## Related work & sources

- [Epoch AI data](https://epoch.ai/data) — AI chip sales, CoWoS/HBM consumption, frontier data centers (CC BY 4.0; used directly).
- [Computable GPU Index](https://github.com/getcomputable/gpu-index) — open GPU rental price index (data CC BY-NC 4.0).
- "Chokepoint" Claude Skills (Serenity series, Perilla Leaf) — stock-picking methodology.
- Indeed Hiring Lab [ai-tracker](https://github.com/hiring-lab/ai-tracker) — AI share of job postings.

## Disclaimer

Most figures come from public reports and secondary sources with inconsistent definitions; check the original source before citing. Not investment or career advice.

## License

Code: [MIT](LICENSE). Curated data and reports: [CC BY 4.0](LICENSE-DATA.md). `data/external/` keeps [its sources' licenses](data/external/README.md) (Epoch AI: CC BY 4.0; GPU index: CC BY-NC 4.0).

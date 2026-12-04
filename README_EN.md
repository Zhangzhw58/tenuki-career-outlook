# Tenuki

<sub>Leave the local fight. Take the bigger point.</sub>

[中文](README.md) | **English**

> For **jobs, career development and industry outlook**: over the next 2–3 years, where in the AI compute and embodied-AI supply chains will **people be scarce, when, how stable are the employers, and will foundation models eat those jobs?**

[![Weekly update](https://github.com/Zhangzhw58/tenuki-career-outlook/actions/workflows/weekly-update.yml/badge.svg)](https://github.com/Zhangzhw58/tenuki-career-outlook/actions/workflows/weekly-update.yml)
Code MIT · Data CC BY 4.0 · [Dashboard](https://zhangzhw58.github.io/tenuki-career-outlook/) · [Latest report (Chinese)](reports/2026-12.md)

> **Why “Tenuki”**: in Go, *tenuki* (脱先) means leaving a local exchange unanswered to play first at a bigger point elsewhere — which only works if you read the whole board. Choosing a career is similar: step back from one job title or one buzzword and look at where the whole supply chain will be short of people.

> ⚠️ **Not investment advice.** This project helps people choose a direction and an employer. It does not assess share prices or recommend buying or selling anything.

## What it tracks

1. **Gap timeline** — which supply-chain node is short or oversupplied in which half-year (capacity, expansion, ramp, release);
2. **Gaps → jobs** — which roles and skills each gap implies, with salary ranges;
3. **Hype-cycle stage** — trigger, capital peak, hiring peak, hiring contraction or shake-out, compared with past waves (CV, L4 autonomy, foundation models, blockchain, O2O, agents);
4. **Stronger foundation models** — replacement risk per role over time under slow / medium / fast capability scenarios, tracked against milestones (METR time horizons, SWE-bench, OSWorld, robotics benchmarks); which roles get replaced and which become *more* needed (reliability, safety gating, data, domain process);
5. **Employer risk** — for listed employers, Altman Z'' (book-value version, price-independent), cash runway, operating-cash-flow margin and contract liabilities from quarterly filings via AKShare; for private firms, funding gaps, unpaid wages, social-insurance and bankruptcy records.

China-first throughout. Charts, reports and most notes are in Chinese; data columns include English names.

![Job scorecard](docs/charts/jobs_scorecard.png)

## Résumé → career paths (local only)

```bash
pip install -r requirements.txt
python tools/career_path.py resumes/my_cv.pdf --out out/report.md [--scenario slow|mid|fast]
```

Outputs detected skills, skill distance to each role family, 2–3 paths (now → 1 year → 2–3 years) with the data behind them and the conditions under which each path breaks (including the foundation-model scenarios). No total score. **Runs offline; nothing is uploaded**; `resumes/` and `out/` are git-ignored. A Claude Code Skill (`.claude/skills/career-path`) wraps the same tool. Demo: [fictional résumé](examples/resume_example.md) → [report](examples/resume_example_report.md).

## Layout & running

See the Chinese README for the full file list. Every row has a source URL, a date and a data-quality grade (A structured/official, B fixed web page or PDF, C manual or inferred). Hiring-platform metrics are labelled by platform definition and never mixed (Liepin's tightness index: higher = scarcer; Maimai's supply/demand ratio: lower = scarcer).

```bash
python scripts/validate.py
python scripts/fetch_epoch.py && python scripts/fetch_gpu_index.py
pip install akshare && python scripts/fetch_employer_financials.py
python scripts/build_charts.py && python scripts/build_site.py
```

A GitHub Actions workflow refreshes external data, charts and the dashboard every Monday.

## Disclaimer

Not investment or career advice. Figures come from public reports and platform statistics with inconsistent definitions; check the original sources. Scores are judgements — issues and PRs welcome.

## License

Code: [MIT](LICENSE). Curated data and reports: [CC BY 4.0](LICENSE-DATA.md). `data/external/` keeps [its sources' licenses](data/external/README.md) (Epoch AI: CC BY 4.0; GPU index: CC BY-NC 4.0).

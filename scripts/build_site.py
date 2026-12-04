"""生成 GitHub Pages 看板：docs/index.html。"""
import html
import re
from datetime import date
from pathlib import Path

import markdown

from common import ROOT, read_csv

DOCS = ROOT / "docs"
REPO = "https://github.com/Zhangzhw58/tenuki-career-outlook"
e = html.escape


def link(url, text="来源"):
    return f'<a href="{e(url)}" target="_blank" rel="noopener">{e(text)}</a>' if url else ""


def table(headers, rows):
    th = "".join(f"<th>{h}</th>" for h in headers)
    trs = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="tw"><table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>'


def latest_report():
    reps = sorted((ROOT / "reports").glob("20*.md"))
    if not reps:
        return "", ""
    p = reps[-1]
    text = p.read_text(encoding="utf-8")
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)\n?", "", text)  # 图已在看板上单独展示
    text = text.replace("](../data/", f"]({REPO}/blob/main/data/")
    return p.stem, markdown.markdown(text, extensions=["tables"])


def rows_of(name, cols, sort=None, rev=False):
    rs = read_csv(name)
    if sort:
        rs = sorted(rs, key=lambda r: r[sort], reverse=rev)
    out = []
    for r in rs:
        row = []
        for c in cols:
            if c == "source_url":
                row.append(link(r.get(c, "")))
            else:
                row.append(e(r.get(c, "")))
        out.append(row)
    return out


def section(id_, title, body, note=""):
    n = f'<p class="note">{note}</p>' if note else ""
    return f'<h2 id="{id_}">{title}</h2>{n}{body}'


def img(name, alt):
    return f'<div class="card"><img src="charts/{name}" alt="{e(alt)}"></div>' if (DOCS / "charts" / name).exists() else ""


def main():
    import yaml
    from common import DATA
    jobs = sorted(read_csv("jobs.csv"), key=lambda j: (j["chain"] != "compute", -float(j["gap_score"])))
    stage = {r["direction"]: r["stage"] for r in read_csv("hype_stage.csv")}
    job_rows = []
    for j in jobs:
        sal = (f'{j["salary_cn_wan_low"]}–{j["salary_cn_wan_high"]} 万' if j["salary_cn_wan_low"] else "未查到")
        job_rows.append([e(j["name_zh"]), j["gap_score"], j["fm_risk"],
                         f'{j["risk_2028_slow"]} / {j["risk_2028_mid"]} / {j["risk_2028_fast"]}',
                         e(j["fm_effect"]), e(stage.get(j["hype_direction"], "")), e(j["employer_risk"] or "—"),
                         sal, e(j["evidence"]),
                         e(j["rationale"]) + "；" + e(j["fm_mechanism"]) + " " + link(j["source_url"])])
    scen = yaml.safe_load(open(DATA / "fm_scenarios.yaml", encoding="utf-8"))["scenarios"]
    scen_rows = [[e(v["name_zh"]), e(v["assumption"]), e(v["signals"])] for v in scen.values()]
    preds = read_csv("predictions.csv")
    pred_rows = [[e(p["id"]), e(p["statement_zh"]), e(p["due"]), f'{float(p["probability"]):.0%}',
                  {"open": "未到期", "hit": "✔ 命中", "miss": "✘ 未中", "void": "作废"}[p["status"]]]
                 for p in preds]
    fin = DATA / "employer_financials.csv"
    fin_rows = rows_of("employer_financials.csv", ["name", "segment", "report_date", "z2_book", "z2_zone", "z_market",
                                                   "ocf_to_revenue", "runway_months", "contract_liab_yi",
                                                   "contract_liab_yoy"]) if fin.exists() else []
    rep_name, rep_html = latest_report()
    S = []
    S.append(section("timeline", "缺口时间线", img("gap_timeline.png", "缺口时间线热力图")))
    S.append(section("jobs", "岗位评分卡", img("jobs_scorecard.png", "岗位评分卡") + table(
        ["岗位方向", "缺口", "替代风险（现在）", "2028 风险 慢/中/快", "模型变强后", "风口阶段", "雇主风险", "薪资（年包）", "数据质量", "依据"], job_rows),
        "各项分列，不给总分。缺口、风险为 1–5 分的判断；数据质量 A 官方多源一致，B 有直接数据但口径不一，C 推断为主。"))
    S.append(section("fm", "基础模型变强的影响", table(["情景", "假设（到 2028 年底）", "判断依据的信号"], scen_rows)
        + "<h3>能力里程碑</h3>" + table(["基准", "测什么", "日期", "数值", "单位", "说明", "质量", "来源"],
            rows_of("capability_milestones.csv", ["benchmark", "what_it_measures", "date", "value", "unit", "note", "grade", "source_url"])),
        "替代风险随能力情景变化：被替代的是“通用模型 + 少量数据就能做”的活；可靠性、安全闸门、数据、领域工艺因模型变强而更需要。"))
    S.append(section("hype", "风口阶段", img("hype_timeline.png", "风口周期对照") + table(
        ["方向", "阶段", "资本高峰", "证据", "接下来盯", "质量", "来源"],
        rows_of("hype_stage.csv", ["direction", "stage", "capital_peak", "evidence", "watch_next", "grade", "source_url"]))
        + "<h3>缩招领先信号</h3>" + table(["信号", "说明", "算力链", "证据", "具身链", "证据"],
            rows_of("leading_signals.csv", ["signal", "lead_note", "compute_status", "compute_evidence", "embodied_status", "embodied_evidence"]))))
    S.append(section("climate", "行业景气与雇主经营风险",
        table(["指标", "范围", "时期", "数值", "单位", "变化", "可得性", "来源类型", "来源"],
              rows_of("industry_climate.csv", ["indicator", "scope", "period", "value", "unit", "change", "grade", "source_type", "source_url"]))
        + img("employer_risk.png", "上市雇主经营风险")
        + (table(["雇主", "环节", "报告期", "Z''（账面）", "区间", "Z（含市值，仅对照）", "经营现金流/营收", "现金跑道（月）", "合同负债（亿）", "合同负债同比"], fin_rows) if fin_rows else "")
        + "<h3>未上市雇主的风险信号</h3>" + table(["公司", "信号", "日期", "内容", "严重度", "质量", "来源"],
            rows_of("employer_unlisted.csv", ["company", "signal", "date", "detail", "severity", "grade", "source_url"]))
        + "<h3>雇主事件（对就业的含义）</h3>" + table(["日期", "雇主", "类型", "内容", "对就业的含义", "来源"],
            rows_of("employer_events.csv", ["date", "employer", "signal_type", "detail", "employment_reading", "source_url"], sort="date", rev=True)),
        "只回答“这家公司还能不能稳定发工资、继续招人”，不评价股价。Z''（新兴市场版 Altman，账面口径）<1.1 危险、>2.6 安全；含市值的 Z 对高估值公司会虚高，只作对照。"))
    S.append(section("hiring", "招聘平台数字（口径分开看）", table(
        ["平台", "指标", "定义", "怎么读", "范围", "时期", "数值", "质量", "说明", "来源"],
        rows_of("hiring_metrics.csv", ["platform", "metric", "definition", "reading", "scope", "period", "value", "grade", "quality_note", "source_url"])),
        "猎聘紧缺指数越大越缺，脉脉供需比越小越缺，方向相反，不能混比；挂牌薪资不是成交价。"))
    S.append(section("signals", "价格与出货", '<div class="grid">' + img("h100_rent.png", "H100 租价") + img("epoch_chip_sales.png", "AI 芯片季度出货") + "</div>"))
    S.append(section("report", f"最新月报 · {e(rep_name)}", f'<div class="card report">{rep_html}</div>'))
    S.append(section("predictions", "预测账本", table(["编号", "判断", "到期", "概率", "状态"], pred_rows),
                     "每条判断写明到期日和指标，到期回头核对。概率是写下时的主观估计。"))
    S.append(section("policy", "政策时间线", table(["日期", "地区", "方向", "事件", "来源类型", "来源"],
        rows_of("policy_events.csv", ["date", "region", "direction", "event", "source_type", "source_url"], sort="date", rev=True))))
    S.append(section("voices", "从业者说法", table(["日期", "主题", "类型", "内容", "来源"],
        rows_of("practitioner_notes.csv", ["date", "topic", "kind", "note", "source_url"])),
        "个例 = 一个人的经历；挂牌 = 招聘方区间，非成交价；报告 = 平台统计；评论 = 作者观点。"))
    S.append(section("resume", "用自己的简历算路径", f'<div class="card">在本机运行 <code>python tools/career_path.py 你的简历.pdf --out out/report.md</code>，或在 Claude Code 里用 <code>career-path</code> Skill。简历只在本机处理、不上传；<code>resumes/</code> 和 <code>out/</code> 已加入 .gitignore。示例见 <a href="{REPO}/blob/main/examples/resume_example_report.md">虚构简历的分析报告</a>。</div>'))
    nav = "".join(f'<a href="#{i}">{t}</a>' for i, t in [("timeline", "缺口时间线"), ("jobs", "岗位评分卡"), ("fm", "基模变强"),
        ("hype", "风口阶段"), ("climate", "景气与雇主风险"), ("hiring", "招聘数字"), ("signals", "价格与出货"),
        ("report", "月报"), ("predictions", "预测账本"), ("policy", "政策"), ("voices", "从业者"), ("resume", "简历工具")])
    page = f"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>脱先 · 就业与职业发展</title>
<style>
:root{{--bg:#faf9f9;--card:#fff;--ink:#1f2328;--ink2:#6b7280;--line:#e3e5e8;--accent:#3b915d}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.65 "PingFang SC","Microsoft YaHei","Noto Sans CJK SC",sans-serif}}
main{{max-width:1120px;margin:0 auto;padding:28px 18px 60px}}
h1{{font-size:28px;margin:0 0 4px}} h2{{font-size:20px;margin:36px 0 10px;padding-top:8px;border-top:1px solid var(--line)}}
h3{{font-size:16px;margin:22px 0 8px}}
.sub{{color:var(--ink2)}} a{{color:var(--accent)}}
nav{{display:flex;flex-wrap:wrap;gap:8px 16px;margin:14px 0 6px}} nav a{{text-decoration:none}}
.card{{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:14px;margin:12px 0}}
img{{max-width:100%;height:auto;display:block;margin:auto}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:12px}} @media(max-width:760px){{.grid{{grid-template-columns:1fr}}}}
.tw{{overflow-x:auto}} table{{border-collapse:collapse;width:100%;font-size:13.5px}}
th,td{{border-bottom:1px solid var(--line);padding:7px 8px;text-align:left;vertical-align:top}}
th{{color:var(--ink2);font-weight:600;white-space:nowrap}}
.report h1{{font-size:20px}} .report h2{{font-size:17px;border:0;margin-top:22px}}
.motto{{font-size:13px;color:var(--ink2);font-style:italic;margin:-2px 0 6px}} .note{{font-size:13px;color:var(--ink2)}} .warn{{background:#fff8e6;border:1px solid #f3dfa6;border-radius:8px;padding:8px 12px;font-size:13.5px}}
</style></head><body><main>
<h1>脱先</h1>
<div class="motto">Leave the local fight. Take the bigger point.</div>
<div class="sub">面向就业、职业发展和行业前景：未来 2–3 年 AI 算力链和具身智能链上哪里缺人、什么时候缺、雇主稳不稳、会不会被基础模型吃掉。构建于 {date.today():%Y-%m-%d} · <a href="{REPO}">GitHub</a> · <a href="{REPO}/blob/main/README_EN.md">English</a></div>
<p class="warn">本项目用于就业和职业决策参考，<b>不构成投资建议</b>，不评价任何公司的股价。数据多来自公开报道和平台统计，口径不一，请以原始来源为准。</p>
<nav>{nav}</nav>
{"".join(S)}
<p class="note" style="margin-top:40px">数据署名：AI 芯片出货来自 <a href="https://epoch.ai/data">Epoch AI</a>（CC BY 4.0）；GPU 租价指数来自 Computable GPU Index（CC BY-NC 4.0，仅限非商业使用）；上市公司财报经 AKShare 取自东方财富。其余数据整理自公开报道。本站内容不构成投资或职业建议。</p>
</main></body></html>"""
    (DOCS / "index.html").write_text(page, encoding="utf-8")
    (DOCS / ".nojekyll").write_text("", encoding="utf-8")
    print("已生成 docs/index.html")


if __name__ == "__main__":
    main()

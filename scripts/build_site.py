"""生成 GitHub Pages 看板：docs/index.html。"""
import html
import re
from datetime import date
from pathlib import Path

import markdown

from common import ROOT, read_csv

DOCS = ROOT / "docs"
REPO = "https://github.com/Zhangzhw58/ai-gap-radar"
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


def main():
    jobs = sorted(read_csv("jobs.csv"), key=lambda j: (-float(j["gap_score"]), float(j["fm_risk"])))
    job_rows = []
    for j in jobs:
        sal = (f'{j["salary_cn_wan_low"]}–{j["salary_cn_wan_high"]} 万' if j["salary_cn_wan_low"] else "—")
        job_rows.append([e(j["name_zh"]), "算力" if j["chain"] == "compute" else "具身",
                         j["gap_score"], j["fm_risk"], sal, e(j["evidence"]),
                         e(j["rationale"]) + " " + link(j["source_url"])])
    preds = read_csv("predictions.csv")
    pred_rows = [[e(p["id"]), e(p["statement_zh"]), e(p["due"]), f'{float(p["probability"]):.0%}',
                  {"open": "未到期", "hit": "✔ 命中", "miss": "✘ 未中", "void": "作废"}[p["status"]]]
                 for p in preds]
    pol = sorted(read_csv("policy_events.csv"), key=lambda r: r["date"], reverse=True)
    pol_rows = [[e(r["date"]), e(r["region"]), e(r["direction"]), e(r["event"]),
                 e(r["source_type"]) + " " + link(r["source_url"])] for r in pol]
    mkt = sorted(read_csv("market_events.csv"), key=lambda r: r["date"], reverse=True)
    mkt_rows = [[e(r["date"]), e(r["company"]), e(r["type"]), e(r["detail"]),
                 e(r["source_type"]) + " " + link(r["source_url"])] for r in mkt]
    voice = read_csv("practitioner_notes.csv")
    voice_rows = [[e(r["date"]), e(r["topic"]), e(r["kind"]), e(r["note"]) + " " + link(r["source_url"])]
                  for r in voice]
    rep_name, rep_html = latest_report()

    page = f"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>缺口雷达 AI Gap Radar</title>
<style>
:root{{--bg:#faf9f9;--card:#fff;--ink:#1f2328;--ink2:#6b7280;--line:#e3e5e8;--accent:#3b915d}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.65 "PingFang SC","Microsoft YaHei","Noto Sans CJK SC",sans-serif}}
main{{max-width:1080px;margin:0 auto;padding:28px 18px 60px}}
h1{{font-size:28px;margin:0 0 4px}} h2{{font-size:20px;margin:36px 0 10px;padding-top:8px;border-top:1px solid var(--line)}}
.sub{{color:var(--ink2)}} a{{color:var(--accent)}}
nav{{display:flex;flex-wrap:wrap;gap:8px 16px;margin:14px 0 6px}} nav a{{text-decoration:none}}
.card{{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:14px;margin:12px 0}}
img{{max-width:100%;height:auto;display:block;margin:auto}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:12px}} @media(max-width:760px){{.grid{{grid-template-columns:1fr}}}}
.tw{{overflow-x:auto}} table{{border-collapse:collapse;width:100%;font-size:13.5px}}
th,td{{border-bottom:1px solid var(--line);padding:7px 8px;text-align:left;vertical-align:top}}
th{{color:var(--ink2);font-weight:600;white-space:nowrap}}
.report h1{{font-size:20px}} .report h2{{font-size:17px;border:0;margin-top:22px}}
.note{{font-size:13px;color:var(--ink2)}}
</style></head><body><main>
<h1>缺口雷达 · AI Gap Radar</h1>
<div class="sub">未来 2–3 年，AI 算力链和具身智能链上哪里缺、什么时候缺、缺什么人，会不会被基础模型吃掉。数据截至 {date.today():%Y-%m-%d} 构建 · <a href="{REPO}">GitHub</a> · <a href="{REPO}/blob/main/README_EN.md">English</a></div>
<nav><a href="#timeline">缺口时间线</a><a href="#jobs">岗位</a><a href="#signals">价格与出货</a><a href="#report">月报</a><a href="#predictions">预测账本</a><a href="#policy">政策</a><a href="#market">市场</a><a href="#voices">从业者</a></nav>

<h2 id="timeline">缺口时间线</h2>
<div class="card"><img src="charts/gap_timeline.png" alt="缺口时间线热力图"></div>

<h2 id="jobs">岗位方向：缺口 × 被基础模型替代的风险</h2>
<div class="card"><img src="charts/jobs_matrix.png" alt="岗位缺口与替代风险散点图"></div>
<p class="note">缺口、风险均为 1–5 分的判断；证据等级 A 官方/多源一致，B 有直接数据但口径不一，C 推断为主。薪资为国内年包区间，只能当区间看。</p>
{table(["岗位方向", "链", "缺口", "替代风险", "薪资（年包）", "证据", "理由"], job_rows)}

<h2 id="signals">价格与出货</h2>
<div class="grid"><div class="card"><img src="charts/h100_rent.png" alt="H100 租价"></div>
<div class="card"><img src="charts/epoch_chip_sales.png" alt="AI 芯片季度出货"></div></div>

<h2 id="report">最新月报 · {e(rep_name)}</h2>
<div class="card report">{rep_html}</div>

<h2 id="predictions">预测账本</h2>
<p class="note">每条判断写明到期日和指标，到期回头核对。概率是写下时的主观估计。</p>
{table(["编号", "判断", "到期", "概率", "状态"], pred_rows)}

<h2 id="policy">政策时间线</h2>
{table(["日期", "地区", "方向", "事件", "来源"], pol_rows)}

<h2 id="market">市场事件</h2>
{table(["日期", "公司", "类型", "内容", "来源"], mkt_rows)}

<h2 id="voices">从业者说法</h2>
<p class="note">个例 = 一个人的经历；挂牌 = 招聘方区间，非成交价；报告 = 平台统计；评论 = 作者观点。</p>
{table(["日期", "主题", "类型", "内容"], voice_rows)}

<p class="note" style="margin-top:40px">数据署名：AI 芯片出货来自 <a href="https://epoch.ai/data">Epoch AI</a>（CC BY 4.0）；GPU 租价指数来自 Computable GPU Index（CC BY-NC 4.0，仅限非商业使用）。其余数据整理自公开报道，以原始来源为准。本站内容不构成投资或职业建议。</p>
</main></body></html>"""
    (DOCS / "index.html").write_text(page, encoding="utf-8")
    (DOCS / ".nojekyll").write_text("", encoding="utf-8")
    print("已生成 docs/index.html")


if __name__ == "__main__":
    main()

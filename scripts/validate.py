"""检查数据表：必填列、取值范围、来源链接。出错时退出码 1。"""
import re
import sys

from common import PERIODS, read_csv, read_nodes

errors = []
node_ids = {n["id"] for n in read_nodes()}


def need(table, row, cols):
    for c in cols:
        if not (row.get(c) or "").strip():
            errors.append(f"{table}: 缺少 {c}: {row}")


def url_ok(table, row, col="source_url"):
    u = (row.get(col) or "").strip()
    if not re.match(r"https?://", u):
        errors.append(f"{table}: {col} 不是网址: {u!r}")


for r in read_csv("gap_timeline.csv"):
    if r["node"] not in node_ids:
        errors.append(f"gap_timeline: 未知节点 {r['node']}")
    for p in PERIODS:
        try:
            v = int(r[p])
            assert -2 <= v <= 2
        except Exception:
            errors.append(f"gap_timeline: {r['node']} {p} 取值应为 -2..2，实际 {r[p]!r}")
    need("gap_timeline", r, ["confidence", "basis"])

for r in read_csv("capacity_events.csv"):
    need("capacity_events", r, ["node", "metric", "period", "status", "source_type", "as_of"])
    url_ok("capacity_events", r)
    if r["node"] not in node_ids:
        errors.append(f"capacity_events: 未知节点 {r['node']}")
    if r["status"] not in {"confirmed", "reported", "forecast", "unverified"}:
        errors.append(f"capacity_events: status 非法 {r['status']}")

for r in read_csv("jobs.csv"):
    need("jobs", r, ["id", "chain", "name_zh", "name_en", "gap_score", "fm_risk", "evidence", "rationale"])
    url_ok("jobs", r)
    for c in ("gap_score", "fm_risk"):
        if not 1 <= float(r[c]) <= 5:
            errors.append(f"jobs: {r['id']} {c} 应在 1..5")
    for n in filter(None, r["linked_nodes"].split(";")):
        if n not in node_ids:
            errors.append(f"jobs: {r['id']} 关联了未知节点 {n}")

for t, cols in [("policy_events.csv", ["date", "region", "direction", "event", "source_type"]),
                ("employer_events.csv", ["date", "employer", "signal_type", "detail", "employment_reading", "source_type"]),
                ("industry_climate.csv", ["indicator", "period", "value", "grade", "source_type", "as_of"]),
                ("hiring_metrics.csv", ["platform", "metric", "definition", "reading", "value", "grade", "quality_note"]),
                ("employer_unlisted.csv", ["company", "signal", "date", "detail", "severity", "grade"]),
                ("hype_history.csv", ["wave", "trigger", "capital_peak", "first_contraction"]),
                ("capability_milestones.csv", ["benchmark", "date", "value", "unit", "grade"]),
                ("price_signals.csv", ["date", "item", "value", "unit", "source_type"]),
                ("practitioner_notes.csv", ["date", "topic", "kind", "note"])]:
    for r in read_csv(t):
        need(t, r, cols)
        url_ok(t, r)

for r in read_csv("hype_stage.csv"):
    need("hype_stage", r, ["direction", "stage", "evidence", "watch_next", "grade"])
    if r["stage"] not in {"技术触发", "资本高峰", "招聘高峰", "缩招", "洗牌"}:
        errors.append(f"hype_stage: 阶段非法 {r['stage']}")

stages = {r["direction"] for r in read_csv("hype_stage.csv")}
for r in read_csv("jobs.csv"):
    if r["fm_effect"] not in {"更需要", "中性", "被替代"}:
        errors.append(f"jobs: {r['id']} fm_effect 非法")
    for c in ("risk_2028_slow", "risk_2028_mid", "risk_2028_fast"):
        if not 1 <= float(r[c]) <= 5:
            errors.append(f"jobs: {r['id']} {c} 应在 1..5")
    if r["hype_direction"] not in stages:
        errors.append(f"jobs: {r['id']} hype_direction 不在 hype_stage.csv 里: {r['hype_direction']}")

import yaml
from common import DATA
sk = yaml.safe_load(open(DATA / "skills.yaml", encoding="utf-8"))
job_ids = {r["id"] for r in read_csv("jobs.csv")}
for jid, req in sk["job_skills"].items():
    if jid not in job_ids:
        errors.append(f"skills.yaml: 未知岗位 {jid}")
    for s_ in req["core"] + req.get("plus", []):
        if s_ not in sk["skills"]:
            errors.append(f"skills.yaml: {jid} 用了未定义的技能 {s_}")
for p in yaml.safe_load(open(DATA / "paths.yaml", encoding="utf-8"))["paths"]:
    for st in p["steps"]:
        if st["job"] not in job_ids:
            errors.append(f"paths.yaml: {p['id']} 引用未知岗位 {st['job']}")

for r in read_csv("predictions.csv"):
    need("predictions", r, ["id", "made_on", "due", "statement_zh", "metric", "probability", "status"])
    if not 0 < float(r["probability"]) < 1:
        errors.append(f"predictions: {r['id']} probability 应在 0..1")
    if r["status"] not in {"open", "hit", "miss", "void"}:
        errors.append(f"predictions: {r['id']} status 非法")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print("数据检查通过")

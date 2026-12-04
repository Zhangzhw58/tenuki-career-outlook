#!/usr/bin/env python3
"""简历 → 技能距离 → 2–3 条职业路径（现在 → 1 年 → 2–3 年）。

隐私：只在本机运行，不联网、不上传。简历请放在 resumes/ 或任意本地路径，
resumes/ 和 out/ 已写进 .gitignore，不会被提交。

用法：
  python tools/career_path.py 我的简历.md                 # 打印报告
  python tools/career_path.py 我的简历.pdf --out out/报告.md
  python tools/career_path.py 简历.md --scenario fast      # 按基模“快”情景解读风险
支持 .md / .txt；.pdf 需本机有 pdftotext 或 pypdf；.docx 需 python-docx。
"""
import argparse
import csv
import re
import shutil
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
SCEN = {"slow": "慢", "mid": "中", "fast": "快"}


def read_resume(path: Path) -> str:
    suf = path.suffix.lower()
    if suf in (".md", ".txt", ""):
        return path.read_text(encoding="utf-8", errors="ignore")
    if suf == ".pdf":
        if shutil.which("pdftotext"):
            return subprocess.run(["pdftotext", "-layout", str(path), "-"], capture_output=True,
                                  text=True, check=True).stdout
        try:
            from pypdf import PdfReader
            return "\n".join(p.extract_text() or "" for p in PdfReader(str(path)).pages)
        except ImportError:
            sys.exit("读取 PDF 需要 pdftotext 或 pypdf（pip install pypdf），也可以先另存为 .txt")
    if suf == ".docx":
        try:
            import docx
            return "\n".join(p.text for p in docx.Document(str(path)).paragraphs)
        except ImportError:
            sys.exit("读取 .docx 需要 python-docx（pip install python-docx），也可以先另存为 .txt")
    sys.exit(f"不支持的格式：{suf}")


def has_alias(text: str, alias: str) -> bool:
    a = alias.lower()
    if re.fullmatch(r"[a-z0-9+\-. ]+", a):  # 英文按词边界匹配
        return re.search(r"(?<![a-z0-9])" + re.escape(a) + r"(?![a-z0-9])", text) is not None
    return a in text


def load():
    sk = yaml.safe_load(open(DATA / "skills.yaml", encoding="utf-8"))
    paths = yaml.safe_load(open(DATA / "paths.yaml", encoding="utf-8"))["paths"]
    jobs = {r["id"]: r for r in csv.DictReader(open(DATA / "jobs.csv", encoding="utf-8"))}
    gaps = {r["node"]: r for r in csv.DictReader(open(DATA / "gap_timeline.csv", encoding="utf-8"))}
    hype = {r["direction"]: r for r in csv.DictReader(open(DATA / "hype_stage.csv", encoding="utf-8"))}
    return sk["skills"], sk["job_skills"], paths, jobs, gaps, hype


def job_distance(have, req):
    core, plus = req["core"], req.get("plus", [])
    core_hit = [s for s in core if s in have]
    plus_hit = [s for s in plus if s in have]
    cov = 0.7 * len(core_hit) / len(core) + (0.3 * len(plus_hit) / len(plus) if plus else 0.3)
    return 1 - cov, [s for s in core if s not in have], [s for s in plus if s not in have]


LEVEL = {"-2": "过剩", "-1": "宽松", "0": "平衡", "1": "偏紧", "2": "短缺"}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("resume")
    ap.add_argument("--out", help="把报告写到本地文件（建议放在 out/ 下）")
    ap.add_argument("--scenario", choices=list(SCEN), default="mid", help="基模能力情景，默认 mid")
    ap.add_argument("--paths", type=int, default=3, help="给出几条路径（2–3）")
    a = ap.parse_args()

    skills, job_skills, paths, jobs, gaps, hype = load()
    text = read_resume(Path(a.resume)).lower()
    have = {sid for sid, s in skills.items() if any(has_alias(text, al) for al in s["aliases"])}
    name = lambda s: skills[s]["name"]
    L = []
    L.append("# 职业路径分析（本地生成，未上传）\n")
    L.append(f"基模能力情景：**{SCEN[a.scenario]}**（定义见 data/fm_scenarios.yaml）。"
             "以下评分来自本项目的公开数据和判断，只作参考，不构成职业或投资建议。\n")
    L.append("## 1. 从简历里识别到的技能\n")
    L.append("、".join(name(s) for s in sorted(have)) or "（没有识别到，请检查简历格式或在 data/skills.yaml 里补充别名）")
    L.append("\n> 关键词匹配会漏判，比如简历写法和词典不一致。漏掉的技能可以在 data/skills.yaml 里补别名后重跑。\n")

    L.append("## 2. 技能距离（越小越接近）\n")
    L.append("| 岗位方向 | 距离 | 缺的必备技能 | 未来 2–3 年缺口 | 现在替代风险 | 2028 替代风险（%s） | 模型变强后 | 数据质量 |" % SCEN[a.scenario])
    L.append("|---|---|---|---|---|---|---|---|")
    dist = {}
    for jid, req in job_skills.items():
        d, miss_core, _ = job_distance(have, req)
        dist[jid] = (d, miss_core)
    for jid, (d, miss_core) in sorted(dist.items(), key=lambda x: x[1][0]):
        j = jobs[jid]
        L.append(f"| {j['name_zh']} | {d:.2f} | {'、'.join(map(name, miss_core)) or '—'} | {j['gap_score']}/5 | "
                 f"{j['fm_risk']}/5 | {j['risk_2028_' + a.scenario]}/5 | {j['fm_effect']} | {j['evidence']} |")
    L.append("\n各项分列，不合成总分：缺口大不等于适合你，风险低也不等于好进。\n")

    ranked = sorted(paths, key=lambda p: dist[p["entry_job"]][0])[: max(2, min(3, a.paths))]
    L.append(f"## 3. 建议的 {len(ranked)} 条路径\n")
    for i, p in enumerate(ranked, 1):
        L.append(f"### 路径 {i}：{p['name']}\n")
        acc = set(have)
        for st in p["steps"]:
            need = [s for s in job_skills[st["job"]]["core"] if s not in acc] + \
                   [s for s in st["add_skills"] if s not in acc]
            need = list(dict.fromkeys(need))
            acc |= set(need)
            L.append(f"- **{st['when']}**：{st['role']}  \n  要补：{'、'.join(map(name, need)) or '无（已具备）'}")
        ej = jobs[p["entry_job"]]
        L.append("\n**数据依据**")
        for n in p["evidence_nodes"]:
            g = gaps.get(n)
            if g:
                L.append(f"- 节点 `{n}`：2026H2 {LEVEL[g['2026H2']]}，2027H2 {LEVEL[g['2027H2']]}，2028H2 {LEVEL[g['2028H2']]}（置信 {g['confidence']}）；{g['basis']}")
        h = hype.get(ej["hype_direction"])
        if h:
            L.append(f"- 风口阶段：{h['direction']} 处在「{h['stage']}」；接下来盯：{h['watch_next']}")
        L.append(f"- 入口岗位：{ej['name_zh']}，缺口 {ej['gap_score']}/5，薪资 "
                 f"{(ej['salary_cn_wan_low'] + '–' + ej['salary_cn_wan_high'] + ' 万') if ej['salary_cn_wan_low'] else '未查到'}"
                 f"（证据等级 {ej['evidence']}）；{ej['rationale']}")
        L.append("\n**风险条件**")
        for r in p["risks"]:
            L.append(f"- {r}")
        L.append(f"- 基模情景：入口岗位 2028 年替代风险 慢 {ej['risk_2028_slow']} / 中 {ej['risk_2028_mid']} / 快 {ej['risk_2028_fast']}（满分 5）。{ej['fm_mechanism']}\n")
    out = "\n".join(L)
    if a.out:
        Path(a.out).parent.mkdir(parents=True, exist_ok=True)
        Path(a.out).write_text(out, encoding="utf-8")
        print("报告已写到", a.out)
    else:
        print(out)


if __name__ == "__main__":
    main()

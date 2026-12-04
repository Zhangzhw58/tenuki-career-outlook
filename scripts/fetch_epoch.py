"""拉取 Epoch AI 的开放数据（CC BY 4.0），并汇总成按季度、按厂商的出货表。

数据来源：Epoch AI, "AI Chip Sales" 与 "AI Chip Components", https://epoch.ai/data
使用须署名 Epoch AI，见 data/external/README.md。
"""
import csv
import io
import sys
import urllib.request
from collections import defaultdict

from common import DATA

FILES = {
    "ai_chip_sales_timelines_by_chip.csv": "https://epoch.ai/data/ai_chip_sales_timelines_by_chip.csv",
    "ai_chip_components_quarterly_by_designer.csv": "https://epoch.ai/data/ai_chip_components_quarterly_by_designer.csv",
}
OUT = DATA / "external" / "epoch"
OUT.mkdir(parents=True, exist_ok=True)


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "tenuki-career-outlook/0.1"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8")


ok = True
for name, url in FILES.items():
    try:
        text = get(url)
        (OUT / name).write_text(text, encoding="utf-8")
        print("已更新", name)
    except Exception as e:  # 网络失败不让整个流程失败，保留旧文件
        ok = False
        print("拉取失败，保留旧文件：", name, e, file=sys.stderr)

src = OUT / "ai_chip_sales_timelines_by_chip.csv"
if src.exists():
    agg = defaultdict(lambda: [0.0, 0.0, False])
    for r in csv.DictReader(io.StringIO(src.read_text(encoding="utf-8"))):
        try:
            q = r["Start date"][:7]
            agg[(q, r["Chip manufacturer"])][0] += float(r["Number of Units"] or 0)
            agg[(q, r["Chip manufacturer"])][1] += float(r["Compute estimate in H100e (median)"] or 0)
            if (r.get("Incomplete") or "").strip().lower() == "true":
                agg[(q, r["Chip manufacturer"])][2] = True
        except (KeyError, ValueError):
            continue
    with open(DATA / "external" / "epoch_sales_by_designer.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["quarter_start", "designer", "units", "h100e", "incomplete"])
        for (q, m), (u, h, inc) in sorted(agg.items()):
            w.writerow([q, m, int(u), int(h), int(inc)])
    print("已汇总 epoch_sales_by_designer.csv")
# 网络失败只告警，不让定时任务失败

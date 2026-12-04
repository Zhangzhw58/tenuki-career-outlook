"""拉取 Computable GPU Index 的最新观测，追加到 data/external/gpu_index.csv。

数据来源：Computable GPU Index by Computable（https://data.getcomputable.com/latest.json），
数据许可 CC BY-NC 4.0，仅限非商业使用，须署名。
"""
import csv
import json
import sys
import urllib.request

from common import DATA

URL = "https://data.getcomputable.com/latest.json"
OUT = DATA / "external" / "gpu_index.csv"
FIELDS = ["observed_at", "sku", "value_usd_gpu_hr", "stability_band_usd_gpu_hr", "methodology_id"]

try:
    req = urllib.request.Request(URL, headers={"User-Agent": "tenuki-career-outlook/0.1"})
    with urllib.request.urlopen(req, timeout=60) as r:
        d = json.load(r)
except Exception as e:
    print("拉取失败，保留旧数据：", e, file=sys.stderr)
    sys.exit(0)

rows = {}
if OUT.exists():
    with open(OUT, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            rows[(r["observed_at"], r["sku"])] = r
new = 0
for o in d.get("data", {}).get("observations", []):
    if o.get("status") != "ok" or o.get("value_usd_gpu_hr") is None:
        continue
    key = (o["observed_at"], o["sku"])
    if key not in rows:
        new += 1
    rows[key] = {k: o.get(k, "") for k in FIELDS}
with open(OUT, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=FIELDS)
    w.writeheader()
    for k in sorted(rows):
        w.writerow(rows[k])
print(f"GPU 指数：共 {len(rows)} 条，新增 {new} 条")

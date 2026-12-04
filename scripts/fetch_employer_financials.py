"""用 AKShare（东方财富接口）取上市雇主的季报，算经营风险指标，写入 data/employer_financials.csv。

只看“这家公司还能不能稳定发工资、继续招人”，不是选股：
- Z''（新兴市场版 Altman，账面口径，不受股价影响）：<1.1 危险，1.1–2.6 灰色，>2.6 安全
- Z（制造业原版，含股权市值）：高估值公司会虚高，只作对照
- 经营现金流 / 营收、现金跑道（月）、合同负债同比（在手订单的代理）
季报利润表、现金流量表是年初至今累计数，按月数年化。
"""
import csv
import sys
import warnings
from datetime import date, datetime

from common import DATA

warnings.filterwarnings("ignore")
try:
    import akshare as ak
except ImportError:
    print("未安装 akshare，跳过（pip install akshare）", file=sys.stderr)
    sys.exit(0)

EMPLOYERS = [  # 代码, 名称, 链, 环节
    ("SH688361", "中科飞测", "compute", "量检测设备"),
    ("SZ300567", "精测电子", "compute", "量检测设备"),
    ("SZ002371", "北方华创", "compute", "半导体设备"),
    ("SH688981", "中芯国际", "compute", "晶圆制造"),
    ("SH600584", "长电科技", "compute", "封测"),
    ("SZ002156", "通富微电", "compute", "封测"),
    ("SH688825", "长鑫科技", "compute", "存储"),
    ("SH688256", "寒武纪", "compute", "AI 芯片"),
    ("SH688041", "海光信息", "compute", "AI 芯片"),
    ("SH688795", "摩尔线程", "compute", "AI 芯片"),
    ("SH688836", "宇树科技", "embodied", "整机"),
    ("SH688017", "绿的谐波", "embodied", "零部件"),
]
OUT = DATA / "employer_financials.csv"
FIELDS = ["code", "name", "chain", "segment", "report_date", "revenue_annualized_yi",
          "z2_book", "z2_zone", "z_market", "ocf_to_revenue", "cash_yi", "runway_months",
          "contract_liab_yi", "contract_liab_yoy", "inventory_yi", "fetched_on", "source"]


def f(x):
    try:
        v = float(x)
        return v if v == v else 0.0
    except (TypeError, ValueError):
        return 0.0


_CAPS = None


def market_cap(code):
    """一次批量取全部 A 股总市值（逐只查询容易被限流）；取不到返回 None，Z 列留空。"""
    global _CAPS
    if _CAPS is None:
        try:
            spot = ak.stock_zh_a_spot_em()
            _CAPS = {str(c): f(v) for c, v in zip(spot["代码"], spot["总市值"])}
        except Exception as e:
            print("取市值失败（Z 列留空，Z'' 不受影响）：", repr(e)[:80], file=sys.stderr)
            _CAPS = {}
    return _CAPS.get(code[2:]) or None


def one(code, name, chain, seg):
    bs = ak.stock_balance_sheet_by_report_em(symbol=code)
    pl = ak.stock_profit_sheet_by_report_em(symbol=code)
    cf = ak.stock_cash_flow_sheet_by_report_em(symbol=code)
    b, p = bs.iloc[0], pl.iloc[0]
    rdate = str(b["REPORT_DATE"])[:10]
    c = cf[cf["REPORT_DATE"].astype(str).str[:10] == rdate]
    c = c.iloc[0] if len(c) else cf.iloc[0]
    months = int(rdate[5:7])
    ann = 12 / months
    ta, tl = f(b["TOTAL_ASSETS"]), f(b["TOTAL_LIABILITIES"])
    wc = f(b["TOTAL_CURRENT_ASSETS"]) - f(b["TOTAL_CURRENT_LIAB"])
    re_ = f(b.get("UNASSIGN_RPOFIT")) + f(b.get("SURPLUS_RESERVE"))
    rev = f(p.get("TOTAL_OPERATE_INCOME") or p.get("OPERATE_INCOME")) * ann
    ebit = (f(p.get("TOTAL_PROFIT")) + f(p.get("FINANCE_EXPENSE"))) * ann
    equity = f(b.get("TOTAL_EQUITY")) or (ta - tl)
    x1, x2, x3 = wc / ta, re_ / ta, ebit / ta
    z2 = 6.56 * x1 + 3.26 * x2 + 6.72 * x3 + 1.05 * (equity / tl if tl else 0)
    zone = "危险" if z2 < 1.1 else ("灰色" if z2 < 2.6 else "安全")
    mcap = market_cap(code)
    z = (1.2 * x1 + 1.4 * x2 + 3.3 * x3 + 0.6 * (mcap / tl) + 1.0 * rev / ta) if (mcap and tl) else None
    ocf = f(c.get("NETCASH_OPERATE"))
    cash = f(b.get("MONETARYFUNDS"))
    burn = -ocf / months if ocf < 0 else 0
    runway = f"{cash / burn:.0f}" if burn > 0 else "不烧钱"
    cl = f(b.get("CONTRACT_LIAB"))
    prev = bs[bs["REPORT_DATE"].astype(str).str[:10] == f"{int(rdate[:4]) - 1}{rdate[4:]}"]
    cl_prev = f(prev.iloc[0].get("CONTRACT_LIAB")) if len(prev) else 0
    yoy = f"{(cl / cl_prev - 1):+.0%}" if cl_prev > 0 else ""
    return {"code": code, "name": name, "chain": chain, "segment": seg, "report_date": rdate,
            "revenue_annualized_yi": f"{rev / 1e8:.1f}", "z2_book": f"{z2:.2f}", "z2_zone": zone,
            "z_market": f"{z:.2f}" if z is not None else "",
            "ocf_to_revenue": f"{ocf * ann / rev:+.0%}" if rev else "", "cash_yi": f"{cash / 1e8:.1f}",
            "runway_months": runway, "contract_liab_yi": f"{cl / 1e8:.2f}", "contract_liab_yoy": yoy,
            "inventory_yi": f"{f(b.get('INVENTORY')) / 1e8:.1f}", "fetched_on": date.today().isoformat(),
            "source": f"AKShare/东方财富 {rdate} 季报"}


old = {}
if OUT.exists():
    with open(OUT, encoding="utf-8") as fh:
        old = {r["code"]: r for r in csv.DictReader(fh)}
rows = []
for code, name, chain, seg in EMPLOYERS:
    try:
        rows.append(one(code, name, chain, seg))
        print("已取", name, rows[-1]["report_date"], "Z''", rows[-1]["z2_book"])
    except Exception as e:
        print("失败，沿用旧数据：", name, repr(e)[:120], file=sys.stderr)
        if code in old:
            rows.append(old[code])
with open(OUT, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=FIELDS)
    w.writeheader()
    w.writerows(rows)
print(f"写入 {len(rows)} 家，{datetime.now():%F %T}")

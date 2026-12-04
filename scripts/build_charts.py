"""生成图表：缺口时间线热力图、岗位缺口×替代风险图、H100 租价走势。"""
import csv
from datetime import datetime

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

from common import (CHAIN_COLOR, CHAIN_NAME, CURRENT_PERIOD, DATA, GRID, INK, INK2,
                    LEVEL_COLOR, LEVEL_LABEL, PERIODS, ROOT, read_csv, read_nodes, setup_font)

OUT = ROOT / "docs" / "charts"
OUT.mkdir(parents=True, exist_ok=True)
setup_font()


def gap_timeline():
    nodes = {n["id"]: n for n in read_nodes()}
    rows = read_csv("gap_timeline.csv")
    order = sorted(rows, key=lambda r: (nodes[r["node"]]["chain"] != "compute",
                                        nodes[r["node"]]["region"] == "cn"))
    n_compute = sum(nodes[r["node"]]["chain"] == "compute" for r in order)
    GAP = 0.8  # 两条链之间留空，放链名
    n = len(order) + GAP
    fig, ax = plt.subplots(figsize=(10, 0.42 * n + 1.9), dpi=160)
    for i, r in enumerate(order):
        y = n - 1 - i - (GAP if i >= n_compute else 0)
        for j, p in enumerate(PERIODS):
            v = int(r[p])
            ax.add_patch(Rectangle((j + 0.03, y + 0.06), 0.94, 0.88,
                                   color=LEVEL_COLOR[v], lw=0))
            ax.text(j + 0.5, y + 0.5, LEVEL_LABEL[v], ha="center", va="center", fontsize=8.5,
                    color="white" if abs(v) == 2 else INK)
        node = nodes[r["node"]]
        label = node["name_zh"] + ("  [国内]" if node["region"] == "cn" and not node["id"].startswith("emb") else "")
        ax.text(-0.12, y + 0.5, label, ha="right", va="center", fontsize=9, color=INK)
        ax.text(len(PERIODS) + 0.12, y + 0.5, "置信 " + r["confidence"], ha="left",
                va="center", fontsize=8, color=INK2)
    # 链名
    ax.text(-0.12, n + 0.2, "AI 算力链", ha="right", fontsize=10, color=INK2, weight="bold")
    ax.text(-0.12, n - n_compute - GAP + 0.2, "具身智能链", ha="right", fontsize=10,
            color=INK2, weight="bold")
    j = PERIODS.index(CURRENT_PERIOD)
    ax.add_patch(Rectangle((j, 0), 1, n, fill=False, ec=INK, lw=1.2))
    for k, p in enumerate(PERIODS):
        ax.text(k + 0.5, -0.35, p + ("\n（现在）" if p == CURRENT_PERIOD else ""), ha="center",
                va="top", fontsize=8.5, color=INK2)
    ax.set_xlim(-0.1, len(PERIODS) + 0.9)
    ax.set_ylim(-1.0, n + 0.6)
    ax.axis("off")
    fig.suptitle("缺口时间线：各环节在哪个半年缺、哪个半年可能过剩", x=0.02, ha="left",
                 fontsize=13, color=INK, y=0.995)
    fig.text(0.02, 0.955, "红 = 供不应求，蓝 = 过剩风险；数值是基于公开数据的判断，依据见 data/gap_timeline.csv",
             fontsize=8.5, color=INK2)
    fig.subplots_adjust(left=0.3, right=0.93, top=0.93, bottom=0.02)
    fig.savefig(OUT / "gap_timeline.png")
    plt.close(fig)


def month_diff(a, b):
    """b - a，单位月；a、b 为 'YYYY-MM'。"""
    ya, ma = map(int, a[:7].split("-"))
    yb, mb = map(int, b[:7].split("-"))
    return (yb - ya) * 12 + (mb - ma)


NOW = "2026-12"


def hype_timeline():
    hist = read_csv("hype_history.csv")
    current = [  # 当前方向：名称、资本高峰（None=未到）
        ("具身智能（整机 / VLA）", "2026-04"),
        ("Agent 第二波", "2025-12"),
        ("AI 芯片 / 半导体量检测", None),
    ]
    rows = [(h["wave"], h) for h in hist] + [(n, {"capital_peak": p, "current": True}) for n, p in current]
    lo, hi = -30, 60
    fig, ax = plt.subplots(figsize=(10, 0.5 * len(rows) + 2.2), dpi=160)
    C_UP, C_PEAK, C_CUT, C_SHAKE = "#c9ccd1", INK, "#eb6834", "#f2b8a2"
    for i, (name, h) in enumerate(rows):
        y = len(rows) - 1 - i
        ax.text(lo - 1.5, y, name, ha="right", va="center", fontsize=9, color=INK)
        if h.get("current"):
            if not h["capital_peak"]:
                ax.text(0, y, "资本仍在上行，尚未出现高峰；缩招领先信号未出现", ha="left", va="center",
                        fontsize=8.5, color=INK2)
                continue
            now = month_diff(h["capital_peak"], NOW)
            ax.add_patch(Rectangle((6, y - 0.28), 6, 0.56, fill=False, ec=C_CUT, lw=1.2, ls="--"))
            ax.plot([0, now], [y, y], color=INK2, lw=2)
            ax.plot([now], [y], marker="v", ms=8, color=INK, zorder=4)
            ax.text(now + 1.2, y - 0.05, "现在", fontsize=8, color=INK, va="center")
            ax.plot([0], [y], marker="o", ms=7, color=C_PEAK, zorder=4)
            continue
        peak = h["capital_peak"]
        t = max(lo, month_diff(peak, h["trigger"]))
        ax.plot([t, 0], [y, y], color=C_UP, lw=4, solid_capstyle="butt")
        if month_diff(peak, h["trigger"]) < lo:
            ax.text(lo + 0.5, y + 0.3, f"← 触发 {h['trigger'][:4]}", fontsize=7.5, color=INK2)
        c = month_diff(peak, h["first_contraction"])
        ax.plot([0, c], [y, y], color=C_CUT, lw=4, solid_capstyle="butt")
        if h["shakeout_start"]:
            s0, s1 = month_diff(peak, h["shakeout_start"]), min(hi, month_diff(peak, h["shakeout_end"]))
            ax.add_patch(Rectangle((s0, y - 0.2), max(s1 - s0, 0.8), 0.4, color=C_SHAKE, lw=0))
        ax.plot([0], [y], marker="o", ms=7, color=C_PEAK, zorder=4)
        ax.plot([c], [y], marker="|", ms=12, mew=2, color=C_CUT, zorder=4)
    n_hist = len(hist)
    ax.axhline(len(rows) - n_hist - 0.5, color=GRID, lw=1)
    ax.text(hi, len(rows) - n_hist - 0.5 + 0.08, "以往风口 ↑   现在的方向 ↓", ha="right", va="bottom",
            fontsize=8, color=INK2)
    ax.axvline(0, color=INK, lw=0.8, ls=":")
    ax.set_xlim(lo, hi)
    ax.set_ylim(-0.8, len(rows) - 0.3)
    ax.set_yticks([])
    ax.set_xticks(range(-24, 61, 12))
    ax.set_xlabel("距资本高峰的月数（0 = 资本高峰）", fontsize=10)
    for s_ in ("top", "right", "left"):
        ax.spines[s_].set_visible(False)
    from matplotlib.lines import Line2D
    handles = [Line2D([], [], color=C_UP, lw=4, label="技术触发 → 资本高峰"),
               Line2D([], [], marker="o", color=C_PEAK, lw=0, label="资本高峰"),
               Line2D([], [], color=C_CUT, lw=4, label="资本高峰 → 首个缩招信号"),
               Rectangle((0, 0), 1, 1, color=C_SHAKE, label="裁员 / 洗牌"),
               Rectangle((0, 0), 1, 1, fill=False, ec=C_CUT, ls="--", label="按以往规律的缩招窗口（6–12 个月）")]
    ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.45, -0.16), ncol=3, frameon=False, fontsize=8.5)
    ax.set_title("风口周期对照：资本高峰之后多久开始缩招", loc="left", fontsize=13, color=INK, pad=20)
    ax.text(0, 1.02, "以往风口资本高峰 → 首个缩招信号中位数约 6–12 个月；依据见 data/hype_history.csv（节点精确到季度）",
            transform=ax.transAxes, fontsize=8.5, color=INK2)
    fig.subplots_adjust(left=0.24, right=0.97, top=0.88, bottom=0.24)
    fig.savefig(OUT / "hype_timeline.png")
    plt.close(fig)


GAP_RAMP = ["#e6effb", "#cde2fb", "#9ec5f4", "#5598e7", "#256abf"]   # 缺口：浅蓝 → 深蓝
RISK_RAMP = ["#fdeee6", "#fbd5c2", "#f4a988", "#eb6834", "#b84a1c"]  # 风险：浅橙 → 深橙


def ramp(ramp_, v):
    from matplotlib.colors import LinearSegmentedColormap
    cmap = LinearSegmentedColormap.from_list("r", ramp_)
    v = float(v)
    return cmap((v - 1) / 4), ("white" if v >= 3.5 else INK)


def jobs_scorecard():
    jobs = sorted(read_csv("jobs.csv"), key=lambda j: (j["chain"] != "compute", -float(j["gap_score"])))
    cols = [("缺口\n2–3 年", 0.9), ("替代风险\n现在", 0.9), ("2028\n慢", 0.7), ("2028\n中", 0.7),
            ("2028\n快", 0.7), ("模型变强后", 1.1), ("风口阶段", 1.1), ("雇主风险", 1.0),
            ("薪资（万/年）", 1.2), ("数据\n质量", 0.6)]
    xs, x = [], 0
    for _, w in cols:
        xs.append(x)
        x += w
    width = x
    n = len(jobs)
    fig, ax = plt.subplots(figsize=(11.5, 0.42 * n + 2.0), dpi=160)
    stage = {r["direction"]: r["stage"] for r in read_csv("hype_stage.csv")}
    EFFECT = {"更需要": "#1baf7a", "中性": INK2, "被替代": "#e34948"}
    for i, j in enumerate(jobs):
        y = n - 1 - i
        ax.text(-0.12, y + 0.5, j["name_zh"], ha="right", va="center", fontsize=8.8, color=INK)
        vals = [("gap", j["gap_score"]), ("risk", j["fm_risk"]), ("risk", j["risk_2028_slow"]),
                ("risk", j["risk_2028_mid"]), ("risk", j["risk_2028_fast"])]
        for k, (kind, v) in enumerate(vals):
            bg, fg = ramp(GAP_RAMP if kind == "gap" else RISK_RAMP, v)
            ax.add_patch(Rectangle((xs[k] + 0.03, y + 0.07), cols[k][1] - 0.06, 0.86, color=bg, lw=0))
            ax.text(xs[k] + cols[k][1] / 2, y + 0.5, f"{float(v):g}", ha="center", va="center", fontsize=8.5, color=fg)
        texts = [(j["fm_effect"], EFFECT.get(j["fm_effect"], INK)), (stage.get(j["hype_direction"], "—"), INK),
                 (j["employer_risk"] or "—", INK),
                 ((j["salary_cn_wan_low"] + "–" + j["salary_cn_wan_high"]) if j["salary_cn_wan_low"] else "未查到", INK),
                 (j["evidence"], INK2)]
        for k, (t, c) in enumerate(texts, start=5):
            ax.text(xs[k] + cols[k][1] / 2, y + 0.5, t, ha="center", va="center", fontsize=8.3, color=c)
        ax.plot([-2.9, width], [y, y], color=GRID, lw=0.5)
    n_c = sum(j["chain"] == "compute" for j in jobs)
    ax.plot([-2.9, width], [n - n_c, n - n_c], color=INK2, lw=1)
    for k, (h, w) in enumerate(cols):
        ax.text(xs[k] + w / 2, n + 0.15, h, ha="center", va="bottom", fontsize=8.5, color=INK2)
    ax.text(-0.12, n + 0.15, "岗位方向（上：算力链 / 下：具身链）", ha="right", va="bottom", fontsize=8.5, color=INK2)
    ax.set_xlim(-2.9, width + 0.05)
    ax.set_ylim(-0.1, n + 1.2)
    ax.axis("off")
    fig.suptitle("岗位评分卡：各项分列，不给总分", x=0.02, ha="left", fontsize=13, color=INK, y=0.995)
    fig.text(0.02, 0.962, "缺口与替代风险均为 1–5 分的判断（蓝越深越缺，橙越深越容易被基础模型替代）；2028 三列对应基模能力慢 / 中 / 快情景；"
             "数据质量 A 官方多源、B 有直接数据、C 推断为主", fontsize=7.8, color=INK2)
    fig.subplots_adjust(left=0.01, right=0.99, top=0.93, bottom=0.01)
    fig.savefig(OUT / "jobs_scorecard.png")
    plt.close(fig)


def employer_risk():
    src = DATA / "employer_financials.csv"
    if not src.exists():
        return
    rows = [r for r in read_csv("employer_financials.csv") if r.get("z2_book")]
    if not rows:
        return
    rows.sort(key=lambda r: float(r["z2_book"]))
    fig, ax = plt.subplots(figsize=(10, 0.45 * len(rows) + 1.8), dpi=160)
    xmax = max(8, max(float(r["z2_book"]) for r in rows) + 1.5)
    ax.axvspan(-2, 1.1, color="#fbe3e3", lw=0)
    ax.axvspan(1.1, 2.6, color="#f3f1ec", lw=0)
    ax.axvspan(2.6, xmax, color="#e8f3ec", lw=0)
    for x0, t, ha in ((-1.9, "危险 <1.1", "left"), (1.85, "灰色", "center"), (xmax - 0.2, "安全 >2.6", "right")):
        ax.text(x0, len(rows) - 0.4, t, fontsize=8, color=INK2, ha=ha)
    for i, r in enumerate(rows):
        z = float(r["z2_book"])
        ax.plot([z], [i], marker="o", ms=8, color=CHAIN_COLOR[r["chain"]], mec="white", mew=1.5, zorder=3)
        ax.text(-2.1, i, f"{r['name']}（{r['segment']}）", ha="right", va="center", fontsize=9, color=INK)
        run = r["runway_months"]
        note = f"Z'' {z:.1f}｜经营现金流/营收 {r['ocf_to_revenue']}｜" + ("现金不烧" if run == "不烧钱" else f"现金跑道约 {run} 个月")
        if r["contract_liab_yoy"]:
            note += f"｜合同负债 {r['contract_liab_yoy']}"
        if z > xmax * 0.5:   # 点靠右时注释放在左边，免得被截断
            ax.text(z - 0.3, i, note, va="center", ha="right", fontsize=7.8, color=INK2)
        else:
            ax.text(z + 0.3, i, note, va="center", ha="left", fontsize=7.8, color=INK2)
    ax.set_xlim(-2, xmax)
    ax.set_ylim(-0.7, len(rows))
    ax.set_yticks([])
    ax.set_xlabel("Z''（账面口径，不受股价影响）", fontsize=10)
    for s_ in ("top", "right", "left"):
        ax.spines[s_].set_visible(False)
    ax.set_title("雇主经营风险：上市雇主还能不能稳定发工资、继续招人", loc="left", fontsize=13, color=INK, pad=20)
    ax.text(0, 1.02, f"数据：AKShare/东方财富 最新季报（{rows[0]['report_date']}），按月数年化；蓝 = 算力链，橙 = 具身链。不构成投资建议",
            transform=ax.transAxes, fontsize=8.5, color=INK2)
    fig.subplots_adjust(left=0.22, right=0.98, top=0.9, bottom=0.1)
    fig.savefig(OUT / "employer_risk.png")
    plt.close(fig)


def parse_date(s):
    for fmt in ("%Y-%m-%d", "%Y-%m"):
        try:
            return datetime.strptime(s, fmt)
        except ValueError:
            pass
    return None


def h100_rent():
    reported = [(parse_date(r["date"]), float(r["value"]), r["item"])
                for r in read_csv("price_signals.csv")
                if r["kind"] == "rental" and parse_date(r["date"])]
    reported.sort()
    fig, ax = plt.subplots(figsize=(10, 4.6), dpi=160)
    ax.plot([d for d, _, _ in reported], [v for _, v, _ in reported], color="#2a78d6",
            lw=2, marker="o", ms=7, mec="white", mew=1.5, label="公开报道的 H100 租价")
    idx = DATA / "external" / "gpu_index.csv"
    if idx.exists():
        with open(idx, encoding="utf-8") as f:
            pts = [(datetime.strptime(r["observed_at"][:10], "%Y-%m-%d"), float(r["value_usd_gpu_hr"]))
                   for r in csv.DictReader(f) if r["sku"] == "H100"]
        if pts:
            pts.sort()
            ax.plot([d for d, _ in pts], [v for _, v in pts], color="#eb6834", lw=2,
                    label="Computable GPU Index · H100（自动更新）")
    last = reported[-1]
    ax.annotate(f"{last[1]:.2f}", (last[0], last[1]), xytext=(6, 6), textcoords="offset points",
                fontsize=9, color=INK)
    ax.set_ylabel("美元 / 卡时", fontsize=10)
    ax.set_ylim(0, None)
    ax.grid(axis="y", color=GRID, lw=0.6)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.legend(loc="lower right", frameon=False, fontsize=9)
    ax.set_title("H100 租价：租价涨说明卡还不够用", loc="left", fontsize=13, color=INK, pad=20)
    ax.text(0, 1.02, "蓝线各点来自 SemiAnalysis、Ornn、Silicon Data，口径不完全一致；橙线为 Computable GPU Index（CC BY-NC 4.0）",
            transform=ax.transAxes, fontsize=8.5, color=INK2)
    fig.tight_layout()
    fig.savefig(OUT / "h100_rent.png")
    plt.close(fig)


DESIGNER_ORDER = [("Nvidia", "英伟达", "#2a78d6"), ("Google", "谷歌 TPU", "#eb6834"),
                  ("AMD", "AMD", "#1baf7a"), ("Amazon", "亚马逊", "#eda100"),
                  ("Huawei", "华为昇腾", "#e87ba4"), ("Cambricon", "寒武纪", "#008300")]


def epoch_sales():
    src = DATA / "external" / "epoch_sales_by_designer.csv"
    if not src.exists():
        return
    with open(src, encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if r["quarter_start"] >= "2024-01"]
    if not rows:
        return
    last_q = max(r["quarter_start"] for r in rows)  # 最新一季还在进行中，不画
    fig, ax = plt.subplots(figsize=(10, 4.8), dpi=160)
    for key, name, color in DESIGNER_ORDER:
        pts = sorted((datetime.strptime(r["quarter_start"], "%Y-%m"), int(r["h100e"]) / 1e6)
                     for r in rows if r["designer"] == key and r["quarter_start"] != last_q
                     and r.get("incomplete", "0") != "1")
        if pts:
            ax.plot([d for d, _ in pts], [v for _, v in pts], color=color, lw=2, marker="o",
                    ms=4.5, mec="white", mew=1, label=name)
    ax.set_ylabel("百万 H100 等效算力 / 季度", fontsize=10)
    ax.set_ylim(0, None)
    ax.grid(axis="y", color=GRID, lw=0.6)
    for s_ in ("top", "right"):
        ax.spines[s_].set_visible(False)
    ax.legend(loc="upper left", frameon=False, fontsize=9, ncol=3)
    ax.set_title("AI 芯片季度出货（按设计方，H100 等效）", loc="left", fontsize=13, color=INK, pad=20)
    ax.text(0, 1.02, "数据：Epoch AI《AI Chip Sales》（CC BY 4.0），中位数估计；Epoch 标为不完整的季度和当前季度未画；各厂覆盖的季度不同",
            transform=ax.transAxes, fontsize=8.5, color=INK2)
    fig.tight_layout()
    fig.savefig(OUT / "epoch_chip_sales.png")
    plt.close(fig)


if __name__ == "__main__":
    epoch_sales()
    gap_timeline()
    hype_timeline()
    jobs_scorecard()
    employer_risk()
    h100_rent()
    print("图表已生成：", ", ".join(p.name for p in sorted(OUT.glob("*.png"))))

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


# 标签偏移（点）和对齐方式，避免重叠；JITTER 把坐标完全相同的点左右错开一点
OFFSETS = {
    "semi_metrology_algo": (0, 12, "center"), "adv_pkg_yield": (8, -10, "left"),
    "fab_process": (8, 0, "left"), "infra_inference": (8, 2, "left"),
    "cn_chip_software": (8, -2, "left"), "dc_power_cooling": (0, -13, "center"),
    "mm_foundation": (8, 0, "left"), "llm_app_agent": (0, -13, "center"),
    "generic_vision": (0, 12, "center"), "emb_deploy_reliability": (8, -12, "left"),
    "emb_component_qc": (8, -10, "left"), "emb_data_quality": (0, 12, "center"),
    "emb_3d_perception": (8, 2, "left"), "emb_vla": (8, -10, "left"),
    "emb_data_collection": (-8, 0, "right"),
}
JITTER = {"adv_pkg_yield": 0.06, "emb_data_quality": -0.06,
          "llm_app_agent": 0.06, "emb_data_collection": -0.06}


def jobs_matrix():
    jobs = read_csv("jobs.csv")
    fig, ax = plt.subplots(figsize=(10, 7.2), dpi=160)
    ax.add_patch(Rectangle((1, 3), 2, 2.4, color="#e8f3ec", lw=0, zorder=0))
    ax.text(1.08, 5.3, "值得去：缺口大、被基础模型吃掉的风险低", fontsize=9, color="#2f7a4d", va="top")
    for c in ("compute", "embodied"):
        pts = [j for j in jobs if j["chain"] == c]
        ax.scatter([float(j["fm_risk"]) + JITTER.get(j["id"], 0) for j in pts], [float(j["gap_score"]) for j in pts],
                   s=70, color=CHAIN_COLOR[c], edgecolor="white", linewidth=1.5, zorder=3,
                   label=CHAIN_NAME[c])
        for j in pts:
            dx, dy, ha = OFFSETS.get(j["id"], (8, 2, "left"))
            ax.annotate(j["name_zh"], (float(j["fm_risk"]) + JITTER.get(j["id"], 0),
                                       float(j["gap_score"])),
                        xytext=(dx, dy), textcoords="offset points", fontsize=8.5, color=INK,
                        ha=ha, va="center", zorder=4)
    ax.set_xlim(0.5, 5.2)
    ax.set_ylim(1.5, 5.45)
    ax.set_xlabel("被基础模型替代 / 行业收敛的风险（1 低 → 5 高）", fontsize=10)
    ax.set_ylabel("未来 2–3 年的供需缺口（1 小 → 5 大）", fontsize=10)
    ax.grid(color=GRID, lw=0.6)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.legend(loc="lower left", frameon=False, fontsize=9)
    ax.set_title("岗位方向：缺口 × 被替代风险", loc="left", fontsize=13, color=INK, pad=22)
    ax.text(0, 1.02, "评分是基于公开资料的判断（证据等级见 data/jobs.csv），供参考，不是结论",
            transform=ax.transAxes, fontsize=8.5, color=INK2)
    fig.tight_layout()
    fig.savefig(OUT / "jobs_matrix.png")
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
    jobs_matrix()
    h100_rent()
    print("图表已生成：", ", ".join(p.name for p in sorted(OUT.glob("*.png"))))

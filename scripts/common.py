"""公共工具：读数据、设置中文字体。"""
import csv
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
PERIODS = ["2025H2", "2026H1", "2026H2", "2027H1", "2027H2", "2028H1", "2028H2"]
CURRENT_PERIOD = "2026H2"

# 浅色主题配色（dataviz 参考调色板）
INK = "#0b0b0b"
INK2 = "#52514e"
GRID = "#e3e5e8"
SURFACE = "#fcfcfb"
CHAIN_COLOR = {"compute": "#2a78d6", "embodied": "#eb6834"}
CHAIN_NAME = {"compute": "AI 算力链", "embodied": "具身智能链"}
# 缺口等级：-2 过剩风险 … +2 严重短缺（蓝↔红，中间灰）
LEVEL_COLOR = {-2: "#256abf", -1: "#9ec5f4", 0: "#f0efec", 1: "#f4a7a3", 2: "#d64545"}
LEVEL_LABEL = {-2: "过剩", -1: "宽松", 0: "平衡", 1: "偏紧", 2: "短缺"}


def read_csv(name):
    with open(DATA / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def read_nodes():
    with open(DATA / "nodes.yaml", encoding="utf-8") as f:
        return yaml.safe_load(f)["nodes"]


def setup_font():
    import matplotlib
    from matplotlib import font_manager

    wanted = ["Noto Sans CJK SC", "Source Han Sans SC", "PingFang SC",
              "Microsoft YaHei", "WenQuanYi Zen Hei"]
    have = {f.name for f in font_manager.fontManager.ttflist}
    fam = [w for w in wanted if w in have] or ["DejaVu Sans"]
    matplotlib.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": fam + ["DejaVu Sans"],
        "axes.unicode_minus": False,
        "figure.facecolor": SURFACE,
        "axes.facecolor": SURFACE,
        "savefig.facecolor": SURFACE,
        "axes.edgecolor": GRID,
        "axes.labelcolor": INK2,
        "xtick.color": INK2,
        "ytick.color": INK2,
        "text.color": INK,
    })

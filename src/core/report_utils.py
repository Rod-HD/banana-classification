"""Tiện ích ghi bảng kết quả (markdown, json) và thiết lập hình vẽ."""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib
import numpy as np
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from ..config import RESULTS_DIR

plt.rcParams.update({"figure.dpi": 110, "axes.grid": True, "grid.alpha": 0.3, "font.size": 10})


def md_table(rows: list[dict], cols: list[str] | None = None) -> str:
    cols = cols or list(rows[0].keys())
    lines = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for r in rows:
        lines.append("| " + " | ".join(str(r.get(c, "")) for c in cols) + " |")
    return "\n".join(lines) + "\n"


def exp_dir(name: str) -> Path:
    d = RESULTS_DIR / name
    d.mkdir(parents=True, exist_ok=True)
    return d


def save_json(path, obj):
    Path(path).write_text(json.dumps(obj, indent=2, ensure_ascii=False, default=float))


def save_table(exp: str, rows: list[dict], name: str = "table", cols=None, title: str = "") -> str:
    """Ghi results/<exp>/<name>.md và trả về chuỗi markdown."""
    md = (f"### {title}\n\n" if title else "") + md_table(rows, cols)
    (exp_dir(exp) / f"{name}.md").write_text(md)
    return md


def posix(path) -> str:
    """Đường dẫn viết bằng dấu / trên mọi hệ điều hành, để bảng kết quả không đổi theo máy chạy."""
    return str(path).replace(chr(92), "/")


def pm(mean, std, d=4):
    return f"{mean:.{d}f} ± {std:.{d}f}"


def bar_groups(ax, labels, series, ylabel, title, ylim=None, fmt="{:.3f}"):
    """Biểu đồ cột theo nhóm; nhãn giá trị đặt phía trên thanh sai số, chú giải nằm ngoài vùng vẽ."""
    x = np.arange(len(labels)); w = 0.8 / len(series)
    top = max(max(np.add(m, s)) for m, s in series.values())
    span = (ylim[1] - ylim[0]) if ylim else max(top, 1e-6)
    for k, (name, (m, s)) in enumerate(series.items()):
        xs = x + (k - (len(series) - 1) / 2) * w
        ax.bar(xs, m, w, yerr=s, capsize=2, label=name)
        for xi, v, e in zip(xs, m, s):
            ax.text(xi, max(v, 0) + e + 0.015 * span, fmt.format(v), ha="center", va="bottom", fontsize=7, rotation=90)
    ax.set_xticks(x); ax.set_xticklabels(labels, fontsize=8)
    ax.set_ylabel(ylabel); ax.set_title(title)
    if ylim:
        ax.set_ylim(*ylim)
    else:
        ax.set_ylim(top=top + 0.16 * span)
    ax.legend(fontsize=8, loc="upper left", bbox_to_anchor=(1.0, 1.0))

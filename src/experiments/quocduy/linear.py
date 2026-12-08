"""Bộ phân lớp tuyến tính (Logistic Regression): P5 (thời gian huấn luyện/dự đoán) và P6 (tuyến tính so với KNN).

    python -m src.experiments.quocduy.linear"""
from __future__ import annotations

import argparse

import matplotlib.pyplot as plt
import numpy as np

from ...config import FIG_DIR
from ...core.experiment import FEATS, experiment, exps, register, run, strip, summary_row
from ...core.report_utils import exp_dir, pm, save_json, save_table


@experiment("P6", "Tuyến tính so với KNN", cli="P6")
@experiment("P5", "Thời gian huấn luyện/dự đoán")
def p5_p6():
    rows5, rows6, srows, raw = [], [], [], {}
    for f, fname in FEATS:
        row6 = {"Đặc trưng": fname}
        for c, cname in [("knn", "KNN (k=5)"), ("logreg", "Logistic Regression")]:
            r = run(f, c)
            raw[f"{f}|{c}"] = strip(r)
            rows5.append({"Đặc trưng": fname, "Bộ phân lớp": cname,
                          "Huấn luyện 1680 ảnh (ms)": f"{1000 * r['fit_time_s']:.1f}",
                          "Dự đoán 420 ảnh (ms)": f"{1000 * r['predict_time_s']:.1f}",
                          "Dự đoán (ms/ảnh)": f"{r['predict_ms_per_image']:.4f}",
                          "Macro-F1": pm(r["macro_f1"], r["macro_f1_std"])})
            row6[cname] = pm(r["macro_f1"], r["macro_f1_std"])
            srows.append(summary_row("P5", f"{f} + {c}", r))
        k, l = raw[f"{f}|knn"], raw[f"{f}|logreg"]
        row6["LogReg − KNN"] = f"{l['macro_f1'] - k['macro_f1']:+.3f}"
        rows6.append(row6)
    save_json(exp_dir("P5") / "metrics.json", raw); register("P5", srows)
    save_json(exp_dir("P6") / "metrics.json", raw); register("P6", [])
    print(save_table("P5", rows5,
                     title="P5: Thời gian huấn luyện và dự đoán (trung bình mỗi fold, đặc trưng đã rút sẵn)"))
    print(save_table("P6", rows6,
                     title="P6: Bộ phân lớp tuyến tính so với KNN theo số chiều của đặc trưng; macro-F1 5-fold"))
    fig, axes = plt.subplots(1, 2, figsize=(11, 3.8))
    x = np.arange(3); w = 0.38
    for j, (c, cname) in enumerate([("knn", "KNN (k=5)"), ("logreg", "LogReg")]):
        axes[0].bar(x + (j - 0.5) * w, [1000 * raw[f"{f}|{c}"]["fit_time_s"] for f, _ in FEATS], w, label=cname)
        axes[1].bar(x + (j - 0.5) * w, [1000 * raw[f"{f}|{c}"]["predict_time_s"] for f, _ in FEATS], w, label=cname)
    for ax, t in zip(axes, ["Huấn luyện 1680 ảnh (ms)", "Dự đoán 420 ảnh (ms)"]):
        ax.set_yscale("log")
        ax.set_xticks(x)
        ax.set_xticklabels(["Moment (9)", "Hist HSV (512)", "HOG (3780)"])
        ax.set_title("P5: " + t)
        ax.legend(fontsize=8)
    fig.tight_layout(); fig.savefig(FIG_DIR / "P5_time.png", dpi=130); plt.close(fig)
    fig, ax = plt.subplots(figsize=(6.5, 3.8))
    for j, (c, cname) in enumerate([("knn", "KNN (k=5)"), ("logreg", "Logistic Regression")]):
        m = [raw[f"{f}|{c}"]["macro_f1"] for f, _ in FEATS]; s = [raw[f"{f}|{c}"]["macro_f1_std"] for f, _ in FEATS]
        ax.bar(x + (j - 0.5) * 0.38, m, 0.38, yerr=s, capsize=3, label=cname)
        for xi, v in zip(x + (j - 0.5) * 0.38, m):
            ax.text(xi, v + 0.012, f"{v:.3f}", ha="center", fontsize=8)
    ax.set_xticks(x); ax.set_xticklabels(["Moment (9 chiều)", "Hist HSV (512)", "HOG (3780)"]); ax.set_ylim(0.85, 1.03)
    ax.set_ylabel("Macro-F1 (5-fold)"); ax.set_title("P6: KNN so với bộ phân lớp tuyến tính"); ax.legend(fontsize=8)
    fig.tight_layout(); fig.savefig(FIG_DIR / "P6_linear_vs_knn.png", dpi=130); plt.close(fig)


EXPS = exps(__name__)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", choices=list(EXPS) + ["P6"], nargs="*")
    args = ap.parse_args()
    for k in dict.fromkeys("P5" if k == "P6" else k for k in (args.only or EXPS)):
        print(f"===== {k} =====", flush=True)
        EXPS[k]()


if __name__ == "__main__":
    main()

"""Thí nghiệm toán tử cạnh C1 (mục 6.3 của kế hoạch). 5-fold CV trên train+val; phép biến đổi chỉ áp lên fold giữ lại.

    python -m src.experiments.thaiduy.edge
"""
from __future__ import annotations

import argparse

import matplotlib.pyplot as plt
import numpy as np

from ...config import FIG_DIR
from ...core.experiment import CLF_NAME, CLFS, dev_features, experiment, exps, register, run, strip, summary_row
from ...core.report_utils import exp_dir, pm, save_json, save_table

OPS = [("roberts", "Roberts (2×2)"), ("prewitt", "Prewitt (3×3)"), ("sobel", "Sobel (3×3)"),
       ("laplacian", "Laplacian (bậc hai)")]
NOISES = ["noise2", "noise5", "noise10", "noise20"]


@experiment("C1", "Toán tử cạnh và nhiễu")
def c1():
    rows, srows, raw = [], [], {}
    for op, oname in OPS:
        for c in CLFS:
            r = run("edge", c, variants=NOISES, fparams={"op": op})
            raw[f"{op}+{c}"] = strip(r); v = r["variants"]
            rows.append(dict({"Toán tử": oname, "Bộ phân lớp": CLF_NAME[c],
                              "Ảnh gốc": pm(r["macro_f1"], r["macro_f1_std"])},
                             **{f"Sụt σ={n[5:]}": f"{v[n]['drop_macro_f1']:+.3f} ± {v[n]['drop_macro_f1_std']:.3f}"
                                for n in NOISES}))
            srows += [summary_row("C1", f"edge[{op}] + {c}", r)] + [summary_row("C1", f"edge[{op}] + {c}", r, n)
                                                                    for n in NOISES]
    # Mức thay đổi của chính vector đặc trưng: ||f(ảnh nhiễu) − f(ảnh gốc)|| / ||f(ảnh gốc)||, trung bình trên train+val
    rel = []
    for op, oname in OPS:
        X = dev_features("edge", op=op); row = {"Toán tử": oname}
        for n in NOISES:
            Xn = dev_features("edge", n, op=op)
            row[f"σ={n[5:]}"] = f"{float((np.linalg.norm(Xn - X, axis=1) / np.linalg.norm(X, axis=1)).mean()):.2f}"
        raw[f"{op}|relative_change"] = row; rel.append(row)
    save_json(exp_dir("C1") / "metrics.json", raw); register("C1", srows)
    print(save_table("C1", rows,
                     title="C1: Vector cạnh (512 chiều) theo toán tử; nhiễu Gauss trên ảnh chấm; macro-F1 5-fold"))
    print(save_table("C1", rel, "table_feature_change", title=("C1: Thay đổi tương đối của vector đặc trưng khi thêm "
                                                               "nhiễu (‖f(nhiễu) − f(gốc)‖ / ‖f(gốc)‖)")))
    fig, axes = plt.subplots(1, 2, figsize=(11, 3.8), sharey=True)
    sig = [0, 2, 5, 10, 20]
    for ax, c in zip(axes, CLFS):
        for op, oname in OPS:
            r = raw[f"{op}+{c}"]
            m = [r["macro_f1"]] + [r["variants"][n]["macro_f1"] for n in NOISES]
            s = [r["macro_f1_std"]] + [r["variants"][n]["macro_f1_std"] for n in NOISES]
            ax.errorbar(sig, m, yerr=s, marker="o", capsize=3, label=oname)
        ax.set_xticks(sig); ax.set_xlabel("Độ lệch chuẩn nhiễu Gauss σ"); ax.set_title(f"C1: {CLF_NAME[c]}")
    axes[0].set_ylabel("Macro-F1 (5-fold)"); axes[1].legend(fontsize=8)
    fig.tight_layout(); fig.savefig(FIG_DIR / "C1_edge_noise.png", dpi=130); plt.close(fig)


EXPS = exps(__name__)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", choices=list(EXPS), nargs="*")
    args = ap.parse_args()
    for k in (args.only or EXPS):
        print(f"===== {k} =====", flush=True)
        EXPS[k]()


if __name__ == "__main__":
    main()

"""L1 trên họ HOG và ghép (ghi results/L1/records/{hog,ghep}.json; họ cạnh ở src.experiments.thaiduy.edge_grid)
và L3 (chọn theo CV hay theo test).

    python -m src.experiments.quocduy.grid --only L1-hinh L3"""
from __future__ import annotations

import argparse

import numpy as np
from scipy.stats import spearmanr

from ...config import FIG_DIR
from ...core.experiment import experiment
from ...core.report_utils import exp_dir, plt, save_json, save_table
from ..chung.grid import CLF_NAME, FAMILY_FILE, L1_FAMILIES, best, l1, load_l1


@experiment("L1-hinh", "L1: lưới đầy đủ trên họ HOG, ghép",
            outputs=tuple(f"results/L1/records/{FAMILY_FILE[f]}.json" for f in L1_FAMILIES["L1-hinh"]))
def l1_hinh(n_jobs: int = -2):
    return l1(n_jobs, L1_FAMILIES["L1-hinh"])


@experiment("L3", "L3: chọn cấu hình theo CV hay theo test")
def l3(recs):
    """Chọn cấu hình theo CV hay theo test: mức lạc quan của cách chọn theo test."""
    rows = []
    for g in ("màu", "cạnh", "HOG", "ghép", "tất cả"):
        rs = [r for r in recs if g in ("tất cả", r["family"])]
        bc, bt = best(rs), best(rs, "test_macro_f1")
        rho = spearmanr([r["macro_f1"] for r in rs], [r["test_macro_f1"] for r in rs]).statistic
        rows.append({"Nhóm": g, "Số cấu hình": len(rs),
                     "Chọn theo CV": f"{bc['feature']} + {CLF_NAME[bc['clf']]} {bc['config']}",
                     "CV của nó": f"{bc['macro_f1']:.4f}",
                     "Test của nó": f"{bc['test_macro_f1']:.4f}",
                     "Chọn theo test": f"{bt['feature']} + {CLF_NAME[bt['clf']]} {bt['config']}",
                     "CV": f"{bt['macro_f1']:.4f}",
                     "Test": f"{bt['test_macro_f1']:.4f}",
                     "Mức lạc quan (test chọn theo test - test chọn theo CV)":
                         f"{bt['test_macro_f1'] - bc['test_macro_f1']:+.4f}",
                     "Số cấu hình có test cao hơn cấu hình chọn theo CV": sum(r["test_macro_f1"] > bc["test_macro_f1"]
                                                                              for r in rs),
                     "Tương quan hạng CV và test (Spearman)": f"{rho:.4f}"})
    print(save_table("L3", rows, title="L3: chọn cấu hình theo 5-fold CV hay theo tập test (macro-F1)"))
    short = {"Nhóm": "Nhóm", "Số cấu hình": "Số cấu hình", "CV của nó": "CV của cấu hình chọn theo CV",
             "Test của nó": "Test của cấu hình chọn theo CV", "Test": "Test cao nhất trong nhóm (chọn theo test)",
             "Mức lạc quan (test chọn theo test - test chọn theo CV)": "Mức lạc quan",
             "Số cấu hình có test cao hơn cấu hình chọn theo CV": "Số cấu hình có test cao hơn",
             "Tương quan hạng CV và test (Spearman)": "Tương quan hạng CV và test (Spearman)"}
    save_table("L3", [{new: r[old] for old, new in short.items()} for r in rows], "table_short",
               title="L3: mức lạc quan nếu chọn cấu hình theo tập test (macro-F1); bản rút gọn của table.md")
    d = np.array([r["test_macro_f1"] - r["macro_f1"] for r in recs])
    save_json(exp_dir("L3") / "metrics.json",
              {"rows": rows, "n_configs": len(recs), "mean_test_minus_cv": float(d.mean()),
               "std_test_minus_cv": float(d.std()),
                                                "n_perfect_on_test": int(sum(r["test_errors"] == 0 for r in recs))})
    fig, ax = plt.subplots(figsize=(5.6, 5))
    for fam, col in [("màu", "tab:orange"), ("cạnh", "tab:blue"), ("HOG", "tab:green"), ("ghép", "tab:purple")]:
        rs = [r for r in recs if r["family"] == fam]
        ax.scatter([r["macro_f1"] for r in rs], [r["test_macro_f1"] for r in rs], s=7, alpha=0.5, color=col,
                   label=f"{fam} ({len(rs)})")
    lo = min(min(r["macro_f1"], r["test_macro_f1"]) for r in recs)
    ax.plot([lo, 1], [lo, 1], "k--", lw=0.8)
    ax.set_xlabel("Macro-F1, 5-fold CV trên train+val")
    ax.set_ylabel("Macro-F1 trên test")
    ax.set_title(f"L3: CV so với test của {len(recs)} cấu hình"); ax.legend(title="Họ đặc trưng")
    fig.tight_layout(); fig.savefig(FIG_DIR / "L3_cv_vs_test.png", dpi=150); plt.close(fig)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", nargs="+", default=["L1-hinh", "L3"], choices=["L1-hinh", "L3"])
    ap.add_argument("--jobs", type=int, default=-2, help="số tiến trình song song (mặc định: mọi nhân trừ một)")
    a = ap.parse_args()
    if "L1-hinh" in a.only:
        l1(a.jobs, L1_FAMILIES["L1-hinh"])
    if "L3" in a.only:
        l3(load_l1())


if __name__ == "__main__":
    main()

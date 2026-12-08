"""I1: Accuracy so với macro-F1 và recall từng lớp trên dữ liệu lệch lớp (độ đo của T4).
Mô hình truyền thống chấm out-of-fold 5-fold CV trên train+val;
CNN (a_lenet, a_vgg16) đọc kết quả val trong results/cnn/.

    python -m src.experiments.quocduy.imbalance
"""
from __future__ import annotations

import argparse
import json

import matplotlib.pyplot as plt
import numpy as np

from ...core.cv import cv_eval
from ...models.traditional import make_clf
from ...config import CLASS_NAMES, FIG_DIR, RESULTS_DIR
from ...core.experiment import dev_features, dev_set, experiment, exps, register
from ...core.metrics import compute_metrics
from ...core.report_utils import exp_dir, save_json, save_table
from ...models.traditional import build_clf, features_all

SHORT = [c.replace(" Kola", "") for c in CLASS_NAMES]


@experiment("I1", "Accuracy và macro-F1")
def i1():
    ids, y = dev_set()
    sel = json.loads((RESULTS_DIR / "select_traditional" / "selected.json").read_text())
    entries = []
    maj = np.full(len(y), np.bincount(y).argmax())
    entries.append(("Luôn đoán lớp đông nhất (Champa Kola)", "train+val", compute_metrics(y, maj)))
    weak = [("HOG 64×128 + KNN k=31", "hog", {}, "knn", {"n_neighbors": 31}),
            ("Hist HSV + KNN k=31", "hsv_hist", {}, "knn", {"n_neighbors": 31}),
            ("Moment màu + LogReg", "moments", {}, "logreg", {}), ("Cạnh Sobel + LogReg", "edge", {}, "logreg", {})]
    for name, f, fp, c, cp in weak:
        r = cv_eval(dev_features(f, **fp), y, lambda: make_clf(c, **cp))
        entries.append((name, "out-of-fold 5-fold", compute_metrics(y, r["oof_pred"])))
    for key in ("trad_edge", "trad_hog", "trad_color", "trad_fusion"):
        cfg = sel[key]; X, dims = features_all(cfg)
        r = cv_eval(X[ids], y, lambda: build_clf(cfg, dims))
        entries.append((cfg["name"], "out-of-fold 5-fold", compute_metrics(y, r["oof_pred"])))
    from ...models.cnn.runs import A_RUNS, final_run, meta
    for run in ["a_lenet_frac25", *(final_run(m) for m in A_RUNS)]:
        m = meta(run)
        if m:
            entries.append((f"CNN {run}", "val", m))
    rows, raw = [], {}
    for name, ev, m in entries:
        rc = [m["per_class"][c]["recall"] for c in CLASS_NAMES]
        raw[name] = {"eval": ev, "accuracy": m["accuracy"], "macro_f1": m["macro_f1"], "recall": rc}
        rows.append(dict({"Mô hình": name, "Chấm trên": ev,
                          "Accuracy": f"{m['accuracy']:.3f}", "Macro-F1": f"{m['macro_f1']:.3f}",
                          "Accuracy − Macro-F1": f"{m['accuracy'] - m['macro_f1']:+.3f}"},
                         **{f"Recall {s}": f"{r:.3f}" for s, r in zip(SHORT, rc)},
                         **{"Recall thấp nhất": f"{min(rc):.3f} ({SHORT[int(np.argmin(rc))]})"}))
    save_json(exp_dir("I1") / "metrics.json", raw); register("I1", [])
    print(save_table("I1", rows,
                     title="I1: Accuracy so với macro-F1 và recall từng lớp"))
    fig, ax = plt.subplots(figsize=(7, 4.5))
    a = [raw[n]["accuracy"] for n in raw]
    f = [raw[n]["macro_f1"] for n in raw]
    mn = [min(raw[n]["recall"]) for n in raw]
    ax.scatter(a, f, label="Macro-F1", marker="o")
    ax.scatter(a, mn, label="Recall của lớp kém nhất", marker="x", color="tab:red")
    lo = min(min(a), min(mn)) - 0.02
    ax.plot([lo, 1], [lo, 1], color="gray", lw=1, ls="--", label="bằng Accuracy")
    ax.set_xlabel("Accuracy")
    ax.set_ylabel("Chỉ số")
    ax.set_title("I1: Accuracy che khuất lớp bị nhận kém")
    ax.legend(fontsize=8)
    fig.tight_layout(); fig.savefig(FIG_DIR / "I1_accuracy_vs_macro_f1.png", dpi=130); plt.close(fig)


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

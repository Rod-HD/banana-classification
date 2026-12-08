"""Đánh giá cuối trên tập test cho 6 mô hình đã chốt, và phân tích lỗi.

Nhóm truyền thống: 4 cấu hình trong results/select_traditional/selected.json, học trên train+val.
CNN: a_lenet, a_vgg16 (biến thể chốt, models.cnn.runs.final_run), học trên train. Tập test (371 ảnh) chỉ dùng ở đây.

    python -m src.experiments.chung.final_eval
    python -m src.experiments.chung.final_eval --tables  # chỉ dựng lại bảng và hình từ kết quả đã lưu, không chấm lại
Kết quả: results/final/<tên>/ (metrics.json, classification_report.txt, confusion_matrix.png),
results/final/table.md, results/final/errors.csv, results/final/test_predictions.npz,
results/final/test_probs.npz (xác suất test, khóa <mô hình> và <mô hình>__config là tên cấu hình/biến thể),
hình results/figures/final_*.png.
"""
from __future__ import annotations

import argparse
import json
import os
import time

os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.metrics import accuracy_score, f1_score

from ...config import CLASS_NAMES, FIG_DIR, RESULTS_DIR, SEED
from ...core.data import dev_and_test, list_images, load_all_images
from ...core.metrics import save_result
from ...core.report_utils import exp_dir, pm, posix, save_json, save_table
from ...core.experiment import experiment
from ...models.traditional import build_clf, features_all
from ...params import BOOTSTRAP_N

GROUP = {"trad_color": "Truyền thống (màu)", "trad_edge": "Truyền thống (cạnh)", "trad_hog": "Truyền thống (HOG)",
         "trad_fusion": "Truyền thống (ghép)"}
DEV_LABEL = "Macro-F1 lúc chọn (5-fold CV hoặc val)"
TITLE = "Đánh giá cuối trên tập test (371 ảnh; mỗi ảnh sai tương ứng 0.27% accuracy)"


def dev_score(key: str, m: dict, sel: dict) -> str:
    """Điểm lúc chọn, 4 chữ số: CV ± ĐLC (results/select_traditional/selected.json) hoặc trung bình 3 seed val (L13/L14) của CNN."""
    from ...models.cnn.runs import FINAL_FROM
    if key in GROUP:
        return pm(sel[key]["cv_macro_f1"], sel[key]["cv_macro_f1_std"])
    for code in FINAL_FROM:                      # cùng thứ tự với final_run: ô chọn theo trung bình 3 seed
        f = RESULTS_DIR / code / "metrics.json"
        c = json.loads(f.read_text(encoding="utf-8")).get(key, {}) if f.exists() else {}
        if c.get("pick") == m["run"] and "val_macro_f1_mean" in c:
            return pm(c["val_macro_f1_mean"], c["val_macro_f1_std"]) + " (TB 3 seed val)"
    raise ValueError(f"không có trung bình 3 seed val cho {m['run']}")


def table_row(m: dict, dev: str) -> dict:
    """Một dòng của results/final/table.md từ metrics.json của mô hình."""
    rc = [m["per_class"][c]["recall"] for c in CLASS_NAMES]; ci_f = m["macro_f1_ci95"]
    return {"Nhóm": m["group"], "Mô hình": m["config"], "Macro-F1 test": f"{m['macro_f1']:.4f}",
            "KTC 95% (bootstrap)": f"[{ci_f[0]:.4f}; {ci_f[1]:.4f}]",
            "Accuracy test": f"{m['accuracy']:.4f}", "Số ảnh sai / 371": m["n_errors"],
            "Recall thấp nhất": f"{min(rc):.4f} ({CLASS_NAMES[int(np.argmin(rc))].replace(' Kola', '')})",
            DEV_LABEL: dev}


def near_dup_table(preds: dict, yte, ite, idev, bk: list):
    """results/final/table_near_duplicates.md: accuracy trên ảnh test có / không có ảnh gần trùng (pHash)
    trong train+val."""
    from .split_data import phash_dist
    D = phash_dist()
    dup_rows = []
    for th in (2, 4):
        near = (D[np.ix_(ite, idev)] <= th).any(1)
        for k in bk:
            ok = preds[k] == yte
            dup_rows.append({"Ngưỡng Hamming": f"≤ {th}", "Mô hình": k,
                             "Ảnh test có ảnh gần trùng trong train+val": int(near.sum()),
                             "Accuracy trên nhóm đó": f"{ok[near].mean():.4f}" if near.any() else "-",
                             "Ảnh test không có": int((~near).sum()),
                             "Accuracy trên nhóm không có": f"{ok[~near].mean():.4f}"})
    print(save_table("final", dup_rows, "table_near_duplicates",
                     title="Accuracy trên test tách theo việc có ảnh gần trùng (pHash) trong tập huấn luyện"))


def tables():
    """--tables: dựng lại results/final/table.md và hình final_test_macro_f1.png từ results/final/<mô hình>/metrics.json
    (thứ tự của summary.json), table_near_duplicates.md từ test_predictions.npz (mô hình tốt nhất mỗi nhóm theo
    summary.json), không chấm lại."""
    out = RESULTS_DIR / "final"
    sel = json.loads((RESULTS_DIR / "select_traditional" / "selected.json").read_text())
    summ = json.loads((out / "summary.json").read_text())
    rows = []
    for k in summ["models"]:
        m = json.loads((out / k / "metrics.json").read_text())
        rows.append(table_row(m, dev_score(k, m, sel)))
    print(save_table("final", rows, title=TITLE))
    z = np.load(out / "test_predictions.npz")
    dev, te = dev_and_test()
    assert (np.array_equal(z["idx"], te["idx"].values)
            and np.array_equal(z["y"], te["label_id"].values)), "test_predictions.npz khác tập test hiện tại"
    near_dup_table({k: z[k] for k in z.files}, z["y"], z["idx"], dev["idx"].values,
                   list(summ["best_per_group"].values()))
    fig_macro_f1(out, summ["models"])


def fig_macro_f1(out, keys: list):
    """results/figures/final_test_macro_f1.png: macro-F1 test kèm KTC 95% từ results/final/<mô hình>/metrics.json."""
    fig, ax = plt.subplots(figsize=(9, 4))
    ms = [json.loads((out / k / "metrics.json").read_text()) for k in keys]
    f = [m["macro_f1"] for m in ms]
    lo = [m["macro_f1"] - m["macro_f1_ci95"][0] for m in ms]
    hi = [m["macro_f1_ci95"][1] - m["macro_f1"] for m in ms]
    col = ["tab:green" if k.startswith("trad") else "tab:blue" for k in keys]
    ax.bar(range(len(keys)), f, yerr=[lo, hi], capsize=4, color=col)
    for i, v in enumerate(f):
        ax.text(i, v + hi[i] + 0.003, f"{v:.4f}", ha="center", fontsize=8)
    ax.set_xticks(range(len(keys))); ax.set_xticklabels(keys, rotation=20, fontsize=8); ax.set_ylim(min(f) - 0.06, 1.02)
    # tiêu đề hai dòng: một dòng dài bị cắt ở mép phải (hình 26 của báo cáo)
    ax.set_ylabel("Macro-F1 trên test")
    ax.set_title("Đánh giá cuối trên test (thanh: KTC 95%)\nxanh lá: truyền thống, xanh dương: CNN", fontsize=10)
    fig.tight_layout(); fig.savefig(FIG_DIR / "final_test_macro_f1.png", dpi=130); plt.close(fig)


def bootstrap_ci(y, p, n: int = BOOTSTRAP_N, seed: int = SEED):
    """Khoảng tin cậy 95% của macro-F1 và accuracy bằng bootstrap trên ảnh test."""
    rng = np.random.default_rng(seed); f, a = [], []
    for _ in range(n):
        i = rng.integers(0, len(y), len(y))
        f.append(f1_score(y[i], p[i], average="macro", labels=range(4), zero_division=0))
        a.append(accuracy_score(y[i], p[i]))
    return ([float(np.percentile(f, 2.5)), float(np.percentile(f, 97.5))],
            [float(np.percentile(a, 2.5)), float(np.percentile(a, 97.5))])


@experiment("final", "Đánh giá cuối trên test")
def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tables", action="store_true",
                    help="chỉ dựng lại results/final/table.md, table_near_duplicates.md, hình final_test_macro_f1.png "
                         "từ kết quả đã lưu (không chấm lại test)")
    if ap.parse_args(argv).tables:
        return tables()
    from ...models.cnn.runs import A_RUNS, final_run, meta
    from ...models.cnn.predict import Predictor
    dev, te = dev_and_test()
    idev, ydev, ite, yte = dev["idx"].values, dev["label_id"].values, te["idx"].values, te["label_id"].values
    out = exp_dir("final")
    sel = json.loads((RESULTS_DIR / "select_traditional" / "selected.json").read_text())
    preds, probs, names, rows, srows = {}, {}, {}, [], []

    def record(key, name, group, p, dev, dev_label, extra=None, proba=None):
        ci_f, ci_a = bootstrap_ci(yte, p)
        m = save_result(out / key, yte, p,
                        extra=dict({"config": name, "group": group, "eval_set": "test (371 ảnh)",
                                    "macro_f1_ci95": ci_f, "accuracy_ci95": ci_a,
                                    "n_errors": int((p != yte).sum()), "dev_score": dev,
                                    "dev_score_kind": dev_label}, **(extra or {})),
                        title=f"{name}, test")
        preds[key] = p
        if proba is not None:
            probs[key], names[key] = proba, name
        rows.append(dict(table_row(m, dev), _key=key))
        srows.append({"experiment": "final", "group": group, "config": name, "condition": "clean",
                      "eval_set": "test", "macro_f1": round(m["macro_f1"], 4),
                      "macro_f1_std": None, "accuracy": round(m["accuracy"], 4),
                      "macro_f1_ci95_low": round(ci_f[0], 4), "macro_f1_ci95_high": round(ci_f[1], 4)})
        print(rows[-1], flush=True)

    for key in ("trad_color", "trad_edge", "trad_hog", "trad_fusion"):
        cfg = sel[key]; X, dims = features_all(cfg)
        t0 = time.perf_counter(); clf = build_clf(cfg, dims).fit(X[idev], ydev); t_fit = time.perf_counter() - t0
        p = clf.predict(X[ite])
        proba = clf.predict_proba(X[ite]) if hasattr(clf, "predict_proba") else None
        record(key, cfg["name"], GROUP[key], p, pm(cfg["cv_macro_f1"], cfg["cv_macro_f1_std"]), DEV_LABEL,
               {"fit_time_s_train_plus_val": t_fit, "n_train": int(len(idev))}, proba)
    imgs_te = np.stack([load_all_images(256)[i] for i in ite])
    for model in A_RUNS:
        run = final_run(model)
        m = meta(run)
        proba = Predictor(run)(imgs_te)
        record(model, f"{model} (biến thể: {run})", "CNN", proba.argmax(1), dev_score(model, {"run": run}, sel),
               DEV_LABEL, {"run": run, "n_train": m["n_train"]}, proba)
    np.savez(out / "test_predictions.npz", idx=ite, y=yte, **{k: v for k, v in preds.items()})
    # xác suất test của mọi mô hình có predict_proba, kèm cấu hình/run để phát hiện file cũ khi biến thể chốt đổi
    np.savez(out / "test_probs.npz", idx=ite, y=yte, **probs, **{f"{k}__config": np.array(n) for k, n in names.items()})
    keys = [r.pop("_key") for r in rows]
    register_rows = srows
    from ...core.experiment import register
    register("final", register_rows)
    print(save_table("final", rows, title=TITLE))

    # --- so sánh từng cặp: số ảnh chỉ mô hình này sai / chỉ mô hình kia sai
    # Mô hình đại diện: truyền thống lấy `_best_overall` ghi lúc select_traditional; CNN chọn theo val. Không theo test.
    from ...models.cnn.runs import best_run
    fa = {final_run(m): m for m in A_RUNS}
    best = {"truyền thống": sel["_best_overall"], "CNN": fa[best_run(list(fa))]}
    pair_rows = []
    bk = list(best.values())
    for i in range(len(bk)):
        for j in range(i + 1, len(bk)):
            a, b = preds[bk[i]] != yte, preds[bk[j]] != yte
            pair_rows.append({"Mô hình 1": bk[i], "Mô hình 2": bk[j], "Cả hai sai": int((a & b).sum()),
                              "Chỉ mô hình 1 sai": int((a & ~b).sum()),
                              "Chỉ mô hình 2 sai": int((~a & b).sum()), "Cả hai đúng": int((~a & ~b).sum())})
    print(save_table("final", pair_rows, "table_pairs", title="So sánh mô hình tốt nhất của hai nhóm trên tập test"))

    near_dup_table(preds, yte, ite, idev, bk)

    # --- phân tích lỗi
    df = list_images().set_index("idx")
    err = []
    for k in keys:
        for j in np.where(preds[k] != yte)[0]:
            err.append({"model": k, "path": posix(df.loc[ite[j], "path"]), "true": CLASS_NAMES[yte[j]],
                        "pred": CLASS_NAMES[preds[k][j]],
                        "prob_pred": float(probs[k][j].max()) if k in probs else None,
                        "prob_true": float(probs[k][j][yte[j]]) if k in probs else None})
    err = pd.DataFrame(err); err.to_csv(out / "errors.csv", index=False)
    n_wrong = np.sum([preds[k] != yte for k in keys], axis=0)
    hard = [{"Ảnh": posix(df.loc[ite[j], "path"]), "Lớp đúng": CLASS_NAMES[yte[j]],
             "Số mô hình sai / %d" % len(keys): int(n_wrong[j]),
             "Các mô hình sai → lớp đoán": "; ".join(f"{k}→{CLASS_NAMES[preds[k][j]].replace(' Kola', '')}"
                                                      for k in keys if preds[k][j] != yte[j])}
            for j in np.argsort(-n_wrong) if n_wrong[j] >= 2]
    save_table("final", hard, "table_hard_images", title="Ảnh test bị từ 2 mô hình trở lên đoán sai")
    conf = {}
    for k in bk:
        cm = np.array(json.loads((out / k / "metrics.json").read_text())["confusion_matrix"])
        pairs = sorted([(cm[i, j], CLASS_NAMES[i], CLASS_NAMES[j])
                        for i in range(4) for j in range(4) if i != j and cm[i, j] > 0], reverse=True)
        conf[k] = [{"Mô hình": k, "Thực tế": a, "Đoán thành": b, "Số ảnh": int(n)} for n, a, b in pairs]
    save_table("final", [r for k in bk for r in conf[k]] or [{"Mô hình": "-"}], "table_confusions",
               title="Các cặp lớp bị nhầm của mô hình tốt nhất mỗi nhóm (test)")
    save_json(out / "summary.json", {"best_per_group": best, "n_test": int(len(yte)),
                                     "n_images_wrong_by_at_least_one_model": int((n_wrong > 0).sum()),
                                     "n_images_wrong_by_all_models": int((n_wrong == len(keys)).sum()),
                                     "models": keys})

    # hình: ảnh đoán sai của mô hình tốt nhất mỗi nhóm
    for g, k in best.items():
        w = np.where(preds[k] != yte)[0][:12]
        if len(w) == 0:
            continue
        cols = min(6, len(w)); rws = int(np.ceil(len(w) / cols))
        fig, axes = plt.subplots(rws, cols, figsize=(2.3 * cols, 2.7 * rws), squeeze=False)
        for ax in axes.ravel():
            ax.axis("off")
        for ax, j in zip(axes.ravel(), w):
            ax.imshow(imgs_te[j])
            pr = f" ({probs[k][j].max():.2f})" if k in probs else ""
            ax.set_title(f"đúng: {CLASS_NAMES[yte[j]].replace(' Kola', '')}\n"
                         f"đoán: {CLASS_NAMES[preds[k][j]].replace(' Kola', '')}{pr}", fontsize=8)
        fig.suptitle(f"Ảnh test bị đoán sai: {k} ({int((preds[k] != yte).sum())} ảnh sai / 371)", fontsize=10)
        fig.tight_layout(); fig.savefig(FIG_DIR / f"final_errors_{k}.png", dpi=110); plt.close(fig)
    # hình: macro-F1 test kèm khoảng tin cậy
    fig_macro_f1(out, keys)


if __name__ == "__main__":
    main()

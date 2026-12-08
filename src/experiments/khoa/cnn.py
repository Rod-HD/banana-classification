"""Thí nghiệm CNN của Nguyễn Anh Khoa (phần 3): N1 (số tham số), N2 (lượng dữ liệu), N7 (embedding), N8 (độ bền).
Đọc kết quả các lần huấn luyện trong results/cnn/ (tạo bởi src.models.cnn.train) và chạy các phép đo bổ sung.
Hai CNN: a_lenet (kiểu LeNet-5, học từ đầu) và a_vgg16 (VGG16 ImageNet đóng băng + phần đầu).

    python -m src.experiments.khoa.cnn --only N2 N7      # sau khi huấn luyện
    python -m src.experiments.khoa.cnn                   # chạy tất cả
"""
from __future__ import annotations

import argparse
import json
import os

os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")
import matplotlib.pyplot as plt
import numpy as np
from sklearn.metrics import accuracy_score, f1_score

from ...models.cnn.runs import A_RUNS, LABEL, final_run, meta, srow
from ...config import CACHE_DIR, FIG_DIR, RESULTS_DIR
from ...core.data import load_split
from ...core.experiment import experiment, exps, register
from ...core.report_utils import exp_dir, save_json, save_table
from ...core.transforms import transformed_images
from ...models.traditional import build_clf, features_all, features_of_images, make_clf


# ---------------------------------------------------------------- N1
@experiment("N1", "Số tham số")
def n1():
    from ...models.cnn import models as M

    def conv(name, F, C, K):
        return name, f"({F}×{F}×{C}+1)×{K}", (F * F * C + 1) * K

    def fc(name, n_in, n_out):
        return name, f"({n_in}+1)×{n_out}", (n_in + 1) * n_out

    def flat(size, k2):
        s = ((size - 4) // 2 - 4) // 2
        return s, s * s * k2

    out, raw = [], {}
    size_l = meta(final_run("a_lenet"))["input_size"]   # kích thước ảnh của biến thể chốt (128)
    for mname, build, size in [("a_lenet", M.a_lenet, size_l)]:
        model = build(size)
        k2 = 16
        s, n_flat = flat(size, k2)
        spec = [conv("conv1", 5, 3, 6), conv("conv2", 5, 6, 16), fc("fc1", n_flat, 120), fc("fc2", 120, 84),
                fc("softmax", 84, 4)]
        rows, total = [], 0
        for lname, formula, val in spec:
            keras_val = model.get_layer(lname).count_params(); total += val
            note = f"Flatten: {s}×{s}×{k2} = {n_flat}" if lname == "fc1" else ""
            rows.append({"Mô hình": mname, "Lớp": lname, "Công thức": formula, "Tính tay": val,
                         "model.summary()": keras_val,
                         "Khớp": "có" if val == keras_val else "KHÔNG", "Ghi chú": note})
        rows.append({"Mô hình": mname, "Lớp": "Tổng", "Công thức": "", "Tính tay": total,
                     "model.summary()": model.count_params(),
                     "Khớp": "có" if total == model.count_params() else "KHÔNG", "Ghi chú": f"đầu vào {size}×{size}×3"})
        out += rows; raw[mname] = rows
    base = M.vgg16_features()
    head = M.a_vgg16_head()
    pc = {"a_lenet": M.count_params(M.a_lenet(size_l)),
          "a_vgg16": {"total": base.count_params() + head.count_params(), "trainable": head.count_params(),
                      "non_trainable": base.count_params()}}
    totals = [{"Mô hình": k, "Tổng số tham số": v["total"], "Tham số được huấn luyện": v["trainable"]}
              for k, v in pc.items()]
    raw["totals"] = pc
    save_json(exp_dir("N1") / "metrics.json", raw); register("N1", [])
    print(save_table("N1", out, title="N1: Số tham số từng lớp: tính tay theo công thức so với Keras"))
    print(save_table("N1", totals, "table_totals", title="N1: Tổng số tham số của hai CNN"))
    fig, ax = plt.subplots(figsize=(5, 3.6))
    names = list(pc)
    vals = [pc[k]["total"] for k in names]
    ax.bar(names, vals, color="tab:blue")
    for i, v in enumerate(vals):
        ax.text(i, v * 1.15, f"{v / 1e6:.2f} triệu", ha="center", fontsize=8)
    ax.set_yscale("log"); ax.set_ylim(top=max(vals) * 4); ax.set_ylabel("Số tham số (thang log)")
    ax.set_title("N1: Tổng số tham số")
    ax.tick_params(axis="x", labelsize=8)
    fig.tight_layout(); fig.savefig(FIG_DIR / "N1_params.png", dpi=130); plt.close(fig)


# ---------------------------------------------------------------- N2
@experiment("N2", "Lượng dữ liệu")
def n2():
    rows, srows, raw = [], [], {}
    fig, ax = plt.subplots(figsize=(7, 4))
    for model in A_RUNS:
        pts = []
        for frac, suffix in [(0.25, "_frac25"), (0.5, "_frac50"), (1.0, "")]:
            m = meta(model + suffix)
            if m is None:
                continue
            pts.append((frac, m)); srows.append(srow("N2", model + suffix, m))
        if not pts:
            continue
        raw[model] = {str(f): {"n_train": m["n_train"], "macro_f1": m["macro_f1"], "accuracy": m["accuracy"]}
                      for f, m in pts}
        row = {"Mô hình": LABEL[model]}
        for f, m in pts:
            row[f"{int(f * 100)}% train ({m['n_train']} ảnh)"] = f"{m['macro_f1']:.3f}"
        if len(pts) == 3:
            row["Tăng từ 25% lên 100%"] = f"{pts[2][1]['macro_f1'] - pts[0][1]['macro_f1']:+.3f}"
        rows.append(row)
        ax.plot([m["n_train"] for _, m in pts], [m["macro_f1"] for _, m in pts], marker="o", label=LABEL[model])
        for _, m in pts:
            ax.annotate(f"{m['macro_f1']:.3f}", (m["n_train"], m["macro_f1"]), textcoords="offset points",
                        xytext=(0, 6), ha="center", fontsize=8)
    ax.set_xlabel("Số ảnh huấn luyện")
    ax.set_ylabel("Macro-F1 trên val (371 ảnh)")
    ax.set_title("N2: Đường cong học theo lượng dữ liệu")
    ax.legend(fontsize=8)
    fig.tight_layout(); fig.savefig(FIG_DIR / "N2_learning_curve.png", dpi=130); plt.close(fig)
    save_json(exp_dir("N2") / "metrics.json", raw); register("N2", srows)
    print(save_table("N2", rows, title="N2: Macro-F1 trên val theo tỉ lệ tập train được dùng"))


# ---------------------------------------------------------------- N7
@experiment("N7", "Embedding")
def n7():
    from ...models.cnn.predict import embedding_model
    from ...models.cnn.train import backbone_features, images_at
    tr, va = load_split("train"), load_split("val")
    itr, ytr, iva, yva = tr["idx"].values, tr["label_id"].values, va["idx"].values, va["label_id"].values
    X224 = images_at(224)

    def embed(run):
        f = CACHE_DIR / f"embedding_{run}.npy"
        if not f.exists():
            em = embedding_model(run)
            np.save(f, np.concatenate([
                em.predict(np.asarray(X224[a:a + 256]).astype(np.float32), batch_size=32, verbose=0)
                for a in range(0, len(X224), 256)]))
        return np.load(f)

    sel = json.loads((RESULTS_DIR / "select_traditional" / "selected.json").read_text())
    feats = []
    for name, parts in [("Hist HSV (8,8,8)", [["hsv_hist", {}]]), ("HOG 64×128", [["hog", {"size": [64, 128]}]])]:
        X, dims = features_all({"parts": parts}); feats.append((name, "thủ công", X, None))
    Xf, dimsf = features_all(sel["trad_fusion"])
    feats.append(("Hist H-S + HOG (ghép, chuẩn hóa từng phần)", "thủ công", Xf, dimsf))
    vg = np.asarray(backbone_features("a_vgg16")).mean((1, 2))
    feats.append(("VGG16 ImageNet, trung bình 7×7 (chưa học trên chuối)", "embedding", vg, None))
    feats.append(("a_vgg16, lớp Dense(256) áp chót", "embedding", embed(final_run("a_vgg16")), None))
    rows, raw, srows = [], {}, []
    for name, kind, X, dims in feats:
        row = {"Đặc trưng": name, "Loại": kind, "Số chiều": X.shape[1]}
        for c, cname in [("knn", "KNN (k=5)"), ("logreg", "LogReg")]:
            if dims:
                from ...models.traditional import fusion_clf
                clf = fusion_clf(c, dims, True, **({"C": 100.0} if c == "logreg" else {}))
            else:
                clf = make_clf(c)
            p = clf.fit(X[itr], ytr).predict(X[iva])
            f1, acc = f1_score(yva, p, average="macro"), accuracy_score(yva, p)
            row[cname] = f"{f1:.3f}"
            raw[f"{name}|{c}"] = {"macro_f1": float(f1), "accuracy": float(acc), "n_features": int(X.shape[1])}
            srows.append({"experiment": "N7", "group": kind, "config": f"{name} + {c}", "condition": "clean",
                          "eval_set": "val (học trên train)",
                          "macro_f1": round(float(f1), 4), "macro_f1_std": None, "accuracy": round(float(acc), 4),
                          "n_features": int(X.shape[1])})
        rows.append(row)
    save_json(exp_dir("N7") / "metrics.json", raw); register("N7", srows)
    print(save_table("N7", rows, title=("N7: Feature vector thủ công so với embedding của CNN: "
                                        "học trên train (1729 ảnh), macro-F1 trên val (371 ảnh)")))
    fig, ax = plt.subplots(figsize=(10, 4.2))
    y = np.arange(len(rows)); h = 0.38
    for j, cname in enumerate(["KNN (k=5)", "LogReg"]):
        v = [float(r[cname]) for r in rows]
        ax.barh(y + (j - 0.5) * h, v, h, label=cname)
        for yi, x in zip(y + (j - 0.5) * h, v):
            ax.text(x + 0.002, yi, f"{x:.3f}", va="center", fontsize=7)
    ax.set_yticks(y)
    ax.set_yticklabels([f"{r['Đặc trưng']}\n({r['Loại']}, {r['Số chiều']} chiều)" for r in rows], fontsize=7)
    ax.invert_yaxis()
    ax.set_xlim(0.9, 1.012)
    ax.set_xlabel("Macro-F1 trên val")
    ax.set_title("N7: Đặc trưng thủ công và embedding với cùng bộ phân lớp")
    ax.legend(fontsize=8, loc="lower left")
    fig.tight_layout(); fig.savefig(FIG_DIR / "N7_embedding.png", dpi=130); plt.close(fig)


# ---------------------------------------------------------------- N8
N8_T = [("shuffle4", "Xáo trộn 4×4"), ("v0.6", "V×0.6"), ("v1.4", "V×1.4"), ("gray", "Ảnh xám"),
        ("noise5", "Nhiễu σ=5"),
        ("noise10", "Nhiễu σ=10"), ("noise20", "Nhiễu σ=20"), ("occlude25", "Che 25%"), ("rot-30", "Xoay −30°"),
        ("rot-15", "Xoay −15°"), ("rot15", "Xoay +15°"), ("rot30", "Xoay +30°")]


@experiment("N8", "Độ bền của CNN và mô hình truyền thống")
def n8():
    from ...models.cnn.predict import Predictor
    tr, va = load_split("train"), load_split("val")
    itr, ytr, iva, yva = tr["idx"].values, tr["label_id"].values, va["idx"].values, va["label_id"].values
    sel = json.loads((RESULTS_DIR / "select_traditional" / "selected.json").read_text())
    models = {}
    for key, lab in [("trad_color", "Truyền thống: "), ("trad_hog", "Truyền thống: "),
                     ("trad_fusion", "Truyền thống: ")]:
        cfg = sel[key]; X, dims = features_all(cfg)
        clf = build_clf(cfg, dims).fit(X[itr], ytr)
        models[lab + cfg["name"].split(" + LogReg")[0].split(" + KNN")[0]] = (
            lambda imgs, cfg=cfg, clf=clf: clf.predict(features_of_images(cfg, imgs)))
    for run in (final_run(m) for m in A_RUNS):
        P = Predictor(run)
        models["CNN: " + run] = (lambda imgs, P=P: P(imgs).argmax(1))
    raw, rows, srows = {}, [], []
    for name, fn in models.items():
        res = {}
        for t, _ in [("clean", "Ảnh gốc")] + N8_T:
            imgs = np.stack([transformed_images(t)[i] for i in iva])
            p = fn(imgs)
            res[t] = {"macro_f1": float(f1_score(yva, p, average="macro")), "accuracy": float(accuracy_score(yva, p))}
            srows.append({"experiment": "N8", "group": name.split(":")[0], "config": name, "condition": t,
                          "eval_set": "val (học trên train)",
                          "macro_f1": round(res[t]["macro_f1"], 4), "macro_f1_std": None,
                          "accuracy": round(res[t]["accuracy"], 4)})
        raw[name] = res
        rows.append(dict({"Mô hình": name, "Ảnh gốc": f"{res['clean']['macro_f1']:.3f}"},
                         **{lab: f"{res[t]['macro_f1']:.3f}" for t, lab in N8_T}))
        print(rows[-1], flush=True)
    save_json(exp_dir("N8") / "metrics.json", raw); register("N8", srows)
    print(save_table("N8", rows,
                     title="N8: Macro-F1 trên val khi ảnh chấm bị biến đổi (mô hình học trên ảnh train sạch)"))
    names = list(raw); M = np.array([[raw[n][t]["macro_f1"] for t, _ in [("clean", "")] + N8_T] for n in names])
    fig, ax = plt.subplots(figsize=(13, 3.6))
    im = ax.imshow(M, cmap="RdYlGn", vmin=0, vmax=1, aspect="auto")
    for i in range(M.shape[0]):
        for j in range(M.shape[1]):
            ax.text(j, i, f"{M[i, j]:.2f}", ha="center", va="center", fontsize=8)
    ax.set_xticks(range(M.shape[1]))
    ax.set_xticklabels(["Ảnh gốc"] + [l for _, l in N8_T], fontsize=8, rotation=30, ha="right")
    ax.set_yticks(range(len(names))); ax.set_yticklabels(names, fontsize=8); ax.grid(False)
    ax.set_title("N8: Macro-F1 trên val theo phép biến đổi áp lên ảnh chấm"); fig.colorbar(im, ax=ax, fraction=0.02)
    fig.tight_layout(); fig.savefig(FIG_DIR / "N8_robustness.png", dpi=130); plt.close(fig)


EXPS = exps(__name__, "N1 N2 N7 N8")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", choices=list(EXPS), nargs="*")
    args = ap.parse_args()
    for k in (args.only or EXPS):
        print(f"===== {k} =====", flush=True)
        EXPS[k]()


if __name__ == "__main__":
    main()

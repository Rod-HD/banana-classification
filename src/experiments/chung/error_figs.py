"""Hình phân tích lỗi cho 9 mô hình đã chốt (kế hoạch v2 mục C.6): results/figures/errors_<mô hình>.png.

Nguồn: results/final/errors.csv (model, path, true, pred, prob_pred, prob_true) và ảnh gốc trong data/raw/. Tối đa 6 ảnh một hình,
chọn xoay vòng theo cặp nhầm (thật, đoán), cặp nhiều ảnh trước, trong cặp theo prob_pred giảm dần (sai mà tự tin nhất); tiêu đề ghi
"hiện 6 / n". Mô hình có hơn 6 ảnh sai có thêm hình phụ lục errors_<mô hình>_all.png đủ mọi ảnh sai (2 hàng, gom theo cặp nhầm).
KNN k=1 (trad_edge) luôn cho xác suất 1.0 nên không in xác suất.
Hai mô hình không sai ảnh test nào cần suy luận (mặc định bật, --no-infer để tắt, khi đó hình là chỗ trống):
- trad_fusion: chạy lại 5-fold CV của đúng cấu hình đã chốt trên đặc trưng đã cache, lấy ảnh sai out-of-fold (2100 ảnh train+val).
  Tự kiểm: ma trận nhầm lẫn out-of-fold phải trùng results/select_traditional/trad_fusion/metrics.json, không trùng thì dừng.
- b_mobilenetv3: suy luận 371 ảnh test bằng models/b_mobilenetv3.keras, tự kiểm argmax trùng results/final/test_predictions.npz,
  lấy 6 ảnh có xác suất lớp đúng thấp nhất. Xác suất lưu ở results/final/test_probs_b_mobilenetv3.npz (khóa run, probs); lần sau
  đọc file này nếu run trùng run của b_mobilenetv3 trong models/models.json (kể cả khi --no-infer; vẫn tự kiểm argmax), khác run thì
  báo file cũ và suy luận lại.

    python -m src.experiments.chung.error_figs [--no-infer]
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")
import cv2
import numpy as np
import pandas as pd

from ...config import CLASS_NAMES, FIG_DIR, RESULTS_DIR, ROOT
from ...core.data import dev_and_test, list_images, load_all_images, read_rgb
from ...core.report_utils import plt, posix

MAX_IMGS = 6
# Ô ảnh cao CELL inch, cột rộng COL_W inch (rộng hơn ảnh để nhãn không chạm nhau); FS: cỡ chữ nhãn và tiêu đề; FS_FILE: tên file (xám, in trên ảnh).
# Hình 3×2 cao 182–192 mm (tiêu đề 2–3 dòng): đặt cao 58 mm trên slide thì chữ còn 24 × 58 / 192 ≈ 7.2 pt trở lên (đích ≥ 7 pt).
CELL, COL_W, FS, FS_FILE = 2.4, 3.3, 24, 11
PROBS = "test_probs_b_mobilenetv3.npz"       # khóa run (tên run của models/b_mobilenetv3.keras) và probs (371×4)


def short(c: str) -> str:
    return c.replace(" Kola", "")


def thumb(path, side: int = 360) -> np.ndarray:
    """Ảnh gốc, thu nhỏ giữ tỉ lệ (cạnh dài = side) để hình nhẹ mà vẫn rõ khi chiếu."""
    im = read_rgb(path)
    s = side / max(im.shape[:2])
    return cv2.resize(im, (round(im.shape[1] * s), round(im.shape[0] * s)), interpolation=cv2.INTER_AREA) if s < 1 else im


def pick(items: list, k: int = MAX_IMGS) -> list:
    """k ảnh đại diện cho các cặp nhầm (thật, đoán): lấy xoay vòng theo cặp, cặp nhiều ảnh trước, trong cặp theo prob_pred giảm dần
    (items đã xếp theo prob_pred giảm dần). Nhờ vậy mỗi cặp có ít nhất 1 ảnh khi số cặp ≤ k (trad_edge: xác suất đều 1.0)."""
    groups = {}
    for it in items:
        groups.setdefault((it["true"], it["pred"]), []).append(it)
    groups = sorted(groups.values(), key=len, reverse=True)          # sort ổn định: cùng số ảnh thì cặp có ảnh tự tin hơn trước
    out = [g[i] for i in range(max(map(len, groups), default=0)) for g in groups if i < len(g)][:k]
    return sorted(out, key=lambda it: -it["prob_pred"])


def by_pair(items: list) -> list:
    """Mọi ảnh, gom theo cặp nhầm (cặp nhiều ảnh trước), trong cặp theo prob_pred giảm dần: hình phụ lục."""
    n = {}
    for it in items:
        n[(it["true"], it["pred"])] = n.get((it["true"], it["pred"]), 0) + 1
    return sorted(items, key=lambda it: (-n[(it["true"], it["pred"])], short(it["true"]), short(it["pred"]), -it["prob_pred"]))


def draw(name: str, items: list, title: str, prob: str | None = "prob_pred", cols: int = 3) -> int:
    """Vẽ items (dict path, true, pred, prob_pred, prob_true; đã chọn và xếp) vào results/figures/<name>.png; trả về số ảnh đã vẽ.
    Nhãn 2 dòng ngắn "Bangla → Sagor" / "(0.92)"; cách đọc ghi một lần ở tiêu đề hình. prob: cột xác suất in ở dòng 2 (None: không in).
    Cỡ chữ: hình đặt cao 58 mm trên slide 160×90 mm thì chữ ≥ 7 pt (FS × 58 / chiều cao hình tính bằng mm, xem TIEN-DO-G6-G7.md)."""
    out = FIG_DIR / f"{name}.png"
    if not items:                                                  # --no-infer: chỗ trống
        fig, ax = plt.subplots(figsize=(10, 3))
        ax.axis("off"); ax.text(0.5, 0.5, f"{name}: chưa có hình\n(chạy python -m src.experiments.chung.error_figs không có --no-infer)",
                                ha="center", va="center", fontsize=14)
        fig.savefig(out, dpi=110); plt.close(fig)
        return 0
    cols = min(cols, len(items)); rows = int(np.ceil(len(items) / cols))
    fig, axes = plt.subplots(rows, cols, figsize=(COL_W * max(cols, 3), rows * (CELL + 2.4 * FS / 72) + 1.2 * FS / 72 * (title.count("\n") + 1)),
                             squeeze=False, layout="constrained")
    for ax in axes.ravel():
        ax.axis("off")
    for ax, it in zip(axes.ravel(), items):
        ax.imshow(thumb(it["path"]))
        if it["true"] == it["pred"]:
            lab = f"{short(it['true'])}: đúng\n({it['prob_true']:.2f})"
        else:
            lab = f"{short(it['true'])} → {short(it['pred'])}" + (f"\n({it[prob]:.2f})" if prob else "")
        ax.set_title(lab, fontsize=FS, linespacing=1.1, pad=4)
        ax.text(0.5, 0.01, Path(it["path"]).stem, transform=ax.transAxes, ha="center", va="bottom", fontsize=FS_FILE, color="0.35",
                bbox=dict(fc="white", ec="none", alpha=0.7, pad=1))         # in trên mép dưới ảnh: không tốn thêm chiều cao
    fig.suptitle(title, fontsize=FS, linespacing=1.15)
    fig.get_layout_engine().set(h_pad=0.06, w_pad=0.04)
    fig.savefig(out, dpi=200, bbox_inches="tight", pad_inches=0.04); plt.close(fig)
    return len(items)


def fusion_oof():
    """5-fold CV của cấu hình trad_fusion đã chốt: (ảnh sai out-of-fold kèm xác suất, tổng số ảnh sai). Tự kiểm ma trận nhầm lẫn."""
    from sklearn.metrics import confusion_matrix
    from ...core.cv import folds
    from ...models.traditional import build_clf, features_all
    cfg = json.loads((RESULTS_DIR / "select_traditional" / "selected.json").read_text(encoding="utf-8"))["trad_fusion"]
    dev = dev_and_test()[0]
    ids, y = dev["idx"].values, dev["label_id"].values
    X, dims = features_all(cfg)
    X = X[ids]
    pred, proba = np.full(len(y), -1), np.zeros((len(y), 4))
    for tr, te in folds(y):                                       # cùng chia fold với core.cv.cv_eval (bước chốt cấu hình)
        clf = build_clf(cfg, dims).fit(X[tr], y[tr])
        pred[te], proba[te] = clf.predict(X[te]), clf.predict_proba(X[te])
    want = json.loads((RESULTS_DIR / "select_traditional" / "trad_fusion" / "metrics.json").read_text(encoding="utf-8"))["confusion_matrix"]
    got = confusion_matrix(y, pred, labels=range(4)).tolist()
    if got != want:
        raise SystemExit(f"trad_fusion: ma trận nhầm lẫn out-of-fold {got} khác select_traditional/trad_fusion/metrics.json {want}; không vẽ")
    print(f"tự kiểm trad_fusion: ma trận nhầm lẫn out-of-fold trùng metrics.json ({int((pred != y).sum())} ảnh sai / {len(y)})", flush=True)
    paths = list_images().set_index("idx")["path"]
    items = [{"path": posix(paths[ids[j]]), "true": CLASS_NAMES[y[j]], "pred": CLASS_NAMES[pred[j]], "prob_pred": float(proba[j].max()),
              "prob_true": float(proba[j][y[j]])} for j in np.where(pred != y)[0]]
    return sorted(items, key=lambda it: -it["prob_pred"])


def mobilenet_probs(infer: bool):
    """Xác suất 371 ảnh test của b_mobilenetv3 (file đã lưu nếu cùng run với models/models.json, không thì suy luận bằng
    models/b_mobilenetv3.keras). Tự kiểm argmax."""
    f = RESULTS_DIR / "final" / PROBS
    run = json.loads((ROOT / "models" / "models.json").read_text(encoding="utf-8"))
    run = next(e["run"] for e in run if e["key"] == "b_mobilenetv3")
    P, fresh = None, False
    if f.exists():
        z = np.load(f)
        if str(z["run"]) == run:
            P = z["probs"]
        else:
            print(f"b_mobilenetv3: {f.name} là xác suất của run {z['run']}, biến thể chốt hiện là {run}: file cũ, "
                  + ("suy luận lại" if infer else "bỏ qua (--no-infer)"), flush=True)
    if P is None and infer:
        import keras
        from ...models.cnn.predict import CNNModel
        te = dev_and_test()[1]
        imgs = np.stack([load_all_images(256)[i] for i in te["idx"].values])
        P, fresh = CNNModel(run, keras.models.load_model(ROOT / "models" / "b_mobilenetv3.keras"))(imgs).astype(np.float32), True
    if P is None:
        return None
    ref = np.load(RESULTS_DIR / "final" / "test_predictions.npz")
    if P.shape != (len(ref["y"]), 4) or not np.array_equal(P.argmax(1), ref["b_mobilenetv3"]):
        raise SystemExit("b_mobilenetv3: argmax khác results/final/test_predictions.npz; không vẽ, không lưu")
    print(f"tự kiểm b_mobilenetv3: argmax trùng test_predictions.npz ({len(P)} ảnh, run {run})", flush=True)
    if fresh:
        np.savez(f, run=run, probs=P)
    return P


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--no-infer", action="store_true", help="không chạy CV của trad_fusion, không suy luận b_mobilenetv3 (hình là chỗ trống)")
    a = ap.parse_args(argv)
    err = pd.read_csv(RESULTS_DIR / "final" / "errors.csv")
    models = json.loads((RESULTS_DIR / "final" / "summary.json").read_text(encoding="utf-8"))["models"]
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    for m in models:
        rs = err[err["model"] == m].to_dict("records")
        if m == "b_mobilenetv3" and not rs:
            P = mobilenet_probs(not a.no_infer)
            items = []
            if P is not None:
                te = dev_and_test()[1]
                paths = list_images().set_index("idx")["path"]
                pt = P[np.arange(len(P)), te["label_id"].values]
                items = [{"path": posix(paths[te["idx"].values[j]]), "true": CLASS_NAMES[te["label_id"].values[j]],
                          "pred": CLASS_NAMES[P[j].argmax()], "prob_pred": float(P[j].max()), "prob_true": float(pt[j])} for j in np.argsort(pt)[:MAX_IMGS]]
            n = draw(f"errors_{m}", items, f"{m}: không sai ảnh test nào;\n{len(items)} ảnh test có xác suất lớp đúng thấp nhất\nnhãn thật: đúng (xác suất lớp đúng)")
            print(f"errors_{m}.png: {n} ảnh", flush=True)
            continue
        oof = m == "trad_fusion" and not rs
        if oof:
            rs = [] if a.no_infer else fusion_oof()
            fmt = f"{m}: không sai ảnh test nào; {{}} ảnh sai\nout-of-fold, 5-fold CV trên 2100 ảnh train+val{{}}"
        else:
            rs = sorted(rs, key=lambda r: -r["prob_pred"])
            fmt = f"{m}: {{}} ảnh test bị đoán sai{{}}"
        of = "" if oof else " / 371"
        prob = None if m == "trad_edge" else "prob_pred"                  # KNN k=1: xác suất luôn 1.0
        legend = "\nnhãn thật → nhãn đoán" + (" (xác suất nhãn đoán)" if prob else " (KNN k = 1: không có xác suất)")
        k = min(MAX_IMGS, len(rs))
        title = fmt.format(f"hiện {k} / {len(rs)}", " (đủ ở phụ lục)") if len(rs) > k else fmt.format(f"{len(rs)}{of}", "")
        n = draw(f"errors_{m}", pick(rs), title + legend, prob)
        assert n == k
        msg = f"errors_{m}.png: {n} ảnh / {len(rs)} ảnh sai" + (" out-of-fold" if oof else " trong errors.csv")
        if len(rs) > MAX_IMGS:                                             # phụ lục: đủ mọi ảnh sai, 2 hàng
            n_all = draw(f"errors_{m}_all", by_pair(rs), fmt.format(f"đủ {len(rs)}{of}", ", gom theo cặp nhầm") + legend, prob, cols=int(np.ceil(len(rs) / 2)))
            assert n_all == len(rs)
            msg += f"; errors_{m}_all.png: {n_all} ảnh"
        print(msg, flush=True)


if __name__ == "__main__":
    main()

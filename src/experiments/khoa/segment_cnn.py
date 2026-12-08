"""S2 với CNN: mô hình học trên ảnh đầy đủ, chấm trên ảnh chỉ còn quả hoặc chỉ còn nền
(mask S2: core.segmentation.all_masks).

    python -m src.experiments.khoa.segment_cnn"""
from __future__ import annotations

import argparse

import cv2
import numpy as np

from ...core.data import load_all_images
from ...core.experiment import experiment, exps
from ...core.report_utils import exp_dir, save_json, save_table
from ...core.segmentation import all_masks


@experiment("S2CNN", "Thiên lệch nền (CNN)", outputs=("results/S2/cnn_metrics.json", "results/S2/table_cnn.md"))
def s2_cnn():
    """S2 với CNN: mô hình đã huấn luyện trên ảnh đầy đủ (train), dự đoán trên ảnh val chỉ còn quả chuối
    (nền tô màu trung vị) hoặc chỉ còn nền (vùng chuối nới rộng 12 px rồi inpainting)."""
    import os
    os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")
    from sklearn.metrics import accuracy_score, f1_score
    from ...models.cnn.predict import Predictor
    from ...core.data import load_split
    from ...models.cnn.runs import A_RUNS, final_run
    va = load_split("val")
    ids, y = va["idx"].values, va["label_id"].values
    imgs = load_all_images(256)
    masks = all_masks()
    kd = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25))
    full, fg, bg = [], [], []
    for i in ids:
        im = np.asarray(imgs[i])
        m = masks[i]
        md = cv2.dilate(m, kd)
        med = np.median(im[m == 0], axis=0).astype(np.uint8)
        a = im.copy()
        a[m == 0] = med
        full.append(im)
        fg.append(a)
        bg.append(cv2.inpaint(im, md, 7, cv2.INPAINT_TELEA))
    rows, raw = [], {}
    for model in A_RUNS:
        run = final_run(model)
        P = Predictor(run)
        row = {"Mô hình (học trên ảnh đầy đủ)": run}
        for name, X in [("Toàn ảnh", full), ("Chỉ vùng chuối", fg), ("Chỉ vùng nền", bg)]:
            p = P(np.stack(X)).argmax(1)
            f1 = float(f1_score(y, p, average="macro"))
            raw[f"{run}|{name}"] = {"macro_f1": f1, "accuracy": float(accuracy_score(y, p))}
            row[name] = f"{f1:.3f}"
        rows.append(row)
        print(row, flush=True)
    save_json(exp_dir("S2") / "cnn_metrics.json", raw)
    print(save_table("S2", rows, "table_cnn", title="S2: CNN học trên ảnh đầy đủ, dự đoán trên ảnh val đã bỏ nền "
                                                     "hoặc bỏ quả chuối (macro-F1, 371 ảnh)"))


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

"""S2 với CNN: mô hình học trên ảnh đầy đủ, chấm trên ảnh chỉ còn quả hoặc chỉ còn nền.

    python -m src.experiments.khoa.segment_cnn --only S2CNN S2V2CNN"""
from __future__ import annotations

import argparse

import cv2
import numpy as np

from ...core.data import load_all_images
from ...core.experiment import experiment, exps
from ...core.report_utils import exp_dir, save_json, save_table
from ...core.segmentation import all_masks, all_masks_v2


@experiment("S2CNN", "Thiên lệch nền (CNN)", outputs=("results/S2/cnn_metrics.json", "results/S2/table_cnn.md"))
def s2_cnn(mask_fn=None, sfx: str = ""):
    """S2 với CNN: mô hình đã huấn luyện trên ảnh đầy đủ (train), dự đoán trên ảnh val chỉ còn quả chuối
    (nền tô màu trung vị) hoặc chỉ còn nền (vùng chuối nới rộng 12 px rồi inpainting)."""
    import os
    os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")
    from sklearn.metrics import accuracy_score, f1_score
    from ...models.cnn.predict import Predictor
    from ...core.data import load_split
    from ...models.cnn.runs import step45_run
    va = load_split("val"); ids, y = va["idx"].values, va["label_id"].values
    imgs = load_all_images(256); masks = (mask_fn or all_masks)()
    kd = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25))
    full, fg, bg = [], [], []
    for i in ids:
        im = np.asarray(imgs[i]); m = masks[i]; md = cv2.dilate(m, kd)
        med = np.median(im[m == 0], axis=0).astype(np.uint8)
        a = im.copy(); a[m == 0] = med
        full.append(im); fg.append(a); bg.append(cv2.inpaint(im, md, 7, cv2.INPAINT_TELEA))
    rows, raw = [], {}
    for model in ("a_vgg16", "b_mobilenetv3", "b_resnet50"):
        run = step45_run(model); P = Predictor(run); row = {"Mô hình (học trên ảnh đầy đủ)": run}
        for name, X in [("Toàn ảnh", full), ("Chỉ vùng chuối", fg), ("Chỉ vùng nền", bg)]:
            p = P(np.stack(X)).argmax(1)
            f1 = float(f1_score(y, p, average="macro")); raw[f"{run}|{name}"] = {"macro_f1": f1, "accuracy": float(accuracy_score(y, p))}
            row[name] = f"{f1:.3f}"
        rows.append(row); print(row, flush=True)
    save_json(exp_dir("S2") / f"cnn_metrics{sfx}.json", raw)
    print(save_table("S2", rows, "table_cnn" + sfx, title="S2: CNN học trên ảnh đầy đủ, dự đoán trên ảnh val đã bỏ nền hoặc bỏ quả chuối (macro-F1, 371 ảnh)" + (", mask mô hình nền bậc hai" if sfx else "")))


@experiment("S2V2CNN", "Kiểm tra lại S2 (CNN) bằng mask mô hình nền bậc hai", outputs=("results/S2/cnn_metrics_mask_v2.json", "results/S2/table_cnn_mask_v2.md"))
def s2_recheck_cnn():
    """Chạy lại S2 phần CNN với mask mô hình nền bậc hai."""
    s2_cnn(all_masks_v2, "_mask_v2")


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

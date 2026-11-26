"""Xuất mô hình dùng cho demo vào models/ (mỗi file dưới 50 MB) và ghi models/models.json.

    python -m src.experiments.chung.export_demo
- CNN: b_mobilenetv3 và a_lenet (biến thể chốt sau lưới L2, cùng run với bảng kết quả cuối), lưu dạng .keras (học trên train);
  thêm b_mobilenetv3 của nhánh X-b nếu có.
- Truyền thống: cấu hình tốt nhất (results/select_traditional/selected.json), học trên train+val, lưu dạng .joblib.
a_vgg16 không xuất được vì file mô hình vượt 50 MB.
"""
from __future__ import annotations

import argparse
import json
import os

os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")
import joblib

from ...config import MODELS_DIR, RESULTS_DIR
from ...core.data import dev_and_test
from ...models.traditional import build_clf, features_all


def test_metrics(key, run=None):
    """Kết quả trên test của đúng mô hình được xuất. Bảng kết quả cuối (results/final) có thể dùng biến thể khác với `run`
    (sau lưới L2); khi đó lấy số của nhánh G, nơi biến thể chốt ở bước 4-5 được chấm trên cùng tập test."""
    for f in (RESULTS_DIR / "final" / key / "metrics.json", RESULTS_DIR / "so_sanh_nhanh" / "G" / key / "metrics.json"):
        if f.exists():
            m = json.loads(f.read_text())
            if run is None or m.get("run", run) == run:
                return {"macro_f1_test": round(m["macro_f1"], 4), "accuracy_test": round(m["accuracy"], 4)}
    return None


def main():
    argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter).parse_args()
    from ...models.cnn.predict import full_model, run_meta
    from ...models.cnn.runs import final_run
    MODELS_DIR.mkdir(exist_ok=True)
    entries = []
    # a_lenet của demo là biến thể chốt sau lưới (trước đây là bản 64×64 chốt ở bước 4-5; đổi theo review G8-G12 lỗi 2.6)
    for model, label, run in [("b_mobilenetv3", "CNN hướng B: MobileNetV3-Small fine-tune", final_run("b_mobilenetv3")),
                              ("a_lenet", "CNN hướng A: LeNet huấn luyện từ đầu", final_run("a_lenet"))]:
        f = MODELS_DIR / f"{model}.keras"
        full_model(run).save(f)
        entries.append({"key": model, "label": label, "type": "keras", "file": f.name, "input_size": run_meta(run)["input_size"],
                        "run": run, "size_mb": round(os.path.getsize(f) / 1e6, 2), "test": test_metrics(model, run)})
    # Biến thể bền hơn với nền ảnh: MobileNetV3 của nhánh X-b (tăng cường có thay nền ngẫu nhiên), nếu đã huấn luyện
    from ...config import CKPT_DIR
    xb = CKPT_DIR / "Xb__b_mobilenetv3" / "best.keras"
    xb_metrics = RESULTS_DIR / "E1_xu_ly" / "pipeline_b" / "b_mobilenetv3" / "metrics.json"
    if xb.exists() and xb_metrics.exists():
        import keras
        f = MODELS_DIR / "b_mobilenetv3_thay_nen.keras"
        keras.models.load_model(xb).save(f)
        m = json.loads(xb_metrics.read_text())
        entries.append({"key": "b_mobilenetv3_thay_nen", "label": "CNN hướng B: MobileNetV3-Small, huấn luyện có thay nền ngẫu nhiên (nhánh X-b)", "type": "keras",
                        "file": f.name, "input_size": 224, "run": "Xb__b_mobilenetv3", "size_mb": round(os.path.getsize(f) / 1e6, 2),
                        "test": {"macro_f1_test": round(m["macro_f1"], 4), "accuracy_test": round(m["accuracy"], 4)}})
    sel = json.loads((RESULTS_DIR / "select_traditional" / "selected.json").read_text())
    cfg = sel[sel["_best_overall"]]
    dev, _ = dev_and_test()
    X, dims = features_all(cfg)
    clf = build_clf(cfg, dims).fit(X[dev["idx"].values], dev["label_id"].values)
    f = MODELS_DIR / "trad_best.joblib"
    joblib.dump({"cfg": {k: cfg[k] for k in ("parts", "fusion", "clf", "cparams", "scale", "name") if k in cfg}, "clf": clf}, f, compress=3)
    entries.append({"key": "trad_best", "label": "Truyền thống: " + cfg["name"], "type": "joblib", "file": f.name, "input_size": 256,
                    "size_mb": round(os.path.getsize(f) / 1e6, 2), "test": test_metrics(sel["_best_overall"])})
    for e in entries:
        assert e["size_mb"] < 50, e
        print(e)
    (MODELS_DIR / "models.json").write_text(json.dumps(entries, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

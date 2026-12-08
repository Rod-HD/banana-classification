"""Nhánh G: chấm 6 mô hình đã chốt của pipeline gốc trên test và bộ kiểm tra khó (core.stress), ghi results/G/.

4 cấu hình truyền thống (results/select_traditional/selected.json, học lại trên train+val) và 2 CNN đã chốt
(final_run, nạp trọng số từ checkpoints/, không huấn luyện lại).
"""
from __future__ import annotations

import json
import os
from dataclasses import dataclass, field
from pathlib import Path

os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")
import numpy as np
from sklearn.metrics import accuracy_score, f1_score

from ...config import CACHE_DIR, RESULTS_DIR
from ...features import compute
from ...core.metrics import save_result
from ...core.report_utils import save_json
from ...core.experiment import experiment
from ...core.stress import STRESS, STRESS_LABEL
from ...models.traditional import _params, build_clf

TRAD = ["trad_color", "trad_edge", "trad_hog", "trad_fusion"]
CNN = ["a_lenet", "a_vgg16"]
GROUP = {"trad_color": "Truyền thống (màu)", "trad_edge": "Truyền thống (cạnh)", "trad_hog": "Truyền thống (HOG)",
         "trad_fusion": "Truyền thống (ghép)", "a_lenet": "CNN", "a_vgg16": "CNN"}
OUT = RESULTS_DIR / "G"


@dataclass
class ArmData:
    name: str                      # tên ngắn dùng cho cache, "G"
    out: Path                      # thư mục kết quả
    Xtr: np.ndarray; ytr: np.ndarray
    Xva: np.ndarray; yva: np.ndarray
    Xte: np.ndarray; yte: np.ndarray
    # {tên phép: ảnh test đã biến đổi}; rỗng nếu không chấm trên tập test chung
    stress: dict = field(default_factory=dict)
    pretrained: dict | None = None               # {mô hình: tên run CNN đã chốt}
    note: str = ""


def _feats(cfg, imgs, cache: Path | None = None):
    if cache is not None and cache.exists():
        z = np.load(cache)
        return z["X"], z["dims"].tolist()
    Xs = [compute(f, imgs, n_jobs=4, **_params(fp)) for f, fp in cfg["parts"]]
    X, dims = np.concatenate(Xs, axis=1), [x.shape[1] for x in Xs]
    if cache is not None:
        np.savez(cache, X=X, dims=np.array(dims))
    return X, dims


def _scores(y, p):
    return {"macro_f1": float(f1_score(y, p, average="macro", labels=range(4), zero_division=0)),
            "accuracy": float(accuracy_score(y, p))}


def run_trad(arm: ArmData, key: str, cfg: dict):
    def cache(part):
        return CACHE_DIR / f"arm_{arm.name}_{key}_{part}.npz"
    Ftr, dims = _feats(cfg, arm.Xtr, cache("tr"))
    Fva, _ = _feats(cfg, arm.Xva, cache("va"))
    Fte, _ = _feats(cfg, arm.Xte, cache("te"))
    val_pred = build_clf(cfg, dims).fit(Ftr, arm.ytr).predict(Fva)
    # như đánh giá cuối: học lại trên train+val
    clf = build_clf(cfg, dims).fit(np.concatenate([Ftr, Fva]), np.concatenate([arm.ytr, arm.yva]))
    preds = {"test": clf.predict(Fte)}
    for s, Xs in arm.stress.items():
        preds[s] = clf.predict(_feats(cfg, Xs)[0])
    return val_pred, preds


def run_cnn(arm: ArmData, model: str):
    """Nạp CNN đã chốt (arm.pretrained) và dự đoán trên val, test và bộ kiểm tra khó."""
    from ...models.cnn.predict import Predictor
    P = Predictor(arm.pretrained[model])
    val_pred = P(arm.Xva).argmax(1)
    preds = {"test": P(arm.Xte).argmax(1)}
    for s, Xs in arm.stress.items():
        preds[s] = P(Xs).argmax(1)
    return val_pred, preds


def run_arm(arm: ArmData, models=None) -> list[dict]:
    """Chạy các cấu hình trên nhánh `arm`; ghi results/<nhánh>/<mô hình>/ và results/<nhánh>/table.md.
    Mặc định tính lại mọi cấu hình. Đặt biến môi trường SKIP_DONE=1
    để bỏ qua cấu hình đã có results/<nhánh>/<mô hình>/metrics.json, dùng khi chạy tiếp một lần chạy bị ngắt."""
    skip_done = os.environ.get("SKIP_DONE", "0") == "1"
    from .final_eval import bootstrap_ci
    sel = json.loads((RESULTS_DIR / "select_traditional" / "selected.json").read_text())
    arm.out.mkdir(parents=True, exist_ok=True)
    rows = []
    for key in (models or TRAD + CNN):
        done = arm.out / key / "metrics.json"
        if skip_done and done.exists():
            m = json.loads(done.read_text())
        else:
            name = sel[key]["name"] if key in TRAD else key
            val_pred, preds = run_trad(arm, key, sel[key]) if key in TRAD else run_cnn(arm, key)
            ci_f, _ = bootstrap_ci(arm.yte, preds["test"])
            st = {s: _scores(arm.yte, preds[s]) for s in arm.stress}
            extra = {"arm": arm.name, "config": name, "group": GROUP[key], "n_train": int(len(arm.ytr)),
                     "n_test": int(len(arm.yte)), "val": _scores(arm.yva, val_pred), "macro_f1_ci95": ci_f,
                     "n_errors": int((preds["test"] != arm.yte).sum()), "stress": st,
                     "robust_score": float(np.mean([v["macro_f1"] for v in st.values()])) if st else None}
            m = save_result(arm.out / key, arm.yte, preds["test"], extra=extra, title=f"{arm.name}: {name}, test")
            np.savez(arm.out / key / "predictions.npz", y=arm.yte, **preds)
        rows.append(arm_row(m))
        print(arm.name, rows[-1], flush=True)
    summ = {"arm": arm.name, "note": arm.note, "n_train": int(len(arm.ytr)), "n_val": int(len(arm.yva)),
            "n_test": int(len(arm.yte))}
    write_arm_table(arm.out, summ, rows)
    save_json(arm.out / "summary.json", summ)
    return rows


def arm_row(m: dict) -> dict:
    """Một dòng của results/<nhánh>/table.md từ metrics.json của cấu hình."""
    row = {"Nhóm": m["group"], "Mô hình": m["config"], "Macro-F1 val": f"{m['val']['macro_f1']:.4f}",
           "Macro-F1 test": f"{m['macro_f1']:.4f}",
           "KTC 95%": f"[{m['macro_f1_ci95'][0]:.4f}; {m['macro_f1_ci95'][1]:.4f}]",
           "Accuracy test": f"{m['accuracy']:.4f}", f"Số ảnh sai / {m['n_test']}": m["n_errors"]}
    if m["stress"]:
        row.update({STRESS_LABEL[s]: f"{m['stress'][s]['macro_f1']:.4f}" for s in STRESS if s in m["stress"]})
        row["Điểm bền"] = f"{m['robust_score']:.4f}"
    return row


def write_arm_table(out, summ: dict, rows: list[dict]):
    from ...core.report_utils import md_table
    title = (f"Nhánh {summ['arm']}: {len(TRAD + CNN)} mô hình chốt ({summ['note']}; "
             f"CNN học trên {summ['n_train']} ảnh train, val {summ['n_val']} ảnh để dừng sớm; 4 mô hình truyền thống "
             f"học lại trên train+val = {summ['n_train'] + summ['n_val']} ảnh; chấm trên {summ['n_test']} ảnh test)")
    (out / "table.md").write_text(f"### {title}\n\n" + md_table(rows))


def arm_tables(out):
    """Dựng lại <out>/table.md từ <out>/summary.json và <out>/<cấu hình>/metrics.json đã lưu, không chấm lại."""
    summ = json.loads((out / "summary.json").read_text())
    write_arm_table(out, summ, [arm_row(json.loads((out / k / "metrics.json").read_text()))
                                for k in TRAD + CNN if (out / k / "metrics.json").exists()])


def base_split():
    """Ảnh và nhãn train/val/test của pipeline gốc."""
    from ...core.data import load_all_images, load_split
    imgs = load_all_images(256)
    out = {}
    for s in ("train", "val", "test"):
        df = load_split(s)
        out[s] = (np.stack([imgs[i] for i in df["idx"].values]), df["label_id"].values, df["idx"].values)
    return out


def arm_g() -> ArmData:
    """Nhánh G: pipeline gốc; CNN lấy từ các run đã chốt (final_run)."""
    from ...models.cnn.runs import final_run
    from ...core.stress import stress_sets
    b = base_split()
    return ArmData("G", OUT, b["train"][0], b["train"][1], b["val"][0], b["val"][1], b["test"][0], b["test"][1],
                   stress=stress_sets("test"), pretrained={m: final_run(m) for m in CNN},
                   note="ảnh gốc resize 256×256")


@experiment("G", "Nhánh G: pipeline gốc trên test và bộ kiểm tra khó", outputs=("results/G/",))
def main():
    import argparse
    ap = argparse.ArgumentParser(description="Chấm lại nhánh G (pipeline gốc) trên test và bộ kiểm tra khó: "
                                             "python -m src.experiments.chung.pipeline")
    ap.add_argument("--tables", action="store_true",
                    help="chỉ dựng lại results/G/table.md từ metrics.json đã lưu (không chấm lại)")
    if ap.parse_args().tables:
        return arm_tables(OUT)
    run_arm(arm_g())


if __name__ == "__main__":
    main()

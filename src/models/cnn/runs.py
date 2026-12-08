"""Đọc kết quả các lần huấn luyện CNN trong results/cnn/ và chọn run: dùng chung cho thí nghiệm của cả nhóm."""
from __future__ import annotations

import json

from ...config import RESULTS_DIR

A_RUNS = ["a_lenet", "a_vgg16"]
LABEL = {"a_lenet": "a_lenet (LeNet, từ đầu)", "a_vgg16": "a_vgg16 (VGG16 đóng băng)"}
FINAL_FROM = ("L13", "L14", "L11", "L12")   # thứ tự tìm ô được chọn cho final_run


def meta(run):
    f = RESULTS_DIR / "cnn" / run / "metrics.json"
    return json.loads(f.read_text()) if f.exists() else None


def hist(run):
    return json.loads((RESULTS_DIR / "cnn" / run / "history.json").read_text())


def srow(exp, run, m, condition="clean", group="CNN", **extra):
    return dict({"experiment": exp, "group": group, "config": run,
                 "condition": condition, "eval_set": "val", "macro_f1": round(m["macro_f1"], 4), "macro_f1_std": None,
                 "accuracy": round(m["accuracy"], 4), "n_features": None,
                 "fit_time_s": round(m.get("train_time_s", float("nan")), 1) if "train_time_s" in m else None,
                 "predict_ms_per_image": None}, **extra)


def best_run(runs):
    """Run có macro-F1 trên val cao nhất trong danh sách (hòa thì lấy run đứng trước)."""
    ms = [(r, meta(r)) for r in runs if meta(r)]
    return max(ms, key=lambda t: t[1]["macro_f1"])[0]


def final_run(model: str) -> str:
    """Biến thể được chốt của `model`: ô chọn theo trung bình 3 seed ở L13/L14, chưa có thì L11/L12."""
    for code in FINAL_FROM:
        f = RESULTS_DIR / code / "metrics.json"
        pick = json.loads(f.read_text(encoding="utf-8")).get(model, {}).get("pick") if f.exists() else None
        if pick:
            return pick
    raise ValueError(f"chưa có ô chọn cho {model} trong results/{{{','.join(FINAL_FROM)}}}/metrics.json")

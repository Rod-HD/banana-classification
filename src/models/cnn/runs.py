"""Đọc kết quả các lần huấn luyện CNN trong results/cnn/ và chọn run: dùng chung cho thí nghiệm của cả nhóm."""
from __future__ import annotations

import json
import os

os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")
import matplotlib.pyplot as plt

from ...config import RESULTS_DIR

A_RUNS = ["a_lenet", "a_dropout", "a_vgg16"]
B_RUNS = ["b_mobilenetv3", "b_resnet50"]
LABEL = {"a_lenet": "a_lenet (LeNet, từ đầu)", "a_dropout": "a_dropout (từ đầu)", "a_vgg16": "a_vgg16 (đóng băng)",
         "b_mobilenetv3": "b_mobilenetv3 (fine-tune)", "b_resnet50": "b_resnet50"}


def meta(run):
    f = RESULTS_DIR / "cnn" / run / "metrics.json"
    return json.loads(f.read_text()) if f.exists() else None


def hist(run):
    return json.loads((RESULTS_DIR / "cnn" / run / "history.json").read_text())


def srow(exp, run, m, condition="clean", group=None, **extra):
    return dict({"experiment": exp, "group": group or ("CNN hướng A" if run.startswith("a_") else "CNN hướng B"), "config": run,
                 "condition": condition, "eval_set": "val", "macro_f1": round(m["macro_f1"], 4), "macro_f1_std": None,
                 "accuracy": round(m["accuracy"], 4), "n_features": None,
                 "fit_time_s": round(m.get("train_time_s", float("nan")), 1) if "train_time_s" in m else None,
                 "predict_ms_per_image": None}, **extra)


def best_run(prefix_runs):
    """Run có macro-F1 trên val cao nhất trong danh sách (hòa thì lấy run đứng trước)."""
    ms = [(r, meta(r)) for r in prefix_runs if meta(r)]
    return max(ms, key=lambda t: t[1]["macro_f1"])[0]


def step45_run(model: str) -> str:
    """Biến thể chốt ở bước 4-5, trước lưới L2 (lúc đó mỗi yếu tố huấn luyện mới đổi riêng lẻ). Các thí nghiệm N6-N8, I1-I2, S2 và
    nhánh G của phần mở rộng dùng biến thể này: chúng đã chạy trước L2, và các nhánh X, T huấn luyện lại đúng công thức này
    (pipeline.CNN_CFG), nên giữ nguyên thì các nhánh vẫn chỉ khác nhau ở dữ liệu."""
    from ...experiments.chung.grid import CHOSEN
    return CHOSEN[model]


def final_run(model: str) -> str:
    """Biến thể được chốt của mỗi mô hình cho đánh giá cuối trên test: run có macro-F1 trên val cao nhất
    trong lưới đầy đủ L2 của mô hình đó (quy tắc ở mục 13 của kế hoạch)."""
    from ...experiments.chung.grid import l2_pick
    return l2_pick(model)


# ---------------------------------------------------------------- N3, N5 (dùng chung cách đo khoảng cách train-val)
def gap_row(run, name):
    m, h = meta(run), hist(run)
    b = h[m["best_epoch"] - 1]; last = h[-1]
    return {"Cấu hình": name, "Epoch chọn / tổng": f"{m['best_epoch']} / {m['epochs_run']}", "Macro-F1 val": f"{m['macro_f1']:.3f}",
            "Accuracy train (epoch chọn)": f"{b.get('train_eval_accuracy', m['train_accuracy_inference_mode']):.3f}", "Accuracy val (epoch chọn)": f"{b['val_accuracy']:.3f}",
            "Loss train (epoch cuối)": f"{last.get('train_eval_loss', last['loss']):.4f}", "Loss val (epoch cuối)": f"{last['val_loss']:.4f}",
            "Khoảng cách loss val − train (epoch cuối)": f"{last['val_loss'] - last.get('train_eval_loss', last['loss']):.4f}",
            "Loss val thấp nhất": f"{min(x['val_loss'] for x in h):.4f}"}


def curves_compare(runs, path, title):
    fig, axes = plt.subplots(1, 2, figsize=(11, 3.8))
    for (run, name), color in zip(runs, ["tab:blue", "tab:orange", "tab:green", "tab:red"]):
        h = hist(run); ep = [x["epoch"] for x in h]
        tl = "train_eval_loss" if "train_eval_loss" in h[0] else "loss"
        ta = "train_eval_accuracy" if "train_eval_accuracy" in h[0] else "accuracy"
        axes[0].plot(ep, [x[tl] for x in h], color=color, ls="--"); axes[0].plot(ep, [x["val_loss"] for x in h], color=color, label=name)
        axes[1].plot(ep, [x[ta] for x in h], color=color, ls="--"); axes[1].plot(ep, [x["val_accuracy"] for x in h], color=color, label=name)
    axes[0].set_yscale("log"); axes[0].set_title("Loss (đứt: train, liền: val)"); axes[1].set_title("Accuracy (đứt: train, liền: val)")
    for ax in axes:
        ax.set_xlabel("Epoch"); ax.legend(fontsize=8)
    fig.suptitle(title); fig.tight_layout(); fig.savefig(path, dpi=130); plt.close(fig)

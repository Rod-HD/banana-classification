"""CNN huấn luyện từ đầu (a_lenet, a_dropout): N1, N3 và lưới L2 của hai mô hình này.

    python -m src.experiments.quocduy.cnn_scratch --only N1 N3 L2-QD"""
from __future__ import annotations

import argparse
import os

os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")
import matplotlib.pyplot as plt
import numpy as np

from ...models.cnn.runs import B_RUNS, curves_compare, gap_row, hist, meta, srow
from ...config import FIG_DIR
from ...core.experiment import experiment, exps, register
from ...core.report_utils import exp_dir, save_json, save_table
from ..chung.grid import L2_MODELS, l2


# ---------------------------------------------------------------- N1
@experiment("N1", "Số tham số")
def n1():
    from ...models.cnn import models as M

    def conv(name, F, C, K): return (name, f"({F}×{F}×{C}+1)×{K}", (F * F * C + 1) * K)
    def fc(name, n_in, n_out): return (name, f"({n_in}+1)×{n_out}", (n_in + 1) * n_out)
    def flat(size, k2): s = ((size - 4) // 2 - 4) // 2; return s, s * s * k2

    out, raw = [], {}
    for mname, build, size, spec in [
        ("a_lenet", M.a_lenet, 64, lambda n: [conv("conv1", 5, 3, 6), conv("conv2", 5, 6, 16), fc("fc1", n, 120), fc("fc2", 120, 84), fc("softmax", 84, 4)]),
        ("a_dropout", M.a_dropout, 128, lambda n: [conv("conv1", 5, 3, 32), conv("conv2", 5, 32, 16), fc("fc1", n, 128), fc("fc2", 128, 64), fc("softmax", 64, 4)]),
    ]:
        model = build(size)
        k2 = 16
        s, n_flat = flat(size, k2)
        rows, total = [], 0
        for lname, formula, val in spec(n_flat):
            keras_val = model.get_layer(lname).count_params(); total += val
            note = f"Flatten: {s}×{s}×{k2} = {n_flat}" if lname == "fc1" else ""
            rows.append({"Mô hình": mname, "Lớp": lname, "Công thức": formula, "Tính tay": val, "model.summary()": keras_val,
                         "Khớp": "có" if val == keras_val else "KHÔNG", "Ghi chú": note})
        rows.append({"Mô hình": mname, "Lớp": "Tổng", "Công thức": "", "Tính tay": total, "model.summary()": model.count_params(),
                     "Khớp": "có" if total == model.count_params() else "KHÔNG", "Ghi chú": f"đầu vào {size}×{size}×3"})
        out += rows; raw[mname] = rows
    totals = []
    full = {"a_lenet": M.a_lenet(), "a_dropout": M.a_dropout()}
    base = M.vgg16_features(); head = M.a_vgg16_head()
    pc = {k: M.count_params(v) for k, v in full.items()}
    pc["a_vgg16"] = {"total": base.count_params() + head.count_params(), "trainable": head.count_params(), "non_trainable": base.count_params()}
    for k in B_RUNS:
        m, b = M.b_model(k, augment=False)
        tot = m.count_params()
        M.unfreeze(b, k)
        s2 = M.count_params(m)["trainable"]
        pc[k] = {"total": tot, "trainable_stage1": m.get_layer("softmax").count_params(), "trainable_stage2": s2}
    for k, v in pc.items():
        totals.append({"Mô hình": k, "Tổng số tham số": v["total"],
                       "Tham số được huấn luyện": v.get("trainable", f"giai đoạn 1: {v.get('trainable_stage1')}; giai đoạn 2: {v.get('trainable_stage2')}")})
    raw["totals"] = pc
    save_json(exp_dir("N1") / "metrics.json", raw); register("N1", [])
    print(save_table("N1", out, title="N1: Số tham số từng lớp: tính tay theo công thức so với Keras"))
    print(save_table("N1", totals, "table_totals", title="N1: Tổng số tham số của năm mô hình"))
    fig, ax = plt.subplots(figsize=(7, 3.6))
    names = list(pc); vals = [pc[k]["total"] for k in names]
    ax.bar(names, vals, color=["tab:blue"] * 3 + ["tab:orange"] * 2)
    for i, v in enumerate(vals):
        ax.text(i, v * 1.15, f"{v / 1e6:.2f} triệu", ha="center", fontsize=8)
    ax.set_yscale("log"); ax.set_ylim(top=max(vals) * 4); ax.set_ylabel("Số tham số (thang log)"); ax.set_title("N1: Tổng số tham số (xanh: hướng A, cam: hướng B)")
    ax.tick_params(axis="x", labelsize=8)
    fig.tight_layout(); fig.savefig(FIG_DIR / "N1_params.png", dpi=130); plt.close(fig)


@experiment("N3", "Dropout")
def n3():
    runs = [("a_dropout", "a_dropout có Dropout(0.5)"), ("a_dropout_nodrop", "a_dropout không Dropout")]
    rows = [gap_row(r, n) for r, n in runs]
    save_json(exp_dir("N3") / "metrics.json", {r: {"metrics": meta(r), "history": hist(r)} for r, _ in runs})
    register("N3", [srow("N3", r, meta(r)) for r, _ in runs])
    print(save_table("N3", rows, title="N3: Dropout và khoảng cách train-val (seed 42, 40 epoch, train chấm ở chế độ suy luận)"))
    curves_compare(runs, FIG_DIR / "N3_dropout.png", "N3: a_dropout có và không có Dropout")
    # Lặp lại với 3 seed khởi tạo (42, 43, 44) để biết chênh lệch có vượt nhiễu giữa các lần huấn luyện không
    seeds = []
    for name, base in [("Có Dropout(0.5)", "a_dropout"), ("Không Dropout", "a_dropout_nodrop")]:
        ms = [(r, meta(r), hist(r)) for r in [base, base + "_seed43", base + "_seed44"] if meta(r)]
        f1 = [m["macro_f1"] for _, m, _ in ms]; gap = [h[-1]["val_loss"] - h[-1]["train_eval_loss"] for _, _, h in ms]
        vmin = [min(x["val_loss"] for x in h) for _, _, h in ms]
        seeds.append({"Cấu hình": name, "Số lần chạy": len(ms), "Macro-F1 val từng seed": ", ".join(f"{v:.3f}" for v in f1),
                      "Macro-F1 val (TB ± ĐLC)": f"{np.mean(f1):.3f} ± {np.std(f1):.3f}",
                      "Khoảng cách loss val − train ở epoch 40 (TB ± ĐLC)": f"{np.mean(gap):.3f} ± {np.std(gap):.3f}",
                      "Loss val thấp nhất (TB ± ĐLC)": f"{np.mean(vmin):.3f} ± {np.std(vmin):.3f}"})
    print(save_table("N3", seeds, "table_seeds", title="N3: Lặp lại với 3 seed khởi tạo (cùng cách chia dữ liệu)"))


@experiment("L2-QD", "L2: lưới đầy đủ của a_lenet, a_dropout", outputs=tuple(f"results/L2/table_{m}.md" for m in L2_MODELS["L2-QD"]))
def l2_qd(train: bool = False):
    l2(train, L2_MODELS["L2-QD"], aggregate=False)


EXPS = exps(__name__)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", choices=list(EXPS), nargs="*")
    ap.add_argument("--train", action="store_true", help="L2-QD: huấn luyện các run còn thiếu của lưới")
    args = ap.parse_args()
    for k in (args.only or EXPS):
        print(f"===== {k} =====", flush=True)
        EXPS[k](args.train) if k == "L2-QD" else EXPS[k]()


if __name__ == "__main__":
    main()

"""Lưới bổ sung của Nguyễn Anh Khoa (phần 3: CNN). Chỉ chạy khi gọi tên hoặc `python -m src.run --who khoa --new`.

L9: embedding VGG16 ImageNet đóng băng (trung bình 7×7) × lưới đặc trưng đơn của L1 (KNN 30, LogReg 5), 5-fold CV trên
    train+val, test cho cấu hình chọn theo CV; quy tắc keep_or_replace.
L11: a_lenet ảnh vào {32, 64, 128} × lr {1e-2, 1e-3, 1e-4}: 9 ô × 3 seed.
L12: a_vgg16 đóng băng lr {1e-2, 1e-3, 1e-4, 1e-5}: 4 ô × 3 seed.
L13, L14: bộ tối ưu × kích thước lô quanh ô được chọn ở L11, L12 (OPT_GRID × BATCH_GRID: 12 ô × 3 seed).
Chọn ô: chung.grid.pick_cell (trung bình macro-F1 val 3 seed cao nhất). Tham số ở src/params.py.
Chạy lại là chạy tiếp (run đã có trong results/cnn/, bộ đã có trong results/L9/records.jsonl được bỏ qua).

    python -m src.experiments.khoa.grid_cnn --only L9 L11 L12 L13 L14 --dry-run
    python -m src.experiments.khoa.grid_cnn --only L11 L13
"""
from __future__ import annotations

import argparse

import numpy as np

from ...core.experiment import experiment, exps
from ...core.report_utils import save_table
from ...models.cnn.runs import meta
from ...params import CNN_TRAIN, EMBEDDINGS, SCRATCH_LRS
from ..chung.grid import (CLF_NAME, best, best_by_clf, cells_of, clf_grid, cnn_grid, lr_s, opt_cells, picked,
                          rule_table,
                          run_sets, set_task, variant)


# ---------------------------------------------------------------- L9
def l9_X():
    """Embedding VGG16 của toàn bộ 2471 ảnh (cache data/cache/cnnfeat_a_vgg16.npy dùng chung với a_vgg16)."""
    from ...models.cnn.train import backbone_features
    X = np.asarray(backbone_features("a_vgg16")).mean((1, 2))
    return X, [X.shape[1]]


def l9_tasks():
    return [set_task(label, "embedding", [[f"emb_{k}", {}]], clf_grid([[f"emb_{k}", {}]]), X=l9_X)
            for k, label in EMBEDDINGS.items()]


@experiment("L9", "L9: embedding VGG16 ImageNet × lưới bộ phân lớp của L1", new=True)
def l9(n_jobs: int = -2, dry: bool = False):
    recs = run_sets("L9", l9_tasks(), n_jobs, dry)
    if recs is None:
        return
    rows = []
    for label in EMBEDDINGS.values():
        rs = [r for r in recs if r["feature"] == label]
        b = best(rs)
        rows.append({"Embedding": label, "Số chiều": b["n_features"], **best_by_clf(rs),
                     "Chọn theo CV": f"{CLF_NAME[b['clf']]} {b['config']}",
                     "Macro-F1 test (cấu hình chọn theo CV)": f"{b['test_macro_f1']:.4f}"})
    print(save_table("L9", rows, title="L9: embedding ImageNet đóng băng × lưới bộ phân lớp của L1, macro-F1 5-fold CV "
                                       "(train+val); test chỉ chấm cho cấu hình chọn theo CV"))
    rule_table("L9", [("trad_fusion", best(recs))])


# ---------------------------------------------------------------- L11, L12
def lr_cells(model: str, lrs) -> dict:
    """Lưới cơ sở của `model` × các lr; ô ở lr mặc định (CNN_TRAIN) giữ tên run không hậu tố, ô khác thêm hậu tố _lr<lr>."""
    return {f"{lab}, Learning rate: {lr_s(lr)}": (run, args) if lr == CNN_TRAIN[model][0]
            else variant(run, args, f"lr{lr_s(lr)}", ["--lr", lr_s(lr)])
            for lab, (run, args) in cells_of(model).items() for lr in lrs}


def l11_grids():
    """a_lenet: ảnh vào 32/64/128 × lr của SCRATCH_LRS (9 ô)."""
    return {"a_lenet": lr_cells("a_lenet", SCRATCH_LRS)}


def l12_grids():
    """a_vgg16 đóng băng: 4 mức lr (lưới cơ sở đã gồm lr)."""
    return {"a_vgg16": cells_of("a_vgg16")}


@experiment("L11", "L11: lưới ảnh vào × lr của a_lenet, 3 seed", new=True)
def l11(dry: bool = False, train: bool = True):
    cnn_grid("L11", l11_grids(), train=train, dry=dry)


@experiment("L12", "L12: lưới lr của a_vgg16 đóng băng, 3 seed", new=True)
def l12(dry: bool = False, train: bool = True):
    cnn_grid("L12", l12_grids(), train=train, dry=dry)


# ---------------------------------------------------------------- L13, L14
def opt_grids(code: str, grids: dict, dry: bool = False) -> dict:
    """Bộ tối ưu × lô quanh ô được chọn ở `code` (L11 hoặc L12) của từng mô hình.
    Ô chọn không thuộc lưới hiện tại (results/<code> cũ): dừng; dry thì chỉ báo và bỏ qua mô hình đó."""
    g = {}
    for m, cells in grids.items():
        found = [c for c in cells.values() if c[0] == picked(code, m)]
        if not found:
            msg = f"{code}: ô chọn của {m} ({picked(code, m)}) không thuộc lưới hiện tại, chạy lại {code} trước"
            if dry:
                print(msg + " (dry-run: bỏ qua)")
                continue
            raise SystemExit(msg)
        run, args = found[0]
        g[m] = opt_cells(run, args, meta(run)["lr"])
    return g


@experiment("L13", "L13: bộ tối ưu và kích thước lô (a_lenet)", new=True)
def l13(dry: bool = False, train: bool = True):
    cnn_grid("L13", opt_grids("L11", l11_grids(), dry), train=train, dry=dry)


@experiment("L14", "L14: bộ tối ưu và kích thước lô (a_vgg16)", new=True)
def l14(dry: bool = False, train: bool = True):
    cnn_grid("L14", opt_grids("L12", l12_grids(), dry), train=train, dry=dry)


EXPS = exps(__name__)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", nargs="+", choices=list(EXPS), default=list(EXPS))
    ap.add_argument("--jobs", type=int, default=-2, help="L9: số tiến trình song song (mặc định: mọi nhân trừ một)")
    ap.add_argument("--dry-run", action="store_true",
                    help="chỉ in cấu hình/ô sẽ chạy, không huấn luyện, không ghi results/")
    ap.add_argument("--no-train", action="store_true", help="L11-L14: không huấn luyện, chỉ dựng bảng từ run đã có")
    a = ap.parse_args()
    for k in a.only:
        print(f"===== {k} =====", flush=True)
        if k == "L9":
            EXPS[k](a.jobs, a.dry_run)
        else:
            EXPS[k](a.dry_run, not a.no_train)


if __name__ == "__main__":
    main()

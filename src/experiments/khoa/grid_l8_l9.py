"""Thí nghiệm bổ sung của Nguyễn Anh Khoa (kế hoạch v2 mục A.3). Chỉ chạy khi gọi tên hoặc `python -m src.run --who khoa --new`.

L8a: a_vgg16 đóng băng, lr {1e-2, 1e-3, 1e-4, 1e-5} × tăng cường {không, ngoại tuyến ×2} = 8 ô (4 ô "không" = L2).
L8b: a_vgg16 mở băng block5 (đầu lấy từ run tốt nhất của L8a), lr {1e-4, 1e-5}, không tăng cường; cache đầu ra block4. Cần L8a xong.
L8c: hướng B mức đóng băng (giai đoạn 1), lr {1e-2, 1e-3, 1e-4} cho MobileNetV3 và ResNet50 = 6 ô (lr 1e-3 = run _s1 đã có).
L8d: vòng 2 nhiều seed cho a_vgg16 (ô của L8a + L8b), b_mobilenetv3, b_resnet50 (ô của L2 + L8c); không huấn luyện vòng 1, ô chưa có bị bỏ qua.
     Quy tắc: chung.grid.round2_cells (ngưỡng 0.006), pick_cell; test chấm cho ô được chọn (seed 42 + TB ± ĐLC 3 seed).
L9: embedding ImageNet đóng băng {VGG16 trung bình 7×7, ResNet50 sau GAP, MobileNetV3-Small sau GAP} × lưới đặc trưng đơn của L1
    (KNN 30, LogReg 5, SVM 5) = 120 cấu hình, 5-fold CV trên train+val, test cho cấu hình chọn theo CV; quy tắc keep_or_replace.
Tham số ở src/params.py. Chạy lại là chạy tiếp (run đã có trong results/cnn/, bộ đã có trong results/L9/records.jsonl được bỏ qua).

    python -m src.experiments.khoa.grid_l8_l9 --only L8a L8c L9 --dry-run
    python -m src.experiments.khoa.grid_l8_l9 --only L8a L8c L9 L8b L8d
    python -m src.experiments.khoa.grid_l8_l9 --only L8d --skip b_resnet50     # bỏ vòng 2 của ResNet50 (mục "nên")
"""
from __future__ import annotations

import argparse

import numpy as np

from ...core.experiment import experiment, exps
from ...core.report_utils import pm, save_table
from ...models.cnn.runs import best_run, meta
from ...params import B_S1_LRS, CNN_TRAIN, EMBEDDINGS, FT5_LRS, OFFLINE_AUG
from ..chung.grid import CLF_NAME, best, best_by_clf, cells_of, clf_grid, cnn_grid, lr_s, rule_table, run_sets, set_task, variant


# ---------------------------------------------------------------- L8
def l8a_grid():
    cells = {}
    for lab, (run, args) in cells_of("a_vgg16").items():
        cells[f"{lab}, Tăng cường: không"] = (run, args)
        cells[f"{lab}, Tăng cường: ngoại tuyến ×{OFFLINE_AUG}"] = variant(run, args, f"oaug{OFFLINE_AUG}", ["--offline-aug", str(OFFLINE_AUG)])
    return {"a_vgg16": cells}


def l8b_grid(dry: bool = False):
    frozen = [r for r, _ in l8a_grid()["a_vgg16"].values()]
    if all(meta(r) for r in frozen):
        init = best_run(frozen)
    elif dry:
        init = "<run tốt nhất của L8a>"
    else:
        raise SystemExit("L8b lấy đầu từ run đóng băng tốt nhất của L8a: chạy đủ 8 ô của L8a trước")
    return {"a_vgg16": {f"Mở băng: block5 (đầu từ {init}), Learning rate: {lr_s(lr)}":
                        (f"a_vgg16_ft5_lr{lr_s(lr)}", ["--unfreeze", "block5", "--init-from", init, "--lr", lr_s(lr), "--tag", f"ft5_lr{lr_s(lr)}"])
                        for lr in FT5_LRS}}


def l8c_grid():
    g = {}
    for m in ("b_mobilenetv3", "b_resnet50"):
        base = (f"{m}_s1", ["--stage", "1"])
        g[m] = {f"Đóng băng (giai đoạn 1), Learning rate: {lr_s(lr)}": base if lr == CNN_TRAIN["b_s1"][0] else variant(*base, f"lr{lr_s(lr)}", ["--lr", lr_s(lr)])
                for lr in B_S1_LRS}
    return g


def l8d_grids(dry: bool = False):
    c = l8c_grid()
    return {"a_vgg16": {**l8a_grid()["a_vgg16"], **l8b_grid(dry)["a_vgg16"]},
            **{m: {**{f"Fine-tune (giai đoạn 2), {lab}": ra for lab, ra in cells_of(m).items()}, **c[m]} for m in c}}


@experiment("L8a", "L8a: a_vgg16 đóng băng, lr × tăng cường ngoại tuyến", new=True)
def l8a(dry: bool = False, train: bool = True):
    cnn_grid("L8a", l8a_grid(), train=train, dry=dry)


@experiment("L8b", "L8b: a_vgg16 mở băng block5", new=True)
def l8b(dry: bool = False, train: bool = True):
    cnn_grid("L8b", l8b_grid(dry), train=train, dry=dry)


@experiment("L8c", "L8c: hướng B mức đóng băng, lưới lr", new=True)
def l8c(dry: bool = False, train: bool = True):
    cnn_grid("L8c", l8c_grid(), train=train, dry=dry)


@experiment("L8d", "L8d: vòng 2 nhiều seed cho a_vgg16, b_mobilenetv3, b_resnet50", new=True)
def l8d(dry: bool = False, train: bool = True, skip=()):
    """Chỉ huấn luyện vòng 2: ô vòng 1 thuộc L8a-c (và L2), ô chưa có thì bỏ qua. skip: mô hình bỏ qua lần này (vd. b_resnet50,
    mục "nên", 60-100 phút); mục của nó trong results/L8d/metrics.json (nếu đã có) được giữ."""
    cnn_grid("L8d", {m: c for m, c in l8d_grids(dry).items() if m not in skip}, train=train, round2=True, dry=dry, round1=False)


# ---------------------------------------------------------------- L9
def l9_X(key: str):
    """Embedding của toàn bộ 2471 ảnh (thân ImageNet đóng băng, cache data/cache/cnnfeat_<mô hình>.npy dùng chung với giai đoạn 1)."""
    from ...models.cnn.train import backbone_features
    F = np.asarray(backbone_features({"vgg16": "a_vgg16", "resnet50": "b_resnet50", "mobilenetv3": "b_mobilenetv3"}[key]))
    X = F.mean((1, 2)) if key == "vgg16" else F
    return X, [X.shape[1]]


def l9_tasks():
    return [set_task(label, "embedding", [[f"emb_{k}", {}]], clf_grid([[f"emb_{k}", {}]]), X=lambda k=k: l9_X(k)) for k, label in EMBEDDINGS.items()]


@experiment("L9", "L9: embedding ImageNet × lưới bộ phân lớp của L1", new=True)
def l9(n_jobs: int = -2, dry: bool = False):
    recs = run_sets("L9", l9_tasks(), n_jobs, dry)
    if recs is None:
        return
    rows = []
    for label in EMBEDDINGS.values():
        rs = [r for r in recs if r["feature"] == label]
        b = best(rs)
        rows.append({"Embedding": label, "Số chiều": b["n_features"], **best_by_clf(rs),
                     "Chọn theo CV": f"{CLF_NAME[b['clf']]} {b['config']}", "Macro-F1 test (cấu hình chọn theo CV)": f"{b['test_macro_f1']:.4f}"})
    print(save_table("L9", rows, title="L9: embedding ImageNet đóng băng × lưới bộ phân lớp của L1, macro-F1 5-fold CV (train+val); test chỉ chấm cho cấu hình chọn theo CV"))
    rule_table("L9", [("trad_fusion", best(recs))])


EXPS = exps(__name__)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", nargs="+", choices=list(EXPS), default=list(EXPS))
    ap.add_argument("--jobs", type=int, default=-2, help="L9: số tiến trình song song (mặc định: mọi nhân trừ một)")
    ap.add_argument("--dry-run", action="store_true", help="chỉ in cấu hình/ô sẽ chạy, không huấn luyện, không ghi results/")
    ap.add_argument("--no-train", action="store_true", help="L8: không huấn luyện, chỉ dựng bảng từ run đã có")
    ap.add_argument("--skip", nargs="+", default=[], choices=["a_vgg16", "b_mobilenetv3", "b_resnet50"],
                    help="L8d: bỏ qua các mô hình này (vd. --skip b_resnet50)")
    a = ap.parse_args()
    for k in a.only:
        print(f"===== {k} =====", flush=True)
        if k == "L9":
            EXPS[k](a.jobs, a.dry_run)
        elif k == "L8d":
            EXPS[k](a.dry_run, not a.no_train, a.skip)
        else:
            EXPS[k](a.dry_run, not a.no_train)


if __name__ == "__main__":
    main()

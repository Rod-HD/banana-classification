"""Thí nghiệm bổ sung của Hoàng Quốc Duy (kế hoạch v2 mục A.3). Chỉ chạy khi gọi tên hoặc `python -m src.run --who quocduy --new`.

L6: số bin histogram (Hist RGB 16/32/64 mỗi kênh, Hist HSV 4/8/16 mỗi kênh, Hist H-S 4/8/16 mỗi kênh; 3 mức đã có ở L1) × lưới đặc trưng
    đơn của L1 (50): 300 cấu hình. Quy tắc chọn: chung.grid.keep_or_replace so với trad_color → table_rule.md.
L7: a_lenet ảnh vào {32, 64, 128} × tăng cường × lr {1e-2, 1e-3, 1e-4} (18 ô, 6 ô lr 1e-3 = L2); a_dropout Dropout × tăng cường × lr
    (12 ô, 4 đã có). Vòng 1 seed 42; vòng 2: ô có macro-F1 val >= cao nhất - 0.006 chạy thêm seed 43, 44; chọn theo chung.grid.pick_cell.
Tham số ở src/params.py. Chạy lại là chạy tiếp (L6: results/L6/records.jsonl; L7: run đã có trong results/cnn/ không huấn luyện lại).
L7 (tùy chọn, ảnh xám): chưa có mã; huấn luyện tay bằng `python -m src.models.cnn.train --model a_lenet --gray --tag gray ...`.

    python -m src.experiments.quocduy.grid_l6_l7 --only L6 L7 --dry-run
    python -m src.experiments.quocduy.grid_l6_l7 --only L6 L7
"""
from __future__ import annotations

import argparse

from ...core.experiment import experiment, exps
from ...core.report_utils import save_table
from ...params import CNN_TRAIN, COLOR_BINS_GRID, HS_BINS, HSV_BINS, RGB_BINS, SCRATCH_LRS
from ..chung.grid import COLOR, best, best_by_clf, cells_of, clf_grid, cnn_grid, load_l1, lr_s, rule_table, run_sets, set_task, variant

LABEL = {p[0]: n for n, p in COLOR.items()}                          # rgb_hist -> "Hist RGB"
DEFAULT = {"rgb_hist": RGB_BINS, "hsv_hist": HSV_BINS, "hs_hist": HS_BINS}


# ---------------------------------------------------------------- L6
def bins_name(feat, b):
    return f"{LABEL[feat]} ({'×'.join(map(str, b)) if isinstance(b, tuple) else b} bin)"


def l6_tasks():
    """Biến thể mới truyền bins tường minh (khóa cache mới); mức mặc định (= L1, tham số rỗng) không chạy lại."""
    return [set_task(bins_name(f, b), "màu", [p], clf_grid([p])) for f, bs in COLOR_BINS_GRID.items() for b in bs if b != DEFAULT[f]
            for p in [[f, {"bins": list(b) if isinstance(b, tuple) else b}]]]


@experiment("L6", "L6: số bin histogram × bộ phân lớp", new=True)
def l6(n_jobs: int = -2, dry: bool = False):
    recs = run_sets("L6", l6_tasks(), n_jobs, dry)
    if recs is None:
        return
    l1 = load_l1()
    rows = []
    for f, bs in COLOR_BINS_GRID.items():
        for b in bs:
            old = b == DEFAULT[f]
            rs = [r for r in (l1 if old else recs) if r["feature"] == (LABEL[f] if old else bins_name(f, b))]
            rows.append({"Đặc trưng": bins_name(f, b), "Số chiều": rs[0]["n_features"], **best_by_clf(rs), "Nguồn": "L1" if old else "L6"})
    print(save_table("L6", rows, title="L6: số bin histogram × bộ phân lớp, macro-F1 5-fold CV của cấu hình tốt nhất mỗi bộ phân lớp"))
    rule_table("L6", [("trad_color", best(recs))])


# ---------------------------------------------------------------- L7
def l7_grids():
    """{mô hình: {nhãn ô: (run, args)}}: lưới L2 (lr mặc định 1e-3, giữ nguyên tên run) × các lr của SCRATCH_LRS."""
    g = {}
    for model in ("a_lenet", "a_dropout"):
        g[model] = {f"{lab}, Learning rate: {lr_s(lr)}": (run, args) if lr == CNN_TRAIN[model][0] else variant(run, args, f"lr{lr_s(lr)}", ["--lr", lr_s(lr)])
                    for lab, (run, args) in cells_of(model).items() for lr in SCRATCH_LRS}
    return g


@experiment("L7", "L7: lưới lr của a_lenet, a_dropout và vòng 2 nhiều seed", new=True)
def l7(dry: bool = False, train: bool = True):
    cnn_grid("L7", l7_grids(), train=train, round2=True, dry=dry)


EXPS = exps(__name__)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", nargs="+", choices=list(EXPS), default=list(EXPS))
    ap.add_argument("--jobs", type=int, default=-2, help="L6: số tiến trình song song (mặc định: mọi nhân trừ một)")
    ap.add_argument("--dry-run", action="store_true", help="chỉ in cấu hình/ô sẽ chạy, không huấn luyện, không ghi results/")
    ap.add_argument("--no-train", action="store_true", help="L7: không huấn luyện, chỉ dựng bảng từ run đã có")
    a = ap.parse_args()
    for k in a.only:
        print(f"===== {k} =====", flush=True)
        EXPS[k](a.jobs, a.dry_run) if k == "L6" else EXPS[k](a.dry_run, not a.no_train)


if __name__ == "__main__":
    main()

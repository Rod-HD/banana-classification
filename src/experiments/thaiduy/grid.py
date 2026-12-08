"""Lưới bổ sung của Nguyễn Thái Duy (phần 1: màu, toán tử cạnh, KNN, phân đoạn). Chỉ chạy khi gọi tên hoặc
`python -m src.run --who thaiduy --new`.

L5: vùng ảnh đưa vào rút đặc trưng (nền phẳng, cắt theo khung bao của mask S1, cả hai; toàn ảnh = L1, không chạy lại)
    × 11 đặc trưng đơn + 6 cặp màu + HOG × lưới L1. Cấu hình tốt nhất theo CV của mỗi mức chấm thêm test gốc và test nền
    hoán đổi.
L6: số bin histogram (Hist RGB 16/32/64 mỗi kênh, Hist HSV 4/8/16 mỗi kênh, Hist H-S 4/8/16 mỗi kênh; 3 mức đã có ở L1)
    × lưới đặc trưng đơn của L1. Quy tắc chọn: chung.grid.keep_or_replace so với trad_color → table_rule.md.
L10: số màu chủ đạo, mức lượng tử và ngưỡng của CCV, dùng riêng và ghép với HOG (lưới bộ phân lớp của L1); cấu hình
    thắng theo keep_or_replace được ghi vào results/select_traditional/selected.json (chung.grid.adopt).
Tham số ở src/params.py. Chạy lại là chạy tiếp (results/<mã>/records.jsonl).

    python -m src.experiments.thaiduy.grid --only L5 L6 L10 --dry-run
    python -m src.experiments.thaiduy.grid --only L5 L6 L10
"""
from __future__ import annotations

import argparse

import numpy as np

from ...core.data import dev_and_test, load_split
from ...core.experiment import experiment, exps
from ...core.metrics import compute_metrics
from ...core.report_utils import exp_dir, pm, save_json, save_table
from ...models.traditional import build_clf, features_all, features_of_images
from ...params import (CCV_GRID, CCV_LEVELS, CCV_TAU, COLOR_BINS_GRID, DOMINANT_GRID, DOMINANT_K, HS_BINS, HSV_BINS,
                       L5_LEVELS, RGB_BINS)
from ..chung.grid import (CLF_NAME, COLOR, HOG, adopt, best, best_by_clf, clf_grid, feature_sets, load_l1, rule_table,
                          run_sets, set_task)

LABEL = {p[0]: n for n, p in COLOR.items()}                          # rgb_hist -> "Hist RGB"
DEFAULT = {"rgb_hist": RGB_BINS, "hsv_hist": HSV_BINS, "hs_hist": HS_BINS}


def f4(r):
    return pm(r["macro_f1"], r["macro_f1_std"], 4)


# ---------------------------------------------------------------- L5
def l5_sets():
    """11 đặc trưng đơn + 6 cặp màu + HOG của L1."""
    return [s for s in feature_sets() if len(s[2]) == 1 or s[2][1] == HOG]


def l5_tasks():
    return [set_task(n, f, p, clf_grid(p), key=f"{lv}: {n}", variant=f"l5_{lv}", extra={"level": lv})
            for lv in L5_LEVELS for n, f, p in l5_sets()]


def swap_test(rec) -> float:
    """Macro-F1 trên test nền hoán đổi (core.stress: quả ghép lên nền của ảnh lớp khác), ảnh qua cùng vùng ảnh với mức
    của rec; học trên train+val."""
    from ...core.stress import stress_sets
    from ...core.transforms import region
    cfg, lv = rec["cfg"], rec.get("level")
    dev, _ = dev_and_test()
    Xall, dims = features_all(cfg, f"l5_{lv}" if lv else "clean")
    imgs = stress_sets("test")["swapbg"]                       # theo thứ tự load_split("test")
    if lv:
        imgs = np.stack([region(np.asarray(im), None, lv) for im in imgs])
    clf = build_clf(cfg, dims).fit(Xall[dev["idx"].values], dev["label_id"].values)
    return compute_metrics(load_split("test")["label_id"].values,
                           clf.predict(features_of_images(cfg, imgs)))["macro_f1"]


@experiment("L5", "L5: vùng ảnh đưa vào rút đặc trưng (tách nền, cắt theo quả)", new=True)
def l5(n_jobs: int = -2, dry: bool = False):
    recs = run_sets("L5", l5_tasks(), n_jobs, dry)
    if recs is None:
        return
    names = [n for n, _, _ in l5_sets()]
    by_level = {"Toàn ảnh": [r for r in load_l1() if r["feature"] in names]}      # = L1, không chạy lại
    by_level.update({L5_LEVELS[lv]: [r for r in recs if r["level"] == lv] for lv in L5_LEVELS})
    rows, raw = [], {}
    for lv, rs in by_level.items():
        b = best(rs)
        sw = swap_test(b)
        raw[lv] = {"best": {k: v for k, v in b.items() if k != "cfg"}, "cfg": b["cfg"], "test_swapbg_macro_f1": sw}
        rows.append({"Vùng ảnh": lv,
                     "Cấu hình tốt nhất (theo CV)": f"{b['feature']} + {CLF_NAME[b['clf']]} {b['config']}",
                     "Macro-F1 5-fold CV": f4(b),
                     "Macro-F1 test gốc": f"{b['test_macro_f1']:.4f}", "Macro-F1 test nền hoán đổi": f"{sw:.4f}"})
    print(save_table("L5", rows, title=("L5: vùng ảnh đưa vào rút đặc trưng; chọn theo 5-fold CV, test gốc và test nền "
                                        "hoán đổi chỉ chấm cho cấu hình được chọn")))
    feat_rows = [dict({"Bộ đặc trưng": n},
                      **{lv: f"{best([r for r in rs if r['feature'] == n])['macro_f1']:.4f}"
                         for lv, rs in by_level.items()}) for n in names]
    save_table("L5", feat_rows, "table_features",
               title="L5: macro-F1 5-fold CV tốt nhất của từng bộ đặc trưng theo vùng ảnh")
    save_json(exp_dir("L5") / "summary.json", raw)
    rule_table("L5", [("trad_fusion", best([r for r in recs if r["level"] == lv])) for lv in L5_LEVELS])


# ---------------------------------------------------------------- L6
def bins_name(feat, b):
    return f"{LABEL[feat]} ({'×'.join(map(str, b)) if isinstance(b, tuple) else b} bin)"


def l6_tasks():
    """Biến thể mới truyền bins tường minh (khóa cache mới); mức mặc định (= L1, tham số rỗng) không chạy lại."""
    return [set_task(bins_name(f, b), "màu", [p], clf_grid([p])) for f, bs in COLOR_BINS_GRID.items() for b in bs
            if b != DEFAULT[f]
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
            rows.append({"Đặc trưng": bins_name(f, b), "Số chiều": rs[0]["n_features"], **best_by_clf(rs),
                         "Nguồn": "L1" if old else "L6"})
    print(save_table("L6", rows, title=("L6: số bin histogram × bộ phân lớp, macro-F1 5-fold CV của cấu hình tốt nhất "
                                        "mỗi bộ phân lớp")))
    rule_table("L6", [("trad_color", best(recs))])


# ---------------------------------------------------------------- L10
def l10_variants():
    """[(tên, tham số, có sẵn ở L1)]; biến thể mặc định (= L1) không chạy lại."""
    out = [(f"Màu chủ đạo (k={k})", ["dominant", {"k": k}], "Màu chủ đạo" if k == DOMINANT_K else None)
           for k in DOMINANT_GRID]
    return out + [(f"CCV ({n} mức, ngưỡng {100 * t:g}%)", ["ccv", {"n_levels": n, "tau_frac": t}],
                   "CCV" if (n, t) == (CCV_LEVELS, CCV_TAU) else None)
                  for n in CCV_GRID["levels"] for t in CCV_GRID["tau"]]


def l10_tasks():
    return [set_task(n + sfx, fam, parts, clf_grid(parts)) for n, p, old in l10_variants() if not old
            for sfx, fam, parts in (("", "màu", [p]), (" + HOG", "ghép", [p, HOG]))]


@experiment("L10", "L10: tham số màu chủ đạo và CCV", new=True)
def l10(n_jobs: int = -2, dry: bool = False):
    recs = run_sets("L10", l10_tasks(), n_jobs, dry)
    if recs is None:
        return
    l1, rows = load_l1(), []
    for n, _, old in l10_variants():
        for sfx in ("", " + HOG"):
            rs = [r for r in (l1 if old else recs) if r["feature"] == (old or n) + sfx]
            rows.append({"Đặc trưng": n + sfx, "Số chiều": rs[0]["n_features"], **best_by_clf(rs),
                         "Nguồn": "L1" if old else "L10"})
    print(save_table("L10", rows,
                     title="L10: tham số màu chủ đạo và CCV, riêng và ghép HOG, macro-F1 5-fold CV của cấu "
                                        "hình tốt nhất mỗi bộ phân lớp"))
    cands = [("trad_color", best([r for r in recs if r["family"] == "màu"])),
             ("trad_fusion", best([r for r in recs if r["family"] == "ghép"]))]
    rule_table("L10", cands)
    print("L10 thay trong selected.json:", adopt("L10", cands) or "không")


EXPS = exps(__name__)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", nargs="+", choices=list(EXPS), default=list(EXPS))
    ap.add_argument("--jobs", type=int, default=-2, help="số tiến trình song song (mặc định: mọi nhân trừ một)")
    ap.add_argument("--dry-run", action="store_true",
                    help="chỉ in số cấu hình sẽ chạy, không đọc ảnh, không ghi results/")
    a = ap.parse_args()
    for k in a.only:
        print(f"===== {k} =====", flush=True)
        EXPS[k](a.jobs, a.dry_run)


if __name__ == "__main__":
    main()

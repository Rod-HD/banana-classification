"""Thí nghiệm bổ sung của Nguyễn Thái Duy (kế hoạch v2 mục A.3). Chỉ chạy khi gọi tên hoặc `python -m src.run --who thaiduy --new`.

L4a: C mở rộng (LogReg C ∈ {1000, 10000}, Linear SVM C ∈ {100, 1000}) trên 41 bộ đặc trưng của L1, bộ ghép chạy cả 2 cách ghép: 284 cấu hình.
L4b: ghép 3 phần màu + cạnh + HOG (24 bộ) và cạnh + HOG (4 bộ); mỗi bộ lưới ghép của L1 (60) + C mở rộng (8): 1904 cấu hình.
L4c: HOG kích thước × cell × số bin (12 biến thể, 64×128/8/9 lấy từ L1) × lưới đặc trưng đơn (50): 550 cấu hình.
L5: vùng ảnh đưa vào rút đặc trưng (nền phẳng, cắt theo khung bao của mask S1, cả hai; toàn ảnh = L1, không chạy lại) × 11 đặc trưng đơn
    + 6 cặp màu + HOG × lưới L1: 2520 cấu hình. Cấu hình tốt nhất theo CV của mỗi mức chấm thêm test gốc và test nền hoán đổi.
Mọi tham số ở src/params.py; quy tắc chọn (ghi trước khi chạy) ở src/experiments/chung/grid.py: keep_or_replace → table_rule.md.
Chạy lại là chạy tiếp: bộ đặc trưng đã có trong results/<mã>/records.jsonl được bỏ qua.

    python -m src.experiments.thaiduy.grid_l4_l5 --only L4a --dry-run
    python -m src.experiments.thaiduy.grid_l4_l5 --only L4a L4b L4c L5
"""
from __future__ import annotations

import argparse
from collections import defaultdict

import numpy as np

from ...core.data import dev_and_test, load_split
from ...core.experiment import experiment, exps
from ...core.metrics import compute_metrics
from ...core.report_utils import exp_dir, pm, save_json, save_table
from ...models.traditional import build_clf, features_all, features_of_images
from ...params import HOG_GRID, L5_LEVELS, LOGREG_C_EXT, SVM_C_EXT
from ..chung.grid import (CLF_NAME, COLOR, CS_LR, CS_SVM, FAMILY_MODEL, HOG, SHAPE, best, best_by_clf, clf_grid, feature_sets, load_l1,
                          rule_table, run_sets, set_task)

EXT = dict(cs_lr=LOGREG_C_EXT, cs_svm=SVM_C_EXT, knn=False)     # chỉ phần C mở rộng của lưới
FUSION = {None: "-", "plain": "z-score chung", "balanced": "chuẩn hóa từng phần"}
EDGES = {n: p for n, p in SHAPE.items() if n != "HOG"}


def f4(r):
    return pm(r["macro_f1"], r["macro_f1_std"], 4)


# ---------------------------------------------------------------- L4a
def l4a_tasks():
    return [set_task(n, f, p, clf_grid(p, **EXT)) for n, f, p in feature_sets()]


@experiment("L4a", "L4a: C mở rộng của LogReg, Linear SVM trên 41 bộ đặc trưng", new=True)
def l4a(n_jobs: int = -2, dry: bool = False):
    recs = run_sets("L4a", l4a_tasks(), n_jobs, dry)
    if recs is None:
        return
    key = lambda r: (r["feature"], r["clf"], r["cfg"].get("fusion"))
    old = defaultdict(list)
    for r in load_l1():
        if r["clf"] != "knn":
            old[key(r)].append(r)
    new = defaultdict(list)
    for r in recs:
        new[key(r)].append(r)
    rows, agg = [], defaultdict(list)
    for k, rs in new.items():
        b1, b = best(old[k]), best(old[k] + rs)              # hòa: giữ cấu hình của L1 (C nhỏ hơn)
        top = max(CS_LR if k[1] == "logreg" else CS_SVM)
        rows.append({"Bộ đặc trưng": k[0], "Họ": rs[0]["family"], "Bộ phân lớp": CLF_NAME[k[1]], "Cách ghép": FUSION[k[2]],
                     "Tốt nhất, lưới L1": f"{f4(b1)} (C={b1['cfg']['cparams']['C']:g})", "Tốt nhất, có C mở rộng": f"{f4(b)} (C={b['cfg']['cparams']['C']:g})",
                     "Chênh": f"{b['macro_f1'] - b1['macro_f1']:+.4f}"})
        agg[rs[0]["family"], CLF_NAME[k[1]], FUSION[k[2]]].append((b1["cfg"]["cparams"]["C"] == top, b is not b1, b["macro_f1"] - b1["macro_f1"]))
    save_table("L4a", rows, "table_sets", title="L4a: từng bộ đặc trưng, LogReg và Linear SVM: tốt nhất trong lưới C của L1 so với khi thêm C mở rộng (macro-F1 5-fold CV)")
    summ = [{"Họ": f, "Bộ phân lớp": c, "Cách ghép": fu, "Số bộ đặc trưng": len(v), "Số bộ có C tốt nhất ở biên trên của L1": sum(a for a, _, _ in v),
             "Số bộ có C tốt nhất ở mức mới": sum(b for _, b, _ in v), "Chênh trung bình": f"{np.mean([d for *_, d in v]):+.4f}",
             "Chênh lớn nhất": f"{max(d for *_, d in v):+.4f}"} for (f, c, fu), v in agg.items()]
    print(save_table("L4a", summ, title="L4a: thêm C ∈ {1000, 10000} (LogReg) và {100, 1000} (Linear SVM): C tốt nhất có vượt biên lưới L1 không"))
    sel = [r for r in load_l1() + recs if r["feature"] == "Hist H-S + HOG" and r["clf"] == "logreg" and r["cfg"].get("fusion") == "balanced"]
    save_table("L4a", [{"C": f"{r['cfg']['cparams']['C']:g}", "Macro-F1 (5-fold CV)": f4(r), "Nguồn": "L4a" if r in recs else "L1"} for r in sel], "table_selected",
               title="L4a: cấu hình đã chốt (Hist H-S + HOG, LogReg, chuẩn hóa từng phần) theo C")
    rule_table("L4a", [(FAMILY_MODEL[f], best([r for r in recs if r["family"] == f])) for f in FAMILY_MODEL])


# ---------------------------------------------------------------- L4b
def l4b_sets():
    sets = [(f"{c} + {e} + HOG", "ghép 3 phần", [pc, pe, HOG]) for c, pc in COLOR.items() for e, pe in EDGES.items()]
    return sets + [(f"{e} + HOG", "cạnh + HOG", [pe, HOG]) for e, pe in EDGES.items()]


def l4b_tasks():
    return [set_task(n, f, p, clf_grid(p) + clf_grid(p, **EXT)) for n, f, p in l4b_sets()]


@experiment("L4b", "L4b: ghép 3 phần màu + cạnh + HOG, cạnh + HOG", new=True)
def l4b(n_jobs: int = -2, dry: bool = False):
    recs = run_sets("L4b", l4b_tasks(), n_jobs, dry)
    if recs is None:
        return
    l1 = load_l1()
    ref = lambda name: best([r for r in l1 if r["feature"] == name])
    rows = []
    for name, fam, _ in l4b_sets():
        b = best([r for r in recs if r["feature"] == name])
        base = ref(name.split(" + ")[0] + " + HOG") if fam == "ghép 3 phần" else ref("HOG")     # bỏ phần cạnh ra thì còn gì (L1)
        rows.append({"Bộ đặc trưng": name, "Loại": fam, "Số chiều": b["n_features"], "Tốt nhất": f"{f4(b)} ({CLF_NAME[b['clf']]} {b['config']})",
                     "Bỏ phần cạnh (L1)": f"{f4(base)} ({base['feature']})", "Chênh (thêm cạnh)": f"{b['macro_f1'] - base['macro_f1']:+.4f}"})
    print(save_table("L4b", rows, title="L4b: ghép thêm vector cạnh, macro-F1 5-fold CV của cấu hình tốt nhất (lưới ghép của L1 + C mở rộng)"))
    rule_table("L4b", [("trad_fusion", best(recs))])


# ---------------------------------------------------------------- L4c
def hog_part(size, cell, bins):
    return ["hog", {"size": list(size), "cell": cell, "bins": bins}]        # đúng 3 khóa như L1: biến thể 64×128/8/9 trùng khóa cache cũ


def hog_name(size, cell, bins):
    return f"HOG {size[0]}×{size[1]}, cell {cell}, {bins} bin"


HOG_VARIANTS = [(s, c, b) for s in HOG_GRID["size"] for c in HOG_GRID["cell"] for b in HOG_GRID["bins"]]


def l4c_tasks():
    return [set_task(hog_name(*v), "HOG", [hog_part(*v)], clf_grid([hog_part(*v)])) for v in HOG_VARIANTS if hog_part(*v) != HOG]


@experiment("L4c", "L4c: tham số HOG × bộ phân lớp", new=True)
def l4c(n_jobs: int = -2, dry: bool = False):
    recs = run_sets("L4c", l4c_tasks(), n_jobs, dry)
    if recs is None:
        return
    old = [r for r in load_l1() if r["feature"] == "HOG"]
    rows = []
    for v in HOG_VARIANTS:
        rs = old if hog_part(*v) == HOG else [r for r in recs if r["feature"] == hog_name(*v)]
        rows.append({"Kích thước (rộng×cao)": f"{v[0][0]}×{v[0][1]}", "Cell": v[1], "Số bin": v[2], "Số chiều": rs[0]["n_features"],
                     **best_by_clf(rs), "Nguồn": "L1" if rs is old else "L4c"})
    print(save_table("L4c", rows, title="L4c: tham số HOG × bộ phân lớp, macro-F1 5-fold CV của cấu hình tốt nhất mỗi bộ phân lớp"))
    rule_table("L4c", [("trad_hog", best(recs))])


# ---------------------------------------------------------------- L5
def l5_sets():
    """11 đặc trưng đơn + 6 cặp màu + HOG của L1."""
    return [s for s in feature_sets() if len(s[2]) == 1 or s[2][1] == HOG]


def l5_tasks():
    return [set_task(n, f, p, clf_grid(p), key=f"{lv}: {n}", variant=f"l5_{lv}", extra={"level": lv}) for lv in L5_LEVELS for n, f, p in l5_sets()]


def swap_test(rec) -> float:
    """Macro-F1 trên test nền hoán đổi (core.stress: quả ghép lên nền của ảnh lớp khác), ảnh qua cùng vùng ảnh với mức của rec; học trên train+val."""
    from ...core.stress import stress_sets
    from ...core.transforms import region
    cfg, lv = rec["cfg"], rec.get("level")
    dev, _ = dev_and_test()
    Xall, dims = features_all(cfg, f"l5_{lv}" if lv else "clean")
    imgs = stress_sets("test")["swapbg"]                       # theo thứ tự load_split("test")
    if lv:
        imgs = np.stack([region(np.asarray(im), None, lv) for im in imgs])
    clf = build_clf(cfg, dims).fit(Xall[dev["idx"].values], dev["label_id"].values)
    return compute_metrics(load_split("test")["label_id"].values, clf.predict(features_of_images(cfg, imgs)))["macro_f1"]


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
        rows.append({"Vùng ảnh": lv, "Cấu hình tốt nhất (theo CV)": f"{b['feature']} + {CLF_NAME[b['clf']]} {b['config']}", "Macro-F1 5-fold CV": f4(b),
                     "Macro-F1 test gốc": f"{b['test_macro_f1']:.4f}", "Macro-F1 test nền hoán đổi": f"{sw:.4f}"})
    print(save_table("L5", rows, title="L5: vùng ảnh đưa vào rút đặc trưng; chọn theo 5-fold CV, test gốc và test nền hoán đổi chỉ chấm cho cấu hình được chọn"))
    feat_rows = [dict({"Bộ đặc trưng": n}, **{lv: f"{best([r for r in rs if r['feature'] == n])['macro_f1']:.4f}" for lv, rs in by_level.items()}) for n in names]
    save_table("L5", feat_rows, "table_features", title="L5: macro-F1 5-fold CV tốt nhất của từng bộ đặc trưng theo vùng ảnh")
    save_json(exp_dir("L5") / "summary.json", raw)
    rule_table("L5", [("trad_fusion", best([r for r in recs if r["level"] == lv])) for lv in L5_LEVELS])


EXPS = exps(__name__)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", nargs="+", choices=list(EXPS), default=list(EXPS))
    ap.add_argument("--jobs", type=int, default=-2, help="số tiến trình song song (mặc định: mọi nhân trừ một)")
    ap.add_argument("--dry-run", action="store_true", help="chỉ in số cấu hình sẽ chạy, không đọc ảnh, không ghi results/")
    a = ap.parse_args()
    for k in a.only:
        print(f"===== {k} =====", flush=True)
        EXPS[k](a.jobs, a.dry_run)


if __name__ == "__main__":
    main()

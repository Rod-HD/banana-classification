"""Kiểm tra nhanh src/experiments/chung/grid.py (assert thuần): python -m tests.test_exp_grid"""
from src.experiments.chung.grid import CNN_RUNS, COLOR, SHAPE, best, clf_grid, describe, feature_sets, paired

# 1. bộ đặc trưng
sets = feature_sets()
assert len(sets) == 41 and len({n for n, _, _ in sets}) == 41
assert sum(len(p) == 1 for _, _, p in sets) == 11 and sum(len(p) == 2 for _, _, p in sets) == 30
assert len(COLOR) == 6 and len(SHAPE) == 5

# 2. kích thước lưới
assert len(clf_grid([["moments", {}]])) == 35                # KNN 30 + LogReg 5
assert len(clf_grid([["hsv_hist", {}]])) == 45 and len(clf_grid([SHAPE["HOG"]])) == 45
fused = clf_grid([COLOR["Hist HSV"], SHAPE["HOG"]])
assert len(fused) == 50 and sum(c["fusion"] == "plain" for c in fused) == 25
assert sum(c["fusion"] == "balanced" for c in fused) == 25
assert sum(len(clf_grid(p)) for _, _, p in sets) == 1925
assert {c["clf"] for _, _, p in sets for c in clf_grid(p)} == {"knn", "logreg"}

# 3. describe phân biệt các cấu hình
for _, _, p in sets:
    d = [describe(c) for c in clf_grid(p)]
    assert len(set(d)) == len(d)


# 4. paired
def rec(f1, k, tag, fusion=None, scale="standard"):
    cfg = {"clf": "knn", "scale": scale, "cparams": {"n_neighbors": k, "metric": tag}}
    if fusion:
        cfg["fusion"] = fusion
    return {"feature": "X", "family": "màu", "clf": "knn", "cfg": cfg, "macro_f1": f1}


recs = [rec(0.9, 3, "m1"), rec(0.8, 1, "m1"), rec(0.7, 3, "m2"), rec(0.6, 1, "m2"),
        rec(0.5, 3, "m3"), rec(0.6, 1, "m3"), rec(0.9, 3, "m4"), rec(0.7, 1, "m4"),
        rec(0.9, 3, "orphan")]                         # thiếu cặp: bị bỏ qua
p = paired(recs, "n_neighbors", 3, 1)
assert p["n"] == 4 and p["win_a"] == 0.75 and p["win_b"] == 0.25 and p["tie"] == 0
assert abs(p["mean"] - (0.1 + 0.1 - 0.1 + 0.2) / 4) < 1e-9
assert paired([rec(0.9, 3, "m1")], "n_neighbors", 3, 1) is None
# đặc trưng ghép: scale khác nhau giữa hai mức fusion vẫn ghép cặp được
fr = [rec(0.9, 3, "m", "balanced", "unit"), rec(0.8, 3, "m", "plain", "standard")]
pf = paired(fr, "fusion", "balanced", "plain")
assert pf["n"] == 1 and pf["win_a"] == 1.0

# 5. best: hòa thì lấy bản ghi đầu
t = [{"macro_f1": 0.5, "i": 0}, {"macro_f1": 0.9, "i": 1}, {"macro_f1": 0.9, "i": 2}]
assert best(t)["i"] == 1

# 6. CNN_RUNS
names = []
for m, spec in CNN_RUNS.items():
    for key, (run, args) in spec["cells"].items():
        assert len(key) == len(spec["factors"]) and isinstance(run, str) and isinstance(args, list)
        names.append(run)
assert len(names) == len(set(names))
print("ok")

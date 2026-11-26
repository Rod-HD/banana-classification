"""Lưới đầy đủ (full factorial): mọi lựa chọn được so với mọi phương án thay thế trong cùng một bảng.
File này giữ phần dùng chung của lưới và các bước tổng hợp; phần chạy lưới của từng người nằm trong thư mục của người đó.

L1: mọi đặc trưng đơn và mọi cặp ghép (màu × hình dạng), với mọi cấu hình KNN, Logistic Regression,
    Linear SVM; 5-fold CV trên train+val. Mỗi họ ghi results/L1/records/<họ>.json: họ màu do
    src.experiments.quocduy.color_grid (L1-QD), họ cạnh/HOG/ghép do src.experiments.thaiduy.grid (L1-TD).
    Mã L1 ở đây gộp records/ thành results/L1/metrics.json rồi dựng bảng.
L3: (src.experiments.thaiduy.grid) mỗi cấu hình của L1 được chấm thêm trên test, để đo mức lạc quan nếu chọn theo test.
L2: bảng giai thừa của từng CNN (kích thước ảnh, Dropout, tăng cường ảnh, learning rate), gom từ results/cnn/.
    Bảng của từng mô hình: L2-QD (quocduy.cnn_scratch), L2-K (khoa.cnn_pretrained), các run còn thiếu huấn luyện bằng `--train`
    (lệnh nằm trong CNN_RUNS). Mã L2 ở đây ghi bảng tổng. cnn (--only RUNS): bảng mọi lần huấn luyện trong results/cnn/.

    python -m src.experiments.chung.grid --only L1            # gộp records/ rồi dựng bảng L1
    python -m src.experiments.chung.grid --only L1 --tables   # chỉ dựng lại bảng (từ records/, thiếu thì metrics.json)
    python -m src.experiments.chung.grid --only L2 RUNS
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import warnings
from collections import defaultdict

import numpy as np
from joblib import Parallel, delayed

from ...models.cnn.runs import meta, srow
from ...config import FIG_DIR, RESULTS_DIR
from ...core.cv import cv_eval
from ...core.data import dev_and_test
from ...core.experiment import all_features, experiment, register
from ...core.metrics import compute_metrics
from ...core.report_utils import exp_dir, plt, pm, save_json, save_table
from ...models.traditional import _params, build_clf, features_all
from ...params import CNN_SEEDS, HOG as HOG_P, KNN_K, KNN_WEIGHTS, LOGREG_C, SEED, SEED_TOL, SVM_C

HOG = ["hog", {"size": list(HOG_P["size"]), "cell": HOG_P["cell"], "bins": HOG_P["bins"]}]   # dict này nằm trong khóa cache: giữ đúng 3 khóa
COLOR = {"Hist RGB": ["rgb_hist", {}], "Hist HSV": ["hsv_hist", {}], "Hist H-S": ["hs_hist", {}],
         "Moment màu": ["moments", {}], "Màu chủ đạo": ["dominant", {}], "CCV": ["ccv", {}]}
SHAPE = {"Cạnh Roberts": ["edge", {"op": "roberts"}], "Cạnh Prewitt": ["edge", {"op": "prewitt"}],
         "Cạnh Sobel": ["edge", {"op": "sobel"}], "Cạnh Laplacian": ["edge", {"op": "laplacian"}], "HOG": HOG}
NONNEG = ("rgb_hist", "hsv_hist", "hs_hist", "hog")     # đặc trưng dạng histogram: dùng được Hellinger
KS, CS_LR, CS_SVM = KNN_K, LOGREG_C, SVM_C
CLF_NAME = {"knn": "KNN", "logreg": "LogReg", "svm": "Linear SVM"}
SELECTED = "Hist H-S + HOG"                             # cấu hình đã chốt ở bước 3 (LogReg C=100, chuẩn hóa từng phần)


def feature_sets():
    sets = [(n, "màu", [p]) for n, p in COLOR.items()]
    sets += [(n, "HOG" if n == "HOG" else "cạnh", [p]) for n, p in SHAPE.items()]
    sets += [(f"{c} + {s}", "ghép", [pc, ps]) for c, pc in COLOR.items() for s, ps in SHAPE.items()]
    return sets


def clf_grid(parts, cs_lr=CS_LR, cs_svm=CS_SVM, knn=True):
    """Lưới bộ phân lớp của L1 trên một bộ đặc trưng. L4a, L4b truyền lưới C mở rộng và knn=False."""
    multi = len(parts) > 1
    out = []
    for fu in (["plain", "balanced"] if multi else [None]):
        base = {"parts": parts, "fusion": fu} if multi else {"parts": parts}
        scalings = [("euclidean", "standard"), ("manhattan", "standard")]
        if not multi:
            scalings.append(("euclidean", "unit"))
            if parts[0][0] in NONNEG:
                scalings.append(("euclidean", "hellinger"))
        out += [dict(base, clf="knn", scale=sc, cparams={"n_neighbors": k, "metric": m, "weights": w})
                for k in KS for m, sc in scalings for w in KNN_WEIGHTS] if knn else []
        out += [dict(base, clf="logreg", scale="standard", cparams={"C": c}) for c in cs_lr]
        out += [dict(base, clf="svm", scale="standard", cparams={"C": c}) for c in cs_svm]
    return out


def describe(cfg):
    cp = cfg["cparams"]
    if cfg["clf"] == "knn":
        m = {"hellinger": "Hellinger", "unit": "Euclidean trên vector đơn vị"}.get(cfg["scale"], cp["metric"].capitalize())
        s = f"k={cp['n_neighbors']}, {m}, {'ưu tiên điểm gần' if cp['weights'] == 'distance' else 'bình chọn số đông'}"
    else:
        s = f"C={cp['C']:g}"
    if cfg.get("fusion"):
        s += ", " + ("chuẩn hóa từng phần" if cfg["fusion"] == "balanced" else "z-score chung")
    return s


def eval_set(name, family, parts, ids, y, ids_te, y_te, cfgs=None, variant="clean", X=None):
    """Mọi cấu hình bộ phân lớp trên một bộ đặc trưng: 5-fold CV trên train+val, rồi học trên train+val và chấm test.
    Mặc định (L1): lưới clf_grid(parts) trên ảnh sạch. cfgs: lưới khác (L4); variant: bộ ảnh của core.transforms (L5);
    X: (đặc trưng của toàn bộ 2471 ảnh, số chiều từng phần) tính sẵn (L9)."""
    warnings.filterwarnings("ignore")
    Xall, dims = X if X is not None else features_all({"parts": parts}, variant)
    X, Xte = Xall[ids], Xall[ids_te]
    recs = []
    for cfg in (clf_grid(parts) if cfgs is None else cfgs):
        r = cv_eval(X, y, lambda: build_clf(cfg, dims))
        mt = compute_metrics(y_te, build_clf(cfg, dims).fit(X, y).predict(Xte))
        recs.append({"feature": name, "family": family, "clf": cfg["clf"], "config": describe(cfg), "cfg": cfg,
                     "macro_f1": r["macro_f1"], "macro_f1_std": r["macro_f1_std"], "accuracy": r["accuracy"],
                     "accuracy_std": r["accuracy_std"], "n_features": r["n_features"], "fit_time_s": r["fit_time_s"],
                     "predict_ms_per_image": r["predict_ms_per_image"], "test_macro_f1": mt["macro_f1"],
                     "test_accuracy": mt["accuracy"], "test_errors": int(round((1 - mt["accuracy"]) * len(y_te)))})
    return recs


def best(recs, key="macro_f1"):
    return max(recs, key=lambda r: r[key])      # hòa thì lấy cấu hình đứng trước (k nhỏ hơn, C nhỏ hơn)


def paired(recs, factor, a, b):
    """So hai mức a, b của một yếu tố trên mọi cặp cấu hình giống hệt nhau ở các yếu tố còn lại."""
    def split(r):
        c, cp = r["cfg"], dict(r["cfg"]["cparams"])
        f = {"fusion": c.get("fusion"), "scale": c["scale"], "clf": c["clf"], **cp}
        if c.get("fusion"):
            f["scale"] = "-"                    # đặc trưng ghép: cách chuẩn hóa do yếu tố fusion quyết định
        return f.pop(factor, None), (r["feature"], tuple(sorted(f.items(), key=str)))
    groups = defaultdict(dict)
    for r in recs:
        lv, rest = split(r)
        if lv in (a, b):
            groups[rest][lv] = r["macro_f1"]
    d = np.array([g[a] - g[b] for g in groups.values() if len(g) == 2])
    return {"n": len(d), "mean": float(d.mean()), "win_a": float((d > 0).mean()), "tie": float((d == 0).mean()),
            "win_b": float((d < 0).mean())} if len(d) else None


def fusion_tables(recs):
    """Cách ghép đặc trưng, tách theo siêu tham số. Lưới C dùng chung cho hai cách ghép, nhưng chuẩn hóa từng phần chia mỗi phần
    cho căn số chiều nên cùng một C ứng với mức điều chuẩn mạnh hơn nhiều; so từng cặp cùng C (bảng table_factors) vì vậy thiệt cho
    cách này. Hai bảng ở đây so theo từng mức C, và so cấu hình tốt nhất của mỗi cách ghép trên từng cặp đặc trưng."""
    fus = defaultdict(lambda: defaultdict(list))            # (bộ phân lớp, cặp đặc trưng) -> cách ghép -> các cấu hình
    for r in recs:
        if r["family"] == "ghép":
            fus[r["clf"], r["feature"]][r["cfg"]["fusion"]].append(r)
    of = lambda c: [v for (cl, _), v in fus.items() if cl == c]
    assert all(len(of(c)) == len(COLOR) * len(SHAPE) for c in CLF_NAME)
    rows = []
    for c, cs in (("logreg", CS_LR), ("svm", CS_SVM)):
        for C in cs:
            pl, ba = (np.array([next(r["macro_f1"] for r in v[fu] if r["cfg"]["cparams"]["C"] == C) for v in of(c)]) for fu in ("plain", "balanced"))
            rows.append({"Bộ phân lớp": CLF_NAME[c], "C": f"{C:g}", "z-score chung": f"{pl.mean():.4f}", "Chuẩn hóa từng phần": f"{ba.mean():.4f}",
                         "Chênh (từng phần - chung)": f"{(ba - pl).mean():+.4f}", f"Số cặp đặc trưng (trên {len(pl)}) mà chuẩn hóa từng phần tốt hơn": int((ba > pl).sum())})
    print(save_table("L1", rows, "table_fusion_by_c", title="L1: hai cách ghép theo từng mức C, macro-F1 5-fold CV trung bình trên 30 cặp đặc trưng màu × hình dạng"))
    rows = []
    for c, cn in CLF_NAME.items():
        pairs = [(best(v["balanced"]), best(v["plain"])) for v in of(c)]
        d = np.array([a["macro_f1"] - b["macro_f1"] for a, b in pairs])
        sd = np.array([max(a["macro_f1_std"], b["macro_f1_std"]) for a, b in pairs])
        hp = lambda r: f"k={r['cfg']['cparams']['n_neighbors']}" if c == "knn" else f"C={r['cfg']['cparams']['C']:g}"
        mode = lambda rs: "{0} ({1}/{2})".format(*max(((h, n, len(rs)) for h, n in zip(*np.unique([hp(r) for r in rs], return_counts=True))), key=lambda t: t[1]))
        rows.append({"Bộ phân lớp": cn, "z-score chung": f"{np.mean([b['macro_f1'] for _, b in pairs]):.4f}",
                     "Chuẩn hóa từng phần": f"{np.mean([a['macro_f1'] for a, _ in pairs]):.4f}", "Chênh trung bình": f"{d.mean():+.4f}",
                     "Từng phần tốt hơn / bằng / kém hơn": f"{(d > 0).sum()} / {(d == 0).sum()} / {(d < 0).sum()}",
                     "Hơn quá một độ lệch chuẩn": int((d > sd).sum()), "Kém quá một độ lệch chuẩn": int((-d > sd).sum()),
                     "C hoặc k hay gặp nhất, z-score chung": mode([b for _, b in pairs]), "C hoặc k hay gặp nhất, từng phần": mode([a for a, _ in pairs])})
    print(save_table("L1", rows, "table_fusion_best", title="L1: hai cách ghép, mỗi cách lấy cấu hình tốt nhất của nó trên từng cặp đặc trưng (macro-F1 5-fold CV trung bình trên 30 cặp; các cột sau đếm số cặp)"))
    # ghép với HOG: điểm của cặp ghép so với từng phần dùng riêng, để thấy phần nào quyết định kết quả
    alone = lambda feat, c: best([r for r in recs if r["feature"] == feat and r["clf"] == c])["macro_f1"]
    rows = [dict({"Đặc trưng màu": col}, **{f"{CLF_NAME[c]}: {name}": f"{v:.4f}" for c in ("knn", "logreg") for name, v in (
        ("màu riêng", alone(col, c)), ("HOG riêng", alone("HOG", c)), ("ghép, z-score chung", best(fus[c, f"{col} + HOG"]["plain"])["macro_f1"]),
        ("ghép, chuẩn hóa từng phần", best(fus[c, f"{col} + HOG"]["balanced"])["macro_f1"]))}) for col in COLOR]
    print(save_table("L1", rows, "table_fusion_hog", title="L1: ghép từng đặc trưng màu với HOG so với dùng riêng từng phần, macro-F1 5-fold CV của cấu hình tốt nhất"))


# results/L1/records/<tệp>.json: bản ghi L1 của từng họ, mỗi họ một chủ; nối theo đúng thứ tự này (= thứ tự feature_sets) cho results/L1/metrics.json
FAMILY_FILE = {"màu": "mau", "cạnh": "canh", "HOG": "hog", "ghép": "ghep"}
L1_FAMILIES = {"L1-QD": ("màu",), "L1-TD": ("cạnh", "HOG", "ghép")}


def l1(n_jobs: int, families=tuple(FAMILY_FILE)):
    """Lưới L1 trên các họ đặc trưng `families`; mỗi họ ghi một file results/L1/records/<họ>.json."""
    dev, te = dev_and_test()
    ids, y, ids_te, y_te = dev["idx"].values, dev["label_id"].values, te["idx"].values, te["label_id"].values
    sets = [s for s in feature_sets() if s[1] in families]
    for p in {json.dumps(p): p for _, _, ps in sets for p in ps}.values():   # rút đặc trưng trước, một lần, để các tiến trình con chỉ đọc cache
        print(p[0], all_features(p[0], **_params(p[1])).shape, flush=True)
    out = Parallel(n_jobs=n_jobs, verbose=5)(delayed(eval_set)(n, f, p, ids, y, ids_te, y_te) for n, f, p in sets)
    recs = [r for rs in out for r in rs]
    (exp_dir("L1") / "records").mkdir(exist_ok=True)
    for fam in families:
        save_json(exp_dir("L1") / "records" / f"{FAMILY_FILE[fam]}.json", [r for r in recs if r["family"] == fam])
    return recs


def l1_records():
    """Nối results/L1/records/<họ>.json theo thứ tự FAMILY_FILE (cho đúng nội dung của metrics.json)."""
    d = RESULTS_DIR / "L1" / "records"
    return [r for fam in FAMILY_FILE.values() for r in json.loads((d / f"{fam}.json").read_text(encoding="utf-8"))]


def merge_l1():
    """Nối results/L1/records/*.json thành results/L1/metrics.json (bước chung, sau khi mọi họ đã chạy)."""
    recs = l1_records()
    save_json(exp_dir("L1") / "metrics.json", recs)
    return recs


@experiment("L1", "L1: gộp bản ghi các họ và dựng bảng", outputs=("results/L1/", "results/figures/L1_*"))
def l1_merge(tables_only: bool = False):
    l1_tables(load_l1() if tables_only else merge_l1())


def load_l1():
    """Bản ghi L1: đủ 4 file records/ thì nối chúng (L3 không phải đợi bước gộp chung), thiếu thì đọc metrics.json."""
    if all((RESULTS_DIR / "L1" / "records" / f"{fam}.json").exists() for fam in FAMILY_FILE.values()):
        return l1_records()
    return json.loads((RESULTS_DIR / "L1" / "metrics.json").read_text(encoding="utf-8"))


def l1_tables(recs):
    f4 = lambda r: pm(r["macro_f1"], r["macro_f1_std"])
    by_feat = defaultdict(list)
    for r in recs:
        by_feat[r["feature"]].append(r)
    # Bảng 1: đặc trưng × bộ phân lớp (cấu hình tốt nhất của mỗi bộ phân lớp trên từng bộ đặc trưng)
    rows = []
    for feat, rs in by_feat.items():
        row = {"Họ": rs[0]["family"], "Đặc trưng": feat, "Số chiều": rs[0]["n_features"], "Số cấu hình": len(rs)}
        for c, cn in CLF_NAME.items():
            b = best([r for r in rs if r["clf"] == c])
            row[cn] = f4(b); row[f"Cấu hình {cn} tốt nhất"] = b["config"]
        row["Tốt nhất"] = f"{best(rs)['macro_f1']:.4f}"
        rows.append(row)
    rows.sort(key=lambda r: -float(r["Tốt nhất"]))
    print(save_table("L1", rows, "table_matrix", title=f"L1: mọi bộ đặc trưng × mọi bộ phân lớp, macro-F1 5-fold CV của cấu hình tốt nhất ({len(recs)} cấu hình, {len(by_feat)} bộ đặc trưng)"))
    cols = ["Họ", "Đặc trưng", "Số chiều", "Số cấu hình", "KNN", "LogReg", "Linear SVM"]
    save_table("L1", [r for r in rows if r["Họ"] != "ghép"], "table_single", cols, title="L1: đặc trưng đơn × bộ phân lớp (macro-F1, 5-fold CV)")
    save_table("L1", rows[:12], "table_top_features", cols, title="L1: 12 bộ đặc trưng có macro-F1 cao nhất (5-fold CV)")
    # Bảng 2: ma trận ghép màu × hình dạng (macro-F1 tốt nhất trên mọi bộ phân lớp)
    M = np.zeros((len(COLOR) + 1, len(SHAPE) + 1))
    for i, c in enumerate([None, *COLOR]):
        for j, s in enumerate([None, *SHAPE]):
            if c or s:
                M[i, j] = best(by_feat[" + ".join(x for x in (c, s) if x)])["macro_f1"]
    rows = [dict({"Màu \\ Hình dạng": c or "(không dùng màu)"}, **{s or "(không dùng hình dạng)": (f"{M[i, j]:.4f}" if (c or s) else "")
                                                                 for j, s in enumerate([None, *SHAPE])}) for i, c in enumerate([None, *COLOR])]
    print(save_table("L1", rows, "table_fusion", title="L1: ghép đặc trưng màu × hình dạng, macro-F1 5-fold CV tốt nhất trên mọi bộ phân lớp"))
    fig, ax = plt.subplots(figsize=(8.2, 4.6))
    Mm = np.ma.masked_equal(M, 0)
    im = ax.imshow(Mm, cmap="YlGn", vmin=max(0.9, Mm.min()), vmax=1.0)
    ax.set_xticks(range(M.shape[1]), ["(riêng màu)", *SHAPE], rotation=20, ha="right"); ax.set_yticks(range(M.shape[0]), ["(riêng hình dạng)", *COLOR])
    for (i, j), v in np.ndenumerate(M):
        if v:
            ax.text(j, i, f"{v:.4f}", ha="center", va="center", fontsize=9, weight="bold" if v == M.max() else None)
    ax.grid(False); fig.colorbar(im, label="Macro-F1 (5-fold CV)"); ax.set_title("L1: ghép đặc trưng màu × hình dạng")
    fig.tight_layout(); fig.savefig(FIG_DIR / "L1_fusion_matrix.png", dpi=150); plt.close(fig)
    # Bảng 3: KNN theo k trên từng đặc trưng đơn
    rows = []
    for feat, rs in by_feat.items():
        kn = [r for r in rs if r["clf"] == "knn"]
        if rs[0]["family"] != "ghép":
            b = best(kn)
            rows.append(dict({"Đặc trưng": feat}, **{f"k={k}": f"{best([r for r in kn if r['cfg']['cparams']['n_neighbors'] == k])['macro_f1']:.4f}" for k in KS},
                             **{"Cấu hình tốt nhất": b["config"], "Accuracy": f"{b['accuracy']:.4f}", "Macro-F1": f4(b)}))
    print(save_table("L1", rows, "table_knn", title="L1: KNN trên từng đặc trưng đơn, macro-F1 5-fold CV tốt nhất theo k (mỗi đặc trưng 30 hoặc 40 cấu hình KNN)"))
    # Bảng 3b: KNN theo cách chuẩn hóa và độ đo trên từng đặc trưng đơn (tốt nhất trên mọi k và cách bình chọn)
    combos = {"z-score, Euclidean": ("standard", "euclidean"), "z-score, Manhattan": ("standard", "manhattan"),
              "Vector đơn vị, Euclidean": ("unit", "euclidean"), "Hellinger": ("hellinger", "euclidean")}
    rows = []
    for feat, rs in by_feat.items():
        if rs[0]["family"] != "ghép":
            sub = {n: [r for r in rs if r["clf"] == "knn" and (r["cfg"]["scale"], r["cfg"]["cparams"]["metric"]) == sm] for n, sm in combos.items()}
            rows.append(dict({"Đặc trưng": feat}, **{n: f"{best(s)['macro_f1']:.4f}" if s else "-" for n, s in sub.items()}))
    save_table("L1", rows, "table_knn_scale", title="L1: KNN theo cách chuẩn hóa và độ đo trên từng đặc trưng đơn, macro-F1 5-fold CV tốt nhất trên mọi k và cách bình chọn")
    # Bảng 4: so từng cặp phương án của một yếu tố, các yếu tố khác giữ nguyên
    tests = [("Cách bình chọn KNN", "weights", "distance", "uniform", "ưu tiên điểm gần", "bình chọn số đông", lambda r: r["clf"] == "knn"),
             ("Độ đo KNN (z-score)", "metric", "manhattan", "euclidean", "Manhattan", "Euclidean", lambda r: r["clf"] == "knn" and r["cfg"]["scale"] == "standard"),
             ("Chuẩn hóa cho KNN, đặc trưng histogram", "scale", "hellinger", "standard", "Hellinger", "z-score + Euclidean", lambda r: r["clf"] == "knn" and r["cfg"]["cparams"]["metric"] == "euclidean" and r["family"] != "ghép"),
             ("Chuẩn hóa cho KNN, đặc trưng đơn", "scale", "unit", "standard", "vector đơn vị", "z-score", lambda r: r["clf"] == "knn" and r["cfg"]["cparams"]["metric"] == "euclidean" and r["family"] != "ghép"),
             ("Cách ghép, KNN", "fusion", "balanced", "plain", "chuẩn hóa từng phần", "z-score chung", lambda r: r["clf"] == "knn"),
             ("Cách ghép, LogReg", "fusion", "balanced", "plain", "chuẩn hóa từng phần", "z-score chung", lambda r: r["clf"] == "logreg"),
             ("Cách ghép, Linear SVM", "fusion", "balanced", "plain", "chuẩn hóa từng phần", "z-score chung", lambda r: r["clf"] == "svm")]
    tests += [(f"Số láng giềng k={k} so với k=1", "n_neighbors", k, 1, f"k={k}", "k=1", lambda r: r["clf"] == "knn") for k in KS[1:]]
    rows = []
    for title, factor, a, b, na, nb, flt in tests:
        p = paired([r for r in recs if flt(r)], factor, a, b)
        if p:
            rows.append({"Yếu tố": title, "Phương án A": na, "Phương án B": nb, "Số cặp cấu hình": p["n"], "Chênh macro-F1 trung bình (A - B)": f"{p['mean']:+.4f}",
                         "A tốt hơn": f"{100 * p['win_a']:.1f}%", "Bằng nhau": f"{100 * p['tie']:.1f}%", "B tốt hơn": f"{100 * p['win_b']:.1f}%"})
    print(save_table("L1", rows, "table_factors", title="L1: so từng cặp phương án của một yếu tố, mọi yếu tố khác giữ nguyên (macro-F1 5-fold CV)"))
    fusion_tables(recs)
    # Bảng 5: bộ phân lớp nào thắng trên từng bộ đặc trưng
    wins = defaultdict(int)
    for rs in by_feat.values():
        wins[best(rs)["clf"]] += 1
    rows = [{"Bộ phân lớp": cn, "Số bộ đặc trưng mà nó cho macro-F1 cao nhất": wins[c], "Macro-F1 trung bình của cấu hình tốt nhất trên 41 bộ đặc trưng":
             f"{np.mean([best([r for r in rs if r['clf'] == c])['macro_f1'] for rs in by_feat.values()]):.4f}"} for c, cn in CLF_NAME.items()]
    print(save_table("L1", rows, "table_clf", title="L1: so ba bộ phân lớp trên 41 bộ đặc trưng"))
    # Bảng 6: 15 cấu hình cao nhất và vị trí của cấu hình đã chốt
    order = sorted(recs, key=lambda r: -r["macro_f1"])
    sel = next(r for r in recs if r["feature"] == SELECTED and r["clf"] == "logreg" and r["cfg"]["cparams"]["C"] == 100 and r["cfg"]["fusion"] == "balanced")
    top = order[:15] + ([sel] if sel not in order[:15] else [])
    rows = [{"Hạng (CV)": order.index(r) + 1, "Đặc trưng": r["feature"], "Bộ phân lớp": CLF_NAME[r["clf"]], "Cấu hình": r["config"], "Số chiều": r["n_features"],
             "Macro-F1 (5-fold CV)": f4(r), "Accuracy (CV)": f"{r['accuracy']:.4f}", "Ghi chú": "cấu hình đã chốt ở bước 3" if r is sel else ""} for r in top]
    n_within = sum(r["macro_f1"] >= order[0]["macro_f1"] - order[0]["macro_f1_std"] for r in recs)
    print(save_table("L1", rows, "table_top", title=f"L1: 15 cấu hình có macro-F1 5-fold CV cao nhất trong {len(recs)} cấu hình ({n_within} cấu hình nằm trong một độ lệch chuẩn của cấu hình đứng đầu)"))
    save_json(exp_dir("L1") / "summary.json", {"n_configs": len(recs), "n_feature_sets": len(by_feat), "best": {k: v for k, v in order[0].items() if k != "cfg"},
                                                "selected": {k: v for k, v in sel.items() if k != "cfg"}, "selected_rank": order.index(sel) + 1, "n_within_one_std_of_best": n_within})


# L2: mỗi mô hình một lưới đầy đủ. (tên run, tham số của src.models.cnn.train); run đã có trong checkpoints/ thì không huấn luyện lại.
E40 = ["--epochs", "40", "--patience", "40", "--train-eval"]
CNN_RUNS = {
    "a_lenet": {"factors": ("Ảnh vào", "Tăng cường"), "cells": {
        ("32×32", "không"): ("a_lenet_s32", ["--size", "32", "--tag", "s32"]), ("32×32", "có"): ("a_lenet_s32_aug", ["--size", "32", "--augment", "--tag", "s32_aug"]),
        ("64×64", "không"): ("a_lenet", []), ("64×64", "có"): ("a_lenet_aug", ["--augment", "--tag", "aug"]),
        ("128×128", "không"): ("a_lenet_s128", ["--size", "128", "--tag", "s128"]), ("128×128", "có"): ("a_lenet_s128_aug", ["--size", "128", "--augment", "--tag", "s128_aug"])}},
    "a_dropout": {"factors": ("Dropout(0.5)", "Tăng cường"), "cells": {
        ("có", "không"): ("a_dropout", E40), ("có", "có"): ("a_dropout_aug", ["--augment", "--tag", "aug", *E40]),
        ("không", "không"): ("a_dropout_nodrop", ["--no-dropout", "--tag", "nodrop", *E40]),
        ("không", "có"): ("a_dropout_nodrop_aug", ["--no-dropout", "--augment", "--tag", "nodrop_aug", *E40])}},
    "a_vgg16": {"factors": ("Learning rate",), "cells": {
        ("1e-2",): ("a_vgg16_lr1e-2", ["--lr", "1e-2", "--tag", "lr1e-2"]), ("1e-3",): ("a_vgg16_lr1e-3", ["--lr", "1e-3", "--tag", "lr1e-3"]),
        ("1e-4",): ("a_vgg16", []), ("1e-5",): ("a_vgg16_lr1e-5", ["--lr", "1e-5", "--tag", "lr1e-5"])}},
    "b_mobilenetv3": {"factors": ("Learning rate (giai đoạn 2)", "Tăng cường"), "cells": {
        (lr, aug): (f"b_mobilenetv3{t}", ["--stage", "2", "--lr", lr, *(["--augment"] if aug == "có" else []), *(["--tag", t[1:]] if t else [])])
        for lr, aug, t in [("1e-3", "có", "_lr1e-3"), ("1e-3", "không", "_lr1e-3_noaug"), ("1e-4", "có", "_lr1e-4"), ("1e-4", "không", "_lr1e-4_noaug"),
                           ("1e-5", "có", ""), ("1e-5", "không", "_noaug")]}},
    "b_resnet50": {"factors": ("Learning rate (giai đoạn 2)", "Tăng cường"), "cells": {
        (lr, aug): (f"b_resnet50{t}", ["--stage", "2", "--lr", lr, *(["--augment"] if aug == "có" else []), *(["--tag", t[1:]] if t else [])])
        for lr, aug, t in [("1e-4", "có", "_lr1e-4"), ("1e-4", "không", "_lr1e-4_noaug"), ("1e-5", "có", ""), ("1e-5", "không", "_noaug")]}},
}
CHOSEN = {"a_lenet": "a_lenet", "a_dropout": "a_dropout_aug", "a_vgg16": "a_vgg16_lr1e-3", "b_mobilenetv3": "b_mobilenetv3_lr1e-4", "b_resnet50": "b_resnet50"}


def l2_pick(model: str) -> str:
    """Run có macro-F1 trên val cao nhất trong lưới của `model` (chỉ xét run đã huấn luyện).
    Hòa trên val: ưu tiên run đã chốt ở bước 4-5, rồi tới run có val_loss thấp hơn. Quy tắc này viết trước khi có kết quả L2."""
    from ...models.cnn.runs import meta
    cells = [(run, meta(run)) for run, _ in CNN_RUNS[model]["cells"].values() if meta(run) is not None]
    top = max(m["macro_f1"] for _, m in cells)
    return min((c for c in cells if c[1]["macro_f1"] == top), key=lambda c: (c[0] != CHOSEN[model], c[1]["val_loss"]))[0]


L2_MODELS = {"L2-QD": ("a_lenet", "a_dropout"), "L2-K": ("a_vgg16", "b_mobilenetv3", "b_resnet50")}


def l2(train: bool, models=None, aggregate: bool = True):
    """models: các mô hình được huấn luyện (nếu `train`) và ghi bảng riêng results/L2/table_<mô hình>.md (None = mọi mô hình);
    aggregate: ghi bảng tổng (table.md, table_huong_*.md, metrics.json), cần đọc run của mọi mô hình."""
    from ...models.cnn.runs import meta
    own = list(CNN_RUNS) if models is None else list(models)
    te = dev_and_test()[1]
    rows, summary = [], {}
    for model, spec in CNN_RUNS.items():
        if model not in own and not aggregate:
            continue
        cells = []
        for levels, (run, args) in spec["cells"].items():
            if meta(run) is None and train and model in own:       # mỗi run một tiến trình riêng, như scripts/run_all.sh
                print(f">>> train {run}: {' '.join(args)}", flush=True)
                subprocess.run([sys.executable, "-m", "src.models.cnn.train", "--model", model, *args, "--resume"], check=True)
            m = meta(run)
            if m is not None:
                cells.append((levels, run, m))
        pick = l2_pick(model)
        for levels, run, m in cells:
            note = [s for s, ok in (("cao nhất trên val", run == pick), ("đã chốt ở bước 4-5", run == CHOSEN[model])) if ok]
            test = ""
            if run in (pick, CHOSEN[model]):      # test chỉ chấm cho run được chọn, không dùng để chọn
                mt = test_metrics(run)
                test = f"{mt['macro_f1']:.4f} ({int(round((1 - mt['accuracy']) * len(te)))} ảnh sai)"
            rows.append({"Mô hình": model, "Cấu hình": ", ".join(f"{f}: {v}" for f, v in zip(spec["factors"], levels)), "Run": run,
                         "Macro-F1 val": f"{m['macro_f1']:.4f}", "Accuracy val": f"{m['accuracy']:.4f}", "Accuracy train": f"{m['train_accuracy_inference_mode']:.4f}",
                         "Loss val": f"{m['val_loss']:.4f}", "Epoch chọn / tổng": f"{m['best_epoch']} / {m['epochs_run']}", "Macro-F1 test": test, "Ghi chú": "; ".join(note)})
        summary[model] = {"n_cells": len(cells), "n_expected": len(spec["cells"]), "best_on_val": pick, "chosen_before": CHOSEN[model], "same": pick == CHOSEN[model]}
        if model in own:
            save_table("L2", [r for r in rows if r["Mô hình"] == model], f"table_{model}", [c for c in rows[0] if c != "Mô hình"],
                       title=f"L2: lưới đầy đủ của {model} ({' × '.join(spec['factors'])}), chấm trên val")
    if not aggregate:
        return
    for d, name in (("a_", "A"), ("b_", "B")):
        save_table("L2", [r for r in rows if r["Mô hình"].startswith(d)], f"table_huong_{name.lower()}", title=f"L2: lưới đầy đủ của CNN hướng {name}, chấm trên val")
    print(save_table("L2", rows, title="L2: lưới đầy đủ các cấu hình huấn luyện của từng CNN (chọn theo macro-F1 trên val; test chỉ chấm cho cấu hình được chọn)"))
    save_json(exp_dir("L2") / "metrics.json", summary)
    print(json.dumps(summary, indent=1, ensure_ascii=False))


@experiment("L2", "L2: bảng tổng của mọi CNN")
def l2_all(train: bool = False):
    l2(train, models=(), aggregate=True)


@experiment("cnn", "Bảng mọi lần huấn luyện CNN", cli="RUNS", outputs=("results/cnn/table_runs.md", "results/cnn/summary_rows.json"))
def runs():
    """Bảng tổng hợp mọi lần huấn luyện CNN trong results/cnn/."""
    rows, srows = [], []
    for d in sorted((RESULTS_DIR / "cnn").iterdir()):
        m = meta(d.name)
        if m is None:
            continue
        rows.append({"Run": m["run"], "Mô hình": m["model"], "Ảnh vào": f"{m['input_size']}×{m['input_size']}", "Số ảnh train": m["n_train"],
                     "lr": f"{m['lr']:g}", "Tăng cường": "có" if m["augment"] else "không", "Tham số huấn luyện": m["params"]["trainable"],
                     "Epoch chọn / tổng": f"{m['best_epoch']} / {m['epochs_run']}", "Macro-F1 val": f"{m['macro_f1']:.4f}", "Accuracy val": f"{m['accuracy']:.4f}",
                     "Accuracy train": f"{m['train_accuracy_inference_mode']:.4f}", "Giây / epoch": f"{m['time_per_epoch_s']:.1f}",
                     "Thời gian huấn luyện (s)": f"{m['train_time_s']:.0f}"})
        srows.append(srow("CNN", m["run"], m))
    register("cnn", srows)
    print(save_table("cnn", rows, "table_runs", title="Tất cả các lần huấn luyện CNN (chấm trên val, 371 ảnh)"))


def test_metrics(run):
    """Chấm test một run CNN (chỉ cho ô đã được chọn, không dùng để chọn)."""
    from ...models.cnn.predict import CNNModel
    from ...models.cnn.train import images_at
    te = dev_and_test()[1]
    X = images_at(meta(run)["input_size"])[te["idx"].values]
    return compute_metrics(te["label_id"].values, CNNModel(run)(X).argmax(1))      # CNNModel: run --gray chấm trên ảnh xám


# ================================================================ thí nghiệm bổ sung L4-L9 (kế hoạch v2 mục A.3)
# Hàm dùng chung của grid_l4_l5 (thaiduy), grid_l6_l7 (quocduy), grid_l8_l9 (khoa). Tham số ở src/params.py.

# ---------------------------------------------------------------- quy tắc chọn, viết trước khi chạy (tests/test_new_grids.py kiểm bằng số giả)
def keep_or_replace(sel_f1: float, sel_std: float, new_f1: float) -> bool:
    """Truyền thống (L4, L5, L6, L9): True = thay cấu hình đã chốt, chỉ khi cấu hình mới hơn nó QUÁ một độ lệch chuẩn CV
    của cấu hình đã chốt (0.0031 với cấu hình ghép). False = "chưa đủ cơ sở phân biệt", giữ cấu hình đã chốt."""
    return new_f1 - sel_f1 > sel_std + 1e-12            # dung sai số thực: đúng bằng một ĐLC là "giữ"


def round2_cells(f1: dict, tol: float = SEED_TOL) -> list:
    """CNN vòng 2: các ô (khóa của f1: macro-F1 val seed 42) có macro-F1 >= cao nhất - tol; giữ thứ tự của f1."""
    top = max(f1.values())
    return [c for c, v in f1.items() if v >= top - tol - 1e-12]


def pick_cell(stats: dict, chosen=None):
    """CNN, chọn sau vòng 2. stats: {ô: (macro-F1 val từng seed, loss val từng seed)}. Ô đầu = trung bình macro-F1 cao nhất;
    ô c hòa với ô đầu nếu chênh trung bình không quá độ lệch chuẩn lớn hơn của hai ô (np.std như N3). Trong nhóm hòa: giữ `chosen`
    (ô đang chốt, final_run) nếu nó ở đó, không thì ô có loss val trung bình thấp nhất. Trả về (ô được chọn, nhóm hòa)."""
    bad = [c for c, (f, lo) in stats.items() if len(f) != len(CNN_SEEDS) or len(lo) != len(CNN_SEEDS)]
    if bad:
        raise ValueError(f"pick_cell: ô thiếu seed (cần {len(CNN_SEEDS)}): {bad}")
    mean = {c: float(np.mean(f)) for c, (f, _) in stats.items()}
    sd = {c: float(np.std(f)) for c, (f, _) in stats.items()}
    top = max(mean, key=mean.get)
    tie = [c for c in stats if mean[top] - mean[c] <= max(sd[top], sd[c]) + 1e-12]
    return (chosen if chosen in tie else min(tie, key=lambda c: np.mean(stats[c][1]))), tie


FAMILY_MODEL = {"màu": "trad_color", "cạnh": "trad_edge", "HOG": "trad_hog", "ghép": "trad_fusion"}   # họ -> cấu hình đã chốt cùng họ


def rule_table(code: str, cands: list) -> list:
    """keep_or_replace cho từng cặp (cấu hình đã chốt: khóa của results/select_traditional/selected.json, bản ghi tốt nhất mới).
    Ghi results/<code>/table_rule.md."""
    sel = json.loads((RESULTS_DIR / "select_traditional" / "selected.json").read_text(encoding="utf-8"))
    rows = []
    for m, r in cands:
        s = sel[m]
        rep = keep_or_replace(s["cv_macro_f1"], s["cv_macro_f1_std"], r["macro_f1"])
        lv = f" [{r['level']}]" if "level" in r else ""          # L5: mức vùng ảnh
        rows.append({"Mô hình": m, "Cấu hình đã chốt": s["name"], "CV đã chốt": pm(s["cv_macro_f1"], s["cv_macro_f1_std"], 4),
                     "Cấu hình mới tốt nhất": f"{r['feature']}{lv} + {CLF_NAME[r['clf']]} {r['config']}",
                     "CV mới": pm(r["macro_f1"], r["macro_f1_std"], 4), "Chênh (mới - đã chốt)": f"{r['macro_f1'] - s['cv_macro_f1']:+.4f}",
                     "Quyết định": "thay" if rep else "giữ (chưa đủ cơ sở phân biệt)"})
    print(save_table(code, rows, "table_rule", title=f"{code}: quy tắc ghi trước khi chạy: chỉ thay cấu hình đã chốt khi cấu hình mới hơn nó quá một độ lệch chuẩn CV"))
    return rows


def best_by_clf(rs) -> dict:
    """Cột của bảng: cấu hình tốt nhất mỗi bộ phân lớp (macro-F1 ± ĐLC 5-fold CV, cấu hình) và macro-F1 tốt nhất chung."""
    d = {}
    for c, cn in CLF_NAME.items():
        sub = [r for r in rs if r["clf"] == c]
        if sub:
            b = best(sub)
            d[cn] = f"{pm(b['macro_f1'], b['macro_f1_std'], 4)} ({b['config']})"
    d["Tốt nhất"] = f"{best(rs)['macro_f1']:.4f}"
    return d


# ---------------------------------------------------------------- lưới truyền thống chạy tiếp được (L4a, L4b, L4c, L5, L6, L9)
def grid_desc(cfgs) -> str:
    """Tóm tắt một lưới bộ phân lớp cho --dry-run: số cấu hình KNN, các mức C, cách ghép."""
    n = sum(c["clf"] == "knn" for c in cfgs)
    out = [f"KNN {n}"] if n else []
    for k in ("logreg", "svm"):
        cs = list(dict.fromkeys(f"{c['cparams']['C']:g}" for c in cfgs if c["clf"] == k))
        if cs:
            out.append(f"{CLF_NAME[k]} C={'/'.join(cs)}")
    fu = list(dict.fromkeys(c.get("fusion") for c in cfgs if c.get("fusion")))
    return "; ".join(out + ([f"ghép: {'/'.join(fu)}"] if fu else []))


def _cfg_key(cfg) -> str:
    return json.dumps(cfg, sort_keys=True)


def set_task(name: str, family: str, parts: list, cfgs: list, **kw) -> dict:
    """Một bộ đặc trưng của run_sets; khóa mặc định = tên."""
    return dict(dict(key=name, name=name, family=family, parts=parts, cfgs=cfgs), **kw)


def _eval_task(t, ids, y, ids_te, y_te):
    return [dict(r, key=t["key"], **t.get("extra", {}))
            for r in eval_set(t["name"], t["family"], t["parts"], ids, y, ids_te, y_te, t["cfgs"], t.get("variant", "clean"), t.get("X"))]


def run_sets(code: str, tasks: list, n_jobs: int = -2, dry: bool = False):
    """Chạy eval_set cho từng bộ đặc trưng. task = dict(key, name, family, parts, cfgs, variant="clean", X=None, extra={});
    X: (đặc trưng 2471 ảnh, số chiều từng phần) hoặc hàm trả về nó (chỉ gọi khi bộ đó còn phải chạy).
    Mỗi bộ xong thì nối bản ghi vào results/<code>/records.jsonl; chạy lại thì bỏ qua bộ đã đủ bản ghi (chạy tiếp từ chỗ dở).
    Xong hết: ghi results/<code>/metrics.json theo thứ tự tasks và trả về các bản ghi. dry: chỉ in số cấu hình, không đọc ảnh."""
    keys = [t["key"] for t in tasks]
    assert len(set(keys)) == len(keys), "khóa bộ đặc trưng trùng"
    f = RESULTS_DIR / code / "records.jsonl"

    def load():
        have = defaultdict(dict)
        for line in (f.read_text(encoding="utf-8").splitlines() if f.exists() else []):
            try:
                r = json.loads(line)
            except json.JSONDecodeError:            # dòng ghi dở khi bị ngắt
                continue
            have[r["key"]][_cfg_key(r["cfg"])] = r
        return have
    have = load()
    done = lambda t: all(_cfg_key(c) in have[t["key"]] for c in t["cfgs"])
    todo = [t for t in tasks if not done(t)]
    print(f"{code}: {len(tasks)} bộ đặc trưng, {sum(len(t['cfgs']) for t in tasks)} cấu hình; "
          f"còn {len(todo)} bộ, {sum(len(t['cfgs']) for t in todo)} cấu hình", flush=True)
    if dry:
        for t in tasks:
            print(f"  {t['key']}: {len(t['cfgs'])} cấu hình ({grid_desc(t['cfgs'])})" + ("" if t in todo else " (đã có)"))
        return None
    if todo:
        dev, te = dev_and_test()
        ids, y, ids_te, y_te = dev["idx"].values, dev["label_id"].values, te["idx"].values, te["label_id"].values
        for t in todo:                              # rút đặc trưng một lần ở tiến trình chính, các tiến trình con chỉ đọc cache
            if callable(t.get("X")):
                t["X"] = t["X"]()
            elif t.get("X") is None:
                for p in t["parts"]:
                    all_features(p[0], t.get("variant", "clean"), **_params(p[1]))
        exp_dir(code)
        with open(f, "a", encoding="utf-8") as fh:
            if f.stat().st_size and not f.read_bytes().endswith(b"\n"):
                fh.write("\n")                      # dòng ghi dở của lần bị ngắt đứng riêng, không dính vào bản ghi mới
            for rs in Parallel(n_jobs=n_jobs, verbose=5, return_as="generator_unordered")(delayed(_eval_task)(t, ids, y, ids_te, y_te) for t in todo):
                fh.write("".join(json.dumps(r, ensure_ascii=False, default=float) + "\n" for r in rs))
                fh.flush()
        have = load()
    recs = [have[t["key"]][_cfg_key(c)] for t in tasks for c in t["cfgs"]]
    save_json(exp_dir(code) / "metrics.json", recs)
    return recs


# ---------------------------------------------------------------- lưới CNN (L7, L8a-d)
def lr_s(v: float) -> str:
    """1e-2 -> "1e-2": cách viết lr trong tên run và tham số của lưới L2."""
    return f"{v:.0e}".replace("e-0", "e-")


def cells_of(model: str) -> dict:
    """Lưới L2 của `model` dạng {nhãn ô: (run, args)}."""
    spec = CNN_RUNS[model]
    return {", ".join(f"{f}: {v}" for f, v in zip(spec["factors"], lv)): ra for lv, ra in spec["cells"].items()}


def variant(run: str, args: list, suffix: str, extra=()) -> tuple:
    """Ô suy từ ô (run, args của src.models.cnn.train): thêm `suffix` vào --tag (tên run = run + "_" + suffix) và tham số `extra`."""
    a = list(args)
    if "--tag" in a:
        a[a.index("--tag") + 1] += f"_{suffix}"
    else:
        a += ["--tag", suffix]
    return f"{run}_{suffix}", [*a, *extra]


def seeded(model: str, run: str, args: list, seed: int, args_of: dict | None = None) -> list:
    """Lệnh huấn luyện [(run, args)] của ô (run, args) với seed khác (vòng 2), tên run thêm _seed<seed> (trùng tên run N3 đã có:
    a_dropout_seed43, ...). Hướng B giai đoạn 2 lấy đầu phân lớp từ run giai đoạn 1 cùng seed (b_<mô hình>_s1_seed<seed>, huấn luyện trước).
    Ô có --init-from <run> khác (a_vgg16 mở băng block5): huấn luyện trước run đó cùng seed (args lấy ở args_of[run]) và trỏ
    --init-from sang nó, để seed 43, 44 không dùng chung đầu của seed 42 (review G11, lỗi 1)."""
    if seed == SEED:
        return [(run, list(args))]
    extra, out, a = ["--seed", str(seed)], [], list(args)
    if model.startswith("b_") and not ("--stage" in a and a[a.index("--stage") + 1] == "1"):
        s1 = f"{model}_s1_seed{seed}"
        out.append((s1, ["--stage", "1", "--seed", str(seed), "--tag", f"seed{seed}"]))
        extra += ["--init-from", s1]
    elif "--init-from" in a:
        i = a.index("--init-from") + 1
        if not args_of or a[i] not in args_of:
            raise SystemExit(f"{run}: không biết tham số của run khởi tạo {a[i]} để huấn luyện lại với seed {seed}")
        out = seeded(model, a[i], args_of[a[i]], seed, args_of)
        a[i] = out[-1][0]
    return out + [variant(run, a, f"seed{seed}", extra)]


def _train(model: str, args: list):
    print(f">>> train --model {model} {' '.join(args)}", flush=True)       # mỗi run một tiến trình riêng, như l2
    subprocess.run([sys.executable, "-m", "src.models.cnn.train", "--model", model, *args, "--resume"], check=True)


def _cnn_row(lab, run, note=""):
    m = meta(run)
    return {"Cấu hình": lab, "Run": run, "Macro-F1 val": f"{m['macro_f1']:.4f}", "Loss val": f"{m['val_loss']:.4f}",
            "Accuracy train": f"{m['train_accuracy_inference_mode']:.4f}", "Epoch chọn / tổng": f"{m['best_epoch']} / {m['epochs_run']}", "Ghi chú": note}


def _save_summary(code: str, summary: dict, grids: dict):
    """results/<code>/metrics.json; giữ mục của mô hình không có trong lần chạy này (L8d --skip b_resnet50 rồi chạy riêng b_resnet50)."""
    f = exp_dir(code) / "metrics.json"
    old = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    save_json(f, {**{m: v for m, v in old.items() if m not in grids}, **summary})


def cnn_grid(code: str, grids: dict, train: bool = True, round2: bool = False, dry: bool = False, round1: bool = True) -> dict:
    """Lưới CNN mới. grids: {mô hình: {nhãn ô: (run seed 42, args của src.models.cnn.train, không gồm --model)}}.
    train: huấn luyện run còn thiếu (run đã có trong results/cnn/ thì dùng lại, nên chạy lại là chạy tiếp); round1=False: không huấn
    luyện ô vòng 1 (L8d: ô thuộc L8a-c), ô chưa có bị bỏ qua.
    round2: vòng 2 (round2_cells, seed 43, 44) trên các ô đã có, chọn ô (pick_cell, ô đang chốt = final_run), chấm test ô được chọn.
    Ghi results/<code>/table_<mô hình>.md, metrics.json. dry: chỉ in các ô và lệnh, không huấn luyện, không đọc ảnh."""
    from ...models.cnn.runs import best_run, final_run
    summary = {}
    for model, cells in grids.items():
        todo = [(r, a) for r, a in cells.values() if meta(r) is None]
        print(f"{code} {model}: {len(cells)} ô, {len(cells) - len(todo)} đã có, {len(todo)} "
              + ("run mới (seed 42)" if round1 else "chưa có (huấn luyện ở mã của ô đó, không ở đây)"), flush=True)
        for lab, (r, a) in cells.items():
            print(f"  [{lab}] {r}" + (" (đã có)" if meta(r) else f" <- train --model {model} {' '.join(a)}" if round1 else " (chưa có)"))
        if train and round1 and not dry:
            for r, a in todo:
                _train(model, a)
        ok = {lab: r for lab, (r, _) in cells.items() if meta(r) is not None}
        if len(ok) < len(cells) and not dry:
            print(f"  thiếu {len(cells) - len(ok)} ô (chưa huấn luyện): {[r for lab, (r, _) in cells.items() if lab not in ok]}", flush=True)
        if not round2:
            if ok and not dry:
                top = best_run(list(ok.values()))
                save_table(code, [_cnn_row(lab, r, "cao nhất trên val" if r == top else "") for lab, r in ok.items()], f"table_{model}",
                           title=f"{code}: {model}, seed 42, chấm trên val ({len(ok)}/{len(cells)} ô)")
                summary[model] = {"n_cells": len(ok), "n_expected": len(cells), "best_on_val": top}
            continue
        if len(ok) < len(cells) and dry:
            print(f"  vòng 2: sau khi đủ ô; ô có macro-F1 val >= cao nhất - {SEED_TOL} chạy thêm seed {', '.join(map(str, CNN_SEEDS[1:]))} "
                  f"(tối đa {len(cells) * (len(CNN_SEEDS) - 1)} run)")
            continue
        if not ok:
            continue
        args_of = {r: a for r, a in cells.values()}
        r2 = round2_cells({r: meta(r)["macro_f1"] for r in ok.values()})
        plan = list(dict(x for r in r2 for s in CNN_SEEDS[1:] for x in seeded(model, r, args_of[r], s, args_of)).items())
        new2 = [(r, a) for r, a in plan if meta(r) is None]
        print(f"  vòng 2: {len(r2)} ô trong {SEED_TOL} của ô cao nhất: {', '.join(r2)}; {len(plan) - len(new2)} run đã có, {len(new2)} run mới", flush=True)
        for r, a in new2:
            print(f"    {r} <- train --model {model} {' '.join(a)}")
        if dry:
            continue
        if new2 and not train:
            raise SystemExit(f"{code} {model}: thiếu {len(new2)} run vòng 2, chạy lại không có --no-train")
        for r, a in new2:
            _train(model, a)
        seeds_of = {r: [seeded(model, r, args_of[r], s, args_of)[-1][0] for s in CNN_SEEDS] for r in r2}
        stats = {r: ([meta(x)["macro_f1"] for x in rs], [meta(x)["val_loss"] for x in rs]) for r, rs in seeds_of.items()}
        chosen = final_run(model)
        pick, tie = pick_cell(stats, chosen)
        tests = [test_metrics(x) for x in seeds_of[pick]]
        tf1 = [t["macro_f1"] for t in tests]
        rows = []
        for lab, r in ok.items():
            row = _cnn_row(lab, r, "; ".join(s for s, c in (("vòng 2", r in r2), ("nhóm hòa", r in tie), ("đang chốt", r == chosen),
                                                            ("ĐƯỢC CHỌN", r == pick)) if c))
            if r in stats:
                f, lo = stats[r]
                row.update({f"Seed {s}": f"{v:.4f}" for s, v in zip(CNN_SEEDS[1:], f[1:])})
                row.update({"Macro-F1 val TB ± ĐLC (3 seed)": pm(np.mean(f), np.std(f), 4), "Loss val TB": f"{np.mean(lo):.4f}"})
            if r == pick:
                row.update({"Macro-F1 test (seed 42)": f"{tf1[0]:.4f}", "Macro-F1 test TB ± ĐLC (3 seed, chỉ báo cáo)": pm(np.mean(tf1), np.std(tf1), 4)})
            rows.append(row)
        print(save_table(code, rows, f"table_{model}", list(dict.fromkeys(c for r in rows for c in r)),
                         title=f"{code}: {model}, vòng 1 (seed 42) và vòng 2 (seed {', '.join(map(str, CNN_SEEDS))}); chọn theo trung bình macro-F1 val 3 seed"))
        summary[model] = {"n_cells": len(ok), "n_expected": len(cells), "round2": r2, "tie": tie, "chosen_before": chosen, "pick": pick,
                          "same": pick == chosen, "seed_runs": seeds_of[pick], "test_macro_f1_seeds": tf1,
                          "val_macro_f1_mean": float(np.mean(stats[pick][0])), "val_macro_f1_std": float(np.std(stats[pick][0]))}
        _save_summary(code, summary, grids)
    if summary and not dry and not round2:
        _save_summary(code, summary, grids)
    return summary


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", nargs="+", default=["L1", "L2", "RUNS"], choices=["L1", "L2", "RUNS"])
    ap.add_argument("--tables", action="store_true", help="L1: chỉ dựng lại bảng từ results/L1/metrics.json, không gộp records/")
    a = ap.parse_args()
    if "L1" in a.only:
        l1_merge(a.tables)
    if "L2" in a.only:
        l2_all()
    if "RUNS" in a.only:
        runs()


if __name__ == "__main__":
    main()

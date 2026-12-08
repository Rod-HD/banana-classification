"""Kiểm tra tương đương: code hiện tại phải cho đúng kết quả đã lưu.
Không huấn luyện: chỉ tính đặc trưng và chạy demo trên mô hình truyền thống đã lưu; không ghi gì vào results/.

    python -m tests.test_equivalence                  # T1, T2, T10
    python -m tests.test_equivalence T1 T2            # chỉ vài kiểm tra
    python -m tests.test_equivalence --make-golden    # sinh tests/golden/ (chỉ chạy khi cố ý sinh lại bản đối chứng)

T1 đặc trưng trên 8 ảnh trùng golden từng bit | T2 tên file cache của 11 đặc trưng đơn | T10 demo cho lại số đã ghi.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
GOLDEN = ROOT / "tests" / "golden"

# đặc trưng của T1: (tên khóa, tên đặc trưng, tham số).
# Tham số rỗng = giá trị mặc định của hàm (bắt được khi mặc định bị đổi)
FEATS = [("rgb_hist", "rgb_hist", {}), ("hsv_hist", "hsv_hist", {}), ("hs_hist", "hs_hist", {}),
         ("moments", "moments", {}),
         ("dominant", "dominant", {}), ("ccv", "ccv", {}), ("quant_hist", "quant_hist", {}),
         ("edge_default", "edge", {}),
         *[(f"edge_{op}", "edge", {"op": op}) for op in ("roberts", "prewitt", "sobel", "laplacian")],
         ("hog", "hog", {"size": (64, 128), "cell": 8, "bins": 9}), ("hog_default", "hog", {}),
         ("hog_nonorm", "hog", {"size": (64, 128), "norm": "none"}), ("hog_128", "hog", {"size": (128, 128)})]


def eight_images():
    from src.core.data import list_images, load_all_images
    df = list_images()
    idx = df.groupby("label_id").head(2)["idx"].values
    return np.stack([load_all_images(256)[i] for i in idx])


def t1_features():
    from src.features import compute
    imgs = eight_images()
    return {k: compute(n, imgs, n_jobs=1, **p) for k, n, p in FEATS}


def t2_cache_names():
    """Tên file cache mà các bộ đặc trưng đơn của L1 đọc (qua đúng đường gọi của lưới);
    trượt cache là lỗi, không tính lại."""
    import src.features.base as F          # extract() gọi compute() trong base.py: phải vá đúng module này
    from src.experiments.chung.grid import COLOR, SHAPE
    from src.models.traditional import features_all
    seen, load, comp = [], np.load, F.compute

    def rec(f, *a, **k):
        seen.append(Path(f).name)
        return load(f, *a, **k)

    def miss(*a, **k):
        raise AssertionError("cache trượt: extract() định tính lại đặc trưng")
    np.load, F.compute = rec, miss
    try:
        out = {}
        for name, part in {**COLOR, **SHAPE}.items():
            seen.clear()
            features_all({"parts": [part]})
            out[name] = [s for s in seen if s.startswith("feat_")]
    finally:
        np.load, F.compute = load, comp
    return out


def check(cond, msg):
    if not cond:
        raise AssertionError(msg)


class Skip(Exception):
    """Bài không chạy được trên máy này (thiếu bản đối chứng) hoặc bị bỏ qua có lý do: in "bỏ qua", không tính là lỗi."""


def T1():
    g = np.load(GOLDEN / "features.npz")
    now = t1_features()
    check(set(g.files) == set(now), f"khác tập đặc trưng: {set(g.files) ^ set(now)}")
    bad = [k for k in now if not (now[k].dtype == g[k].dtype and np.array_equal(now[k], g[k]))]
    check(not bad, f"đặc trưng khác golden: {bad}")
    return f"{len(now)} đặc trưng × 8 ảnh trùng từng bit"


def T2():
    g = json.loads((GOLDEN / "cache_names.json").read_text(encoding="utf-8"))
    now = t2_cache_names()
    check(now == g, f"tên cache khác golden: {now} | {g}")
    from src.config import CACHE_DIR
    missing = [n for v in now.values() for n in v if not (CACHE_DIR / n).exists()]
    check(not missing, f"không có trong data/cache: {missing}")
    return f"{len(now)} tên file cache trùng golden và có trong data/cache/"


def T10():
    sys.path.insert(0, str(ROOT / "app"))
    import core
    from sklearn.metrics import accuracy_score, f1_score
    r = core.evaluate("trad_best", "test", "clean")
    got = (f"macro-F1 {f1_score(r['y'], r['pred'], average='macro'):.4f}, "
           f"accuracy {accuracy_score(r['y'], r['pred']):.4f}")
    rec = core.recorded_score("trad_best", "test", "clean")
    check(rec.startswith(got), f"demo cho {got}, đã ghi {rec}")
    return got


TESTS = {"T1": T1, "T2": T2, "T10": T10}


def _savez_fixed(path, arrays: dict):
    """Như np.savez nhưng ngày giờ trong zip cố định, để sinh lại golden cho file giống hệt từng byte."""
    import io
    import zipfile
    with zipfile.ZipFile(path, "w") as z:
        for k in sorted(arrays):
            buf = io.BytesIO()
            np.lib.format.write_array(buf, np.asarray(arrays[k]), allow_pickle=False)
            z.writestr(zipfile.ZipInfo(k + ".npy", date_time=(1980, 1, 1, 0, 0, 0)), buf.getvalue())


def make_golden():
    GOLDEN.mkdir(parents=True, exist_ok=True)
    _savez_fixed(GOLDEN / "features.npz", t1_features())
    (GOLDEN / "cache_names.json").write_text(json.dumps(t2_cache_names(), indent=1, ensure_ascii=False) + "\n",
                                             encoding="utf-8")
    print("đã ghi features.npz, cache_names.json")


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if "--make-golden" in argv:
        return make_golden()
    import time
    todo = [t for t in argv if t in TESTS] or list(TESTS)
    failed = []
    for t in todo:
        t0 = time.perf_counter()
        try:
            msg = TESTS[t]()
            print(f"{t} qua ({time.perf_counter() - t0:.0f} s): {msg}", flush=True)
        except Skip as e:
            print(f"{t} bỏ qua: {e}", flush=True)
        except AssertionError as e:
            failed.append(t)
            print(f"{t} KHÔNG QUA ({time.perf_counter() - t0:.0f} s): {e}", flush=True)
    print("ok" if not failed else f"không qua: {failed}")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()

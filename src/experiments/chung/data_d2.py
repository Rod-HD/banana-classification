"""Thí nghiệm D2: dùng Version 1 hay Version 2 của bộ BananaImageBD.

Đồ án dùng Version 2. Thí nghiệm này tải ảnh gốc của Version 1 từ Mendeley Data, tìm các ảnh chỉ có ở một trong hai
phiên bản, kiểm tra chúng có gần trùng (pHash) với ảnh của Version 2 không, rồi đo kết quả khi thêm các ảnh chỉ có ở
Version 1 vào phần huấn luyện. Tập đánh giá giữ nguyên: fold giữ lại của 5-fold CV và tập test của Version 2.

    python -m src.experiments.chung.data_d2
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import urllib.request
import zipfile
from pathlib import PurePosixPath

import cv2
import imagehash
import numpy as np
from PIL import Image

from ...core.cv import cv_eval
from ...config import CACHE_DIR, CLASS_NAMES, CLASSES, RESULTS_DIR, ROOT
from ...core.data import dev_and_test, list_images
from ...core.metrics import compute_metrics
from ...core.report_utils import pm, save_json, save_table
from ...core.experiment import experiment
from ..chung.split_data import phash_all
from ...models.traditional import build_clf, features_all, features_of_images

URL = ("https://data.mendeley.com/public-files/datasets/ptfscwtnyz/files/"
       "23ee1ae3-17e9-4c27-a45f-5c47dd9e2f6d/file_downloaded")
SHA256 = "4add2c932f5a298dc6626fb268c15fbd7b679e892210d3588d9d238765c2cf2c"     # do Mendeley công bố cho Version 1
# ngưỡng gần trùng của bước 1: Hamming <= 2
NEAR = 2


def v1_files():
    """{(lớp, tên file): bytes} của ảnh gốc Version 1; tải một lần vào data/cache/ và kiểm tra mã băm."""
    z = CACHE_DIR / "banana_v1.zip"
    if not z.exists():
        # Mendeley trả 403 với User-Agent mặc định của urllib
        req = urllib.request.Request(URL, headers={"User-Agent": "curl/8"})
        z.write_bytes(urllib.request.urlopen(req, timeout=300).read())
    if hashlib.sha256(z.read_bytes()).hexdigest() != SHA256:
        raise SystemExit(f"{z}: sai mã băm SHA-256, xóa file rồi chạy lại")
    out = {}
    with zipfile.ZipFile(z) as zf:
        for n in zf.namelist():
            p = PurePosixPath(n)
            cls = p.parent.name.lower().replace(" ", "_")
            if p.suffix.lower() == ".jpg" and cls in CLASSES:
                out[(cls, p.name)] = zf.read(n)
    return out


@experiment("D2", "Version 1 hay Version 2 của bộ dữ liệu")
def main():
    argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter).parse_args()
    v1 = v1_files()
    df = list_images()
    md5_v2 = {hashlib.md5((ROOT / p).read_bytes()).hexdigest() for p in df["path"]}
    md5_v1 = {k: hashlib.md5(b).hexdigest() for k, b in v1.items()}
    only_v1 = sorted(k for k, h in md5_v1.items() if h not in md5_v2)
    n_only_v2 = len(md5_v2 - set(md5_v1.values()))
    # ảnh chỉ có ở Version 1: giải mã, đưa về 256×256, tính khoảng cách pHash tới ảnh gần nhất của Version 2
    imgs = np.stack([cv2.resize(cv2.cvtColor(cv2.imdecode(np.frombuffer(v1[k], np.uint8), cv2.IMREAD_COLOR),
                                             cv2.COLOR_BGR2RGB), (256, 256),
                                interpolation=cv2.INTER_AREA) for k in only_v1])
    y_extra = np.array([CLASSES.index(c) for c, _ in only_v1])
    bits2 = phash_all(df).astype(np.int32)
    bits1 = np.array([imagehash.phash(Image.open(io.BytesIO(v1[k])).convert("RGB"), hash_size=8).hash.flatten()
                      for k in only_v1], dtype=np.int32)
    ham = bits1 @ (1 - bits2).T + (1 - bits1) @ bits2.T
    nearest = ham.min(1)
    dev, te = dev_and_test()
    test_idx = set(te["idx"].values)
    near_test = int(sum(d <= NEAR and int(j) in test_idx for d, j in zip(nearest, ham.argmin(1))))
    rows = [{"Lớp": CLASS_NAMES[i], "Version 1": sum(c == cls for c, _ in v1),
             "Version 2": int((df["label_id"] == i).sum()),
             "Chỉ có ở Version 1": int((y_extra == i).sum()),
             f"Trong đó gần trùng với ảnh Version 2 (Hamming ≤ {NEAR})":
                 int(((y_extra == i) & (nearest <= NEAR)).sum())}
            for i, cls in enumerate(CLASSES)]
    rows.append({"Lớp": "Tổng", **{c: sum(r[c] for r in rows) for c in rows[0] if c != "Lớp"}})
    print(save_table("D2", rows, "table_versions",
                     title="D2: số ảnh gốc của Version 1 và Version 2, và các ảnh chỉ có ở Version 1"))
    # thêm ảnh chỉ có ở Version 1 vào phần huấn luyện; phần đánh giá giữ nguyên
    sel = json.loads((RESULTS_DIR / "select_traditional" / "selected.json").read_text(encoding="utf-8"))
    ids, y, ids_te, y_te = dev["idx"].values, dev["label_id"].values, te["idx"].values, te["label_id"].values
    res, rows = {}, []
    for key in ("trad_color", "trad_edge", "trad_hog", "trad_fusion"):
        cfg = sel[key]
        Xall, dims = features_all(cfg)
        X, Xte, Xe = Xall[ids], Xall[ids_te], features_of_images(cfg, imgs)
        def make():
            return build_clf(cfg, dims)
        a = cv_eval(X, y, make)
        b = cv_eval(X, y, make,
                    fit_transform=lambda Xtr, ytr, tr: (np.concatenate([Xtr, Xe]), np.concatenate([ytr, y_extra])))
        ta = compute_metrics(y_te, make().fit(X, y).predict(Xte))
        tb = compute_metrics(y_te, make().fit(np.concatenate([X, Xe]), np.concatenate([y, y_extra])).predict(Xte))
        def err(m):
            return int(round((1 - m["accuracy"]) * len(y_te)))
        res[key] = {"config": cfg["name"], "cv_v2": a["macro_f1"], "cv_v2_std": a["macro_f1_std"],
                    "cv_v2_plus": b["macro_f1"], "cv_v2_plus_std": b["macro_f1_std"],
                    "test_v2": ta["macro_f1"], "test_v2_plus": tb["macro_f1"],
                    "test_errors_v2": err(ta), "test_errors_v2_plus": err(tb)}
        rows.append({"Cấu hình": cfg["name"], "CV, Version 2": pm(a["macro_f1"], a["macro_f1_std"], 4),
                     f"CV, thêm {len(only_v1)} ảnh của Version 1 vào phần huấn luyện":
                         pm(b["macro_f1"], b["macro_f1_std"], 4),
                     "Chênh CV": f"{b['macro_f1'] - a['macro_f1']:+.4f}",
                     "Test, Version 2": f"{ta['macro_f1']:.4f} ({err(ta)} ảnh sai)",
                     "Test, thêm ảnh Version 1": f"{tb['macro_f1']:.4f} ({err(tb)} ảnh sai)"})
    print(save_table("D2", rows,
                     title=("D2: thêm các ảnh chỉ có ở Version 1 vào phần huấn luyện (macro-F1; đánh giá trên cùng "
                            "fold giữ lại và cùng tập test của Version 2)")))
    save_json(RESULTS_DIR / "D2" / "metrics.json",
              {"n_v1": len(v1), "n_v2": len(df), "n_only_v1": len(only_v1), "n_only_v2": n_only_v2,
               "only_v1_files": [f"{c}/{n}" for c, n in only_v1], "nearest_hamming_to_v2": nearest.tolist(),
               "n_near_duplicate_of_v2": int((nearest <= NEAR).sum()),
               "n_near_duplicate_of_v2_test_image": near_test, "results": res})


if __name__ == "__main__":
    main()

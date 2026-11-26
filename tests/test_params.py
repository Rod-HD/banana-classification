"""Kiểm tra src/params.py khớp với các giá trị còn nằm trong thân hàm (assert thuần): python -m tests.test_params

Thân hàm thuật toán không sửa, nên một số giá trị (mặc định của make_clf, lớp tăng cường ảnh, Dropout,
tỉ lệ chia tập) vẫn viết trực tiếp trong code; test này bắt khi hai nơi lệch nhau.
"""
import inspect

from src import config, params as P

# 1. config nhập lại từ params
assert (config.SEED, config.IMG_SIZE, config.N_FOLDS) == (P.SEED, P.IMG_SIZE, P.N_FOLDS)

# 2. tỉ lệ chia tập: make_splits gọi train_test_split(test_size=0.30) rồi chia đôi phần còn lại
from src.experiments.chung.split_data import make_splits
src = inspect.getsource(make_splits)
assert f"test_size={1 - P.SPLIT[0]:.2f}" in src and f"test_size={P.SPLIT[2] / (P.SPLIT[1] + P.SPLIT[2]):.2f}" in src, src
assert abs(sum(P.SPLIT) - 1) < 1e-12

# 3. mặc định của make_clf
from src.models.traditional import make_clf
for kind, want in (("knn", P.KNN_DEFAULT), ("logreg", P.LOGREG_DEFAULT), ("svm", dict(P.SVM_DEFAULT, random_state=P.SEED))):
    got = make_clf(kind).steps[-1][1].get_params()
    assert all(got[k] == v for k, v in want.items()), (kind, got)

# 4. mặc định của đặc trưng (chữ ký hàm)
from src.features import color, edge, hog
d = lambda fn, a: inspect.signature(fn).parameters[a].default
assert d(color.rgb_hist, "bins") == P.RGB_BINS and d(color.hsv_hist, "bins") == P.HSV_BINS and d(color.hs_hist, "bins") == P.HS_BINS
assert (d(color.dominant_colors, "k"), d(color.dominant_colors, "size")) == (P.DOMINANT_K, P.DOMINANT_SIZE)
assert (d(color.ccv, "n_levels"), d(color.ccv, "tau_frac")) == (P.CCV_LEVELS, P.CCV_TAU)
assert d(edge.edge_vector, "op") == P.EDGE_OP and set(edge.KERNELS) == set(P.EDGE_OPS)
assert {k: d(hog.hog_batch, k) for k in P.HOG} == P.HOG
assert hog.hog_dim() == 3780

# 5. CNN: kích thước ảnh, lr/epoch/patience, batch, tăng cường, Dropout
from src.models.cnn import models as M, train as T
assert M.INPUT_SIZE == P.CNN_INPUT_SIZE and T.DEFAULTS == P.CNN_TRAIN and d(T.fit_loop, "batch") == P.BATCH
assert M.IMAGENET_MEAN_RGB == P.IMAGENET_MEAN_RGB
aug = {type(l).__name__: l for l in M.augmentation().layers}
assert aug["RandomFlip"].mode == P.AUGMENT["flip"]
assert abs(aug["RandomRotation"].factor[1] * 360 - P.AUGMENT["rotation_deg"]) < 1e-9, aug["RandomRotation"].factor
assert abs(aug["RandomZoom"].height_factor - P.AUGMENT["zoom"]) < 1e-12, aug["RandomZoom"].height_factor
assert M.a_dropout(dropout=True).get_layer("dropout").rate == P.DROPOUT["a_dropout"]
assert M.b_head(8).get_layer("dropout").rate == P.DROPOUT["b_head"]

# 6. lưới L1 lấy từ params
from src.experiments.chung.grid import CS_LR, CS_SVM, HOG, KS
assert (KS, CS_LR, CS_SVM) == (P.KNN_K, P.LOGREG_C, P.SVM_C)
assert HOG == ["hog", {"size": [64, 128], "cell": 8, "bins": 9}]   # dạng này nằm trong khóa cache và trong cfg đã lưu

# 7. lớp Feature mô tả đúng 11 đặc trưng đơn của lưới
from src.experiments.chung.grid import COLOR, NONNEG, SHAPE
from src.features import FEATURES
assert list(FEATURES) == [*COLOR, *SHAPE] and [f.part for f in FEATURES.values()] == [*COLOR.values(), *SHAPE.values()]
assert {f.name for f in FEATURES.values() if f.nonneg} == set(NONNEG) and FEATURES["HOG"].dim == 3780

# 8. độ đo × chuẩn hóa của KNN trong lưới L1 (ghi lại; nguồn là thân clf_grid)
from src.experiments.chung.grid import clf_grid
sc = lambda parts: list(dict.fromkeys((c["cparams"]["metric"], c["scale"]) for c in clf_grid(parts) if c["clf"] == "knn"))
assert sc([["rgb_hist", {}]]) == list(P.KNN_SCALINGS) and sc([["moments", {}]]) == list(P.KNN_SCALINGS[:3])
assert sc([["rgb_hist", {}], HOG]) == list(P.KNN_SCALINGS[:2])

# 9. biến thể CNN chốt (ghi lại; nguồn là l2_pick trên results/cnn/) và CNN của các nhánh
from src.experiments.chung import pipeline
from src.experiments.chung.grid import l2_pick
from src.models.cnn.runs import meta
assert {m: (l2_pick(m), meta(l2_pick(m))["lr"]) for m in P.CNN_FINAL} == P.CNN_FINAL
assert pipeline.CNN_CFG is P.CNN_CFG and {m: c[0] for m, c in P.CNN_CFG.items()} == P.CNN_INPUT_SIZE

# 10. phân đoạn, bootstrap (chữ ký hàm)
from src.core import segmentation as S
from src.experiments.chung.final_eval import bootstrap_ci
assert (d(S.global_threshold, "t"), d(S.adaptive, "block"), d(S.adaptive, "c"), d(S.kmeans_color, "k"), d(S.otsu_color_distance, "ring"),
        d(S.background_surface, "order"), d(S.background_surface, "iters"), d(S.background_surface, "small")) == (127, 51, 5, 2, 8, 2, 3, 128)
assert d(bootstrap_ci, "n") == P.BOOTSTRAP_N == 2000

print("test_params: ok")

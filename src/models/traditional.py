"""Mô hình truyền thống: bộ phân lớp (make_clf, BlockScaler) và cấu hình (đặc trưng + cách ghép + bộ phân lớp).

Mô tả một cấu hình truyền thống (đặc trưng + cách ghép + bộ phân lớp) dưới dạng dict,
dùng chung cho bước chọn siêu tham số, đánh giá cuối, thí nghiệm I2/S2 và demo.

    cfg = {"name": ..., "parts": [["hsv_hist", {}], ["hog", {"size": [64, 128]}]],
           "fusion": "balanced" | "plain", "clf": "logreg", "cparams": {"C": 1.0}, "scale": "standard"}
"""
from __future__ import annotations

import numpy as np
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import FunctionTransformer, Normalizer, StandardScaler
from sklearn.svm import LinearSVC

from ..config import SEED
from ..features import compute, extract
from ..core.transforms import transformed_images


def _sqrt_l1(X):
    """Căn bậc hai của histogram đã chuẩn hóa L1: Euclidean trên kết quả = Hellinger (sai khác hằng số)."""
    X = np.maximum(X, 0)
    return np.sqrt(X / np.maximum(X.sum(1, keepdims=True), 1e-12))


def make_scaler(scale: str):
    if scale == "standard":
        return [StandardScaler()]
    if scale == "unit":          # chuẩn hóa mỗi vector về vector đơn vị (L2)
        return [Normalizer("l2")]
    if scale == "hellinger":
        return [FunctionTransformer(_sqrt_l1)]
    if scale == "none":
        return []
    raise ValueError(scale)


class BlockScaler(BaseEstimator, TransformerMixin):
    """Chuẩn hóa từng phần trước khi ghép: z-score từng chiều, rồi chia mỗi phần cho căn bậc hai
    số chiều của phần đó, để mỗi phần (màu, HOG) đóng góp ngang nhau vào khoảng cách."""

    def __init__(self, dims):
        self.dims = dims

    def fit(self, X, y=None):
        self.scaler_ = StandardScaler().fit(X)
        self.w_ = np.concatenate([np.full(d, 1.0 / np.sqrt(d)) for d in self.dims]).astype(np.float32)
        return self

    def transform(self, X):
        return self.scaler_.transform(X) * self.w_


def make_clf(kind: str = "knn", scale: str = "standard", **kw):
    """kind: knn | logreg | svm. scale: standard | unit | hellinger | none."""
    steps = make_scaler(scale)
    if kind == "knn":
        p = dict(n_neighbors=5, weights="uniform", metric="euclidean", algorithm="brute")
        p.update(kw)
        steps.append(KNeighborsClassifier(**p))
    elif kind == "logreg":
        p = dict(C=1.0, max_iter=2000)
        p.update(kw)
        steps.append(LogisticRegression(**p))
    elif kind == "svm":
        p = dict(C=0.01, max_iter=5000, random_state=SEED)
        p.update(kw)
        steps.append(LinearSVC(**p))
    else:
        raise ValueError(kind)
    return make_pipeline(*steps)


def _params(fp):
    fp = dict(fp)
    if "size" in fp:
        fp["size"] = tuple(fp["size"])
    if "bins" in fp and isinstance(fp["bins"], list):
        fp["bins"] = tuple(fp["bins"])
    return fp


def features_all(cfg, variant: str = "clean") -> tuple[np.ndarray, list[int]]:
    """Đặc trưng của toàn bộ 2471 ảnh (theo thứ tự list_images) cho cấu hình cfg."""
    Xs = [extract(f, transformed_images(variant), f"all256_{variant}", **_params(fp)) for f, fp in cfg["parts"]]
    return np.concatenate(Xs, axis=1), [x.shape[1] for x in Xs]


def features_of_images(cfg, imgs: np.ndarray) -> np.ndarray:
    """Đặc trưng của một mảng ảnh bất kỳ (N, 256, 256, 3) uint8, không cache."""
    return np.concatenate([compute(f, imgs, n_jobs=1, **_params(fp)) for f, fp in cfg["parts"]], axis=1)


def build_clf(cfg, dims):
    kw = dict(cfg.get("cparams", {}))
    if len(cfg["parts"]) > 1 and cfg.get("fusion", "balanced") == "balanced":
        base = make_clf(cfg["clf"], scale="none", **kw)
        return make_pipeline(BlockScaler(dims), *[s for _, s in base.steps])
    return make_clf(cfg["clf"], scale=cfg.get("scale", "standard"), **kw)


class TraditionalModel:
    """Một cấu hình truyền thống (đặc trưng + cách ghép + bộ phân lớp) dạng lớp mỏng bọc features_all, features_of_images,
    build_clf và cv_eval. Nhận đúng dạng cfg đã lưu trong results/select_traditional/selected.json và models/trad_best.joblib."""

    def __init__(self, cfg: dict, clf=None):
        self.cfg, self.clf, self.dims = cfg, clf, None

    def features(self, variant: str = "clean") -> np.ndarray:
        """Đặc trưng (có cache) của toàn bộ 2471 ảnh, theo thứ tự list_images."""
        X, self.dims = features_all(self.cfg, variant)
        return X

    def features_of(self, imgs: np.ndarray) -> np.ndarray:
        return features_of_images(self.cfg, imgs)

    def build(self, dims=None):
        return build_clf(self.cfg, dims if dims is not None else self.dims)

    def fit(self, X, y):
        self.clf = self.build().fit(X, y)
        return self

    def predict(self, X):
        return self.clf.predict(X)

    def predict_proba(self, X):
        return self.clf.predict_proba(X)

    def cross_validate(self, X, y, **kw) -> dict:
        """5-fold CV (src.core.cv.cv_eval) với bộ phân lớp của cấu hình này."""
        from ..core.cv import cv_eval
        dims = self.dims
        return cv_eval(X, y, lambda: build_clf(self.cfg, dims), **kw)


def fusion_clf(kind, dims, balanced=True, **kw):
    """Bộ phân lớp cho đặc trưng ghép: chuẩn hóa từng phần (BlockScaler) hoặc z-score chung; dùng ở C5 (thaiduy), S2 (quocduy), N7 (khoa)."""
    base = make_clf(kind, scale="none", **kw)
    return make_pipeline(BlockScaler(dims) if balanced else StandardScaler(), *[s for _, s in base.steps])

"""Hàm dùng chung cho các thí nghiệm: lớp Experiment + registry (mã thí nghiệm → chủ, hàm, thư mục kết quả)
và các hàm của nhóm truyền thống."""
from __future__ import annotations

import importlib
import sys
import time
from dataclasses import dataclass
from typing import Callable

import numpy as np

from .cv import cv_eval, strip
from ..models.traditional import make_clf
from .data import dev_and_test, load_all_images
from ..features import compute, extract
from .report_utils import exp_dir, save_json
from .transforms import transformed_images

# ---------------------------------------------------------------- lựa chọn dùng chung giữa các người
# (M1-M6 của thaiduy.color, C1 của thaiduy.edge và C2-C5 của quocduy.shape; P1-P4 của thaiduy.knn và P5-P6 của
# quocduy.linear)
CLFS = ["knn", "logreg"]
CLF_NAME = {"knn": "KNN (k=5)", "logreg": "LogReg"}
FEATS = [("moments", "Moment màu (9 chiều)"), ("hsv_hist", "Hist HSV (512 chiều)"),
         ("hog", "HOG 64×128 (3780 chiều)")]

# ---------------------------------------------------------------- registry thí nghiệm
OWNERS = ("thaiduy", "quocduy", "khoa")       # phần 1, 2, 3


@dataclass
class Experiment:
    """Một mã thí nghiệm. `owner` suy từ package src.experiments.<người>; ngoài đó là "chung".
    `outputs`: các mẫu đường dẫn (tính từ gốc repo) mà thí nghiệm ghi ra; mẫu cụ thể nhất quyết định chủ của một file.
    `new`: mã lưới bổ sung (L4-L6, L9-L14), chỉ chạy khi gọi tên hoặc `--who <người> --new`; module của nó nhận
    `--dry-run`."""
    code: str
    title: str
    owner: str
    fn: Callable
    module: str
    cli: str
    slides: tuple = ()
    outputs: tuple = ()
    new: bool = False

    @property
    def argv(self) -> list[str]:
        """Tham số sau `python -m <module>` để chạy riêng mã này."""
        return [] if self.fn.__name__ == "main" else ["--only", self.cli]


REGISTRY: dict[str, Experiment] = {}


def _module_name(name: str) -> str:
    """Tên thật của module, kể cả khi nó đang chạy bằng `python -m` (lúc đó __name__ là "__main__")."""
    if name == "__main__":
        spec = getattr(sys.modules.get("__main__"), "__spec__", None)
        return spec.name if spec else name
    return name


def experiment(code: str, title: str, cli: str | None = None, outputs=None, slides=(), new: bool = False):
    """Đăng ký hàm làm thí nghiệm `code`. `cli`: tên trong `--only` của module (mặc định = code)."""
    def deco(fn):
        mod = _module_name(fn.__module__)
        p = mod.split(".")
        owner = p[2] if len(p) > 3 and p[1] == "experiments" and p[2] in OWNERS else "chung"
        old = REGISTRY.get(code)
        if old is not None and old.module != mod:
            raise ValueError(f"mã {code} đăng ký hai lần: {old.module} và {mod}")
        outs = tuple(outputs or (f"results/{code}/", f"results/figures/{code}_*"))
        REGISTRY[code] = Experiment(code, title, owner, fn, mod, cli or code, tuple(slides), outs, new)
        return fn
    return deco


def exps(module: str, order: str | None = None) -> dict:
    """{tên trong --only: hàm} của một module, dựng từ registry theo thứ tự định nghĩa (hoặc theo `order`).
    Một hàm đăng ký nhiều mã (P5, P6) chỉ xuất hiện một lần, dưới mã đăng ký đầu."""
    mod, d = _module_name(module), {}
    for e in REGISTRY.values():
        if e.module == mod and e.fn not in d.values():
            d[e.cli] = e.fn
    return {k: d[k] for k in order.split()} if order else d


def extra_outputs() -> dict[str, list[str]]:
    """OUTPUTS khai báo trong src/experiments/<người>/__main__.py: những gì mỗi người ghi ngoài thư mục của các mã thí
    nghiệm."""
    return {w: list(importlib.import_module(f"src.experiments.{w}.__main__").OUTPUTS) for w in (*OWNERS, "chung")}


def _match(pattern: str, path: str) -> bool:
    """Mẫu kết thúc bằng "/" khớp mọi file nằm dưới thư mục khớp mẫu; mẫu khác so cả đường dẫn (fnmatch)."""
    from fnmatch import fnmatchcase
    if pattern.endswith("/"):
        parts = path.split("/")
        return any(fnmatchcase("/".join(parts[:k]), pattern[:-1]) for k in range(1, len(parts)))
    return fnmatchcase(path, pattern)


def owners_of(path: str) -> tuple[set[str], list[str]]:
    """Chủ của một file (đường dẫn tính từ gốc repo, dấu /) theo mẫu khớp cụ thể nhất (nhiều ký tự cố định nhất).
    Trả về (tập chủ ở mức cụ thể nhất, các nguồn khai báo mẫu đó); tập rỗng nếu không mẫu nào khớp."""
    rules = [(p, e.owner, e.code) for e in load_all().values() for p in e.outputs]
    rules += [(p, w, f"{w}/__main__.OUTPUTS") for w, ps in extra_outputs().items() for p in ps]
    hit = [(len(p) - p.count("*"), o, src) for p, o, src in rules if _match(p, path)]
    if not hit:
        return set(), []
    top = max(h[0] for h in hit)
    return {o for s, o, _ in hit if s == top}, [src for s, _, src in hit if s == top]


def load_all() -> dict[str, Experiment]:
    """Nạp mọi module trong src/experiments/ (mỗi module đăng ký thí nghiệm của nó bằng @experiment)."""
    import pkgutil
    from .. import experiments
    for m in pkgutil.walk_packages(experiments.__path__, experiments.__name__ + "."):
        if not m.name.endswith(".__main__"):
            importlib.import_module(m.name)
    return REGISTRY


# ---------------------------------------------------------------- nhóm truyền thống
_DEV = None


def dev_set():
    """(ids, y) của tập phát triển train+val, theo thứ tự idx tăng dần."""
    global _DEV
    if _DEV is None:
        dev, _ = dev_and_test()
        _DEV = (dev["idx"].values, dev["label_id"].values)
    return _DEV


def dev_features(name: str, variant: str = "clean", **params) -> np.ndarray:
    """Đặc trưng `name` của tập phát triển, tính trên ảnh sạch hoặc ảnh đã qua phép biến đổi `variant`."""
    ids, _ = dev_set()
    X = extract(name, transformed_images(variant), f"all256_{variant}", **params)
    return X[ids]


def all_features(name: str, variant: str = "clean", **params) -> np.ndarray:
    return extract(name, transformed_images(variant), f"all256_{variant}", **params)


def extract_ms(name: str, n: int = 100, **params) -> float:
    """Thời gian rút đặc trưng một ảnh (ms), đo đơn luồng trên n ảnh đầu của tập phát triển."""
    ids, _ = dev_set()
    imgs = np.stack([load_all_images(256)[i] for i in ids[:n]])
    compute(name, imgs[:4], n_jobs=1, **params)        # làm nóng
    t0 = time.perf_counter()
    compute(name, imgs, n_jobs=1, **params)
    return 1000 * (time.perf_counter() - t0) / n


def run(feat, clf="knn", variants=(), fparams=None, cparams=None, scale="standard", **kw):
    """Chạy 5-fold CV cho (đặc trưng, bộ phân lớp); `variants` là tên các phép biến đổi áp lên fold giữ lại."""
    fparams = fparams or {}
    cparams = cparams or {}
    _, y = dev_set()
    X = dev_features(feat, **fparams)
    V = {v: dev_features(feat, v, **fparams) for v in variants}
    return cv_eval(X, y, lambda: make_clf(clf, scale=scale, **cparams), variants=V, **kw)


def summary_row(experiment, config, res, condition="clean", group="truyền thống", eval_set="5-fold CV (train+val)",
                **extra):
    r = res if condition == "clean" else res["variants"][condition]
    row = {"experiment": experiment, "group": group, "config": config, "condition": condition,
           "eval_set": eval_set, "macro_f1": round(r["macro_f1"], 4),
           "macro_f1_std": round(r.get("macro_f1_std", float("nan")), 4),
           "accuracy": round(r["accuracy"], 4), "n_features": res.get("n_features"),
           "fit_time_s": round(res.get("fit_time_s", float("nan")), 4),
           "predict_ms_per_image": round(res.get("predict_ms_per_image", float("nan")), 4)}
    row.update(extra)
    return row


def register(exp: str, rows: list[dict]):
    """Lưu các dòng tổng hợp của thí nghiệm để src.experiments.chung.summarize gom vào results/summary.csv."""
    save_json(exp_dir(exp) / "summary_rows.json", rows)


__all__ = ["dev_set", "dev_features", "all_features", "extract_ms", "run", "summary_row", "register",
           "cv_eval", "make_clf", "strip", "experiment", "exps", "Experiment", "REGISTRY"]

"""Nạp mô hình CNN đã huấn luyện và dự đoán trên ảnh RGB uint8 bất kỳ (tự resize về kích thước của mô hình)."""
from __future__ import annotations

import json
import os

os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")
import keras
import numpy as np

from ...config import CKPT_DIR, RESULTS_DIR
from . import models as M
from .train import resize_batch


def run_meta(run: str) -> dict:
    return json.loads((RESULTS_DIR / "cnn" / run / "metrics.json").read_text())


def full_model(run: str):
    """Mô hình đầy đủ ảnh → xác suất 4 lớp (ghép thân đóng băng với phần đầu nếu cần). Run học với --gray nhận ảnh xám lặp 3 kênh:
    đổi ảnh bằng `prepare` (CNNModel tự làm)."""
    meta = run_meta(run)
    kind = meta["model"]
    if kind == "a_vgg16":      # L8b (unfreeze block5): best.keras = block5 + phần đầu, nhận đầu ra block4_pool
        base = M.vgg16_features(meta["input_size"], "block4_pool" if meta.get("unfreeze") else None)
        head = keras.models.load_model(CKPT_DIR / run / "best.keras")
        return keras.Model(base.input, head(base.output), name="a_vgg16")
    if kind.startswith("b_") and meta.get("frozen_backbone"):
        model, base = M.b_model(kind, meta["input_size"], augment=False)
        head = M.b_head(base.output_shape[-1]); head.load_weights(CKPT_DIR / run / "best.keras")
        model.get_layer("softmax").set_weights(head.get_layer("softmax").get_weights())
        return model
    return keras.models.load_model(CKPT_DIR / run / "best.keras")


def embedding_model(run: str):
    """Mô hình ảnh → embedding ở lớp áp chót (a_vgg16: Dense(256); hướng B: vector sau GlobalAveragePooling)."""
    meta = run_meta(run)
    if meta["model"] == "a_vgg16":
        base = M.vgg16_features(meta["input_size"])
        head = keras.models.load_model(CKPT_DIR / run / "best.keras")
        emb = keras.Model(head.input, head.get_layer("fc2").output)
        return keras.Model(base.input, emb(base.output))
    m = full_model(run)
    return keras.Model(m.input, m.get_layer("embedding").output)


def prepare(meta: dict, imgs: np.ndarray) -> np.ndarray:
    """Ảnh RGB uint8 → đầu vào của run: resize về kích thước của run; run học với --gray (meta "gray") đổi sang ảnh xám lặp 3 kênh
    đúng như lúc huấn luyện (core.transforms.to_gray sau khi resize)."""
    x = resize_batch(imgs, meta["input_size"])
    if meta.get("gray"):
        from ...core.transforms import to_gray
        x = np.stack([to_gray(np.asarray(im)) for im in x])
    return x.astype(np.float32)


class CNNModel:
    """Một run CNN đã huấn luyện: gọi trên ảnh RGB uint8 (N, H, W, 3) → xác suất 4 lớp (tự resize về kích thước của mô hình)."""

    def __init__(self, run: str, model=None):
        self.run, self.meta = run, run_meta(run)
        self.size = self.meta["input_size"]
        self.model = model or full_model(run)

    def __call__(self, imgs: np.ndarray, batch: int = 32) -> np.ndarray:
        return self.model.predict(prepare(self.meta, imgs), batch_size=batch, verbose=0)

    def embedding(self, imgs: np.ndarray, batch: int = 32) -> np.ndarray:
        """Vector ở lớp áp chót (xem embedding_model)."""
        if not hasattr(self, "_emb"):
            self._emb = embedding_model(self.run)
        return self._emb.predict(prepare(self.meta, imgs), batch_size=batch, verbose=0)


Predictor = CNNModel   # tên cũ, giữ cho các lời gọi Predictor(run)(imgs)

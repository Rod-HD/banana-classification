"""Kiến trúc CNN của đồ án (theo bài giảng): a_lenet (học từ đầu) và a_vgg16
(transfer learning, đóng băng phần tích chập).

Mọi mô hình nhận ảnh RGB giá trị 0-255; phần chuẩn hóa nằm trong mô hình.
"""
from __future__ import annotations

import os

os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")
import keras
import numpy as np
from keras import layers

from ...params import CNN_INPUT_SIZE, IMAGENET_MEAN_RGB

N_CLASSES = 4
INPUT_SIZE = CNN_INPUT_SIZE


def a_lenet(size: int = 64):
    """Kiểu LeNet-5: Conv(6, 5×5) → MaxPool → Conv(16, 5×5) → MaxPool → Flatten → Dense(120) → Dense(84) → Softmax(4).
    Giữ nguyên thứ tự và tên lớp để nạp được best.keras đã lưu."""
    inp = keras.Input((size, size, 3), name="image")
    x = layers.Rescaling(1 / 255.0, name="rescale")(inp)
    x = layers.Conv2D(6, 5, activation="relu", name="conv1")(x)
    x = layers.MaxPooling2D(2, name="pool1")(x)
    x = layers.Conv2D(16, 5, activation="relu", name="conv2")(x)
    x = layers.MaxPooling2D(2, name="pool2")(x)
    x = layers.Flatten(name="flatten")(x)
    x = layers.Dense(120, activation="relu", name="fc1")(x)
    x = layers.Dense(84, activation="relu", name="fc2")(x)
    out = layers.Dense(N_CLASSES, activation="softmax", name="softmax")(x)
    return keras.Model(inp, out, name="a_lenet")


def vgg16_features(size: int = 224):
    """Phần tích chập VGG16 ImageNet đóng băng: ảnh RGB 0-255 → bản đồ đặc trưng 7×7×512.
    Trừ trung bình ImageNet bằng lớp Normalization và đảo trục kênh của kernel tích chập đầu tiên (trọng số gốc học trên
    ảnh BGR): tương đương preprocess_input kiểu 'caffe'."""
    base = keras.applications.VGG16(include_top=False, weights="imagenet", input_shape=(size, size, 3))
    first = next(l for l in base.layers if isinstance(l, layers.Conv2D))
    w = first.get_weights()
    w[0] = w[0][:, :, ::-1, :]
    first.set_weights(w)
    inp = keras.Input((size, size, 3), name="image")
    x = layers.Normalization(mean=IMAGENET_MEAN_RGB, variance=[1.0, 1.0, 1.0], name="imagenet_mean")(inp)
    m = keras.Model(inp, base(x, training=False), name="vgg16_rgb")
    m.trainable = False
    return m


def a_vgg16_head(feat_shape=(7, 7, 512)):
    """Phần đầu của a_vgg16 đúng ví dụ bài giảng: Flatten → Dense(1024) → Dense(256) → Softmax(4)."""
    inp = keras.Input(feat_shape, name="vgg16_features")
    x = layers.Flatten(name="flatten")(inp)
    x = layers.Dense(1024, activation="relu", name="fc1")(x)
    x = layers.Dense(256, activation="relu", name="fc2")(x)
    out = layers.Dense(N_CLASSES, activation="softmax", name="softmax")(x)
    return keras.Model(inp, out, name="a_vgg16_head")


def count_params(model) -> dict:
    tr = int(sum(np.prod(w.shape) for w in model.trainable_weights))
    nt = int(sum(np.prod(w.shape) for w in model.non_trainable_weights))
    return {"total": tr + nt, "trainable": tr, "non_trainable": nt}

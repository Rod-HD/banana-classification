"""Tiền xử lý vùng ảnh cho L5 (core.transforms.region). Mọi hàm nhận và trả về ảnh RGB uint8 256×256.

  flatten_background  nền phẳng: giữ nguyên màu quả chuối (theo mask), thay toàn bộ nền bằng một màu trắng phẳng
  crop_to_object      cắt theo khung bao của quả chuối (có lề), đệm thành hình vuông, resize về kích thước ban đầu
"""
from __future__ import annotations

import cv2
import numpy as np

WHITE = 235          # mức xám của nền phẳng


def flatten_background(img, mask):
    """Giữ quả chuối (mask, viền làm mềm), phần còn lại tô màu trắng phẳng."""
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    a = cv2.GaussianBlur(cv2.dilate(mask, k), (5, 5), 0).astype(np.float32)[..., None] / 255.0
    return np.clip(a * img.astype(np.float32) + (1 - a) * WHITE, 0, 255).astype(np.uint8)


def crop_to_object(img, mask, margin: float = 0.12):
    """Cắt theo khung bao của mask, thêm lề, đệm nền trắng thành hình vuông, resize về kích thước ban đầu.
    Nếu mask rỗng hoặc quá nhỏ (phân đoạn hỏng) thì giữ nguyên ảnh."""
    h, w = mask.shape
    ys, xs = np.where(mask > 0)
    if len(ys) < 0.002 * h * w:
        return img
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    side = int(round(max(y1 - y0, x1 - x0) * (1 + 2 * margin)))
    cy, cx = (y0 + y1) // 2, (x0 + x1) // 2
    canvas = np.full((side, side, 3), WHITE, np.uint8)
    sy0, sx0 = cy - side // 2, cx - side // 2
    ya, yb, xa, xb = max(sy0, 0), min(sy0 + side, h), max(sx0, 0), min(sx0 + side, w)
    canvas[ya - sy0:yb - sy0, xa - sx0:xb - sx0] = img[ya:yb, xa:xb]
    return cv2.resize(canvas, (w, h), interpolation=cv2.INTER_AREA if side > w else cv2.INTER_LINEAR)

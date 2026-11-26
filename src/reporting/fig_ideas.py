"""9 hình "ý tưởng" cho phần 3 của slide (kế hoạch v2 mục C.2): results/figures/idea_<phương pháp>.png.

Hình tự vẽ (sơ đồ) hoặc vẽ từ ảnh của bộ dữ liệu (ảnh train), không lấy hình bên ngoài, không chạy mô hình đã huấn luyện:
  idea_color      ảnh chuối, histogram H và S (8 bin như nhóm dùng), 3 màu chủ đạo, ảnh xáo trộn 4×4 có cùng histogram
  idea_knn        điểm thật (2 moment màu của ảnh train), một ảnh truy vấn và láng giềng gần nhất theo k, độ đo của KNN nhóm chốt (trad_edge)
  idea_lenet      sơ đồ khối Conv → Pool → Conv → Pool → Dense → Softmax
  idea_edge       ảnh xám và độ lớn đáp ứng của 4 toán tử (Roberts, Prewitt, Sobel: gradient; Laplacian: đạo hàm bậc hai)
  idea_hog        ảnh 64×128, độ lớn gradient, hướng gradient chủ đạo theo từng ô 8×8
  idea_linear     LogReg (sigmoid) và Linear SVM (lề mềm) trên 2 đặc trưng thật của 2 lớp
  idea_transfer   thân VGG16 đã học trên ImageNet (đóng băng) + đầu mới (học)
  idea_mobilenet  tích chập thường so với tích chập tách theo chiều sâu (depthwise + 1×1)
  idea_resnet     khối bottleneck có đường tắt: ReLU(F(x) + x)
Cỡ hình: đặt vào vùng 140×42 mm trên slide 160×90 mm thì chữ FS = 15 còn ≥ 7 pt, tức hình (sau bbox tight) rộng ≤ 11.8 inch và
cao ≤ 3.54 inch (15 × min(140 / rộng_mm, 42 / cao_mm) ≥ 7). Chữ số trên trục được nhỏ hơn.

    python -m src.reporting.fig_ideas
"""
from __future__ import annotations

import argparse
import json
from functools import cache

import cv2
import numpy as np
from matplotlib.patches import Ellipse, FancyArrowPatch, FancyBboxPatch, Rectangle

from ..config import CLASS_NAMES, FIG_DIR, RESULTS_DIR, ROOT
from ..core.data import load_all_images, load_split
from ..core.report_utils import plt
from ..features.color import color_moments, dominant_colors
from ..features.edge import gradient_magnitude
from ..features.hog import _resize_batch, hog_cells
from ..params import HOG, HSV_BINS
from .fig_overview import BLUE, GRAY, ORANGE

FS = 15                                       # cỡ chữ nhỏ nhất (trừ số trên trục); tiêu đề hình FS + 3
TICK = 11
CLS_COL = ["#2E7D32", "#1E489F", "#C62828", "#F68921"]
SHORT = [c.replace(" Kola", "") for c in CLASS_NAMES]


def _save(fig, name: str):
    out = FIG_DIR / f"idea_{name}.png"
    fig.savefig(out, dpi=130, bbox_inches="tight"); plt.close(fig)
    print("đã ghi", out.relative_to(ROOT))


def _train():
    """(chỉ số ảnh, nhãn) của tập train."""
    tr = load_split("train")
    return tr["idx"].values, tr["label_id"].values


@cache
def _sample(label: int = 3) -> np.ndarray:
    """Ảnh train vàng điển hình của lớp `label` (mặc định Sagor Kola), 256×256 RGB, dùng chung cho mọi hình: ảnh có tỉ lệ điểm
    vàng (H 18–34, S > 110, V > 120) trừ 3 lần tỉ lệ điểm tối (V < 70: vết đen, quả quá chín) lớn nhất."""
    idx, y = _train()
    imgs = load_all_images(256)

    def score(i):
        h = cv2.cvtColor(np.asarray(imgs[i]), cv2.COLOR_RGB2HSV)
        return ((h[..., 0] >= 18) & (h[..., 0] <= 34) & (h[..., 1] > 110) & (h[..., 2] > 120)).mean() - 3 * (h[..., 2] < 70).mean()
    return np.asarray(imgs[max(idx[y == label], key=score)])


def _box(ax, x, y, w, h, text, fc="#EAF0FA", ec=BLUE, fs=FS, bold=False, hatch=None):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.01", fc=fc, ec=ec, lw=1.6, hatch=hatch))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, weight="bold" if bold else "normal", linespacing=1.3)


def _arrow(ax, p, q, color=GRAY):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=18, color=color, lw=1.8, shrinkA=0, shrinkB=0))


def _canvas(w=11.5, h=3.4):
    fig, ax = plt.subplots(figsize=(w, h)); ax.axis("off"); ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    return fig, ax


def _image(ax, img, x0, x1, yc, w_in, h_in):
    """Vẽ ảnh vuông vào khoảng [x0, x1] của canvas w_in × h_in inch, giữ tỉ lệ, tâm theo chiều dọc ở yc."""
    hh = (x1 - x0) * w_in / h_in / 2
    ax.imshow(img, extent=(x0, x1, yc - hh, yc + hh), aspect="auto")
    return yc + hh


def idea_color():
    img = _sample()
    hsv = cv2.cvtColor(img, cv2.COLOR_RGB2HSV)
    t = 64                                                         # xáo trộn 4×4 ô: cùng điểm ảnh nên cùng histogram
    tiles = [img[i:i + t, j:j + t] for i in range(0, 256, t) for j in range(0, 256, t)]
    order = np.random.default_rng(0).permutation(16)
    shuf = np.vstack([np.hstack([tiles[order[4 * r + c]] for c in range(4)]) for r in range(4)])
    nh, ns = HSV_BINS[0], HSV_BINS[1]                              # 8 bin mỗi kênh, như Hist HSV của nhóm
    fig, ax = plt.subplots(1, 5, figsize=(11.5, 3.2), gridspec_kw={"width_ratios": [1, 1, 1.25, 1.25, 0.8]})
    ax[0].imshow(img); ax[0].set_title("Ảnh gốc", fontsize=FS)
    ax[1].imshow(shuf); ax[1].set_title("Xáo trộn 4×4 ô:\ncùng histogram", fontsize=FS)
    for a in ax[:2]:
        a.axis("off")
    h = np.bincount(hsv[..., 0].ravel().astype(int) * nh // 180, minlength=nh) / hsv[..., 0].size
    hue = [tuple(cv2.cvtColor(np.uint8([[[int((i + 0.5) * 180 / nh), 220, 230]]]), cv2.COLOR_HSV2RGB)[0, 0] / 255) for i in range(nh)]
    ax[2].bar(range(nh), h, color=hue, edgecolor="0.3")
    ax[2].set_title(f"Histogram H\n(sắc độ, {nh} bin)", fontsize=FS); ax[2].set_xticks([-0.5, nh / 2 - 0.5, nh - 0.5], ["0", "90", "180"])
    s = np.bincount(hsv[..., 1].ravel().astype(int) * ns // 256, minlength=ns) / hsv[..., 1].size
    ax[3].bar(range(ns), s, color=plt.cm.YlOrBr(np.linspace(0.05, 0.95, ns)), edgecolor="0.3")
    ax[3].set_title(f"Histogram S\n(độ bão hòa, {ns} bin)", fontsize=FS); ax[3].set_xticks([-0.5, ns / 2 - 0.5, ns - 0.5], ["0", "128", "256"])
    ax[2].set_ylabel("tỉ lệ điểm ảnh", fontsize=FS)
    for a in ax[2:4]:
        a.tick_params(labelsize=TICK)
    d = dominant_colors(img).reshape(-1, 4)                        # (tỉ lệ, R, G, B), sắp giảm dần
    bottom = 0
    for p, *rgb in d:
        ax[4].bar(0, p, bottom=bottom, color=rgb, edgecolor="0.3", width=0.6)
        ax[4].text(0.38, bottom + p / 2, f"{100 * p:.0f}%", va="center", fontsize=FS)
        bottom += p
    ax[4].set_xlim(-0.4, 1.1); ax[4].axis("off"); ax[4].set_title("3 màu chủ đạo\n(k-means)", fontsize=FS)
    fig.suptitle("Đặc trưng màu: đếm màu, bỏ vị trí", fontsize=FS + 3, color=BLUE, weight="bold")
    fig.tight_layout(w_pad=0.6); _save(fig, "color")


def _moments_train():
    idx, y = _train()
    imgs = load_all_images(256)
    X = np.array([color_moments(np.asarray(imgs[i]))[[0, 1]] for i in idx])   # trung bình H, trung bình S
    return (X - X.mean(0)) / X.std(0), y


def _axes_hs(a):
    a.set_xlabel("trung bình H (chuẩn hóa)", fontsize=FS); a.set_ylabel("trung bình S", fontsize=FS); a.tick_params(labelsize=TICK)


def idea_knn():
    # k và độ đo lấy từ KNN nhóm đã chốt (trad_edge: k = 1, Manhattan), không vẽ k = 5 mặc định của scikit-learn (review G6/G7, lỗi 11)
    cp = json.loads((RESULTS_DIR / "select_traditional" / "selected.json").read_text(encoding="utf-8"))["trad_edge"]["cparams"]
    k, manhattan = cp["n_neighbors"], cp["metric"] == "manhattan"
    X, y = _moments_train()
    d_all = np.abs(X[:, None] - X[None]).sum(-1) if manhattan else np.linalg.norm(X[:, None] - X[None], axis=-1)
    np.fill_diagonal(d_all, np.inf)
    nn = np.argsort(d_all, 1)
    # ảnh truy vấn: vùng lẫn nhiều lớp nhất (xét 5 điểm gần nhất) mà k láng giềng vẫn đoán đúng, để thấy "nghe theo điểm gần nhất"
    score = [len(set(y[r[:5]])) * 10 + np.bincount(y[r[:5]]).max() if np.bincount(y[r[:k]]).argmax() == y[i] else -1 for i, r in enumerate(nn)]
    q = int(np.argmax(score))
    xq, nb = X[q], nn[q, :k]
    votes = np.bincount(y[nb], minlength=4)
    fig, ax = plt.subplots(1, 2, figsize=(11.5, 3.5), gridspec_kw={"width_ratios": [1.15, 1]})
    for c in range(4):
        m = (y == c) & (np.arange(len(y)) != q)
        ax[0].scatter(*X[m].T, s=5, alpha=0.45, color=CLS_COL[c], label=SHORT[c])
    r = d_all[q, nb].max()
    lo, hi = xq - 3 * r, xq + 3 * r
    ax[0].add_patch(Rectangle(lo, *(hi - lo), fill=False, ec="k", lw=1.5, ls="--"))
    ax[0].scatter(*xq, marker="*", s=120, color="k", zorder=4)
    ax[0].legend(fontsize=FS, markerscale=2.5, loc="center left", bbox_to_anchor=(1.0, 0.5), handletextpad=0.1, borderaxespad=0.2)
    # tập train có len(y) ảnh: len(y) - 1 điểm màu + 1 ảnh lấy ra làm ảnh cần đoán (★, bỏ khỏi tập láng giềng)
    ax[0].set_title(f"{len(y)} ảnh train, mỗi ảnh một điểm\n(★: 1 ảnh lấy ra làm ảnh cần đoán)", fontsize=FS)
    ax[1].set_title(f"Phóng to: ★ ảnh cần đoán, k = {k}\n(khoảng cách {'Manhattan' if manhattan else 'Euclidean'}, như nhóm chốt)", fontsize=FS)
    for c in range(4):
        m = (y == c) & (np.arange(len(y)) != q)
        ax[1].scatter(*X[m].T, s=25, alpha=0.5, color=CLS_COL[c])
    for j in nb:
        ax[1].plot(*np.c_[xq, X[j]], color="0.3", lw=1.2, zorder=1)
        ax[1].scatter(*X[j], s=110, color=CLS_COL[y[j]], ec="k", lw=1.5, zorder=3)
    ball = (plt.Polygon(xq + r * np.array([[1, 0], [0, 1], [-1, 0], [0, -1]]), closed=True, fill=False, ec="0.3", lw=1.2, ls=":") if manhattan   # "hình tròn" Manhattan
            else plt.Circle(xq, r, fill=False, ec="0.3", lw=1.2, ls=":"))
    ax[1].add_patch(ball)
    ax[1].scatter(*xq, marker="*", s=380, color="k", zorder=4)
    ax[1].set_xlim(lo[0], hi[0]); ax[1].set_ylim(lo[1], hi[1]); ax[1].set_aspect("equal")
    vt = [f"{votes[c]} {SHORT[c]}" for c in np.argsort(-votes, kind="stable") if votes[c]]
    box = ("k = 1: lấy nhãn\ncủa ảnh gần nhất" if k == 1 else "Bỏ phiếu:\n" + "\n".join(vt)) + f"\n→ đoán {SHORT[int(votes.argmax())]}"
    ax[1].text(1.04, 0.5, box, transform=ax[1].transAxes, fontsize=FS, va="center",
               bbox=dict(fc="white", ec="0.5"))
    for a in ax:
        _axes_hs(a)
    fig.suptitle("KNN: ảnh mới mang nhãn của các ảnh train gần nó nhất", fontsize=FS + 3, color=BLUE, weight="bold")
    fig.tight_layout(); _save(fig, "knn")


def idea_lenet():
    W, H = 11.5, 3.4
    fig, ax = _canvas(W, H)
    top = _image(ax, cv2.resize(_sample(), (64, 64), interpolation=cv2.INTER_AREA), 0.0, 0.085, 0.5, W, H)
    ax.text(0.0425, top + 0.04, "Ảnh vào", ha="center", fontsize=FS)
    blocks = [("Tích chập\n(Conv)", "#EAF0FA", BLUE), ("Gộp\n(Pooling)", "#F4F7FB", GRAY), ("Tích chập\n(Conv)", "#EAF0FA", BLUE),
              ("Gộp\n(Pooling)", "#F4F7FB", GRAY), ("Kết nối\nđầy đủ\n(Dense)", "#FFF3E6", ORANGE), ("Softmax\n4 lớp", "#FFF3E6", ORANGE)]
    x, w, gap = 0.125, 0.112, 0.035
    _arrow(ax, (0.09, 0.5), (x - 0.008, 0.5))
    for i, (t, fc, ec) in enumerate(blocks):
        _box(ax, x, 0.26, w, 0.48, t, fc=fc, ec=ec)
        if i < len(blocks) - 1:
            _arrow(ax, (x + w + 0.008, 0.5), (x + w + gap - 0.008, 0.5))
        x += w + gap
    ax.text(0.125 + 2 * (w + gap) - gap / 2, 0.9, "rút đặc trưng: bộ lọc do mạng tự học", ha="center", fontsize=FS, color=BLUE)
    ax.annotate("", (0.125, 0.83), (0.125 + 4 * (w + gap) - gap, 0.83), arrowprops=dict(arrowstyle="<->", color=BLUE, lw=1.5))
    ax.text(0.125 + 5 * (w + gap) - gap / 2, 0.9, "phân lớp", ha="center", fontsize=FS, color=ORANGE)
    ax.text(0.5, 0.06, "Không thiết kế đặc trưng bằng tay: trọng số của bộ lọc được học từ ảnh train", ha="center", fontsize=FS, color=GRAY)
    ax.set_title("LeNet: mạng tích chập nhỏ, tự học đặc trưng", fontsize=FS + 3, color=BLUE, weight="bold")
    _save(fig, "lenet")


def idea_edge():
    gray = cv2.cvtColor(_sample(), cv2.COLOR_RGB2GRAY)
    fig, ax = plt.subplots(1, 5, figsize=(11.5, 2.9), layout="constrained")
    ax[0].imshow(gray, cmap="gray"); ax[0].set_title("Ảnh xám", fontsize=FS)
    for a, op in zip(ax[1:], ("roberts", "prewitt", "sobel", "laplacian")):
        g = gradient_magnitude(gray, op)
        a.imshow(g, cmap="magma", vmax=np.percentile(g, 99)); a.set_title(op.capitalize() + (" (bậc 2)" if op == "laplacian" else ""), fontsize=FS)
    for a in ax:
        a.axis("off")
    # Laplacian là đạo hàm bậc hai, không phải gradient: gọi chung là "đáp ứng"
    fig.suptitle("Đặc trưng cạnh: độ lớn đáp ứng của 4 toán tử (sáng = biên rõ)", fontsize=FS + 3, color=BLUE, weight="bold")
    _save(fig, "edge")


def idea_hog():
    img = _sample()
    w, h = HOG["size"]; cell, bins = HOG["cell"], HOG["bins"]
    x = _resize_batch([img], (w, h), color=False)
    hist = hog_cells(x, cell, bins)[0]                              # (h/cell, w/cell, bins)
    g = x[0, ..., 0]
    gx = np.zeros_like(g); gy = np.zeros_like(g)
    gx[:, 1:-1] = g[:, 2:] - g[:, :-2]; gy[1:-1] = g[2:] - g[:-2]
    fig, ax = plt.subplots(1, 3, figsize=(7.2, 3.3))
    ax[0].imshow(g, cmap="gray"); ax[0].set_title(f"Ảnh xám\n{w}×{h}", fontsize=FS)
    ax[1].imshow(np.hypot(gx, gy), cmap="magma"); ax[1].set_title("Độ lớn\ngradient", fontsize=FS)
    ax[2].imshow(np.zeros_like(g), cmap="gray", vmin=0, vmax=1)
    mx = hist.max()
    for i in range(hist.shape[0]):
        for j in range(hist.shape[1]):
            cy, cx = i * cell + cell / 2, j * cell + cell / 2
            for b in range(bins):
                th = np.deg2rad((b + 0.5) * 180 / bins) + np.pi / 2     # vẽ vuông góc với hướng gradient = hướng của cạnh
                L = 0.5 * cell * hist[i, j, b] / mx
                ax[2].plot([cx - L * np.cos(th), cx + L * np.cos(th)], [cy - L * np.sin(th), cy + L * np.sin(th)], color="white", lw=0.9)
    ax[2].set_title(f"{bins} hướng trong\ntừng ô {cell}×{cell}", fontsize=FS)
    for a in ax:
        a.set_xticks([]); a.set_yticks([])
    for v in range(0, w + 1, cell):
        ax[2].axvline(v - 0.5, color="0.35", lw=0.3)
    for v in range(0, h + 1, cell):
        ax[2].axhline(v - 0.5, color="0.35", lw=0.3)
    fig.suptitle("HOG: hướng của cạnh theo từng ô nhỏ", fontsize=FS + 3, color=BLUE, weight="bold")
    fig.tight_layout(); _save(fig, "hog")


def idea_linear(a: int = 0, b: int = 1):
    from sklearn.linear_model import LogisticRegression
    from sklearn.svm import SVC
    X, y = _moments_train()
    m = np.isin(y, (a, b)); X, y = X[m], (y[m] == b).astype(int)
    lr = LogisticRegression(C=1.0).fit(X, y)
    sv = SVC(kernel="linear", C=1.0).fit(X, y)
    pad = 0.5
    xs = np.linspace(X[:, 0].min() - pad, X[:, 0].max() + pad, 300); ys = np.linspace(X[:, 1].min() - pad, X[:, 1].max() + pad, 300)
    G = np.stack(np.meshgrid(xs, ys), -1).reshape(-1, 2)
    fig, ax = plt.subplots(1, 2, figsize=(11.5, 3.5))
    P = lr.predict_proba(G)[:, 1].reshape(len(ys), len(xs))
    cs = ax[0].contourf(xs, ys, P, levels=np.linspace(0, 1, 11), cmap="RdBu_r", alpha=0.35)
    ax[0].contour(xs, ys, P, levels=[0.5], colors="k", linewidths=2.5)
    cb = fig.colorbar(cs, ax=ax[0], ticks=[0, 0.5, 1]); cb.set_label(f"P({SHORT[b]})", fontsize=FS); cb.ax.tick_params(labelsize=TICK)
    ax[0].set_title("Logistic Regression: biên tuyến tính,\nxác suất qua sigmoid (nhiều lớp: softmax)", fontsize=FS)
    D = sv.decision_function(G).reshape(len(ys), len(xs))
    ax[1].contour(xs, ys, D, levels=[-1, 0, 1], colors="k", linestyles=["--", "-", "--"], linewidths=[1.5, 2.5, 1.5])
    ax[1].set_title("Linear SVM: lề mềm (nét đứt),\ncho phép điểm nằm trong lề", fontsize=FS)
    for axx in ax:
        for c, lab in ((0, a), (1, b)):
            axx.scatter(*X[y == c].T, s=8, alpha=0.6, color=CLS_COL[lab], label=SHORT[lab])
        axx.set_xlim(xs[0], xs[-1]); axx.set_ylim(ys[0], ys[-1])
        _axes_hs(axx)
    ax[1].legend(fontsize=FS, markerscale=2.5, loc="center left", bbox_to_anchor=(1.0, 0.5), handletextpad=0.1)
    fig.suptitle(f"Bộ phân lớp tuyến tính trên 2 đặc trưng thật ({SHORT[a]} và {SHORT[b]}, ảnh train)", fontsize=FS + 3, color=BLUE, weight="bold")
    fig.tight_layout(); _save(fig, "linear")


def idea_transfer():
    W, H = 11.5, 3.4
    fig, ax = _canvas(W, H)
    top = _image(ax, cv2.resize(_sample(), (112, 112), interpolation=cv2.INTER_AREA), 0.0, 0.085, 0.5, W, H)
    ax.text(0.0425, top + 0.04, "Ảnh vào", ha="center", fontsize=FS)
    _box(ax, 0.125, 0.16, 0.39, 0.68, "Thân VGG16: 13 lớp tích chập,\ntrọng số đã học trên ImageNet\n(1.2 triệu ảnh, 1000 lớp)\n\nĐÓNG BĂNG: không đổi",
         fc="#DCE3EE", ec=BLUE)
    _box(ax, 0.60, 0.16, 0.235, 0.68, "Đầu mới\nFlatten → Dense\n→ Dense → Softmax\n\nHỌC trên ảnh chuối", fc="#FFF3E6", ec=ORANGE)
    _box(ax, 0.88, 0.34, 0.11, 0.32, "4 giống\nchuối", fc="#F4F7FB", ec=GRAY)
    _arrow(ax, (0.09, 0.5), (0.117, 0.5)); _arrow(ax, (0.523, 0.5), (0.592, 0.5)); _arrow(ax, (0.843, 0.5), (0.872, 0.5))
    ax.text(0.557, 0.57, "đặc\ntrưng", ha="center", fontsize=FS, color=GRAY)
    ax.set_title("Transfer learning: dùng lại phần rút đặc trưng đã học, chỉ học phần phân lớp", fontsize=FS + 3, color=BLUE, weight="bold")
    _save(fig, "transfer")


def _slab(ax, x, y, n, color, w=0.012, h=0.34, dx=0.014, dy=0.02):
    """n lát mỏng xếp chéo: một bản đồ đặc trưng nhiều kênh."""
    for i in range(n):
        ax.add_patch(Rectangle((x + i * dx, y + i * dy), w, h, fc=color, ec="0.25", lw=0.8))


def idea_mobilenet(cin: int = 64, cout: int = 64, k: int = 3):
    std, dw = k * k * cin * cout, k * k * cin + cin * cout
    fig, ax = plt.subplots(1, 2, figsize=(11.5, 3.4), layout="constrained")
    for a in ax:
        a.axis("off"); a.set_xlim(0, 1); a.set_ylim(0.0, 0.8)
    pal = plt.cm.tab10(np.arange(5))
    # tích chập thường
    _slab(ax[0], 0.04, 0.32, 5, "#DCE3EE")
    _arrow(ax[0], (0.2, 0.5), (0.36, 0.5))
    ax[0].text(0.28, 0.56, f"{cout} bộ lọc\n{k}×{k}×{cin}", ha="center", fontsize=FS)
    _slab(ax[0], 0.39, 0.32, 5, "#FFF3E6")
    ax[0].text(0.45, 0.13, f"Mỗi bộ lọc nhìn mọi kênh cùng lúc\n{k}·{k}·{cin}·{cout} = {std:,} trọng số".replace(",", " "), ha="center", va="center", fontsize=FS)
    ax[0].set_title("Tích chập thường", fontsize=FS + 1, color=BLUE, weight="bold")
    # tách theo chiều sâu
    for x0 in (0.0, 0.31):
        for i in range(5):
            ax[1].add_patch(Rectangle((x0 + i * 0.014, 0.32 + i * 0.02), 0.012, 0.34, fc=pal[i], ec="0.25", lw=0.8, alpha=0.6))
    _arrow(ax[1], (0.095, 0.5), (0.3, 0.5))
    ax[1].text(0.2, 0.54, f"{k}×{k}, mỗi\nkênh một\nbộ lọc", ha="center", fontsize=FS)
    _arrow(ax[1], (0.405, 0.5), (0.61, 0.5))
    ax[1].text(0.51, 0.54, "1×1\ntrộn kênh", ha="center", fontsize=FS)
    _slab(ax[1], 0.62, 0.32, 5, "#FFF3E6")
    ax[1].text(0.36, 0.13, f"{k}·{k}·{cin} + {cin}·{cout} = {dw:,} trọng số\n(ít hơn {std / dw:.1f} lần)".replace(",", " "), ha="center", va="center", fontsize=FS)
    ax[1].text(0.89, 0.45, "Ít phép\ntính: hợp\nmáy chỉ\ncó CPU", ha="center", va="center", fontsize=FS, color=ORANGE)
    ax[1].set_title("Tách theo chiều sâu (MobileNet)", fontsize=FS + 1, color=BLUE, weight="bold")
    fig.suptitle(f"MobileNetV3: tách tích chập thành hai bước nhẹ (ví dụ {cin} kênh vào, {cout} kênh ra)", fontsize=FS + 3, color=BLUE, weight="bold")
    _save(fig, "mobilenet")


def idea_resnet():
    W, H = 11.5, 3.4
    fig, ax = _canvas(W, H)
    y0, cx, r = 0.42, 0.68, 0.02                                   # trục chính, tâm và bán kính (theo trục x) của dấu cộng
    ry = r * W / H                                                 # bán kính theo trục y: tròn trên khung W×H
    ax.text(0.02, y0, "x", fontsize=FS + 8, ha="center", va="center", style="italic")
    # khối bottleneck 3 lớp như ResNet50: 1×1 giảm kênh, 3×3, 1×1 tăng kênh (BN sau mỗi tích chập)
    xs = [0.09, 0.28, 0.47]; bw = 0.155
    for x0, t in zip(xs, ("Tích chập 1×1\n+ BN + ReLU", "Tích chập 3×3\n+ BN + ReLU", "Tích chập 1×1\n+ BN")):
        _box(ax, x0, y0 - 0.15, bw, 0.30, t)
    ax.add_patch(Ellipse((cx, y0), 2 * r, 2 * ry, fc="white", ec="k", lw=1.8))
    ax.text(cx, y0, "+", ha="center", va="center", fontsize=FS + 8)
    _box(ax, 0.82, y0 - 0.12, 0.075, 0.24, "ReLU")
    ax.text(0.975, y0, "ra", fontsize=FS + 2, ha="center", va="center")
    _arrow(ax, (0.035, y0), (xs[0] - 0.006, y0))
    for a, b in zip(xs, xs[1:]):
        _arrow(ax, (a + bw + 0.006, y0), (b - 0.006, y0))
    _arrow(ax, (xs[-1] + bw + 0.006, y0), (cx - r, y0))
    _arrow(ax, (cx + r, y0), (0.82 - 0.006, y0))
    ax.text((cx + r + 0.82) / 2, y0 + 0.07, "F(x) + x", fontsize=FS + 1, ha="center", va="bottom", style="italic")
    _arrow(ax, (0.901, y0), (0.95, y0))
    ax.add_patch(FancyArrowPatch((0.02, y0 + 0.08), (cx, y0 + ry), connectionstyle="arc3,rad=-0.3", arrowstyle="-|>", mutation_scale=18,
                                 color=ORANGE, lw=2.2, shrinkA=0, shrinkB=0))
    ax.text(0.36, 0.92, "đường tắt: cộng thẳng x vào F(x)", ha="center", fontsize=FS, color=ORANGE)
    ax.text(0.5, 0.15, "F(x): khối 3 lớp cần học (bottleneck: 1×1 giảm kênh → 3×3 → 1×1 tăng kênh)", ha="center", fontsize=FS, color=BLUE)
    ax.text(0.5, 0.03, "Nhờ đường tắt, mạng rất sâu (ResNet50: 50 lớp) vẫn huấn luyện được", ha="center", fontsize=FS, color=GRAY)
    ax.set_title("ResNet: khối có đường tắt (residual), đầu ra = ReLU(F(x) + x)", fontsize=FS + 3, color=BLUE, weight="bold")
    _save(fig, "resnet")


IDEAS = [idea_color, idea_knn, idea_lenet, idea_edge, idea_hog, idea_linear, idea_transfer, idea_mobilenet, idea_resnet]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", nargs="+", choices=[f.__name__[5:] for f in IDEAS], help="chỉ vẽ các hình này")
    a = ap.parse_args(argv)
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    for f in IDEAS:
        if not a.only or f.__name__[5:] in a.only:
            f()


if __name__ == "__main__":
    main()

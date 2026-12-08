"""Dựng 4 notebook (chưa chạy, chưa có output) trong notebooks/. Chạy từ gốc repo:
    PYTHONUTF8=1 .venv/Scripts/python notebooks/build_notebooks.py
Notebook chỉ hiển thị kết quả đã lưu trong results/ và chạy lại nhanh vài con số bằng hàm lõi (không ghi vào results/)."""
from pathlib import Path

import nbformat as nbf

OUT = Path(__file__).resolve().parent

SETUP = '''import os, sys, json
from pathlib import Path
os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")
ROOT = Path.cwd()
if not (ROOT / "src").exists():          # notebook nằm trong notebooks/
    ROOT = ROOT.parent
os.chdir(ROOT); sys.path.insert(0, str(ROOT))
from IPython.display import Markdown, Image, display
R = ROOT / "results"

def jload(rel):
    return json.loads((R / rel).read_text(encoding="utf-8"))

def tables(code, *files):
    """Hiện bảng đã lưu: results/<code>/table*.md, hoặc các file nêu tên (đường dẫn tính từ results/)."""
    fs = [R / f for f in files] or sorted((R / code).glob("table*.md"))
    if not fs:
        print(f"(chưa có bảng cho {code})")
    for f in fs:
        display(Markdown(f.read_text(encoding="utf-8")) if f.exists() else Markdown(f"*(thiếu {f.name})*"))

def figs(*patterns):
    """Hiện hình trong results/figures/ theo mẫu tên, ví dụ figs("M1_*")."""
    for p in patterns:
        for f in sorted((R / "figures").glob(p + ".png")):
            display(Image(filename=str(f)))
'''

REPRO_NOTE = ("Các ô \"Tái lập nhanh\" tính lại một con số bằng đúng hàm lõi mà module thí nghiệm dùng, "
              "rồi `assert` khớp với giá trị đã lưu (sai số dưới 1e-6). Không ô nào ghi vào `results/`.")


def md(s):
    return nbf.v4.new_markdown_cell(s)


def code(s):
    return nbf.v4.new_code_cell(s)


def head(title, owner, topics, codes, extra=""):
    return md(f"# {title}\n\n**Người làm:** {owner}  \n**Chủ đề bài giảng:** {topics}  \n"
              f"**Mã thí nghiệm:** {', '.join(codes)}\n\n"
              "Các lần chạy nặng (huấn luyện CNN, lưới lớn) nằm trong các module `.py` và chạy bằng "
              "`python -m src.run ...`. Notebook này dùng lại các hàm lõi và đọc kết quả đã lưu trong `results/`.\n\n"
              + extra)


def section(code_, question, fig_patterns=None, files=()):
    pats = fig_patterns if fig_patterns is not None else [f"{code_}_*"]
    cells = [md(f"## {code_}\n\n{question}")]
    body = f"tables({code_!r}" + "".join(f", {f!r}" for f in files) + ")\n"
    if pats:
        body += "figs(" + ", ".join(repr(p) for p in pats) + ")\n"
    cells.append(code(body))
    return cells


def build(name, header, sections, repros, extra=()):
    cells = [header, code(SETUP)]
    for s in sections:
        cells += section(*s)
    cells += extra
    cells.append(md("## Tái lập nhanh\n\n" + REPRO_NOTE))
    cells += repros
    nb = nbf.v4.new_notebook(cells=cells)
    nb.metadata["kernelspec"] = {"display_name": "Python 3", "language": "python", "name": "python3"}
    nbf.write(nb, OUT / name, version=4)  # newline="\n" bên dưới
    p = OUT / name
    p.write_text(p.read_text(encoding="utf-8"), encoding="utf-8", newline="\n")


# ================================================================ phần 1
S1_ = [
    ("M1", "Xáo trộn lưới 4×4 có làm hỏng đặc trưng màu không (màu toàn ảnh không đổi, bố cục đổi)?"),
    ("M2", "Đổi độ sáng (kênh V) ảnh hưởng đặc trưng màu đến đâu?"),
    ("M3", "Số bin của histogram ảnh hưởng thế nào?"),
    ("M4", "Đặc trưng màu nào tốt nhất, so về macro-F1, số chiều và thời gian?"),
    ("M5", "CCV (vector liên kết màu) có hơn histogram thường không?"),
    ("M6", "Bỏ màu (ảnh xám) mất bao nhiêu điểm?"),
    ("C1", "Toán tử cạnh nào bền với nhiễu?"),
    ("L1-mau", "Lưới đầy đủ trên họ màu: bảng đặc trưng đơn × bộ phân lớp (bảng gộp đầy đủ ở `chung.ipynb`).", [],
     ["L1/table_single.md"]),
    ("L1-canh", "Lưới đầy đủ trên họ cạnh: 4 dòng \"cạnh\" của bảng đặc trưng đơn ở mục L1-mau (bảng gộp đầy đủ ở "
     "`chung.ipynb`).", [], ["L1/table_single.md"]),
    ("L5", "Rút đặc trưng trên vùng nào (cả ảnh, chỉ vùng chuối, cắt theo quả) thì tốt hơn?", []),
    ("L6", "Đổi số bin của histogram thì macro-F1 của KNN và LogReg thay đổi thế nào?", []),
    ("L10", "Tham số màu chủ đạo và CCV có đáng chỉnh không?", []),
    ("P1", "KNN: chọn k = số lớp + 1 hay chọn k bằng cross-validation?"),
    ("P2", "Độ đo khoảng cách và cách chuẩn hóa nào hợp với KNN?"),
    ("P3", "Bình chọn đa số (uniform) hay theo khoảng cách (distance)?"),
    ("P4", "Brute, K-D Tree, Ball Tree: kết quả giống nhau, thời gian khác nhau thế nào?"),
    ("S1", "Các phương pháp phân đoạn tách chuối khỏi nền khác nhau ra sao?"),
    ("S2", "Mô hình màu có dựa vào nền không (đặc trưng thủ công)?"),
]
R1 = [
    md("### KNN P1: macro-F1 5-fold tại k = 5\n\nHàm `src.core.experiment.run` là hàm P1 dùng (không ghi file)."),
    code('''from src.core.experiment import run
saved = jload("P1/metrics.json")
for f in ("moments", "hsv_hist"):
    r = run(f, "knn", cparams={"n_neighbors": 5})
    print(f, round(r["macro_f1"], 6), "đã lưu:", round(saved[f]["5"]["macro_f1"], 6))
    assert abs(r["macro_f1"] - saved[f]["5"]["macro_f1"]) < 1e-6
'''),
    md("### M4: Hist HSV + LogReg"),
    code('''saved = jload("M4/metrics.json")
r = run("hsv_hist", "logreg", fparams={})
print(round(r["macro_f1"], 6), "đã lưu:", round(saved["hsv_hist+logreg"]["macro_f1"], 6))
assert abs(r["macro_f1"] - saved["hsv_hist+logreg"]["macro_f1"]) < 1e-6
'''),
    md("### S1: tỉ lệ diện tích vật của hai phương pháp phân đoạn\n\nChọn mẫu 100 ảnh mỗi lớp với cùng seed như `s1`."),
    code('''import numpy as np
from src.config import SEED
from src.core import segmentation as S
from src.core.data import list_images, load_all_images
saved = jload("S1/metrics.json")
df = list_images(); imgs = load_all_images(256)
rng = np.random.default_rng(SEED)
for c in range(4):                                   # s1 rút 2 ảnh/lớp cho hình trước, giữ nguyên để cùng trạng thái rng
    rng.choice(np.where(df["label_id"].values == c)[0], 2, replace=False)
sample = np.concatenate([rng.choice(np.where(df["label_id"].values == c)[0], 100, replace=False) for c in range(4)])
methods = {"Ngưỡng toàn cục (T=127)": dict(S.METHODS)["Ngưỡng toàn cục (T=127)"],
           "Otsu khoảng cách màu + hậu xử lý (dùng cho S2)": S.banana_mask}
for name, fn in methods.items():
    v = float(np.mean([(fn(np.asarray(imgs[i])) > 0).mean() for i in sample]))
    print(name, round(v, 6), "đã lưu:", round(saved[name]["mean_foreground_fraction"], 6))
    assert abs(v - saved[name]["mean_foreground_fraction"]) < 1e-6
'''),
]
build("phan1_thaiduy.ipynb",
      head("Phần 1: đặc trưng màu, toán tử cạnh, KNN, phân đoạn", "Nguyễn Thái Duy",
           "đặc trưng màu (histogram, moment, CCV), toán tử cạnh, KNN, phân đoạn ảnh",
           [s[0] for s in S1_]),
      [(s[0], s[1], *(s[2:])) for s in S1_], R1)

# ================================================================ phần 2
S2_ = [
    ("C2", "HOG có bền với đổi độ sáng không?"),
    ("C3", "Kích thước ảnh, kích thước ô (cell) và số bin hướng của HOG ảnh hưởng thế nào?"),
    ("C4", "Che 25% ảnh làm tụt bao nhiêu điểm?"),
    ("C5", "Ghép màu + HOG có hơn từng phần riêng không?"),
    ("L1-hinh", "Lưới đầy đủ trên họ HOG và ghép (bảng gộp đầy đủ ở `chung.ipynb`).", [],
     ["L1/table_fusion_best.md"]),
    ("L3", "Chọn cấu hình theo CV hay theo test: có khác nhau không?"),
    ("L4a", "Mở rộng C của LogReg trên 41 bộ đặc trưng có đổi kết quả chọn không?", []),
    ("L4b", "Ghép 3 phần màu + cạnh + HOG, hoặc cạnh + HOG, có hơn không?", []),
    ("L4c", "Tham số HOG × bộ phân lớp.", []),
    ("I1", "Accuracy và macro-F1 khác nhau thế nào khi lớp mất cân bằng?"),
    ("P5", "LogReg: thời gian huấn luyện và dự đoán."),
    ("P6", "Mô hình tuyến tính so với KNN."),
    ("select_traditional", "Cấu hình truyền thống nào được chốt cho 4 mô hình trad_*?", []),
]
R2 = [
    md("### CV macro-F1 của cấu hình đã chốt\n\nDùng đúng các bước của `select.py`: `features_all`, tập `dev_set`, `cv_eval` với `build_clf`."),
    code('''from src.core.cv import cv_eval
from src.core.experiment import dev_set
from src.models.traditional import build_clf, features_all
sel = jload("select_traditional/selected.json")
ids, y = dev_set()

def cv_of(key):
    cfg = sel[key]
    X, dims = features_all(cfg)
    r = cv_eval(X[ids], y, lambda: build_clf(cfg, dims))
    print(key, cfg["name"], round(r["macro_f1"], 6), "đã lưu:", round(cfg["cv_macro_f1"], 6))
    assert abs(r["macro_f1"] - cfg["cv_macro_f1"]) < 1e-6
    return r
'''),
    code('cv_of("trad_hog")'),
    code('cv_of("trad_fusion")'),
    code('cv_of("trad_color"); cv_of("trad_edge")'),
]
build("phan2_quocduy.ipynb",
      head("Phần 2: HOG, hồi quy logistic, ghép đặc trưng, đánh giá và chọn mô hình", "Hoàng Quốc Duy",
           "HOG, Logistic Regression, ghép đặc trưng, mất cân bằng lớp, chọn mô hình",
           [s[0] for s in S2_]),
      [(s[0], s[1], *(s[2:])) for s in S2_], R2)

# ================================================================ phần 3
S3_ = [
    ("N1", "Số tham số của a_lenet: tính tay có khớp Keras không?"),
    ("N2", "Cần bao nhiêu dữ liệu huấn luyện (đường cong học)?"),
    ("N7", "Embedding của VGG16 có tách các lớp không?"),
    ("N8", "CNN và mô hình truyền thống bền thế nào khi ảnh bị biến đổi?"),
    ("L9", "Embedding VGG16 ImageNet + lưới bộ phân lớp của L1.", []),
    ("L11", "Kích thước ảnh vào × learning rate của a_lenet (3 seed).", []),
    ("L12", "Learning rate của a_vgg16 đóng băng (3 seed).", []),
    ("L13", "Bộ tối ưu (Adam, hoặc SGD với momentum 0.9) và kích thước lô của a_lenet; ô chọn là ô có trung bình macro-F1 val 3 seed cao nhất.", []),
    ("L14", "Bộ tối ưu (Adam, hoặc SGD với momentum 0.9) và kích thước lô của a_vgg16.", []),
    ("S2CNN", "Thiên lệch nền của CNN (bảng riêng của CNN; hình của phần 1 xem ở S2).", [], ["S2/table_cnn.md"]),
]
R3 = [
    md("### N1: số tham số của a_lenet, tính tay và Keras"),
    code('''from src.models.cnn import models as M
from src.models.cnn.runs import final_run, meta
size = meta(final_run("a_lenet"))["input_size"]
model = M.a_lenet(size)
s = ((size - 4) // 2 - 4) // 2; n_flat = s * s * 16
hand = (5*5*3+1)*6 + (5*5*6+1)*16 + (n_flat+1)*120 + (120+1)*84 + (84+1)*4
saved = jload("N1/metrics.json")["totals"]["a_lenet"]["total"]
print("đầu vào", size, "tính tay", hand, "keras", model.count_params(), "đã lưu", saved)
assert hand == model.count_params() == saved
'''),
    md("### Macro-F1 val của a_lenet đã chốt, tải từ checkpoint"),
    code('''from sklearn.metrics import f1_score
from src.core.data import load_split
from src.models.cnn.predict import CNNModel
from src.models.cnn.train import images_at
run_name = final_run("a_lenet"); m = meta(run_name)
va = load_split("val")
p = CNNModel(run_name)(images_at(m["input_size"])[va["idx"].values]).argmax(1)
f1 = f1_score(va["label_id"].values, p, average="macro")
print(run_name, round(f1, 6), "đã lưu:", round(m["macro_f1"], 6))
assert abs(f1 - m["macro_f1"]) < 1e-6
'''),
    md("### L13: `pick_cell` chọn lại đúng ô đã lưu"),
    code('''from src.experiments.chung.grid import pick_cell, seeded
from src.experiments.khoa.grid_cnn import l11_grids, opt_grids
from src.params import CNN_SEEDS
cells = opt_grids("L11", l11_grids())["a_lenet"]
stats = {}
for r, a in cells.values():
    rs = [seeded(r, a, sd)[0] for sd in CNN_SEEDS]
    stats[r] = ([meta(x)["macro_f1"] for x in rs], [meta(x)["val_loss"] for x in rs])
pick = pick_cell(stats)
saved = jload("L13/metrics.json")["a_lenet"]
print(len(stats), "ô; chọn:", pick, "| đã lưu:", saved["pick"])
assert pick == saved["pick"]
import numpy as np
assert abs(np.mean(stats[pick][0]) - saved["val_macro_f1_mean"]) < 1e-6
'''),
    md("## Grad-CAM\n\nMô hình a_lenet của demo (`models/`), 3 ảnh test thuộc 3 lớp khác nhau. Vùng đỏ là vùng ảnh có ảnh hưởng lớn tới điểm của lớp dự đoán (theo Grad-CAM)."),
    code('''import io
import numpy as np, matplotlib.pyplot as plt
from app.core import CLASS_NAMES, get_model, overlay, split_data
df, raw = split_data("test")
gm = get_model("a_lenet")
picks = [int(np.where(df["label_id"].values == c)[0][0]) for c in range(3)]
fig, ax = plt.subplots(2, 3, figsize=(9, 6))
for j, i in enumerate(picks):
    cam, probs, c, _ = gm.gradcam(raw[i])
    ax[0, j].imshow(raw[i]); ax[0, j].set_title("thật: " + CLASS_NAMES[df["label_id"].values[i]], fontsize=8)
    ax[1, j].imshow(overlay(raw[i], cam, 0.5)); ax[1, j].set_title(f"đoán: {CLASS_NAMES[c]} ({probs[c]:.2f})", fontsize=8)
for a in ax.ravel():
    a.axis("off")
plt.tight_layout()
buf = io.BytesIO(); fig.savefig(buf, format="png", dpi=100)   # backend Agg: display(fig) chỉ ra chữ, nên ghi PNG rồi hiện
plt.close(fig); display(Image(data=buf.getvalue()))
'''),
]
X3 = [
    md("## Đường cong huấn luyện và ma trận nhầm lẫn của hai run đã chốt\n\nTên run lấy từ `src.params.CNN_FINAL`; hình do `src.models.cnn.train` ghi trong `results/cnn/<run>/`."),
    code('''from src.params import CNN_FINAL
for model, (run, _) in CNN_FINAL.items():
    for name in ("curves", "confusion_matrix"):
        f = R / "cnn" / run / f"{name}.png"
        if f.exists():
            display(Markdown(f"**{run}**: {name}")); display(Image(filename=str(f)))
'''),
]
build("phan3_khoa.ipynb",
      head("Phần 3: CNN", "Nguyễn Anh Khoa",
           "mạng tích chập (LeNet, VGG16 chuyển giao), số tham số, tối ưu, Grad-CAM",
           [s[0] for s in S3_] + ["Grad-CAM"],
           "Mỗi ô lưới CNN chạy 3 seed; ô được chọn là ô có trung bình macro-F1 val cao nhất."),
      [(s[0], s[1], *(s[2:])) for s in S3_], R3, X3)

# ================================================================ chung
SC_ = [
    ("D1", "Tăng cường ảnh trước khi chia tập có gây rò rỉ không?"),
    ("D2", "Dùng Version 1 hay Version 2 của bộ dữ liệu?"),
    ("L1", "Bảng gộp lưới L1 của các họ đặc trưng."),
    ("cnn", "Bảng mọi lần huấn luyện CNN.", [], ["cnn/table_runs.md"]),
    ("final", "Kết quả cuối trên test của 6 mô hình đã chốt.", ["final_*"]),
    ("G", "Nhánh G: pipeline gốc trên test và bộ kiểm tra khó.", ["E_stress_examples"]),
]
RC = [
    md("### Test macro-F1 của trad_fusion\n\n`final_eval.py` huấn luyện lại trên train+val rồi dự đoán test; ô này làm lại đúng như vậy."),
    code('''from src.core.data import dev_and_test
from src.core.metrics import compute_metrics
from src.models.traditional import build_clf, features_all
dev, te = dev_and_test()
idev, ydev, ite, yte = dev["idx"].values, dev["label_id"].values, te["idx"].values, te["label_id"].values
cfg = jload("select_traditional/selected.json")["trad_fusion"]
X, dims = features_all(cfg)
p = build_clf(cfg, dims).fit(X[idev], ydev).predict(X[ite])
f1 = compute_metrics(yte, p)["macro_f1"]
saved = jload("final/trad_fusion/metrics.json")["macro_f1"]
print(round(f1, 6), "đã lưu:", round(saved, 6))
assert abs(f1 - saved) < 1e-6
'''),
    md("### Macro-F1 test của các mô hình đã chốt, tính từ dự đoán đã lưu"),
    code('''import numpy as np
from sklearn.metrics import f1_score
d = np.load(R / "final" / "test_predictions.npz")
for k in ("trad_color", "trad_edge", "trad_hog", "trad_fusion", "a_lenet", "a_vgg16"):
    f1 = f1_score(d["y"], d[k], average="macro")
    saved = jload(f"final/{k}/metrics.json")["macro_f1"]
    print(f"{k:12s} {f1:.6f}  đã lưu: {saved:.6f}")
    assert abs(f1 - saved) < 1e-6
'''),
]
XC = [
    md("## Chia dữ liệu\n\nKết quả của `split_data` trong `results/data/`: số ảnh mỗi lớp theo tập, và ảnh gần trùng (pHash)."),
    code('''import pandas as pd
st = jload("data/data_stats.json")
display(pd.DataFrame(st["counts_per_split"], index=st["class_names"]).assign(tong=st["total_per_class"]))
display(pd.DataFrame(jload("data/near_duplicates.json")["thresholds"]).T)
figs("data_*", "near_duplicates_*")
'''),
    md("## Tính tay (hand_calc)\n\nVí dụ tính tay moment màu và ma trận nhầm lẫn của a_vgg16 từ `results/hand_calc/`."),
    code('tables("hand_calc")'),
    md("## Môi trường\n\nPhiên bản thư viện và phần cứng đã sinh kết quả (`results/environment*.txt`)."),
    code('''for f in sorted(R.glob("environment*.txt")):
    print("=====", f.name); print(f.read_text(encoding="utf-8"))
'''),
]
build("chung.ipynb",
      head("Phần chung", "cả nhóm (3 người)",
           "chia dữ liệu, rò rỉ dữ liệu, chọn mô hình theo CV, đánh giá cuối trên test",
           [s[0] for s in SC_] + ["demo"],
           "Gồm chia dữ liệu, D1, D2, đánh giá cuối (6 mô hình: trad_color, trad_edge, trad_hog, trad_fusion, "
           "a_lenet, a_vgg16), nhánh G, bảng gộp L1 và demo (`app/`, chạy riêng)."),
      [(s[0], s[1], *(s[2:])) for s in SC_], RC, XC)
print("ok")

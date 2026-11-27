"""Hằng số và hàm đọc kết quả dùng chung cho mọi file slide (j, dicts, table, have, f4, ...).

Trường của một slide (ngoài các trường bố cục của beamer_builder/pptx_builder):
  key      khóa ổn định (src/params.py ghi khóa slide dùng tham số; tests/test_slides kiểm khóa tồn tại)
  who      phần của ai: "chung", "quocduy", "thaiduy", "khoa"
  speaker  người nói (mặc định = who; phần chung = CHUNG_SPEAKER); sec: số giây dự kiến
  src      các file trong results/ mà số trên slide lấy từ đó (tests/test_slides đối chiếu từng số 4 chữ số thập phân)
  why      lý giải "vì sao A mà không B": [(câu hỏi, trả lời, khóa slide phụ lục hoặc None)]; chỉ in ra trang ghi chú và kịch bản
  handoff  câu chuyển sang người nói sau (ở slide cuối trước khi đổi người)
  pending  mã thí nghiệm bổ sung (L4-L9) mà slide chờ kết quả; build.py đổi thành dòng chữ (xem pending_lines)
Chuỗi "{PL:khóa}" trong mọi trường chữ được build.py thay bằng số trang phụ lục "PL k" của slide có khóa đó.
"""
from __future__ import annotations

import csv
import json
import math
from collections import Counter

from ...config import CLASS_NAMES, RESULTS_DIR
from ..pptx_builder import md_rows
from ...experiments.chung.grid import CNN_RUNS, COLOR, SHAPE  # noqa: F401  (các file slide nhập qua đây)

F = RESULTS_DIR / "figures"
R = RESULTS_DIR

TITLE = "Nhận diện giống chuối từ ảnh"
COURSE = "CS231.R12: Nhập môn Thị giác máy tính"
MEMBERS = [("Hoàng Quốc Duy", "24520373"), ("Nguyễn Thái Duy", "24520390"), ("Nguyễn Anh Khoa", "24520819")]
REPO = "github.com/Rod-HD/banana-classification"
TEACHER = "TS. Mai Tiến Dũng"
# người trình bày từng phần (kế hoạch v2 mục B.1); tên lấy từ MEMBERS
PRESENTERS = {"quocduy": MEMBERS[0][0], "thaiduy": MEMBERS[1][0], "khoa": MEMBERS[2][0]}
CHUNG_SPEAKER = "quocduy"   # người nói phần chung; muốn chia phần chung cho cả ba (kế hoạch C.5) thì sửa trường speaker của từng slide chung
WORDS_PER_SEC = 3.5      # tốc độ nói dùng để ước lượng thời lượng từ độ dài lời thuyết trình (mỗi tiếng là một từ)
N_VAL = 371              # số ảnh val: đổi chênh lệch accuracy trên val ra số ảnh
SHOW_PENDING = True      # True: slide chính in dòng xám "(đang bổ sung: ...)" khi thí nghiệm L4-L9 chưa có kết quả. Đặt False trước buổi báo cáo.
SHORT = {"Bangla Kola": "Bangla", "Champa Kola": "Champa", "Sabri Kola": "Sabri", "Sagor Kola": "Sagor"}

# Thí nghiệm bổ sung (kế hoạch v2 mục A.3): mã → (nội dung ngắn, file kết quả quyết định "đã chạy")
PENDING = {"L4a": ("C mở rộng của LogReg, Linear SVM", "L4a/table_rule.md"), "L4b": ("ghép 3 phần màu + cạnh + HOG", "L4b/table_rule.md"),
           "L4c": ("tham số HOG × bộ phân lớp", "L4c/table_rule.md"), "L5": ("tách nền, cắt vùng quả × lưới bộ phân lớp", "L5/table_rule.md"),
           "L6": ("số bin histogram × bộ phân lớp", "L6/table_rule.md"), "L7": ("lr × ảnh vào × tăng cường, 3 seed", "L7/table_a_lenet.md"),
           "L8a": ("VGG16 có tăng cường", "L8a/table_a_vgg16.md"), "L8b": ("VGG16 fine-tune block5", "L8b/table_a_vgg16.md"),
           "L8c": ("hướng B: lr của giai đoạn đóng băng", "L8c/table_b_mobilenetv3.md"), "L8d": ("3 seed cho VGG16, MobileNetV3, ResNet50", "L8d/table_a_vgg16.md"),
           "L9": ("embedding ImageNet × lưới bộ phân lớp", "L9/table_rule.md")}


def j(path):
    return json.loads((R / path).read_text(encoding="utf-8"))


def crop(name: str, *boxes, src=None) -> "Path":
    """Bản cắt của results/figures/<name>.png (hoặc của file src) để hình to hơn trên slide: các vùng (trái, trên, phải, dưới) theo pixel,
    cùng bề rộng, ghép dọc theo thứ tự. Ghi slides/figures/<name>_cat.png (không ghi gì vào results/)."""
    from PIL import Image
    from ...config import ROOT
    im = Image.open(src or F / f"{name}.png").convert("RGB")
    parts = [im.crop(b) for b in boxes]
    assert len({p.width for p in parts}) == 1, "các vùng cắt phải cùng bề rộng"
    out = Image.new("RGB", (parts[0].width, sum(p.height for p in parts)), "white")
    y = 0
    for p in parts:
        out.paste(p, (0, y)); y += p.height
    f = ROOT / "slides" / "figures" / f"{name}_cat.png"
    f.parent.mkdir(exist_ok=True)
    out.save(f)
    return f


def cm_counts(m: str) -> "Path":
    """Nửa trái (ma trận số lượng) của results/final/<m>/confusion_matrix.png: bỏ ma trận chuẩn hóa để số trong ô đủ lớn khi chiếu."""
    return crop(f"cm_{m}", (55, 48, 545, 495), src=R / "final" / m / "confusion_matrix.png")


def have(path) -> bool:
    """File kết quả đã có chưa (đường dẫn tương đối trong results/)."""
    return (R / path).exists()


def f4(x) -> str:
    return f"{x:.4f}"


def num(x) -> str:
    """Tham số (lr, C) như cách ghi trong lệnh huấn luyện: 1e-3 thay cho 0.001; số khác giữ dạng ngắn."""
    e = -math.log10(x) if x > 0 else 0
    return f"1e-{round(e)}" if 0 < x < 0.01 and abs(e - round(e)) < 1e-9 else f"{x:g}"


def pm4(m, s) -> str:
    return f"{m:.4f} ± {s:.4f}"


def dicts(path):
    """Các hàng của một bảng markdown trong results/, mỗi hàng là một dict theo tên cột."""
    rows = md_rows(R / path)
    return [dict(zip(rows[0], r)) for r in rows[1:]]


def table(path, cols, keep=None, rename=None):
    """Bảng markdown trong results/: giữ các cột `cols`, các hàng thỏa `keep`, đổi tên cột theo `rename`."""
    body = [[d[c] for c in cols] for d in dicts(path) if keep is None or keep(d)]
    return [[(rename or {}).get(c, c) for c in cols]] + body


def pending_lines(codes) -> list:
    """Dòng chữ cho các thí nghiệm bổ sung của một slide: đã chạy thì tóm tắt quyết định (table_rule.md) và chỉ tới phụ lục;
    chưa chạy thì "(đang bổ sung: ...)" khi SHOW_PENDING, không thì bỏ."""
    out = []
    for c in codes:
        label, f = PENDING[c]
        if not have(f):
            if SHOW_PENDING:
                out.append(f"(đang bổ sung: {c}, {label})")
            continue
        if f.endswith("table_rule.md"):
            for d in dicts(f):
                out.append(f"{c} ({label}): tốt nhất mới {d['Cấu hình mới tốt nhất']}, CV {d['CV mới']}; {d['Quyết định']} ({{PL:{c}}})")
        else:
            out.append(f"{c} ({label}): đã chạy, bảng ở {{PL:{c}}}")
    return out


def split_rows():
    """Số ảnh từng lớp trong train, val, test (đọc từ data/splits/)."""
    import pandas as pd
    from ...config import SPLIT_DIR
    cnt = {sp: pd.read_csv(SPLIT_DIR / f"{sp}.csv")["label_id"].value_counts() for sp in ("train", "val", "test")}
    rows = [["Lớp", "Train", "Val", "Test", "Tổng"]]
    rows += [[n, *(str(cnt[sp][i]) for sp in cnt), str(sum(cnt[sp][i] for sp in cnt))] for i, n in enumerate(CLASS_NAMES)]
    return rows + [["Tổng", *(str(cnt[sp].sum()) for sp in cnt), str(sum(cnt[sp].sum() for sp in cnt))]]


# ---- kết quả cuối trên test (results/final/)
def fin(m):
    return j(f"final/{m}/metrics.json")


def n_test(m) -> int:
    return sum(map(sum, fin(m)["confusion_matrix"]))


def test_card(m):
    """Bảng "Nội dung | Kết quả" của một mô hình trên test (như slide mẫu)."""
    d, n = fin(m), n_test(m)
    lo, hi = d["macro_f1_ci95"]
    return [["Nội dung", "Kết quả"], ["Số ảnh test", str(n)], ["Dự đoán đúng", str(n - d["n_errors"])], ["Accuracy", f4(d["accuracy"])],
            ["Macro-F1", f"**{f4(d['macro_f1'])}**"], ["KTC 95% của macro-F1", f"[{f4(lo)}; {f4(hi)}]"]]


def test_rows(models, names):
    """Bảng nhiều mô hình trên test: tên, đúng / tổng, accuracy, macro-F1, KTC 95%."""
    out = [["Mô hình", "Đúng / tổng", "Accuracy", "Macro-F1", "KTC 95% (bootstrap)"]]
    for m in models:
        d, n = fin(m), n_test(m)
        out.append([names[m], f"{n - d['n_errors']} / {n}", f4(d["accuracy"]), f4(d["macro_f1"]), "[{}; {}]".format(*map(f4, d["macro_f1_ci95"]))])
    return out


def errors(m) -> list:
    """Các dòng của results/final/errors.csv cho một mô hình (ảnh test bị đoán sai), xếp theo prob_pred giảm dần."""
    with open(R / "final" / "errors.csv", encoding="utf-8") as fh:
        rows = [r for r in csv.DictReader(fh) if r["model"] == m]
    return sorted(rows, key=lambda r: -float(r["prob_pred"]))


def err_pairs(m) -> list:
    """[(lớp thật → lớp đoán, số ảnh)] của một mô hình, nhiều nhất trước."""
    return Counter(f"{SHORT[r['true']]} → {SHORT[r['pred']]}" for r in errors(m)).most_common()


def err_name(r) -> str:
    return r["path"].rsplit("/", 1)[-1].rsplit(".", 1)[0]


# ---- lưới L1: bản ghi của cấu hình đã chốt
def selected(m):
    return j("select_traditional/selected.json")[m]


def l1_record(m):
    """Bản ghi L1 trùng cấu hình đã chốt `m` (results/select_traditional/selected.json); tự kiểm điểm CV trùng."""
    s = selected(m)
    for r in j("L1/metrics.json"):
        c = r["cfg"]
        if all(json.dumps(c.get(k)) == json.dumps(s.get(k)) for k in ("parts", "fusion", "clf", "scale", "cparams")):
            assert abs(r["macro_f1"] - s["cv_macro_f1"]) < 1e-12, (m, r["macro_f1"], s["cv_macro_f1"])
            return r
    raise KeyError(f"không tìm thấy cấu hình đã chốt {m} trong results/L1/metrics.json")


# ---- lưới L2 của CNN: bảng trên slide dựng lại từ results/L2/table_<mô hình>.md
KNN_FACTOR = {"Cách bình chọn KNN": "Cách bình chọn", "Độ đo KNN (z-score)": "Độ đo (cùng z-score)", "Chuẩn hóa cho KNN, đặc trưng histogram": "Chuẩn hóa (histogram)",
              "Chuẩn hóa cho KNN, đặc trưng đơn": "Chuẩn hóa (đặc trưng đơn)", **{f"Số láng giềng k={k} so với k=1": "Số láng giềng" for k in (3, 5, 7, 9)}}
L2_NOTE = {"đã chốt ở bước 4-5": "chốt ban đầu", "cao nhất trên val; đã chốt ở bước 4-5": "cao nhất trên val; chốt ban đầu"}
L2_SHORT = [("Learning rate (giai đoạn 2): ", "lr "), ("Learning rate: ", "lr "), ("Tăng cường: có", "có tăng cường"), ("Tăng cường: không", "không tăng cường"),
            ("Dropout(0.5): có", "có Dropout"), ("Dropout(0.5): không", "không Dropout"), ("Ảnh vào: ", "ảnh ")]


def l2_grid(models):
    """Lưới đầy đủ của một hoặc vài CNN cùng các yếu tố: mỗi yếu tố một cột, hàng cao nhất trên val in đậm."""
    fac = [f.replace("giai đoạn 2", "GĐ 2") for f in CNN_RUNS[models[0]]["factors"]]
    out = [(["Mô hình"] if len(models) > 1 else []) + [*fac, "Macro-F1 val", "Accuracy train", "Loss val", "Macro-F1 test", "Ghi chú"]]
    for m in models:
        for d in dicts(f"L2/table_{m}.md"):
            row = ([m] if len(models) > 1 else []) + [p.split(": ", 1)[1] for p in d["Cấu hình"].split(", ")]
            row += [d["Macro-F1 val"], d["Accuracy train"], d["Loss val"], d["Macro-F1 test"], L2_NOTE.get(d["Ghi chú"], d["Ghi chú"])]
            out.append([f"**{c}**" if c and "cao nhất" in d["Ghi chú"] else c for c in row])
    return out


def l2_mixed(models):
    """Lưới L2 của vài CNN khác yếu tố (a_lenet, a_dropout): cấu hình gộp thành một cột; bỏ cột accuracy train, loss val
    cho chữ đủ lớn (bảng đủ cột ở phụ lục "L2: lưới đầy đủ của CNN hướng A")."""
    out = [["Mô hình", "Cấu hình", "Macro-F1 val", "Macro-F1 test", "Ghi chú"]]
    for m in models:
        for d in dicts(f"L2/table_{m}.md"):
            row = [m, l2_short(d["Cấu hình"]), d["Macro-F1 val"], d["Macro-F1 test"], L2_NOTE.get(d["Ghi chú"], d["Ghi chú"])]
            out.append([f"**{c}**" if c and "cao nhất" in d["Ghi chú"] else c for c in row])
    return out


def l2_short(cfg):
    for a, b in L2_SHORT:
        cfg = cfg.replace(a, b)
    return cfg


def l2_best(m):
    """Hàng cao nhất trên val của lưới L2 một mô hình."""
    return next(d for d in dicts(f"L2/table_{m}.md") if "cao nhất" in d["Ghi chú"])


def l2_switch():
    """Mỗi CNN: biến thể chốt ban đầu (đổi từng yếu tố một) và biến thể cao nhất trên val của lưới, kèm điểm val và test của cả hai."""
    out = [["Mô hình", "Chốt ban đầu", "Val", "Test", "Chốt sau lưới (cao nhất trên val)", "Val", "Test", "Chênh trên val"]]
    test = lambda d: d["Macro-F1 test"].replace(" ảnh sai", " sai")
    for m in CNN_RUNS:
        ds = dicts(f"L2/table_{m}.md")
        old = next(d for d in ds if "đã chốt" in d["Ghi chú"]); new = next(d for d in ds if "cao nhất" in d["Ghi chú"])
        dv = float(new["Macro-F1 val"]) - float(old["Macro-F1 val"]); n = round((float(new["Accuracy val"]) - float(old["Accuracy val"])) * N_VAL)
        out.append([m, l2_short(old["Cấu hình"]), old["Macro-F1 val"], test(old), "không đổi" if new is old else l2_short(new["Cấu hình"]),
                    new["Macro-F1 val"], test(new), "0" if new is old else f"{dv:+.4f} ({n} ảnh)"])
    return out


PROBLEM_TEX = r"""
\textbf{Đầu vào (Input):}
\begin{itemize}
\item Tập dữ liệu gồm $N$ mẫu đã gán nhãn: $\mathcal{D}=\{(x_i,y_i)\}_{i=1}^{N}$
\item Tập nhãn (giống chuối): $\mathcal{L}=\{\text{Bangla Kola},\ \text{Champa Kola},\ \text{Sabri Kola},\ \text{Sagor Kola}\}$
\item Mỗi mẫu: $x_i\in\{0,\dots,255\}^{H\times W\times3}$ là ảnh màu chụp một quả chuối; $y_i\in\mathcal{L}$ là giống của quả chuối trong ảnh $x_i$
\end{itemize}
\textbf{Đầu ra (Output):} mô hình phân lớp $f$; với ảnh mới $x$,
\[ f(x)=p=(p_1,p_2,p_3,p_4),\quad p_k\ge 0,\quad \sum_{k=1}^{4}p_k=1,\qquad \hat{y}=\arg\max_k p_k\in\mathcal{L} \]
\begin{columns}[T]
\begin{column}{0.47\textwidth}
\begin{block}{Khi sử dụng: Input}
Một ảnh màu $x$ chụp \textbf{một quả chuối}
\end{block}
\end{column}
\begin{column}{0.47\textwidth}
\begin{block}{Khi sử dụng: Output}
Nhãn $\hat{y}\in\mathcal{L}$ (tên giống) và xác suất $p$ của 4 lớp
\end{block}
\end{column}
\end{columns}
"""

SCOPE_TEX = r"""
\begin{block}{Phạm vi}
\begin{itemize}
\item Bốn giống chuối của bộ dữ liệu BananaImageBD: Bangla Kola, Champa Kola, Sabri Kola, Sagor Kola
\item Bài toán \textbf{phân loại ảnh} (ảnh tĩnh, không phải video): \textbf{một quả chuối} mỗi ảnh; không xác định vị trí quả, không phân loại độ chín
\end{itemize}
\end{block}
\begin{block}{Giả định đầu vào}
\begin{itemize}
\item Ảnh chụp đúng một quả chuối thuộc một trong bốn giống, đặt trên nền trơn như trong bộ dữ liệu
\item Đầu ra chỉ gồm 4 lớp, không có lớp ``khác'': ảnh ngoài phạm vi vẫn bị gán vào một trong bốn giống
\end{itemize}
\end{block}
"""


def cm_example():
    """Hàng Bangla Kola trong ma trận nhầm lẫn của a_vgg16 trên test, đọc theo tỉ lệ hàng (slide phụ lục). Trả về câu thường."""
    row = fin("a_vgg16")["confusion_matrix"][0]; n = sum(row)
    wrong = [(c, CLASS_NAMES[k]) for k, c in enumerate(row) if k and c]
    return f"hàng {CLASS_NAMES[0]} có {n} ảnh: {row[0]}/{n} = {row[0] / n:.4f} đoán đúng (recall của lớp); " + "; ".join(f"{c}/{n} = {c / n:.4f} nhầm thành {name}" for c, name in wrong)

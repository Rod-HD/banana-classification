"""Hằng số và hàm đọc kết quả dùng chung cho mọi file slide (j, dicts, table, have, f4, ...).

Trường của một slide (ngoài các trường bố cục của beamer_builder/pptx_builder):
  key      khóa ổn định (src/params.py ghi khóa slide dùng tham số; tests/test_slides kiểm khóa tồn tại)
  who      phần của ai: "chung", "quocduy", "thaiduy", "khoa"
  speaker  người nói (mặc định = who); slide chung đặt speaker riêng (common.SPEAKER); sec: số giây dự kiến
  src      các file trong results/ mà số trên slide lấy từ đó (tests/test_slides đối chiếu từng số 4 chữ số thập phân)
  why      lý giải "vì sao A mà không B": [(câu hỏi, trả lời, khóa slide phụ lục hoặc None)]; chỉ in ra trang ghi chú và kịch bản
  handoff  câu chuyển sang người nói sau (ở slide cuối trước khi đổi người)
Chuỗi "{PL:khóa}" trong mọi trường chữ được build.py thay bằng số trang phụ lục "PL k" của slide có khóa đó.
"""
from __future__ import annotations

import csv
import json
import math
import re
from collections import Counter

from ...config import CLASS_NAMES, RESULTS_DIR, ROOT
from ..pptx_builder import md_rows
from ...experiments.chung.grid import CNN_RUNS, COLOR, SHAPE  # noqa: F401  (các file slide nhập qua đây)

F = RESULTS_DIR / "figures"
R = RESULTS_DIR

TITLE = "Nhận diện giống chuối từ ảnh"
COURSE = "CS231.R12: Nhập môn Thị giác máy tính"
MEMBERS = [("Hoàng Quốc Duy", "24520373"), ("Nguyễn Thái Duy", "24520390"), ("Nguyễn Anh Khoa", "24520819")]
REPO = "github.com/Rod-HD/banana-classification"
TEACHER = "TS. Mai Tiến Dũng"
# người trình bày từng phần; tên lấy từ MEMBERS
PRESENTERS = {"quocduy": MEMBERS[0][0], "thaiduy": MEMBERS[1][0], "khoa": MEMBERS[2][0]}
WORDS_PER_SEC = 3.5      # tốc độ nói dùng để ước lượng thời lượng từ độ dài lời thuyết trình (mỗi tiếng là một từ)
N_VAL = 371              # số ảnh val: đổi chênh lệch accuracy trên val ra số ảnh
SHORT = {"Bangla Kola": "Bangla", "Champa Kola": "Champa", "Sabri Kola": "Sabri", "Sagor Kola": "Sagor"}


def j(path):
    return json.loads((R / path).read_text(encoding="utf-8"))


N_MODELS = len(j("final/summary.json")["models"])   # số mô hình cuối (cột "Số mô hình sai / N" của results/final/table_hard_images.md)


def ref(*words, need=True):
    """"[k]" của tài liệu đầu tiên chứa một trong `words` ở mục 7.1 của report/report_template.md (nhóm B có thể đánh số lại)."""
    txt = (ROOT / "report" / "report_template.md").read_text(encoding="utf-8")
    sec = txt.split("### 7.1", 1)[1].split("\n### ", 1)[0]
    items = re.findall(r"^(\d+)\. (.*)$", sec, re.M)
    for w in words:
        k = next((n for n, t in items if w in t), None)
        if k:
            return f"[{k}]"
    if need:
        raise KeyError(f"không thấy tài liệu {words} ở mục 7.1 của report/report_template.md")
    return None


def crop(name: str, *boxes, src=None) -> "Path":
    """Bản cắt của results/figures/<name>.png (hoặc của file src) để hình to hơn trên slide: các vùng (trái, trên, phải, dưới) theo pixel,
    cùng bề rộng, ghép dọc theo thứ tự. Ghi slides/figures/<name>_cat.png (không ghi gì vào results/)."""
    from PIL import Image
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


def rule_row(code):
    """Hàng quyết định chính của một thí nghiệm bổ sung truyền thống (table_rule.md): cấu hình ghép nếu có, CV mới cao nhất."""
    ds = dicts(f"{code}/table_rule.md")
    return max([d for d in ds if d["Mô hình"] == "trad_fusion"] or ds, key=lambda d: float(d["CV mới"].split()[0]))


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


def test_lead(m) -> str:
    """Dòng kết quả test của một mô hình, in đậm đầu slide "đánh giá trên test và phân tích lỗi"."""
    d, n = fin(m), n_test(m)
    lo, hi = d["macro_f1_ci95"]
    return f"**Test** ({n} ảnh): đúng {n - d['n_errors']} / {n}, **macro-F1 {f4(d['macro_f1'])}**, KTC 95% [{f4(lo)}; {f4(hi)}]"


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

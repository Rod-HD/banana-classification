"""Gom kết quả của mọi thí nghiệm thành results/summary.csv và results/summary.md.

    python -m src.experiments.chung.summarize
"""
from __future__ import annotations

import argparse
import json

import pandas as pd

from ...config import RESULTS_DIR

ORDER = ["D1", "D2", "M1", "M2", "M3", "M4", "M5", "M6", "C1", "C2", "C3", "C4", "C5", "P1", "P2", "P3", "P4", "P5", "P6",
         "select_traditional", "cnn", "N1", "N2", "N7", "N8", "I1", "S1", "S2", "final", "G"]
TITLE = {"D1": "Rò rỉ do tăng cường trước khi chia", "D2": "Version 1 hay Version 2 của bộ dữ liệu", "M1": "Xáo trộn lưới 4×4", "M2": "Đổi độ sáng (kênh V)",
         "M3": "Số bin histogram", "M4": "So sánh đặc trưng màu", "M5": "CCV", "M6": "Ảnh xám",
         "C1": "Toán tử cạnh và nhiễu", "C2": "HOG và độ sáng", "C3": "Tham số HOG", "C4": "Che 25%",
         "C5": "Ghép màu + HOG",
         "P1": "KNN theo k", "P2": "Độ đo và chuẩn hóa", "P3": "Bình chọn uniform/distance",
         "P4": "Brute, K-D Tree, Ball Tree",
         "P5": "Thời gian huấn luyện/dự đoán", "P6": "Tuyến tính so với KNN", "N1": "Số tham số", "N2": "Lượng dữ liệu",
         "N7": "Embedding", "N8": "Độ bền của CNN", "I1": "Accuracy và macro-F1", "S1": "Phương pháp phân đoạn",
         "S2": "Thiên lệch nền"}


def tables_of(exp):
    d = RESULTS_DIR / exp
    return sorted(p.name for p in d.glob("table*.md")) if d.exists() else []


def main():
    argparse.ArgumentParser(description=__doc__).parse_args()
    rows = []
    for exp in ORDER:
        f = RESULTS_DIR / exp / "summary_rows.json"
        if f.exists():
            rows += json.loads(f.read_text())
    df = pd.DataFrame(rows)
    cols = ["experiment", "group", "config", "condition", "eval_set", "macro_f1", "macro_f1_std", "accuracy",
            "n_features", "extract_ms_per_image", "fit_time_s", "predict_ms_per_image", "macro_f1_ci95_low",
            "macro_f1_ci95_high"]
    df = df.reindex(columns=[c for c in cols if c in df.columns])
    df.to_csv(RESULTS_DIR / "summary.csv", index=False)

    md = ["# Tổng hợp kết quả", "",
          "File này do `python -m src.experiments.chung.summarize` sinh ra từ các file trong `results/`. "
          "Bảng đầy đủ mọi cấu hình: [`summary.csv`](summary.csv) "
          f"({len(df)} dòng). Số trong bảng dùng dấu chấm thập phân.", ""]
    fin = RESULTS_DIR / "final" / "table.md"
    if fin.exists():
        md += ["## 1. Kết quả chính: đánh giá cuối trên tập test", "",
               "\n".join(l for l in fin.read_text().splitlines() if l.startswith("|")), "",
               "Chi tiết từng mô hình (classification report, confusion matrix): `results/final/<tên>/`. "
               "So sánh từng cặp: [`final/table_pairs.md`](final/table_pairs.md). "
               "Ảnh sai: [`final/errors.csv`](final/errors.csv).", ""]
    sel = RESULTS_DIR / "select_traditional" / "table_selected.md"
    if sel.exists():
        md += ["## 2. Cấu hình truyền thống đã chốt (5-fold CV trên train+val)", "",
               "\n".join(l for l in sel.read_text().splitlines() if l.startswith("|")), ""]
    runs = RESULTS_DIR / "cnn" / "table_runs.md"
    if runs.exists():
        md += ["## 3. Các lần huấn luyện CNN (chấm trên val)", "",
               "\n".join(l for l in runs.read_text().splitlines() if l.startswith("|")), ""]
    md += [f"## 4. Danh mục {len(TITLE)} thí nghiệm kiểm chứng", "", "| Mã | Nội dung | Bảng số liệu | Hình |",
           "|---|---|---|---|"]
    figs = sorted(p.name for p in (RESULTS_DIR / "figures").glob("*.png"))
    for exp in ORDER:
        if exp in TITLE:
            t = ", ".join(f"[`{exp}/{n}`]({exp}/{n})" for n in tables_of(exp)) or "chưa có"
            g = ", ".join(f"[`{n}`](figures/{n})" for n in figs if n.startswith(exp + "_")) or "chưa có"
            md.append(f"| {exp} | {TITLE[exp]} | {t} | {g} |")
    g = RESULTS_DIR / "G" / "table.md"
    if g.exists():
        md += ["", "## 5. Nhánh G: mô hình đã chốt trên test và bộ kiểm tra khó", "",
               "\n".join(l for l in g.read_text().splitlines() if l.startswith("|")), ""]
    md += ["", "## 6. Số dòng trong summary.csv theo thí nghiệm", "",
           "| Thí nghiệm | Số cấu hình | Macro-F1 cao nhất (ảnh gốc) | Cấu hình đạt cao nhất |", "|---|---|---|---|"]
    for exp, g in df.groupby("experiment", sort=False):
        c = g[g["condition"] == "clean"]
        if len(c):
            b = c.loc[c["macro_f1"].idxmax()]
            md.append(f"| {exp} | {len(g)} | {b['macro_f1']:.4f} | {b['config']} ({b['eval_set']}) |")
    (RESULTS_DIR / "summary.md").write_text("\n".join(md) + "\n")
    print(f"summary.csv: {len(df)} dòng; summary.md đã ghi")


if __name__ == "__main__":
    main()

"""Dựng báo cáo từ file mẫu: thay mỗi chỗ {{T:đường_dẫn_bảng.md}} bằng bảng tương ứng trong results/
(giữ dấu chấm thập phân), {{T?:...}} như vậy nhưng thiếu file thì in "(chưa chạy)", {{V:file.json:khóa}} bằng một số
trong JSON (4 chữ số thập phân), {{N:file.csv}} bằng số dòng dữ liệu của CSV (không tính dòng tiêu đề); ghi report/report.md, chuyển sang report/report.docx.
Không xuất PDF ở đây: report/report.pdf dựng bằng `python -m src.reporting.build_latex` (template LaTeX của UIT).
Đồng thời cập nhật các bảng trong README.md (giữa <!-- T:... --> và <!-- /T -->).

    python -m src.reporting.build_report
"""
from __future__ import annotations

import argparse
import json
import re

from ..config import ROOT
from .md2docx import convert


PENDING = "*(chưa chạy)*"     # {{T?:...}} khi file kết quả chưa có (thí nghiệm bổ sung L4-L9, mục 5.16)
CHO_XAC_NHAN = "[NHÓM ĐIỀN / XÁC NHẬN TRƯỚC KHI NỘP]"   # dòng nhắc in ra PDF/docx ở mọi chỗ <!-- NHOM-XAC-NHAN --> (tests/test_report liệt kê)


def table(path: str) -> str:
    """Mọi dòng bảng của file; `đường_dẫn#k`: chỉ bảng thứ k (file có nhiều bảng, ví dụ results/OWNERS.md)."""
    path, _, k = path.partition("#")
    lines = (ROOT / path).read_text(encoding="utf-8").strip().splitlines()
    if not k:
        return "\n".join(l for l in lines if l.startswith("|"))
    blocks = re.findall(r"(?:^\|.*\n?)+", "\n".join(lines), flags=re.M)
    return blocks[int(k) - 1].strip()


def value(spec: str) -> str:
    """{{V:file.json:khóa.khóa}}: một số trong JSON, 4 chữ số thập phân (chỉ số danh sách viết bằng số, ví dụ macro_f1_ci95.0)."""
    path, key = spec.rsplit(":", 1)
    v = json.loads((ROOT / path).read_text(encoding="utf-8"))
    for k in key.split("."):
        v = v[int(k)] if isinstance(v, list) else v[k]
    return f"{v:.4f}" if isinstance(v, float) else str(v)


def render(template: str) -> str:
    """{{T:bảng.md}} (thiếu file là lỗi), {{T?:bảng.md}} (thiếu file thì in PENDING), {{V:file.json:khóa}}, {{N:file.csv}}."""
    md = re.sub(r"\{\{T:([^}]+)\}\}", lambda m: table(m.group(1)), template)
    md = re.sub(r"\{\{T\?:([^}]+)\}\}", lambda m: table(m.group(1)) if (ROOT / m.group(1).partition("#")[0]).exists() else PENDING, md)
    md = re.sub(r"\{\{N:([^}]+)\}\}", lambda m: str(len((ROOT / m.group(1)).read_text(encoding="utf-8").strip().splitlines()) - 1), md)
    return re.sub(r"\{\{V:([^}]+)\}\}", lambda m: value(m.group(1)), md)


def refresh_readme(path="README.md"):
    """Cập nhật các bảng trong README nằm giữa cặp chú thích <!-- T:đường_dẫn --> ... <!-- /T --> bằng bảng mới nhất trong results/."""
    f = ROOT / path
    txt = f.read_text(encoding="utf-8")
    new = re.sub(r"(<!-- T:([^ ]+) -->\n).*?(<!-- /T -->)",
                 lambda m: m.group(1) + (table(m.group(2)) if (ROOT / m.group(2).partition("#")[0]).exists() else "(chưa có kết quả)") + "\n" + m.group(3), txt, flags=re.S)
    if new != txt:
        f.write_text(new, encoding="utf-8")
    return new != txt


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--template", default="report/report_template.md")
    ap.add_argument("--out", default="report/report.md")
    a = ap.parse_args()
    tpl = (ROOT / a.template).read_text(encoding="utf-8")
    tpl = re.sub(r"^<!--.*?-->\s*", "", tpl, flags=re.S)
    md = render(tpl)
    (ROOT / a.out).write_text(md, encoding="utf-8")
    convert(ROOT / a.out, (ROOT / a.out).with_suffix(".docx"))
    print("đã ghi", a.out, "và", str((ROOT / a.out).with_suffix(".docx").relative_to(ROOT)))
    print("report.pdf: dựng bằng python -m src.reporting.build_latex")
    if refresh_readme():
        print("đã cập nhật bảng trong README.md")


if __name__ == "__main__":
    main()

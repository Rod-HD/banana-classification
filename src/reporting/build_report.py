"""Dựng báo cáo từ file mẫu: thay mỗi chỗ {{T:đường_dẫn_bảng.md}} bằng bảng tương ứng trong results/
(giữ dấu chấm thập phân) kèm dòng tên bảng "Bảng: <tiêu đề ### trong file> (nguồn: `đường_dẫn`)" (`{{T:bảng.md|tên}}`: tự đặt tên),
{{T?:...}} như vậy nhưng thiếu file thì in "(chưa chạy)", {{V:file.json:khóa}} bằng một số trong JSON (4 chữ số thập phân;
`{{V:...!.1f}}`: định dạng khác), {{N:file.csv}} bằng số dòng dữ liệu của CSV (không tính dòng tiêu đề), {{C:bảng.md|regex}} bằng số dòng
của bảng có ô đầu khớp regex, {{IF?:file1,file2|chữ}} bằng "chữ" khi còn thiếu ít nhất một file (ghi chú tự mất khi đã có kết quả);
ghi report/report.md, chuyển sang report/report.docx. Dòng "Bảng: ..." ngay sau bảng là tên bảng (đánh số trong PDF và docx).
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
    spec, _, fmt = spec.partition("!")       # {{V:...!.1f}}: định dạng khác (khóa có thể chứa "|")
    path, key = spec.rsplit(":", 1)
    v = json.loads((ROOT / path).read_text(encoding="utf-8"))
    for k in key.split("."):
        v = v[int(k)] if isinstance(v, list) else v[k]
    return format(v, fmt or ".4f") if isinstance(v, float) else str(v)


def captioned(spec: str) -> str:
    """{{T:bảng.md}}: bảng và dòng tên bảng. Tên mặc định là dòng tiêu đề (#...) gần nhất phía trên bảng trong file nguồn."""
    path, _, name = spec.partition("|")
    if not name:
        f, _, k = path.partition("#")
        txt = (ROOT / f).read_text(encoding="utf-8")
        start = [m.start() for m in re.finditer(r"(?:^\|.*\n?)+", txt, flags=re.M)][int(k) - 1 if k else 0]
        heads = re.findall(r"^#+\s+(.*)$", txt[:start], flags=re.M)
        name = heads[-1].strip() if heads else ""
    return f"{table(path)}\n\nBảng: {name + ' ' if name else ''}(nguồn: `{path.partition('#')[0]}`)"


def render(template: str) -> str:
    """{{T:bảng.md}} (thiếu file là lỗi), {{T?:bảng.md}} (thiếu file thì in PENDING), {{V:file.json:khóa}}, {{N:file.csv}},
    {{C:bảng.md|regex}}, {{IF?:file1,file2|chữ}}."""
    have = lambda p: (ROOT / p.partition("#")[0].partition("|")[0]).exists()
    md = re.sub(r"\{\{IF\?:([^|}]+)\|([^}]*)\}\}", lambda m: "" if all(have(p.strip()) for p in m.group(1).split(",")) else m.group(2), template)
    md = re.sub(r"\{\{C:([^|}]+)\|([^}]+)\}\}", lambda m: str(sum(bool(re.fullmatch(m.group(2), r.split("|")[1].strip()))
                                                               for r in table(m.group(1)).splitlines()[2:])), md)
    md = re.sub(r"\{\{T:([^}]+)\}\}", lambda m: captioned(m.group(1)), md)
    md = re.sub(r"\{\{T\?:([^}]+)\}\}", lambda m: captioned(m.group(1)) if have(m.group(1)) else PENDING, md)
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

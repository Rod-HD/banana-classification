"""Kiểm tra báo cáo (assert thuần, không chạy thí nghiệm): python -m tests.test_report

Từ G10 report.md không còn so với golden từng byte được (nội dung đổi có chủ ý), nên kiểm bằng các luật sau:
1. report/report.md đúng là bản dựng từ report/report_template.md hiện tại, và không còn chỗ {{...}} nào sót.
2. Mọi số có 4 chữ số thập phân gõ trong bài (không tính bảng chép tự động từ {{T:...}} và số lấy từ JSON bằng {{V:...}})
   có trong file kết quả mà CHÍNH MỤC ĐÓ dẫn tới (đường dẫn results/... trong mục), hoặc là hiệu của hai số cùng dòng.
3. Mọi [n] trích trong bài có trong danh mục 7.1, mọi mục của 7.1 được trích ít nhất một lần, 7.1 đánh số liền 1..N.
4. Không còn tên module, đường dẫn code cũ (trước đợt tổ chức lại v2).
5. {{T?:...}} chỉ dùng ở mục 5.16; mỗi file chưa có in đúng một "(chưa chạy)" tại chỗ của nó, file đã có thì in bảng.
6. Ô "Mức độ hoàn thành" ở mục 1 không trống. Còn dòng nhắc CHO_XAC_NHAN thì chỉ cảnh báo, in mục và số dòng trong template, không báo lỗi;
   nhóm điền xong thì dấu <!-- NHOM-XAC-NHAN --> giữ hay xóa đều được.
7. Cú pháp phụ của build_report: mỗi {{T:...}} có dòng "Bảng: tên" (PDF, docx đánh số), {{IF?:...}} tự mất khi đủ file, {{C:...}} đếm đúng 31 mã.
"""
import json
import re

from src.config import ROOT
from src.reporting.build_report import CHO_XAC_NHAN, PENDING, render, table

TPL = (ROOT / "report" / "report_template.md").read_text(encoding="utf-8")
BODY_TPL = re.sub(r"^<!--.*?-->\s*", "", TPL, flags=re.S)        # như build_report.main
MD = render(BODY_TPL)
NUM4 = re.compile(r"(?<![\d.])[-+]?\d+\.\d{4}(?![\d.])")
EXTERNAL = {"0.9965"}          # số công bố trong bài báo [18] (F1 của ViT + SVM), không phải kết quả của nhóm

# 1
assert (ROOT / "report" / "report.md").read_text(encoding="utf-8") == MD, "report/report.md cũ: chạy python -m src.reporting.build_report"
assert "{{" not in MD and "}}" not in MD, "còn chỗ {{...}} chưa thay"


# 2
def nums_of(p) -> set:
    out = set()

    def walk(v):
        if isinstance(v, float):
            out.add(f"{abs(v):.4f}")
        elif isinstance(v, dict):
            [walk(x) for x in v.values()]
        elif isinstance(v, list):
            [walk(x) for x in v]
    if p.suffix == ".json":
        walk(json.loads(p.read_text(encoding="utf-8")))
    else:
        out.update(n.lstrip("+-") for n in NUM4.findall(p.read_text(encoding="utf-8", errors="replace")))
    return out


def pool_of(section: str) -> set:
    pool = set()
    for ref in set(re.findall(r"results/[\w./*-]+", section)):
        ref = ref.rstrip(".")
        paths = [p for p in (ROOT / ref).glob("*") if p.is_file()] if ref.endswith("/") else list(ROOT.glob(ref))
        for p in paths:
            if p.suffix in (".md", ".json", ".csv"):
                pool |= nums_of(p)
    return pool


sections = re.split(r"\n(?=#{2,4} )", BODY_TPL.split("## 7. Tài liệu tham khảo")[0])
bad, n_hand = [], 0
for s in sections:
    pool = pool_of(s)
    for line in s.splitlines():
        typed = re.sub(r"\{\{[^}]*\}\}", "", line)
        on_line = [float(x) for x in NUM4.findall(line)]
        for n in NUM4.findall(typed):
            n_hand += 1
            v = n.lstrip("+-")
            if v in pool or v in EXTERNAL:
                continue
            if any(abs(abs(a - b) - float(v)) <= 1.5e-4 for i, a in enumerate(on_line) for b in on_line[i + 1:]):
                continue
            bad.append(f"{s.splitlines()[0][:50]}: {n}")
assert not bad, f"số 4 chữ số không có trong file kết quả mà mục đó dẫn tới: {bad}"

# 3
refs_part = MD.split("### 7.1 Danh mục tài liệu")[1].split("### 7.2")[0]
listed = [int(x) for x in re.findall(r"^(\d+)\. ", refs_part, flags=re.M)]
assert listed == list(range(1, len(listed) + 1)), f"7.1 không đánh số liền: {listed}"
cite = lambda txt: {int(x) for x in re.findall(r"\[(\d+)\]", txt)}
extra = cite(MD.replace(refs_part, "")) - set(listed)
assert not extra, f"trích mà không có trong 7.1: {sorted(extra)}"
unused = set(listed) - cite(MD.split("## 7. Tài liệu tham khảo")[0])      # phải được trích ở thân bài (mục 1-6), không tính 7.2, 7.3
assert not unused, f"có trong 7.1 mà không được trích ở thân bài: {sorted(unused)}"

# 4
OLD = r"src[./](exp_\w+|make_slides|slides_detail|classical|trad_config|cnn[./]|data|metrics|report_utils|transforms|stress|segmentation|" \
      r"preprocess|augment|pipeline|compare_arms|final_eval|error_analysis|summarize|hand_calc|export_demo|split_data|env_info|" \
      r"beamer_builder|pptx_builder|build_report|build_latex|md2docx|fig_overview)\b"
old = sorted(set(m.group(0) for m in re.finditer(OLD, MD)))
assert not old, f"còn tên module cũ: {old}"

# 5
opt = re.findall(r"\{\{T\?:([^}]+)\}\}", BODY_TPL)
s516 = BODY_TPL.split("### 5.16 ")[1].split("\n## 6.")[0]
assert opt and len(re.findall(r"\{\{T\?:", s516)) == len(opt), "{{T?:...}} chỉ được dùng ở mục 5.16"
missing = [p for p in opt if not (ROOT / p).exists()]
assert MD.count(PENDING) == len(missing), f"{MD.count(PENDING)} chỗ '(chưa chạy)' nhưng {len(missing)} file chưa có"
md516 = MD.split("### 5.16 ")[1].split("\n## 6.")[0]
for p in opt:                                     # mỗi chỗ: dòng chú thích nêu đúng file, ngay sau là bảng hoặc "(chưa chạy)"
    m = re.search(re.escape(f"(`{p}`):") + r"\n\n(.+)", md516)
    assert m, f"không thấy chỗ của {p} trong 5.16"
    want = PENDING if p in missing else table(p).splitlines()[0]
    assert m.group(1) == want, f"{p}: in '{m.group(1)[:40]}', cần '{want[:40]}'"
assert render("{{T?:results/final/table.md}}") == render("{{T:results/final/table.md}}")      # file đã có thì in bảng như {{T:...}}
# cú pháp phụ: tên bảng sau mỗi {{T:...}}, ghi chú có điều kiện {{IF?:...}}, đếm mã {{C:...}}
assert render("{{T:results/final/table.md}}").split("\n")[-1].startswith("Bảng: Đánh giá cuối trên tập test")
assert render("{{IF?:results/final/table.md|x}}") == "" and render("{{IF?:results/final/table.md,results/khong_co.md|x}}") == "x"
assert render(r"{{C:results/OWNERS.md#1|[DMCPNIS]\d}}") == "31", "D 2, M 6, C 5, P 6, N 8, I 2, S 2 = 31 thí nghiệm kiểm chứng"
n_cap = MD.count("\nBảng: ")
assert n_cap >= len(re.findall(r"\{\{T:", BODY_TPL)), "mỗi bảng chép từ {{T:...}} phải có dòng tên bảng"

# 6
s1 = MD.split("## 1. ")[1].split("\n## 2.")[0]        # bản đã dựng: ô có {{IF?:...}} chứa dấu |
done = [r.split("|")[5].strip() for r in s1.splitlines() if re.match(r"\| \d \|", r)]
assert len(done) == 3 and all(done), f"ô Mức độ hoàn thành ở mục 1 bị trống: {done}"
waiting, sec = [], ""                                                   # (mục, các dòng trong template) còn dòng nhắc: chỉ cảnh báo
for no, line in enumerate(TPL.splitlines(), 1):
    if re.match(r"#{2,4} ", line):
        sec = line.lstrip("# ")[:40]
    if CHO_XAC_NHAN in line:
        if waiting and waiting[-1][0] == sec:
            waiting[-1][1].append(no)
        else:
            waiting.append((sec, [no]))

print(f"test_report: ok ({n_hand} số 4 chữ số gõ trong bài khớp nguồn của mục; {len(listed)} tài liệu, đều được trích; "
      f"{len(opt)} bảng tùy chọn ở 5.16, {len(missing)} chỗ '(chưa chạy)'; {n_cap} bảng có tên; không còn tên module cũ)")
if waiting:
    print(f"CẢNH BÁO (không phải lỗi): còn {sum(len(ls) for _, ls in waiting)} dòng nhắc {CHO_XAC_NHAN} trong report/report_template.md: "
          + "; ".join(f"{s} (dòng {', '.join(map(str, ls))})" for s, ls in waiting))
else:
    print("Chờ nhóm xác nhận: không còn dòng nhắc")

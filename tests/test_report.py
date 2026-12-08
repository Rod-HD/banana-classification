"""Kiểm tra báo cáo (assert thuần, không chạy thí nghiệm): python -m tests.test_report

1. report/report.md đúng là bản dựng từ report/report_template.md hiện tại, và không còn chỗ {{...}} nào sót.
2. Mọi số có 4 chữ số thập phân gõ trong bài (không tính bảng chép tự động từ {{T:...}} và số lấy từ JSON bằng {{V:...}})
   có trong file kết quả mà CHÍNH MỤC ĐÓ dẫn tới (đường dẫn results/... trong mục), hoặc là hiệu của hai số cùng dòng.
3. Mọi [n] trích trong bài có trong danh mục 7.1, mọi mục của 7.1 được trích ở thân bài, 7.1 đánh số liền 1..N.
4. Mọi đường dẫn code và hình nêu trong bài có thật.
5. Cú pháp phụ của build_report: mỗi {{T:...}} có dòng "Bảng: tên", {{IF?:...}} tự mất khi đủ file, {{C:...}} đếm đúng 26 mã.
6. Ô "Mức độ hoàn thành" ở mục 1 không trống. Dòng nhắc CHO_XAC_NHAN chỉ cảnh báo (in mục và số dòng trong template).
7. Không có tên phương pháp ngoài phạm vi đồ án (trừ dòng trích bài báo ViT + SVM có [14] và ViT, và danh mục tài liệu 7.1).
8. Các điểm "phải viết đúng" (SPEC bước 5, mục 3 và 6.1) có mặt; mục khai báo AI có mặt; không viết "chạy trên một máy".
"""
import json
import re

from src.config import ROOT
from src.reporting.build_report import CHO_XAC_NHAN, render, table

TPL = (ROOT / "report" / "report_template.md").read_text(encoding="utf-8")
BODY_TPL = re.sub(r"^<!--.*?-->\s*", "", TPL, flags=re.S)        # như build_report.main
MD = render(BODY_TPL)
NUM4 = re.compile(r"(?<![\d.])[-+]?\d+\.\d{4}(?![\d.])")
EXTERNAL = {"0.9965"}          # F1 của ViT + SVM công bố trong bài báo [14], không phải kết quả của nhóm

# 1
assert (ROOT / "report" / "report.md").read_text(encoding="utf-8") == MD, "report/report.md chưa dựng lại: chạy python -m src.reporting.build_report"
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
code = set(re.findall(r"`((?:src|app|tests|scripts|notebooks|models)/[\w./-]+\.(?:py|ipynb|json|keras|joblib|sh))`", MD))
images = set(re.findall(r"!\[[^\]]*\]\(([^)]+)\)", MD))
missing = sorted(p for p in code if not (ROOT / p).exists()) + sorted(p for p in images if not (ROOT / "report" / p).resolve().exists())
assert not missing, f"đường dẫn code hoặc hình không có thật: {missing}"

# 5
assert render("{{T:results/final/table.md}}").split("\n")[-1].startswith("Bảng: Đánh giá cuối trên tập test")
assert render("{{IF?:results/final/table.md|x}}") == "" and render("{{IF?:results/final/table.md,results/khong_co.md|x}}") == "x"
assert render(r"{{C:results/OWNERS.md#1|[DMCPNIS]\d}}") == "26", "D 2, M 6, C 5, P 6, N 4, I 1, S 2 = 26 thí nghiệm kiểm chứng"
assert table("results/OWNERS.md#1").startswith("|")
assert "{{T?:" not in BODY_TPL, "báo cáo không dùng bảng tùy chọn {{T?:...}}"
n_cap = MD.count("\nBảng: ")
assert n_cap >= len(re.findall(r"\{\{T:", BODY_TPL)), "mỗi bảng chép từ {{T:...}} phải có dòng tên bảng"

# 6
s1 = MD.split("## 1. ")[1].split("\n## 2.")[0]        # bản đã dựng: ô có {{IF?:...}} chứa dấu |
done = [r.split("|")[5].strip() for r in s1.splitlines() if re.match(r"\| \d \|", r)]
assert len(done) == 3 and all(done), f"ô Mức độ hoàn thành ở mục 1 bị trống: {done}"
assert "<!-- NHOM-XAC-NHAN -->" in TPL.split("## 1. ")[1].split("\n## 2.")[0], "mục 1 phải giữ dấu <!-- NHOM-XAC-NHAN -->"
waiting, sec = [], ""                                                   # (mục, các dòng trong template) còn dòng nhắc: chỉ cảnh báo
for no, line in enumerate(TPL.splitlines(), 1):
    if re.match(r"#{2,4} ", line):
        sec = line.lstrip("# ")[:40]
    if CHO_XAC_NHAN in line:
        if waiting and waiting[-1][0] == sec:
            waiting[-1][1].append(no)
        else:
            waiting.append((sec, [no]))

# 7
OUT_OF_SCOPE = re.compile(r"svm|dropout|batchnorm|mobilenet|resnet|fine-?tune|class.weight|oversampl|minority", re.I)
body = MD.replace(refs_part, "")
hits = [l.strip()[:90] for l in body.splitlines()
        if OUT_OF_SCOPE.search(l) and not ("[14]" in l and "ViT" in l)]   # câu trích bài báo ViT + SVM
assert not hits, f"còn tên phương pháp ngoài phạm vi đồ án: {hits}"

# 8
MUST = [
    "chọn theo val không bảo đảm test", "coi như ngang", "giả thuyết", "0.2043", "0.8681", "val (371 ảnh)",
    "run cơ sở", "không phải CCV", "hậu xử lý", "1729", "2100", "sát ngưỡng", "+0.0054", "0.0051",
    "trung bình 3 seed cao nhất", "07/12/2026", "04:35", "thử nghiệm sơ bộ", "được đặt sau khi đã xem kết quả lưới",
    "chỉ thay khi hơn quá 1 ĐLC CV", "WSL2", "Windows CPU", "a_lenet_s128_sgd1e-3_b16", "quá nặng",
    "vùng ảnh ảnh hưởng lớn tới điểm của lớp dự đoán", "không dò", "BOOTSTRAP_N", "suy biến", "seed có test cao nhất",
    "0.9879 ± 0.0038", "out-of-fold", "Hellinger", "Điểm bền", "Mask v2", "chưa giải thích được", "Telea",
    "Khai báo sử dụng công cụ AI", "Claude Code", "Codex",
]
lack = [k for k in MUST if k not in MD]
assert not lack, f"thiếu các điểm phải viết đúng: {lack}"
assert "phân kỳ" not in MD, "SGD không học được: không viết 'phân kỳ'"
assert not re.search(r"mỗi người chạy|trên một máy|chạy một máy", MD), "không viết 'chạy trên một máy' / 'mỗi người chạy một máy'"

print(f"test_report: ok ({n_hand} số 4 chữ số gõ trong bài khớp nguồn của mục; {len(listed)} tài liệu, đều được trích; "
      f"{n_cap} bảng có tên; {len(code)} đường dẫn code, {len(images)} hình có thật; không có phương pháp ngoài phạm vi đồ án; "
      f"{len(MUST)} điểm phải viết đúng có mặt)")
if waiting:
    print(f"CẢNH BÁO (không phải lỗi): còn {sum(len(ls) for _, ls in waiting)} dòng nhắc {CHO_XAC_NHAN} trong report/report_template.md: "
          + "; ".join(f"{s} (dòng {', '.join(map(str, ls))})" for s, ls in waiting))
else:
    print("Chờ nhóm xác nhận: không còn dòng nhắc")

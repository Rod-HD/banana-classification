"""Kiểm tra kịch bản thuyết trình docs/kich-ban-thuyet-trinh.md (việc G9, kế hoạch v2 mục F): python -m tests.test_script

1. File trong docs/ trùng với bản sinh lại từ danh sách slide (đã dựng lại bằng python -m src.reporting.slides.build).
2. Đủ 65 trang chính (N_MAIN_PAGES), đúng thứ tự và tiêu đề của slide; người nói và số giây mỗi trang khớp slide.
3. Tổng giây theo phần khớp script.PLAN_SEC (bảng đầu file và danh sách slide); số giây mỗi trang = số tiếng ÷ 3.5 (trừ demo);
   ba phần riêng lệch dưới 5% cả theo giây lẫn theo số tiếng.
4. Lời nói mỗi trang không quá số giây × 3.5 × 1.15 tiếng, và không ngắn hơn 0.75 lần (trừ trang demo có thao tác).
5. Trang nào có why thì có mục "Nếu thầy hỏi" chứa đủ các câu hỏi; mọi dòng của bảng F.2 nằm dưới đúng trang.
6. Câu chuyển người đúng ở các trang đổi người nói (6 chỗ); trang chờ L4-L9 có câu tạm và câu "khi đã có kết quả".
7. Số 4 chữ số thập phân trong lời nói có trong file nguồn của slide (trường src); lời nói không có số 3 chữ số thập phân.
8. Hỏi đáp: mỗi người ít nhất 8 câu; mọi chỗ `file:dòng` (`đoạn code`) trỏ tới dòng có thật và dòng đó chứa đoạn code được nhắc.
9. Câu "khi đã có kết quả" sinh đúng từ results/<mã>/table_rule.md và metrics.json (thử trên thư mục tạm).
10. Bản rút (plan_rebalance mục 4): đúng 18 trang Fable chốt; câu nói mỗi trang rút không quá số giây × 3.5 × 1.15 tiếng; tổng trong
    khoảng script.CUT_RANGE (1390-1460 s); ba phần riêng lệch dưới 10%; bảng trong kịch bản in đúng số giây và câu nói đó.
"""
from __future__ import annotations

import json
import re
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOC = ROOT / "docs" / "kich-ban-thuyet-trinh.md"
# Bảng F.2 của kế hoạch v2: khóa slide → các cụm phải có trong mục "Nếu thầy hỏi" của trang đó
F2 = {"qd-color-apply": ["(8, 8, 8)", "H-S"], "qd-knn-apply": ["k bằng số lớp"], "qd-color-dev": ["k = 1", "Manhattan", "điểm gần"],
      "qd-lenet-apply": ["ảnh 64", "lr 1e-3"], "qd-lenet-dev": ["bỏ Dropout", "Quy tắc đổi"], "chung-data": ["Version 2", "Augmented"],
      "chung-split": ["theo CV mà không theo"], "td-edge-apply": ["Roberts"], "td-hog-apply": ["64 × 128", "tự cài"],
      "td-linear-apply": ["từng phần", "Linear SVM"], "td-fusion-dev": ["C = 100", "HOG mà không"], "qd-segment": ["Otsu", "pipeline chính"],
      "k-vgg16-dev": ["lr 1e-2"], "k-mobilenet-idea": ["MobileNetV3-Small"], "k-resnet-idea": ["ResNet50"],
      "k-b-apply": ["fine-tune sau", "BatchNorm", "conv5"], "k-b-dev": ["lr nhỏ"], "k-imbalance": ["lệch lớp"],
      "chung-compare": ["macro-F1", "1.0000"]}
# Bản rút do Fable chốt (plan_rebalance mục 4, thay review_G8-G12 mục 4.1): 18 trang
CUT_KEYS = ["chung-toc", "chung-illustration", "chung-methods", "chung-demo", "qd-color-idea", "qd-knn-idea", "qd-segment", "qd-lenet-idea", "qd-color-test",
            "qd-lenet-test", "td-edge-idea", "td-hog-idea", "td-linear-idea", "td-shape-test", "td-fusion-test", "k-resnet-idea", "k-resnet-errors",
            "k-imbalance"]
REF = re.compile(r"`([\w./-]+\.py):(\d+)` \(`(.+?)`\)")
NUM4 = re.compile(r"(?<![\d.])\d+\.\d{4}(?![\d])")
NUM3 = re.compile(r"(?<![\d.])\d+\.\d{3}(?![\d])")


def blocks(md: str) -> dict:
    """{số trang: đoạn markdown của trang đó} trong mục 2."""
    body = md.split("## 2. Lời thuyết trình theo từng trang", 1)[1].split("\n## 3.", 1)[0]
    return {int(m.group(1)): m.group(2) for m in re.finditer(r'<a id="trang-(\d+)"></a>\n(.*?)(?=<a id="trang-|\Z)', body, re.S)}


def check_pending_done():
    """pending_done đọc đúng hai dạng kết quả, trên một thư mục results/ tạm (không đụng results/ thật)."""
    from src.reporting import script
    from src.reporting.slides import helpers
    old = helpers.R
    with tempfile.TemporaryDirectory() as d:
        R = Path(d)
        (R / "L6").mkdir(); (R / "L8a").mkdir()
        (R / "L6" / "table_rule.md").write_text(
            "### L6\n\n| Mô hình | Cấu hình đã chốt | CV đã chốt | Cấu hình mới tốt nhất | CV mới | Chênh (mới - đã chốt) | Quyết định |\n|---|---|---|---|---|---|---|\n"
            "| trad_color | Hist HSV (8,8,8) + LogReg C=0.1 | 0.9913 ± 0.0051 | Hist HSV (16,16,16) + LogReg C=1 | 0.9920 ± 0.0040 | +0.0007 | giữ (chưa đủ cơ sở phân biệt) |\n",
            encoding="utf-8")
        (R / "L8a" / "table_a_vgg16.md").write_text("x", encoding="utf-8")
        (R / "L8a" / "metrics.json").write_text(json.dumps({"a_vgg16": {"n_cells": 2, "n_expected": 2, "best_on_val": "a_vgg16_lr1e-2_oaug"}}), encoding="utf-8")
        helpers.R = R
        try:
            a, b, c = script.pending_done("L6"), script.pending_done("L8a"), script.pending_done("L7")
        finally:
            helpers.R = old
    assert a and "0.9920 ± 0.0040" in a and "giữ cấu hình đã chốt" in a, a
    assert b and "a_vgg16_lr1e-2_oaug" in b and "2/2" in b, b
    assert c is None


def main():
    from src.reporting import script
    from src.reporting.slides.build import N_MAIN_PAGES, all_slides
    from src.reporting.slides.helpers import PENDING, PRESENTERS, WORDS_PER_SEC
    from tests.test_slides import pool
    main_s, extra = all_slides()
    pages = script.pages_of(main_s)
    # 1
    with tempfile.TemporaryDirectory() as d:
        out = Path(d) / "kb.md"
        script.write_script(main_s, out, extra)
        fresh = out.read_text(encoding="utf-8")
    md = DOC.read_text(encoding="utf-8")
    assert md == fresh, "docs/kich-ban-thuyet-trinh.md cũ: chạy lại python -m src.reporting.slides.build"
    # 2
    B = blocks(md)
    assert sorted(B) == list(range(1, N_MAIN_PAGES + 1)) == list(B), sorted(B)[:5]
    by_page = dict(zip(pages, main_s))
    for p, txt in B.items():
        head = txt.split("\n", 1)[0]
        x = by_page.get(p)
        if x is None:                                    # trang tiêu đề phần: slide kế tiếp mở phần đó
            nx = by_page[p + 1]
            assert head == f"### Trang {p}. Tiêu đề phần: {nx['section']}", head
            continue
        assert head == f"### Trang {p}. {x['title']}", (head, x["title"])
        m = re.search(r"\*Người nói: (.+?) \((phần chung|phần riêng)\)\. (\d+) giây; lời nói (\d+) tiếng \(giới hạn (\d+)\)\.\*", txt)
        assert m, p
        assert m.group(1) == PRESENTERS[x["speaker"]] and int(m.group(3)) == x["sec"], (p, m.groups())
        assert x["notes"] in txt, p
    # 3
    plan = script.PLAN_SEC
    sec = {k: sum(x["sec"] for x in main_s if x["who"] == k) for k in plan}
    assert sec == plan, sec
    table = {}
    for r in re.findall(r"^\| (Phần chung|Phần riêng) \| (.+?) \| [\d, ]+ \| \d+ \| (\d+) \|", md, re.M):
        table["chung" if r[0] == "Phần chung" else next(k for k, v in PRESENTERS.items() if v == r[1])] = int(r[2])
    assert table == plan, table
    own_sec = [sec[k] for k in ("quocduy", "thaiduy", "khoa")]
    own_tieng = [sum(script.n_tieng(script.spoken(x)) for x in main_s if x["who"] == k) for k in ("quocduy", "thaiduy", "khoa")]
    for v in (own_sec, own_tieng):
        assert (max(v) - min(v)) / (sum(v) / 3) < 0.05, ("ba phần riêng lệch từ 5% trở lên", own_sec, own_tieng)
    for x in main_s:                                     # câu chờ L4-L9 luôn tính (khi có kết quả, câu "đã có kết quả" nói vào chỗ đó)
        say = " ".join(t for t in (x["notes"], script.pending_now(x["pending"]) if x.get("pending") else "", x.get("handoff", "")) if t)
        assert x["key"] == "chung-demo" or abs(x["sec"] - script.n_tieng(say) / WORDS_PER_SEC) <= 1, (x["key"], x["sec"], script.n_tieng(say))
    # 4
    for p, x in zip(pages, main_s):
        n, lim = script.n_tieng(script.spoken(x)), script.limit(x)
        assert n <= lim == int(x["sec"] * WORDS_PER_SEC * 1.15), (p, x["key"], n, lim)
        assert x["key"] == "chung-demo" or n >= 0.75 * x["sec"] * WORDS_PER_SEC, (p, x["key"], n, "lời nói quá ngắn so với số giây")
    # 5
    for p, x in zip(pages, main_s):
        if x.get("why"):
            ask = B[p].split("**Nếu thầy hỏi**", 1)
            assert len(ask) == 2, (p, x["key"])
            for q, _, _ in x["why"]:
                assert f"*Nếu thầy hỏi: {q}*" in ask[1], (p, q)
    keyed = {x["key"]: p for p, x in zip(pages, main_s)}
    for k, words in F2.items():
        ask = B[keyed[k]].split("**Nếu thầy hỏi**", 1)
        assert len(ask) == 2 and all(w in ask[1] for w in words), (k, [w for w in words if w not in ask[-1]])
    # 6
    change = [a["key"] for a, b in zip(main_s, main_s[1:]) if a["speaker"] != b["speaker"]]
    with_handoff = [x["key"] for x in main_s if x.get("handoff")]
    assert change == with_handoff and len(change) == 6, (change, with_handoff)
    for p, x in zip(pages, main_s):
        assert ("**Chuyển người:**" in B[p]) == bool(x.get("handoff")), p
        if x.get("pending"):
            assert ("Khi chưa có kết quả" in B[p]) == any(script.pending_done(c) is None for c in x["pending"]), p
            assert all(f"Khi đã có kết quả {c}:" in B[p] for c in x["pending"]), p
    # 7
    n_num = 0
    for x in main_s:
        t = script.spoken(x)
        assert not NUM3.findall(t), (x["key"], NUM3.findall(t))
        nums = set(NUM4.findall(t))
        if nums:
            assert x.get("src"), f"{x['key']}: lời nói có số 4 chữ số thập phân nhưng slide không khai báo src"
            miss = sorted(nums - pool(x["src"] + [PENDING[c][1] for c in x.get("pending", []) if script.pending_done(c)]))
            assert not miss, (x["key"], miss)
            n_num += len(nums)
    # 8
    qa = md.split("## 5. Câu hỏi dự trù", 1)[1].split("\n## 6.", 1)[0]
    sections = re.split(r"\n### 5\.\d ", qa)
    count = {}
    for name in PRESENTERS.values():
        sec_txt = next(s for s in sections if s.startswith(name))
        count[name] = len(re.findall(r"^\*\*[QTK]\d+\. ", sec_txt, re.M))
        assert count[name] >= 8, (name, count[name])
    refs = REF.findall(md)
    assert len(refs) >= 60, len(refs)
    for f, line, needle in refs:
        lines = (ROOT / f).read_text(encoding="utf-8").splitlines()
        assert 1 <= int(line) <= len(lines) and needle in lines[int(line) - 1], (f, line, needle)
    scale = md.split("| Thành phần | Thang giá trị | Nơi trong code |", 1)[1].split("\n\n", 1)[0]
    from src import params as P
    assert all(f"| {k} |" in scale for k in P.INPUT_SCALE) and all(REF.search(r) for r in scale.strip().splitlines()[1:]), "bảng thang giá trị"
    # 9
    check_pending_done()
    # 10
    cs = script.cut_summary(main_s)
    assert set(cs["pages"]) == set(CUT_KEYS), sorted(set(cs["pages"]) ^ set(CUT_KEYS))
    tol = 1.15
    for k, (sec_k, t) in cs["pages"].items():
        assert script.n_tieng(t) <= sec_k * WORDS_PER_SEC * tol, (k, sec_k, script.n_tieng(t), t)
        assert sec_k < next(x["sec"] for x in main_s if x["key"] == k), k
    cut_total = sum(cs["sec"].values())
    lo, hi = script.CUT_RANGE
    assert lo <= cut_total <= hi, (cut_total, script.CUT_RANGE)
    own = [cs["sec"][k] for k in ("quocduy", "thaiduy", "khoa")]
    cut_dev = (max(own) - min(own)) / (sum(own) / 3)
    assert cut_dev < 0.10, (own, cut_dev)
    cut_md = md.split("## 4. Nếu thiếu thời gian", 1)[1].split("\n## 5.", 1)[0]
    rows = {r.split(" | ")[1]: r for r in cut_md.splitlines() if r.startswith("| ") and r[2].isdigit()}
    for k, (sec_k, t) in cs["pages"].items():
        r = rows[next(x["title"] for x in main_s if x["key"] == k)]
        assert f"| {sec_k} s | " in r and f"\"{t}\" ({script.n_tieng(t)} tiếng)" in r, (k, r[:80])
    assert f"Tổng {cut_total} s" in cut_md, "dòng tổng của bản rút"
    print(f"ok ({len(B)} trang; giây {sec}, tổng {sum(sec.values())} s; tiếng ba phần riêng {own_tieng}; {n_num} số 4 chữ số trong lời nói khớp nguồn; hỏi đáp {count}; {len(refs)} chỗ file:dòng đúng dòng; "
          f"bản rút {cut_total} s = {cut_total / 60:.1f} phút, ba phần riêng {own}, lệch {100 * cut_dev:.1f}%)")


if __name__ == "__main__":
    main()

"""Kiểm tra bộ slide: python -m tests.test_slides

1. Phần chính đúng N_MAIN_PAGES trang (slide + trang tiêu đề phần); khóa duy nhất; không tiêu đề nào chứa "vì sao".
2. Mỗi phương pháp có slide ý tưởng (hình idea_*.png) và slide "cách nhóm áp dụng"; mỗi mô hình trong 6 mô hình cuối có đúng một slide phân tích lỗi.
3. Mọi khóa slide ghi trong chú thích của src/params.py tồn tại; dòng "Code: ...; tham số: src/params.py (TÊN, ...)" trỏ tới file và hằng có thật.
4. Số trên slide khớp nguồn: mỗi số 4 chữ số thập phân trong chữ hiện trên slide chính có trong các file nguồn của slide (trường src), hoặc là hiệu
   của hai số 4 chữ số in cùng dòng đó; không số nào có đúng 3 chữ số thập phân (chữ trên slide chính và lời nói).
5. Người nói, giây theo phần khớp script.PLAN_SEC; ba phần riêng lệch ≤ 10%, tổng 1500-1680 s; mỗi người 12-14 slide, lệch ≤ 2;
   đổi người nói thì slide trước có câu chuyển (handoff), không đổi thì không có.
6. Trên slide chính, phụ lục, lời nói và why: không tên phương pháp ngoài phạm vi đồ án (trừ câu trích bài báo ViT + SVM ở chung-refs);
   các câu chữ bắt buộc có mặt; các cách viết sai đã biết không còn.
7. Nếu đã có slides/bao-cao-do-an.pdf: N trang chính đánh "k / N", phụ lục "PL k", không số 3 chữ số thập phân ở phần chính.
8. Nếu đã có .tex và .pptx: số hình mỗi trang của pptx bằng số hình của frame tương ứng trong .tex (trang bìa pptx có logo như bản Beamer).
9. Mô hình LeNet của demo là biến thể đã chốt.
10. Nếu đã có slides/bao-cao-do-an-nop.pdf (bản nộp): đúng N_MAIN_PAGES trang, không trang phụ lục, không chỗ trỏ phụ lục (cả trong .tex).
"""
from __future__ import annotations

import json
import re
from itertools import permutations
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
MODELS = ["trad_color", "trad_edge", "trad_hog", "trad_fusion", "a_lenet", "a_vgg16"]
IDEA_APPLY = {"color": "td-color-apply", "edge": "td-edge-apply", "knn": "td-knn-apply", "segment": "td-segment-apply",
              "hog": "qd-hog-apply", "linear": "qd-linear-apply", "fusion": "qd-fusion-apply",
              "lenet": "k-lenet-apply", "transfer": "k-vgg16-apply"}
NUM4 = re.compile(r"(?<![\d.])\d+\.\d{4}(?![\d])")
NUM3 = re.compile(r"(?<![\d.])\d+\.\d{3}(?![\d])")
# phương pháp ngoài phạm vi đồ án
DROPPED_I = re.compile(r"svm|dropout|batchnorm|mobilenet|resnet|fine-?tune", re.I)
DROPPED_OK = {"chung-refs"}                 # chỉ để trích bài báo tham khảo (ViT + SVM)
# cách viết sai đã biết
WRONG = ["test chỉ chấm một lần", "chạy lại các lưới", "Sutskever", "phân kỳ", "mạng nhìn vào", "chữ số thập phân thứ tư", "tô màu nền"]
# câu chữ bắt buộc: khóa slide → cụm phải có trong chữ trên slide hoặc lời nói
MUST = {"k-lenet-opt": ["chọn theo val không bảo đảm test", "momentum 0.9", "giá trị mặc định", "không học được"],
        "k-vgg16-opt": ["coi như ngang", "NaN chỉ ở lô 16", "Giả thuyết"],
        "k-cnn-dev": ["sau khi đã xem kết quả lưới", "lạc quan hơn"],
        "k-capacity": ["run cơ sở"],
        "k-embedding": ["Hist HSV"],
        "k-test": ["seed cao nhất"],
        "k-gradcam-bg": ["dựa nhiều vào nền", "Chưa giải thích được", "inpainting Telea", "vùng ảnh ảnh hưởng lớn tới điểm của lớp dự đoán"],
        "td-background": ["Hist HSV", "hậu xử lý", "inpainting Telea"],
        "td-color-rule": ["sát ngưỡng", "trước khi chạy", "chữ số thập phân thứ ba"],
        "qd-select-apply": ["không dùng để chọn", "L3 và test 3 seed của CNN chỉ để báo cáo"],
        "qd-l3": ["L3 và test 3 seed chỉ để báo cáo", "Spearman"],
        "qd-fusion-errors": ["out-of-fold", "suy biến"],
        "chung-compare": ["học lại trên train + val", "seed cao nhất", "suy biến"],
        "chung-robust": ["Điểm bền", "inpainting Telea"],
        "chung-demo": ["a_vgg16 không đưa vào", "vùng ảnh ảnh hưởng lớn tới điểm của lớp dự đoán"]}


def lines(x) -> list:
    """Các dòng chữ hiện trên slide (không gồm notes, why, handoff: chỉ in ở trang ghi chú); mỗi hàng bảng là một dòng."""
    out = [x.get("title", ""), x.get("lead", ""), x.get("tex", "")] + [b if isinstance(b, str) else b[0] for b in x.get("bullets", [])]
    if isinstance(x.get("table"), list):
        out += [" | ".join(map(str, r)) for r in x["table"]]
    elif x.get("table"):
        out += Path(x["table"]).read_text(encoding="utf-8").splitlines()
    return [str(t) for t in out if t]


def visible(x) -> str:
    return "\n".join(lines(x))


def spoken_all(x) -> str:
    """Lời nói (notes, câu chuyển người) và lý giải (why)."""
    return " ".join([x.get("notes", ""), x.get("handoff", "")] + [f"{q} {a}" for q, a, _ in x.get("why", [])])


def pool(paths) -> set:
    """Mọi giá trị số (dạng 4 chữ số thập phân, bỏ dấu) trong các file nguồn."""
    from src.config import RESULTS_DIR
    out = set()

    def walk(v):
        if isinstance(v, bool):
            return
        if isinstance(v, (int, float)):
            out.add(f"{abs(v):.4f}")
        elif isinstance(v, str):
            out.update(NUM4.findall(v))
        elif isinstance(v, dict):
            for x in v.values():
                walk(x)
        elif isinstance(v, list):
            for x in v:
                walk(x)
    for p in paths:
        f = RESULTS_DIR / p
        if f.suffix == ".json":
            walk(json.loads(f.read_text(encoding="utf-8")))
        elif f.suffix == ".npy":
            out.update(f"{abs(v):.4f}" for v in np.load(f).ravel())
        else:                                            # markdown, csv: số trong chữ, làm tròn 4 chữ số (số 4 chữ số giữ nguyên)
            out.update(f"{float(v):.4f}" for v in re.findall(r"\d+\.\d+(?:e-?\d+)?", f.read_text(encoding="utf-8")))
    return out


def unsourced(text_lines, src) -> list:
    """Số 4 chữ số không có trong nguồn và không phải hiệu của hai số có nguồn in cùng dòng."""
    have = pool(src)
    miss = []
    for t in text_lines:
        nums = NUM4.findall(t)
        ok = [n for n in nums if n in have]
        diffs = {f"{abs(float(a) - float(b)):.4f}" for a, b in permutations(ok, 2)}
        miss += [n for n in nums if n not in have and n not in diffs]
    return sorted(set(miss))


def main():
    from src.reporting.slides.build import N_MAIN_PAGES, all_slides
    from src.reporting.slides.helpers import PRESENTERS
    from src.reporting.script import PLAN_SEC, spoken
    main_s, extra = all_slides()
    keys = [x.get("key") for x in main_s]
    by_key = dict(zip(keys, main_s))
    # 1
    n_pages = len(main_s) + sum(bool(x.get("section")) for x in main_s)
    assert n_pages == N_MAIN_PAGES, (n_pages, N_MAIN_PAGES)
    assert len(set(keys)) == len(keys) and None not in keys, "mỗi slide chính cần một khóa riêng"
    assert not [x["title"] for x in main_s if "vì sao" in x["title"].lower()]
    # 2
    img = lambda x: Path(x["image"]).name if x.get("image") else ""
    for m in MODELS:
        hits = [x["key"] for x in main_s if img(x) == f"errors_{m}.png"]
        assert len(hits) == 1 and "phân tích lỗi" in by_key[hits[0]]["title"], (m, hits)
    assert len([x for x in main_s if img(x).startswith("errors_")]) == len(MODELS)
    for idea, apply in IDEA_APPLY.items():
        assert [x for x in main_s if img(x) == f"idea_{idea}.png" and "ý tưởng" in x["title"]], idea
        assert "cách nhóm áp dụng" in by_key[apply]["title"], apply
    # 3
    from src import params as P
    src = (ROOT / "src" / "params.py").read_text(encoding="utf-8")
    pkeys = {k for c in re.findall(r"#[^\n]*", src) for k in re.findall(r"\b(?:chung-[a-z0-9]+(?:-[a-z0-9]+)*|(?:qd|td|k)-[a-z0-9]+(?:-[a-z0-9]+)+)\b", c)}
    assert pkeys and not pkeys - set(keys), f"khóa slide trong params không có trong slide: {sorted(pkeys - set(keys))}"
    n_code = 0
    for x in main_s:
        for t in lines(x):
            if t.startswith("Code: "):
                files = re.findall(r"\b(?:src|app)/[\w/]+\.py\b", t)
                assert files and all((ROOT / f).exists() for f in files), (x["key"], files)
                for names in re.findall(r"src/params\.py \(([^)]*)\)", t):
                    bad = [n for n in map(str.strip, names.split(",")) if not hasattr(P, n)]
                    assert not bad, (x["key"], bad)
                n_code += 1
    assert all(any(t.startswith("Code: ") for t in lines(by_key[k])) for k in IDEA_APPLY.values()), "slide áp dụng thiếu dòng Code"
    # 4
    n_num = 0
    for x in main_s:
        txt = visible(x)
        assert not NUM3.findall(txt), (x["key"], NUM3.findall(txt))
        assert not NUM3.findall(spoken(x)), (x["key"], "lời nói", NUM3.findall(spoken(x)))
        nums = NUM4.findall(txt)
        if nums:
            assert x.get("src"), f"{x['key']}: có số 4 chữ số thập phân nhưng không khai báo nguồn (src)"
            miss = unsourced(lines(x), x["src"])
            assert not miss, f"{x['key']}: số không có trong nguồn {x['src']}: {miss}"
            n_num += len(nums)
    # 5
    sec, cnt = {}, {}
    for x in main_s:
        assert x["speaker"] in PRESENTERS, x["key"]
        assert x["who"] == "chung" or x["speaker"] == x["who"], x["key"]
        sec[x["who"]] = sec.get(x["who"], 0) + x["sec"]
        cnt[x["who"]] = cnt.get(x["who"], 0) + 1
    assert sec == PLAN_SEC, sec
    own = [sec[k] for k in PRESENTERS]
    dev = (max(own) - min(own)) / (sum(own) / len(own))
    assert dev <= 0.10, ("ba phần riêng lệch quá 10%", sec)
    assert 1500 <= sum(sec.values()) <= 1680, sum(sec.values())
    n_own = [cnt[k] for k in PRESENTERS]
    assert all(12 <= n <= 14 for n in n_own) and max(n_own) - min(n_own) <= 2, cnt
    for a, b in zip(main_s, main_s[1:]):
        assert bool(a.get("handoff")) == (a["speaker"] != b["speaker"]), f"{a['key']} → {b['key']}: handoff phải có đúng khi đổi người nói"
    assert not main_s[-1].get("handoff")
    # 6
    for x in main_s + extra:
        t = visible(x) + "\n" + spoken_all(x)
        bad = [] if x.get("key") in DROPPED_OK else DROPPED_I.findall(t)
        assert not bad, (x.get("key", x["title"]), "tên phương pháp ngoài phạm vi đồ án", bad)
    for x in main_s:
        t = visible(x) + "\n" + spoken_all(x)
        bad = [w for w in WRONG if w in t]
        assert not bad, (x["key"], "cách viết sai", bad)
    for k, words in MUST.items():
        t = visible(by_key[k]) + "\n" + spoken_all(by_key[k])
        miss = [w for w in words if w not in t]
        assert not miss, (k, "thiếu câu chữ bắt buộc", miss)
    # 7
    pdf = ROOT / "slides" / "bao-cao-do-an.pdf"
    msg = "chưa có PDF"
    if pdf.exists():
        import pymupdf
        d = pymupdf.open(pdf)
        foot = [d[i].get_text().strip().splitlines()[-1] for i in range(len(d))]
        assert foot[N_MAIN_PAGES - 1] == f"{N_MAIN_PAGES} / {N_MAIN_PAGES}", foot[N_MAIN_PAGES - 1]
        assert all(f == f"PL {k}" for k, f in enumerate(foot[N_MAIN_PAGES:], 1)), foot[N_MAIN_PAGES:N_MAIN_PAGES + 3]
        assert len(d) - N_MAIN_PAGES == len(extra), (len(d), N_MAIN_PAGES, len(extra))
        bad = [(i + 1, n) for i in range(N_MAIN_PAGES) for n in NUM3.findall(d[i].get_text())]
        assert not bad, bad
        msg = f"PDF {len(d)} trang ({N_MAIN_PAGES} chính + {len(d) - N_MAIN_PAGES} phụ lục)"
    # 8
    pp, tex = ROOT / "slides" / "bao-cao-do-an.pptx", ROOT / "slides" / "bao-cao-do-an.tex"
    if pp.exists() and tex.exists():
        from pptx import Presentation
        pics = [sum(sh.shape_type == 13 for sh in s.shapes) for s in Presentation(pp).slides]
        frames = re.findall(r"\\begin\{frame\}(.*?)\\end\{frame\}", tex.read_text(encoding="utf-8"), re.S)
        tex_n = [f.count(r"\includegraphics") for f in frames]
        want_pp, want_tex = [], [0, 0]                   # hai frame đầu của .tex: mẫu trang tiêu đề phần (\AtBeginSection), trang bìa (logo do theme vẽ)
        for x in main_s + extra:
            if x.get("section") and not x.get("toc"):
                want_pp.append(0)                        # trang tiêu đề phần
            want_pp.append(1 if x.get("image") or x.get("layout") == "title" else 0)
            if x.get("layout") != "title":
                want_tex.append(1 if x.get("image") else 0)
        assert tex_n == want_tex, [i for i, (a, b) in enumerate(zip(tex_n, want_tex)) if a != b][:5]
        bad = [k + 1 for k, (a, b) in enumerate(zip(pics, want_pp)) if a != b]
        assert len(pics) == len(want_pp) and not bad, ("pptx thiếu hoặc thừa hình ở trang", bad)
        msg += f"; pptx {len(pics)} trang, {sum(pics)} hình khớp .tex"
    # 9
    demo = {e["key"]: e for e in json.loads((ROOT / "models" / "models.json").read_text(encoding="utf-8"))}
    run = json.loads((ROOT / "results" / "final" / "a_lenet" / "metrics.json").read_text(encoding="utf-8"))["run"]
    assert demo["a_lenet"]["run"] == run, f"LeNet của demo ({demo['a_lenet']['run']}) khác biến thể chốt ({run}): chạy export_demo"
    # 10
    nop = ROOT / "slides" / "bao-cao-do-an-nop.pdf"
    if nop.exists():
        import pymupdf
        d = pymupdf.open(nop)
        txt = [d[i].get_text() for i in range(len(d))]
        assert len(d) == N_MAIN_PAGES and txt[-1].strip().splitlines()[-1] == f"{N_MAIN_PAGES} / {N_MAIN_PAGES}", (len(d), N_MAIN_PAGES)
        pl = re.compile(r"\bPL[ ~]?\d|\{PL:|phụ lục", re.I)
        bad = [i + 1 for i, t in enumerate(txt) if pl.search(t)]
        assert not bad, ("bản nộp còn chỗ trỏ phụ lục ở trang", bad)
        assert not pl.search((ROOT / "slides" / "bao-cao-do-an-nop.tex").read_text(encoding="utf-8")), "bao-cao-do-an-nop.tex còn chỗ trỏ phụ lục"
        msg += f"; bản nộp {len(d)} trang, không phụ lục"
    print(f"ok ({n_pages} trang chính, {len(extra)} slide phụ lục; slide riêng {cnt}; giây {sec}, tổng {sum(sec.values())} s, lệch {100 * dev:.1f}%; "
          f"{n_num} số 4 chữ số thập phân khớp nguồn; {len(pkeys)} khóa params; {n_code} dòng Code; {msg})")


if __name__ == "__main__":
    main()

"""Kiểm tra bộ slide sau G8 (thay phần slide của T8, xem docstring tests/test_equivalence.py): python -m tests.test_slides

1. Phần chính đúng số trang: kế hoạch v2 mục C.2 (64) + trang điểm khác biệt (review G8-G12 lỗi 1.3) = 65; không tiêu đề nào chứa "vì sao".
2. Mỗi phương pháp có slide ý tưởng (hình idea_*.png) và slide "cách nhóm áp dụng"; mỗi mô hình trong 9 mô hình có đúng một slide phân tích lỗi.
3. Mọi khóa slide ghi trong chú thích của src/params.py tồn tại trong danh sách slide.
4. Số trên slide khớp nguồn: mỗi số 4 chữ số thập phân trong chữ hiện trên slide chính phải có trong các file nguồn của slide đó (trường src,
   JSON/npy/markdown trong results/); không số nào có đúng 3 chữ số thập phân.
5. Người nói và tổng giây theo phần khớp src/reporting/script.py (PLAN_SEC); mỗi lần đổi người nói có câu chuyển (handoff) ở slide trước.
6. Nếu đã có slides/bao-cao-do-an.pdf: 65 trang đánh "k / 65", phụ lục đánh "PL k", không số 3 chữ số thập phân ở phần chính.
7. Nếu đã có .tex và .pptx: số hình mỗi trang của pptx bằng số hình của frame tương ứng trong .tex (slide có cả bảng lẫn hình không mất hình;
   trang bìa pptx có logo như bản Beamer).
"""
from __future__ import annotations

import json
import re
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
MODELS = ["trad_color", "trad_edge", "trad_hog", "trad_fusion", "a_lenet", "a_dropout", "a_vgg16", "b_mobilenetv3", "b_resnet50"]
IDEA_APPLY = {"color": "qd-color-apply", "knn": "qd-knn-apply", "lenet": "qd-lenet-apply", "edge": "td-edge-apply", "hog": "td-hog-apply",
              "linear": "td-linear-apply", "transfer": "k-vgg16-apply", "mobilenet": "k-b-apply", "resnet": "k-b-apply"}
NUM4 = re.compile(r"(?<![\d.])\d+\.\d{4}(?![\d])")
NUM3 = re.compile(r"(?<![\d.])\d+\.\d{3}(?![\d])")


def visible(x) -> str:
    """Chữ hiện trên slide (không gồm notes, why, handoff: chỉ in ở trang ghi chú)."""
    parts = [x.get("title", ""), x.get("lead", ""), x.get("tex", "")] + [b if isinstance(b, str) else b[0] for b in x.get("bullets", [])]
    parts += x.get("pending_text", [])
    if isinstance(x.get("table"), list):
        parts += [c for r in x["table"] for c in r]
    elif x.get("table"):
        parts.append(Path(x["table"]).read_text(encoding="utf-8"))
    return "\n".join(map(str, parts))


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
        elif f.suffix == ".npz":                         # mảng số của file (bỏ khóa chữ, ví dụ run của test_probs_b_mobilenetv3.npz)
            z = np.load(f)
            out.update(f"{abs(v):.4f}" for k in z.files if z[k].dtype.kind in "fiu" for v in z[k].ravel())
        else:                                            # markdown, csv: số trong chữ, làm tròn 4 chữ số (số 4 chữ số giữ nguyên)
            out.update(f"{float(v):.4f}" for v in re.findall(r"\d+\.\d+(?:e-?\d+)?", f.read_text(encoding="utf-8")))
    return out


def main():
    from src.reporting.slides.build import N_MAIN_PAGES, all_slides
    from src.reporting.slides.helpers import PENDING, PRESENTERS, have
    main_s, extra = all_slides()
    keys = [x.get("key") for x in main_s]
    # 1
    n_pages = len(main_s) + sum(bool(x.get("section")) for x in main_s)
    assert n_pages == N_MAIN_PAGES == 65, n_pages
    assert len(set(keys)) == len(keys) and None not in keys, "mỗi slide chính cần một khóa riêng"
    assert not [x["title"] for x in main_s if "vì sao" in x["title"].lower()]
    # 2
    img = lambda x: Path(x["image"]).name if x.get("image") else ""
    for m in MODELS:
        hits = [x["key"] for x in main_s if img(x) == f"errors_{m}.png"]
        assert len(hits) == 1 and "phân tích lỗi" in next(x["title"] for x in main_s if x["key"] == hits[0]), (m, hits)
    for idea, apply in IDEA_APPLY.items():
        assert [x for x in main_s if img(x) == f"idea_{idea}.png" and "ý tưởng" in x["title"]], idea
        assert "cách nhóm áp dụng" in main_s[keys.index(apply)]["title"], apply
    # 3
    src = (ROOT / "src" / "params.py").read_text(encoding="utf-8")
    pkeys = {k for c in re.findall(r"#[^\n]*", src) for k in re.findall(r"\b(?:chung-[a-z0-9]+(?:-[a-z0-9]+)*|(?:qd|td|k)-[a-z0-9]+(?:-[a-z0-9]+)+)\b", c)}
    assert pkeys and not pkeys - set(keys), f"khóa slide trong params không có trong slide: {sorted(pkeys - set(keys))}"
    # 4
    n_num = 0
    for x in main_s:
        txt = visible(x)
        assert not NUM3.findall(txt), (x["key"], NUM3.findall(txt))
        nums = NUM4.findall(txt)
        if nums:
            assert x.get("src"), f"{x['key']}: có số 4 chữ số thập phân nhưng không khai báo nguồn (src)"
            miss = sorted(set(nums) - pool(x["src"] + [PENDING[c][1] for c in x.get("pending", []) if have(PENDING[c][1])]))
            assert not miss, f"{x['key']}: số không có trong nguồn {x['src']}: {miss}"
            n_num += len(nums)
    # 5
    sec = {}
    for x in main_s:
        assert x["speaker"] in PRESENTERS, x["key"]
        sec[x["who"]] = sec.get(x["who"], 0) + x["sec"]
    from src.reporting.script import PLAN_SEC
    assert sec == PLAN_SEC, sec
    for a, b in zip(main_s, main_s[1:]):
        if a["speaker"] != b["speaker"]:
            assert a.get("handoff"), f"{a['key']}: đổi người nói sang {b['speaker']} mà không có handoff"
    # 6
    pdf = ROOT / "slides" / "bao-cao-do-an.pdf"
    msg = "chưa có PDF"
    if pdf.exists():
        import pymupdf
        d = pymupdf.open(pdf)
        foot = [d[i].get_text().strip().splitlines()[-1] for i in range(len(d))]
        assert foot[N_MAIN_PAGES - 1] == f"{N_MAIN_PAGES} / {N_MAIN_PAGES}", foot[N_MAIN_PAGES - 1]
        assert all(f == f"PL {k}" for k, f in enumerate(foot[N_MAIN_PAGES:], 1)), foot[N_MAIN_PAGES:N_MAIN_PAGES + 3]
        bad = [(i + 1, n) for i in range(N_MAIN_PAGES) for n in NUM3.findall(d[i].get_text())]
        assert not bad, bad
        msg = f"PDF {len(d)} trang ({N_MAIN_PAGES} chính + {len(d) - N_MAIN_PAGES} phụ lục)"
    # 7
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
    print(f"ok ({n_pages} trang chính, {len(extra)} slide phụ lục; {n_num} số 4 chữ số thập phân khớp nguồn; {len(pkeys)} khóa params; {msg})")


if __name__ == "__main__":
    main()

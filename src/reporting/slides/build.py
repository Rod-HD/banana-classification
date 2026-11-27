"""Dựng slide trình bày và kịch bản thuyết trình từ một danh sách slide duy nhất:

  slides/bao-cao-do-an.tex + .pdf   bản chính: Beamer LaTeX, style UIT (kèm bản -ghi-chu.pdf có lời thuyết trình, lý giải, câu chuyển người sau mỗi slide)
  slides/bao-cao-do-an.pptx         bản PowerPoint cùng nội dung
  docs/kich-ban-thuyet-trinh.md     lời thuyết trình cho từng slide (phần cuối lấy từ docs/kich-ban-phan-co-dinh.md)

    python -m src.reporting.slides.build
Bố cục theo kế hoạch v2 mục C.2 (65 trang chính, đánh số "k / 65"; phụ lục đánh "PL k"): 5 phần như slide mẫu của môn học.
Trang 30 "điểm khác biệt giữa các phương pháp" chuyển từ phụ lục lên (review G8-G12 lỗi 1.3); 20 giây của nó lấy từ trang lý do, so sánh 9 mô hình,
khác tài liệu tham khảo, nhận xét (mỗi trang 5 giây) nên tổng giây theo người vẫn đúng B.1.
Tách nền (trang 15 ý tưởng, trang 38 thực nghiệm) do Quốc Duy trình bày (plan_rebalance mục 3).
Số giây mỗi trang = số tiếng của lời nói ÷ WORDS_PER_SEC (kể cả câu chờ L4-L9 và câu chuyển người), trừ trang demo có thời gian thao tác.
Phần phương pháp: mỗi phương pháp một slide "ý tưởng" (hình results/figures/idea_*.png) và một slide "cách nhóm áp dụng" (cấu hình đọc từ src/params.py).
Phần thực nghiệm: dataset, độ đo, rồi mỗi người: "chọn cấu hình trên dev" → "đánh giá trên test" → "phân tích lỗi" (một slide mỗi mô hình), cuối cùng so sánh,
khác tài liệu tham khảo, demo. Lý giải "vì sao A mà không B" nằm ở trường why (trang ghi chú và kịch bản), không lên slide.
Nội dung theo người: common.py (phần chung), quocduy.py, thaiduy.py, khoa.py; appendix.py (phụ lục); helpers.py (hằng số, hàm đọc results/, SHOW_PENDING).
"""
from __future__ import annotations

import argparse
import re

from . import common, khoa, quocduy, thaiduy
from ...config import ROOT
from ..pptx_builder import build
from .appendix import appendix_slides, detail_slides, error_all_slides, new_exp_slides
from .helpers import CHUNG_SPEAKER, COURSE, MEMBERS, REPO, TEACHER, TITLE, WORDS_PER_SEC, have, pending_lines  # noqa: F401  (tests/test_equivalence nhập COURSE, MEMBERS, TEACHER, TITLE từ đây)
from ..script import n_tieng, pending_now, write_script

# thứ tự các khối của phần chính (kế hoạch v2 mục C.2)
PARTS = [common.intro, quocduy.methods, thaiduy.methods, khoa.methods, common.differences, common.data_metrics,
         quocduy.experiments, thaiduy.experiments, khoa.experiments, common.closing]
N_MAIN_PAGES = 65          # số trang chính: 59 slide nội dung của kế hoạch C.2 + trang điểm khác biệt (review G8-G12 lỗi 1.3) + 5 trang tiêu đề phần


def main_slides():
    s = [x for part in PARTS for x in part()]
    for x in s:
        x.setdefault("speaker", CHUNG_SPEAKER if x["who"] == "chung" else x["who"])
        # câu chờ L4-L9 luôn được tính: khi có kết quả, câu "khi đã có kết quả" nói vào đúng chỗ đó, nên số giây không đổi
        say = " ".join(t for t in (x["notes"], pending_now(x["pending"]) if x.get("pending") else "", x.get("handoff", "")) if t)
        x.setdefault("sec", max(3, round(n_tieng(say) / WORDS_PER_SEC)))
        x["pending_text"] = pending_lines(x.get("pending", []))
        m = re.fullmatch(r"errors_(\w+)\.png", getattr(x.get("image"), "name", "") or "")
        if m:                                            # hình lỗi cao khoảng 58 mm trên trang 160 × 90 mm (thống nhất với error_figs)
            x.update(img_h="0.68\\textheight", ratio=min(x.get("ratio", 0.34), 0.32))
        if m and have(f"figures/errors_{m.group(1)}_all.png"):          # hình đủ mọi ảnh sai (error_figs) nằm ở phụ lục
            x["bullets"] = [*x["bullets"], f"Đủ mọi ảnh sai: {{PL:errors-all-{m.group(1)}}}"]
    return s


def _subst(v, pl):
    """Thay "{PL:khóa}" bằng "PL k" trong mọi chuỗi (đệ quy qua list, tuple, dict). Khóa không có (slide phụ lục bị ẩn) thành "phụ lục"."""
    if isinstance(v, str):
        return re.sub(r"\{PL:([^}]+)\}", lambda m: f"PL {pl[m.group(1)]}" if m.group(1) in pl else "phụ lục", v)
    if isinstance(v, (list, tuple)):
        return type(v)(_subst(x, pl) for x in v)
    if isinstance(v, dict):
        return {k: _subst(x, pl) for k, x in v.items()}
    return v


def all_slides():
    main = main_slides()
    extra = appendix_slides() + error_all_slides() + detail_slides() + new_exp_slides()
    if extra:
        extra[0]["appendix"] = True
        for k, x in enumerate(extra, 1):
            x["title"] = "Phụ lục. " + x["title"]
            x.setdefault("who", "Phụ lục")
            x["pl"] = k
    pl = {x["key"]: x["pl"] for x in extra if x.get("key")}
    for x in main:                                       # khóa slide phụ lục trong why → "{PL:khóa}" để _subst đổi thành "PL k"
        x["why"] = [(q, a, f"{{PL:{r}}}" if r else None) for q, a, r in x.get("why", [])]
    return [_subst(x, pl) for x in main], [_subst(x, pl) for x in extra]


def main():
    argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter).parse_args()
    from ..beamer_builder import build_tex, compile_pdf
    main_s, extra = all_slides()
    sl = main_s + extra
    out = ROOT / "slides" / "bao-cao-do-an.pptx"; out.parent.mkdir(exist_ok=True)
    # Bản pptx: dòng dẫn thành gạch đầu dòng đầu tiên, dòng "đang bổ sung" thành gạch đầu dòng cuối
    pp = [{**x, "bullets": ([x["lead"]] if x.get("lead") else []) + list(x.get("bullets") or []) + x.get("pending_text", [])} if x.get("lead") or x.get("pending_text") else x for x in sl]
    build(pp, out, f"{TITLE}: đồ án {COURSE.split(':')[0]}", logo=ROOT / "slides" / "figures" / "uit-logo.png")
    print("đã ghi", out.relative_to(ROOT))
    tex = ROOT / "slides" / "bao-cao-do-an.tex"
    author = r" \\ ".join(f"{n} \\quad {m}" for n, m in MEMBERS)
    build_tex(sl, tex, title=TITLE, subtitle=f"Đồ án môn {COURSE}", author_tex=author, institute=f"Giảng viên hướng dẫn: {TEACHER}", date="")
    print("đã ghi", tex.relative_to(ROOT))
    for f in compile_pdf(tex):
        print("đã ghi", f.relative_to(ROOT))
    script = ROOT / "docs" / "kich-ban-thuyet-trinh.md"
    write_script(main_s, script, extra)
    total = sum(x["sec"] for x in main_s)
    n_sec = sum(bool(x.get("section")) for x in main_s)
    print(f"đã ghi {script.relative_to(ROOT)}: {len(main_s) + n_sec} trang chính (gồm {n_sec} trang tiêu đề phần), {len(extra)} slide phụ lục, khoảng {total / 60:.1f} phút")


if __name__ == "__main__":
    main()

"""Kịch bản thuyết trình docs/kich-ban-thuyet-trinh.md (kế hoạch v2 mục F), sinh từ cùng danh sách slide với bộ slide
(gọi bởi src.reporting.slides.build; kiểm bằng python -m tests.test_script).

Mỗi trang chính (đúng thứ tự PDF): người nói, số giây, lời nói = trường notes (+ câu tạm của thí nghiệm chờ + câu chuyển người),
"Nếu thầy hỏi" = trường why, thí nghiệm L4-L9 đang chờ = trường pending (câu tạm khi chưa có số, câu sinh từ results/ khi đã có).
Phần cố định docs/kich-ban-phan-co-dinh.md (demo, cắt giờ, hỏi đáp theo người, điểm cần nhớ) được chép vào cuối, sau khi thay:
  {{v:<file trong results/>#khóa#khóa}}   giá trị trong JSON (số thực in 4 chữ số); thêm "|.1f" để đổi định dạng, "|%.2f" để nhân 100,
                                          "|num" để ghi như lr (1e-3). File .md: "#Cột=giá trị#...#Cột": ô ở cột cuối của hàng đầu tiên có các Cột bắt đầu bằng giá trị.
  {{p:<TÊN trong src/params.py>#khóa}}     giá trị tham số, cùng cách định dạng
  {{code:<file>#<đoạn code>}}             `file:dòng` (`đoạn code`): dòng đầu tiên chứa đoạn code, tìm lúc dựng nên không lệch khi code đổi
  {{trang:<khóa slide>}}, {{PL:<khóa>}}   số trang chính, số trang phụ lục
  {{BANG_CAT_GIO}}, {{BANG_THANG_GIA_TRI}} bảng sinh ở file này (cut_plan, SCALE_CODE)
"""
from __future__ import annotations

import re

from .. import params as P
from ..config import ROOT
from .slides.helpers import CHUNG_SPEAKER, PENDING, PRESENTERS, WORDS_PER_SEC, dicts, errors, f4, fin, have, j, n_test, num

TOL = 1.15               # lời nói một trang không quá số giây × WORDS_PER_SEC × TOL tiếng
# tổng giây theo phần (khóa who), mỗi trang = số tiếng ÷ WORDS_PER_SEC (build.main_slides); ba phần riêng lệch dưới 5% cả giây lẫn số tiếng.
# Sửa lời nói thì dựng lại rồi cập nhật bảng này theo bảng đầu kịch bản (tests/test_script kiểm).
PLAN_SEC = {"chung": 491, "quocduy": 384, "thaiduy": 378, "khoa": 376}
ORDER = ["chung", "quocduy", "thaiduy", "khoa"]
CUT_RANGE = (1390, 1460)  # bản rút: tổng giây (khoảng 23-24 phút; cùng 18 trang rút như plan_rebalance mục 4, giây tính theo số tiếng)
DEMO_CUT_SEC = 45         # demo của bản rút: chỉ bước 1 và bước 3, gồm thời gian thao tác


def cut_plan() -> dict:
    """Bản rút do Fable chốt (plan_rebalance mục 4, thay review_G8-G12 mục 4.1): khóa slide → cách nói. Cách nói: chuỗi = nói nguyên văn;
    1 = câu đầu của lời nói; -k = bỏ k câu cuối; ("tab", a, b) = demo chỉ làm các tab đó. Số trong câu đọc từ results/.
    Số giây của trang rút = số tiếng của câu nói ÷ WORDS_PER_SEC (cut_summary), riêng demo DEMO_CUT_SEC."""
    ok = lambda m: n_test(m) - fin(m)["n_errors"]
    res = [r["path"].rsplit("/", 1)[-1].rsplit(".", 1)[0] for r in errors("b_resnet50")]
    assert res == ["Sabri_Kola_5"], "câu rút gọn viết cho kết quả hiện tại"
    return {"chung-toc": "Bài trình bày gồm năm phần như trên slide.",
            "chung-illustration": "Hình này minh họa phát biểu vừa nêu.",
            "chung-methods": -1,
            "chung-demo": ("tab", 1, 3),
            "qd-color-idea": "Đặc trưng màu đếm tỉ lệ điểm ảnh theo từng khoảng màu, bỏ vị trí và gồm cả màu nền.",
            "qd-knn-idea": 1,
            "qd-segment": "Tách nền là phân đoạn ảnh đã học ở bài 12; nhóm em dùng Otsu trên khoảng cách màu tới màu nền.",
            "qd-lenet-idea": 1,
            "qd-color-test": f"Trên test đúng {ok('trad_color')} trên {n_test('trad_color')} ảnh.",
            "qd-lenet-test": 1,
            "td-edge-idea": "Đặc trưng cạnh dựa trên đạo hàm của ảnh xám; hình là độ lớn gradient của bốn toán tử.",
            "td-hog-idea": 1, "td-linear-idea": -2,
            "td-shape-test": f"Trên test: vector cạnh đúng {ok('trad_edge')}, HOG đúng {ok('trad_hog')} trên {n_test('trad_hog')} ảnh.",
            "td-fusion-test": 1,
            "k-resnet-idea": "ResNet50 đã gặp ở bài 10; nhóm em dùng làm đại diện mạng lớn để so với MobileNetV3.",
            "k-resnet-errors": f"ResNet50 chỉ sai {fin('b_resnet50')['n_errors']} ảnh, chính là Sabri_Kola_5.",
            "k-imbalance": "Nhóm em thử ba cách xử lý lệch lớp, không cách nào cải thiện ổn định nên mô hình cuối không dùng."}


def cut_text(x, how) -> str:
    """Lời nói của một trang trong bản rút (chỉ dẫn thao tác [ ] của demo được giữ)."""
    t = x["notes"]
    if isinstance(how, str):
        return how
    if isinstance(how, tuple):                           # demo: câu mở đầu + các tab được giữ
        head, *tabs = re.split(r"(?=\[Tab \d)|(?=\[Nếu còn thời gian)", t)
        return " ".join([head.strip()] + [b.strip() for b in tabs if re.match(r"\[Tab (\d)", b) and int(re.match(r"\[Tab (\d)", b).group(1)) in how[1:]])
    sents = re.split(r"(?<=[.!?])\s+", t.strip())          # số thập phân không có dấu cách sau dấu chấm
    return sents[0] if how == 1 else " ".join(sents[:how])


def cut_summary(main) -> dict:
    """Tổng giây của bản rút theo phần (chung, quocduy, thaiduy, khoa) và từng trang rút: {khóa: (giây, lời nói)}."""
    plan = cut_plan()
    part = lambda x: "chung" if x["who"] == "chung" else x["speaker"]
    pages = {}
    for x in main:
        if x["key"] in plan:
            t = cut_text(x, plan[x["key"]])
            pages[x["key"]] = (DEMO_CUT_SEC if x["key"] == "chung-demo" else max(3, round(n_tieng(t) / WORDS_PER_SEC)), t)
    sec = dict.fromkeys(ORDER, 0)
    for x in main:
        sec[part(x)] += pages[x["key"]][0] if x["key"] in pages else x["sec"]
    return {"sec": sec, "pages": pages}
# Thang giá trị đầu vào (params.INPUT_SCALE) → dòng code thật làm việc đó: [(file, đoạn code)]
SCALE_CODE = {
    "Ảnh đọc vào, mọi mô hình": [("src/core/data.py", "cv2.COLOR_BGR2RGB"), ("src/core/data.py", "interpolation=cv2.INTER_AREA")],
    "Histogram RGB/HSV/H-S": [("src/features/color.py", "[0, 180, 0, 256, 0, 256]"), ("src/features/color.py", "h / max(h.sum(), 1e-9)"),
                              ("src/models/traditional.py", "[StandardScaler()]")],
    "Moment màu": [("src/features/color.py", "1 / 179.0, 1 / 255.0, 1 / 255.0")],
    "Màu chủ đạo": [("src/features/color.py", "astype(np.float32) / 255.0")],
    "Vector cạnh": [("src/features/edge.py", "g = gray.astype(np.float32)")],
    "HOG": [("src/features/hog.py", "v = v / np.sqrt((v ** 2).sum(-1, keepdims=True)")],
    "a_lenet, a_dropout": [("src/models/cnn/models.py", "layers.Rescaling(1 / 255.0")],
    "a_vgg16, b_resnet50": [("src/models/cnn/models.py", "layers.Normalization(mean=IMAGENET_MEAN_RGB"), ("src/params.py", "IMAGENET_MEAN_RGB")],
    "b_mobilenetv3": [("src/models/cnn/models.py", "include_preprocessing=True")],
}


def n_tieng(text: str) -> int:
    """Số tiếng khi đọc (ước lượng): mỗi cụm chữ một tiếng, mỗi chữ số một tiếng ("0.9913" = 5); bỏ chỉ dẫn thao tác trong [ ]."""
    text = re.sub(r"\[[^\]]*\]", " ", text)
    return sum(max(1, len(re.findall(r"[^\W\d_]+", t)) + len(re.findall(r"\d", t))) for t in text.split() if re.search(r"\w", t))


def pending_now(codes) -> str:
    """Câu nói tạm khi thí nghiệm bổ sung chưa có kết quả."""
    return f"Thí nghiệm bổ sung {', '.join(codes)} nhóm em đã viết code và ghi trước quy tắc chọn, kết quả đang chờ chạy."


def pending_done(c: str) -> str | None:
    """Câu nói khi thí nghiệm bổ sung `c` đã có kết quả, sinh từ results/<c>/table_rule.md (truyền thống, L9)
    hoặc results/<c>/metrics.json (CNN, chung.grid.cnn_grid). Chưa có file thì None."""
    f = PENDING[c][1]
    if not have(f):
        return None
    if f.endswith("table_rule.md"):
        act = lambda q: "thay cấu hình đã chốt bằng cấu hình mới" if q == "thay" else "giữ cấu hình đã chốt vì chênh lệch chưa vượt một độ lệch chuẩn"
        return " ".join(f"Với {d['Mô hình']}, cấu hình tốt nhất của {c} là {d['Cấu hình mới tốt nhất']}, CV {d['CV mới']}, so với {d['CV đã chốt']} "
                        f"của cấu hình đã chốt, chênh {d['Chênh (mới - đã chốt)']}; theo quy tắc ghi trước, nhóm em {act(d['Quyết định'])}." for d in dicts(f))
    out = []
    for m, v in (j(f"{c}/metrics.json") if have(f"{c}/metrics.json") else {}).items():
        if "pick" in v:
            out.append(f"Với {m}, sau {len(P.CNN_SEEDS)} seed nhóm em chọn {v['pick']}, macro-F1 val trung bình {f4(v['val_macro_f1_mean'])} ± "
                       f"{f4(v['val_macro_f1_std'])}; " + ("trùng biến thể đang chốt." if v["same"] else f"đổi so với biến thể đang chốt {v['chosen_before']}."))
        elif "best_on_val" in v:
            out.append(f"Với {m}, ô cao nhất trên val (seed {P.SEED}) là {v['best_on_val']}, đã chạy {v['n_cells']}/{v['n_expected']} ô.")
    return " ".join(out) or f"Kết quả {c} có ở bảng phụ lục {{{{PL:{c}}}}}."


def spoken(x) -> str:
    """Toàn bộ lời nói của một trang (để kiểm giới hạn): lời nói + câu tạm của thí nghiệm chờ chưa có số + câu chuyển người."""
    wait = [c for c in x.get("pending", []) if pending_done(c) is None]
    return " ".join(t for t in (x.get("notes", ""), pending_now(wait) if wait else "", x.get("handoff", "")) if t)


def limit(x) -> int:
    return int(x.get("sec", 0) * WORDS_PER_SEC * TOL)


def pages_of(main) -> list:
    """Số trang PDF của từng slide chính: mỗi phần có thêm một trang tiêu đề phần đứng trước slide đầu của phần."""
    out, k = [], 0
    for x in main:
        k += 2 if x.get("section") else 1
        out.append(k)
    return out


def code_ref(path: str, needle: str) -> str:
    """`file:dòng` (`đoạn code`) của dòng đầu tiên định nghĩa (tên ở đầu dòng) hoặc chứa đoạn code."""
    lines = (ROOT / path).read_text(encoding="utf-8").splitlines()
    pat = re.compile(rf"\s*(?:def |class )?{re.escape(needle)}\b") if needle.isidentifier() else None
    hit = next((i for i, s in enumerate(lines, 1) if pat and pat.match(s)), None) or next((i for i, s in enumerate(lines, 1) if needle in s), None)
    if hit is None:
        raise ValueError(f"không thấy {needle!r} trong {path}")
    return f"`{path}:{hit}` (`{needle}`)"


def value(spec: str, src: str = "v") -> str:
    """Giá trị cho {{v:...}} (results/) hoặc {{p:...}} (src/params.py)."""
    m = re.fullmatch(r"(.*?)(?:\|(%?\.\d+f|num))?", spec)
    path, *keys = m.group(1).split("#")
    if src == "p":
        v = getattr(P, path)
        for k in keys:
            v = v[int(k)] if isinstance(v, (list, tuple)) else v[k]
    elif path.endswith(".md"):                          # hàng đầu tiên thỏa mọi điều kiện "Cột=giá trị" (bằng hoặc bắt đầu bằng)
        conds = [k.split("=", 1) for k in keys[:-1]]
        v = next(d for d in dicts(path) if all(d[c].startswith(w) for c, w in conds))[keys[-1]]
    else:
        v = j(path)
        for k in keys:
            v = v[int(k)] if isinstance(v, list) else v[k]
    f = m.group(2)
    if f == "num":
        return num(float(v))
    if f:
        return format(100 * float(v), f[1:]) if f.startswith("%") else format(float(v), f)
    return f4(v) if isinstance(v, float) else str(v)


def fill(text: str, pages: dict, pl: dict) -> str:
    text = re.sub(r"\{\{([vp]):(.+?)\}\}", lambda m: value(m.group(2), m.group(1)), text)
    text = re.sub(r"\{\{code:([^#}]+)#(.+?)\}\}", lambda m: code_ref(m.group(1), m.group(2)), text)
    text = re.sub(r"\{\{trang:([^}]+)\}\}", lambda m: str(pages[m.group(1)]), text)
    return re.sub(r"\{\{PL:([^}]+)\}\}", lambda m: f"PL {pl[m.group(1)]}", text)


def cut_table(main, pages) -> list:
    """Bảng "Nếu thiếu thời gian" (bản rút do Fable chốt, review_G8-G12 mục 4.1)."""
    L = ["| Trang | Nội dung | Người nói | Bình thường | Bản rút | Câu nói trong bản rút (số tiếng) |", "|---|---|---|---|---|---|"]
    cs = cut_summary(main)
    for p, x in zip(pages, main):
        if x["key"] in cs["pages"]:
            keep, t = cs["pages"][x["key"]]
            say = f"demo chỉ làm bước 1 (dự đoán) và bước 3 (Grad-CAM): \"{t}\"" if x["key"] == "chung-demo" else f"\"{t}\""
            L.append(f"| {p} | {x['title']} | {PRESENTERS[x['speaker']]} | {x['sec']} s | {keep} s | {say} ({n_tieng(t)} tiếng) |")
    sec = cs["sec"]; total = sum(sec.values()); full = sum(x["sec"] for x in main)
    own = [sec[k] for k in ORDER[1:]]
    L += ["", "Còn lại theo phần: " + "; ".join(f"{'phần chung' if k == 'chung' else PRESENTERS[k]} {sec[k]} s" for k in ORDER)
          + f". Tổng {total} s (khoảng {total / 60:.1f} phút) so với {full} s; ba phần riêng lệch {100 * (max(own) - min(own)) / (sum(own) / 3):.1f}%."]
    return L


def scale_table() -> list:
    L = ["| Thành phần | Thang giá trị | Nơi trong code |", "|---|---|---|"]
    for k, (desc, _) in P.INPUT_SCALE.items():
        L.append(f"| {k} | {desc} | " + "; ".join(code_ref(f, n) for f, n in SCALE_CODE[k]) + " |")
    return L


def write_script(main, out, extra=()):
    """Ghi kịch bản; main: slide chính (đã thay {PL:...}), extra: slide phụ lục (để thay {{PL:...}} trong phần cố định)."""
    pages = pages_of(main)
    pl = {x["key"]: x["pl"] for x in extra if x.get("key")}
    part = lambda x: "chung" if x["who"] == "chung" else x["speaker"]
    sec = {k: sum(x["sec"] for x in main if part(x) == k) for k in ORDER}
    own = [sec[k] for k in ORDER[1:]]
    dev = (max(own) - min(own)) / (sum(own) / len(own))
    rows = []                                            # (trang, slide hoặc None cho trang tiêu đề phần, slide kế tiếp)
    for p, x in zip(pages, main):
        if x.get("section"):
            rows.append((p - 1, None, x))
        rows.append((p, x, x))
    L = ["# Kịch bản thuyết trình đồ án CS231.R12: Nhận diện giống chuối từ ảnh", "",
         "File này do `python -m src.reporting.slides.build` sinh ra, cùng danh sách slide với `slides/bao-cao-do-an.pdf` (không sửa tay). "
         "Lời nói ở trường `notes`, lý giải ở `why`, câu chuyển người ở `handoff` trong `src/reporting/slides/`; demo, cắt giờ, hỏi đáp ở "
         "`docs/kich-ban-phan-co-dinh.md`. Mọi số trong lời nói đọc từ `results/` và `src/params.py` lúc dựng.", "",
         f"Phần chính có {pages[-1]} trang, tổng {sum(sec.values())} giây (khoảng {sum(sec.values()) / 60:.1f} phút). "
         f"Lời nói mỗi trang khoảng {WORDS_PER_SEC} tiếng mỗi giây, không quá số giây × {WORDS_PER_SEC} × {TOL} tiếng.", "",
         "## 1. Phân công và thời lượng", "", "| Phần | Người nói | Trang | Số trang | Giây | Phút |", "|---|---|---|---|---|---|"]
    for k in ORDER:
        ps = [p for p, x in zip(pages, main) if part(x) == k]
        who = PRESENTERS[CHUNG_SPEAKER] if k == "chung" else PRESENTERS[k]
        L.append(f"| {'Phần chung' if k == 'chung' else 'Phần riêng'} | {who} | {', '.join(map(str, ps))} | {len(ps)} | {sec[k]} | {sec[k] / 60:.1f} |")
    tieng = [sum(n_tieng(spoken(x)) for x in main if part(x) == k) for k in ORDER[1:]]
    dev_t = (max(tieng) - min(tieng)) / (sum(tieng) / len(tieng))
    L += ["", f"Lệch giữa ba phần riêng: {100 * dev:.1f}% theo giây, {100 * dev_t:.1f}% theo số tiếng ({', '.join(map(str, tieng))} tiếng; giới hạn 5%)."
          + ("" if max(dev, dev_t) < 0.05 else " CẢNH BÁO: từ 5% trở lên."),
          f"Tổng thời gian mỗi người nói: " + "; ".join(f"{PRESENTERS[k]} {sum(x['sec'] for x in main if x['speaker'] == k)} s" for k in PRESENTERS) + ".",
          "", "## Mục lục theo người (mỗi người đọc riêng phần của mình)", ""]
    for k in PRESENTERS:
        mine = [p for p, x, nx in rows if nx["speaker"] == k]
        L.append(f"- **{PRESENTERS[k]}:** " + ", ".join(f"[{p}](#trang-{p})" for p in mine))
    L += ["", "## 2. Lời thuyết trình theo từng trang", ""]
    over = []
    for p, x, nx in rows:
        L.append(f'<a id="trang-{p}"></a>')
        if x is None:
            L += [f"### Trang {p}. Tiêu đề phần: {nx['section']}", "", f"*Người nói: {PRESENTERS[nx['speaker']]}. Lướt qua, 0 giây.*", ""]
            continue
        t = spoken(x)
        if n_tieng(t) > limit(x):
            over.append(p)
        L += [f"### Trang {p}. {x['title']}", "",
              f"*Người nói: {PRESENTERS[x['speaker']]} ({'phần chung' if x['who'] == 'chung' else 'phần riêng'}). "
              f"{x['sec']} giây; lời nói {n_tieng(t)} tiếng (giới hạn {limit(x)}).*", "", x.get("notes", ""), ""]
        if x.get("pending"):
            L += ["**Thí nghiệm bổ sung của trang này** (" + "; ".join(f"{c}: {PENDING[c][0]}" for c in x["pending"]) + "):", ""]
            wait = [c for c in x["pending"] if pending_done(c) is None]
            if wait:
                L.append(f"- Khi chưa có kết quả, nói thêm: \"{pending_now(wait)}\"")
            for c in x["pending"]:
                done = pending_done(c)
                L.append(f"- Khi đã có kết quả {c}: \"{fill(done, {}, pl)}\"" if done else
                         f"- Khi đã có kết quả {c}: câu này tự sinh từ `results/{PENDING[c][1]}` khi dựng lại sau khi chạy {c}.")
            L.append("")
        if x.get("why"):
            L += ["**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):", ""]
            L += [f"- *Nếu thầy hỏi: {q}* Trả lời: {a}" + (f" Bảng: {r}." if r and r.startswith("PL") else "") for q, a, r in x["why"]] + [""]
        if x.get("handoff"):
            L += [f"**Chuyển người:** {x['handoff']}", ""]
    if over:
        print(f"CẢNH BÁO kịch bản: lời nói vượt giới hạn ở trang {over}")
    fixed = (ROOT / "docs" / "kich-ban-phan-co-dinh.md").read_text(encoding="utf-8").strip()
    fixed = fixed.replace("{{BANG_CAT_GIO}}", "\n".join(cut_table(main, pages))).replace("{{BANG_THANG_GIA_TRI}}", "\n".join(scale_table()))
    L += [fill(fixed, {x["key"]: p for p, x in zip(pages, main)}, pl), ""]
    out.write_text("\n".join(L), encoding="utf-8")

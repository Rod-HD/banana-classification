"""Slide phụ lục cho bộ slide chính (src.reporting.slides.build). Mọi bảng và số đọc từ results/ (không gõ tay số);
mỗi thí nghiệm một slide hình (results/figures/<mã>_*.png) và một slide cho mỗi bảng results/<mã>/table*.md.
"""
from __future__ import annotations

from ...config import RESULTS_DIR
from ..pptx_builder import md_rows
from .helpers import N_MODELS, cm_example, dicts, j, table

F = RESULTS_DIR / "figures"
R = RESULTS_DIR


def _head(path) -> str:
    """Dòng tiêu đề "### ..." của một bảng markdown trong results/."""
    return next((l.lstrip("# ").strip() for l in path.read_text(encoding="utf-8").splitlines() if l.startswith("#")), "")


def _exp_slides(code: str, label: str, note: str = "") -> list:
    """Slide hình rồi slide bảng của một thí nghiệm; slide đầu mang khóa GROUP_KEY.get(code, code)."""
    tabs = [p for p in sorted((R / code).glob("table*.md")) if len(md_rows(p)) <= 60]   # bảng quá dài (L4a 138 dòng) co lại không đọc được
    out = [{"title": f"{code}: {label}", "image": f,
            "notes": f"Hình results/figures/{f.name}; số liệu ở bảng results/{code}/ (trang sau).{note}"} for f in sorted(F.glob(f"{code}_*.png"))]
    out += [{"title": f"{code}: {label}", "lead": _head(p), "table": p, "table_size": 10 if len(md_rows(p)) <= 20 else 8,
             "notes": f"Bảng {p.relative_to(R.parent).as_posix()}.{note}"} for p in tabs]
    if out:
        out[0]["key"] = GROUP_KEY.get(code, code)
    return out


# thí nghiệm kiểm chứng lý thuyết và thí nghiệm phụ: mã → nội dung ngắn
DETAIL = {"D1": "rò rỉ khi tăng cường ảnh trước khi chia", "M1": "histogram bỏ vị trí (xáo trộn ô)", "M2": "đổi độ sáng với histogram màu",
          "M3": "số bin histogram", "M4": "so sánh các đặc trưng màu", "M5": "CCV so với histogram", "M6": "bỏ thông tin màu (ảnh xám)",
          "C1": "toán tử cạnh dưới nhiễu", "C2": "HOG khi đổi độ sáng", "C3": "tham số HOG", "C4": "che 25% ảnh", "C5": "ghép màu và HOG",
          "P1": "KNN theo k", "P2": "KNN: độ đo và chuẩn hóa", "P3": "KNN: cách bình chọn", "P4": "KNN: thuật toán tìm láng giềng",
          "P5": "thời gian huấn luyện, dự đoán", "P6": "bộ phân lớp tuyến tính so với KNN theo số chiều", "I1": "mất cân bằng dữ liệu",
          "S1": "phân đoạn tách nền", "S2": "mô hình dựa vào quả hay vào nền", "N1": "số tham số của CNN", "N2": "lượng dữ liệu huấn luyện",
          "N7": "feature vector thủ công so với embedding", "N8": "độ bền của mô hình khi ảnh bị biến đổi"}
# khóa của nhóm slide (slide chính, kịch bản trỏ "{PL:M1-M2}"...): đặt ở slide đầu của mã đầu nhóm; mã khác giữ khóa = mã
GROUP_KEY = {"M1": "M1-M2", "C1": "C1-C2", "C3": "C3-C5", "P1": "P1-P3", "P4": "P4-P6", "N1": "N1-N2", "N7": "N7-N8"}


def detail_slides():
    """Thí nghiệm kiểm chứng (D1, M, C, P, I1, S, N), cấu hình truyền thống đã chốt, ví dụ ảnh của bộ kiểm tra khó (nhánh G)."""
    out = [x for code, label in DETAIL.items() for x in _exp_slides(code, label)]
    out.append({"key": "selected", "title": "Cấu hình truyền thống đã chốt (5-fold CV)", "table": R / "select_traditional" / "table_selected.md",
                "notes": "Bảng results/select_traditional/table_selected.md: bốn cấu hình truyền thống đã chốt sau lưới L1 và các thí nghiệm bổ sung."})
    out.append({"key": "G-examples", "title": "Nhánh G: ví dụ ảnh của bộ kiểm tra khó", "image": F / "E_stress_examples.png",
                "notes": "Mỗi lớp một ảnh test: ảnh gốc và 6 phiên bản biến đổi (src/core/stress.py). Ảnh nền hoán đổi dùng mask theo mô hình nền bậc hai, "
                         "chỉ để tạo dữ liệu kiểm thử. Bảng results/G/table.md."})
    return out


def error_all_slides():
    """Hình đủ mọi ảnh sai của mô hình có hơn 6 ảnh sai (results/figures/errors_<mô hình>_all.png, do error_figs sinh); thiếu file thì bỏ qua."""
    return [{"key": f"errors-all-{m}", "title": f"Phân tích lỗi: mọi ảnh sai của {m}", "image": F / f"errors_{m}_all.png",
             "notes": f"Đủ mọi ảnh sai của {m} (slide chính chỉ hiện 6 ảnh). Nguồn: "
                      + ("ảnh sai out-of-fold của 5-fold CV (trên test cấu hình này không sai ảnh nào)." if m == "trad_fusion" else "results/final/errors.csv.")}
            for m in ("trad_edge", "a_lenet", "trad_fusion") if (F / f"errors_{m}_all.png").exists()]


# thí nghiệm bổ sung: mã → nội dung ngắn (mỗi bảng results/<mã>/table*.md một slide phụ lục)
NEW_EXP = {"L4a": "C mở rộng của LogReg", "L4b": "ghép màu + cạnh + HOG", "L4c": "tham số HOG × bộ phân lớp", "L5": "tách nền, cắt vùng quả × lưới bộ phân lớp",
           "L6": "số bin histogram × bộ phân lớp", "L9": "embedding ImageNet × lưới bộ phân lớp", "L10": "thay đặc trưng màu",
           "L11": "a_lenet: ảnh vào × lr, 3 seed", "L12": "a_vgg16: lr, 3 seed", "L13": "a_lenet: bộ tối ưu × lô, 3 seed", "L14": "a_vgg16: bộ tối ưu × lô, 3 seed"}


def new_exp_slides():
    """Slide của thí nghiệm bổ sung L4-L14: mỗi bảng results/<mã>/table*.md một slide."""
    note = " Quy tắc chọn ghi trước khi chạy: docs/ke-hoach-thuc-nghiem.md mục 14."
    return [x for code, label in NEW_EXP.items() for x in _exp_slides(code, label, note)]


def appendix_slides():
    """Ví dụ độ đo, D2, các bảng của lưới L1, L3, lưới cơ sở CNN, ảnh lỗi gộp."""
    d2 = j("D2/metrics.json"); d2r = d2["results"]; d2t = dicts("D2/table.md")
    ham = d2["nearest_hamming_to_v2"]
    diff = sorted((d["Chênh CV"] for d in d2t), key=float)
    std = sorted(float(d["CV, Version 2"].split("±")[1]) for d in d2t)
    same = [m for m, r in d2r.items() if r["test_errors_v2"] == r["test_errors_v2_plus"]]
    moved = [f"{m} từ {r['test_errors_v2']} thành {r['test_errors_v2_plus']} ảnh sai" for m, r in d2r.items() if m not in same]

    byc = dicts("L1/table_fusion_by_c.md")
    CH = "Chênh (từng phần - chung)"; WIN = "Số cặp đặc trưng (trên 30) mà chuẩn hóa từng phần tốt hơn"
    first_pos = next(d for d in byc if float(d[CH]) > 0)
    pos = [d for d in byc if float(d["C"]) >= float(first_pos["C"])]
    best_lr = next(d for d in dicts("L1/table_fusion_best.md") if d["Bộ phân lớp"] == "LogReg")["C hoặc k hay gặp nhất, từng phần"]
    l4a = next(d for d in dicts("L4a/table_rule.md") if d["Mô hình"] == "trad_fusion")

    hog = dicts("L1/table_fusion_hog.md")
    kc = sorted(d["KNN: ghép, z-score chung"] for d in hog); kp = sorted(d["KNN: ghép, chuẩn hóa từng phần"] for d in hog)
    k_win = sum(float(d["KNN: ghép, chuẩn hóa từng phần"]) > max(float(d["KNN: màu riêng"]), float(d["KNN: HOG riêng"])) for d in hog)

    knn = dicts("L1/table_knn.md"); ks = [c for c in knn[0] if c.startswith("k=")]
    k1 = sum(float(d["k=1"]) == max(float(d[c]) for c in ks) for d in knn)
    sc = dicts("L1/table_knn_scale.md")
    man = sum(float(d["z-score, Manhattan"]) > float(d["z-score, Euclidean"]) for d in sc)
    hel = [d["Đặc trưng"] for d in sc if d["Hellinger"] != "-" and float(d["Hellinger"]) == max(float(v) for k, v in d.items() if k != "Đặc trưng" and v != "-")]

    top = dicts("L1/table_top.md")
    top_lr_hog = sum(d["Bộ phân lớp"] == "LogReg" and d["Đặc trưng"].endswith("+ HOG") for d in top)
    n_l3 = next(d for d in dicts("L3/table.md") if d["Nhóm"] == "tất cả")["Số cấu hình"]

    return [
        {"key": "metric-example", "title": "Độ đo: ví dụ đọc ma trận nhầm lẫn (a_vgg16, test)", "image": R / "final" / "a_vgg16" / "confusion_matrix.png", "ratio": 0.5,
         "bullets": ["Hàng là lớp thật, cột là lớp dự đoán; chia theo tổng hàng thì đường chéo là recall", "Ví dụ: " + cm_example()],
         "notes": "Ví dụ tính tay cho slide độ đo."},
        {"key": "D2", "title": "D2: Version 1 hay Version 2 của bộ dữ liệu", "stack": True, "src": ["D2/metrics.json", "D2/table.md"],
         "table": table("D2/table.md", ["Cấu hình", "CV, Version 2", "CV, thêm 41 ảnh của Version 1 vào phần huấn luyện", "Chênh CV", "Test, Version 2", "Test, thêm ảnh Version 1"],
                        rename={"CV, thêm 41 ảnh của Version 1 vào phần huấn luyện": "CV, thêm 41 ảnh Version 1", "Test, thêm ảnh Version 1": "Test, thêm ảnh"}),
         "tab_h": "0.36\\textheight", "bsize": "\\footnotesize",
         "bullets": [f"Hai phiên bản chỉ khác nhau ở {d2['n_only_v1']} ảnh Champa Kola có trong Version 1 mà không có trong Version 2; không ảnh nào gần trùng với ảnh Version 2 "
                     f"(khoảng cách Hamming gần nhất từ {min(ham)} đến {max(ham)}, ngưỡng gần trùng là 2)",
                     f"Thêm các ảnh này vào phần huấn luyện, giữ nguyên phần đánh giá: chênh CV từ {diff[0]} đến {diff[-1]}, nhỏ hơn độ lệch chuẩn giữa các fold "
                     f"({std[0]:.4f} đến {std[-1]:.4f}) ở cả {len(d2t)} cấu hình",
                     f"Trên test: {len(same)} cấu hình giữ nguyên số ảnh sai" + (f"; {'; '.join(moved)}" if moved else "") + ". Kết luận: thêm ảnh của Version 1 không có lợi",
                     "Các ảnh thêm đều thuộc Champa Kola, lớp đã đông nhất và không phải lớp bị nhận kém"],
         "notes": "Thí nghiệm D2: thêm các ảnh chỉ có ở Version 1 vào phần huấn luyện của 4 cấu hình truyền thống đã chốt, đánh giá trên cùng fold giữ lại và cùng tập test "
                  "của Version 2. Bảng: results/D2/table.md, table_versions.md."},
        {"key": "L1-factors", "title": "L1: mọi yếu tố, so từng cặp phương án (bảng đầy đủ)",
         "table": table("L1/table_factors.md", ["Yếu tố", "Phương án A", "Phương án B", "Số cặp cấu hình", "Chênh macro-F1 trung bình (A - B)", "A tốt hơn", "Bằng nhau", "B tốt hơn"],
                        rename={"Số cặp cấu hình": "Số cặp", "Chênh macro-F1 trung bình (A - B)": "Chênh (A - B)"}),
         "notes": "Bảng đầy đủ của results/L1/table_factors.md. Các dòng \"Cách ghép\" so ở cùng một giá trị C; với LogReg phép so này không công bằng, xem hai slide sau."},
        {"key": "L1-fusion-best", "title": "L1: hai cách ghép, mỗi cách dùng siêu tham số tốt nhất của nó", "stack": True, "tab_h": "0.30\\textheight",
         "lead": "Macro-F1 5-fold CV, trung bình trên 30 cặp đặc trưng màu × hình dạng; mỗi cách ghép lấy C hoặc k tốt nhất của chính nó trên từng cặp. Chênh tính trước khi làm tròn.",
         "table": table("L1/table_fusion_best.md", ["Bộ phân lớp", "z-score chung", "Chuẩn hóa từng phần", "Chênh trung bình", "Từng phần tốt hơn / bằng / kém hơn",
                                                     "C hoặc k hay gặp nhất, z-score chung", "C hoặc k hay gặp nhất, từng phần"],
                        rename={"Chuẩn hóa từng phần": "Từng phần", "Chênh trung bình": "Chênh", "Từng phần tốt hơn / bằng / kém hơn": "Tốt hơn / bằng / kém (30 cặp)",
                                "C hoặc k hay gặp nhất, z-score chung": "C, k tốt nhất: chung", "C hoặc k hay gặp nhất, từng phần": "C, k tốt nhất: từng phần"}),
         "bullets": ["So ở cùng một giá trị C thì kết luận đảo ngược với LogReg (bảng PL sau): chia đặc trưng cho căn số chiều d tương đương chia C cho d",
                     "Kết luận: giữ chuẩn hóa từng phần, kèm điều kiện phải chọn lại C"],
         "notes": "Bảng cho câu hỏi \"vì sao ghép bằng chuẩn hóa từng phần\"; lời lý giải nằm trong kịch bản."},
        {"key": "L1-fusion-by-c", "title": "L1: hai cách ghép theo từng mức C", "table": R / "L1" / "table_fusion_by_c.md", "stack": True, "tab_h": "0.52\\textheight",
         "bsize": "\\footnotesize", "src": ["L1/table_fusion_by_c.md", "L1/table_fusion_best.md", "L4a/table_rule.md"],
         "bullets": [f"Chênh lệch âm đến từ các mức C nhỏ: ở C = {byc[0]['C']}, chuẩn hóa từng phần chỉ còn {byc[0]['Chuẩn hóa từng phần']} ({byc[0]['Bộ phân lớp']})",
                     f"Từ C = {first_pos['C']} trở lên, chuẩn hóa từng phần hơn và thắng ở " + ", ".join(f"{d[WIN]}/30" for d in pos) + " cặp đặc trưng",
                     f"Giới hạn: C tốt nhất của chuẩn hóa từng phần hay gặp nhất là {best_lr}, mức cao nhất của lưới L1; L4a mở rộng C: cấu hình mới tốt nhất "
                     f"({l4a['Cấu hình mới tốt nhất']}) chênh {l4a['Chênh (mới - đã chốt)']}, quyết định \"{l4a['Quyết định']}\" ({{PL:L4a}})"],
         "notes": "Macro-F1 5-fold CV trung bình trên 30 cặp đặc trưng màu × hình dạng, theo từng mức C. Chia đặc trưng cho căn số chiều d tương đương với chia C cho d, "
                  "nên cùng một C mà hai cách ghép ứng với hai mức điều chuẩn khác nhau."},
        {"key": "L1-fusion-hog", "title": "L1: ghép từng đặc trưng màu với HOG so với dùng riêng", "src": ["L1/table_fusion_hog.md"],
         "table": [[c.replace("màu riêng", "màu").replace("HOG riêng", "HOG").replace("ghép, z-score chung", "ghép chung").replace("ghép, chuẩn hóa từng phần", "ghép từng phần") for c in r]
                   for r in md_rows(R / "L1" / "table_fusion_hog.md")],
         "lead": "Macro-F1 5-fold CV của cấu hình tốt nhất. \"Ghép chung\": z-score chung; \"ghép từng phần\": chuẩn hóa từng phần.",
         "notes": f"Với KNN, ghép theo z-score chung cho {kc[0]} đến {kc[-1]}, gần điểm của HOG dùng riêng ({hog[0]['KNN: HOG riêng']}): phần màu hầu như không có tiếng nói "
                  f"trong khoảng cách. Chuẩn hóa từng phần cho {kp[0]} đến {kp[-1]}, cao hơn cả hai phần dùng riêng ở {k_win}/{len(hog)} đặc trưng màu."},
        {"title": "L1: KNN theo k trên từng đặc trưng đơn", "lead": _head(R / "L1" / "table_knn.md") + ". k = 1 thì hai cách bình chọn cho cùng kết quả.", "table": R / "L1" / "table_knn.md", "src": ["L1/table_knn.md"],
         "notes": f"Macro-F1 tốt nhất của KNN theo từng giá trị k, lấy trên mọi độ đo, mọi cách chuẩn hóa và hai cách bình chọn. k = 1 tốt nhất trên {k1}/{len(knn)} đặc trưng đơn."},
        {"title": "L1: KNN theo cách chuẩn hóa và độ đo", "lead": _head(R / "L1" / "table_knn_scale.md"), "table": R / "L1" / "table_knn_scale.md", "src": ["L1/table_knn_scale.md"],
         "notes": f"Cùng chuẩn hóa z-score, Manhattan hơn Euclidean trên {man}/{len(sc)} đặc trưng. Hellinger (chỉ áp cho histogram và HOG) là cách tốt nhất của: "
                  + (", ".join(hel) or "không đặc trưng nào") + "."},
        {"title": "L1: 15 cấu hình cao nhất và cấu hình đã chốt", "lead": _head(R / "L1" / "table_top.md"), "table_size": 8, "table": R / "L1" / "table_top.md",
         "cols": ["Hạng (CV)", "Đặc trưng", "Bộ phân lớp", "Cấu hình", "Số chiều", "Macro-F1 (5-fold CV)", "Ghi chú"], "src": ["L1/table_top.md"],
         "notes": f"Cấu hình đã chốt đứng hạng 1. {top_lr_hog}/{len(top)} cấu hình đầu bảng là một đặc trưng màu ghép với HOG, bộ phân lớp Logistic Regression; "
                  "các dòng còn lại cũng là màu ghép HOG nhưng dùng KNN."},
        {"title": "L1: so các bộ phân lớp trên mọi bộ đặc trưng", "lead": _head(R / "L1" / "table_clf.md"), "table": R / "L1" / "table_clf.md",
         "notes": "Số bộ đặc trưng mà mỗi bộ phân lớp cho macro-F1 cao nhất, và macro-F1 trung bình của cấu hình tốt nhất. Không bộ phân lớp nào thắng ở mọi nơi."},
        {"title": "L1: các bộ đặc trưng cao nhất × bộ phân lớp", "lead": _head(R / "L1" / "table_top_features.md"), "table": R / "L1" / "table_top_features.md",
         "notes": "Các bộ đặc trưng có macro-F1 cao nhất trong 41 bộ."},
        {"key": "L3", "title": "L3: chọn cấu hình theo CV hay theo test, theo từng họ đặc trưng", "table": R / "L3" / "table.md",
         "lead": "Mức lạc quan tính trước khi làm tròn. k = 1 thì hai cách bình chọn KNN cho cùng kết quả (\"bình chọn số đông\" ở đây và \"ưu tiên điểm gần\" ở cấu hình đã chốt cùng điểm).",
         "cols": ["Nhóm", "Số cấu hình", "Chọn theo CV", "CV của nó", "Test của nó", "Chọn theo test", "CV", "Test", "Mức lạc quan (test chọn theo test - test chọn theo CV)"],
         "colspec": "l l p{3.6cm} l l p{3.6cm} l l p{2.6cm}",
         "notes": "Cột CV của nó, Test của nó: cấu hình chọn theo CV. Cột CV, Test: cấu hình chọn theo test. Thí nghiệm này chỉ để kiểm chứng quy trình."},
        {"key": "L3-fig", "title": f"L3: điểm CV và điểm test của {n_l3} cấu hình", "image": F / "L3_cv_vs_test.png",
         "notes": "Mỗi chấm là một cấu hình; trục ngang là macro-F1 5-fold CV, trục dọc là macro-F1 test. Chỉ để kiểm chứng quy trình, không cấu hình nào được chọn theo test."},
        {"key": "errors-all", "title": f"Phân tích lỗi: ảnh test bị ít nhất một trong {N_MODELS} mô hình đoán sai", "image": F / "final_errors_all.png", "ratio": 0.42,
         "table": R / "final" / "table_error_pairs.md",
         "notes": "Hình gộp mọi ảnh sai (mỗi mô hình có slide lỗi riêng ở phần chính). Bảng: results/final/table_error_pairs.md, table_hard_images.md, table_error_context.md."},
    ]


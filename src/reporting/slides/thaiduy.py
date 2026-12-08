"""Slide phần riêng của Nguyễn Thái Duy (phần 1): đặc trưng màu, toán tử cạnh, KNN, phân đoạn (tách nền); mô hình cuối trad_color, trad_edge.
Mỗi hàm trả danh sách slide của một khối liền nhau; build.PARTS ghép theo thứ tự. Cấu hình trên slide đọc từ src/params.py, số từ results/."""
from __future__ import annotations

import csv
from collections import Counter

from ... import params as P
from .helpers import (N_MODELS, crop, F, PRESENTERS, R, dicts, err_name, err_pairs, errors, f4, fin, j, l1_record, n_test, ref, rule_row, selected,
                      table, test_lead)

ME = "thaiduy"


def _pct(x: str) -> str:
    """Tỉ lệ 0-1 của bảng nguồn (3 chữ số thập phân) thành phần trăm, để slide chính không có số 3 chữ số thập phân."""
    return f"{100 * float(x):.1f}%"


def _m(cell: str) -> str:
    """Ô "0.9848 ± 0.0064 (k=1, ...)" của bảng lưới: chỉ giữ "trung bình ± độ lệch chuẩn"."""
    return cell.split(" (")[0]


def _f(cell: str) -> float:
    """Số đầu của một ô bảng dạng "0.9550 ± 0.0147" hoặc "+0.461 ± 0.017"."""
    return float(cell.split(" ±")[0])


def methods():
    """Đặc trưng màu, toán tử cạnh, KNN, phân đoạn: ý tưởng và cách nhóm áp dụng."""
    s = []
    single = dicts("L1/table_single.md")
    dims = {d["Đặc trưng"]: d["Số chiều"] for d in single}
    s.append({"key": "td-color-idea", "title": "Đặc trưng màu: ý tưởng", "image": F / "idea_color.png", "stack": True, "img_h": "0.46\\textheight",
              "bullets": ["Đếm tỉ lệ điểm ảnh rơi vào từng khoảng màu (bin): **histogram màu**; tóm tắt bằng ít số: moment màu, màu chủ đạo; "
                          "**CCV** tách mỗi màu thành phần nằm trong vùng liền lớn và phần rời rạc",
                          "**Bỏ vị trí:** xáo trộn các ô của ảnh thì histogram không đổi (hình thứ hai)",
                          "Là **feature vector toàn cục** của cả ảnh, gồm cả quả lẫn nền"],
              "notes": "Phần của em gồm bốn mảng: màu, toán tử cạnh, KNN và phân đoạn. "
                       "Đặc trưng màu là đếm: chia không gian màu thành các bin, rồi đếm tỉ lệ điểm ảnh rơi vào mỗi bin. "
                       "CCV đếm thêm điểm ảnh của mỗi màu nằm trong vùng liền lớn hay nằm rời rạc. "
                       "Xáo trộn các ô thì histogram không đổi, tức đặc trưng màu bỏ hẳn vị trí, và nó chứa cả màu của nền."})
    lv, tau = P.CCV_GRID["levels"], P.CCV_GRID["tau"]
    rows = [["Đặc trưng", "Cách nhóm dùng", "Số chiều"],
            ["Histogram RGB", f"{P.RGB_BINS} bin mỗi kênh, ghép 3 kênh (L6 quét {', '.join(map(str, P.COLOR_BINS_GRID['rgb_hist']))})", dims["Hist RGB"]],
            ["Histogram HSV", f"{P.HSV_BINS} bin cho (H, S, V) (L6 quét 4, 8, 16 mỗi kênh)", dims["Hist HSV"]],
            ["Histogram H-S", f"{P.HS_BINS} bin cho (H, S), bỏ kênh độ sáng V", dims["Hist H-S"]],
            ["Moment màu", "trung bình, độ lệch chuẩn, độ xiên × 3 kênh HSV (H/179, S/255, V/255 → 0-1)", dims["Moment màu"]],
            ["Màu chủ đạo", f"k-means k = {P.DOMINANT_K} trên ảnh {P.DOMINANT_SIZE} × {P.DOMINANT_SIZE}; mỗi cụm (tỉ lệ, R, G, B) (L10 quét k = {', '.join(map(str, P.DOMINANT_GRID))})",
             dims["Màu chủ đạo"]],
            ["**CCV**", f"lưới L1: {P.CCV_LEVELS} mức mỗi kênh, ngưỡng liên kết {100 * P.CCV_TAU:g}% ảnh; L10 quét {', '.join(map(str, lv))} mức × "
                        f"{', '.join(f'{100 * t:g}%' for t in tau)}; **chốt 8 mức (512 màu), 0.5%**", f"{dims['CCV']}; chốt {2 * 8 ** 3}"]]
    assert selected("trad_color")["parts"] == [["ccv", {"n_levels": 8, "tau_frac": 0.005}]], "dòng CCV viết cho cấu hình chốt 8 mức, 0.5%"
    s.append({"key": "td-color-apply", "title": "Đặc trưng màu: cách nhóm áp dụng", "stack": True, "colspec": "l p{10.0cm} l", "tab_h": "0.44\\textheight",
              "src": ["L1/table_single.md"],
              "lead": f"Ảnh RGB uint8, thang **0-255**, resize {P.IMG_SIZE} × {P.IMG_SIZE}. HSV của OpenCV: H ∈ [0, 180), S, V ∈ [0, 256). Histogram chia tổng = 1; trước bộ phân lớp: z-score.",
              "table": rows,
              "bullets": ["**Khác bài giảng:** thêm Histogram H-S (bỏ kênh V, M2); cả 6 đặc trưng vào lưới L1, số bin và tham số CCV dò thêm ở L6, L10",
                          "Code: src/features/color.py; tham số: src/params.py (RGB_BINS, HSV_BINS, HS_BINS, DOMINANT_K, CCV_LEVELS, CCV_TAU, COLOR_BINS_GRID, CCV_GRID)"],
              "links": [("Pass, Zabih và Miller (1996), CCV", "https://doi.org/10.1145/244130.244148"), ("Smith (1978), HSV", "https://doi.org/10.1145/800248.807361")],
              "why": [("Vì sao Hist HSV dùng (8, 8, 8) bin?", f"L6 (số bin × bộ phân lớp): tốt nhất là {rule_row('L6')['Cấu hình mới tốt nhất']}, CV {rule_row('L6')['CV mới']}, "
                       f"chênh {rule_row('L6')['Chênh (mới - đã chốt)']} so với 8 bin: chưa quá một độ lệch chuẩn, mà số chiều gấp 8 lần, nên giữ (8, 8, 8).", "L6"),
                      ("Vì sao thêm Hist H-S, bỏ kênh V?", "M2: nhân kênh V với 0.6 thì Hist HSV + LogReg sụt mạnh, Hist H-S + LogReg gần như không sụt (bảng M2): "
                       "bỏ V để bền khi ảnh đổi độ sáng.", "M2")],
              "notes": "Bảng là sáu đặc trưng màu nhóm em cài đặt, trên ảnh RGB thang 0 đến 255; kênh H của OpenCV chỉ tới 179. "
                       "Histogram chia cho tổng, rồi z-score trước bộ phân lớp. "
                       "Điểm khác bài giảng là nhóm em thêm histogram H-S, bỏ kênh độ sáng V. "
                       "Số bin dò ở lưới L6, màu chủ đạo và CCV dò ở lưới L10; CCV cuối cùng dùng tám mức mỗi kênh, ngưỡng nửa phần trăm ảnh."})
    s.append({"key": "td-edge-idea", "title": "Đặc trưng cạnh: ý tưởng", "image": F / "idea_edge.png", "stack": True, "img_h": "0.42\\textheight",
              "bullets": ["Mặt nạ đạo hàm (Roberts, Prewitt, Sobel; Laplacian bậc hai) cho **độ lớn gradient**: sáng ở biên quả và vết thâm",
                          "Vector cạnh mô tả **hình dạng** và vị trí biên, không chứa màu",
                          "Là feature vector **giữ một phần vị trí**: mỗi phần tử tính trên một hàng hoặc một cột của ảnh"],
              "notes": "Đặc trưng màu bỏ hẳn hình dạng; mảng thứ hai, toán tử cạnh, thì ngược lại. "
                       "Roberts, Prewitt, Sobel xấp xỉ đạo hàm bậc một trên ảnh xám, Laplacian là đạo hàm bậc hai; "
                       "độ lớn gradient sáng lên ở biên quả và vết thâm, như bốn ảnh trong hình. "
                       "Đặc trưng này chỉ có hình dạng, không có màu."})
    sg = {d["Đặc trưng"]: d["KNN"] for d in single}
    c1 = {}
    for d in dicts("C1/table.md"):
        c1.setdefault(d["Toán tử"].split()[0], []).append(_f(d["Sụt σ=2"]))
    assert all(min(c1["Roberts"]) > max(c1[o]) for o in ("Prewitt", "Sobel")), "lời nói viết cho: Roberts sụt nhiều hơn Prewitt, Sobel khi thêm nhiễu (C1)"
    s.append({"key": "td-edge-apply", "title": "Đặc trưng cạnh: cách nhóm áp dụng", "stack": True, "colspec": "l p{11.2cm}",
              "table": [["Thành phần", "Cách nhóm dùng"],
                        ["Ảnh vào", f"ảnh xám (cv2 RGB → GRAY) {P.IMG_SIZE} × {P.IMG_SIZE}, thang **0-255, không chia 255**"],
                        ["Toán tử", f"cả {len(P.EDGE_OPS)} toán tử: " + ", ".join(o.capitalize() for o in P.EDGE_OPS) + "; Laplacian lấy trị tuyệt đối đạo hàm bậc hai"],
                        ["Vector", f"tổng độ lớn gradient theo {P.IMG_SIZE} hàng và {P.IMG_SIZE} cột = **{2 * P.IMG_SIZE} chiều**"],
                        ["Trước bộ phân lớp", "z-score từng chiều (trung bình, độ lệch chuẩn tính trên phần huấn luyện)"]],
              "bullets": ["Toán tử không chọn trước: cả 4 toán tử đi vào lưới L1 (L1 họ cạnh); độ nhạy nhiễu đo riêng ở C1",
                          "Code: src/features/edge.py; tham số: src/params.py (EDGE_OPS)"],
              "links": [("Roberts (1963)", "https://dspace.mit.edu/handle/1721.1/11589"), ("Prewitt (1970)", "https://openlibrary.org/books/OL5757323M"),
                        ("Sobel và Feldman (1968), không xuất bản chính thức", None),
                        ("Marr và Hildreth (1980), đạo hàm bậc hai để tìm cạnh", "https://doi.org/10.1098/rspb.1980.0020")],
              "why": [("Vì sao chọn Roberts dù Roberts nhạy nhiễu (C1)?", f"Lưới L1 (KNN): Roberts {sg['Cạnh Roberts']}, Prewitt {sg['Cạnh Prewitt']}, Sobel {sg['Cạnh Sobel']}: chênh nhỏ hơn độ lệch chuẩn, "
                       "chưa đủ cơ sở phân biệt; chọn theo điểm CV cao nhất. C1 đo độ nhạy nhiễu khi thêm nhiễu Gauss vào ảnh chấm, ảnh gốc không có nhiễu đó.", "C1-C2")],
              "notes": f"Nhóm em biến bản đồ cạnh thành vector: ảnh xám {P.IMG_SIZE} nhân {P.IMG_SIZE}, giữ thang 0 đến 255; lọc bằng toán tử, "
                       f"rồi cộng độ lớn gradient theo từng hàng và từng cột, được {2 * P.IMG_SIZE} số, mô tả dáng quả; mỗi số ứng với một hàng hoặc một cột nên vector giữ một phần vị trí. "
                       "Sau đó z-score từng chiều. Cả bốn toán tử đều vào lưới; thí nghiệm C1 cho thấy Roberts nhạy nhiễu hơn Prewitt và Sobel."})
    s.append({"key": "td-knn-idea", "title": "KNN: ý tưởng", "image": F / "idea_knn.png", "stack": True, "img_h": "0.50\\textheight",
              "bullets": ["Ảnh mới mang nhãn của **k ảnh train gần nhất** (bỏ phiếu)", "Không học tham số: chỉ lưu ảnh train, tính khoảng cách lúc dự đoán",
                          "Kết quả phụ thuộc k, độ đo khoảng cách, cách chuẩn hóa và cách bỏ phiếu"],
              "notes": "Hai loại đặc trưng trên cần một bộ phân lớp; mảng thứ ba của em là KNN. "
                       "KNN không học tham số: gặp ảnh mới thì tìm các ảnh train gần nhất và lấy nhãn theo bỏ phiếu. "
                       "Bốn thứ phải chọn là số láng giềng, độ đo, cách chuẩn hóa và cách bỏ phiếu."})
    # ---- KNN: kiểm tra từng yếu tố (P1-P4), kết quả đầy đủ ở phụ lục
    allk = {d["k"]: d for d in dicts("P1/table_all_k.md")}
    hsv = next(c for c in allk["1"] if c.startswith("Hist HSV"))
    best_k = {d["Đặc trưng"]: d["k tốt nhất theo CV"] for d in dicts("P1/table.md")}
    assert set(best_k.values()) == {"1"}, "chữ viết cho: k = 1 tốt nhất ở cả ba đặc trưng (P1)"
    p3 = {d["Đặc trưng"]: d for d in dicts("P3/table.md") if d["k"] == "5"}
    sd_p3 = [float(d[c].split(" ± ")[1]) for d in p3.values() for c in ("Macro-F1 uniform", "Macro-F1 distance")]
    gap_p3 = [_f(d["Macro-F1 distance"]) - _f(d["Macro-F1 uniform"]) for d in p3.values()]
    assert all(0 <= g < min(sd_p3) for g in gap_p3), "chữ viết cho: ưu tiên điểm gần nhỉnh hơn, nhưng nhỏ hơn độ lệch chuẩn (P3, k = 5)"
    agree = {d["Đặc trưng"]: d["Đã chuẩn hóa đơn vị: cùng tập 10 láng giềng"] for d in dicts("P2/table_rank_agreement.md")}
    assert set(agree.values()) == {"100.0%"}, "chữ viết cho: trên vector đơn vị, Euclidean và cosine cùng 10 láng giềng ở mọi ảnh"
    p2 = dicts("P2/table.md")
    f2 = [c for c in p2[0] if c not in ("Độ đo", "Chuẩn hóa")]
    win = {max((d for d in p2 if d[f][0].isdigit()), key=lambda d: _f(d[f]))["Độ đo"] for f in f2}
    assert len(win) > 1, "chữ viết cho: không độ đo nào thắng ở mọi đặc trưng (P2)"
    p4 = {d["Đặc trưng"]: d for d in dicts("P4/table.md")}
    assert all(d["kd_tree: kết quả trùng brute"] == d["ball_tree: kết quả trùng brute"] == "có" for d in p4.values()), "chữ viết cho: cây cho cùng kết quả với brute"
    hog = next(d for f, d in p4.items() if f.startswith("HOG"))
    assert float(hog["kd_tree: dự đoán 420 ảnh (ms)"]) > 10 * float(hog["brute: dự đoán 420 ảnh (ms)"]), "chữ viết cho: ở 3780 chiều cây chậm hơn brute nhiều lần"
    l1 = j("L1/metrics.json")
    nk = Counter(r["feature"] for r in l1 if r["clf"] == "knn" and r["family"] != "ghép")
    scal = {("euclidean", "standard"): "z-score + Euclidean", ("manhattan", "standard"): "z-score + Manhattan", ("euclidean", "unit"): "vector đơn vị + Euclidean",
            ("euclidean", "hellinger"): "Hellinger (chỉ histogram)"}
    s.append({"key": "td-knn-apply", "title": "KNN: cách nhóm áp dụng", "stack": True, "colspec": "l p{5.4cm} p{7.6cm}", "tab_h": "0.56\\textheight",
              "src": ["L1/metrics.json", "P1/table_all_k.md", "P1/table.md", "P2/table.md", "P2/table_rank_agreement.md", "P3/table.md", "P4/table.md"],
              "table": [["Yếu tố", "Các mức trong lưới L1 (mọi tổ hợp)", "Kiểm tra riêng (macro-F1 5-fold CV)"],
                        ["Số láng giềng k", ", ".join(map(str, P.KNN_K)),
                         f"**P1:** k = 1 cao nhất ở cả 3 đặc trưng; Hist HSV: k = 1 {_f(allk['1'][hsv]):.4f}, k = 5 (số lớp + 1) {_f(allk['5'][hsv]):.4f}"],
                        ["Chuẩn hóa + độ đo", "; ".join(scal[x] for x in P.KNN_SCALINGS),
                         f"**P2:** không cách nào thắng ở mọi đặc trưng; trên vector đơn vị, Euclidean và cosine cùng 10 láng giềng ở {agree[f2[0]]} ảnh"],
                        ["Cách bình chọn", "số đông; ưu tiên điểm gần (trọng số 1 / khoảng cách)", "**P3** (k = 5): ưu tiên điểm gần nhỉnh hơn, chênh nhỏ hơn độ lệch chuẩn"],
                        ["Tìm láng giềng", f"tìm trực tiếp trên mọi ảnh train ({P.KNN_DEFAULT['algorithm']})",
                         f"**P4:** K-D Tree, Ball Tree cùng kết quả; với HOG chậm hơn: {hog['kd_tree: dự đoán 420 ảnh (ms)']} ms so với {hog['brute: dự đoán 420 ảnh (ms)']} ms"],
                        ["Số cấu hình", f"{min(nk.values())} đến {max(nk.values())} mỗi đặc trưng, {P.N_FOLDS}-fold CV trên train + val", "L1"]],
              "bullets": ["**Ngoài bài giảng:** khoảng cách Hellinger (Euclidean trên căn bậc hai của histogram); K-D Tree, Ball Tree (chỉ đo ở P4)",
                          "Code: src/models/traditional.py, src/experiments/chung/grid.py; tham số: src/params.py (KNN_K, KNN_SCALINGS, KNN_WEIGHTS, KNN_DEFAULT)"],
              "links": [("Cover và Hart (1967), KNN", "https://doi.org/10.1109/TIT.1967.1053964"),
                        ("Arandjelović và Zisserman (2012), Hellinger", "https://doi.org/10.1109/CVPR.2012.6248018"),
                        ("Bentley (1975), K-D Tree", "https://doi.org/10.1145/361002.361007"), ("Omohundro (1989), Ball Tree", None)],
              "why": [("Vì sao k nhỏ lại tốt, trái với nhận xét k nhỏ nhạy nhiễu?", "Các lớp tách nhau rõ, và mỗi quả được chụp nhiều mặt, nên láng giềng gần nhất thường là ảnh khác "
                       "của chính quả đó. Với quả chưa từng thấy, k tốt nhất có thể khác.", "P1-P3"),
                      ("Cây tìm kiếm có bao giờ nhanh hơn?", "P4 phụ: với đặc trưng 9 chiều và tập tham chiếu nhân bản tới 8400 điểm trở lên thì K-D Tree nhanh hơn brute; "
                       "đặc trưng của nhóm có hàng trăm đến hàng nghìn chiều và chỉ 2100 ảnh, nên không có lợi.", "P4-P6")],
              "notes": "Nhóm em không chọn sẵn k hay độ đo theo kinh nghiệm: mọi yếu tố đều vào lưới L1, chấm bằng cross-validation. "
                       "Cột cuối là bốn thí nghiệm kiểm tra riêng từng yếu tố. P1: k bằng 1 cao nhất ở cả ba đặc trưng, hơn quy tắc k bằng số lớp cộng một. "
                       "P2: không độ đo nào thắng ở mọi đặc trưng; trên vector đơn vị, Euclidean và cosine cho cùng láng giềng, nên bỏ cosine. "
                       "P3: ưu tiên điểm gần chỉ nhỉnh hơn trong một độ lệch chuẩn. P4: cây tìm kiếm cho cùng kết quả nhưng chậm hơn, nên tìm trực tiếp. "
                       "Ngoài bài giảng có khoảng cách Hellinger và hai cấu trúc cây."})
    s.append({"key": "td-segment-idea", "title": "Phân đoạn (tách nền): ý tưởng", "image": F / "idea_segment.png", "stack": True, "img_h": "0.44\\textheight",
              "bullets": ["Phân đoạn bằng ngưỡng: điểm ảnh một phía ngưỡng là quả, phía kia là nền",
                          "Ngưỡng cố định, Otsu (tự chọn ngưỡng), ngưỡng thích nghi (ngưỡng theo vùng lân cận), k-means màu (gom 2 cụm)",
                          "Trên ảnh xám, vỏ vàng sáng gần bằng nền sáng: ngưỡng cắt mất một phần quả (cột 3, 4)"],
              "notes": "Mảng cuối là phân đoạn. Đặc trưng màu chứa cả màu nền, nên nhóm em cần tách quả khỏi nền: "
                       "chọn một ngưỡng, điểm ảnh một phía là quả, phía kia là nền. "
                       "Trên ảnh xám, vỏ vàng sáng gần bằng nền, nên cả ngưỡng cố định lẫn Otsu đều cắt mất một phần quả. "
                       "Cột cuối là cách nhóm em dùng."})
    sg = P.SEGMENT
    s.append({"key": "td-segment-apply", "title": "Phân đoạn: cách nhóm áp dụng", "stack": True, "colspec": "l p{11.0cm}",
              "table": [["Bước", "Cách nhóm dùng"],
                        ["Ảnh vào", f"RGB {P.IMG_SIZE} × {P.IMG_SIZE}, làm mờ Gauss 5 × 5, đổi sang Lab"],
                        ["Màu nền", f"trung vị màu Lab của viền ảnh rộng {sg['border_ring']} px (quả nằm giữa ảnh)"],
                        ["Ảnh khoảng cách", "khoảng cách Euclidean của từng điểm ảnh tới màu nền, co về 0-255"],
                        ["Ngưỡng", "**Otsu** trên ảnh khoảng cách (không phải trên ảnh xám)"],
                        ["**Hậu xử lý** (nhóm thêm)", "đóng rồi mở hình thái (ellipse 5 × 5), giữ vùng liên thông lớn nhất, lấp lỗ"],
                        ["So với", f"ngưỡng cố định T = {sg['global_t']}; Otsu ảnh xám; ngưỡng thích nghi ({sg['adaptive_block']} × {sg['adaptive_block']}, c = {sg['adaptive_c']}); "
                                   f"k-means Lab k = {sg['kmeans_k']} (S1)"]],
              "bullets": ["Dùng vào 2 việc: kiểm tra mô hình nhìn quả hay nền (S2); làm một yếu tố của lưới (L5: nền phẳng, cắt khung bao)",
                          "Code: src/core/segmentation.py; tham số: src/params.py (SEGMENT)"],
              "links": [("Otsu (1979)", "https://doi.org/10.1109/TSMC.1979.4310076"), ("Gonzalez và Woods, Digital Image Processing: Lab, hình thái học", None)],
              "why": [("Vì sao Otsu trên khoảng cách màu mà không trên ảnh xám?", "S1 (400 ảnh, không có nhãn mask): ít mảnh rời và ít lỗ thủng nhất trong 5 cách; "
                       "ngưỡng trên ảnh xám cắt nhầm vỏ sáng màu thành nền.", "S1"),
                      ("Vì sao thêm hậu xử lý?", "S1: sau hậu xử lý, mask còn đúng một mảnh và không còn lỗ thủng; mask liền là điều kiện để S2 tách được vùng quả và vùng nền.", "S1")],
              "notes": "Nhóm em dựa vào màu thay cho độ sáng. Màu nền là trung vị màu Lab trên viền ảnh, vì quả luôn nằm giữa. "
                       "Khoảng cách màu tới màu nền cho một ảnh mới, quả sáng, nền tối; rồi dùng Otsu chọn ngưỡng. "
                       "Ngoài bài giảng là bước hậu xử lý nhóm em thêm, để mask liền một khối. Mask này dùng cho S2 và lưới L5.",
              "handoff": f"Tiếp theo, bạn {PRESENTERS['quocduy']} trình bày HOG, Logistic Regression, ghép đặc trưng và cách nhóm chọn mô hình."})
    for x in s:
        x.update(who=ME)
    return s


def experiments():
    """Đặc trưng màu và cạnh (L1, L6, L10, test, lỗi), phân đoạn (S1, S2 kèm L5). KNN (P1-P4) nằm ở slide áp dụng KNN."""
    s = []
    # ---- màu và cạnh: lưới L1
    rows = table("L1/table_single.md", ["Đặc trưng", "Số chiều", "Số cấu hình", "KNN", "LogReg"], keep=lambda d: d["Họ"] in ("màu", "cạnh"))
    fam = {d["Đặc trưng"]: d["Họ"] for d in dicts("L1/table_single.md")}
    top = max((float(c.split(" ±")[0]), r[0], i) for r in rows[1:] if fam[r[0]] == "màu" for i, c in enumerate(r) if i >= 3)   # ô màu cao nhất của L1 (trước L10)
    se = selected("trad_edge")
    marks = {top[1:], (l1_record("trad_edge")["feature"], 3)}
    rows = [rows[0]] + [[f"**{c}**" if (r[0], i) in marks else c for i, c in enumerate(r)] for r in rows[1:]]
    n_cfg = sum(int(r[2]) for r in rows[1:])
    knn_best = {}
    for r in j("L1/metrics.json"):
        if r["family"] in ("màu", "cạnh") and r["clf"] == "knn" and r["macro_f1"] > knn_best.get(r["feature"], {"macro_f1": -1})["macro_f1"]:
            knn_best[r["feature"]] = r
    k1 = sum(r["cfg"]["cparams"]["n_neighbors"] == 1 for r in knn_best.values())
    fac = {d["Yếu tố"]: d for d in dicts("L1/table_factors.md")}
    oof = j("select_traditional/trad_fusion/metrics.json")["confusion_matrix"]; n_dev = sum(map(sum, oof))
    kk = [fac[f"Số láng giềng k={k} so với k=1"]["B tốt hơn"] for k in (3, 5, 7, 9)]
    man, unit, vote = fac["Độ đo KNN (z-score)"], fac["Chuẩn hóa cho KNN, đặc trưng đơn"], fac["Cách bình chọn KNN"]
    l1top = next(d for d in dicts("L1/table_single.md") if d["Đặc trưng"] == top[1])
    single = {d["Đặc trưng"]: d for d in dicts("L1/table_single.md")}
    knn3 = [_f(single[f"Cạnh {o}"]["KNN"]) for o in ("Roberts", "Prewitt", "Sobel")]
    knn4 = {k: _f(d["KNN"]) for k, d in single.items() if d["Họ"] == "cạnh"}
    assert min(knn4, key=knn4.get) == "Cạnh Laplacian", "lời nói viết cho: ở cột KNN, Laplacian thấp nhất trong bốn toán tử"
    assert max(knn3) - min(knn3) < se["cv_macro_f1_std"], "lời nói viết cho trường hợp ba toán tử chênh nhỏ hơn độ lệch chuẩn"
    assert all(_f(single[k]["KNN"]) > _f(single[k]["LogReg"]) for k in knn4), "lời nói viết cho: với vector cạnh, KNN hơn LogReg"
    assert se["cparams"] == {"n_neighbors": 1, "metric": "manhattan", "weights": "distance"}, "lý giải viết cho Cạnh Roberts + KNN k=1, Manhattan"
    ks = next(d for d in dicts("L1/table_knn_scale.md") if d["Đặc trưng"] == "Cạnh Roberts")
    s.append({"key": "td-color-dev", "title": "4.3 Màu và cạnh: chọn cấu hình trên dev (L1)", "stack": True, "tab_h": "0.50\\textheight",
              "src": ["L1/table_single.md", "select_traditional/selected.json"],
              "lead": f"Macro-F1 (trung bình ± độ lệch chuẩn qua {P.N_FOLDS} fold, {n_dev} ảnh train + val) của cấu hình tốt nhất mỗi bộ phân lớp; {n_cfg} cấu hình "
                      f"(L1 họ màu và L1 họ cạnh). KNN tốt nhất ở k = 1 với {k1}/{len(knn_best)} đặc trưng.",
              "table": rows,
              "bullets": [f"**Màu** sau L1: {top[1]} + LogReg, {l1top['LogReg']}; KNN thắng ở đặc trưng ít chiều (moment, màu chủ đạo); L6, L10 dò thêm ở trang sau",
                          f"**Cạnh:** {se['name']}, **{f4(se['cv_macro_f1'])} ± {f4(se['cv_macro_f1_std'])}**; Roberts, Prewitt, Sobel chênh nhỏ hơn độ lệch chuẩn"],
              "why": [("Vì sao KNN dùng k = 1?", f"L1, so từng cặp cấu hình chỉ khác k: k = 3, 5, 7, 9 kém k = 1 ở {kk[0]} đến {kk[-1]} số cặp. "
                       "Điều kiện: mỗi quả chụp nhiều mặt nên láng giềng gần nhất thường là ảnh khác của chính quả đó.", "L1-factors"),
                      ("Vì sao Manhattan trên z-score?", f"Manhattan hơn Euclidean (cùng z-score) ở {man['A tốt hơn']} số cặp, trung bình {man['Chênh macro-F1 trung bình (A - B)']}; "
                       f"riêng Cạnh Roberts với KNN: {ks['z-score, Euclidean']} lên {ks['z-score, Manhattan']}; z-score hơn vector đơn vị ở {unit['B tốt hơn']} số cặp.", "L1-factors"),
                      ("Vì sao ưu tiên điểm gần?", f"Hơn bình chọn số đông ở {vote['A tốt hơn']} số cặp, kém ở {vote['B tốt hơn']} (k = 1 thì hai cách trùng nhau).", "L1-factors")],
              "notes": f"Sang phần thực nghiệm của em. Bảng là lưới L1 cho họ màu và họ cạnh: mỗi ô là cấu hình tốt nhất của một cặp đặc trưng và bộ phân lớp, lấy trong {n_cfg} cấu hình, "
                       "chấm bằng cross-validation trên train cộng val. "
                       f"Với màu, KNN thắng ở đặc trưng ít chiều, còn tốt nhất là histogram HSV với Logistic Regression, đạt {l1top['LogReg'].split(' ±')[0]}. "
                       f"Với cạnh, KNN thắng rõ, Roberts đứng đầu với {f4(se['cv_macro_f1'])}; nhưng Roberts, Prewitt, Sobel chênh nhỏ hơn độ lệch chuẩn, "
                       f"nên em không nói Roberts tốt hơn, nó chỉ có điểm CV cao nhất. Laplacian thấp nhất."})
    # ---- đặc trưng màu: L6, L10 và quyết định thay
    r6 = rule_row("L6")
    r10 = {d["Mô hình"]: d for d in dicts("L10/table_rule.md")}
    rc, rf = r10["trad_color"], r10["trad_fusion"]
    sd_old = rc["CV đã chốt"].split(" ± ")[1]
    gain, sd_f = float(rc["Chênh (mới - đã chốt)"]), float(sd_old)
    assert rc["Quyết định"] == "thay" and 0 < gain - sd_f < 0.001, "chữ viết cho: L10 thay trad_color, vượt ngưỡng một ĐLC rất sát"
    assert r6["Quyết định"].startswith("giữ") and rf["Quyết định"].startswith("giữ"), "chữ viết cho: L6 và L10 (ghép) giữ"
    sel = selected("trad_color")
    assert sel["replaced_by"] == "L10" and sel["name"] == rc["Cấu hình mới tốt nhất"]
    s.append({"key": "td-color-rule", "title": "4.3 Đặc trưng màu: lưới bổ sung L6, L10 và quyết định thay", "stack": True, "tab_h": "0.30\\textheight",
              "colspec": "l p{6.4cm} l l l",
              "src": ["L6/table_rule.md", "L10/table_rule.md"],
              "lead": f"Quy tắc ghi **trước khi chạy**: chỉ thay cấu hình đã chốt khi cấu hình mới hơn nó **quá 1 độ lệch chuẩn (ĐLC)** CV. "
                      f"Cấu hình chọn ở L1: {rc['Cấu hình đã chốt']}, {rc['CV đã chốt']}.",
              "table": [["Lưới", "Cấu hình mới tốt nhất", "CV mới", "Chênh", "Quyết định"],
                        ["L6: số bin", r6["Cấu hình mới tốt nhất"], r6["CV mới"], r6["Chênh (mới - đã chốt)"], r6["Quyết định"].split()[0]],
                        ["L10: màu chủ đạo, CCV", f"**{rc['Cấu hình mới tốt nhất']}**", rc["CV mới"], f"**{rc['Chênh (mới - đã chốt)']}**", f"**{rc['Quyết định']}**"],
                        ["L10, cho mô hình ghép", rf["Cấu hình mới tốt nhất"], rf["CV mới"], rf["Chênh (mới - đã chốt)"], rf["Quyết định"].split()[0]]],
              "bullets": [f"L10: {rc['Chênh (mới - đã chốt)']} so với ĐLC {sd_old}: **vượt ngưỡng rất sát**, theo quy tắc thì thay; mô hình màu cuối là CCV",
                          f"**Quyết định sát ngưỡng:** phần vượt ngưỡng chỉ {gain - sd_f:.4f} ({gain:.4f} so với {sd_old}); hai cấu hình này tính trên WSL và trên Windows cho cùng số",
                          "L6: 16 × 16 × 16 bin hơn chưa tới 1 ĐLC, số chiều gấp 8 → giữ 8 bin; L10 với mô hình ghép: CCV + HOG kém → giữ Hist H-S + HOG"],
              "why": [("M5 nói CCV không tốt hơn histogram, sao giờ lại chọn CCV?", "M5 chỉ thử CCV 64 màu với bộ phân lớp cố định; L10 dò mức lượng tử và ngưỡng, "
                       "CCV 512 màu mới vượt Hist HSV. Kết luận của M5 đúng ở mức 64 màu.", "L10"),
                      ("Sao không bỏ quy tắc khi thấy sát ngưỡng?", "Quy tắc ghi trước khi chạy; đổi quy tắc sau khi thấy số là chọn theo kết quả. "
                       "Nhóm em giữ quy tắc và nói rõ quyết định này mong manh.", "L10"),
                      ("Chạy trên máy khác thì số có đổi không?", "Hai cấu hình của L10 tính trên WSL và trên Windows cho cùng số. Riêng vector cạnh + LogReg (C1, L1 họ cạnh) "
                       "lệch giữa các lần chạy tới chữ số thập phân thứ ba; số của C1 và L1 họ cạnh tính trên WSL, bảng chốt cấu hình truyền thống tính trên Windows.", None)],
              "notes": "L1 chỉ thử một bộ tham số mỗi đặc trưng màu, nên em chạy thêm L6 dò số bin, và L10 dò màu chủ đạo và CCV. "
                       "Quy tắc ghi trước khi chạy: chỉ thay khi hơn quá một độ lệch chuẩn CV. L6 hơn chưa tới một độ lệch chuẩn, nên giữ tám bin. "
                       f"L10 cho CCV tám mức hơn {rc['Chênh (mới - đã chốt)']}, trong khi độ lệch chuẩn là {sd_old}: chỉ vượt ngưỡng {gain - sd_f:.4f}. "
                       "Đây là quyết định sát ngưỡng; hai cấu hình này tính trên WSL và trên Windows cho cùng số. "
                       "Nhóm em theo quy tắc và thay sang CCV."})
    # ---- đặc trưng màu: test và lỗi
    tc = fin("trad_color")
    e = errors("trad_color")
    assert len(e) == 1 == tc["n_errors"], "chữ viết cho: mô hình màu sai đúng 1 ảnh test"
    r = e[0]
    with open(R / "final" / "errors.csv", encoding="utf-8") as fh:
        n_same = sum(x["path"] == r["path"] for x in csv.DictReader(fh))
    assert n_same == 1, "chữ viết cho: chỉ mô hình màu sai ảnh này"
    t, pd_ = r["true"].split()[0], r["pred"].split()[0]
    s.append({"key": "td-color-errors", "title": "4.3 Đặc trưng màu: đánh giá trên test và phân tích lỗi", "image": F / "errors_trad_color.png", "ratio": 0.34,
              "src": ["final/trad_color/metrics.json", "final/errors.csv"], "lead": test_lead("trad_color"),
              "bullets": [f"**1 ảnh sai:** {err_name(r)} ({t} → {pd_}, xác suất {f4(float(r['prob_pred']))})",
                          "Vỏ vàng ngả xanh, rải đốm nâu nhỏ, một vết thâm ở đầu quả; nền xám sáng",
                          "Mô hình khá chắc mà vẫn sai: CCV chỉ có màu và độ liền của màu, không có dáng quả",
                          f"{N_MODELS - 1} mô hình còn lại đoán đúng ảnh này, kể cả HOG và mô hình ghép màu + HOG"],
              "notes": f"Học lại cấu hình CCV trên train cộng val rồi chấm test: đúng {n_test('trad_color') - tc['n_errors']} trên {n_test('trad_color')} ảnh, "
                       f"macro-F1 {f4(tc['macro_f1'])}. Ảnh sai duy nhất là một ảnh {t} bị đoán thành {pd_}, xác suất {f4(float(r['prob_pred']))}: "
                       "vỏ vàng ngả xanh, nhiều đốm nâu nhỏ, một vết thâm ở đầu quả, nền xám sáng. Mô hình khá chắc mà vẫn sai, vì CCV không biết dáng quả. "
                       "Năm mô hình còn lại đều đoán đúng ảnh này: thông tin hình dạng bù được chỗ màu thiếu."})
    # ---- đặc trưng cạnh: test và lỗi
    e = errors("trad_edge")
    trad = ("trad_color", "trad_edge", "trad_hog", "trad_fusion")
    assert max(trad, key=lambda m: fin(m)["n_errors"]) == "trad_edge" and all(float(x["prob_pred"]) == 1 for x in e), "chữ viết cho: cạnh sai nhiều nhất trong 4 mô hình truyền thống; KNN k=1 xác suất 1"
    n_sagor = sum(x["true"] == "Sagor Kola" for x in e)
    assert n_sagor > len(e) / 2, "chữ viết cho: lỗi của vector cạnh dồn vào lớp Sagor"
    s.append({"key": "td-edge-errors", "title": "4.3 Đặc trưng cạnh: đánh giá trên test và phân tích lỗi", "image": F / "errors_trad_edge.png", "ratio": 0.36,
              "src": ["final/trad_edge/metrics.json", "final/errors.csv"], "lead": test_lead("trad_edge"),
              "bullets": [f"**{len(e)} ảnh sai**, {n_sagor} ảnh là Sagor Kola (lớp có quả chiếm diện tích ảnh lớn nhất)",
                          "Cặp nhầm: " + ", ".join(f"{p} {n}" for p, n in err_pairs("trad_edge")),
                          "KNN k = 1: xác suất luôn bằng 1, không có độ tự tin để xếp lỗi",
                          "Vector cạnh chỉ mô tả biên và hình dạng, không có thông tin màu"],
              "notes": f"Vector cạnh đúng {n_test('trad_edge') - fin('trad_edge')['n_errors']} trên {n_test('trad_edge')} ảnh test, macro-F1 {f4(fin('trad_edge')['macro_f1'])}, cùng thứ tự với CV. "
                       f"Nó sai {len(e)} ảnh, nhiều nhất trong bốn mô hình truyền thống, và {n_sagor} ảnh trong đó là Sagor Kola bị đoán thành Bangla hoặc Champa. "
                       "Vector cạnh chỉ có dáng quả; khi quả Sagor có dáng gần quả Bangla hay Champa thì nó không còn gì để phân biệt. "
                       "KNN k bằng 1 không có xác suất để xếp lỗi; đủ mọi ảnh sai có ở phụ lục. "
                       "Vì vậy vector cạnh không nên dùng một mình; ở phần ghép đặc trưng, bạn Quốc Duy sẽ cho thấy ghép màu với HOG tốt hơn ghép màu với vector cạnh."})
    # ---- phân đoạn: S1
    s1 = dicts("S1/table.md")
    best = min(s1[:-1], key=lambda d: (float(d["Số mảnh rời (trung bình)"]), float(d["Tỉ lệ lỗ thủng trong vật"])))
    assert best["Phương pháp"] == "Otsu trên khoảng cách màu tới nền" and s1[-1]["Số mảnh rời (trung bình)"] == "1.0", "chữ viết cho kết quả S1 hiện tại"
    s.append({"key": "td-segment-dev", "title": "4.3 Phân đoạn: so các cách tách nền (S1)", "stack": True, "tab_h": "0.34\\textheight", "img_h": "0.24\\textheight",
              "colspec": "l l l l l l", "src": ["S1/table.md"],
              "lead": "400 ảnh (100 ảnh mỗi lớp). Không có nhãn mask, nên đo chỉ số không cần nhãn: mask tốt thì ít mảnh rời, ít lỗ thủng. "
                      "Hình: ảnh gốc và mask của 6 cách, theo thứ tự hàng của bảng.",
              "table": [["Phương pháp", "Mảnh rời TB", "Trung vị", "Lỗ thủng", "Diện tích vật", "IoU với mask chọn"]] +
                       [[("**" + d["Phương pháp"] + "**" if d is s1[-1] else d["Phương pháp"]), d["Số mảnh rời (trung bình)"], d["Số mảnh rời (trung vị)"],
                         _pct(d["Tỉ lệ lỗ thủng trong vật"]), _pct(d["Tỉ lệ diện tích vật"]), _pct(d["IoU với phương pháp được chọn"])] for d in s1],
              "image": crop("S1_segmentation", (0, 97, 1617, 311)),
              "bullets": [],
              "notes": "Thí nghiệm S1 so các cách tách nền trên bốn trăm ảnh. Không có nhãn mask, nên em đo số mảnh rời và tỉ lệ lỗ thủng. "
                       "Ngưỡng cố định và ngưỡng thích nghi cho mask vụn, mười mấy mảnh mỗi ảnh. "
                       "Otsu trên khoảng cách màu tới nền ít mảnh và ít lỗ thủng nhất trong năm cách, ngang k-means về số mảnh. "
                       "Thêm hậu xử lý thì mask còn đúng một mảnh, không lỗ thủng; đây là mask dùng cho S2 và L5."})
    # ---- phân đoạn: S2 (kèm L5)
    s2 = j("S2/metrics.json")
    cfgs = [(next(k.split("|")[0] for k in s2 if mark in k), name) for mark, name in
            (("[màu]", "Hist HSV + LogReg (màu, trước L10)"), ("HOG 64×128 + LogReg", "HOG + LogReg"), ("[truyền thống tốt nhất]", "Hist H-S + HOG + LogReg (ghép)"))]
    areas = ("Toàn ảnh", "Chỉ vùng chuối", "Chỉ vùng nền")
    mf = lambda k, a: s2[f"{k}|{a}"]["macro_f1"]
    sds = [s2[f"{k}|{a}"]["macro_f1_std"] for k, _ in cfgs for a in areas]
    (kc, _), (kh, _), (kf, _) = cfgs
    assert kc.startswith("Hist HSV"), "S2 chạy với Hist HSV, cấu hình màu trước L10"
    assert mf(kc, "Chỉ vùng chuối") > mf(kc, "Chỉ vùng nền") and all(mf(k, "Chỉ vùng nền") > mf(k, "Chỉ vùng chuối") for k in (kh, kf)), \
        "lời nói viết cho: màu thì vùng chuối hơn vùng nền; HOG và ghép thì ngược lại"
    bg = [mf(k, "Chỉ vùng nền") for k, _ in cfgs]
    l5 = {d["Vùng ảnh"]: d for d in dicts("L5/table.md")}
    assert float(l5["Nền phẳng"]["Macro-F1 test nền hoán đổi"]) > 2 * float(l5["Toàn ảnh"]["Macro-F1 test nền hoán đổi"]), "lời nói viết cho: nền phẳng bền hơn nhiều"
    assert rule_row("L5")["Quyết định"].startswith("giữ")
    s.append({"key": "td-background", "title": "4.3 Phân đoạn: mô hình nhìn quả hay nhìn nền? (S2, L5)", "stack": True, "tab_h": "0.30\\textheight",   # biểu đồ và ví dụ ở phụ lục S2
              "src": ["S2/metrics.json", "L5/table.md"],
              "lead": f"Macro-F1 {P.N_FOLDS}-fold CV khi rút đặc trưng trên từng vùng ảnh; giữ cấu hình, chỉ đổi vùng. Mask: Otsu trên khoảng cách màu + **hậu xử lý do nhóm thêm**. "
                      f"Ảnh chỉ nền: xóa quả bằng inpainting Telea {ref('Telea')} (ngoài bài giảng). "
                      f"Độ lệch chuẩn qua các fold từ {f4(min(sds))} đến {f4(max(sds))}.",
              "table": [["Cấu hình", "Toàn ảnh", "Chỉ vùng chuối", "Chỉ vùng nền"]] + [[name, *(f4(mf(k, a)) for a in areas)] for k, name in cfgs],
              "bullets": [f"Chỉ nhìn nền vẫn đạt {f4(min(bg))} đến {f4(max(bg))}: **dữ liệu thiên lệch theo bối cảnh chụp** (mỗi giống có nền và cỡ quả riêng)",
                          f"**L5** (tách nền trong lưới): nền phẳng CV {l5['Nền phẳng']['Macro-F1 5-fold CV']}, chưa hơn {l5['Toàn ảnh']['Macro-F1 5-fold CV']} → giữ ảnh gốc; "
                          f"nhưng trên test nền hoán đổi: nền phẳng {l5['Nền phẳng']['Macro-F1 test nền hoán đổi']}, ảnh gốc {l5['Toàn ảnh']['Macro-F1 test nền hoán đổi']}",
                          "Biểu đồ và ví dụ ba phiên bản ảnh: {PL:S2}"],
              "why": [("Sao S2 dùng Hist HSV mà không dùng CCV đã chốt?", "S2 chạy trước lưới L10, khi cấu hình màu còn là Hist HSV + LogReg; "
                       "kết luận về thiên lệch nền không phụ thuộc đặc trưng màu cụ thể, vì HOG và mô hình ghép còn dựa vào nền nhiều hơn.", "S2"),
                      ("Tách nền rồi kết quả tăng hay giảm?", "S2: chỉ vùng chuối thấp hơn toàn ảnh, vì mô hình đang dùng cả thông tin nền. "
                       f"L5 chọn lại đặc trưng và bộ phân lớp trên ảnh đã tách nền: tốt nhất CV {rule_row('L5')['CV mới']}, vẫn thấp hơn {rule_row('L5')['CV đã chốt']}; "
                       f"cắt khung bao mà giữ nền chỉ đạt {l5['Cắt theo khung bao, giữ nền']['Macro-F1 test nền hoán đổi']} trên test nền hoán đổi.", "L5")],
              "notes": "Em tự thiết kế thí nghiệm S2 để xem mô hình nhìn quả hay nhìn nền: giữ cấu hình, chỉ đổi vùng ảnh, dùng mask vừa nói. "
                       "Ảnh chỉ nền xóa quả bằng inpainting Telea, ngoài bài giảng. "
                       "S2 chạy trước L10, nên dòng màu là histogram HSV. "
                       f"Dòng này chỉ nhìn quả đạt {f4(mf(kc, 'Chỉ vùng chuối'))}, chỉ nhìn nền vẫn đạt {f4(mf(kc, 'Chỉ vùng nền'))}. "
                       "Với HOG và mô hình ghép, chỉ nhìn nền còn cao hơn chỉ nhìn quả: mỗi giống được chụp với nền và cỡ quả riêng, và mô hình học cả điều đó. "
                       "Lưới L5 chọn lại cấu hình trên ảnh đã tách nền: CV không hơn, nhưng khi nền bị hoán đổi thì bền hơn nhiều.",
              "handoff": f"Phần thực nghiệm tiếp theo là HOG, ghép đặc trưng và cách chọn mô hình, do bạn {PRESENTERS['quocduy']} trình bày."})
    for x in s:
        x.update(who=ME)
    return s

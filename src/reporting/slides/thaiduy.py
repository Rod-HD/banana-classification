"""Slide phần riêng của Nguyễn Thái Duy (kế hoạch v2 mục C.2, trang 17-23 và 41-48): vector cạnh, HOG, Logistic Regression và Linear SVM,
ghép đặc trưng, tách nền. Mỗi hàm trả danh sách slide của một khối liền nhau; build.PARTS ghép theo thứ tự."""
from __future__ import annotations

from ... import params as P
from .helpers import (crop, num, F, PRESENTERS, R, dicts, err_name, err_pairs, errors, f4, fin, j, l1_record, n_test, selected, table, test_card, test_rows)

ME = "thaiduy"


def methods():
    """Trang 17-23: cạnh, HOG, bộ phân lớp tuyến tính và ghép đặc trưng, tách nền."""
    s = []
    L1 = j("L1/summary.json")
    s.append({"key": "td-edge-idea", "title": "Đặc trưng cạnh: ý tưởng", "sec": 20, "image": F / "idea_edge.png", "stack": True, "img_h": "0.42\\textheight",
              "bullets": ["Mặt nạ đạo hàm (Roberts, Prewitt, Sobel; Laplacian bậc hai) cho **độ lớn gradient**: sáng ở biên quả và vết thâm",
                          "Vector cạnh mô tả **hình dạng** và vị trí biên, không chứa màu",
                          "Là feature vector **giữ một phần vị trí**: mỗi phần tử tính trên một hàng hoặc một cột của ảnh"],
              "notes": "Đặc trưng cạnh dựa trên đạo hàm của ảnh xám. Các mặt nạ Roberts, Prewitt, Sobel xấp xỉ đạo hàm bậc một, còn Laplacian là đạo hàm bậc hai; "
                       "độ lớn gradient sáng lên ở biên quả và ở các vết thâm, như bốn ảnh trong hình. "
                       "Đặc trưng này chỉ mô tả hình dạng và vị trí biên, hoàn toàn không có màu, nên bổ sung cho đặc trưng màu."})
    sg = {d["Đặc trưng"]: d["KNN"] for d in dicts("L1/table_single.md")}
    dims = {d["Đặc trưng"]: d["Số chiều"] for d in dicts("L1/table_single.md")}
    s.append({"key": "td-edge-apply", "title": "Đặc trưng cạnh: cách nhóm áp dụng", "sec": 25, "stack": True, "colspec": "l p{11.2cm}",
              "table": [["Thành phần", "Cách nhóm dùng"],
                        ["Ảnh vào", f"ảnh xám (cv2 RGB → GRAY) {P.IMG_SIZE} × {P.IMG_SIZE}, thang **0-255, không chia 255**"],
                        ["Toán tử", f"cả {len(P.EDGE_OPS)} toán tử: " + ", ".join(o.capitalize() for o in P.EDGE_OPS) + "; Laplacian lấy trị tuyệt đối đạo hàm bậc hai"],
                        ["Vector", f"tổng độ lớn gradient theo {P.IMG_SIZE} hàng và {P.IMG_SIZE} cột = **{2 * P.IMG_SIZE} chiều**"],
                        ["Trước bộ phân lớp", "z-score từng chiều (trung bình, độ lệch chuẩn tính trên phần huấn luyện)"]],
              "bullets": ["Toán tử không chọn trước: cả 4 toán tử đi vào lưới chọn cấu hình", "Code: src/features/edge.py; tham số: src/params.py (EDGE_OPS)"],
              "links": [("Roberts (1963)", "https://dspace.mit.edu/handle/1721.1/11589"), ("Prewitt (1970)", "https://openlibrary.org/books/OL5757323M"),
                        ("Marr và Hildreth (1980)", "https://doi.org/10.1098/rspb.1980.0020")],
              "why": [("Vì sao chọn Roberts dù Roberts nhạy nhiễu (C1)?", f"Lưới L1 (KNN): Roberts {sg['Cạnh Roberts']}, Prewitt {sg['Cạnh Prewitt']}, Sobel {sg['Cạnh Sobel']}: chênh nhỏ hơn độ lệch chuẩn, "
                       "chưa đủ cơ sở phân biệt; chọn theo điểm CV cao nhất. C1 đo độ nhạy nhiễu khi thêm nhiễu Gauss vào ảnh chấm, ảnh gốc không có nhiễu đó.", "C1-C2")],
              "notes": f"Cách nhóm em biến bản đồ cạnh thành vector: ảnh xám {P.IMG_SIZE} nhân {P.IMG_SIZE}, giữ thang 0 đến 255, không chia; lọc bằng toán tử, "
                       f"rồi cộng độ lớn gradient theo từng hàng và từng cột, được {2 * P.IMG_SIZE} số. Mỗi số cho biết hàng hoặc cột đó có bao nhiêu cạnh, tức là dáng quả. "
                       "Vì thang giá trị lớn và khác nhau giữa các chiều, nhóm em z-score từng chiều trước bộ phân lớp. Toán tử không chọn trước: cả bốn toán tử đều vào lưới."})
    s.append({"key": "td-hog-idea", "title": "HOG: ý tưởng", "sec": 20, "image": F / "idea_hog.png", "stack": True, "img_h": "0.54\\textheight",
              "bullets": ["Chia ảnh thành ô nhỏ (cell); trong mỗi ô đếm **hướng gradient** theo histogram", "Chuẩn hóa theo khối (block) nên bền khi ảnh sáng tối khác nhau"],
              "notes": "HOG mô tả hình dạng bằng hướng của cạnh chứ không chỉ độ lớn. Ảnh được chia thành các ô nhỏ, mỗi ô đếm hướng gradient thành một histogram có trọng số là độ lớn; "
                       "sau đó các ô được gom thành khối và chuẩn hóa, nên đặc trưng ít bị ảnh hưởng khi ảnh sáng hay tối hơn. "
                       "Hình là HOG của chính ảnh chuối ở trang trước."})
    hp = P.HOG
    nbx, nby = hp["size"][0] // hp["cell"] - hp["block"] + 1, hp["size"][1] // hp["cell"] - hp["block"] + 1
    hog_d = nbx * nby * hp["block"] ** 2 * hp["bins"]
    s.append({"key": "td-hog-apply", "title": "HOG: cách nhóm áp dụng", "sec": 30, "stack": True, "colspec": "l p{11.2cm}",
              "table": [["Thành phần", "Cách nhóm dùng"],
                        ["Ảnh vào", f"ảnh xám resize {hp['size'][0]} × {hp['size'][1]} (rộng × cao), thang 0-255"],
                        ["Cell, bin", f"cell {hp['cell']} × {hp['cell']}, {hp['bins']} bin hướng không dấu (0-180°), chia phiếu cho hai bin gần nhất"],
                        ["Block", f"{hp['block']} × {hp['block']} cell, chuẩn hóa {hp['norm']} (nên không phụ thuộc thang độ sáng)"],
                        ["Số chiều", f"({hp['size'][0] // hp['cell']} - 1) × ({hp['size'][1] // hp['cell']} - 1) × {hp['block'] ** 2} × {hp['bins']} = **3780**"]],
              "bullets": ["**Khác bài giảng:** nhóm tự cài HOG để bật tắt được bước chuẩn hóa block; đối chiếu skimage.feature.hog: lệch nhiều nhất 2.2·10⁻⁷",
                          "Code: src/features/hog.py; tham số: src/params.py (HOG)"],
              "links": [("Dalal và Triggs (2005), HOG", "https://doi.org/10.1109/CVPR.2005.177")],
              "why": [("Vì sao 64 × 128, cell 8, 9 bin?", "Tham số của bài giảng và bài báo gốc. C3 (bộ phân lớp cố định): chỉ cell và kích thước ảnh tạo khác biệt, số bin thì không. "
                       "Lưới tham số HOG × bộ phân lớp là L4c (đang bổ sung).", "C3-C5"),
                      ("Vì sao tự cài HOG?", "Để thí nghiệm C2 bỏ được bước chuẩn hóa block; kết quả khớp skimage tới 2.2·10⁻⁷.", "C1-C2")],
              "notes": f"Nhóm em giữ đúng tham số HOG của bài giảng: ảnh resize về {hp['size'][0]} nhân {hp['size'][1]}, ô {hp['cell']} nhân {hp['cell']}, {hp['bins']} bin hướng không dấu, "
                       f"khối {hp['block']} nhân {hp['block']} ô, chuẩn hóa {hp['norm']}. Số chiều: {nbx} nhân {nby} khối, mỗi khối {hp['block'] ** 2} ô nhân {hp['bins']} bin, ra {hog_d}. "
                       "Điểm khác là nhóm em tự cài HOG thay vì gọi thư viện, để bật tắt được bước chuẩn hóa khối khi làm thí nghiệm; "
                       "bản tự cài đã được đối chiếu với scikit-image và lệch không đáng kể. Vì có chuẩn hóa theo khối, thang 0 đến 255 của ảnh xám không ảnh hưởng."})
    s.append({"key": "td-linear-idea", "title": "Logistic Regression và Linear SVM: ý tưởng", "sec": 25, "image": F / "idea_linear.png", "stack": True, "img_h": "0.52\\textheight",
              "bullets": ["Cả hai tìm một **biên tuyến tính** trong không gian đặc trưng; C lớn thì điều chuẩn yếu",
                          "Logistic Regression cho **xác suất** từng lớp (softmax). **Linear SVM** (ngoài bài giảng): chọn biên có **lề rộng nhất**"],
              "links": [("Cortes và Vapnik (1995), SVM", "https://doi.org/10.1007/BF00994018"), ("Fan và cộng sự (2008), LIBLINEAR", "https://www.jmlr.org/papers/v9/fan08a.html")],
              "notes": "Hai bộ phân lớp tuyến tính. Logistic Regression đã học: tìm các biên tuyến tính, đầu ra qua softmax thành xác suất của từng lớp. "
                       "Linear SVM nằm ngoài bài giảng, nhưng bài giảng có nhắc cặp HOG cộng SVM: nó cũng tìm biên tuyến tính, "
                       "nhưng chọn biên cách xa nhất các điểm gần biên của hai lớp, tức lề rộng nhất. "
                       "Cả hai có tham số C; C lớn thì điều chuẩn yếu, mô hình bám dữ liệu train hơn. Hình dùng hai đặc trưng thật của ảnh Bangla và Champa."})
    s.append({"key": "td-linear-apply", "title": "Bộ phân lớp tuyến tính và ghép đặc trưng: cách nhóm áp dụng", "sec": 35, "stack": True, "colspec": "l p{11.4cm}",
              "src": ["L1/summary.json"],
              "table": [["Thành phần", "Cách nhóm dùng"],
                        ["Logistic Regression", "C ∈ {" + ", ".join(num(c) for c in P.LOGREG_C) + "}, đa lớp, z-score trước"],
                        ["Linear SVM", "C ∈ {" + ", ".join(num(c) for c in P.SVM_C) + "}, z-score trước"],
                        ["**Ghép** (nhóm đề xuất)", "**chuẩn hóa từng phần**: z-score từng phần rồi chia cho √d (d = số chiều của phần), sau đó nối lại; "
                                                                   "so với cách \"z-score chung\" (z-score cả vector đã nối)"],
                        ["Lưới chọn cấu hình", f"{L1['n_feature_sets']} bộ đặc trưng (11 đơn + 30 cặp màu × hình dạng) × KNN, LogReg, Linear SVM: **{L1['n_configs']} cấu hình**, {P.N_FOLDS}-fold CV"]],
              "bullets": ["Chia √d vì HOG 3780 chiều, Hist H-S 64 chiều: sau z-score mỗi chiều góp như nhau, nên phần nhiều chiều lấn át khoảng cách",
                          "Code: src/models/traditional.py (BlockScaler, make_clf); lưới: src/experiments/chung/grid.py; tham số: src/params.py"],
              "why": [("Vì sao chuẩn hóa từng phần mà không z-score chung?", "Mỗi cách dùng C tốt nhất của chính nó: từng phần tốt hơn ở 26/30 (KNN), 26/30 (LogReg), 28/30 (Linear SVM) cặp. "
                       "So ở cùng C thì đảo ngược (-0.0554, -0.0640) vì chia cho √d tương đương chia C cho d.", "L1-fusion-best"),
                      ("Vì sao LogReg mà không Linear SVM dù ngang điểm?", "Cần xác suất cho demo và cho phân tích lỗi; hai bộ phân lớp chênh nhau nhỏ hơn độ lệch chuẩn.", None)],
              "notes": f"Hai bộ phân lớp này đều quét {len(P.LOGREG_C)} giá trị C và z-score đặc trưng trước. Phần nhóm em tự đề xuất là cách ghép đặc trưng. "
                       f"HOG có {dims['HOG']} chiều, histogram H-S chỉ {dims['Hist H-S']} chiều. Sau z-score, mỗi chiều đóng góp như nhau vào khoảng cách, "
                       "nên nếu nối thẳng thì HOG chiếm gần hết, phần màu gần như không có tiếng nói. "
                       "Vì vậy nhóm em z-score từng phần, rồi chia mỗi phần cho căn bậc hai số chiều của nó; khi đó mỗi phần đóng góp ngang nhau. "
                       f"Cả cách này lẫn cách z-score chung đều nằm trong lưới {L1['n_configs']} cấu hình, để số liệu quyết định cách nào tốt hơn."})
    s.append({"key": "td-segment", "title": "Tách nền (phân đoạn): ý tưởng và cách nhóm áp dụng", "sec": 25, "image": crop("S1_segmentation", (0, 97, 1617, 311), (0, 530, 1617, 748), (0, 1622, 1617, 1840)), "ratio": 0.31,   # 3 hàng của hình S1
              "lead": f"Cột của hình (trái → phải): ảnh gốc; ngưỡng cố định {P.SEGMENT['global_t']}; Otsu ảnh xám; ngưỡng thích nghi; k-means màu (k = {P.SEGMENT['kmeans_k']}); "
                      "Otsu trên khoảng cách màu; cách nhóm dùng (thêm hậu xử lý).",
              "bullets": ["Tách điểm ảnh thành quả và nền; so 6 mask (6 cột) thuộc 4 nhóm cách: ngưỡng cố định, ngưỡng thích nghi, k-means màu (đã học, bài 12) và Otsu (3 cột; ngoài bài giảng: tự chọn ngưỡng làm phương sai giữa hai nhóm lớn nhất)",
                          f"Nhóm dùng **Otsu trên khoảng cách màu Lab tới màu nền** (màu nền = trung vị viền {P.SEGMENT['border_ring']} px của ảnh)",
                          "Dùng vào 2 việc: kiểm tra mô hình nhìn quả hay nền (S2); làm một yếu tố của lưới (L5)"],
              "links": [("Otsu (1979)", "https://doi.org/10.1109/TSMC.1979.4310076")],
              "why": [("Vì sao Otsu trên khoảng cách màu?", "S1 (400 ảnh, không có nhãn mask): ít mảnh rời nhất (trung bình 2.5) và ít lỗ thủng nhất; ngưỡng cố định 127 "
                       "và ngưỡng thích nghi tách cả vết thâm thành nền.", "S1"),
                      ("Vì sao không tách nền trong pipeline chính?", "Tách nền làm mô hình bớt dựa vào nền nhưng giảm điểm trên ảnh gốc (nhánh X-a); lưới đầy đủ là L5 (đang bổ sung).", None)],
              "notes": "Tách nền là phân đoạn ảnh đã học ở bài 12. Nhóm em so ba cách đã học với Otsu, cách nằm ngoài bài giảng. "
                       "Ngưỡng cố định và ngưỡng thích nghi trên ảnh xám hay cắt nhầm vết thâm thành nền, nên nhóm em dựa vào màu: "
                       "lấy màu nền từ viền ảnh, tính khoảng cách màu Lab tới màu nền, rồi dùng Otsu để chọn ngưỡng. "
                       "Tách nền dùng để kiểm tra mô hình nhìn quả hay nền.",
              "handoff": f"Phần phương pháp cuối là các CNN huấn luyện sẵn, do bạn {PRESENTERS['khoa']} trình bày."})
    for x in s:
        x.update(who=ME)
    return s


def experiments():
    """Trang 42-49: cạnh và HOG, ghép đặc trưng, tách nền: chọn cấu hình, test, phân tích lỗi."""
    s = []
    rows = table("L1/table_single.md", ["Đặc trưng", "Số chiều", "Số cấu hình", "KNN", "LogReg", "Linear SVM"], keep=lambda d: d["Họ"] in ("cạnh", "HOG"))
    marks = {(r["feature"], {"knn": 3, "logreg": 4, "svm": 5}[r["clf"]]) for r in (l1_record("trad_edge"), l1_record("trad_hog"))}
    rows = [rows[0]] + [[f"**{c}**" if (r[0], i) in marks else c for i, c in enumerate(r)] for r in rows[1:]]
    se, sh = selected("trad_edge"), selected("trad_hog")
    knn3 = [float(d["KNN"].split(" ±")[0]) for d in dicts("L1/table_single.md") if d["Đặc trưng"] in ("Cạnh Roberts", "Cạnh Prewitt", "Cạnh Sobel")]
    gap = max(knn3) - min(knn3)
    assert gap < se["cv_macro_f1_std"], "lời nói viết cho trường hợp ba toán tử chênh nhỏ hơn độ lệch chuẩn"
    s.append({"key": "td-shape-dev", "title": "4.5 Cạnh và HOG: chọn cấu hình trên dev", "sec": 35, "stack": True, "tab_h": "0.40\\textheight",
              "src": ["L1/table_single.md", "select_traditional/selected.json"],
              "lead": f"Macro-F1 ({P.N_FOLDS}-fold CV, train + val) của cấu hình tốt nhất mỗi bộ phân lớp; {sum(int(r[2]) for r in rows[1:])} cấu hình.",
              "table": rows,
              "bullets": [f"**Cạnh:** {se['name']}: **{f4(se['cv_macro_f1'])} ± {f4(se['cv_macro_f1_std'])}**",
                          f"**HOG:** {sh['name']}: **{f4(sh['cv_macro_f1'])} ± {f4(sh['cv_macro_f1_std'])}**"],
              "pending": ["L4c"],
              "notes": f"Với vector cạnh, KNN thắng rõ bộ phân lớp tuyến tính, và Roberts đứng đầu với {f4(se['cv_macro_f1'])}. "
                       f"Nhưng Roberts, Prewitt, Sobel chỉ nằm trong khoảng {min(knn3):.4f} đến {max(knn3):.4f}, chênh nhỏ hơn độ lệch chuẩn, nên nhóm em không nói Roberts tốt hơn; nó chỉ có điểm CV cao nhất. "
                       f"Với HOG thì ngược lại, bộ phân lớp tuyến tính nhỉnh hơn; phương án chọn là HOG với Logistic Regression, đạt {f4(sh['cv_macro_f1'])}. "
                       "HOG cao hơn hẳn vector cạnh vì nó giữ hướng của cạnh theo từng ô, còn vector cạnh chỉ cộng theo hàng và cột."})
    s.append({"key": "td-shape-test", "title": "4.5 Cạnh và HOG: đánh giá trên test", "sec": 12, "src": ["final/trad_edge/metrics.json", "final/trad_hog/metrics.json"],
              "lead": "Cấu hình chọn theo CV, học lại trên train + val, chấm 371 ảnh test. Hình: ma trận nhầm lẫn của vector cạnh.",
              "table": test_rows(["trad_edge", "trad_hog"], {"trad_edge": "Cạnh Roberts + KNN k=1", "trad_hog": "HOG + LogReg C=0.1"}),
              "image": R / "final" / "trad_edge" / "confusion_matrix.png", "stack": True, "tab_h": "0.20\\textheight", "img_h": "0.48\\textheight",
              "notes": f"Trên test, vector cạnh đúng {n_test('trad_edge') - fin('trad_edge')['n_errors']} ảnh, HOG đúng {n_test('trad_hog') - fin('trad_hog')['n_errors']} ảnh "
                       f"trên {n_test('trad_hog')}, cùng thứ tự với cross-validation. Ma trận bên dưới cho thấy lỗi của vector cạnh dồn vào lớp Sagor Kola."})
    hard = {d["Ảnh"].rsplit("/", 1)[-1].rsplit(".", 1)[0]: d["Số mô hình sai / 9"] for d in dicts("final/table_hard_images.md")}
    e = errors("trad_edge")
    s.append({"key": "td-edge-errors", "title": "4.5 Vector cạnh: phân tích lỗi", "sec": 22, "image": F / "errors_trad_edge.png", "ratio": 0.36, "src": ["final/errors.csv"],
              "bullets": [f"**{len(e)} ảnh sai**, {sum(r['true'] == 'Sagor Kola' for r in e)} ảnh là Sagor Kola (lớp có quả to nhất)",
                          "Cặp nhầm: " + ", ".join(f"{p} {n}" for p, n in err_pairs("trad_edge")),
                          "KNN k = 1: xác suất luôn bằng 1, không có độ tự tin để xếp lỗi",
                          "Vector cạnh chỉ mô tả biên và hình dạng, không có thông tin màu"],
              "notes": f"Vector cạnh sai {len(e)} ảnh, nhiều nhất trong chín mô hình, và {sum(r['true'] == 'Sagor Kola' for r in e)} ảnh trong đó là Sagor Kola bị đoán thành Bangla hoặc Champa. "
                       "Vector cạnh không có màu, chỉ có dáng quả; khi quả Sagor có dáng gần quả Bangla hay Champa thì nó không còn gì để phân biệt. "
                       "Vì dùng KNN với k bằng 1 nên mô hình không có xác suất để xếp lỗi theo độ tự tin; đủ mọi ảnh sai có ở phụ lục."})
    e = errors("trad_hog")
    pr = dicts("final/table_error_pairs.md")[:2]
    pair_top = ", ".join(f"{d['Thực tế'].split()[0]} → {d['Đoán thành'].split()[0]}: {d['Số lượt sai (cộng trên 9 mô hình)']} lượt" for d in pr)
    s.append({"key": "td-hog-errors", "title": "4.5 HOG: phân tích lỗi", "sec": 20, "image": F / "errors_trad_hog.png", "ratio": 0.34, "src": ["final/errors.csv"],
              "bullets": [f"**{len(e)} ảnh sai:** " + "; ".join(f"{err_name(r)} → {r['pred'].split()[0]} ({f4(float(r['prob_pred']))})" for r in e),
                          "Ảnh bị nhiều mô hình cùng sai: " + ", ".join(f"{n} ({hard[n]}/9)" for n in map(err_name, e) if n in hard),
                          f"Hai lỗi còn lại: Sagor ↔ Bangla, cũng là cặp nhầm nhiều nhất cộng trên 9 mô hình ({pair_top})"],
              "notes": f"HOG chỉ sai {len(e)} ảnh. Ảnh Sabri_Kola_5 bị đoán thành Sagor với xác suất {f4(float(e[0]['prob_pred']))}; đây là ảnh bị {hard['Sabri_Kola_5']} trên chín mô hình đoán sai, "
                       "quả to và nhiều vết đen, không giống quả Sabri thường gặp. "
                       "Hai lỗi còn lại là nhầm qua lại giữa Sagor và Bangla, cũng là cặp nhầm nhiều nhất khi cộng lỗi của cả chín mô hình, và cả hai đều có xác suất thấp."})
    L1 = j("L1/summary.json"); b = L1["best"]
    assert L1["selected_rank"] == 1, "lời trên slide viết cho trường hợp cấu hình đã chốt đứng hạng 1 trong L1"
    s.append({"key": "td-fusion-dev", "title": "4.5 Ghép đặc trưng: chọn cấu hình trên dev", "sec": 35, "image": F / "L1_fusion_matrix.png", "ratio": 0.44,
              "src": ["L1/summary.json"],
              "bullets": [f"6 đặc trưng màu × 5 đặc trưng hình dạng = 30 cặp, mỗi cặp 60 cấu hình (hai cách ghép); hình: macro-F1 {P.N_FOLDS}-fold CV tốt nhất mỗi cặp",
                          f"**Phương án chọn:** {b['feature']} + Logistic Regression ({b['config']}): **{f4(b['macro_f1'])} ± {f4(b['macro_f1_std'])}**, hạng 1 / {L1['n_configs']}",
                          f"{L1['n_within_one_std_of_best']} cấu hình nằm trong một độ lệch chuẩn của cấu hình đứng đầu: chưa đủ cơ sở phân biệt"],
              "pending": ["L4a", "L4b"],
              "why": [("Vì sao C = 100?", "C tốt nhất của chuẩn hóa từng phần nằm ở biên trên của lưới (C = 100) ở phần lớn số cặp: đây là hạn chế đã ghi; L4a mở rộng C.", "L1-fusion-by-c"),
                      ("Vì sao ghép với HOG mà không với vector cạnh?", "Ghép với HOG tăng điểm ở 6/6 đặc trưng màu; ghép với vector cạnh hầu như không giúp (hình ma trận).", "L1-fusion-hog"),
                      ("Ghép cả ba (màu + cạnh + HOG) thì sao?", "Đang bổ sung: L4b.", None),
                      ("Vì sao chọn theo CV mà không theo test?", "L3: chọn theo test lạc quan hơn; cấu hình chọn theo CV đã đạt 1.0000 trên test.", "L3")],
              "notes": "Nhóm em ghép mỗi đặc trưng màu với mỗi đặc trưng hình dạng; hình là điểm tốt nhất của từng cặp. "
                       "Cột HOG đậm nhất: ghép với HOG tăng điểm ở mọi đặc trưng màu, còn ghép với vector cạnh hầu như không giúp. "
                       f"Phương án chọn là histogram H-S ghép HOG, Logistic Regression {b['config']}, đạt {f4(b['macro_f1'])}, đứng hạng {L1['selected_rank']} trong {L1['n_configs']} cấu hình. "
                       f"Có {L1['n_within_one_std_of_best']} cấu hình nằm trong một độ lệch chuẩn, nên nhóm em không nói nó hơn hẳn các cấu hình đó."})
    tf = fin("trad_fusion")
    s.append({"key": "td-fusion-test", "title": "4.5 Ghép đặc trưng: đánh giá trên test", "sec": 10, "src": ["final/trad_fusion/metrics.json"],
              "lead": f"**Cấu hình:** {tf['config']}, 3844 chiều; học lại trên train + val.",
              "table": test_card("trad_fusion"), "image": R / "final" / "trad_fusion" / "confusion_matrix.png", "ratio": 0.40, "img_h": "0.62\\textheight",
              "notes": f"Trên test, cấu hình ghép đúng cả {n_test('trad_fusion') - tf['n_errors']} trên {n_test('trad_fusion')} ảnh; ma trận nhầm lẫn chỉ có đường chéo. "
                       "Vì không có ảnh sai, trang sau em xem lỗi trên cross-validation."})
    oof = j("select_traditional/trad_fusion/metrics.json")
    n_oof = sum(map(sum, oof["confusion_matrix"])); n_wrong = n_oof - sum(oof["confusion_matrix"][i][i] for i in range(4))
    s.append({"key": "td-fusion-errors", "title": "4.5 Ghép đặc trưng: phân tích lỗi", "sec": 22, "image": F / "errors_trad_fusion.png", "ratio": 0.32,
              "src": ["select_traditional/trad_fusion/metrics.json"],
              "bullets": ["Không sai ảnh test nào, nên xem ảnh sai **out-of-fold** của 5-fold CV (cùng cấu hình, mỗi ảnh được đoán bởi mô hình chưa thấy nó)",
                          f"**{n_wrong} / {n_oof} ảnh** train + val bị sai",
                          "Champa_Kola_661: nền trắng gần như không có bóng, khác nền thường gặp",
                          "Sagor_Kola_493, Bangla_Kola_399: quả gần như đen toàn bộ"],
              "notes": "Vì không sai ảnh test nào, em xem ảnh sai out-of-fold của cross-validation: mỗi ảnh train cộng val được đoán bởi mô hình chưa từng thấy nó, "
                       f"và có {n_wrong} trên {n_oof} ảnh bị sai. Các ảnh sai đều khác ảnh điển hình của lớp: một ảnh Champa có nền trắng gần như không bóng, "
                       "hai ảnh có quả gần như đen toàn bộ. Tức lỗi còn lại nằm ở ảnh bất thường, không dồn vào một cặp lớp nào."})
    s2 = j("S2/metrics.json"); key = next(k.split("|")[0] for k in s2 if "[truyền thống tốt nhất]" in k)
    corner = next(k for k in s2 if k.startswith("HOG của 4 góc"))
    s.append({"key": "td-background", "title": "4.5 Tách nền: mô hình nhìn quả hay nhìn nền?", "sec": 30, "image": F / "S2_background_bias.png", "ratio": 0.46,
              "src": ["S2/metrics.json"],
              "lead": f"Cấu hình ghép đã chốt, macro-F1 {P.N_FOLDS}-fold CV khi rút đặc trưng trên từng vùng ảnh (mask Otsu trên khoảng cách màu).",
              "table": [["Vùng ảnh", "Macro-F1"]] + [[v, pm4(s2[f"{key}|{v}"])] for v in ("Toàn ảnh", "Chỉ vùng chuối", "Chỉ vùng nền")]
                       + [["Chỉ 4 góc 64 × 64 (HOG + LogReg)", pm4(s2[corner])]],
              "bullets": ["Chỉ nhìn nền vẫn đạt gần bằng toàn ảnh: **dữ liệu thiên lệch theo bối cảnh chụp** (mỗi giống có nền và cỡ quả riêng)"],
              "pending": ["L5"],
              "why": [("Tách nền rồi kết quả tăng hay giảm?", "S2: chỉ vùng chuối thấp hơn toàn ảnh, vì mô hình đang dùng cả thông tin nền. L5 đưa tách nền và cắt vùng quả vào lưới (đang bổ sung).", "S2")],
              "notes": "Thực nghiệm nhóm em tự thiết kế: giữ cấu hình ghép, chỉ đổi vùng ảnh. Nếu mô hình nhìn quả thì chỉ dùng nền phải tụt mạnh. "
                       f"Thực tế chỉ vùng nền vẫn đạt {f4(s2[f'{key}|Chỉ vùng nền']['macro_f1'])}, cao hơn chỉ vùng chuối; chỉ bốn góc ảnh mà HOG vẫn đạt {f4(s2[corner]['macro_f1'])}. "
                       "Nghĩa là mỗi giống được chụp với nền và cỡ quả riêng, và mô hình học cả điều đó.",
              "handoff": f"Bạn {PRESENTERS['khoa']} sẽ trình bày các CNN huấn luyện sẵn và kiểm tra câu hỏi này trên CNN."})
    for x in s:
        x.update(who=ME)
    return s


def pm4(d) -> str:
    return f"{f4(d['macro_f1'])} ± {f4(d['macro_f1_std'])}"

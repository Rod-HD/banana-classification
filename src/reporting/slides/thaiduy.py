"""Slide phần riêng của Nguyễn Thái Duy (kế hoạch v2 mục C.2, plan_rebalance mục 3; trang 18-23 và 43-49): vector cạnh, HOG, Logistic Regression
và Linear SVM, ghép đặc trưng. Mỗi hàm trả danh sách slide của một khối liền nhau; build.PARTS ghép theo thứ tự."""
from __future__ import annotations

from ... import params as P
from .helpers import (cm_counts, crop, num, F, PRESENTERS, R, dicts, err_name, err_pairs, errors, f4, fin, j, l1_record, n_test, selected, table, test_card, test_rows)

ME = "thaiduy"


def methods():
    """Trang 18-23: cạnh, HOG, bộ phân lớp tuyến tính và ghép đặc trưng."""
    s = []
    L1 = j("L1/summary.json")
    s.append({"key": "td-edge-idea", "title": "Đặc trưng cạnh: ý tưởng", "image": F / "idea_edge.png", "stack": True, "img_h": "0.42\\textheight",
              "bullets": ["Mặt nạ đạo hàm (Roberts, Prewitt, Sobel; Laplacian bậc hai) cho **độ lớn gradient**: sáng ở biên quả và vết thâm",
                          "Vector cạnh mô tả **hình dạng** và vị trí biên, không chứa màu",
                          "Là feature vector **giữ một phần vị trí**: mỗi phần tử tính trên một hàng hoặc một cột của ảnh"],
              "notes": "Đặc trưng cạnh dựa trên đạo hàm của ảnh xám. Các mặt nạ Roberts, Prewitt, Sobel xấp xỉ đạo hàm bậc một, còn Laplacian là đạo hàm bậc hai; "
                       "độ lớn gradient sáng lên ở biên quả và ở các vết thâm, như bốn ảnh trong hình. "
                       "Đặc trưng này chỉ mô tả hình dạng và vị trí biên, hoàn toàn không có màu, nên bổ sung cho đặc trưng màu."})
    sg = {d["Đặc trưng"]: d["KNN"] for d in dicts("L1/table_single.md")}
    dims = {d["Đặc trưng"]: d["Số chiều"] for d in dicts("L1/table_single.md")}
    c1 = {}
    for d in dicts("C1/table.md"):
        c1.setdefault(d["Toán tử"].split()[0], []).append(float(d["Sụt σ=2"].split(" ±")[0]))
    assert all(min(c1["Roberts"]) > max(c1[o]) for o in ("Prewitt", "Sobel")), "lời nói viết cho: Roberts sụt nhiều hơn Prewitt, Sobel khi thêm nhiễu (C1)"
    s.append({"key": "td-edge-apply", "title": "Đặc trưng cạnh: cách nhóm áp dụng", "stack": True, "colspec": "l p{11.2cm}",
              "table": [["Thành phần", "Cách nhóm dùng"],
                        ["Ảnh vào", f"ảnh xám (cv2 RGB → GRAY) {P.IMG_SIZE} × {P.IMG_SIZE}, thang **0-255, không chia 255**"],
                        ["Toán tử", f"cả {len(P.EDGE_OPS)} toán tử: " + ", ".join(o.capitalize() for o in P.EDGE_OPS) + "; Laplacian lấy trị tuyệt đối đạo hàm bậc hai"],
                        ["Vector", f"tổng độ lớn gradient theo {P.IMG_SIZE} hàng và {P.IMG_SIZE} cột = **{2 * P.IMG_SIZE} chiều**"],
                        ["Trước bộ phân lớp", "z-score từng chiều (trung bình, độ lệch chuẩn tính trên phần huấn luyện)"]],
              "bullets": ["Toán tử không chọn trước: cả 4 toán tử đi vào lưới chọn cấu hình", "Code: src/features/edge.py; tham số: src/params.py (EDGE_OPS)"],
              "links": [("Roberts (1963)", "https://dspace.mit.edu/handle/1721.1/11589"), ("Prewitt (1970)", "https://openlibrary.org/books/OL5757323M"),
                        ("Sobel và Feldman (1968), không xuất bản chính thức", None),
                        ("Marr và Hildreth (1980), đạo hàm bậc hai để tìm cạnh", "https://doi.org/10.1098/rspb.1980.0020")],
              "why": [("Vì sao chọn Roberts dù Roberts nhạy nhiễu (C1)?", f"Lưới L1 (KNN): Roberts {sg['Cạnh Roberts']}, Prewitt {sg['Cạnh Prewitt']}, Sobel {sg['Cạnh Sobel']}: chênh nhỏ hơn độ lệch chuẩn, "
                       "chưa đủ cơ sở phân biệt; chọn theo điểm CV cao nhất. C1 đo độ nhạy nhiễu khi thêm nhiễu Gauss vào ảnh chấm, ảnh gốc không có nhiễu đó.", "C1-C2")],
              "notes": f"Cách nhóm em biến bản đồ cạnh thành vector: ảnh xám {P.IMG_SIZE} nhân {P.IMG_SIZE}, giữ thang 0 đến 255, không chia; lọc bằng toán tử, "
                       f"rồi cộng độ lớn gradient theo từng hàng và từng cột, được {2 * P.IMG_SIZE} số. Mỗi số cho biết hàng hoặc cột đó có bao nhiêu cạnh, tức là dáng quả. "
                       "Vì thang giá trị lớn và khác nhau giữa các chiều, nhóm em z-score từng chiều trước bộ phân lớp. Toán tử không chọn trước: cả bốn toán tử đều vào lưới. "
                       "Thí nghiệm C1 cho thấy mặt nạ nhỏ như Roberts nhạy nhiễu hơn Prewitt và Sobel."})
    s.append({"key": "td-hog-idea", "title": "HOG: ý tưởng", "image": F / "idea_hog.png", "stack": True, "img_h": "0.54\\textheight",
              "bullets": ["Chia ảnh thành ô nhỏ (cell); trong mỗi ô đếm **hướng gradient** theo histogram", "Chuẩn hóa theo khối (block) nên bền khi ảnh sáng tối khác nhau"],
              "notes": "HOG mô tả hình dạng bằng hướng của cạnh chứ không chỉ độ lớn. Ảnh được chia thành các ô nhỏ, mỗi ô đếm hướng gradient thành một histogram có trọng số là độ lớn; "
                       "sau đó các ô được gom thành khối và chuẩn hóa, nên đặc trưng ít bị ảnh hưởng khi ảnh sáng hay tối hơn. "
                       "Hình là HOG của chính ảnh chuối ở trang trước."})
    hp = P.HOG
    nbx, nby = hp["size"][0] // hp["cell"] - hp["block"] + 1, hp["size"][1] // hp["cell"] - hp["block"] + 1
    hog_d = nbx * nby * hp["block"] ** 2 * hp["bins"]
    s.append({"key": "td-hog-apply", "title": "HOG: cách nhóm áp dụng", "stack": True, "colspec": "l p{11.2cm}",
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
                       "bản tự cài đã được đối chiếu với scikit-image và lệch không đáng kể. Vì có chuẩn hóa theo khối, thang 0 đến 255 của ảnh xám không ảnh hưởng. "
                       f"Thí nghiệm C3 quét {len(dicts('C3/table.md'))} bộ tham số: kích thước ô và kích thước ảnh tạo khác biệt, số bin thì không."})
    s.append({"key": "td-linear-idea", "title": "Logistic Regression và Linear SVM: ý tưởng", "image": F / "idea_linear.png", "stack": True, "img_h": "0.52\\textheight",
              "bullets": ["Cả hai tìm một **biên tuyến tính** trong không gian đặc trưng; C lớn thì điều chuẩn yếu",
                          "Logistic Regression cho **xác suất** từng lớp (softmax). **Linear SVM** (ngoài bài giảng): chọn biên có **lề rộng nhất**"],
              "links": [("Cortes và Vapnik (1995), SVM", "https://doi.org/10.1007/BF00994018"), ("Fan và cộng sự (2008), LIBLINEAR", "https://www.jmlr.org/papers/v9/fan08a.html")],
              "notes": "Hai bộ phân lớp tuyến tính. Logistic Regression đã học: tìm các biên tuyến tính, đầu ra qua softmax thành xác suất của từng lớp. "
                       "Linear SVM nằm ngoài bài giảng, nhưng bài giảng có nhắc cặp HOG cộng SVM: nó cũng tìm biên tuyến tính, "
                       "nhưng chọn biên cách xa nhất các điểm gần biên của hai lớp, tức lề rộng nhất. "
                       "Cả hai có tham số C; C lớn thì điều chuẩn yếu, mô hình bám dữ liệu train hơn. Hình dùng hai đặc trưng thật của ảnh Bangla và Champa."})
    s.append({"key": "td-linear-apply", "title": "Bộ phân lớp tuyến tính và ghép đặc trưng: cách nhóm áp dụng", "stack": True, "colspec": "l p{11.4cm}",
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
                       "Vì vậy nhóm em z-score từng phần, rồi chia mỗi phần cho căn bậc hai số chiều của nó; khi đó bình phương độ dài của mỗi phần đều xấp xỉ 1, "
                       "nên mỗi phần đóng góp ngang nhau dù số chiều khác nhau. "
                       f"Cả cách này lẫn cách z-score chung đều nằm trong lưới {L1['n_configs']} cấu hình, để số liệu quyết định cách nào tốt hơn.",
              "handoff": f"Phần phương pháp cuối là các CNN huấn luyện sẵn, do bạn {PRESENTERS['khoa']} trình bày."})
    for x in s:
        x.update(who=ME)
    return s


def experiments():
    """Trang 43-49: cạnh và HOG, ghép đặc trưng: chọn cấu hình, test, phân tích lỗi."""
    s = []
    rows = table("L1/table_single.md", ["Đặc trưng", "Số chiều", "Số cấu hình", "KNN", "LogReg", "Linear SVM"], keep=lambda d: d["Họ"] in ("cạnh", "HOG"))
    marks = {(r["feature"], {"knn": 3, "logreg": 4, "svm": 5}[r["clf"]]) for r in (l1_record("trad_edge"), l1_record("trad_hog"))}
    rows = [rows[0]] + [[f"**{c}**" if (r[0], i) in marks else c for i, c in enumerate(r)] for r in rows[1:]]
    se, sh = selected("trad_edge"), selected("trad_hog")
    knn3 = [float(d["KNN"].split(" ±")[0]) for d in dicts("L1/table_single.md") if d["Đặc trưng"] in ("Cạnh Roberts", "Cạnh Prewitt", "Cạnh Sobel")]
    gap = max(knn3) - min(knn3)
    knn4 = {d["Đặc trưng"]: float(d["KNN"].split(" ±")[0]) for d in dicts("L1/table_single.md") if d["Họ"] == "cạnh"}
    assert min(knn4, key=knn4.get) == "Cạnh Laplacian", "lời nói viết cho: ở cột KNN, Laplacian thấp nhất trong bốn toán tử"
    assert gap < se["cv_macro_f1_std"], "lời nói viết cho trường hợp ba toán tử chênh nhỏ hơn độ lệch chuẩn"
    fac = {d["Yếu tố"]: d for d in dicts("L1/table_factors.md")}
    kk = [fac[f"Số láng giềng k={k} so với k=1"]["B tốt hơn"] for k in (3, 5, 7, 9)]
    man, vote = fac["Độ đo KNN (z-score)"], fac["Cách bình chọn KNN"]
    ks = next(d for d in dicts("L1/table_knn_scale.md") if d["Đặc trưng"] == "Cạnh Roberts")
    assert se["cparams"] == {"n_neighbors": 1, "metric": "manhattan", "weights": "distance"}, "lý giải viết cho Cạnh Roberts + KNN k=1, Manhattan"
    s.append({"key": "td-shape-dev", "title": "4.5 Cạnh và HOG: chọn cấu hình trên dev", "stack": True, "tab_h": "0.40\\textheight",
              "src": ["L1/table_single.md", "select_traditional/selected.json"],
              "lead": f"Macro-F1 ({P.N_FOLDS}-fold CV, train + val) của cấu hình tốt nhất mỗi bộ phân lớp; {sum(int(r[2]) for r in rows[1:])} cấu hình.",
              "table": rows,
              "bullets": [f"**Cạnh:** {se['name']}: **{f4(se['cv_macro_f1'])} ± {f4(se['cv_macro_f1_std'])}**",
                          f"**HOG:** {sh['name']}: **{f4(sh['cv_macro_f1'])} ± {f4(sh['cv_macro_f1_std'])}**"],
              "pending": ["L4c"],
              "notes": f"Với vector cạnh, KNN thắng rõ bộ phân lớp tuyến tính, và Roberts đứng đầu với {f4(se['cv_macro_f1'])}. "
                       f"Nhưng Roberts, Prewitt, Sobel chỉ nằm trong khoảng {min(knn3):.4f} đến {max(knn3):.4f}, chênh nhỏ hơn độ lệch chuẩn, nên nhóm em không nói Roberts tốt hơn; nó chỉ có điểm CV cao nhất. "
                       f"Với HOG thì ngược lại, bộ phân lớp tuyến tính nhỉnh hơn; phương án chọn là HOG với Logistic Regression, đạt {f4(sh['cv_macro_f1'])}. "
                       "HOG cao hơn hẳn vector cạnh vì nó giữ hướng của cạnh theo từng ô, còn vector cạnh chỉ cộng theo hàng và cột. "
                       f"Riêng Laplacian, là đạo hàm bậc hai, thấp nhất khi dùng KNN: {knn4['Cạnh Laplacian']:.4f}.",
              "why": [("Vì sao vector cạnh dùng KNN k = 1?", f"L1, so từng cặp cấu hình chỉ khác k: k = 3, 5, 7, 9 kém k = 1 ở {kk[0]} đến {kk[-1]} số cặp. "
                       "Mỗi quả chụp nhiều mặt nên láng giềng gần nhất thường là ảnh khác của chính quả đó; với quả chưa từng thấy, k tốt nhất có thể khác.", "L1-factors"),
                      ("Vì sao Manhattan?", f"Manhattan hơn Euclidean (cùng z-score) ở {man['A tốt hơn']} số cặp, trung bình {man['Chênh macro-F1 trung bình (A - B)']}; "
                       f"riêng Cạnh Roberts với KNN: {ks['z-score, Euclidean']} lên {ks['z-score, Manhattan']}. Euclidean bình phương từng hiệu nên vài chiều lệch lớn chi phối khoảng cách.", "L1-factors"),
                      ("Sao chỗ ghi \"ưu tiên điểm gần\", chỗ ghi \"bình chọn số đông\"?", f"k = 1 thì chỉ có một láng giềng nên hai cách bình chọn cho cùng kết quả, cùng điểm. "
                       f"Trên toàn lưới, ưu tiên điểm gần hơn ở {vote['A tốt hơn']}, bằng ở {vote['Bằng nhau']} (các cấu hình k = 1), kém ở {vote['B tốt hơn']} số cặp.", "L1-factors")]})
    s.append({"key": "td-shape-test", "title": "4.5 Cạnh và HOG: đánh giá trên test", "src": ["final/trad_edge/metrics.json", "final/trad_hog/metrics.json"],
              "lead": "Cấu hình chọn theo CV, học lại trên train + val, chấm 371 ảnh test. Hình: ma trận nhầm lẫn của vector cạnh.",
              "table": test_rows(["trad_edge", "trad_hog"], {"trad_edge": "Cạnh Roberts + KNN k=1", "trad_hog": "HOG + LogReg C=0.1"}),
              "image": R / "final" / "trad_edge" / "confusion_matrix.png", "stack": True, "tab_h": "0.20\\textheight", "img_h": "0.48\\textheight",
              "notes": f"Trên test, vector cạnh đúng {n_test('trad_edge') - fin('trad_edge')['n_errors']} ảnh, HOG đúng {n_test('trad_hog') - fin('trad_hog')['n_errors']} ảnh "
                       f"trên {n_test('trad_hog')}, cùng thứ tự với cross-validation. Ma trận bên dưới cho thấy lỗi của vector cạnh dồn vào lớp Sagor Kola."})
    hard = {d["Ảnh"].rsplit("/", 1)[-1].rsplit(".", 1)[0]: d["Số mô hình sai / 9"] for d in dicts("final/table_hard_images.md")}
    e = errors("trad_edge")
    s.append({"key": "td-edge-errors", "title": "4.5 Vector cạnh: phân tích lỗi", "image": F / "errors_trad_edge.png", "ratio": 0.36, "src": ["final/errors.csv"],
              "bullets": [f"**{len(e)} ảnh sai**, {sum(r['true'] == 'Sagor Kola' for r in e)} ảnh là Sagor Kola (lớp có quả to nhất)",
                          "Cặp nhầm: " + ", ".join(f"{p} {n}" for p, n in err_pairs("trad_edge")),
                          "KNN k = 1: xác suất luôn bằng 1, không có độ tự tin để xếp lỗi",
                          "Vector cạnh chỉ mô tả biên và hình dạng, không có thông tin màu"],
              "notes": f"Vector cạnh sai {len(e)} ảnh, nhiều nhất trong chín mô hình, và {sum(r['true'] == 'Sagor Kola' for r in e)} ảnh trong đó là Sagor Kola bị đoán thành Bangla hoặc Champa. "
                       "Vector cạnh không có màu, chỉ có dáng quả; khi quả Sagor có dáng gần quả Bangla hay Champa thì nó không còn gì để phân biệt. "
                       "Vì dùng KNN với k bằng 1 nên mô hình không có xác suất để xếp lỗi theo độ tự tin; đủ mọi ảnh sai có ở phụ lục. "
                       "Vì vậy nhóm em ghép màu với đặc trưng hình dạng, ở phần ghép đặc trưng."})
    e = errors("trad_hog")
    pr = dicts("final/table_error_pairs.md")[:2]
    pair_top = ", ".join(f"{d['Thực tế'].split()[0]} → {d['Đoán thành'].split()[0]}: {d['Số lượt sai (cộng trên 9 mô hình)']} lượt" for d in pr)
    s.append({"key": "td-hog-errors", "title": "4.5 HOG: phân tích lỗi", "image": F / "errors_trad_hog.png", "ratio": 0.34, "src": ["final/errors.csv"],
              "bullets": [f"**{len(e)} ảnh sai:** " + "; ".join(f"{err_name(r)} → {r['pred'].split()[0]} ({f4(float(r['prob_pred']))})" for r in e),
                          "Ảnh bị nhiều mô hình cùng sai: " + ", ".join(f"{n} ({hard[n]}/9)" for n in map(err_name, e) if n in hard),
                          f"Hai lỗi còn lại: Sagor ↔ Bangla, cũng là cặp nhầm nhiều nhất cộng trên 9 mô hình ({pair_top})"],
              "notes": f"HOG chỉ sai {len(e)} ảnh. Ảnh Sabri_Kola_5 bị đoán thành Sagor với xác suất {f4(float(e[0]['prob_pred']))}; đây là ảnh bị {hard['Sabri_Kola_5']} trên chín mô hình đoán sai, "
                       "quả to và nhiều vết đen, không giống quả Sabri thường gặp. "
                       "Hai lỗi còn lại là nhầm qua lại giữa Sagor và Bangla, cũng là cặp nhầm nhiều nhất khi cộng lỗi của cả chín mô hình, và cả hai đều có xác suất thấp."})
    L1 = j("L1/summary.json"); b = L1["best"]
    fb = {d["Bộ phân lớp"]: d["Từng phần tốt hơn / bằng / kém hơn"].split(" / ")[0] for d in dicts("L1/table_fusion_best.md")}
    assert L1["selected_rank"] == 1, "lời trên slide viết cho trường hợp cấu hình đã chốt đứng hạng 1 trong L1"
    s.append({"key": "td-fusion-dev", "title": "4.5 Ghép đặc trưng: chọn cấu hình trên dev", "image": crop("L1_fusion_matrix", (300, 48, 1180, 690)), "ratio": 0.38, "img_h": "0.66\\textheight",   # bỏ tiêu đề và lề trắng trái để số trong ô đủ lớn
              "src": ["L1/summary.json", "L1/table_fusion_best.md"],
              "bullets": [f"30 cặp màu × hình dạng, mỗi cặp 60 cấu hình (hai cách ghép); hình: macro-F1 {P.N_FOLDS}-fold CV tốt nhất mỗi cặp",
                          f"**Phương án chọn:** {b['feature']} + Logistic Regression ({b['config']}): **{f4(b['macro_f1'])} ± {f4(b['macro_f1_std'])}**, hạng 1 / {L1['n_configs']}",
                          f"{L1['n_within_one_std_of_best']} cấu hình nằm trong một độ lệch chuẩn của cấu hình đứng đầu: chưa đủ cơ sở phân biệt",
                          f"**Cách ghép nhóm đề xuất:** chuẩn hóa từng phần hơn z-score chung ở {fb['LogReg']}/30 cặp (LogReg), {fb['Linear SVM']}/30 (Linear SVM), "
                          "mỗi cách dùng C tốt nhất của nó ({PL:L1-fusion-best})"],
              "pending": ["L4a", "L4b"],
              "why": [("Vì sao C = 100?", "C tốt nhất của chuẩn hóa từng phần nằm ở biên trên của lưới (C = 100) ở phần lớn số cặp: đây là hạn chế đã ghi; L4a mở rộng C.", "L1-fusion-by-c"),
                      ("Vì sao ghép với HOG mà không với vector cạnh?", "Ghép với HOG tăng điểm ở 6/6 đặc trưng màu; ghép với vector cạnh hầu như không giúp (hình ma trận).", "L1-fusion-hog"),
                      ("Ghép cả ba (màu + cạnh + HOG) thì sao?", "Đang bổ sung: L4b.", None),
                      ("Vì sao chọn theo CV mà không theo test?", "L3: chọn theo test lạc quan hơn; cấu hình chọn theo CV đã đạt 1.0000 trên test.", "L3")],
              "notes": "Nhóm em ghép mỗi đặc trưng màu với mỗi đặc trưng hình dạng; hình là điểm tốt nhất của từng cặp. "
                       "Cột HOG đậm nhất: ghép với HOG tăng điểm ở mọi đặc trưng màu, còn ghép với vector cạnh hầu như không giúp. "
                       f"Về cách ghép nhóm em đề xuất: khi mỗi cách dùng C tốt nhất của nó, chuẩn hóa từng phần hơn z-score chung ở {fb['LogReg']} trên 30 cặp "
                       f"với Logistic Regression và {fb['Linear SVM']} trên 30 cặp với Linear SVM. "
                       f"Phương án chọn là histogram H-S ghép HOG, Logistic Regression {b['config']}, đạt {f4(b['macro_f1'])}, đứng hạng {L1['selected_rank']} trong {L1['n_configs']} cấu hình. "
                       f"Có {L1['n_within_one_std_of_best']} cấu hình nằm trong một độ lệch chuẩn, nên nhóm em không nói nó hơn hẳn các cấu hình đó."})
    tf = fin("trad_fusion")
    s.append({"key": "td-fusion-test", "title": "4.5 Ghép đặc trưng: đánh giá trên test", "src": ["final/trad_fusion/metrics.json"],
              "lead": f"**Cấu hình:** {tf['config']}, 3844 chiều; học lại trên train + val.",
              "table": test_card("trad_fusion"), "image": cm_counts("trad_fusion"), "ratio": 0.44, "img_h": "0.70\\textheight",
              "notes": f"Trên test, cấu hình ghép đúng cả {n_test('trad_fusion') - tf['n_errors']} trên {n_test('trad_fusion')} ảnh; ma trận nhầm lẫn chỉ có đường chéo. "
                       "Vì không có ảnh sai, trang sau em xem lỗi trên cross-validation."})
    oof = j("select_traditional/trad_fusion/metrics.json")
    n_oof = sum(map(sum, oof["confusion_matrix"])); n_wrong = n_oof - sum(oof["confusion_matrix"][i][i] for i in range(4))
    s.append({"key": "td-fusion-errors", "title": "4.5 Ghép đặc trưng: phân tích lỗi", "image": F / "errors_trad_fusion.png", "ratio": 0.32,
              "src": ["select_traditional/trad_fusion/metrics.json"],
              "bullets": ["Không sai ảnh test nào, nên xem ảnh sai **out-of-fold** của 5-fold CV (cùng cấu hình, mỗi ảnh được đoán bởi mô hình chưa thấy nó)",
                          f"**{n_wrong} / {n_oof} ảnh** train + val bị sai",
                          "Champa_Kola_661: nền trắng gần như không có bóng, khác nền thường gặp",
                          "Sagor_Kola_493, Bangla_Kola_399: quả gần như đen toàn bộ"],
              "notes": "Vì không sai ảnh test nào, em xem ảnh sai out-of-fold của cross-validation: mỗi ảnh train cộng val được đoán bởi mô hình chưa từng thấy nó, "
                       f"và có {n_wrong} trên {n_oof} ảnh bị sai. Các ảnh sai đều khác ảnh điển hình của lớp: một ảnh Champa có nền trắng gần như không bóng, "
                       "hai ảnh có quả gần như đen toàn bộ. Tức lỗi còn lại nằm ở ảnh bất thường, không dồn vào một cặp lớp nào.",
              "handoff": f"Bạn {PRESENTERS['khoa']} sẽ trình bày các CNN huấn luyện sẵn và kiểm tra lại câu hỏi quả hay nền trên CNN."})
    for x in s:
        x.update(who=ME)
    return s


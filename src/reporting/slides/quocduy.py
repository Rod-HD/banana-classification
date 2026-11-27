"""Slide phần riêng của Hoàng Quốc Duy (kế hoạch v2 mục C.2, plan_rebalance mục 3; trang 11-17 và 35-42): đặc trưng màu, KNN, tách nền,
LeNet và LeNet-Dropout. Mỗi hàm trả danh sách slide của một khối liền nhau; build.PARTS ghép theo thứ tự. Cấu hình trên slide đọc từ
src/params.py, số từ results/."""
from __future__ import annotations

from collections import Counter

from ... import params as P
from ...experiments.chung.error_figs import pick
from .helpers import (CNN_RUNS, N_VAL, cm_counts, crop, num, F, PRESENTERS, R, dicts, err_name, err_pairs, errors, f4, fin, j, l1_record, l2_best, l2_mixed, l2_short, n_test,
                      selected, table, test_card, test_rows)

ME = "quocduy"
CODE = "Code: src/features/color.py; tham số: src/params.py"


def methods():
    """Trang 11-17: đặc trưng màu, KNN, tách nền, LeNet (ý tưởng, cách nhóm áp dụng)."""
    s = []
    dims = {d["Đặc trưng"]: d["Số chiều"] for d in dicts("L1/table_single.md")}
    s.append({"key": "qd-color-idea", "title": "Đặc trưng màu: ý tưởng", "image": F / "idea_color.png", "stack": True, "img_h": "0.46\\textheight",
              "bullets": ["Đếm tỉ lệ điểm ảnh rơi vào từng khoảng màu (bin): **histogram màu**; tóm tắt bằng ít số: moment màu, màu chủ đạo",
                          "**Bỏ vị trí:** xáo trộn các ô của ảnh thì histogram không đổi (hình giữa)",
                          "Là **feature vector toàn cục** của cả ảnh, gồm cả quả lẫn nền"],
              "notes": "Đặc trưng màu là đếm: chia không gian màu thành các khoảng gọi là bin, rồi đếm tỉ lệ điểm ảnh rơi vào mỗi bin. "
                       "Xáo trộn các ô của ảnh thì histogram không đổi, tức đặc trưng màu bỏ hẳn vị trí. "
                       "Và vì tính trên toàn ảnh, nó chứa cả màu của nền."})
    rows = [["Đặc trưng", "Cách nhóm dùng", "Số chiều"],
            ["Histogram RGB", f"{P.RGB_BINS} bin mỗi kênh, ghép 3 kênh", dims["Hist RGB"]],
            ["Histogram HSV", f"{P.HSV_BINS} bin cho (H, S, V)", dims["Hist HSV"]],
            ["**Histogram H-S**", f"**{P.HS_BINS} bin cho (H, S), bỏ kênh độ sáng V**", f"**{dims['Hist H-S']}**"],
            ["Moment màu", "trung bình, độ lệch chuẩn, độ xiên × 3 kênh HSV (H/179, S/255, V/255 → 0-1)", dims["Moment màu"]],
            ["Màu chủ đạo", f"k-means k = {P.DOMINANT_K} (khởi tạo k-means++) trên ảnh thu nhỏ {P.DOMINANT_SIZE} × {P.DOMINANT_SIZE}; mỗi cụm (tỉ lệ, R, G, B), RGB/255", dims["Màu chủ đạo"]],
            ["CCV", f"{P.CCV_LEVELS ** 3} màu ({P.CCV_LEVELS} mức mỗi kênh); vùng liên thông từ {100 * P.CCV_TAU:g}% diện tích ảnh là \"liên kết\"", dims["CCV"]]]
    s.append({"key": "qd-color-apply", "title": "Đặc trưng màu: cách nhóm áp dụng", "stack": True, "colspec": "l p{10.4cm} l", "tab_h": "0.50\\textheight",
              "src": ["L1/table_single.md"],
              "lead": f"Ảnh RGB uint8, thang **0-255**, resize {P.IMG_SIZE} × {P.IMG_SIZE}. HSV của OpenCV: H ∈ [0, 180), S, V ∈ [0, 256). Histogram chia tổng = 1; trước bộ phân lớp: z-score.",
              "table": rows,
              "bullets": ["**Khác bài giảng:** thêm Histogram H-S (bỏ kênh V); cả 6 đặc trưng đều đưa vào lưới chọn cấu hình", CODE],
              "links": [("Smith (1978), HSV", "https://doi.org/10.1145/800248.807361"), ("Arthur và Vassilvitskii (2007), k-means++", "https://dl.acm.org/doi/10.5555/1283383.1283494")],
              "why": [("Vì sao Hist HSV dùng (8, 8, 8) bin?", "M3 (bộ phân lớp cố định): 4 bin mỗi kênh kém rõ; 16 bin mỗi kênh làm KNN giảm vì 87% phần tử bằng 0. "
                       "Lưới số bin × bộ phân lớp là L6 (đang bổ sung).", "M3"),
                      ("Vì sao thêm Hist H-S, bỏ kênh V?", "M2: nhân kênh V với 0.6 thì Hist HSV + LogReg sụt 0.673, Hist H-S + LogReg chỉ sụt 0.027 (bảng M2, 3 chữ số): "
                       "bỏ V để bền khi ảnh đổi độ sáng.", "M1-M2")],
              "notes": f"Bảng là sáu đặc trưng màu nhóm em cài đặt. Ảnh đọc vào là ảnh RGB tám bit, thang 0 đến 255, resize về {P.IMG_SIZE}. "
                       "Một chi tiết cần nhớ khi đổi sang HSV bằng OpenCV: kênh H chỉ chạy từ 0 đến 179, nên moment màu chia H cho 179, còn S và V chia cho 255. "
                       "Mỗi histogram chia cho tổng để thành tỉ lệ, rồi z-score từng chiều trước khi vào bộ phân lớp. "
                       "Điểm khác bài giảng là nhóm em thêm histogram H-S, bỏ kênh độ sáng V."})
    s.append({"key": "qd-knn-idea", "title": "KNN: ý tưởng", "image": F / "idea_knn.png", "stack": True, "img_h": "0.50\\textheight",
              "bullets": ["Ảnh mới mang nhãn của **k ảnh train gần nhất** (bỏ phiếu)", "Không học tham số: chỉ lưu ảnh train, tính khoảng cách lúc dự đoán",
                          "Kết quả phụ thuộc k, độ đo khoảng cách và cách chuẩn hóa đặc trưng"],
              "notes": "KNN không học tham số nào: nó lưu toàn bộ ảnh train, gặp ảnh mới thì tìm các ảnh train gần nhất và lấy nhãn theo bỏ phiếu. "
                       "Hình vẽ với k bằng 1 và khoảng cách Manhattan như nhóm chốt."})
    l1 = j("L1/metrics.json")
    nk = Counter(r["feature"] for r in l1 if r["clf"] == "knn" and r["family"] != "ghép")
    scal = {("euclidean", "standard"): "z-score + Euclidean", ("manhattan", "standard"): "z-score + Manhattan", ("euclidean", "unit"): "vector đơn vị + Euclidean",
            ("euclidean", "hellinger"): "Hellinger (chỉ đặc trưng histogram)"}
    s.append({"key": "qd-knn-apply", "title": "KNN: cách nhóm áp dụng", "stack": True, "colspec": "l p{10.6cm}", "src": ["L1/metrics.json"],
              "table": [["Yếu tố", "Các mức (chạy mọi tổ hợp)"],
                        ["Số láng giềng k", ", ".join(map(str, P.KNN_K))],
                        ["Chuẩn hóa + độ đo", "; ".join(scal[x] for x in P.KNN_SCALINGS)],
                        ["Cách bình chọn", "số đông; ưu tiên điểm gần (trọng số 1 / khoảng cách)"],
                        ["Tìm láng giềng", f"tìm trực tiếp trên mọi ảnh train ({P.KNN_DEFAULT['algorithm']})"],
                        ["Số cấu hình mỗi đặc trưng", f"{min(nk.values())} đến {max(nk.values())}, chấm bằng {P.N_FOLDS}-fold CV trên train + val"]],
              "bullets": ["**Hellinger** (ngoài bài giảng): Euclidean trên căn bậc hai của histogram",
                          "Code: src/models/traditional.py (make_clf), lưới: src/experiments/chung/grid.py (clf_grid); tham số: src/params.py"],
              "links": [("Arandjelović và Zisserman (2012), Hellinger", "https://doi.org/10.1109/CVPR.2012.6248018"),
                        ("Cover và Hart (1967), KNN", "https://doi.org/10.1109/TIT.1967.1053964")],
              "why": [("Vì sao không dùng quy tắc k bằng số lớp cộng một, hay chọn k theo kinh nghiệm?", "Nhóm em chọn k bằng CV trong lưới L1 chứ không đặt trước; P1 (bộ phân lớp cố định) "
                       "cho thấy k = 1 tốt nhất với cả ba đặc trưng thử, hơn k = 5 (bảng P1). Kết quả chọn k ở trang chọn cấu hình 4.3.", "P1-P3")],
              "notes": f"Nhóm em không chọn sẵn k hay độ đo theo kinh nghiệm, mà đưa cả ba yếu tố vào lưới: {len(P.KNN_K)} giá trị k, {len(P.KNN_SCALINGS)} cách chuẩn hóa kèm độ đo, "
                       f"và {len(P.KNN_WEIGHTS)} cách bình chọn. Thứ nằm ngoài bài giảng là khoảng cách Hellinger: lấy căn bậc hai từng bin của histogram rồi tính Euclidean. "
                       f"Mỗi đặc trưng có từ {min(nk.values())} đến {max(nk.values())} cấu hình KNN, tất cả chấm bằng {P.N_FOLDS}-fold cross-validation."})
    s.append({"key": "qd-segment", "title": "Tách nền (phân đoạn): ý tưởng và cách nhóm áp dụng", "image": crop("S1_segmentation", (0, 97, 1617, 311), (0, 530, 1617, 748), (0, 1622, 1617, 1840)), "ratio": 0.31,   # 3 hàng của hình S1
              "lead": f"Cột của hình (trái → phải): ảnh gốc; ngưỡng cố định {P.SEGMENT['global_t']}; Otsu ảnh xám; ngưỡng thích nghi; k-means màu (k = {P.SEGMENT['kmeans_k']}); "
                      "Otsu trên khoảng cách màu; cách nhóm dùng (thêm hậu xử lý).",
              "bullets": ["Tách điểm ảnh thành quả và nền; so 6 mask (6 cột) thuộc 4 nhóm cách: ngưỡng cố định, ngưỡng thích nghi, k-means màu (đã học, bài 12) và Otsu (3 cột; ngoài bài giảng: tự chọn ngưỡng làm phương sai giữa hai nhóm lớn nhất)",
                          f"Nhóm dùng **Otsu trên khoảng cách màu Lab tới màu nền** (màu nền = trung vị viền {P.SEGMENT['border_ring']} px của ảnh)",
                          "Dùng vào 2 việc: kiểm tra mô hình nhìn quả hay nền (S2); làm một yếu tố của lưới (L5)"],
              "links": [("Otsu (1979)", "https://doi.org/10.1109/TSMC.1979.4310076")],
              "why": [("Vì sao Otsu trên khoảng cách màu?", "S1 (400 ảnh, không có nhãn mask): số mảnh rời ngang k-means (trung bình 2.5) và ít lỗ thủng nhất; ngưỡng cố định 127 "
                       "và ngưỡng thích nghi cắt nhầm phần vỏ sáng màu thành nền, vì trên ảnh xám vỏ vàng sáng gần bằng nền.", "S1"),
                      ("Vì sao không tách nền trong pipeline chính?", "Tách nền làm mô hình bớt dựa vào nền nhưng giảm điểm trên ảnh gốc (nhánh X-a); lưới đầy đủ là L5 (đang bổ sung).", None)],
              "notes": "Đặc trưng màu chứa cả màu nền, nên nhóm em cần tách quả khỏi nền; đây là phân đoạn ảnh đã học ở bài 12. "
                       "Nhóm em so ba cách đã học với Otsu, cách nằm ngoài bài giảng. "
                       "Ngưỡng cố định và ngưỡng thích nghi trên ảnh xám hay cắt nhầm phần vỏ sáng màu thành nền, nên nhóm em dựa vào màu: "
                       "lấy màu nền từ viền ảnh, tính khoảng cách màu Lab tới màu nền, rồi dùng Otsu để chọn ngưỡng."})
    s.append({"key": "qd-lenet-idea", "title": "LeNet: ý tưởng", "image": F / "idea_lenet.png", "stack": True, "img_h": "0.50\\textheight",
              "bullets": ["Tích chập và gộp (pooling) xen kẽ rồi kết nối đầy đủ: **mạng tự học bộ lọc** từ ảnh train, không thiết kế đặc trưng bằng tay",
                          "Đặc trưng do mạng sinh ra là **embedding**; huấn luyện từ đầu (trọng số khởi tạo ngẫu nhiên)"],
              "notes": "LeNet là mạng tích chập nhỏ đã học trên lớp: các lớp tích chập và gộp xen kẽ để rút đặc trưng, cuối cùng là các lớp kết nối đầy đủ để phân lớp. "
                       "Nhóm em huấn luyện từ đầu, trọng số khởi tạo ngẫu nhiên."})
    lr, ep, pat = P.CNN_TRAIN["a_lenet"]
    # cấu hình và số tham số đọc từ metrics.json của run (biến thể chốt sau lưới L2 và bản ảnh 64 chốt ban đầu), không gõ tay
    fl, fd = (j(f"cnn/{P.CNN_FINAL[m][0]}/metrics.json") for m in ("a_lenet", "a_dropout"))
    l64 = j("cnn/a_lenet/metrics.json")
    grid = " / ".join(dict.fromkeys(c[0].split("×")[0] for c in CNN_RUNS["a_lenet"]["cells"]))
    assert l64["input_size"] != fl["input_size"] and not fd["dropout"] and fl["augment"] and fd["augment"], "chữ trên slide viết cho biến thể chốt hiện tại"
    s.append({"key": "qd-lenet-apply", "title": "LeNet và LeNet-Dropout: cách nhóm áp dụng", "stack": True, "colspec": "l p{6.6cm} p{6.6cm}", "tab_h": "0.58\\textheight",
              "src": [f"cnn/{P.CNN_FINAL[m][0]}/metrics.json" for m in ("a_lenet", "a_dropout")] + ["cnn/a_lenet/metrics.json"],
              "table": [["", "a_lenet", "a_dropout"],
                        ["Kiến trúc", "Conv(6, 5×5) → Pool → Conv(16, 5×5) → Pool → Dense(120) → Dense(84) → Softmax(4)",
                         f"Conv(32, 5×5) → Pool → Conv(16, 5×5) → Pool → Dense(128) → Dropout({P.DROPOUT['a_dropout']}) → Dense(64) → Softmax(4)"],
                        ["Ảnh vào", f"RGB; lưới {grid}; **chốt {fl['input_size']} × {fl['input_size']}**",
                         f"RGB {fd['input_size']} × {fd['input_size']}"],
                        ["Thang giá trị", "0-255 vào, lớp Rescaling(1/255) trong mô hình → **0-1**", "0-255 vào, lớp Rescaling(1/255) trong mô hình → **0-1**"],
                        ["Số tham số", f"{fl['params']['total']} (ảnh {fl['input_size']}); {l64['params']['total']} (ảnh {l64['input_size']})", str(fd["params"]["total"])],
                        ["Biến thể chốt sau lưới", f"ảnh {fl['input_size']} + tăng cường", "**bỏ Dropout** + tăng cường"],
                        ["Huấn luyện", f"Adam, lr {num(lr)}, lô {P.BATCH}, tối đa {ep} epoch, dừng sớm sau {pat} epoch theo macro-F1 val",
                         f"Adam, lr {num(P.CNN_TRAIN['a_dropout'][0])}, lô {P.BATCH}, dừng sớm theo macro-F1 val"]],
              "bullets": [f"**Ngoài bài giảng:** Dropout (Srivastava và cộng sự, 2014): tắt ngẫu nhiên {P.DROPOUT['a_dropout']:.0%} nơ-ron khi huấn luyện. "
                          f"Tăng cường ảnh: lật, xoay ±{P.AUGMENT['rotation_deg']}°, phóng to thu nhỏ ±{P.AUGMENT['zoom']:.0%}, chỉ trên train",
                          "Ảnh vào, có Dropout, có tăng cường: chọn trên val trong lưới đầy đủ (mục 4.4). Code: src/models/cnn/models.py; tham số: src/params.py"],
              "links": [("Srivastava và cộng sự (2014), Dropout", "https://jmlr.org/papers/v15/srivastava14a.html"),
                        ("LeCun và cộng sự (1998), LeNet", "https://doi.org/10.1109/5.726791")],
              "why": [("Vì sao ảnh 64 rồi chốt 128?", "Lưới L2: không tăng cường thì 64 × 64 tốt nhất; có tăng cường thì 128 × 128 tốt nhất trên val (bảng ở trang chọn cấu hình).", None),
                      ("Vì sao lr 1e-3, batch 32?", "Nói thật: đó là mặc định của Adam và ví dụ bài giảng, chưa có lưới. Lưới lr là L7 (đang bổ sung).", None),
                      ("LeNet bài giảng nhận ảnh xám 32 × 32, sao nhóm dùng ảnh màu?", "Màu là đặc trưng mạnh của bài toán (Hist HSV đứng đầu đặc trưng đơn). "
                       "Chưa có thực nghiệm huấn luyện trên ảnh xám (L7 tùy chọn, cờ --gray).", None)],
              "notes": "Nhóm em có hai mô hình học từ đầu. a_lenet theo LeNet-5 của bài giảng, dùng ReLU và max pooling, đổi đầu vào thành ảnh màu và lớp ra thành bốn lớp; "
                       "a_dropout có thêm Dropout sau lớp Dense 128. "
                       f"Cả hai huấn luyện bằng Adam, learning rate {num(lr)}, lô {P.BATCH}, dừng sớm khi macro-F1 val không tăng sau {pat} epoch. "
                       "Ngoài bài giảng là Dropout và tăng cường ảnh, chỉ áp lên ảnh train. "
                       "Kích thước ảnh, Dropout và tăng cường được chọn bằng lưới đầy đủ: "
                       f"biến thể chốt là a_lenet ảnh {fl['input_size']} có tăng cường, và a_dropout bỏ Dropout, có tăng cường.",
              "handoff": f"Tiếp theo, bạn {PRESENTERS['thaiduy']} trình bày đặc trưng hình dạng và bộ phân lớp tuyến tính."})
    for x in s:
        x.update(who=ME)
    return s


def experiments():
    """Trang 35-42: đặc trưng màu, tách nền, LeNet: chọn cấu hình, test, phân tích lỗi."""
    s = []
    rows = table("L1/table_single.md", ["Đặc trưng", "Số chiều", "Số cấu hình", "KNN", "LogReg", "Linear SVM"], keep=lambda d: d["Họ"] == "màu")
    rec = l1_record("trad_color"); col = {"knn": 3, "logreg": 4, "svm": 5}[rec["clf"]]
    rows = [rows[0]] + [[f"**{c}**" if r[0] == rec["feature"] and i == col else c for i, c in enumerate(r)] for r in rows[1:]]
    n_cfg = sum(int(r[2]) for r in rows[1:])
    knn_best = {}
    for r in j("L1/metrics.json"):
        if r["family"] == "màu" and r["clf"] == "knn" and r["macro_f1"] > knn_best.get(r["feature"], {"macro_f1": -1})["macro_f1"]:
            knn_best[r["feature"]] = r
    k1 = sum(r["cfg"]["cparams"]["n_neighbors"] == 1 for r in knn_best.values())
    sel = selected("trad_color")
    fac = {d["Yếu tố"]: d for d in dicts("L1/table_factors.md")}
    oof = j("select_traditional/trad_fusion/metrics.json")["confusion_matrix"]; n_dev = sum(map(sum, oof))
    cells = sorted(((float(c.strip("*").split(" ±")[0]), r[0], h) for r in rows[1:] for h, c in zip(rows[0][3:], r[3:])), reverse=True)
    assert cells[0][0] - cells[1][0] < sel["cv_macro_f1_std"], "lời nói viết cho trường hợp hai ô đầu chênh nhỏ hơn độ lệch chuẩn"
    kk = [fac[f"Số láng giềng k={k} so với k=1"]["B tốt hơn"] for k in (3, 5, 7, 9)]
    man, unit, vote = fac["Độ đo KNN (z-score)"], fac["Chuẩn hóa cho KNN, đặc trưng đơn"], fac["Cách bình chọn KNN"]
    s.append({"key": "qd-color-dev", "title": "4.3 Đặc trưng màu: chọn cấu hình trên dev", "stack": True, "tab_h": "0.44\\textheight",
              "src": ["L1/table_single.md", "select_traditional/selected.json"],
              "lead": f"Macro-F1 (trung bình ± độ lệch chuẩn qua {P.N_FOLDS} fold) của cấu hình tốt nhất mỗi bộ phân lớp, trên {n_dev} ảnh train + val; {n_cfg} cấu hình. "
                      f"KNN tốt nhất ở k = 1 với {k1}/{len(knn_best)} đặc trưng.",
              "table": rows,
              "bullets": [f"**Phương án chọn:** {sel['name']}: **{f4(sel['cv_macro_f1'])} ± {f4(sel['cv_macro_f1_std'])}**"],
              "pending": ["L6"],
              "why": [("Vì sao KNN dùng k = 1?", f"L1, so từng cặp cấu hình chỉ khác k: k = 3, 5, 7, 9 kém k = 1 ở {kk[0]} đến {kk[-1]} số cặp. "
                       "Điều kiện: mỗi quả chụp nhiều mặt nên láng giềng gần nhất thường là ảnh khác của chính quả đó.", "L1-factors"),
                      ("Vì sao Manhattan trên z-score?", f"Manhattan hơn Euclidean (cùng z-score) ở {man['A tốt hơn']} số cặp, trung bình {man['Chênh macro-F1 trung bình (A - B)']}; z-score hơn vector đơn vị ở {unit['B tốt hơn']} số cặp.", "L1-factors"),
                      ("Vì sao ưu tiên điểm gần?", f"Hơn bình chọn số đông ở {vote['A tốt hơn']} số cặp, kém ở {vote['B tốt hơn']} (k = 1 thì hai cách trùng nhau).", "L1-factors")],
              "notes": f"Sang phần thực nghiệm của em. Mỗi ô trong bảng là cấu hình tốt nhất của một cặp đặc trưng và bộ phân lớp, lấy trong lưới {n_cfg} cấu hình, "
                       f"chấm bằng {P.N_FOLDS}-fold cross-validation trên train cộng val. "
                       "KNN thắng rõ ở đặc trưng ít chiều như moment màu, còn với histogram HSV thì Logistic Regression nhỉnh hơn. "
                       f"Với KNN, cả {k1} đặc trưng màu đều tốt nhất ở k bằng 1. "
                       f"Phương án chọn là {sel['name']}, đạt {f4(sel['cv_macro_f1'])}. Ô thứ hai là {cells[1][2]} trên {cells[1][1]}, đạt {cells[1][0]:.4f}, "
                       "chênh nhỏ hơn độ lệch chuẩn, nên hai ô này chưa đủ cơ sở phân biệt; nhóm em giữ ô có điểm CV cao nhất."})
    s.append({"key": "qd-color-test", "title": "4.3 Đặc trưng màu: đánh giá trên test", "src": ["final/trad_color/metrics.json"],
              "lead": f"**Cấu hình:** {fin('trad_color')['config']}; học lại trên train + val.",
              "table": test_card("trad_color"), "image": cm_counts("trad_color"), "ratio": 0.44, "img_h": "0.70\\textheight",
              "notes": f"Học lại trên train cộng val rồi chấm test: đúng {n_test('trad_color') - fin('trad_color')['n_errors']} trên {n_test('trad_color')} ảnh, "
                       f"macro-F1 {f4(fin('trad_color')['macro_f1'])}; ma trận nhầm lẫn chỉ có hai ô ngoài đường chéo."})
    e = errors("trad_color")
    s.append({"key": "qd-color-errors", "title": "4.3 Đặc trưng màu: phân tích lỗi", "image": F / "errors_trad_color.png", "ratio": 0.34, "src": ["final/errors.csv"],
              "bullets": [f"{len(e)} ảnh sai: " + "; ".join(f"{err_name(r)} ({r['true'].split()[0]} → {r['pred'].split()[0]}, xác suất {f4(float(r['prob_pred']))})" for r in e),
                          "Sagor_Kola_277: quả chiếm gần hết khung ảnh, vỏ có nhiều mảng thâm đen",
                          "Bangla_Kola_345: quả nhỏ, chiếm phần nhỏ của ảnh; mô hình đoán sang Sabri (lớp có quả nhỏ) với xác suất thấp"],
              "notes": f"Đặc trưng màu chỉ sai {len(e)} ảnh, và cả hai lỗi giải thích được bằng chính tính chất của histogram. "
                       "Ảnh Sagor bị đoán thành Champa có quả chiếm gần hết khung và nhiều mảng thâm đen, nên phân bố màu lệch hẳn khỏi ảnh Sagor thường gặp. "
                       f"Ảnh Bangla bị đoán thành Sabri có quả rất nhỏ, phần lớn histogram là màu nền; mô hình cũng không chắc, xác suất chỉ {f4(float(e[-1]['prob_pred']))}."})
    s2 = j("S2/metrics.json")
    cfgs = [(next(k.split("|")[0] for k in s2 if mark in k), name) for mark, name in
            (("[màu tốt nhất]", "Hist HSV + LogReg (màu, vừa chốt)"), ("HOG 64×128 + LogReg", "HOG + LogReg"), ("[truyền thống tốt nhất]", "Hist H-S + HOG + LogReg (ghép)"))]
    areas = ("Toàn ảnh", "Chỉ vùng chuối", "Chỉ vùng nền")
    mf = lambda k, a: s2[f"{k}|{a}"]["macro_f1"]
    sds = [s2[f"{k}|{a}"]["macro_f1_std"] for k, _ in cfgs for a in areas]
    (kc, _), (kh, _), (kf, _) = cfgs
    assert mf(kc, "Chỉ vùng chuối") > mf(kc, "Chỉ vùng nền") and all(mf(k, "Chỉ vùng nền") > mf(k, "Chỉ vùng chuối") for k in (kh, kf)), \
        "lời nói viết cho: màu thì vùng chuối hơn vùng nền; HOG và ghép thì ngược lại"
    c_hsv, c_hog = (s2[next(k for k in s2 if k.startswith(p))]["macro_f1"] for p in ("Hist HSV (8,8,8) của 4 góc", "HOG của 4 góc"))
    bg = [mf(k, "Chỉ vùng nền") for k, _ in cfgs]
    s.append({"key": "qd-background", "title": "4.3 Tách nền: mô hình nhìn quả hay nhìn nền?", "stack": True, "tab_h": "0.30\\textheight",   # không đặt biểu đồ: số đã có trong bảng (biểu đồ ghi 3 chữ số, nhãn trục quá nhỏ khi chiếu); hình đủ ở phụ lục S2
              "src": ["S2/metrics.json"],
              "lead": f"Macro-F1 {P.N_FOLDS}-fold CV khi rút đặc trưng trên từng vùng ảnh (mask Otsu trên khoảng cách màu); giữ cấu hình, chỉ đổi vùng ảnh. "
                      f"Độ lệch chuẩn qua các fold từ {f4(min(sds))} đến {f4(max(sds))}.",
              "table": [["Cấu hình", "Toàn ảnh", "Chỉ vùng chuối", "Chỉ vùng nền"]] + [[name, *(f4(mf(k, a)) for a in areas)] for k, name in cfgs],
              "bullets": [f"Chỉ 4 góc ảnh 64 × 64, không cần mask: Hist HSV {f4(c_hsv)}, HOG {f4(c_hog)}",
                          f"Chỉ nhìn nền vẫn đạt {f4(min(bg))} đến {f4(max(bg))}: **dữ liệu thiên lệch theo bối cảnh chụp** (mỗi giống có nền và cỡ quả riêng)",
                          "Biểu đồ và ví dụ ba phiên bản ảnh: {PL:S2}"],
              "pending": ["L5"],
              "why": [("Tách nền rồi kết quả tăng hay giảm?", "S2: chỉ vùng chuối thấp hơn toàn ảnh, vì mô hình đang dùng cả thông tin nền. L5 đưa tách nền và cắt vùng quả vào lưới (đang bổ sung).", "S2")],
              "notes": "Histogram màu tính trên cả ảnh, nên em tự thiết kế thực nghiệm này để xem mô hình nhìn quả hay nhìn nền: giữ nguyên cấu hình, chỉ đổi vùng ảnh. "
                       f"Với đặc trưng màu vừa chốt, chỉ vùng chuối đạt {f4(mf(kc, 'Chỉ vùng chuối'))}, còn chỉ vùng nền vẫn đạt {f4(mf(kc, 'Chỉ vùng nền'))}. "
                       f"Với HOG và cấu hình ghép của bạn {PRESENTERS['thaiduy']}, chỉ vùng nền còn cao hơn chỉ vùng chuối. "
                       "Nghĩa là mỗi giống được chụp với nền và cỡ quả riêng, và mô hình học cả điều đó."})
    lb, db = l2_best("a_lenet"), l2_best("a_dropout")
    dv = {l2_short(d["Cấu hình"]): float(d["Macro-F1 val"]) for d in dicts("L2/table_a_dropout.md")}
    drop = [dv[f"có Dropout, {a} tăng cường"] - dv[f"không Dropout, {a} tăng cường"] for a in ("không", "có")]
    n128 = j("cnn/a_lenet_s128_aug/metrics.json")["params"]["total"]
    s.append({"key": "qd-lenet-dev", "title": "4.4 LeNet và LeNet-Dropout: chọn cấu hình trên val", "stack": True, "tab_h": "0.64\\textheight", "bsize": "\\footnotesize",
              "src": ["L2/table_a_lenet.md", "L2/table_a_dropout.md"],
              "lead": "371 ảnh val, mỗi ô một lần huấn luyện (seed 42). In đậm: cao nhất trên val. \"Chốt ban đầu\": khi mới đổi từng yếu tố một.",
              "table": l2_mixed(["a_lenet", "a_dropout"]),
              "bullets": [f"**Phương án chọn:** a_lenet {lb['Cấu hình'].lower()} ({lb['Macro-F1 val']}); a_dropout **bỏ Dropout**, có tăng cường ({db['Macro-F1 val']})"],
              "pending": ["L7"],
              "why": [("Vì sao ảnh 128 có tăng cường?", "Hai yếu tố tương tác: không tăng cường thì 64 × 64 tốt nhất; có tăng cường thì 128 × 128 tốt nhất. "
                       f"Ảnh 128 làm mô hình có {n128} tham số; không tăng cường thì khớp hết train (accuracy train 1.0000). Chỉ hơn chốt ban đầu 2 ảnh val, test cùng sai 7 ảnh.", "L2-switch"),
                      ("Vì sao bỏ Dropout?", f"Theo số liệu: bỏ Dropout cao hơn ở cả hai mức tăng cường (Dropout làm macro-F1 val đổi {drop[0]:+.4f} và {drop[1]:+.4f}) "
                       "và qua 3 seed không tăng cường (N3: có Dropout 0.941 ± 0.005, không Dropout 0.953 ± 0.006, bảng 3 chữ số). "
                       "Nhóm em chưa có thí nghiệm tách nguyên nhân; một khả năng là dừng sớm theo val (cộng tăng cường) đã đủ điều chuẩn nên Dropout 0.5 thành thừa, "
                       "làm mô hình khớp kém đi. Không dùng lập luận \"tham số nằm trước Dropout\" (câu Q12 của kịch bản).", "N3-N5"),
                      ("Quy tắc đổi biến thể?", "Ghi trước khi chạy lưới: chọn theo macro-F1 val, chốt ban đầu bị thay nếu lưới cao hơn. 3/4 lần đổi chỉ chênh 0 đến 2 ảnh val, "
                       "nằm trong nhiễu giữa các seed (0.005 đến 0.006); chỉ a_dropout (9 ảnh val) vượt nhiễu. L7 thêm lr và 3 seed.", "L2-switch")],
              "notes": f"Với hai CNN học từ đầu, nhóm em chạy đủ mọi tổ hợp, mỗi ô một lần huấn luyện, chấm trên {N_VAL} ảnh val. "
                       "Với a_lenet, hai yếu tố tương tác với nhau: không tăng cường thì ảnh 64 tốt nhất, còn ảnh 128 khớp hết train và tụt điểm; "
                       f"có tăng cường thì ảnh 128 lại tốt nhất, đạt {lb['Macro-F1 val']}. "
                       "Với a_dropout, kết quả trái với dự đoán của nhóm em: bỏ Dropout lại cao hơn ở cả hai mức tăng cường; "
                       f"ô tốt nhất là không Dropout, có tăng cường, đạt {db['Macro-F1 val']}. "
                       "Theo quy tắc ghi trước khi chạy, ô có macro-F1 val cao nhất được chốt, nên cả hai mô hình đều đổi so với cấu hình chốt ban đầu. "
                       "Cột test chỉ để đối chiếu, không dùng để chọn."})
    s.append({"key": "qd-lenet-test", "title": "4.4 LeNet và LeNet-Dropout: đánh giá trên test", "src": ["final/a_lenet/metrics.json", "final/a_dropout/metrics.json"],
              "lead": "Biến thể chốt sau lưới, học trên train, chấm 371 ảnh test. Hình: ma trận nhầm lẫn của a_lenet.",
              "table": test_rows(["a_lenet", "a_dropout"], {"a_lenet": "a_lenet (128, tăng cường)", "a_dropout": "a_dropout (không Dropout, tăng cường)"}),
              "image": R / "final" / "a_lenet" / "confusion_matrix.png", "stack": True, "tab_h": "0.20\\textheight", "img_h": "0.48\\textheight",
              "notes": f"Trên test, a_lenet đúng {n_test('a_lenet') - fin('a_lenet')['n_errors']} ảnh, a_dropout đúng {n_test('a_dropout') - fin('a_dropout')['n_errors']} ảnh "
                       f"trên {n_test('a_lenet')}. Khoảng tin cậy của hai mô hình chồng lên nhau nên nhóm em không nói mô hình nào hơn. "
                       "Ma trận của a_lenet cho thấy lỗi dồn vào lớp Bangla Kola, lớp ít ảnh nhất."})
    hard = {d["Ảnh"].rsplit("/", 1)[-1].rsplit(".", 1)[0]: d["Số mô hình sai / 9"] for d in dicts("final/table_hard_images.md")}
    for m, key, name in (("a_lenet", "qd-lenet-errors", "LeNet"), ("a_dropout", "qd-dropout-errors", "LeNet-Dropout")):
        e = errors(m); other = {err_name(r) for r in errors("a_dropout" if m == "a_lenet" else "a_lenet")}
        both = [err_name(r) for r in e if err_name(r) in other]
        pairs = err_pairs(m); conf = sum(float(r['prob_pred']) > 0.8 for r in e)
        shown = {r["path"] for r in pick([{**r, "prob_pred": float(r["prob_pred"])} for r in e])}   # 6 ảnh của hình lỗi (error_figs.pick)
        hidden = [r for r in e if float(r["prob_pred"]) > 0.8 and r["path"] not in shown]
        top_cls = Counter(r["true"] for r in e).most_common(1)[0][0]
        if m == "a_lenet":
            say = (f"a_lenet sai {len(e)} ảnh, nhiều nhất là cặp {pairs[0][0].replace('→', 'bị đoán thành')} với {pairs[0][1]} ảnh, và lỗi dồn vào lớp {top_cls}. "
                   f"{len(both)} trong {len(e)} ảnh này cũng bị a_dropout đoán sai, tức lỗi đến từ ảnh khó. "
                   f"Ảnh khó nhất là Sabri_Kola_5, bị {hard['Sabri_Kola_5']} trên chín mô hình đoán sai: quả to, nhiều vết đen lớn trên nền sáng. "
                   f"Đáng lo hơn là {conf} ảnh sai với xác suất trên 0.8, tức mô hình sai mà vẫn tự tin.")
        else:
            say = (f"a_dropout sai {len(e)} ảnh, ít hơn a_lenet {len(errors('a_lenet')) - len(e)} ảnh" + ("; mỗi cặp nhầm chỉ có một ảnh. " if all(n == 1 for _, n in pairs) else ". ")
                   + f"Nhưng {len(both)} trong {len(e)} ảnh sai trùng với a_lenet: hai mạng học từ đầu cùng vấp ở những ảnh khác ảnh điển hình. "
                   f"Có {conf} ảnh sai với xác suất trên 0.8. Bỏ Dropout, thêm tăng cường giúp bớt lỗi, nhưng không sửa được các ảnh khó này.")
        s.append({"key": key, "title": f"4.4 {name}: phân tích lỗi", "image": F / f"errors_{m}.png", "ratio": 0.34, "src": ["final/errors.csv"],
                  "bullets": [f"**{len(e)} ảnh sai**; cặp nhầm: " + ", ".join(f"{p} {n}" for p, n in err_pairs(m)),
                              f"{len(both)}/{len(e)} ảnh cũng bị {'LeNet-Dropout' if m == 'a_lenet' else 'LeNet'} đoán sai: " + ", ".join(both),
                              "Ảnh bị nhiều mô hình cùng sai: " + ", ".join(f"{n} ({hard[n]}/9)" for n in map(err_name, e) if n in hard),
                              f"Sai mà tự tin: {conf}/{len(e)} ảnh có xác suất của lớp đoán sai trên 0.8"
                              + (" (không có trong hình: " + ", ".join(f"{err_name(r)}, {f4(float(r['prob_pred']))}" for r in hidden) + ")" if hidden else "")],
                  "notes": say, **({"why": [("Biến thể chốt bỏ Dropout, sao vẫn gọi là LeNet-Dropout?", "a_dropout là tên mô hình trong lưới L2; ngoài Dropout, nó khác a_lenet ở "
                                              "32 bộ lọc lớp tích chập đầu (a_lenet: 6) và hai lớp Dense 128, 64 (a_lenet: 120, 84). Lưới chọn bỏ Dropout nên tên chỉ còn là tên mô hình.", None)]}
                                     if m == "a_dropout" else {})})
    s[-1]["handoff"] = f"Phần thực nghiệm tiếp theo là cạnh, HOG và ghép đặc trưng, do bạn {PRESENTERS['thaiduy']} trình bày."
    for x in s:
        x.update(who=ME)
    return s

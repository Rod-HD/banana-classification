"""Slide phần riêng của Hoàng Quốc Duy (phần 2): HOG, Logistic Regression, ghép đặc trưng, đánh giá và chọn mô hình (I1, L3, quy tắc 1 ĐLC, L4a-c);
mô hình cuối trad_hog, trad_fusion. Mỗi hàm trả danh sách slide của một khối liền nhau; build.PARTS ghép theo thứ tự."""
from __future__ import annotations

from ... import params as P
from ...config import CLASS_NAMES
from .helpers import (SHORT, crop, num, F, PRESENTERS, dicts, err_name, errors, f4, fin, j, n_test, ref, rule_row, selected, test_lead, N_MODELS)

ME = "quocduy"
RULE_CODES = ("L4a", "L4b", "L4c", "L5", "L6", "L9", "L10")   # mọi lưới bổ sung truyền thống có table_rule.md


def _m(cell: str) -> float:
    """Số đầu của một ô bảng dạng "0.9550 ± 0.0147" hoặc "+0.0090"."""
    return float(cell.split(" ±")[0])


def methods():
    """HOG, Logistic Regression, ghép đặc trưng, chọn mô hình: ý tưởng (HOG, LogReg, ghép) và cách nhóm áp dụng; chọn mô hình là quy trình, không có slide ý tưởng."""
    s = []
    L1 = j("L1/summary.json")
    single = dicts("L1/table_single.md")
    dims = {d["Đặc trưng"]: d["Số chiều"] for d in single}
    c2 = j("C2/metrics.json")
    drop = lambda k, v: c2[k]["variants"][v]["drop_macro_f1"]
    hn, hr = "HOG, chuẩn hóa block L2+logreg", "HOG, không chuẩn hóa block+logreg"
    sat = next(float(d["Tỉ lệ điểm ảnh bão hòa (kênh lớn nhất = 255)"]) for d in dicts("C2/table_saturation.md") if d["Ảnh"] == "V×1.4")
    assert drop(hn, "v0.6") < drop(hr, "v0.6") and drop(hn, "v1.4") > drop(hr, "v1.4"), "lời nói viết cho: chuẩn hóa block giúp khi làm tối, không giúp khi tăng sáng (C2)"
    c4 = j("C4/metrics.json")
    occ = lambda k: c4[k]["variants"]["occlude25"]["drop_macro_f1"]
    assert occ("HOG 64×128+logreg") < occ("Cạnh Sobel+logreg"), "lý giải viết cho: HOG bền hơn vector cạnh khi bị che (C4)"
    s.append({"key": "qd-hog-idea", "title": "HOG: ý tưởng", "image": F / "idea_hog.png", "stack": True, "img_h": "0.54\\textheight",
              "bullets": ["Chia ảnh thành ô nhỏ (cell); trong mỗi ô đếm **hướng gradient** theo histogram",
                          "Chuẩn hóa theo khối (block): bền khi ảnh tối đi; tăng sáng mạnh làm điểm ảnh bão hòa, mất cạnh (C2)"],
              "why": [("Chuẩn hóa khối giúp tới đâu?", f"C2, LogReg: làm tối (V×0.6) thì HOG có chuẩn hóa sụt {f4(drop(hn, 'v0.6'))}, bỏ chuẩn hóa sụt {f4(drop(hr, 'v0.6'))}. "
                       f"Tăng sáng (V×1.4) thì bản có chuẩn hóa sụt {f4(drop(hn, 'v1.4'))}: khoảng {sat * 100:.0f}% điểm ảnh bão hòa, cạnh biến mất.", "C2"),
                      ("HOG có bền khi quả bị che không?", f"C4 (che 25% diện tích, LogReg): HOG sụt {f4(occ('HOG 64×128+logreg'))}, vector cạnh Sobel sụt {f4(occ('Cạnh Sobel+logreg'))}: "
                       "histogram theo từng ô bền hơn tổng theo hàng, cột.", "C4")],
              "notes": "Phần của em gồm HOG, Logistic Regression, ghép đặc trưng, và cách nhóm đánh giá, chọn mô hình. "
                       "Vector cạnh của bạn Thái Duy chỉ dùng độ lớn gradient; HOG dùng thêm hướng của cạnh, đếm theo từng ô rồi chuẩn hóa theo khối. Thí nghiệm C2: làm tối ảnh thì HOG có chuẩn hóa gần như không sụt; "
                       f"tăng sáng mạnh thì khoảng {sat * 100:.0f} phần trăm điểm ảnh bão hòa, cạnh mất đi, nên HOG vẫn sụt."})
    hp = P.HOG
    nbx, nby = hp["size"][0] // hp["cell"] - hp["block"] + 1, hp["size"][1] // hp["cell"] - hp["block"] + 1
    hog_d = nbx * nby * hp["block"] ** 2 * hp["bins"]
    c3 = {(d["Kích thước ảnh (rộng×cao)"], d["Cell"], d["Số bin"]): d for d in dicts("C3/table.md")}
    lr3 = lambda sz, cell, b: _m(c3[(sz, cell, b)]["LogReg"])
    base, cell16, big = lr3("64×128", "8×8", "9"), lr3("64×128", "16×16", "9"), lr3("128×128", "8×8", "9")
    bins = [lr3("64×128", "8×8", b) for b in ("6", "9", "12")]
    dim_ratio = int(c3[("128×128", "8×8", "9")]["Số chiều"]) / int(c3[("64×128", "8×8", "9")]["Số chiều"])
    assert base - cell16 > 0.02 and max(bins) - min(bins) < 0.005 and abs(big - base) < 0.005, "lời nói viết cho: chỉ cell tạo khác biệt rõ (C3)"
    hard = next(_m(d["LogReg"]) for d in dicts("C3/table_variants.md") if "phiếu cứng" in d["Biến thể"])
    l4c = rule_row("L4c")
    s.append({"key": "qd-hog-apply", "title": "HOG: cách nhóm áp dụng", "stack": True, "colspec": "l p{11.2cm}",
              "table": [["Thành phần", "Cách nhóm dùng"],
                        ["Ảnh vào", f"ảnh xám resize {hp['size'][0]} × {hp['size'][1]} (rộng × cao), thang 0-255"],
                        ["Cell, bin", f"cell {hp['cell']} × {hp['cell']}, {hp['bins']} bin hướng không dấu (0-180°), chia phiếu cho hai bin gần nhất"],
                        ["Block", f"{hp['block']} × {hp['block']} cell, chuẩn hóa {hp['norm']} (nên không phụ thuộc thang độ sáng)"],
                        ["Số chiều", f"({hp['size'][0] // hp['cell']} - 1) × ({hp['size'][1] // hp['cell']} - 1) × {hp['block'] ** 2} × {hp['bins']} = **{hog_d}**"]],
              "bullets": ["**Khác thư viện:** nhóm tự cài HOG để tắt được chuẩn hóa block (C2); bản chia phiếu cứng trùng skimage.feature.hog",
                          "Tham số theo bài giảng; C3 và L4c dò kích thước ảnh, cell, số bin: không có cấu hình hơn quá một độ lệch chuẩn",
                          "Code: src/features/hog.py; tham số: src/params.py (HOG)"],
              "links": [("Dalal và Triggs (2005), HOG", "https://doi.org/10.1109/CVPR.2005.177")],
              "why": [("Vì sao 64 × 128, cell 8, 9 bin?", f"Tham số của bài giảng và bài báo gốc. C3 (LogReg C = 1): cell 16 kém cell 8 ({f4(cell16)} so với {f4(base)}); 6, 9, 12 bin đạt " + ", ".join(map(f4, bins)) + f"; "
                       f"ảnh 128 × 128 đạt {f4(big)} nhưng vector dài gấp {dim_ratio:.1f} lần. L4c (tham số HOG × bộ phân lớp): tốt nhất là {l4c['Cấu hình mới tốt nhất']}, CV {l4c['CV mới']}, "
                       f"chênh {l4c['Chênh (mới - đã chốt)']}: chưa quá một độ lệch chuẩn nên giữ.", "L4c"),
                      ("Vì sao tự cài HOG?", f"Để thí nghiệm C2 bỏ được bước chuẩn hóa block. C3: phiếu cứng như skimage cho LogReg {f4(hard)}, chia phiếu cho hai bin {f4(base)}: gần như nhau. "
                       "Kiểm khớp skimage bằng python -m src.features.hog.", "C3-C5")],
              "notes": f"Nhóm em giữ đúng tham số HOG của bài giảng: ảnh resize về {hp['size'][0]} nhân {hp['size'][1]}, ô {hp['cell']} nhân {hp['cell']}, {hp['bins']} bin hướng không dấu, "
                       f"khối {hp['block']} nhân {hp['block']} ô, chuẩn hóa {hp['norm']}; vector có {hog_d} chiều. "
                       "Nhóm em tự cài HOG để tắt được bước chuẩn hóa khối khi làm thí nghiệm; bản chia phiếu cứng trùng với scikit-image. "
                       f"Thí nghiệm C3 quét {len(c3)} bộ tham số: ô 16 kém ô 8 rõ, số bin và cỡ ảnh chỉ chênh rất nhỏ."})
    p6 = j("P6/metrics.json")
    lr_minus_knn = {f: p6[f"{f}|logreg"]["macro_f1"] - p6[f"{f}|knn"]["macro_f1"] for f in ("moments", "hsv_hist", "hog")}
    assert lr_minus_knn["moments"] < 0 < min(lr_minus_knn["hsv_hist"], lr_minus_knn["hog"]), "chữ viết cho: LogReg kém KNN khi ít chiều, hơn khi nhiều chiều (P6)"
    p5 = {(d["Đặc trưng"].split(" (")[0], d["Bộ phân lớp"]): d for d in dicts("P5/table.md")}
    hk, hl = p5[("HOG 64×128", "KNN (k=5)")], p5[("HOG 64×128", "Logistic Regression")]
    s.append({"key": "qd-linear-idea", "title": "Logistic Regression: ý tưởng", "image": F / "idea_linear.png", "stack": True, "img_h": "0.52\\textheight",
              "bullets": ["Tìm các **biên tuyến tính** trong không gian đặc trưng; đầu ra qua softmax thành **xác suất** từng lớp; C lớn thì điều chuẩn yếu",
                          "P6: kém KNN khi đặc trưng ít chiều (moment màu, 9 chiều), hơn KNN khi nhiều chiều (Hist HSV 512, HOG 3780)"],
              "why": [("LogReg hay KNN, đo ở đâu?", f"P6 (KNN k = 5, LogReg C = 1): moment màu KNN {f4(p6['moments|knn']['macro_f1'])}, LogReg {f4(p6['moments|logreg']['macro_f1'])}; "
                       f"HOG KNN {f4(p6['hog|knn']['macro_f1'])}, LogReg {f4(p6['hog|logreg']['macro_f1'])}. P5 (HOG): LogReg dự đoán {hl['Dự đoán (ms/ảnh)']} ms/ảnh, "
                       f"KNN {hk['Dự đoán (ms/ảnh)']} ms/ảnh, nhưng huấn luyện lâu hơn ({hl['Huấn luyện 1680 ảnh (ms)']} so với {hk['Huấn luyện 1680 ảnh (ms)']} ms). "
                       "Vì vậy cả hai bộ phân lớp đều vào lưới L1 cho mọi đặc trưng.", "P6")],
              "notes": "Logistic Regression đã học: biên tuyến tính, softmax ra xác suất; C lớn thì điều chuẩn yếu. Hình dùng hai đặc trưng thật của ảnh Bangla và Champa. "
                       "Thí nghiệm P6: với moment màu chín chiều thì KNN tốt hơn, với histogram và HOG hàng nghìn chiều thì Logistic Regression tốt hơn, nên cả hai đều vào lưới chọn cấu hình."})
    s.append({"key": "qd-linear-apply", "title": "Logistic Regression: cách nhóm áp dụng", "stack": True, "colspec": "l p{11.4cm}", "src": ["L1/summary.json"],
              "table": [["Thành phần", "Cách nhóm dùng"],
                        ["Hệ số C", "{" + ", ".join(num(c) for c in P.LOGREG_C) + "} trong lưới L1; L4a, L4b mở rộng thêm " + ", ".join(num(c) for c in P.LOGREG_C_EXT)],
                        ["Đa lớp", f"softmax (đa thức) trên 4 lớp, tối đa {P.LOGREG_DEFAULT['max_iter']} vòng lặp"],
                        ["Trước LogReg", "z-score từng chiều (trung bình, độ lệch chuẩn tính trên phần huấn luyện của mỗi fold)"],
                        ["Mất cân bằng lớp", "không cân bằng lại lớp (thí nghiệm I1)"],
                        ["Dùng với", f"mọi bộ đặc trưng của lưới L1 ({L1['n_feature_sets']} bộ), song song với KNN"]],
              "bullets": ["C là siêu tham số duy nhất được dò; C tốt nhất nằm ở biên lưới thì mở rộng lưới (L4a)",
                          "Code: src/models/traditional.py (make_clf); tham số: src/params.py (LOGREG_C, LOGREG_C_EXT, LOGREG_DEFAULT)"],
              "notes": f"Logistic Regression của nhóm em chỉ dò một siêu tham số là C, {len(P.LOGREG_C)} mức trong lưới L1. "
                       "Đặc trưng được z-score trước, trên phần huấn luyện của mỗi fold. Nhóm em không cân bằng lại lớp; thí nghiệm I1 ở phần sau giải thích vì sao. "
                       "Khi C tốt nhất nằm ở biên trên của lưới, lưới L4a mở rộng C để kiểm tra. "
                       "Logistic Regression cho ra xác suất, nên xếp được ảnh sai theo độ tự tin; KNN k bằng 1 thì không."})
    fb = {d["Bộ phân lớp"]: d["Từng phần tốt hơn / bằng / kém hơn"].split(" / ")[0] for d in dicts("L1/table_fusion_best.md")}
    c5 = j("C5/metrics.json")
    c5f = lambda fu, c: f4(c5[f"Hist H-S + HOG|{fu}|{c}"]["macro_f1"])
    zc, pw = "ghép thẳng, z-score chung", "chuẩn hóa từng phần rồi ghép"
    n_pairs = sum(d["Họ"] == "ghép" for d in dicts("L1/table_matrix.md"))
    n_color = sum(d["Họ"] == "màu" for d in single)
    assert len(single) + n_pairs == L1["n_feature_sets"] and n_pairs == n_color * (len(single) - n_color), "số bộ đặc trưng = đơn + cặp màu × hình dạng"
    s.append({"key": "qd-fusion-idea", "title": "Ghép đặc trưng: ý tưởng", "image": F / "idea_fusion.png", "stack": True, "img_h": "0.46\\textheight",
              "bullets": ["Nối nhiều feature vector thành một: màu (bỏ vị trí) bù cho HOG (không có màu)",
                          f"**Chuẩn hóa trước khi nối:** sau z-score mỗi chiều góp như nhau, nên phần nhiều chiều (HOG {dims['HOG']}) lấn át phần ít chiều (Hist H-S {dims['Hist H-S']})",
                          "Hình phải: phần đóng góp kỳ vọng của mỗi phần vào khoảng cách, khi z-score chung và khi chuẩn hóa từng phần"],
              "notes": "Mảng thứ ba là ghép đặc trưng. Histogram màu không biết vị trí, HOG không biết màu, nên nối hai vector lại thì chúng bù cho nhau. "
                       f"Điều cần chú ý là chuẩn hóa trước khi nối. Sau z-score, mỗi chiều đóng góp như nhau, nên HOG {dims['HOG']} chiều lấn át histogram H-S {dims['Hist H-S']} chiều: "
                       "nối thẳng thì phần màu chỉ góp khoảng hai phần trăm khoảng cách. Chuẩn hóa từng phần thì mỗi phần góp một nửa."})
    s.append({"key": "qd-fusion-apply", "title": "Ghép đặc trưng: cách nhóm áp dụng", "stack": True, "colspec": "l p{11.4cm}", "src": ["L1/summary.json", "L1/table_matrix.md"],
              "table": [["Thành phần", "Cách nhóm dùng"],
                        ["**Cách ghép** (nhóm đề xuất)", "**chuẩn hóa từng phần**: z-score từng phần rồi chia cho √d (d = số chiều của phần), sau đó nối lại"],
                        ["So với", "\"z-score chung\": nối các phần rồi z-score cả vector"],
                        ["Cặp ghép", f"{n_color} đặc trưng màu × {len(single) - n_color} đặc trưng hình dạng ({len(single) - n_color - 1} vector cạnh, HOG) = {n_pairs} cặp"],
                        ["Lưới chọn cấu hình L1", f"{L1['n_feature_sets']} bộ đặc trưng ({len(single)} đơn + {n_pairs} cặp) × KNN, LogReg × 2 cách ghép: **{L1['n_configs']} cấu hình**"]],
              "bullets": [f"Chia √d vì HOG {dims['HOG']} chiều, Hist H-S {dims['Hist H-S']} chiều: sau z-score mỗi chiều góp như nhau, nên phần nhiều chiều lấn át",
                          "Code: src/models/traditional.py (BlockScaler); lưới: src/experiments/quocduy/grid.py; tham số: src/params.py (LOGREG_C)"],
              "why": [("Vì sao chuẩn hóa từng phần mà không z-score chung?", "L1, mỗi cách dùng C tốt nhất của chính nó: từng phần tốt hơn ở " + ", ".join(f"{v}/{n_pairs} ({k})" for k, v in fb.items()) + " cặp. "
                       "So ở cùng C thì đảo ngược (LogReg " + next(d for d in dicts("L1/table_factors.md") if d["Yếu tố"] == "Cách ghép, LogReg")["Chênh macro-F1 trung bình (A - B)"]
                       + ") vì chia cho √d tương đương chia C cho d.", "L1-fusion-best"),
                      ("Ở bộ phân lớp cố định thì sao?", f"C5 (KNN k = 5, LogReg C = 1), Hist H-S + HOG: KNN {c5f(pw, 'knn')} so với {c5f(zc, 'knn')} của z-score chung; "
                       f"LogReg {c5f(pw, 'logreg')} so với {c5f(zc, 'logreg')}.", "C5")],
              "notes": "Cách ghép nhóm em đề xuất là chuẩn hóa từng phần: z-score rồi chia mỗi phần cho căn bậc hai số chiều của nó, "
                       "so với cách thường dùng là nối rồi z-score chung cả vector. "
                       f"Mỗi đặc trưng màu ghép với mỗi đặc trưng hình dạng, và cả hai cách ghép đều nằm trong lưới {L1['n_configs']} cấu hình, để số liệu quyết định."})
    n_dev = sum(map(sum, j("select_traditional/trad_fusion/metrics.json")["confusion_matrix"]))
    s.append({"key": "qd-select-apply", "title": "Đánh giá và chọn mô hình: cách nhóm áp dụng", "stack": True, "colspec": "l p{11.6cm}",
              "src": ["select_traditional/trad_fusion/metrics.json"],
              "table": [["Bước", "Cách nhóm làm (mô hình truyền thống)"],
                        ["Tập để chọn", f"train + val ({n_dev} ảnh), {P.N_FOLDS}-fold CV phân tầng theo lớp (seed {P.SEED})"],
                        ["Chỉ số chọn", "macro-F1 trung bình qua các fold, kèm độ lệch chuẩn (ĐLC); báo thêm recall thấp nhất (I1)"],
                        ["Chọn trong lưới L1", "mỗi họ đặc trưng (màu, cạnh, HOG, ghép) lấy cấu hình có CV cao nhất"],
                        ["Lưới bổ sung", "**quy tắc ghi trước khi chạy:** chỉ thay cấu hình đã chốt khi cấu hình mới hơn nó **quá 1 ĐLC** CV; "
                                         "không thì \"chưa đủ cơ sở phân biệt\", giữ"],
                        ["Tập test", "không dùng để chọn; L3 và test 3 seed của CNN chỉ để báo cáo; mô hình chốt học lại trên train + val rồi mới chấm test"]],
              "bullets": ["Code: src/core/cv.py, src/experiments/chung/grid.py (keep_or_replace), src/experiments/quocduy/select.py; tham số: src/params.py (N_FOLDS, SEED)"],
              "why": [("Vì sao phải ghi quy tắc trước khi chạy?", "Nếu đặt quy tắc sau khi thấy số thì việc chọn phụ thuộc vào chính kết quả; "
                       "ghi trước thì mọi lưới bổ sung đều theo cùng một ngưỡng, kể cả khi kết quả sát ngưỡng như L10.", "L10")],
              "notes": "Mảng cuối của em là cách nhóm đánh giá và chọn mô hình truyền thống. "
                       f"Mọi lựa chọn dùng {P.N_FOLDS}-fold cross-validation trên train cộng val, chỉ số là macro-F1 kèm độ lệch chuẩn qua các fold. "
                       "Trong lưới L1, mỗi họ đặc trưng lấy cấu hình có CV cao nhất. "
                       "Với các lưới bổ sung, nhóm em ghi quy tắc trước khi chạy: chỉ thay khi hơn quá một độ lệch chuẩn. "
                       "Tập test không dùng để chọn; thí nghiệm L3 và test ba seed của CNN chỉ để báo cáo.",
              "handoff": f"Phần phương pháp cuối là LeNet và VGG16, do bạn {PRESENTERS['khoa']} trình bày."})
    for x in s:
        x.update(who=ME)
    return s


def experiments():
    """HOG và ghép: chọn cấu hình trên dev; quy tắc 1 ĐLC (L4a-c), I1, L3; đánh giá trên test và phân tích lỗi (dòng test in đậm đầu slide lỗi)."""
    s = []
    sh, sf = selected("trad_hog"), selected("trad_fusion")
    # ---- HOG: chọn cấu hình
    hog = sorted((r for r in j("L1/metrics.json") if r["feature"] == "HOG"), key=lambda r: -r["macro_f1"])
    lr = sorted((r for r in hog if r["clf"] == "logreg"), key=lambda r: r["cfg"]["cparams"]["C"])
    kb = next(r for r in hog if r["clf"] == "knn")
    sel_r = next(r for r in lr if r["cfg"]["cparams"] == sh["cparams"])
    assert hog[0] is sel_r and abs(sel_r["macro_f1"] - sh["cv_macro_f1"]) < 1e-9, "chữ viết cho: cấu hình HOG đã chốt là ô cao nhất của L1"
    assert all(sh["cv_macro_f1"] - r["macro_f1"] < sh["cv_macro_f1_std"] for r in hog if r["clf"] == "logreg"), "lời nói viết cho: mọi mức C nằm trong 1 ĐLC"
    assert 0 < sh["cv_macro_f1"] - kb["macro_f1"] < sh["cv_macro_f1_std"], "lời nói viết cho: với HOG, LogReg nhỉnh hơn KNN, chênh nhỏ hơn độ lệch chuẩn"
    assert rule_row("L4c")["Quyết định"].startswith("giữ") and rule_row("L4c")["Chênh (mới - đã chốt)"].startswith("+"), "lời nói viết cho kết quả L4c hiện tại"
    assert sh["cv_macro_f1"] - selected("trad_edge")["cv_macro_f1"] > sh["cv_macro_f1_std"], "lời nói viết cho: HOG cao hơn hẳn vector cạnh"
    cell = lambda r: f"{f4(r['macro_f1'])} ± {f4(r['macro_f1_std'])}"
    s.append({"key": "qd-hog-dev", "title": "4.4 HOG: chọn cấu hình trên dev (L1)", "stack": True, "tab_h": "0.42\\textheight", "colspec": "l l l",
              "src": ["L1/metrics.json", "select_traditional/selected.json"],
              "lead": f"Lưới L1 họ HOG: {len(hog)} cấu hình, macro-F1 {P.N_FOLDS}-fold CV trên train + val; HOG {sh['name'].split(' + ')[0].split()[1]}, tham số bài giảng.",
              "table": [["Bộ phân lớp", "Cấu hình", "Macro-F1 CV"]]
                       + [["Logistic Regression", f"**C = {num(r['cfg']['cparams']['C'])}**" if r is sel_r else f"C = {num(r['cfg']['cparams']['C'])}",
                           f"**{cell(r)}**" if r is sel_r else cell(r)] for r in lr]
                       + [["KNN (tốt nhất)", kb["config"], cell(kb)]],
              "bullets": [f"**Phương án chọn:** {sh['name']}, **{f4(sh['cv_macro_f1'])} ± {f4(sh['cv_macro_f1_std'])}**; mọi mức C khác nằm trong 1 ĐLC của nó",
                          "KNN tốt nhất kém LogReg chưa tới 1 ĐLC: hai bộ phân lớp gần ngang nhau với HOG"],
              "why": [("Có thử tham số HOG khác không?", f"L4c: tốt nhất {rule_row('L4c')['Cấu hình mới tốt nhất']}, CV {rule_row('L4c')['CV mới']}, chênh {rule_row('L4c')['Chênh (mới - đã chốt)']}: "
                       "trong một độ lệch chuẩn nên giữ tham số bài giảng.", "L4c")],
              "notes": f"Sang phần thực nghiệm của em, bắt đầu với HOG. Lưới L1 cho HOG có {len(hog)} cấu hình. "
                       f"Với Logistic Regression, C bằng {num(sh['cparams']['C'])} cao nhất, đạt {f4(sh['cv_macro_f1'])}, nhưng mọi mức C khác đều nằm trong một độ lệch chuẩn. "
                       f"KNN tốt nhất đạt {f4(kb['macro_f1'])}, kém chưa tới một độ lệch chuẩn. "
                       "Nên em chỉ nói cấu hình này có CV cao nhất, chứ không nói nó tốt hơn hẳn. "
                       "HOG cao hơn hẳn vector cạnh của bạn Thái Duy, vì nó giữ hướng của cạnh theo từng ô, còn vector cạnh chỉ cộng theo hàng và cột."})
    # ---- ghép đặc trưng: chọn cấu hình
    L1 = j("L1/summary.json"); b = L1["best"]
    fb = {d["Bộ phân lớp"]: d["Từng phần tốt hơn / bằng / kém hơn"].split(" / ")[0] for d in dicts("L1/table_fusion_best.md")}
    c_hi = next(d for d in dicts("L1/table_fusion_best.md") if d["Bộ phân lớp"] == "LogReg")["C hoặc k hay gặp nhất, từng phần"]
    assert L1["selected_rank"] == 1, "lời trên slide viết cho trường hợp cấu hình đã chốt đứng hạng 1 trong L1"
    l4a = {d["C"]: d["Macro-F1 (5-fold CV)"] for d in dicts("L4a/table_selected.md")}
    assert all(rule_row(c)["Chênh (mới - đã chốt)"].startswith("-") for c in ("L4a", "L4b")) and max(l4a, key=lambda c: _m(l4a[c])) == "100", "chữ viết cho: L4a, L4b không hơn cấu hình đã chốt"
    l3 = {d["Nhóm"]: d for d in dicts("L3/table_short.md")}
    n_fuse = int(l3["ghép"]["Số cấu hình"])
    mat = {d["Đặc trưng"]: _m(d["Tốt nhất"]) for d in dicts("L1/table_matrix.md")}
    colors = [d["Đặc trưng"] for d in dicts("L1/table_matrix.md") if d["Họ"] == "màu"]
    edges = [d["Đặc trưng"] for d in dicts("L1/table_single.md") if d["Họ"] == "cạnh"]
    n_pairs = len(colors) * (len(edges) + 1)
    n_hog = sum(mat[f"{c} + HOG"] > max(mat[c], mat["HOG"]) for c in colors)
    n_edge = sum(max(mat[f"{c} + {e_}"] for e_ in edges) > mat[c] for c in colors)
    assert all(mat[f"{c} + HOG"] > max(mat[f"{c} + {e_}"] for e_ in edges) for c in colors), "chữ viết cho: ghép với HOG luôn hơn ghép với vector cạnh"
    s.append({"key": "qd-fusion-dev", "title": "4.4 Ghép đặc trưng: chọn cấu hình trên dev", "image": crop("L1_fusion_matrix", (300, 48, 1180, 690)), "ratio": 0.38, "img_h": "0.66\\textheight",   # bỏ tiêu đề và lề trắng trái để số trong ô đủ lớn
              "src": ["L1/summary.json", "L1/table_fusion_best.md"],
              "bullets": [f"{len(colors)} màu × {len(edges) + 1} hình dạng = {n_pairs} cặp, mỗi cặp {n_fuse // n_pairs} cấu hình (hai cách ghép); hình: macro-F1 {P.N_FOLDS}-fold CV tốt nhất mỗi cặp",
                          f"Ghép với HOG hơn cả hai phần dùng riêng ở {n_hog}/{len(colors)} đặc trưng màu; ghép với vector cạnh chỉ hơn màu dùng riêng ở {n_edge}/{len(colors)}",
                          f"**Phương án chọn:** {b['feature']} + Logistic Regression ({b['config']}): **{f4(b['macro_f1'])} ± {f4(b['macro_f1_std'])}**, hạng 1 / {L1['n_configs']}; "
                          f"{L1['n_within_one_std_of_best']} cấu hình (kể cả nó) trong một độ lệch chuẩn",
                          f"**Cách ghép nhóm đề xuất:** chuẩn hóa từng phần hơn z-score chung ở {fb['LogReg']}/{n_pairs} cặp (LogReg), {fb['KNN']}/{n_pairs} (KNN) ({{PL:L1-fusion-best}})"],
              "why": [("Vì sao C = 100?", f"C hay gặp nhất của chuẩn hóa từng phần là {c_hi} cặp, nằm ở biên trên của lưới, nên L4a mở rộng C tới 10000. "
                       f"Với cấu hình đã chốt: C = 100 đạt {l4a['100']}, C = 1000 đạt {l4a['1000']}, C = 10000 đạt {l4a['10000']}; C lớn hơn không hơn, giữ C = 100.", "L4a"),
                      ("Vì sao ghép với HOG mà không với vector cạnh?", f"Ghép với HOG tăng điểm ở {n_hog}/{len(colors)} đặc trưng màu và luôn cao hơn ghép với vector cạnh (hình ma trận).", "L1-fusion-hog")],
              "notes": "Hình là điểm tốt nhất của từng cặp màu và hình dạng. "
                       f"Cột HOG đậm nhất: ghép với HOG tăng điểm ở cả {n_hog} đặc trưng màu, còn ghép với vector cạnh chỉ giúp vài đặc trưng màu yếu. "
                       f"Cách ghép nhóm em đề xuất hơn z-score chung ở {fb['LogReg']} trên {n_pairs} cặp với Logistic Regression. "
                       f"Phương án chọn là histogram H-S ghép HOG, Logistic Regression, đạt {f4(b['macro_f1'])}, đứng đầu {L1['n_configs']} cấu hình. "
                       f"Có {L1['n_within_one_std_of_best'] - 1} cấu hình khác nằm trong một độ lệch chuẩn của nó, nên nhóm em không nói nó hơn hẳn các cấu hình đó."})
    # ---- quy tắc 1 ĐLC: lưới bổ sung L4a-c
    rr = {c: dicts(f"{c}/table_rule.md") for c in RULE_CODES}
    l4 = [(c, d) for c in ("L4a", "L4b", "L4c") for d in rr[c] if d["Mô hình"] in ("trad_hog", "trad_fusion")]
    n_all = sum(len(v) for v in rr.values())
    swaps = [(c, d["Mô hình"]) for c, v in rr.items() for d in v if d["Quyết định"] == "thay"]
    assert all(d["Quyết định"].startswith("giữ") for c in ("L4a", "L4b", "L4c") for d in rr[c]), "chữ viết cho: L4a, L4b, L4c giữ mọi cấu hình"
    assert swaps == [("L10", "trad_color")], "chữ viết cho: chỉ L10 thay (mô hình màu)"
    sd = lambda d: d["CV đã chốt"].split(" ± ")[1]
    assert all(_m(d["Chênh (mới - đã chốt)"]) <= float(sd(d)) for _, d in l4), "chữ viết cho: mọi chênh của L4 không quá 1 ĐLC"
    what = {"L4a": "C mở rộng", "L4b": "ghép 3 phần", "L4c": "tham số HOG"}
    s.append({"key": "qd-rule", "title": "4.4 Quy tắc 1 ĐLC: lưới bổ sung L4a, L4b, L4c", "stack": True, "tab_h": "0.34\\textheight", "colspec": "l l p{5.6cm} l l l l",
              "src": [f"{c}/table_rule.md" for c in RULE_CODES],
              "lead": "Quy tắc ghi trước khi chạy: chỉ thay khi cấu hình mới hơn cấu hình đã chốt **quá 1 ĐLC** CV của cấu hình đã chốt.",
              "table": [["Lưới", "Mô hình", "Cấu hình mới tốt nhất", "CV mới", "Chênh", "1 ĐLC", "Quyết định"]]
                       + [[f"{c}: {what[c]}", d["Mô hình"], d["Cấu hình mới tốt nhất"], d["CV mới"], d["Chênh (mới - đã chốt)"], sd(d), d["Quyết định"].split()[0]] for c, d in l4],
              "bullets": [f"L4c là lần duy nhất ở đây cấu hình mới cao hơn ({rule_row('L4c')['Chênh (mới - đã chốt)']}), nhưng chưa tới 1 ĐLC → giữ tham số bài giảng",
                          "L4a cũng giữ cấu hình của mô hình màu và cạnh; L4b: thêm vector cạnh vào cặp màu + HOG không giúp",
                          f"Trên mọi lưới bổ sung truyền thống ({', '.join(RULE_CODES)}): {n_all} lần áp quy tắc, chỉ {len(swaps)} lần thay (L10, mô hình màu, sát ngưỡng)"],
              "notes": "Thực nghiệm tiếp theo là quy tắc chọn. Sau L1, em chạy thêm ba lưới: L4a mở rộng C, L4b ghép cả ba phần màu, cạnh và HOG, L4c dò lại tham số HOG. "
                       "Quy tắc ghi trước khi chạy: chỉ thay khi hơn quá một độ lệch chuẩn. "
                       f"Chỉ L4c có cấu hình mới cao hơn, thêm {rule_row('L4c')['Chênh (mới - đã chốt)'].lstrip('+')}, nhỏ hơn nhiều so với độ lệch chuẩn, nên giữ tham số bài giảng. "
                       f"Tính trên mọi lưới bổ sung, quy tắc được áp {n_all} lần và chỉ thay đúng một lần, ở lưới L10 của bạn Thái Duy."})
    # ---- I1: accuracy hay macro-F1
    i1 = j("I1/metrics.json")
    se = selected("trad_edge")
    base_k = next(k for k in i1 if k.startswith("Luôn đoán"))
    weak_k = "HOG 64×128 + KNN k=31"
    low = lambda k: min(zip(i1[k]["recall"], CLASS_NAMES))
    i1_rows = [(base_k, "Luôn đoán lớp đông nhất"), (weak_k, "HOG + KNN k = 31"), (se["name"], "Cạnh Roberts + KNN k = 1"), (sf["name"], "Hist H-S + HOG + LogReg")]
    real = [k for k in i1 if k != base_k]
    assert max(i1[k]["accuracy"] - i1[k]["macro_f1"] for k in real) < 0.02 and low(weak_k)[0] < i1[weak_k]["accuracy"] - 0.3, "chữ viết cho kết quả I1 hiện tại"
    sup = {c: v["support"] for c, v in j("select_traditional/trad_fusion/metrics.json")["per_class"].items()}
    ratio = max(sup.values()) / min(sup.values())
    s.append({"key": "qd-i1", "title": "4.4 I1: chọn cấu hình theo accuracy hay macro-F1", "src": ["I1/metrics.json"], "stack": True, "tab_h": "0.24\\textheight", "img_h": "0.34\\textheight",
              "lead": f"Dữ liệu lệch lớp: lớp đông nhất gấp {ratio:.1f} lần lớp ít nhất. Hình: {len(i1)} mô hình, gồm CNN chấm trên val.",
              "table": [["Mô hình", "Chấm trên", "Accuracy", "Macro-F1", "Recall thấp nhất"]]
                       + [[n, i1[k]["eval"], f4(i1[k]["accuracy"]), f4(i1[k]["macro_f1"]), f"{f4(low(k)[0])} ({SHORT[low(k)[1]]})"] for k, n in i1_rows],
              "image": F / "I1_accuracy_vs_macro_f1.png",
              "bullets": ["**Quyết định:** chọn mọi cấu hình bằng macro-F1, báo thêm recall thấp nhất; không cân bằng lại lớp"],
              "notes": f"Thí nghiệm I1 kiểm chỉ số dùng để chọn. Lớp đông nhất gấp khoảng {ratio:.1f} lần lớp ít nhất. "
                       "Ở các mô hình thật, accuracy và macro-F1 gần bằng nhau, chấm xanh nằm sát đường chéo. "
                       f"Nhưng recall của lớp kém nhất, dấu x đỏ, có thể thấp hơn nhiều: HOG với KNN k bằng 31 có accuracy {f4(i1[weak_k]['accuracy'])} "
                       f"mà recall lớp {SHORT[low(weak_k)[1]]} chỉ {f4(low(weak_k)[0])}. "
                       "Vì vậy nhóm em chọn bằng macro-F1, báo thêm recall thấp nhất; mức lệch này không làm hai chỉ số tách xa nên không cân bằng lại lớp."})
    # ---- L3: chọn theo CV hay theo test
    l3full = {d["Nhóm"]: d for d in dicts("L3/table.md")}
    fams = ("màu", "cạnh", "HOG", "ghép", "tất cả")
    opt = {g: _m(l3[g]["Mức lạc quan"]) for g in fams}
    assert all(v >= 0 for v in opt.values()) and max(opt, key=opt.get) == "cạnh", "chữ viết cho: chọn theo test không bao giờ thấp hơn; lạc quan nhất ở họ cạnh (L3)"
    assert opt["ghép"] == 0 and l3["ghép"]["Test của cấu hình chọn theo CV"] == l3["ghép"]["Test cao nhất trong nhóm (chọn theo test)"], "chữ viết cho: ở nhóm ghép, chọn theo CV đã đạt test cao nhất"
    sp = {g: float(l3[g]["Tương quan hạng CV và test (Spearman)"]) for g in fams}
    assert min(sp, key=sp.get) == "màu", "chữ viết cho: tương quan hạng thấp nhất ở họ màu"
    s.append({"key": "qd-l3", "title": "4.4 L3: chọn cấu hình theo CV hay theo test", "stack": True, "tab_h": "0.38\\textheight", "colspec": "l l l l l l l",
              "src": ["L3/table_short.md", "L3/table.md"],
              "lead": "Mỗi nhóm: lấy cấu hình có CV cao nhất, hoặc (sai cách) cấu hình có test cao nhất. Mức lạc quan = test của cấu hình chọn theo test trừ test của cấu hình chọn theo CV.",
              "table": [["Nhóm", "Số cấu hình", "Test (chọn theo CV)", "Test cao nhất", "Mức lạc quan", "Số cấu hình test cao hơn", f"Spearman {ref('Spearman')} CV-test"]]
                       + [[g, l3[g]["Số cấu hình"], l3[g]["Test của cấu hình chọn theo CV"], l3[g]["Test cao nhất trong nhóm (chọn theo test)"],
                           f"**{l3[g]['Mức lạc quan']}**" if g == "cạnh" else l3[g]["Mức lạc quan"], l3[g]["Số cấu hình có test cao hơn"],
                           l3[g]["Tương quan hạng CV và test (Spearman)"]] for g in fams],
              "bullets": [f"Chọn theo test luôn cho điểm báo cáo cao hơn hoặc bằng: lạc quan nhất ở họ cạnh ({l3['cạnh']['Mức lạc quan']}, chọn {l3full['cạnh']['Chọn theo test'].split(' + ')[0]} thay cho Roberts)",
                          f"Nhóm ghép: cấu hình chọn theo CV đã đạt test cao nhất ({l3['ghép']['Test của cấu hình chọn theo CV']})",
                          "**Quyết định:** mọi lựa chọn làm trên CV; test không dùng để chọn, L3 và test 3 seed chỉ để báo cáo. Hình CV so với test: {PL:L3-fig}"],
              "why": [("Sao không chọn luôn theo test cho cao?", "Khi đó điểm test không còn là ước lượng cho ảnh mới: nó đã được dùng để chọn. "
                       f"Ở họ cạnh, {l3['cạnh']['Số cấu hình có test cao hơn']} cấu hình có test cao hơn cấu hình chọn theo CV.", "L3")],
              "notes": "Thí nghiệm L3 hỏi: nếu chọn cấu hình theo chính tập test thì sao. "
                       "Chọn theo test luôn cho điểm cao hơn hoặc bằng, nhưng phần cao hơn đó là lạc quan, không phải mô hình tốt hơn. "
                       f"Ở họ cạnh, mức lạc quan là {l3['cạnh']['Mức lạc quan'].lstrip('+')}; ở nhóm ghép thì cấu hình chọn theo CV đã đạt test cao nhất. "
                       f"Tương quan hạng Spearman giữa CV và test thấp nhất ở họ màu, {l3['màu']['Tương quan hạng CV và test (Spearman)']}. "
                       "Vì vậy nhóm em chọn mọi thứ trên CV; test không dùng để chọn, L3 chỉ để báo cáo."})
    tf = fin("trad_fusion")
    lo, hi = tf["macro_f1_ci95"]
    assert tf["n_errors"] == 0 and lo == hi == 1, "chữ viết cho: cấu hình ghép đúng hết test, KTC suy biến"
    assert fin("trad_hog")["n_errors"] > 0
    # ---- phân tích lỗi
    hard = {d["Ảnh"].rsplit("/", 1)[-1].rsplit(".", 1)[0]: d[f"Số mô hình sai / {N_MODELS}"] for d in dicts("final/table_hard_images.md")}
    e = errors("trad_hog")
    assert err_name(e[0]) == "Sabri_Kola_5" and all(err_name(r) in hard for r in e), "lời nói viết cho: lỗi tự tin nhất của HOG là Sabri_Kola_5, mọi ảnh sai đều bị mô hình khác sai"
    pr = dicts("final/table_error_pairs.md")[:1]
    pair_top = ", ".join(f"{d['Thực tế'].split()[0]} → {d['Đoán thành'].split()[0]}: {d[f'Số lượt sai (cộng trên {N_MODELS} mô hình)']} lượt" for d in pr)
    s.append({"key": "qd-hog-errors", "title": "4.4 HOG: đánh giá trên test và phân tích lỗi", "image": F / "errors_trad_hog.png", "ratio": 0.34,
              "src": ["final/trad_hog/metrics.json", "final/errors.csv"], "lead": test_lead("trad_hog"),
              "bullets": [f"**{len(e)} ảnh sai:** " + "; ".join(f"{err_name(r)} → {r['pred'].split()[0]} ({f4(float(r['prob_pred']))})" for r in e),
                          "Ảnh bị nhiều mô hình cùng sai: " + ", ".join(f"{n} ({hard[n]}/{N_MODELS})" for n in map(err_name, e)),
                          f"Hai lỗi còn lại: Sagor ↔ Bangla, xác suất thấp; cặp nhầm nhiều nhất trên {N_MODELS} mô hình: {pair_top}"],
              "notes": f"Trên test, HOG đúng {n_test('trad_hog') - fin('trad_hog')['n_errors']} trên {n_test('trad_hog')} ảnh, macro-F1 {f4(fin('trad_hog')['macro_f1'])}. Ảnh Sabri_Kola_5 bị đoán thành Sagor với xác suất {f4(float(e[0]['prob_pred']))}; đây là ảnh bị {hard['Sabri_Kola_5']} trên {N_MODELS} mô hình đoán sai, "
                       "quả to và nhiều vết đen, không giống quả Sabri thường gặp. "
                       "Hai lỗi còn lại là nhầm qua lại giữa Sagor và Bangla, cũng là cặp hay bị nhầm khi cộng lỗi của cả sáu mô hình, và cả hai đều có xác suất thấp."})
    oof = j("select_traditional/trad_fusion/metrics.json")
    cm = oof["confusion_matrix"]
    n_oof = sum(map(sum, cm)); n_wrong = n_oof - sum(cm[i][i] for i in range(len(cm)))
    pairs = sorted(((cm[a][p], f"{SHORT[CLASS_NAMES[a]]} → {SHORT[CLASS_NAMES[p]]}") for a in range(len(cm)) for p in range(len(cm)) if a != p and cm[a][p]), reverse=True)
    clean = [SHORT[CLASS_NAMES[a]] for a in range(len(cm)) if sum(cm[a]) == cm[a][a]]
    assert clean == ["Sabri"], "chữ viết cho: chỉ lớp Sabri không bị sai out-of-fold"
    s.append({"key": "qd-fusion-errors", "title": "4.4 Ghép đặc trưng: đánh giá trên test và phân tích lỗi", "image": F / "errors_trad_fusion.png", "ratio": 0.32,
              "src": ["final/trad_fusion/metrics.json", "select_traditional/trad_fusion/metrics.json"], "lead": test_lead("trad_fusion"),
              "bullets": [f"**KTC suy biến:** không có ảnh sai, mọi mẫu bootstrap đều cho {f4(hi)}",
                          "Hình: ảnh sai **out-of-fold** của 5-fold CV (mỗi ảnh được đoán bởi mô hình chưa thấy nó)",
                          f"**{n_wrong} / {n_oof} ảnh** sai: " + ", ".join(f"{p} {n}" for n, p in pairs) + f"; lớp {clean[0]} không sai",
                          "Champa_Kola_661: nền trắng gần như không bóng; Sagor_Kola_493, Bangla_Kola_399: quả gần như đen"],
              "notes": f"Cấu hình ghép đúng cả {n_test('trad_fusion')} ảnh test. Khoảng tin cậy bootstrap suy biến, vì mọi lần lấy mẫu lại đều cho 1, nên không đo được sai số. "
                       "Vì không sai ảnh test nào, em xem ảnh sai out-of-fold của cross-validation: mỗi ảnh train cộng val được đoán bởi mô hình chưa từng thấy nó, "
                       f"và có {n_wrong} trên {n_oof} ảnh bị sai. Nhiều ảnh sai khác ảnh điển hình của lớp: một ảnh Champa có nền trắng gần như không bóng, "
                       f"hai ảnh có quả gần như đen toàn bộ. Nhầm nhiều nhất là {pairs[0][1].replace('→', 'thành')}, {pairs[0][0]} ảnh; lớp {clean[0]} không bị sai ảnh nào.",
              "handoff": f"Bạn {PRESENTERS['khoa']} trình bày thực nghiệm của CNN và câu hỏi quả hay nền."})
    for x in s:
        x.update(who=ME)
    return s

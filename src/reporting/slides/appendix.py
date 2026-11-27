"""Slide chi tiết của từng thí nghiệm và của phần mở rộng, dùng làm phụ lục cho bộ slide chính (src.reporting.slides.build).
Số liệu trong ghi chú lấy từ results/; bảng và hình đọc trực tiếp từ results/.
"""
from __future__ import annotations

import json
import re

from ...config import RESULTS_DIR
from ..pptx_builder import md_rows
from .helpers import CNN_RUNS, PENDING, cm_example, have, l2_switch, table

F = RESULTS_DIR / "figures"
R = RESULTS_DIR


def j(path):
    return json.loads((R / path).read_text(encoding="utf-8"))


OLD_CNN = "4 CNN ở bảng này (a_lenet, a_dropout, a_vgg16, b_resnet50) giữ biến thể chốt ban đầu, trước lưới L2 ({PL:L2-switch}); bảng kết quả cuối dùng biến thể chốt sau lưới."


def vn(x, d=3):
    return f"{x:.{d}f}"


def extension_slides():
    """Slide của phần mở rộng (mục 12): ba nhánh X, T, B so sánh độc lập với pipeline gốc G. Số liệu đọc từ results/."""
    E1, E2, E3, SS = R / "E1_xu_ly", R / "E2_aug_tac_gia", R / "E3_bai_bao", R / "so_sanh_nhanh"
    if not (SS / "G" / "table.md").exists():
        return []
    g = {k: j(f"so_sanh_nhanh/G/{k}/metrics.json") for k in ["trad_fusion", "trad_hog", "b_mobilenetv3", "b_resnet50"]}
    s = [{"section": "Phần mở rộng: ba nhánh so sánh", "title": "Mở rộng: ba nhánh độc lập và bộ kiểm tra khó", "image": F / "E_stress_examples.png",
          "bullets": ["**G**: pipeline gốc (mốc)", "**X**: xử lý dữ liệu do nhóm thiết kế", "**T**: bản Augmented của tác giả bộ dữ liệu",
                      "**B**: phương pháp của bài báo (Ergün 2025)", "Mỗi nhánh đổi một thứ so với G; cùng 371 ảnh test gốc",
                      "Bộ kiểm tra khó: 6 phép biến đổi; **điểm bền** = trung bình macro-F1"],
          "notes": "Trên ảnh gốc, hai cấu hình của pipeline gốc đã đúng 371/371 ảnh nên không còn chỗ để so sánh. Vì vậy mỗi mô hình được chấm thêm trên 6 phiên bản "
                   "biến đổi của tập test, trong đó nền hoán đổi là ghép quả chuối lên nền của ảnh thuộc lớp khác. Ba nhánh độc lập, không chồng lên nhau."},
         {"title": "Nhánh G trên bộ kiểm tra khó", "table": SS / "G" / "table.md", "lead": OLD_CNN,
          "cols": ["Mô hình", "Macro-F1 test", "Nền hoán đổi", "V×0.6", "V×1.4", "Nhiễu σ=10", "Xoay +30°", "Che 25%", "Điểm bền"], "table_size": 10,
          "notes": f"Macro-F1 trên ảnh gốc 0.94 đến 1.00 nhưng điểm bền chỉ 0.49 đến 0.90. Nền hoán đổi làm mọi cấu hình tụt: HOG còn {vn(g['trad_hog']['stress']['swapbg']['macro_f1'])}, "
                   f"cấu hình truyền thống tốt nhất còn {vn(g['trad_fusion']['stress']['swapbg']['macro_f1'])}, b_mobilenetv3 còn {vn(g['b_mobilenetv3']['stress']['swapbg']['macro_f1'])}. "
                   "Đây là xác nhận thứ hai cho kết luận của S2: mô hình dựa một phần vào nền."}]
    if (E1 / "table_cleaning.md").exists() and (E1 / "selection.json").exists():
        sel = j("E1_xu_ly/selection.json"); c = sel["combos"]
        ka = f"{sel['selected']['level']}|{sel['selected']['aug']}"; kb = f"{sel.get('selected_b', sel['selected'])['level']}|{sel.get('selected_b', sel['selected'])['aug']}"
        s.append({"title": "Nhánh X: làm sạch dữ liệu (X1)", "table": E1 / "table_blocked_cv.md",
                  "bullets": ["Loại 35 ảnh train gần trùng (15 trùng với val/test, 20 lặp trong train)", "Mask của S1 tràn nền ở 5.2% ảnh → dùng mô hình nền bậc hai",
                              "Bài báo dữ liệu: **mỗi quả chụp 4 mặt**", "20% ảnh có láng giềng gần nhất mang số thứ tự liền kề (ngẫu nhiên: 1%)",
                              "Chia theo khối ảnh liên tiếp thấp hơn chia ngẫu nhiên 0.02 đến 0.07"],
                  "notes": "Pipeline gốc chỉ resize ảnh. Bước làm sạch loại ảnh gần trùng khỏi train. Phát hiện quan trọng: ảnh cùng quả hoặc cùng đợt chụp nằm ở cả hai phía khi chia ngẫu nhiên, "
                           "nên cross-validation ngẫu nhiên lạc quan hơn chia theo khối ảnh liên tiếp. Bảng: results/E1_xu_ly/table_blocked_cv.md, table_adjacent.md."})
        from ...core.augment import MODE_NAME
        from ...core.preprocess import LEVEL_NAME
        la, lb = sel["selected"], sel.get("selected_b", sel["selected"])
        s.append({"title": "Nhánh X: chọn tiền xử lý và tăng cường trên val (X2-X4)", "image": F / "E1_selection.png",
                  "bullets": ["5 mức tiền xử lý × 3 mức tăng cường, 7 phép thử trên val", f"Không xử lý: điểm chọn {vn(c['none|none']['score'])}",
                              f"**X-a** (cao nhất): {LEVEL_NAME[la['level']].lower()} + {MODE_NAME[la['aug']].lower()}: {vn(c[ka]['score'])} ± {vn(c[ka]['score_boot_std'])}",
                              f"**X-b** (chỉ can thiệp train): {MODE_NAME[lb['aug']].lower()}: {vn(c[kb]['score'])}",
                              "Cân bằng trắng theo nền làm kém đi: đưa màu nền vào màu quả (X3)", "Cắt theo quả làm phép che 25% tệ hơn"],
                  "notes": "Điểm chọn là trung bình macro-F1 trên val của ảnh gốc và 6 phép thử khó, với hai mô hình đại diện; sai số tính bằng bootstrap. "
                           "Tách nền (nền phẳng) là bước có tác dụng lớn nhất. Cân bằng trắng theo nền bị loại: hệ số tính từ màu nền rồi nhân vào cả quả chuối, "
                           "nên khi nền đổi thì màu quả lệch 12.9 đơn vị Lab. Nhóm chạy đủ pipeline cho hai biến thể X-a và X-b. Bảng: results/E1_xu_ly/table_selection.md, table_wb_leak.md."})
        if (E1 / "pipeline" / "table.md").exists():
            s.append({"title": "Nhánh X-a: 9 cấu hình với nền phẳng + tăng cường", "table": E1 / "pipeline" / "table.md",
                      "cols": ["Mô hình", "Macro-F1 test", "Nền hoán đổi", "V×0.6", "V×1.4", "Nhiễu σ=10", "Xoay +30°", "Che 25%", "Điểm bền"], "table_size": 10,
                      "notes": "X-a: thay nền bằng màu trắng phẳng, giữ nguyên màu quả, áp dụng cho cả ảnh train lẫn ảnh cần dự đoán; train được thêm 2 bản tăng cường mỗi ảnh. "
                               "Cột nền hoán đổi gần bằng cột ảnh gốc ở mọi cấu hình: mô hình không còn dựa vào nền. Đổi lại HOG, cạnh, a_lenet, a_vgg16 mất điểm trên ảnh gốc, "
                               "và phép che 25% làm hỏng bước phân đoạn."})
        if (E1 / "pipeline_b" / "table.md").exists():
            xb = j("E1_xu_ly/pipeline_b/b_mobilenetv3/metrics.json")
            s.append({"title": "Nhánh X-b: tăng cường có thay nền ngẫu nhiên (6 cấu hình)", "table": E1 / "pipeline_b" / "table.md",
                      "cols": ["Mô hình", "Macro-F1 test", "Nền hoán đổi", "V×0.6", "V×1.4", "Nhiễu σ=10", "Xoay +30°", "Che 25%", "Điểm bền"], "table_size": 10,
                      "notes": f"X-b: không đổi ảnh lúc dự đoán; mỗi ảnh train có thêm 2 bản mà quả chuối được ghép lên nền của một ảnh train bất kỳ. "
                               f"b_mobilenetv3 vẫn sai {xb['n_errors']}/371 ảnh gốc và đạt {vn(xb['stress']['swapbg']['macro_f1'])} khi nền bị hoán đổi (pipeline gốc: 0.794). "
                               "Đây là lựa chọn cân bằng nhất cho mô hình tốt nhất; mô hình này có trong demo."})
    if (E2 / "khong_ro_ri" / "table.md").exists() and (SS / "table_models.md").exists():
        s.append({"title": "Nhánh T: bản Augmented của tác giả (7413 ảnh)", "table": SS / "table_models.md", "lead": OLD_CNN,
                  "cols": ["Cấu hình", "G: macro-F1 test", "G: điểm bền", "T: macro-F1 test", "T: điểm bền"], "table_size": 10,
                  "bullets": ["Bản xuất Roboflow: mỗi ảnh gốc 3 file (1 gần nguyên gốc + 2 tăng cường)", "**T-kr** (chia theo ảnh gốc): so được với G",
                              "Ảnh gốc: không cải thiện (0.979 so với 0.983); HOG giảm", "Điểm bền tăng nhẹ (0.769 so với 0.750)",
                              "**T-tl** (chia ngẫu nhiên): 90.6% ảnh test có file cùng ảnh gốc trong train"],
                  "notes": "Bản Augmented của tác giả không giúp trên ảnh gốc, giúp một ít về độ bền ở đúng các phép có trong công thức tăng cường. "
                           "Chia ngẫu nhiên bộ 7413 ảnh gây rò rỉ: 90.6% ảnh test có anh em trong train. Bảng: results/E2_aug_tac_gia/."})
    if (E3 / "table_protocols.md").exists():
        r = j("E3_bai_bao/metrics.json"); v = r["vit_b16|svm_rbf"]; vl = r["vit_b16|svm_linear"]
        s.append({"title": "Nhánh B: phương pháp của bài báo (Ergün 2025): ViT + SVM", "image": F / "E3_papers_protocols.png",
                  "bullets": [f"Tái hiện: ViT + SVM {vn(100 * v['paper_protocol']['accuracy'], 2)}% (bài báo: 99.70%)",
                              f"Giữ nhóm theo ảnh gốc: {vn(100 * v['group_protocol']['accuracy'], 2)}%: thổi phồng ở 19/19 tổ hợp (+0.11 đến +0.90 điểm)",
                              "**B1** (CNN + SVM, trong môn học): ResNet50 99.16%, MobileNetV3 99.27%",
                              f"Giao thức của đồ án: ViT + SVM sai {v['test']['n_errors']}/371 ảnh; điểm bền {vn(v['robust_score'])}-{vn(vl['robust_score'])}",
                              "Bài báo dữ liệu (Ferdaus 2025) không huấn luyện mô hình; không bài nào dùng YOLO"],
                  "notes": "Nhóm tái hiện được kết quả chính của bài báo, nhưng khoảng cách ViT so với CNN nhỏ hơn bài báo công bố nhiều (dưới 1 điểm thay vì 3 điểm). "
                           "Giao thức 5-fold trên bản Augmented có rò rỉ nhỏ nhưng nhất quán. Đặc trưng ViT bền hơn CNN trên bộ kiểm tra khó, đổi lại nặng và chậm hơn khoảng 23 lần. "
                           "Bảng: results/E3_bai_bao/table_protocols.md, table_test.md."})
    if (SS / "table_arms.md").exists():
        s.append({"title": "So sánh bốn nhánh qua cấu hình đại diện", "table": SS / "table_stress.md", "table_size": 10,
                  "notes": "Mỗi nhánh một cấu hình đại diện, chọn theo điểm lúc phát triển. Trên ảnh gốc các nhánh ngang nhau (0 đến vài ảnh sai). Khác biệt nằm ở bộ kiểm tra khó. "
                           "Bảng: results/so_sanh_nhanh/table_arms.md, table_stress.md, table_models.md."})
        if (F / "E_compare_stress.png").exists():
            s.append({"title": "So sánh bốn nhánh theo từng phép thử", "image": F / "E_compare_stress.png",
                      "notes": "Hình cho thấy mỗi nhánh mạnh ở phép thử nào. Không nhánh nào tốt nhất ở mọi phép thử."})
    return s


def _old_slides():
    fin = {k: j(f"final/{k}/metrics.json") for k in ["trad_fusion", "a_vgg16", "b_mobilenetv3"]}
    s = []
    s.append({"layout": "title", "title": "Nhận diện giống chuối từ ảnh",
              "bullets": ["Đồ án môn CS231: Nhập môn Thị giác máy tính", "So sánh đặc trưng màu, cạnh, HOG, KNN, bộ phân lớp tuyến tính và CNN",
                          "Mã nguồn: github.com/Rod-HD/banana-classification"],
              "notes": "Chào thầy/cô và các bạn. Nhóm trình bày đồ án nhận diện 4 giống chuối Bangladesh từ ảnh. "
                       "Mục tiêu không chỉ là có mô hình chính xác mà là thử tất cả phương pháp đã học, so sánh bằng thực nghiệm "
                       "và giải thích kết quả bằng tính chất của từng phương pháp."})
    s.append({"title": "Nội dung", "toc": True,
              "bullets": ["Giới thiệu", "Phương pháp", "Kết quả thực nghiệm", "Phần mở rộng: ba nhánh so sánh", "Kết luận"],
              "notes": "Bài trình bày gồm năm phần: giới thiệu bài toán và dữ liệu; phương pháp; kết quả 30 thí nghiệm và đánh giá cuối; "
                       "phần mở rộng so sánh ba nhánh độc lập với pipeline gốc; ưu điểm, hạn chế và hướng phát triển."})
    s.append({"section": "Giới thiệu", "title": "Thành viên và mức độ hoàn thành",
              "table": [["STT", "Họ và tên", "MSSV", "Công việc", "Mức độ hoàn thành"]] + [[str(i), "", "", "", ""] for i in range(1, 5)],
              "notes": "Phần này nhóm tự điền: thành viên, công việc phụ trách và mức độ hoàn thành."})
    s.append({"title": "Lý do chọn đề tài",
              "bullets": ["Phân loại giống chuối ở chợ đầu mối, cửa hàng hiện làm bằng mắt",
                          "BananaImageBD: ảnh thu thập tại chợ đầu mối và cửa hàng ở Bangladesh, hướng tới nông nghiệp chính xác và chuỗi cung ứng",
                          "Phù hợp để so sánh các phương pháp đã học:",
                          ("4 giống khác nhau cả về màu lẫn hình dạng", 1),
                          ("Dữ liệu nhỏ (2471 ảnh) và mất cân bằng (2.2 lần)", 1),
                          ("Ảnh một quả trên nền trơn: dùng được phân đoạn tách nền", 1)],
              "notes": "Bài toán có ý nghĩa thực tế và đồng thời là bài toán tốt để kiểm chứng các tính chất đã học: "
                       "màu so với hình dạng, quá khớp khi dữ liệu ít, transfer learning, mất cân bằng dữ liệu."})
    s.append({"title": "Phát biểu bài toán",
              "bullets": ["**Input:** một ảnh màu chụp quả hoặc nải chuối",
                          "**Output:** 1 trong 4 giống (Bangla Kola, Champa Kola, Sabri Kola, Sagor Kola) và xác suất từng lớp",
                          "**Ngoài phạm vi:** dinh dưỡng, giống ngoài 4 lớp, độ chín"],
              "image": F / "data_samples.png",
              "notes": "Input là ảnh màu, output là tên giống cùng xác suất 4 lớp. Hình bên phải là ảnh mẫu của 4 giống. "
                       "Có thể thấy Sabri Kola thường là quả nhỏ trên nền xanh nhạt; chi tiết này quan trọng ở phần S2."})
    s.append({"title": "Dữ liệu và quy trình đánh giá",
              "bullets": ["BananaImageBD v2 (Mendeley Data, CC BY 4.0): 2471 ảnh gốc",
                          "Chia stratified 70/15/15 cố định, seed 42: 1729 / 371 / 371",
                          "Truyền thống: 5-fold CV trên train+val; CNN: chọn theo val",
                          "**Test chỉ dùng một lần ở cuối**",
                          "Chỉ số chính: macro-F1 (dữ liệu mất cân bằng)",
                          "Ảnh gần trùng (pHash, Hamming ≤ 2): 42 cặp; ảnh hưởng không đo được"],
              "image": F / "data_split_counts.png",
              "notes": "Quy trình đánh giá chốt từ đầu để mọi phương pháp so sánh được với nhau. Test chỉ dùng một lần. "
                       "Chênh lệch nhỏ hơn độ lệch chuẩn giữa các fold thì nhóm kết luận là chưa đủ cơ sở phân biệt. "
                       "Bảng ảnh gần trùng ở results/data/near_duplicates.json."})
    s.append({"section": "Phương pháp", "title": "Phương pháp: hướng truyền thống",
              "bullets": ["**Đặc trưng màu:** histogram RGB, HSV (8,8,8), H-S; moment màu (9 chiều); màu chủ đạo k-means; CCV",
                          "**Đặc trưng cạnh:** Roberts, Prewitt, Sobel, Laplacian → tổng theo hàng/cột (512 chiều)",
                          "**HOG** tự cài đặt: 64×128, cell 8×8, 9 bin, block 16×16 L2 → 3780 chiều (lệch skimage 2·10⁻⁷)",
                          "**Ghép:** chuẩn hóa từng phần rồi ghép",
                          "**Bộ phân lớp:** KNN (k, độ đo, uniform/distance, brute/kd/ball tree), Logistic Regression; Linear SVM làm bộ phân lớp bổ sung"],
              "notes": "Đây là tất cả đặc trưng và bộ phân lớp đã học. HOG được nhóm tự cài đặt theo các bước của bài giảng để có thể bỏ bước "
                       "chuẩn hóa block cho thí nghiệm C2, và đã đối chiếu với skimage."})
    s.append({"title": "Phương pháp: CNN hai hướng",
              "table": [["Hướng", "Mô hình", "Mô tả"],
                        ["A (bài giảng)", "a_lenet", "Kiểu LeNet-5, ảnh 64×64, học từ đầu"],
                        ["A (bài giảng)", "a_dropout", "2 Conv + Dense(128) + Dropout(0.5), ảnh 128×128"],
                        ["A (bài giảng)", "a_vgg16", "VGG16 ImageNet đóng băng + Dense(1024) + Dense(256)"],
                        ["B (lớn hơn)", "b_mobilenetv3", "MobileNetV3-Small: GĐ1 đóng băng, GĐ2 fine-tune + tăng cường"],
                        ["B (lớn hơn)", "b_resnet50", "ResNet50: GĐ1 đóng băng, GĐ2 mở khối conv5"]],
              "notes": "Hướng A làm đúng các ví dụ trong bài giảng. Hướng B dùng kiến trúc ngoài bài giảng nhưng vẫn là khái niệm đã học: "
                       "transfer learning. Chung: Adam, cross-entropy, dừng sớm theo macro-F1 trên val. "
                       "Khi fine-tune, BatchNorm phải giữ đóng băng (slide N4)."})
    s.append({"section": "Kết quả thực nghiệm", "title": "D1: Rò rỉ khi tăng cường ảnh trước khi chia", "image": F / "D1_leakage.png",
              "bullets": ["Histogram HSV + KNN: thổi phồng +0.021", "HOG: ≈ 0 (trái dự đoán)", "Rò rỉ chỉ hại khi đặc trưng bất biến với phép tăng cường"],
              "notes": "Dự đoán: tăng cường rồi mới chia làm bản sao của ảnh test nằm trong train nên kết quả bị thổi phồng. "
                       "Đúng với histogram vì histogram gần như không đổi khi lật/xoay. Với HOG mức thổi phồng gần 0 vì bản lật có vector khác hẳn. "
                       "Đây là lý do không dùng bản Augmented có sẵn. Bảng: results/D1/table.md."})
    s.append({"title": "M1, M2: Histogram bỏ vị trí; HSV tách độ sáng", "image": F / "M1_shuffle.png",
              "bullets": ["M1: xáo trộn 4×4 → histogram sụt đúng 0.000; HOG, cạnh về mức đoán mò",
                          "M2: nhân V×0.6 → Hist RGB sụt 0.76 đến 0.87, Hist HSV sụt 0.66 đến 0.67, **Hist H-S sụt ≤ 0.027**",
                          "Tách V thành một trục chưa đủ, phải bỏ V khỏi vector"],
              "notes": "M1 khớp hoàn toàn: histogram không chứa thông tin vị trí. M2 khớp một phần: HSV đủ 3 kênh vẫn chứa V nên vẫn sụt mạnh; "
                       "chỉ H-S bền. Bảng: results/M1/table.md, results/M2/table.md."})
    s.append({"title": "M3-M6: Số bin, moment, CCV, ảnh xám", "image": F / "M6_grayscale.png",
              "bullets": ["M3: 4 bin kém rõ; 16³ bin làm KNN giảm (87% phần tử = 0)",
                          "M4: moment 9 chiều: KNN 0.972 nhưng LogReg 0.908",
                          "M5: CCV nhạy bố cục nhưng không tốt hơn histogram",
                          "M6: học lại trên ảnh xám → màu sụt 0.04 đến 0.23; HOG vẫn 0.986"],
              "notes": "Hình là M6. Giống chuối phân biệt được cả bằng màu lẫn hình dạng. Moment màu ít chiều nên biên quyết định tuyến tính không đủ "
                       "(liên hệ P6). CCV không giúp vì ảnh một quả nền trơn, hầu như mọi điểm ảnh đều thuộc vùng liên thông lớn."})
    s.append({"title": "C1, C2: Toán tử cạnh và HOG", "image": F / "C1_edge_noise.png",
              "bullets": ["C1: σ = 5 → vector đổi 43 đến 46% (Prewitt/Sobel), 100% (Roberts), 216% (Laplacian): đúng thứ tự dự đoán",
                          "C2: chuẩn hóa block bền khi làm tối (sụt ≤ 0.009)",
                          "Làm sáng V×1.4: **trái dự đoán**: 68.7% điểm ảnh bão hòa, 14.1% cell mất gradient"],
              "notes": "C1 khớp lý thuyết: toán tử có làm trơn bền hơn, đạo hàm bậc hai nhạy nhất. C2: phép làm sáng gây bão hòa, không còn là "
                       "phép nhân tuyến tính nên chuẩn hóa không khử được. Bảng: results/C1, results/C2."})
    s.append({"title": "C3-C5: Tham số HOG, che 25%, ghép đặc trưng", "image": F / "C5_fusion.png",
              "bullets": ["C3: chỉ cell/kích thước ảnh tạo khác biệt; số bin không",
                          "C4: histogram sập khi che: do **z-score**; Hellinger chỉ sụt 0.012",
                          "C5: H-S + HOG: 0.996 ± 0.003 (màu riêng 0.991, HOG riêng 0.986)"],
              "notes": "C4 là ví dụ cho thấy kết luận phụ thuộc cả bước chuẩn hóa chứ không chỉ đặc trưng. C5: ghép màu và hình dạng tốt nhất, "
                       "nhưng hơn màu riêng chỉ 0.005, bằng độ lệch chuẩn."})
    s.append({"title": "P1-P3: KNN: k, độ đo, cách bình chọn", "image": F / "P1_knn_k.png",
              "bullets": ["P1: k = 1 tốt nhất, hơn quy tắc k = 5 từ 0.006 đến 0.020",
                          "P2: chuẩn hóa đơn vị → Euclidean và cosine cùng 10 láng giềng ở 100% ảnh",
                          "P3: uniform/distance chênh ≤ 0.006, nhưng lưới L1: ưu tiên điểm gần hơn ở 78.1% cặp, kém ở 1.5% (k = 1 hai cách trùng nhau)"],
              "notes": "P1 trái với vế 'k nhỏ nhạy nhiễu' vì các lớp tách nhau rõ và có nhiều ảnh gần giống nhau. "
                       "P2 kiểm chứng đúng điều lý thuyết dự đoán: trên vector đơn vị, khoảng cách Euclidean là hàm đơn điệu của cosine."})
    s.append({"title": "P4-P6: Tốc độ và biên quyết định", "image": F / "P6_linear_vs_knn.png",
              "bullets": ["P4: K-D Tree chậm hơn brute ~60 lần ở 3780 chiều; chỉ nhanh hơn khi ít chiều và ≥ 8400 điểm",
                          "P5: KNN huấn luyện 0.07 s nhưng dự đoán 0.22 ms/ảnh; LogReg ngược lại",
                          "P6 (KNN k=5, Euclidean): 9 chiều LogReg kém KNN 0.064; 3780 chiều hơn 0.039. So với KNN tốt nhất của L1 chỉ còn 0.003"],
              "notes": "Kết quả của cây tìm kiếm luôn trùng brute force, chỉ khác tốc độ. Bộ phân lớp tuyến tính cần nhiều chiều để các lớp tách được."})
    s.append({"title": "Cấu hình truyền thống đã chốt (5-fold CV)", "table": R / "select_traditional" / "table_selected.md",
              "notes": "Sau khi quét siêu tham số: cấu hình ghép H-S + HOG + Logistic Regression tốt nhất, macro-F1 0.996 ± 0.003."})
    s.append({"title": "Hướng A: N1, N2: tham số và lượng dữ liệu", "image": F / "N2_learning_curve.png",
              "bullets": ["N1: tính tay khớp 10/10 lớp; ví dụ conv2 của a_lenet: (5×5×6+1)×16 = 2416",
                          "Lớp Dense sau Flatten chiếm 96 đến 99% số tham số",
                          "N2: 25% → 100% dữ liệu: a_lenet +0.050; pretrained +0.016 đến 0.018"],
              "notes": "Ví dụ tính tay số tham số. Đường cong học cho thấy mô hình học từ đầu cần nhiều dữ liệu hơn; với 25% dữ liệu, "
                       "mô hình pretrained đã ngang a_lenet dùng đủ dữ liệu."})
    s.append({"title": "Hướng A: N3, N5: Dropout và tăng cường ảnh", "image": F / "N5_augment_a_dropout.png",
              "bullets": ["N3 (3 seed): có Dropout 0.941 ± 0.005; không Dropout 0.953 ± 0.006 → **trái dự đoán**",
                          "N5: tăng cường ảnh: khoảng cách loss val - train 0.542 → 0.054",
                          "Chưa có thí nghiệm tách nguyên nhân; một khả năng là dừng sớm (cộng tăng cường) đã đủ điều chuẩn nên Dropout thành thừa"],
              "notes": "Nhóm chưa có thí nghiệm tách nguyên nhân Dropout làm kém đi; một khả năng là dừng sớm theo val đã đủ điều chuẩn. Không dùng lập luận "
                       "\"tham số nằm trước Dropout\": Dropout sau Dense(128) tắt đầu ra của chính lớp đó nên vẫn điều chuẩn trọng số của lớp đó. "
                       "Tăng cường ảnh tác động vào đầu vào và giảm rõ khoảng cách loss val - train."})
    s.append({"title": "Hướng B: N4: đóng băng và fine-tune", "image": F / "N4_finetune_lr.png",
              "bullets": ["MobileNetV3: GĐ1 0.987 → GĐ2 0.993 (1e-5) / 1.000 (1e-4)",
                          "lr 1e-3: dao động, tụt tới 0.917",
                          "BatchNorm để mở khi fine-tune: embedding đổi 82%, đầu phân lớp chỉ đúng 4.7% → phải đóng băng BN"],
              "notes": "Fine-tune giúp nhưng mức tăng nhỏ vì giai đoạn 1 đã cao. Learning rate lớn làm mất ổn định. Chi tiết BatchNorm là bài học cài đặt quan trọng: "
                       "results/N4/table_batchnorm.md."})
    s.append({"title": "N6: So sánh hướng A và hướng B", "table": R / "N6" / "table.md", "lead": OLD_CNN,
              "cols": ["Hướng", "Mô hình", "Macro-F1 val", "Số tham số", "File mô hình (MB)", "Thời gian huấn luyện (s)", "Dự đoán 1 ảnh (ms, CPU)"],
              "notes": "Hướng B tốt hơn. Nhưng 'lớn hơn' không có nghĩa là nặng hơn: MobileNetV3 chỉ 0.94 triệu tham số, 4.3 MB, 12.5 ms mỗi ảnh, "
                       "trong khi a_vgg16 của hướng A nặng 163 MB và mất 130 ms."})
    s.append({"title": "N7, N8: Embedding và độ bền", "image": F / "N8_robustness.png",
              "bullets": ["N7: embedding MobileNetV3 đã fine-tune + KNN = 1.000; embedding ImageNet chưa học + KNN = 0.932",
                          "N8: CNN bền với nhiễu, xoay, ảnh xám",
                          "Che 25%: MobileNetV3 0.659 < HOG 0.801 (trái dự đoán)",
                          "Xáo trộn: a_vgg16 (Flatten) 0.097; MobileNetV3 (GAP) 0.850"],
              "notes": "Không phương pháp nào bền với mọi thay đổi; mỗi phương pháp bền với đúng loại thay đổi mà cấu trúc của nó bất biến."})
    s.append({"title": "I1, I2: Mất cân bằng dữ liệu", "image": F / "I2_imbalance.png",
              "bullets": ["I1: luôn đoán lớp đông nhất: accuracy 0.402, macro-F1 0.143",
                          "KNN k=31: accuracy 0.884 nhưng recall Sagor 0.552",
                          "I2: ở mô hình yếu, các cách xử lý đổi precision lấy recall; ở mô hình mạnh không tác động"],
              "notes": "Accuracy có thể che khuất lớp bị nhận kém; vì vậy chỉ số chính là macro-F1. Với tỉ lệ 2.2 lần, mất cân bằng không phải vấn đề chính."})
    s.append({"title": "S1: Phân đoạn tách nền", "image": F / "S1_segmentation.png",
              "notes": "Ngưỡng toàn cục và thích nghi cắt nhầm phần vỏ sáng màu thành nền, vì trên ảnh xám vỏ vàng sáng gần bằng nền. Các cách dựa trên màu (k-means, Otsu trên khoảng cách màu tới nền) "
                       "cho mask liền nhất. Không có nhãn mask nên đánh giá định tính, kèm số mảnh rời và tỉ lệ lỗ thủng."})
    s.append({"title": "S2: Mô hình dựa vào quả chuối hay vào nền?", "image": F / "S2_background_bias.png",
              "bullets": ["Chỉ 4 góc ảnh 64×64: HOG 0.968; histogram 0.939",
                          "Chỉ 3 số màu nền + KNN: 0.937",
                          "CNN đoán trên ảnh đã xóa quả: 0.683 đến 0.792",
                          "**Dữ liệu thiên lệch theo bối cảnh chụp**",
                          "Chỉ nhìn quả: truyền thống 0.958, CNN 0.926 đến 0.952"],
              "notes": "Đây là phát hiện quan trọng nhất. Mỗi giống được chụp trong điều kiện riêng: nền Sabri xanh hơn, quả Sabri chiếm 5.4% ảnh so với 22% ở Sagor. "
                       "Vì vậy con số gần 100% là độ chính xác trên bộ dữ liệu này, không phải trong điều kiện bất kỳ."})
    s.append({"title": "Kết quả cuối trên tập test (371 ảnh)", "table": R / "final" / "table.md",
              "cols": ["Nhóm", "Mô hình", "Macro-F1 test", "KTC 95% (bootstrap)", "Accuracy test", "Số ảnh sai / 371"], "table_size": 11,
              "notes": f"Truyền thống tốt nhất (H-S + HOG + LogReg) và b_mobilenetv3 đều đúng 371/371 ảnh, macro-F1 "
                       f"{fin['trad_fusion']['macro_f1']:.3f} và {fin['b_mobilenetv3']['macro_f1']:.3f}. a_vgg16 là mô hình hướng A được chọn theo val, đạt "
                       f"{fin['a_vgg16']['macro_f1']:.3f}. Biến thể của mỗi CNN là run cao nhất trên val trong lưới L2. Khoảng tin cậy chồng lên nhau nên không tuyên bố hơn kém giữa các mô hình dẫn đầu."})
    s.append({"title": "Phân tích lỗi", "table": R / "final" / "table_error_pairs.md",
              "bullets": [f"{j('final/summary.json')['n_images_wrong_by_at_least_one_model']} ảnh test bị ít nhất 1/9 mô hình đoán sai",
                          "Nhầm nhiều nhất: Bangla → Sagor 7 lượt, Sagor → Bangla 6 lượt, Sagor → Champa 5 lượt",
                          "Ảnh Sagor bị sai có quả nhỏ hơn trung bình lớp (tỉ lệ diện tích 0.172 so với 0.234)",
                          "Sabri_Kola_5: quả to, nền trắng → 6/9 mô hình sai"],
              "notes": "Lỗi khớp với thiên lệch đo ở S2: ảnh không giống ảnh điển hình của lớp về kích thước quả và nền thì dễ bị đoán sai. "
                       "Bảng: results/final/table_error_pairs.md, table_error_context.md, table_hard_images.md."})
    s.append({"title": "Demo", "image": F / "demo_screenshot.png",
              "notes": "Chạy: python app/app.py. 7 tab: dự đoán, so sánh 4 mô hình, Grad-CAM, thử độ bền bằng các phép của bộ kiểm tra khó, dự đoán nhiều ảnh, tính lại accuracy/precision/recall/F1 và ma trận nhầm lẫn trên val/test, xem bảng và hình trong results/. Thông tin giống chỉ ghi những gì có nguồn."})
    s.append({"title": "Demo: giải thích bằng Grad-CAM", "image": F / "demo_gradcam.png",
              "notes": "Grad-CAM lấy gradient của điểm lớp theo bản đồ đặc trưng của lớp tích chập cuối, tô vùng ảnh mô hình dựa vào. Tab Đánh giá theo metric tính lại đúng các con số trong báo cáo (ví dụ LeNet sai 7/371 ảnh test, macro-F1 0.9777)."})
    s.append({"section": "Kết luận", "title": "Ưu điểm và hạn chế",
              "bullets": ["**Ưu điểm**", ("30 thí nghiệm, mỗi nhận định có bảng hoặc hình; ghi cả kết quả trái dự đoán", 1),
                          ("Quy trình đánh giá chặt: test dùng một lần, CV, độ lệch chuẩn, khoảng tin cậy", 1),
                          ("Mô hình 4.3 MB, 12.5 ms/ảnh, đúng 371/371 ảnh test", 1), ("Chạy lại toàn bộ bằng một lệnh", 1),
                          ("Đối chiếu với bài báo và bản Augmented của tác giả trên cùng tập test", 1),
                          "**Hạn chế**", ("Thiên lệch theo bối cảnh chụp (S2): chỉ nhìn nền vẫn đạt 0.93 đến 0.99", 1),
                          ("Mỗi quả chụp nhiều mặt, chia ngẫu nhiên không tách theo quả: lạc quan 0.02 đến 0.07 (X1)", 1),
                          ("Test nhỏ; bộ kiểm tra khó là biến đổi tổng hợp, chưa có ảnh thật ngoài bối cảnh", 1),
                          "**Hướng phát triển:** chia dữ liệu theo quả; ảnh cùng bối cảnh cho 4 giống"],
              "size": 17,
              "notes": "Nhóm nhấn mạnh hạn chế thiên lệch nền vì nó quyết định cách hiểu con số 100%."})
    s.append({"title": "Tài liệu tham khảo",
              "bullets": ["BananaImageBD, Mendeley Data v2, DOI 10.17632/ptfscwtnyz.2 (CC BY 4.0)", "Bài giảng CS231",
                          "Ferdaus et al. 2025, Data in Brief 58, 111239; Ergün 2025, Scientific Reports 15, 10366",
                          "Dalal & Triggs 2005 (HOG); Pass et al. 1996 (CCV); Stricker & Orengo 1995 (moment màu); Otsu 1979",
                          "LeCun et al. 1998; Simonyan & Zisserman 2015; He et al. 2016; Howard et al. 2019",
                          "Srivastava et al. 2014 (Dropout); Ioffe & Szegedy 2015 (BatchNorm); Dosovitskiy et al. 2021 (ViT); scikit-learn, TensorFlow/Keras, OpenCV"],
              "size": 15, "notes": "Danh sách đầy đủ ở mục 7 của báo cáo. Cảm ơn thầy/cô và các bạn đã lắng nghe."})
    return s


def detail_slides():
    """Các slide thí nghiệm (D1 tới phân tích lỗi) và phần mở rộng, bỏ các slide mở đầu, demo, kết luận của bản cũ."""
    s = _old_slides()
    i0 = next(k for k, x in enumerate(s) if x["title"].startswith("D1"))
    i1 = next(k for k, x in enumerate(s) if x["title"] == "Phân tích lỗi")
    out = s[i0:i1 + 1] + extension_slides()
    for x in out:
        x.pop("section", None)
        txt = " ".join(map(str, x.get("bullets") or [])) + (" ".join(" ".join(r) for r in md_rows(x["table"])) if x.get("table") else "")
        if re.search(r"(?<![\d.])\d\.\d{3}(?!\d)", txt):          # bảng gốc của các thí nghiệm này ghi 3 chữ số thập phân
            x["lead"] = (x.get("lead", "") + " Số liệu theo bảng gốc của thí nghiệm, 3 chữ số thập phân.").strip()
        key = next((k for pre, k in DETAIL_KEYS if x["title"].startswith(pre)), None)
        if key:
            x["key"] = key
    return out


# khóa của slide phụ lục cũ (theo đầu tiêu đề), để slide chính và lý giải trỏ tới "PL k"
DETAIL_KEYS = [("D1", "D1"), ("M1, M2", "M1-M2"), ("M3-M6", "M3"), ("C1, C2", "C1-C2"), ("C3-C5", "C3-C5"), ("P1-P3", "P1-P3"), ("P4-P6", "P4-P6"),
               ("Cấu hình truyền thống đã chốt", "selected"), ("Hướng A: N1, N2", "N1-N2"), ("Hướng A: N3, N5", "N3-N5"), ("Hướng B: N4", "N4"), ("N6", "N6"),
               ("N7, N8", "N7-N8"), ("I1, I2", "I1-I2"), ("S1", "S1"), ("S2", "S2"), ("Nhánh X: làm sạch", "X1"), ("Nhánh X: chọn", "X2-X3"), ("Nhánh X-a", "X-a"), ("Nhánh X-b", "X-b"), ("Nhánh T", "T"),
               ("Nhánh B", "B"), ("Mở rộng: ba nhánh", "ext")]


def error_all_slides():
    """Hình đủ mọi ảnh sai của mô hình có hơn 6 ảnh sai (results/figures/errors_<mô hình>_all.png, do error_figs sinh); thiếu file thì bỏ qua."""
    return [{"key": f"errors-all-{m}", "title": f"Phân tích lỗi: mọi ảnh sai của {m}", "image": F / f"errors_{m}_all.png",
             "notes": f"Đủ mọi ảnh sai của {m} (slide chính chỉ hiện 6 ảnh). Nguồn: results/final/errors.csv" + (", ảnh sai out-of-fold của 5-fold CV." if m == "trad_fusion" else ".")}
            for m in ("trad_edge", "a_lenet", "trad_fusion") if have(f"figures/errors_{m}_all.png")]


def new_exp_slides():
    """Slide của thí nghiệm bổ sung L4-L9 (kế hoạch v2 mục A.3): mỗi bảng results/<mã>/table*.md một slide; tự ẩn khi mã chưa chạy."""
    out = []
    for code, (label, f) in PENDING.items():
        if not have(f):
            continue
        for k, path in enumerate(sorted((R / code).glob("table*.md"))):
            head = next((l.lstrip("# ").strip() for l in path.read_text(encoding="utf-8").splitlines() if l.startswith("#")), "")
            out.append({**({"key": code} if k == 0 else {}), "title": f"{code}: {label}", "lead": head, "table": path, "table_size": 10,
                        "notes": f"Bảng {path.relative_to(R.parent).as_posix()} (thí nghiệm bổ sung {code}, quy tắc chọn ghi trước ở docs/ke-hoach-thuc-nghiem.md mục 14)."})
    return out


def appendix_slides():
    """Slide phụ lục của các lưới L1-L3, D2 và các slide chi tiết đã rút khỏi phần chính (bảng điểm khác biệt giữa các phương pháp nay ở
    phần chính: common.differences)."""
    return [
        {"key": "metric-example", "title": "Độ đo: ví dụ đọc ma trận nhầm lẫn (a_vgg16, test)", "image": R / "final" / "a_vgg16" / "confusion_matrix.png", "ratio": 0.5,
         "bullets": ["Hàng là lớp thật, cột là lớp dự đoán; chia theo tổng hàng thì đường chéo là recall", "Ví dụ: " + cm_example()],
         "notes": "Ví dụ tính tay chuyển từ slide độ đo xuống phụ lục (kế hoạch v2 mục C.3)."},
        {"key": "D2", "title": "D2: Version 1 hay Version 2 của bộ dữ liệu", "stack": True,
         "table": table("D2/table.md", ["Cấu hình", "CV, Version 2", "CV, thêm 41 ảnh của Version 1 vào phần huấn luyện", "Chênh CV", "Test, Version 2", "Test, thêm ảnh Version 1"],
                        rename={"CV, thêm 41 ảnh của Version 1 vào phần huấn luyện": "CV, thêm 41 ảnh Version 1", "Test, thêm ảnh Version 1": "Test, thêm ảnh"}), "tab_h": "0.36\\textheight", "bsize": "\\footnotesize",
         "bullets": ["Hai phiên bản chỉ khác nhau ở 41 ảnh Champa Kola có trong Version 1 mà không có trong Version 2; 41 ảnh này không gần trùng với ảnh nào của Version 2 (khoảng cách Hamming 6 đến 16, ngưỡng gần trùng là 2)",
                     "Thêm 41 ảnh vào phần huấn luyện, giữ nguyên phần đánh giá: chênh CV -0.0019 đến +0.0005, nhỏ hơn độ lệch chuẩn giữa các fold (0.0031 đến 0.0147) ở cả 4 cấu hình",
                     "Trên test: ba cấu hình giữ nguyên số ảnh sai, cấu hình ghép từ 0 thành 1 ảnh sai (nằm trong sai số). Kết luận: thêm ảnh của Version 1 không có lợi",
                     "Vì sao: 41 ảnh đều thuộc Champa Kola, lớp đã đông nhất và không phải lớp bị nhận kém"],
         "notes": "Thí nghiệm D2: thêm 41 ảnh chỉ có ở Version 1 vào phần huấn luyện của 4 cấu hình truyền thống đã chốt, đánh giá trên cùng fold giữ lại và cùng tập test của Version 2. Bảng: results/D2/table.md, table_versions.md."},
        {"key": "L1-factors", "title": "L1: mọi yếu tố, so từng cặp phương án (bảng đầy đủ)",
         "table": table("L1/table_factors.md", ["Yếu tố", "Phương án A", "Phương án B", "Số cặp cấu hình", "Chênh macro-F1 trung bình (A - B)", "A tốt hơn", "Bằng nhau", "B tốt hơn"],
                        rename={"Số cặp cấu hình": "Số cặp", "Chênh macro-F1 trung bình (A - B)": "Chênh (A - B)"}),
         "notes": "Bảng đầy đủ của results/L1/table_factors.md. Ba dòng \"Cách ghép\" so ở cùng một giá trị C; với LogReg và Linear SVM phép so này không công bằng, xem hai slide sau."},
        {"key": "L1-fusion-best", "title": "L1: hai cách ghép, mỗi cách dùng siêu tham số tốt nhất của nó", "stack": True, "tab_h": "0.30\\textheight",
         "lead": "Macro-F1 5-fold CV, trung bình trên 30 cặp đặc trưng màu × hình dạng; mỗi cách ghép lấy C hoặc k tốt nhất của chính nó trên từng cặp. Chênh tính trước khi làm tròn.",
         "table": table("L1/table_fusion_best.md", ["Bộ phân lớp", "z-score chung", "Chuẩn hóa từng phần", "Chênh trung bình", "Từng phần tốt hơn / bằng / kém hơn",
                                                     "C hoặc k hay gặp nhất, z-score chung", "C hoặc k hay gặp nhất, từng phần"],
                        rename={"Chuẩn hóa từng phần": "Từng phần", "Chênh trung bình": "Chênh", "Từng phần tốt hơn / bằng / kém hơn": "Tốt hơn / bằng / kém (30 cặp)",
                                "C hoặc k hay gặp nhất, z-score chung": "C, k tốt nhất: chung", "C hoặc k hay gặp nhất, từng phần": "C, k tốt nhất: từng phần"}),
         "bullets": ["So ở cùng một giá trị C thì kết luận đảo ngược với LogReg và Linear SVM (bảng PL sau): chia đặc trưng cho căn số chiều d tương đương chia C cho d",
                     "Kết luận: giữ chuẩn hóa từng phần, kèm điều kiện phải chọn lại C"],
         "notes": "Bảng của slide \"vì sao ghép bằng chuẩn hóa từng phần\" cũ, chuyển xuống phụ lục (kế hoạch v2 mục C.3); lời lý giải nằm trong kịch bản."},
        {"key": "L1-fusion-by-c", "title": "L1: hai cách ghép theo từng mức C", "table": R / "L1" / "table_fusion_by_c.md", "stack": True, "tab_h": "0.52\\textheight", "bsize": "\\footnotesize",
         "bullets": ["Chênh lệch âm đến hoàn toàn từ các mức C nhỏ: ở C nhỏ nhất, chuẩn hóa từng phần sập còn 0.7034 (LogReg) và 0.6775 (Linear SVM)",
                     "Từ C = 10 (LogReg) và C = 1 (Linear SVM) trở lên, chuẩn hóa từng phần hơn 0.0091 đến 0.0130 và thắng ở 23 đến 30 trên 30 cặp đặc trưng",
                     "Giới hạn: C tốt nhất của chuẩn hóa từng phần nằm ở mức cao nhất của lưới ở phần lớn số cặp; nhóm chưa thử C lớn hơn"],
         "notes": "Macro-F1 5-fold CV trung bình trên 30 cặp đặc trưng màu × hình dạng, theo từng mức C. Chia đặc trưng cho căn số chiều d tương đương với chia C cho d, nên cùng một C mà hai cách ghép ứng với hai mức điều chuẩn khác nhau."},
        {"key": "L1-fusion-hog", "title": "L1: ghép từng đặc trưng màu với HOG so với dùng riêng",
         "table": [[c.replace("màu riêng", "màu").replace("HOG riêng", "HOG").replace("ghép, z-score chung", "ghép chung").replace("ghép, chuẩn hóa từng phần", "ghép từng phần") for c in r]
                   for r in md_rows(R / "L1" / "table_fusion_hog.md")],
         "lead": "Macro-F1 5-fold CV của cấu hình tốt nhất. \"Ghép chung\": z-score chung; \"ghép từng phần\": chuẩn hóa từng phần.",
         "notes": "Với KNN, ghép theo z-score chung cho 0.9829 đến 0.9850, gần như trùng điểm của HOG dùng riêng (0.9831): phần màu hầu như không có tiếng nói trong khoảng cách. "
                  "Chuẩn hóa từng phần đưa điểm lên 0.9844 đến 0.9922, cao hơn cả hai phần dùng riêng ở cả 6 cặp."},
        {"title": "L1: KNN theo k trên từng đặc trưng đơn (5-fold CV)", "table": R / "L1" / "table_knn.md",
         "lead": "k = 1 thì hai cách bình chọn cho cùng kết quả: bảng ghi \"bình chọn số đông\", cấu hình đã chốt ghi \"ưu tiên điểm gần\", điểm như nhau.",
         "notes": "Macro-F1 tốt nhất của KNN theo từng giá trị k, lấy trên mọi độ đo, mọi cách chuẩn hóa và hai cách bình chọn. k = 1 tốt nhất trên 11/11 đặc trưng đơn."},
        {"title": "L1: KNN theo cách chuẩn hóa và độ đo", "table": R / "L1" / "table_knn_scale.md",
         "notes": "Manhattan hơn Euclidean (cùng z-score) trên 10/11 đặc trưng; ngoại lệ là màu chủ đạo, hai độ đo ngang nhau. Hellinger là cấu hình KNN tốt nhất của Hist HSV."},
        {"title": "L1: 15 cấu hình cao nhất và cấu hình đã chốt", "table_size": 8, "table": R / "L1" / "table_top.md",
         "cols": ["Hạng (CV)", "Đặc trưng", "Bộ phân lớp", "Cấu hình", "Số chiều", "Macro-F1 (5-fold CV)", "Ghi chú"],
         "notes": "Cấu hình đã chốt đứng hạng 1. Cả 15 cấu hình đầu bảng là một histogram màu hoặc CCV ghép với HOG, bộ phân lớp tuyến tính (8 LogReg, 7 Linear SVM), 14/15 dùng chuẩn hóa từng phần."},
        {"title": "L1: so ba bộ phân lớp trên 41 bộ đặc trưng", "table": R / "L1" / "table_clf.md",
         "notes": "Số bộ đặc trưng mà mỗi bộ phân lớp cho macro-F1 cao nhất, và macro-F1 trung bình của cấu hình tốt nhất. Không bộ phân lớp nào thắng ở mọi nơi; ở các cặp ghép với HOG, bộ phân lớp tuyến tính hơn KNN."},
        {"title": "L1: 12 bộ đặc trưng cao nhất × bộ phân lớp", "table": R / "L1" / "table_top_features.md",
         "notes": "Mười hai bộ đặc trưng có macro-F1 cao nhất trong 41 bộ."},
        {"key": "L3", "title": "L3: chọn cấu hình theo CV hay theo test, theo từng họ đặc trưng", "table": R / "L3" / "table.md",
         "lead": "Mức lạc quan tính trước khi làm tròn. k = 1 thì hai cách bình chọn KNN cho cùng kết quả (\"bình chọn số đông\" ở đây và \"ưu tiên điểm gần\" ở cấu hình đã chốt cùng điểm).",
         "cols": ["Nhóm", "Số cấu hình", "Chọn theo CV", "CV của nó", "Test của nó", "Chọn theo test", "CV", "Test", "Mức lạc quan (test chọn theo test - test chọn theo CV)"],
         "colspec": "l l p{3.6cm} l l p{3.6cm} l l p{2.6cm}",
         "notes": "Cột CV của nó, Test của nó: cấu hình chọn theo CV. Cột CV, Test: cấu hình chọn theo test. Thí nghiệm này chỉ để kiểm chứng quy trình."},
        {"key": "L3-fig", "title": "L3: điểm CV và điểm test của 2280 cấu hình", "image": F / "L3_cv_vs_test.png",
         "notes": "Mỗi chấm là một cấu hình; trục ngang là macro-F1 5-fold CV, trục dọc là macro-F1 test. Chỉ để kiểm chứng quy trình, không cấu hình nào được chọn theo test."},
        {"key": "L2-switch", "title": "L2: biến thể chốt ban đầu và biến thể chốt sau lưới", "stack": True, "tab_h": "0.40\\textheight", "table": l2_switch(),
         "bullets": ["Quy tắc ghi trước khi chạy lưới: chọn theo macro-F1 val; biến thể chốt ban đầu bị thay nếu lưới tìm ra cấu hình cao hơn",
                     "Chỉ a_dropout đổi vượt nhiễu giữa các seed (độ lệch chuẩn 0.005 đến 0.006, N3); các lần đổi còn lại chênh 0 đến 2 ảnh val"],
         "notes": "Bảng của slide \"áp dụng quy tắc đã ghi trước\" cũ, chuyển xuống phụ lục (kế hoạch v2 mục C.3)."},
        {"key": "cnn-grid", "title": "CNN: các cấu hình khảo sát (lưới L2)",
         "table": [["Mô hình", "Yếu tố và các mức (chạy mọi tổ hợp)", "Số lần huấn luyện"]] +
                  [[m, " × ".join(f"{f} ({', '.join(dict.fromkeys(lv[i] for lv in sp['cells']))})" for i, f in enumerate(sp["factors"])), str(len(sp["cells"]))] for m, sp in CNN_RUNS.items()],
         "notes": "Mỗi CNN một lưới đầy đủ, cùng tập train, seed 42; chọn theo macro-F1 val."},
        {"key": "errors-all", "title": "Phân tích lỗi: ảnh test bị ít nhất một trong 9 mô hình đoán sai", "image": F / "final_errors_all.png", "ratio": 0.42,
         "table": R / "final" / "table_error_pairs.md",
         "notes": "Hình gộp của bản cũ (mỗi mô hình nay có slide lỗi riêng ở phần chính). Bảng: results/final/table_error_pairs.md, table_hard_images.md, table_error_context.md."},
        {"title": "L2: lưới đầy đủ của CNN hướng A (đủ các cột)", "table": R / "L2" / "table_huong_a.md", "table_size": 8,
         "cols": ["Mô hình", "Cấu hình", "Run", "Macro-F1 val", "Accuracy val", "Accuracy train", "Loss val", "Epoch chọn / tổng", "Macro-F1 test", "Ghi chú"],
         "notes": "Ghi chú \"đã chốt ở bước 4-5\" là biến thể chốt ban đầu, khi mới đổi từng yếu tố một."},
        {"title": "L2: lưới đầy đủ của CNN hướng B (đủ các cột)", "table": R / "L2" / "table_huong_b.md", "table_size": 7,
         "cols": ["Mô hình", "Cấu hình", "Run", "Macro-F1 val", "Accuracy val", "Accuracy train", "Loss val", "Epoch chọn / tổng", "Macro-F1 test", "Ghi chú"],
         "notes": "Ghi chú \"đã chốt ở bước 4-5\" là biến thể chốt ban đầu, khi mới đổi từng yếu tố một."},
    ]

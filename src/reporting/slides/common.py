"""Slide phần chung (người nói: CHUNG_SPEAKER, mặc định Quốc Duy): mở đầu, bài toán, tổng quan phương pháp, dataset, độ đo,
so sánh 9 mô hình, khác tài liệu tham khảo, demo, nhận xét, kết luận (kế hoạch v2 mục C.2: trang 1-10, 32-34, 58-65 của bản 65 trang), và trang
"điểm khác biệt giữa các phương pháp" (review G8-G12 lỗi 1.3: chuyển từ phụ lục lên sau trang Grad-CAM, nên từ trang 30 số trang tăng 1).
Mỗi hàm trả danh sách slide của một khối liền nhau; build.PARTS ghép theo thứ tự."""
from __future__ import annotations

import json
import re

from ... import params as P
from ...config import ROOT
from .helpers import (CNN_RUNS, COURSE, F, MEMBERS, PENDING, PRESENTERS, PROBLEM_TEX, REPO, SCOPE_TEX, SHOW_PENDING, TEACHER, TITLE, crop, dicts,
                      f4, fin, have, j, split_rows, table)

QD, TD, K = (PRESENTERS[k] for k in ("quocduy", "thaiduy", "khoa"))


def intro():
    """Trang 1-10: bìa, nội dung, lý do, phát biểu, phạm vi, minh họa, tổng quan phương pháp."""
    names = ", ".join(n for n, _ in MEMBERS)
    s = []
    s.append({"key": "chung-cover", "layout": "title", "title": TITLE,
              "bullets": [f"Đồ án môn {COURSE}", f"Giảng viên hướng dẫn: {TEACHER}"] + [f"{n} ({m})" for n, m in MEMBERS] + [f"Mã nguồn: {REPO}"],
              "notes": f"Kính chào thầy và các bạn. Nhóm em gồm ba thành viên: {names}. Hôm nay nhóm em trình bày đồ án nhận diện giống chuối từ ảnh."})
    s.append({"key": "chung-toc", "title": "Nội dung báo cáo", "toc": True,
              "bullets": ["Lý do, cơ sở thực hiện đề tài", "Phát biểu và minh họa bài toán", "Phương pháp giải quyết", "Thực nghiệm", "Nhận xét và kết luận"],
              "notes": "Bài trình bày gồm năm phần: lý do chọn đề tài, bài toán cần giải, các phương pháp, thực nghiệm để chọn và đánh giá từng phương pháp, rồi nhận xét và kết luận."})
    s.append({"key": "chung-reason", "section": "Lý do, cơ sở thực hiện đề tài", "title": "Lý do chọn đề tài",
              "image": F / "data_samples.png", "ratio": 0.56, "bsize": "\\small",
              "bullets": ["**Nhu cầu thực tế:** chuối có nhiều giống, giá bán và cách dùng khác nhau; ở chợ, việc nhận ra giống vẫn làm bằng mắt",
                          "**Cơ sở thực hiện:** bộ dữ liệu công khai BananaImageBD (CC BY 4.0), 4 giống chuối phổ biến ở Bangladesh, chụp tại chợ và cửa hàng; có bài báo trên cùng dữ liệu để đối chiếu",
                          "**Hợp với kiến thức môn học:**",
                          ("4 giống khác nhau cả màu lẫn hình dạng: so sánh được đặc trưng màu, cạnh, HOG và CNN", 1),
                          ("Dữ liệu nhỏ (2471 ảnh), lệch lớp (2.2 lần): thấy rõ quá khớp và lợi ích của transfer learning", 1),
                          ("Ảnh một quả trên nền trơn: dùng được phân đoạn để kiểm tra mô hình nhìn quả hay nhìn nền", 1)],
              "notes": "Nhóm em chọn đề tài vì hai lý do. Thứ nhất là nhu cầu thực tế: các giống chuối khác nhau về giá và cách dùng, nhưng người mua thường chỉ nhận ra bằng kinh nghiệm, "
                       "nên chương trình nhận diện từ ảnh là có ích. Thứ hai là có cơ sở để làm: bộ dữ liệu BananaImageBD công khai, kèm bài báo để đối chiếu. "
                       "Bài toán cũng vừa với môn học: bốn giống khác nhau cả về màu lẫn hình dạng, nên so được đặc trưng màu, đặc trưng hình dạng và CNN trên cùng một bài."})
    s.append({"key": "chung-problem", "section": "Phát biểu và minh họa bài toán", "title": "Phát biểu bài toán", "tex": PROBLEM_TEX,
              "bullets": ["**Đầu vào (Input):** tập dữ liệu D gồm N mẫu đã gán nhãn (x_i, y_i); tập nhãn L gồm 4 giống (Bangla Kola, Champa Kola, Sabri Kola, Sagor Kola); x_i là ảnh màu chụp một quả chuối, y_i thuộc L là giống của quả chuối",
                          "**Đầu ra (Output):** mô hình phân lớp f; với ảnh mới x, f(x) = p = (p1, p2, p3, p4), p_k ≥ 0, tổng bằng 1, nhãn dự đoán ŷ = argmax p_k thuộc L",
                          "**Khi sử dụng:** Input là một ảnh màu chụp một quả chuối; Output là nhãn ŷ (tên giống) và xác suất p của 4 lớp"],
              "notes": "Nhóm em phát biểu đây là bài toán phân loại ảnh tĩnh, không phải phát hiện đối tượng hay xử lý video. Đầu vào khi học là tập D gồm N cặp ảnh và nhãn: "
                       "mỗi ảnh x là ảnh màu, giá trị điểm ảnh từ 0 đến 255, chụp đúng một quả chuối; nhãn y là một trong bốn giống của tập L. "
                       "Đầu ra là một mô hình f. Điểm nhóm em muốn nhấn mạnh là f không chỉ trả về tên giống, mà trả về một vector xác suất gồm bốn số không âm, cộng lại bằng một; "
                       "nhãn dự đoán là lớp có xác suất lớn nhất. Khi dùng thật, người dùng đưa vào một ảnh, nhận lại tên giống và độ tin cậy của từng giống."})
    s.append({"key": "chung-scope", "title": "Phạm vi và giả định", "tex": SCOPE_TEX,
              "bullets": ["**Phạm vi:** bốn giống chuối của BananaImageBD; phân loại ảnh tĩnh, một quả chuối mỗi ảnh; không xác định vị trí quả, không phân loại độ chín",
                          "**Giả định đầu vào:** ảnh chụp đúng một quả chuối thuộc một trong bốn giống, trên nền trơn như trong bộ dữ liệu",
                          "Đầu ra chỉ gồm 4 lớp, không có lớp \"khác\": ảnh ngoài phạm vi vẫn bị gán vào một trong bốn giống"],
              "notes": "Phạm vi giới hạn theo đúng bộ dữ liệu: bốn giống chuối, ảnh tĩnh, mỗi ảnh một quả trên nền trơn. Nhóm em không định vị quả trong ảnh và không phân loại độ chín. "
                       "Giả định quan trọng nhất là đầu ra chỉ có bốn lớp, không có lớp khác. Vì vậy đưa vào ảnh không phải chuối thì chương trình vẫn trả về một trong bốn giống; "
                       "đó là đúng theo phát biểu, không phải lỗi."})
    s.append({"key": "chung-illustration", "title": "Minh họa bài toán", "image": crop("problem_io", (0, 20, 1288, 512)),   # 2 ví dụ đầu: hình to hơn
              "notes": "Hình này minh họa phát biểu vừa nêu: ảnh đi vào mô hình, đi ra bốn xác suất, cột cao nhất là nhãn dự đoán. Số trong hình là đầu ra thật của mô hình MobileNetV3."})
    n_cfg = j("L1/summary.json")["n_configs"]; n_cnn = sum(len(sp["cells"]) for sp in CNN_RUNS.values())
    s.append({"key": "chung-methods", "section": "Phương pháp giải quyết", "title": "Tổng quan phương pháp", "src": ["L1/summary.json"],
              "image": crop("method_overview", (20, 8, 1214, 518)), "stack": True, "img_h": "0.62\\textheight",
              "bullets": [f"**{QD}:** đặc trưng màu, KNN, tách nền, LeNet và LeNet-Dropout",
                          f"**{TD}:** vector cạnh, HOG, Logistic Regression và Linear SVM, ghép đặc trưng",
                          f"**{K}:** transfer learning VGG16, MobileNetV3, ResNet50, đóng băng rồi fine-tune, Grad-CAM"],
              "notes": "Nhóm em giải bài toán theo hai hướng. Hướng truyền thống: rút một feature vector do mình thiết kế, như màu, cạnh hay HOG, rồi đưa vào bộ phân lớp KNN hoặc tuyến tính. "
                       "Hướng học sâu: dùng CNN, hoặc tự huấn luyện từ đầu, hoặc dùng lại mạng đã học trên ImageNet. "
                       "Mỗi bạn trình bày các phương pháp mình phụ trách, theo đúng thứ tự trên slide; mỗi phương pháp có một trang ý tưởng ngắn và một trang cấu hình nhóm em dùng. "
                       f"Các lựa chọn chính đều có thực nghiệm so sánh: lưới {n_cfg} cấu hình cho hướng truyền thống và {n_cnn} lần huấn luyện CNN; "
                       "chỗ nào chưa có lưới, nhóm em nói rõ ở trang đó."})
    for x in s:
        x.update(who="chung")
    return s


def differences():
    """Trang 30: điểm khác biệt giữa các phương pháp (phiếu chấm mục 3; trước đây ở phụ lục). Không phải slide "vì sao A không B"."""
    dims = {d["Đặc trưng"]: int(d["Số chiều"]) for d in dicts("L1/table_single.md")}
    col = [int(d["Số chiều"]) for d in dicts("L1/table_single.md") if d["Họ"] == "màu"]
    s = [{"key": "chung-diff", "title": "Điểm khác biệt giữa các phương pháp", "src": ["L1/table_single.md"],
          "colspec": "p{4.3cm} p{2.6cm} p{3.3cm} l p{3.4cm}",
          "lead": "Ba câu hỏi: đặc trưng do ai tạo ra; có giữ vị trí trong ảnh không; phải học bao nhiêu từ ảnh chuối.",
          "table": [["Phương pháp", "Đặc trưng do ai tạo", "Vị trí trong ảnh", "Số chiều", "Phải học từ ảnh chuối"],
                    ["Đặc trưng màu (histogram, moment, màu chủ đạo, CCV)", "người thiết kế (feature vector)", "bỏ hẳn (toàn cục)", f"{min(col)} đến {max(col)}", "chỉ bộ phân lớp"],
                    ["Vector cạnh", "người thiết kế", "giữ một phần (theo hàng, theo cột)", str(dims["Cạnh Roberts"]), "chỉ bộ phân lớp"],
                    ["HOG", "người thiết kế", "giữ theo từng ô (cell)", str(dims["HOG"]), "chỉ bộ phân lớp"],
                    ["LeNet, LeNet-Dropout (học từ đầu)", "mạng tự học (embedding)", "giữ (cửa sổ tích chập)", "84; 64", "mọi trọng số: cần nhiều ảnh nhất"],
                    ["VGG16 đóng băng", "học sẵn trên ImageNet (embedding)", "giữ (7 × 7 × 512)", "25088", "chỉ phần đầu mới"],
                    ["MobileNetV3, ResNet50 fine-tune", "học sẵn, chỉnh trên ảnh chuối", "mất sau GAP", "576; 2048", "phần đầu, rồi chỉnh thân với lr nhỏ"]],
          "notes": "Em tóm tắt chỗ khác nhau giữa các phương pháp theo ba câu hỏi. "
                   "Một, đặc trưng do người thiết kế hay do mạng tự học. Hai, đặc trưng bỏ vị trí như histogram màu, hay giữ vị trí như HOG và CNN. "
                   "Ba, phải học bao nhiêu từ ảnh chuối: hướng truyền thống và VGG16 đóng băng chỉ học phần cuối, còn LeNet học mọi trọng số nên cần nhiều dữ liệu nhất.",
          "who": "chung"}]
    return s


def data_metrics():
    """Trang 32-34: dataset (nguồn, chia tập), độ đo."""
    s = []
    v = dicts("D2/table_versions.md")
    d2 = [float(d["Chênh CV"]) for d in dicts("D2/table.md")]
    i1 = j("I1/metrics.json")["Luôn đoán lớp đông nhất (Champa Kola)"]
    l3 = {r["Nhóm"]: r for r in j("L3/metrics.json")["rows"]}; OPT = "Mức lạc quan (test chọn theo test - test chọn theo CV)"
    n1 = next(d for d in v if d["Lớp"].startswith("Tổng"))["Chỉ có ở Version 1"]
    v2 = {d["Lớp"]: int(d["Version 2"]) for d in v if not d["Lớp"].startswith("Tổng")}
    n_test = sum(map(sum, fin("trad_fusion")["confusion_matrix"]))
    s.append({"key": "chung-data", "section": "Thực nghiệm", "title": "4.1 Dataset: nguồn ảnh", "ratio": 0.52, "src": ["D2/table_versions.md"],
              "table": table("D2/table_versions.md", ["Lớp", "Version 1", "Version 2", "Chỉ có ở Version 1"], rename={"Chỉ có ở Version 1": "Chỉ ở Version 1"}),
              "bullets": ["**BananaImageBD, Version 2** (Mendeley Data, CC BY 4.0): bộ dữ liệu **có sẵn** của Ferdaus và cộng sự, nhóm không tự thu thập",
                          "**2471 ảnh** gốc, 4 giống; mỗi quả đặt trên giấy trắng, chụp bằng điện thoại; 2469 ảnh 256 × 256, 2 ảnh lệch cỡ được resize",
                          "Lệch lớp: Champa Kola 994 ảnh, gấp 2.2 lần Bangla Kola (444 ảnh)",
                          f"Version 1 có thêm {n1} ảnh; thêm vào phần huấn luyện không cải thiện ({{PL:D2}})"],
              "links": [("Ferdaus và cộng sự (2024), BananaImageBD V2, Mendeley Data", "https://doi.org/10.17632/ptfscwtnyz.2"),
                        ("Ferdaus và cộng sự (2025), Data in Brief 58", "https://doi.org/10.1016/j.dib.2024.111239")],
              "why": [("Vì sao dùng Version 2 mà không Version 1?", f"D2: thêm {n1} ảnh chỉ có ở Version 1 (đều là Champa Kola) vào phần huấn luyện của 4 cấu hình truyền thống, "
                       f"macro-F1 5-fold CV đổi từ {min(d2):+.4f} đến {max(d2):+.4f}, nhỏ hơn độ lệch chuẩn giữa các fold; Version 2 là bản tác giả cập nhật sau.", "D2"),
                      ("Vì sao không dùng bản Augmented có sẵn?", "D1: tăng cường rồi mới chia tập thì bản sao của ảnh test nằm trong train; Hist HSV + KNN bị thổi phồng accuracy "
                       "khoảng 0.02 (bảng D1, 3 chữ số). Nhánh T dùng bản Augmented chia đúng cách: không cải thiện trên ảnh gốc.", "D1")],
              "notes": "Nhóm em dùng bộ dữ liệu có sẵn BananaImageBD, phiên bản 2 trên Mendeley Data, giấy phép CC BY; nhóm em không tự thu thập ảnh. "
                       "Mỗi ảnh là một quả chuối đặt trên giấy trắng, chụp bằng điện thoại. "
                       f"Tổng cộng {sum(v2.values())} ảnh gốc của bốn giống, và dữ liệu lệch lớp: Champa Kola nhiều nhất với {v2['Champa Kola']} ảnh, "
                       f"gấp {v2['Champa Kola'] / v2['Bangla Kola']:.1f} lần Bangla Kola; đây là lý do nhóm em dùng macro-F1 ở trang sau. "
                       f"Bảng trên slide so hai phiên bản: phiên bản 1 có thêm {n1} ảnh Champa; nhóm em đã thử thêm chúng vào phần huấn luyện và không thấy cải thiện."})
    s.append({"key": "chung-split", "title": "4.1 Dataset: chia train / val / test", "table": split_rows(), "stack": True,
              "bullets": [f"Chia một lần, cố định (seed {P.SEED}), **phân tầng theo lớp**, tỉ lệ {' / '.join(str(round(100 * x)) for x in P.SPLIT)}",
                          f"**Truyền thống:** chọn cấu hình bằng {P.N_FOLDS}-fold cross-validation trên train + val. **CNN:** học trên train, chọn cấu hình trên val",
                          "**Test:** không dùng để chọn bất kỳ cấu hình nào; chỉ chấm cấu hình đã chọn"],
              "links": [("Kohavi (1995), cross-validation", "https://ijcai.org/proceedings/1995/147")],
              "why": [("Vì sao chọn theo CV mà không theo điểm test?", "L3 chấm thêm cả 2280 cấu hình trên test chỉ để kiểm chứng: trong từng họ đặc trưng đơn, chọn theo test "
                       f"lạc quan hơn chọn theo CV (màu {l3['màu'][OPT]}, cạnh {l3['cạnh'][OPT]}, HOG {l3['HOG'][OPT]}), còn cấu hình ghép chọn theo CV đạt {l3['ghép']['Test của nó']} trên test.", "L3"),
                      ("Vì sao 70/15/15 và 5 fold?", f"Tỉ lệ và seed đặt ở src/params.py (SPLIT, SEED, N_FOLDS). Val 371 ảnh đủ để chọn cấu hình CNN; 5 fold cho độ lệch chuẩn "
                       "giữa các fold làm thước đo \"chưa đủ cơ sở phân biệt\".", None)],
              "notes": "Nhóm em chia dữ liệu đúng một lần rồi giữ cố định: " + ", ".join(f"{round(100 * x)} phần trăm {n}" for x, n in zip(P.SPLIT, ("train", "val", "test")))
                       + f", phân tầng theo lớp để tỉ lệ bốn giống như nhau ở cả ba tập, seed {P.SEED}. Hai hướng chọn cấu hình khác nhau. "
                       f"Hướng truyền thống dùng {P.N_FOLDS}-fold cross-validation trên train cộng val. CNN học trên train và chọn trên val, "
                       f"vì huấn luyện mỗi cấu hình CNN {P.N_FOLDS} lần là quá tốn trên CPU. Tập test chỉ dùng để chấm cấu hình đã chọn."})
    s.append({"key": "chung-metric", "title": "4.2 Độ đo đánh giá", "src": ["I1/metrics.json"],
              "bullets": ["**Đã học, không trình bày lại:** accuracy, precision, recall, F1, macro-F1, ma trận nhầm lẫn (hàng là lớp thật, cột là lớp dự đoán)",
                          "**Macro-F1 là chỉ số chính:** dữ liệu lệch lớp (994 so với 444 ảnh); macro-F1 cho mỗi lớp trọng số như nhau",
                          f"**Khoảng tin cậy 95% bằng bootstrap** (ngoài bài giảng; Efron, 1979): lấy mẫu lại có hoàn lại 371 ảnh test {P.BOOTSTRAP_N} lần, tính macro-F1 mỗi lần, lấy phân vị 2.5% và 97.5%",
                          "So sánh hai cấu hình: ghi 4 chữ số thập phân; chênh lệch nhỏ hơn độ lệch chuẩn giữa các fold thì kết luận \"chưa đủ cơ sở phân biệt\""],
              "links": [("Sokolova và Lapalme (2009), độ đo phân lớp", "https://doi.org/10.1016/j.ipm.2009.03.002")],
              "why": [("Macro-F1 khác accuracy ở đâu?", f"I1: bộ phân lớp luôn đoán lớp đông nhất có accuracy {f4(i1['accuracy'])} nhưng macro-F1 chỉ {f4(i1['macro_f1'])}. "
                       f"Ví dụ đọc ma trận nhầm lẫn: {{PL:metric-example}}.", "metric-example")],
              "notes": "Các độ đo này đã học nên em không nhắc lại. Nhóm em lấy macro-F1 làm chỉ số chính vì dữ liệu lệch lớp: "
                       f"bộ phân lớp chỉ đoán lớp đông nhất có accuracy {f4(i1['accuracy'])}, nhưng macro-F1 chỉ {f4(i1['macro_f1'])}. "
                       f"Thứ nhóm em thêm là khoảng tin cậy 95 phần trăm bằng bootstrap: lấy mẫu lại {n_test} ảnh test {P.BOOTSTRAP_N} lần, "
                       "để biết chênh lệch giữa hai mô hình có vượt sai số lấy mẫu không."})
    for x in s:
        x.update(who="chung")
    return s


def closing():
    """Trang 58-65: so sánh 9 mô hình, khác tài liệu tham khảo, demo, nhận xét, kết luận, tài liệu tham khảo, cảm ơn."""
    s = []
    rows = table("final/table.md", ["Nhóm", "Mô hình", "Macro-F1 test", "KTC 95% (bootstrap)", "Số ảnh sai / 371"])
    for grp in ("Truyền thống", "CNN"):                                   # in đậm cao nhất mỗi hướng
        top = max(float(r[2]) for r in rows[1:] if r[0].startswith(grp))
        rows = [rows[0]] + [[f"**{c}**" for c in r] if r[0].startswith(grp) and float(r[2]) == top else r for r in rows[1:]]
    rows = [[re.sub(r" \(biến thể: [^)]*\)", "", c) for c in r] for r in rows]   # tên run của biến thể CNN có ở trang chọn cấu hình
    rows[0] = ["Nhóm", "Mô hình", "Macro-F1", "KTC 95% (bootstrap)", "Sai / 371"]  # tiêu đề ngắn để bảng không bị thu nhỏ
    perfect = [m for m in ("trad_fusion", "b_mobilenetv3") if fin(m)["n_errors"] == 0]
    assert len(perfect) == 2, "lời trên slide viết cho trường hợp hai mô hình đúng hết test"
    spoken = {"trad_color": "đặc trưng màu", "trad_edge": "vector cạnh", "trad_hog": "HOG", "trad_fusion": "cấu hình ghép", "a_lenet": "LeNet",
              "a_dropout": "LeNet-Dropout", "a_vgg16": "VGG16", "b_mobilenetv3": "MobileNetV3", "b_resnet50": "ResNet50"}
    lead = [spoken[m] for m in spoken if m not in perfect and fin(m)["macro_f1_ci95"][1] >= 1 - 1e-12]
    low = [spoken[m] for m in spoken if fin(m)["macro_f1_ci95"][1] < 1 - 1e-12]
    n_test = sum(map(sum, fin("trad_fusion")["confusion_matrix"]))
    bg = [v["macro_f1"] for k, v in j("S2/metrics.json").items() if k.endswith("|Chỉ vùng nền")]
    swap = j("so_sanh_nhanh/G/b_mobilenetv3/metrics.json")["stress"]["swapbg"]["macro_f1"]
    s.append({"key": "chung-compare", "title": "4.7 So sánh 9 mô hình trên test (371 ảnh)", "stack": True, "tab_h": "0.56\\textheight", "bsize": "\\footnotesize",
              "src": ["final/table.md"], "table": rows, "colspec": "p{2.7cm} p{6.2cm} l l l",
              "bullets": ["Hai cấu hình đúng **371 / 371** ảnh: Hist H-S + HOG + Logistic Regression và MobileNetV3-Small fine-tune",
                          "Khoảng tin cậy của các cấu hình dẫn đầu chồng lên nhau: không xếp hạng trong nhóm này",
                          f"0 / {n_test} ảnh sai: KTC bootstrap suy biến thành [1.0000; 1.0000]; quy tắc 3/n cho cận trên 95% của tỉ lệ lỗi thật khoảng {100 * 3 / n_test:.1f}%"],
              "why": [("Vì sao macro-F1 là chỉ số chính?", "Dữ liệu lệch lớp 2.2 lần; macro-F1 cho mỗi lớp trọng số như nhau (I1).", None),
                      ("Hai mô hình đạt 1.0000 có phải hoàn hảo không?", f"Không: chỉ đúng trên bộ dữ liệu này. Chỉ nhìn nền vẫn đạt {f4(min(bg))} đến {f4(max(bg))} (S2, truyền thống); "
                       f"MobileNetV3 trên ảnh nền hoán đổi còn {f4(swap)} (trang Grad-CAM và thay nền). Với 0/{n_test} ảnh sai, cận trên 95% của tỉ lệ lỗi thật vẫn khoảng "
                       f"{100 * 3 / n_test:.1f}% (quy tắc 3/n).", None)],
              "notes": f"Bảng tổng hợp chín mô hình trên cùng {n_test} ảnh test. "
                       "Có hai cấu hình độc lập, một truyền thống và một CNN, cùng đúng toàn bộ: histogram H-S ghép HOG với Logistic Regression, và MobileNetV3-Small fine-tune. "
                       f"Khoảng tin cậy của {', '.join(lead)} đều chạm tới một, chồng lên hai cấu hình này, nên nhóm em không xếp hạng trong nhóm dẫn đầu. "
                       f"Khoảng tin cậy của {', '.join(low)} thì nằm hẳn dưới một. "
                       "Con số tuyệt đối này chỉ đúng trên bộ dữ liệu này, vì như hai bạn đã trình bày, mô hình dựa một phần vào nền."})
    e3 = j("E3_bai_bao/metrics.json")
    infl = [100 * (v["paper_protocol"]["accuracy"] - v["group_protocol"]["accuracy"]) for v in e3.values()]
    vit = e3["vit_b16|svm_rbf"]["paper_protocol"]["accuracy"]
    paper_vit = next(d for d in dicts("E3_bai_bao/table_protocols.md") if d["Bộ rút đặc trưng"].startswith("ViT") and d["Bộ phân lớp"].startswith("SVM (RBF"))["Bài báo công bố: accuracy (%)"]
    n_cfg = j("L1/summary.json")["n_configs"]
    swap = j("so_sanh_nhanh/G/b_mobilenetv3/metrics.json")["stress"]["swapbg"]["macro_f1"]
    s.append({"key": "chung-vs-paper", "title": "4.8 Thực nghiệm khác với tài liệu tham khảo", "stack": True, "tab_h": "0.60\\textheight", "bsize": "\\footnotesize",
              "src": ["E3_bai_bao/metrics.json", "E3_bai_bao/table_protocols.md", "L1/summary.json", "so_sanh_nhanh/G/b_mobilenetv3/metrics.json"],
              "colspec": "p{2.4cm} p{4.2cm} p{4.6cm} p{4.4cm}",
              "table": [["Nội dung", "Bài báo (Ergün, 2025)", "Nhóm", "Kết quả đo"],
                        ["Cách chia dữ liệu", "5-fold trên bản Augmented; ảnh gốc và bản tăng cường của nó có thể ở hai phía", "chia trên ảnh gốc trước, chỉ tăng cường phần huấn luyện; chạy lại cả hai cách",
                         f"cách của bài báo thổi phồng accuracy {min(infl):+.2f} đến {max(infl):+.2f} điểm % ở {sum(x > 0 for x in infl)}/{len(infl)} tổ hợp"],
                        ["Phương pháp", "ViT, ResNet, SqueezeNet + SVM, GBM, MLP", "thêm đặc trưng thủ công (màu, cạnh, HOG), KNN, bộ phân lớp tuyến tính, CNN tự huấn luyện, fine-tune",
                         f"tái hiện ViT + SVM: {100 * vit:.2f}% (bài báo: {paper_vit}%)"],
                        ["Mô hình nhìn quả hay nền, độ bền", "không có", "tách nền (S2), bộ kiểm tra khó 6 phép biến đổi",
                         f"MobileNetV3: nền hoán đổi còn {f4(swap)}"],
                        ["Cách chọn cấu hình", "không nêu siêu tham số và cách chọn", f"lưới đầy đủ {n_cfg} cấu hình truyền thống, lưới riêng từng CNN; chọn trên CV hoặc val",
                         f"cấu hình đã chốt hạng 1 / {n_cfg}"]],
              "bullets": ["Mỗi thành viên: một thực nghiệm tự thiết kế trong phần của mình (rò rỉ khi tăng cường và tách nền; lưới đầy đủ và cách ghép đặc trưng; tái hiện bài báo và Grad-CAM)"],
              "links": [("Ergün (2025), Scientific Reports 15, 10366", "https://doi.org/10.1038/s41598-025-95466-0")],
              "why": [(f"Phần của {QD} khác tài liệu ở đâu?", "D1 và nhánh T: đo rò rỉ khi tăng cường trước khi chia tập; bài báo dùng bản Augmented chia ngẫu nhiên; kiểm tra thiên lệch nền bằng tách nền (S2, L5).", "D1"),
                      (f"Phần của {TD} khác tài liệu ở đâu?", f"Lưới {n_cfg} cấu hình (L1), cách ghép chuẩn hóa từng phần do nhóm đề xuất, và đo mức lạc quan khi chọn theo test (L3).", None),
                      (f"Phần của {K} khác tài liệu ở đâu?", f"Tái hiện đúng giao thức bài báo (nhánh B): ViT + SVM {100 * vit:.2f}% (công bố {paper_vit}%); giữ nhóm theo ảnh gốc "
                       f"còn {100 * e3['vit_b16|svm_rbf']['group_protocol']['accuracy']:.2f}%. Thêm Grad-CAM và phép thay nền trên CNN.", "B")],
              "notes": "Bài báo trên cùng bộ dữ liệu chia fold trên bản đã tăng cường, "
                       "nên ảnh gốc và bản tăng cường của nó có thể nằm ở hai phía. "
                       f"Nhóm em chạy lại cả hai cách chia và đo được cách của bài báo thổi phồng accuracy ở {sum(x > 0 for x in infl)} trên {len(infl)} tổ hợp. "
                       f"Phương pháp chính của bài báo là ViT cộng SVM; nhóm em tái hiện được {100 * vit:.2f} phần trăm, gần con số công bố {paper_vit} phần trăm. "
                       "Ngoài ra nhóm em có các thí nghiệm bài báo không làm: đo rò rỉ dữ liệu, kiểm tra mô hình nhìn quả hay nhìn nền, và lưới chọn cấu hình đầy đủ."})
    ms = j("N6/metrics.json")["b_mobilenetv3"]["predict_ms_single_image"]
    demo = {e["key"]: e for e in json.loads((ROOT / "models" / "models.json").read_text(encoding="utf-8"))}
    demo_cnn = fin("a_lenet")                                            # LeNet của demo là biến thể chốt sau lưới (export_demo dùng final_run)
    assert demo["a_lenet"]["run"] == demo_cnn["run"], f"LeNet của demo ({demo['a_lenet']['run']}) khác biến thể chốt ({demo_cnn['run']}): chạy export_demo"
    lenet_cfg = j(f"cnn/{demo_cnn['run']}/metrics.json")
    s.append({"key": "chung-demo", "title": "4.9 Chương trình demo", "sec": 80, "image": F / "demo_screenshot.png", "ratio": 0.38, "img_h": "0.66\\textheight",
              "src": ["final/a_lenet/metrics.json", "N6/metrics.json"],
              "bullets": ["Viết bằng Gradio; mô hình mặc định: MobileNetV3-Small (đúng 371 / 371 ảnh test)",
                          "Dự đoán một ảnh: giống, xác suất 4 lớp, thời gian; so sánh 4 mô hình trên cùng ảnh",
                          "Grad-CAM: vùng ảnh mô hình dựa vào", "Thử độ bền: đổi sáng, nhiễu, xoay, che, thay nền",
                          "Tính lại các độ đo và ma trận nhầm lẫn trên val, test"],
              "links": [("Gradio", "https://www.gradio.app")],
              "notes": "Nhóm em xin chạy chương trình demo, viết bằng Gradio; mô hình mặc định là MobileNetV3-Small. "
                       "[Tab 1. Dự đoán: bấm ảnh ví dụ Sabri Kola, bấm Dự đoán.] Đây là một ảnh trong tập test. Chương trình trả về giống Sabri Kola, "
                       f"kèm xác suất của bốn lớp và thời gian dự đoán; trên CPU, mỗi ảnh mất khoảng {ms:.1f} mili giây. "
                       "[Tab 2. So sánh mô hình: bấm ảnh ví dụ Champa Kola, bấm Chạy tất cả mô hình.] Cùng một ảnh chạy qua bốn mô hình: hai CNN, "
                       "mô hình học thêm ảnh thay nền và mô hình truyền thống; cả bốn cùng trả về Champa Kola. "
                       "[Tab 3. Giải thích (Grad-CAM): bấm ảnh ví dụ Bangla Kola, bấm Tạo bản đồ nhiệt.] Grad-CAM cho biết mô hình dựa vào vùng nào của ảnh; "
                       "vùng màu đỏ là vùng ảnh hưởng mạnh nhất tới kết quả. "
                       "[Tab 6. Đánh giá theo metric: chọn LeNet, bấm Tính metric.] Tab này tính lại các độ đo trên toàn bộ tập test ngay trên máy. "
                       f"LeNet trong demo là biến thể đã chốt, ảnh {lenet_cfg['input_size']} có tăng cường: accuracy {f4(demo_cnn['accuracy'])}, macro-F1 {f4(demo_cnn['macro_f1'])}, "
                       f"sai {demo_cnn['n_errors']} trên {sum(map(sum, demo_cnn['confusion_matrix']))} ảnh, khớp bảng kết quả trên test. "
                       "Bên dưới là precision, recall, F1 từng lớp, ma trận nhầm lẫn và các ảnh bị đoán sai. "
                       "[Nếu còn thời gian: tab 4. Thử độ bền, chọn mẫu Nhiễu σ=10.] Khi ảnh bị thêm nhiễu, dự đoán vẫn không đổi."})
    bg = [v["macro_f1"] for k, v in j("S2/metrics.json").items() if k.endswith("|Chỉ vùng nền")]
    wait = [c for c in ("L7", "L8d") if not have(PENDING[c][1])]          # L7, L8d chạy thêm seed cho lưới CNN: câu tự đổi khi có kết quả
    seeds = (f" ({', '.join(wait)} đang bổ sung)" if SHOW_PENDING else "") if wait else f"; L7, L8d chạy thêm {len(P.CNN_SEEDS)} seed cho các ô gần ô cao nhất"
    # tham số chưa có lưới (Q4, Q11, T4, K10 của kịch bản); mục có thí nghiệm bổ sung tự mất khi thí nghiệm đó có kết quả
    no_grid = ["kích thước lô của CNN", "k của màu chủ đạo"] + [t for c, t in (("L7", "lr của LeNet"), ("L4c", "tham số HOG"), ("L8a", "tăng cường cho VGG16"))
                                                              if not have(PENDING[c][1])]
    s.append({"key": "chung-review", "section": "Nhận xét và kết luận", "title": "Nhận xét: ưu điểm và hạn chế", "src": ["S2/metrics.json"],
              "bullets": ["**Ưu điểm**",
                          ("Hai mô hình đúng 371 / 371 ảnh test; MobileNetV3-Small nhẹ, chạy được trên CPU", 1),
                          (f"Các lựa chọn chính có thực nghiệm so sánh: lưới {n_cfg} cấu hình truyền thống (cấu hình chốt hạng 1), lưới của từng CNN", 1),
                          ("Đo được thiên lệch theo nền và rò rỉ dữ liệu, điều chỉ nhìn accuracy sẽ không thấy", 1),
                          "**Hạn chế**",
                          (f"Dữ liệu thiên lệch theo nền: chỉ nhìn vùng nền vẫn đạt {f4(min(bg))} đến {f4(max(bg))} (S2)", 1),
                          ("Mỗi quả chụp nhiều mặt, chia ngẫu nhiên không tách theo quả: kết quả lạc quan hơn chia theo khối ảnh liên tiếp ({PL:X1})", 1),
                          (f"Test đã bị L3 chấm {n_cfg} cấu hình (chỉ để kiểm chứng); lưới CNN L2 mỗi ô một seed{seeds}", 1),
                          ("Chưa có lưới: " + ", ".join(no_grid), 1)],
              "notes": "Về ưu điểm: hai mô hình độc lập, một truyền thống và một CNN, cùng đúng toàn bộ tập test; "
                       f"cấu hình chốt đứng đầu lưới {n_cfg} cấu hình; và nhóm em đo được hai vấn đề mà chỉ nhìn accuracy sẽ không thấy, "
                       "là thiên lệch theo nền và rò rỉ dữ liệu. "
                       f"Về hạn chế, lớn nhất là thiên lệch theo nền: chỉ nhìn vùng nền vẫn đạt từ {f4(min(bg))} đến {f4(max(bg))}, nên kết quả tuyệt đối chỉ đúng trong bộ dữ liệu này. "
                       "Thứ hai, mỗi quả được chụp nhiều mặt mà nhóm em chia ngẫu nhiên, nên ảnh cùng một quả có thể ở cả train và test. "
                       "Thứ ba, lưới CNN mới chạy một seed mỗi ô, và vài tham số như kích thước lô chưa có lưới."})
    s.append({"key": "chung-conclusion", "title": "Kết luận",
              "bullets": ["Đã xây dựng chương trình nhận diện 4 giống chuối; cấu hình tốt nhất của cả hai hướng đều đúng toàn bộ 371 ảnh test",
                          "Phương pháp tốt khi tính chất của nó khớp với dữ liệu: histogram không biết vị trí, HOG không biết màu, ghép hai thứ thì tốt nhất; CNN học từ đầu cần nhiều dữ liệu",
                          "Cách đánh giá quan trọng không kém mô hình: độ chính xác cao chưa chắc mô hình đã học đúng thứ cần học (ở đây mô hình dựa một phần vào nền)",
                          "**Hướng phát triển:** ảnh ở bối cảnh khác, chia dữ liệu theo quả, thêm lớp \"không thuộc 4 giống\""],
              "notes": "Nhóm em đã xây dựng được chương trình nhận diện bốn giống chuối, cấu hình tốt nhất của cả hai hướng đều đúng toàn bộ tập test. "
                       "Bài học thứ nhất: phương pháp tốt khi tính chất của nó khớp với dữ liệu; histogram không biết vị trí, HOG không biết màu, ghép hai thứ thì tốt nhất. "
                       "Bài học thứ hai: cách đánh giá quan trọng không kém mô hình. Nhóm em đã cố gắng nhưng vẫn còn phần chưa đạt; "
                       "hướng tiếp theo là ảnh ở bối cảnh khác và chia dữ liệu theo quả."})
    s.append({"key": "chung-refs", "title": "Tài liệu tham khảo", "size": 14, "bsize": "\\footnotesize",
              # số [k] theo danh mục 7.1 của báo cáo (review G8-G12 lỗi 2.7); dòng không mở đầu bằng [k] để beamer không đọc thành nhãn mục
              "bullets": ["Số trong ngoặc vuông là số thứ tự trong mục 7.1 của báo cáo",
                          "Dữ liệu: [1] Ferdaus và cộng sự (2024), BananaImageBD Version 2, Mendeley Data, DOI 10.17632/ptfscwtnyz.2 (CC BY 4.0); [17] bài báo mô tả, Data in Brief 58, 111239 (2025)",
                          "Bài giảng: [2] môn CS231, Nhập môn Thị giác máy tính, Trường ĐH Công nghệ Thông tin",
                          "Đối chiếu: [18] Ergün (2025), banana variety identification bằng ViT + SVM, Scientific Reports 15, 10366",
                          "Đặc trưng, bộ phân lớp: [3] Swain, Ballard (1991); [5] Pass, Zabih, Miller (1996), CCV; [6] Dalal, Triggs (2005), HOG; [7] Otsu (1979); [24] Cortes, Vapnik (1995), SVM",
                          "CNN: [9] LeCun và cộng sự (1998); [10] Simonyan, Zisserman (2015); [11] He và cộng sự (2016); [12] Howard và cộng sự (2019)",
                          "Ngoài bài giảng: [13] Srivastava và cộng sự (2014), Dropout; [37] Selvaraju và cộng sự (2017), Grad-CAM; [53] Yosinski và cộng sự (2014)",
                          "Đánh giá: [32] Efron (1979), bootstrap; [49] Kohavi (1995); [50] Sokolova, Lapalme (2009)",
                          "Thư viện: [16] scikit-learn; [29] scikit-image; [33] OpenCV; [27] TensorFlow; [28] Keras; [36] Gradio",
                          "**Khai báo dùng AI:** Claude Code (Anthropic), Codex CLI (OpenAI). AI đề xuất kế hoạch, thiết kế thí nghiệm bổ sung L4-L9, dàn ý slide; "
                          "hỗ trợ viết và tổ chức lại code, chạy thí nghiệm, soạn nháp, rà soát chéo. Nhóm xem xét mọi đề xuất trước khi dùng; "
                          "số liệu do code của nhóm chạy trên máy của các thành viên sinh ra (cấu hình máy: results/environment*.txt). Chi tiết: mục 7.3 báo cáo"],
              "notes": "Đây là tài liệu tham khảo, kèm khai báo dùng công cụ AI; chi tiết ở mục 7 báo cáo."})
    s.append({"key": "chung-thanks", "title": "Cảm ơn thầy và các bạn đã lắng nghe",
              "bullets": ["Nhóm xin nhận câu hỏi và góp ý", f"Mã nguồn, báo cáo, slide và demo: {REPO}"],
              "notes": "Nhóm em xin hết. Cảm ơn thầy và các bạn đã lắng nghe; nhóm em xin nhận câu hỏi."})
    for x in s:
        x.update(who="chung")
    return s

"""Slide phần chung (người nói theo từng slide: SPEAKER; không tính vào khối lượng của ai): mở đầu, bài toán, tổng quan phương pháp, điểm khác biệt,
dataset (D1, D2), độ đo, so sánh 6 mô hình, bộ kiểm tra khó (nhánh G), khác tài liệu tham khảo, demo, nhận xét, kết luận,
tài liệu tham khảo. Mỗi hàm trả danh sách slide của một khối liền nhau; build.PARTS ghép theo thứ tự.
Số đọc từ results/ (trường src); số gõ tay chỉ là số nguyên có trong file nguồn hoặc hiệu của hai số 4 chữ số in cùng dòng."""
from __future__ import annotations

import json
import re

from ... import params as P
from ...config import ROOT
from ...core.stress import STRESS, STRESS_LABEL
from .helpers import (COURSE, F, MEMBERS, PRESENTERS, PROBLEM_TEX, REPO, SCOPE_TEX, TEACHER, TITLE, crop, dicts,
                      f4, fin, j, ref, split_rows, table)

QD, TD, K = (PRESENTERS[k] for k in ("quocduy", "thaiduy", "khoa"))
CNN_TRAD = ("trad_color", "trad_edge", "trad_hog", "trad_fusion", "a_lenet", "a_vgg16")
SHORT_NAME = {"trad_color": "Màu (CCV)", "trad_edge": "Cạnh Roberts", "trad_hog": "HOG", "trad_fusion": "Ghép H-S + HOG",
              "a_lenet": "a_lenet", "a_vgg16": "a_vgg16"}
# người nói từng slide chung; who của slide chung vẫn là "chung"
SPEAKER = {**dict.fromkeys(("chung-cover", "chung-toc", "chung-reason", "chung-problem", "chung-scope", "chung-illustration", "chung-methods", "chung-diff",
                            "chung-review", "chung-conclusion", "chung-refs", "chung-thanks"), "quocduy"),
           **dict.fromkeys(("chung-data", "chung-split", "chung-metric"), "thaiduy"),
           **dict.fromkeys(("chung-compare", "chung-robust", "chung-vs-paper", "chung-demo"), "khoa")}
SPOKEN = {"trad_color": "đặc trưng màu", "trad_edge": "vector cạnh", "trad_hog": "HOG", "trad_fusion": "cấu hình ghép",
          "a_lenet": "LeNet", "a_vgg16": "VGG16"}


def n_cnn_runs() -> int:
    """Số lần huấn luyện CNN đã ghi kết quả (results/cnn/<run>/metrics.json): lưới cơ sở, L11-L14 (3 seed), N2."""
    return len(list((ROOT / "results" / "cnn").glob("*/metrics.json")))


def intro():
    """Bìa, nội dung, lý do, phát biểu, phạm vi, minh họa, tổng quan phương pháp."""
    names = ", ".join(n for n, _ in MEMBERS)
    n_cfg = j("L1/summary.json")["n_configs"]
    v2 = {d["Lớp"]: int(d["Version 2"]) for d in dicts("D2/table_versions.md")}
    s = []
    s.append({"key": "chung-cover", "layout": "title", "title": TITLE,
              "bullets": [f"Đồ án môn {COURSE}", f"Giảng viên hướng dẫn: {TEACHER}"] + [f"{n} ({m})" for n, m in MEMBERS] + [f"Mã nguồn: {REPO}"],
              "notes": f"Kính chào thầy và các bạn. Nhóm em gồm ba thành viên: {names}. Hôm nay nhóm em trình bày đồ án nhận diện giống chuối từ ảnh."})
    s.append({"key": "chung-toc", "title": "Nội dung báo cáo", "toc": True,
              "bullets": ["Lý do, cơ sở thực hiện đề tài", "Phát biểu và minh họa bài toán", "Phương pháp giải quyết", "Thực nghiệm", "Nhận xét và kết luận"],
              "notes": "Bài trình bày gồm năm phần: lý do chọn đề tài, bài toán, các phương pháp, thực nghiệm, rồi nhận xét và kết luận."})
    s.append({"key": "chung-reason", "section": "Lý do, cơ sở thực hiện đề tài", "title": "Lý do chọn đề tài", "src": ["D2/table_versions.md"],
              "image": F / "data_samples.png", "ratio": 0.56, "bsize": "\\small",
              "bullets": ["**Nhu cầu thực tế:** chuối có nhiều giống, giá bán và cách dùng khác nhau; ở chợ, việc nhận ra giống vẫn làm bằng mắt",
                          "**Cơ sở thực hiện:** bộ dữ liệu công khai BananaImageBD (CC BY 4.0), 4 giống chuối phổ biến ở Bangladesh, chụp tại chợ và cửa hàng; có bài báo trên cùng dữ liệu để đối chiếu",
                          "**Hợp với kiến thức môn học:**",
                          ("4 giống khác nhau cả màu lẫn hình dạng: so sánh được đặc trưng màu, cạnh, HOG và CNN", 1),
                          (f"Dữ liệu nhỏ ({v2['Tổng']} ảnh), lệch lớp: thấy rõ quá khớp và lợi ích của transfer learning", 1),
                          ("Ảnh một quả trên nền trơn: dùng được phân đoạn để kiểm tra mô hình nhìn quả hay nhìn nền", 1)],
              "notes": "Nhóm em chọn đề tài vì hai lý do. Thứ nhất là nhu cầu thực tế: các giống chuối khác nhau về giá và cách dùng, nhưng người mua thường chỉ nhận ra bằng kinh nghiệm. "
                       "Thứ hai là có cơ sở để làm: bộ dữ liệu BananaImageBD công khai, kèm bài báo để đối chiếu. "
                       "Bài toán cũng vừa với môn học: bốn giống khác nhau cả về màu lẫn hình dạng, nên so được đặc trưng màu, đặc trưng hình dạng và CNN trên cùng một bài."})
    s.append({"key": "chung-problem", "section": "Phát biểu và minh họa bài toán", "title": "Phát biểu bài toán", "tex": PROBLEM_TEX,
              "bullets": ["**Đầu vào (Input):** tập dữ liệu D gồm N mẫu đã gán nhãn (x_i, y_i); tập nhãn L gồm 4 giống (Bangla Kola, Champa Kola, Sabri Kola, Sagor Kola); x_i là ảnh màu chụp một quả chuối, y_i thuộc L là giống của quả chuối",
                          "**Đầu ra (Output):** mô hình phân lớp f; với ảnh mới x, f(x) = p = (p1, p2, p3, p4), p_k ≥ 0, tổng bằng 1, nhãn dự đoán ŷ = argmax p_k thuộc L",
                          "**Khi sử dụng:** Input là một ảnh màu chụp một quả chuối; Output là nhãn ŷ (tên giống) và xác suất p của 4 lớp"],
              "notes": "Đây là bài toán phân loại ảnh tĩnh. Đầu vào khi học là tập D gồm N cặp ảnh và nhãn: mỗi ảnh là ảnh màu chụp đúng một quả chuối, "
                       "nhãn là một trong bốn giống của tập L. Đầu ra là mô hình f. f không chỉ trả về tên giống mà trả về bốn xác suất không âm, cộng lại bằng một; "
                       "nhãn dự đoán là lớp có xác suất lớn nhất. Khi dùng, người dùng đưa vào một ảnh, nhận lại tên giống và độ tin cậy của từng giống."})
    s.append({"key": "chung-scope", "title": "Phạm vi và giả định", "tex": SCOPE_TEX,
              "bullets": ["**Phạm vi:** bốn giống chuối của BananaImageBD; phân loại ảnh tĩnh, một quả chuối mỗi ảnh; không xác định vị trí quả, không phân loại độ chín",
                          "**Giả định đầu vào:** ảnh chụp đúng một quả chuối thuộc một trong bốn giống, trên nền trơn như trong bộ dữ liệu",
                          "Đầu ra chỉ gồm 4 lớp, không có lớp \"khác\": ảnh ngoài phạm vi vẫn bị gán vào một trong bốn giống"],
              "notes": "Phạm vi theo đúng bộ dữ liệu: bốn giống, ảnh tĩnh, mỗi ảnh một quả trên nền trơn; không định vị quả, không phân loại độ chín. "
                       "Đầu ra chỉ có bốn lớp, không có lớp khác, nên ảnh không phải chuối vẫn bị gán vào một trong bốn giống; đó là đúng theo phát biểu."})
    s.append({"key": "chung-illustration", "title": "Minh họa bài toán", "image": crop("problem_io", (0, 20, 1288, 512)),   # 2 ví dụ đầu: hình to hơn
              "notes": "Hình minh họa phát biểu vừa nêu: ảnh đi vào mô hình, đi ra bốn xác suất, cột cao nhất là nhãn dự đoán. Số trong hình là đầu ra thật của mô hình a_lenet."})
    s.append({"key": "chung-methods", "section": "Phương pháp giải quyết", "title": "Tổng quan phương pháp", "src": ["L1/summary.json"],
              "image": crop("method_overview", (20, 8, 1214, 518)), "stack": True, "img_h": "0.62\\textheight",
              "bullets": [f"**{TD}:** đặc trưng màu, toán tử cạnh, KNN, phân đoạn (tách nền)",
                          f"**{QD}:** HOG, Logistic Regression, ghép đặc trưng, đánh giá và chọn mô hình",
                          f"**{K}:** LeNet học từ đầu, transfer learning VGG16 (đóng băng), Grad-CAM"],
              "notes": "Nhóm em giải bài toán theo hai hướng. Hướng truyền thống: rút feature vector do mình thiết kế, như màu, cạnh hay HOG, rồi đưa vào KNN hoặc Logistic Regression. "
                       "Hướng học sâu: CNN học từ đầu, hoặc dùng lại mạng đã học trên ImageNet. "
                       "Mỗi phương pháp có một trang ý tưởng ngắn và một trang cấu hình nhóm em dùng. "
                       f"Các lựa chọn đều có thực nghiệm: lưới {n_cfg} cấu hình truyền thống và {n_cnn_runs()} lần huấn luyện CNN.",
              "handoff": f"Bạn {TD} trình bày phần đầu: đặc trưng màu, toán tử cạnh, KNN và phân đoạn."})
    for x in s:
        x.update(who="chung", speaker=SPEAKER[x["key"]])
    return s


def differences():
    """Điểm khác biệt giữa các phương pháp (phiếu chấm mục 3). Không phải slide "vì sao A không B"."""
    dims = {d["Đặc trưng"]: int(d["Số chiều"]) for d in dicts("L1/table_single.md")}
    col = [int(d["Số chiều"]) for d in dicts("L1/table_single.md") if d["Họ"] == "màu"]
    return [{"key": "chung-diff", "title": "Điểm khác biệt giữa các phương pháp", "src": ["L1/table_single.md"],
             "colspec": "p{4.3cm} p{2.6cm} p{3.3cm} l p{3.4cm}",
             "lead": "Ba câu hỏi: đặc trưng do ai tạo ra; có giữ vị trí trong ảnh không; phải học bao nhiêu từ ảnh chuối.",
             "table": [["Phương pháp", "Đặc trưng do ai tạo", "Vị trí trong ảnh", "Số chiều", "Phải học từ ảnh chuối"],
                       ["Đặc trưng màu (histogram, moment, màu chủ đạo, CCV)", "người thiết kế (feature vector)", "bỏ hẳn (toàn cục)", f"{min(col)} đến {max(max(col), 2 * 8 ** 3)}", "chỉ bộ phân lớp"],
                       ["Vector cạnh", "người thiết kế", "giữ một phần (theo hàng, theo cột)", str(dims["Cạnh Roberts"]), "chỉ bộ phân lớp"],
                       ["HOG", "người thiết kế", "giữ theo từng ô (cell)", str(dims["HOG"]), "chỉ bộ phân lớp"],
                       ["LeNet (học từ đầu)", "mạng tự học (embedding)", "giữ (cửa sổ tích chập)", "84", "mọi trọng số: cần nhiều ảnh nhất"],
                       ["VGG16 đóng băng", "học sẵn trên ImageNet (embedding)", "giữ (7 × 7 × 512)", "25088", "chỉ phần đầu mới"]],
             "notes": "Em tóm tắt chỗ khác nhau giữa các phương pháp theo ba câu hỏi. "
                      "Một, đặc trưng do người thiết kế hay do mạng tự học. Hai, đặc trưng bỏ vị trí như histogram màu, hay giữ vị trí như HOG và CNN. "
                      "Ba, phải học bao nhiêu từ ảnh chuối: hướng truyền thống và VGG16 đóng băng chỉ học phần cuối, còn LeNet học mọi trọng số nên cần nhiều dữ liệu nhất.",
             "handoff": f"Mời bạn {TD} trình bày dataset, độ đo và phần thực nghiệm đầu.",
             "who": "chung", "speaker": SPEAKER["chung-diff"]}]


def _mean(cell: str) -> str:
    """"0.9992 ± 0.0009" → "0.9992"."""
    return cell.split("±")[0].strip()


def data_metrics():
    """Dataset (nguồn, phiên bản D2, rò rỉ D1, chia tập), độ đo."""
    s = []
    v = dicts("D2/table_versions.md")
    n1 = next(d for d in v if d["Lớp"].startswith("Tổng"))["Chỉ có ở Version 1"]
    v2 = {d["Lớp"]: int(d["Version 2"]) for d in v if not d["Lớp"].startswith("Tổng")}
    d2 = dicts("D2/table.md")
    d2_diff = sorted((d["Chênh CV"].replace("-0.0000", "0.0000") for d in d2), key=float)
    d2_std = sorted(float(d["CV, Version 2"].split("±")[1]) for d in d2)
    assert all(abs(float(d["Chênh CV"])) < float(d["CV, Version 2"].split("±")[1]) for d in d2), "lời D2 viết cho: chênh CV nhỏ hơn ĐLC ở mọi cấu hình"
    d1 = next(d for d in dicts("D1/table.md") if d["Mô hình"].startswith("hsv_hist + knn"))
    d1a, d1b = _mean(d1["(a) tăng cường rồi chia"]), _mean(d1["(b) chia rồi tăng cường train"])
    i1 = j("I1/metrics.json")["Luôn đoán lớp đông nhất (Champa Kola)"]
    l3 = {r["Nhóm"]: r for r in dicts("L3/table.md")}
    OPT = "Mức lạc quan (test chọn theo test - test chọn theo CV)"
    n_test = sum(map(sum, fin("trad_fusion")["confusion_matrix"]))
    s.append({"key": "chung-data", "section": "Thực nghiệm", "title": "4.1 Dataset: nguồn ảnh, phiên bản, rò rỉ", "ratio": 0.50,
              "src": ["D2/table_versions.md", "D2/table.md", "D1/table.md"], "bsize": "\\footnotesize",
              "table": table("D2/table_versions.md", ["Lớp", "Version 1", "Version 2", "Chỉ có ở Version 1"], rename={"Chỉ có ở Version 1": "Chỉ ở Version 1"}),
              "bullets": ["**BananaImageBD, Version 2** (Mendeley Data, CC BY 4.0): bộ dữ liệu **có sẵn** của Ferdaus và cộng sự, nhóm không tự thu thập",
                          f"**{sum(v2.values())} ảnh** gốc, 4 giống; mỗi quả đặt trên giấy trắng, chụp bằng điện thoại; ảnh đưa về 256 × 256",
                          f"Lệch lớp: Champa Kola {v2['Champa Kola']} ảnh, gấp {v2['Champa Kola'] / v2['Bangla Kola']:.1f} lần Bangla Kola ({v2['Bangla Kola']} ảnh)",
                          f"**D2:** thêm {n1} ảnh chỉ có ở Version 1 vào phần huấn luyện: CV đổi từ {d2_diff[0]} đến {d2_diff[-1]}, nhỏ hơn độ lệch chuẩn giữa các fold; dùng Version 2 ({{PL:D2}})",
                          f"**D1:** không dùng bản Augmented có sẵn: tăng cường rồi mới chia, Hist HSV + KNN đạt accuracy {d1a}; chia rồi mới tăng cường chỉ {d1b} ({{PL:D1}})"],
              "links": [("Ferdaus và cộng sự (2024), BananaImageBD V2, Mendeley Data", "https://doi.org/10.17632/ptfscwtnyz.2"),
                        ("Ferdaus và cộng sự (2025), Data in Brief 58", "https://doi.org/10.1016/j.dib.2024.111239")],
              "why": [("Vì sao dùng Version 2 mà không Version 1?", f"D2: thêm {n1} ảnh chỉ có ở Version 1 (đều là Champa Kola) vào phần huấn luyện của 4 cấu hình truyền thống đã chốt, "
                       f"macro-F1 5-fold CV đổi từ {d2_diff[0]} đến {d2_diff[-1]}, trong khi độ lệch chuẩn giữa các fold từ {d2_std[0]:.4f} đến {d2_std[-1]:.4f}; Version 2 là bản tác giả cập nhật sau.", "D2"),
                      ("Vì sao không dùng bản Augmented có sẵn?", f"D1: tăng cường rồi mới chia thì bản sao của ảnh test nằm trong train; Hist HSV + KNN đạt accuracy {d1a} "
                       f"thay vì {d1b} khi chia trước (thổi phồng {float(d1a) - float(d1b):.4f}, hiệu của hai số đã làm tròn).", "D1")],
              "notes": "Nhóm em dùng bộ dữ liệu có sẵn BananaImageBD, phiên bản 2 trên Mendeley Data, không tự thu thập ảnh. "
                       f"Tổng cộng {sum(v2.values())} ảnh gốc của bốn giống, lệch lớp: Champa Kola nhiều nhất, gấp {v2['Champa Kola'] / v2['Bangla Kola']:.1f} lần Bangla Kola; "
                       "vì vậy nhóm em dùng macro-F1. Hai thí nghiệm về dữ liệu: D2 thêm các ảnh chỉ có ở phiên bản 1 vào phần huấn luyện, không thấy cải thiện, nên dùng phiên bản 2. "
                       "D1 cho thấy nếu tăng cường ảnh rồi mới chia, bản sao của ảnh test nằm trong train và độ chính xác bị thổi phồng, nên nhóm em không dùng bản Augmented có sẵn."})
    s.append({"key": "chung-split", "title": "4.1 Dataset: chia train / val / test", "table": split_rows(), "stack": True, "src": ["L3/table.md"],
              "bullets": [f"Chia một lần, cố định (seed {P.SEED}), **phân tầng theo lớp**, tỉ lệ {' / '.join(str(round(100 * x)) for x in P.SPLIT)}",
                          f"**Truyền thống:** chọn cấu hình bằng {P.N_FOLDS}-fold cross-validation trên train + val. **CNN:** học trên train, chọn cấu hình trên val",
                          "**Test:** không dùng để chọn bất kỳ cấu hình nào; chỉ chấm cấu hình đã chọn"],
              "links": [("Kohavi (1995), cross-validation", "https://ijcai.org/proceedings/1995/147")],
              "why": [("Vì sao chọn theo CV mà không theo điểm test?", f"L3 chấm thêm cả {l3['tất cả']['Số cấu hình']} cấu hình trên test chỉ để kiểm chứng: trong từng họ đặc trưng đơn, chọn theo test "
                       f"lạc quan hơn chọn theo CV (màu {l3['màu'][OPT]}, cạnh {l3['cạnh'][OPT]}, HOG {l3['HOG'][OPT]}), còn cấu hình ghép chọn theo CV đạt {l3['ghép']['Test của nó']} trên test.", "L3"),
                      ("Vì sao 70/15/15 và 5 fold?", f"Tỉ lệ và seed đặt ở src/params.py (SPLIT, SEED, N_FOLDS). Val 371 ảnh đủ để chọn cấu hình CNN; 5 fold cho độ lệch chuẩn "
                       "giữa các fold làm thước đo \"chưa đủ cơ sở phân biệt\".", None)],
              "notes": "Nhóm em chia dữ liệu đúng một lần rồi giữ cố định: " + ", ".join(f"{round(100 * x)} phần trăm {n}" for x, n in zip(P.SPLIT, ("train", "val", "test")))
                       + ", phân tầng theo lớp. Hướng truyền thống chọn cấu hình bằng cross-validation năm fold trên train cộng val. "
                       "CNN học trên train và chọn trên val, vì huấn luyện mỗi cấu hình CNN năm lần quá tốn thời gian. Tập test chỉ dùng để chấm cấu hình đã chọn."})
    s.append({"key": "chung-metric", "title": "4.2 Độ đo đánh giá", "src": ["I1/metrics.json"],
              "bullets": ["**Đã học, không trình bày lại:** accuracy, precision, recall, F1, macro-F1, ma trận nhầm lẫn (hàng là lớp thật, cột là lớp dự đoán)",
                          f"**Macro-F1 là chỉ số chính:** dữ liệu lệch lớp ({v2['Champa Kola']} so với {v2['Bangla Kola']} ảnh); macro-F1 cho mỗi lớp trọng số như nhau",
                          f"**Khoảng tin cậy 95% bằng bootstrap** (ngoài bài giảng; Efron, 1979): lấy mẫu lại có hoàn lại {n_test} ảnh test {P.BOOTSTRAP_N} lần, tính macro-F1 mỗi lần, lấy phân vị 2.5% và 97.5%",
                          "So sánh hai cấu hình: ghi 4 chữ số thập phân; chênh lệch nhỏ hơn độ lệch chuẩn giữa các fold (hoặc giữa 3 seed) thì kết luận \"chưa đủ cơ sở phân biệt\""],
              "links": [("Sokolova và Lapalme (2009), độ đo phân lớp", "https://doi.org/10.1016/j.ipm.2009.03.002"),
                        ("Efron (1979), bootstrap", "https://doi.org/10.1214/aos/1176344552")],
              "why": [("Macro-F1 khác accuracy ở đâu?", f"I1: bộ phân lớp luôn đoán lớp đông nhất có accuracy {f4(i1['accuracy'])} nhưng macro-F1 chỉ {f4(i1['macro_f1'])}. "
                       f"Ví dụ đọc ma trận nhầm lẫn: {{PL:metric-example}}.", "metric-example")],
              "notes": "Các độ đo này đã học nên em không nhắc lại. Nhóm em lấy macro-F1 làm chỉ số chính vì dữ liệu lệch lớp: "
                       f"bộ phân lớp chỉ đoán lớp đông nhất có accuracy {f4(i1['accuracy'])}, nhưng macro-F1 chỉ {f4(i1['macro_f1'])}. "
                       "Nhóm em thêm khoảng tin cậy 95 phần trăm bằng bootstrap: lấy mẫu lại ảnh test hai nghìn lần, "
                       "để biết chênh lệch có vượt sai số lấy mẫu không; đây là phần ngoài bài giảng."})   # cùng người nói với phần thực nghiệm sau: không chuyển người
    for x in s:
        x.update(who="chung", speaker=SPEAKER[x["key"]])
    return s


def closing():
    """So sánh 6 mô hình, bộ kiểm tra khó, khác tài liệu tham khảo, demo, nhận xét, kết luận, tài liệu, cảm ơn."""
    s = []
    rows = table("final/table.md", ["Nhóm", "Mô hình", "Macro-F1 test", "KTC 95% (bootstrap)", "Số ảnh sai / 371"])
    for grp in ("Truyền thống", "CNN"):                                   # in đậm cao nhất mỗi hướng
        top = max(float(r[2]) for r in rows[1:] if r[0].startswith(grp))
        rows = [rows[0]] + [[f"**{c}**" for c in r] if r[0].startswith(grp) and float(r[2]) == top else r for r in rows[1:]]
    rows = [[re.sub(r" \(biến thể: [^)]*\)", "", c) for c in r] for r in rows]   # tên run của biến thể CNN có ở trang chọn cấu hình
    rows[0] = ["Nhóm", "Mô hình", "Macro-F1", "KTC 95% (bootstrap)", "Sai / 371"]  # tiêu đề ngắn để bảng không bị thu nhỏ
    perfect = [m for m in CNN_TRAD if fin(m)["n_errors"] == 0]
    assert perfect == ["trad_fusion"], "lời trên slide viết cho: chỉ cấu hình ghép đúng hết test"
    lead = [SPOKEN[m] for m in CNN_TRAD if m not in perfect and fin(m)["macro_f1_ci95"][1] >= 1 - 1e-12]
    low = [SPOKEN[m] for m in CNN_TRAD if fin(m)["macro_f1_ci95"][1] < 1 - 1e-12]
    n_test = sum(map(sum, fin("trad_fusion")["confusion_matrix"]))
    g = j("G/summary.json"); n_cnn, n_trad = g["n_train"], g["n_train"] + g["n_val"]
    vgg3 = next(d for d in dicts("L14/table_a_vgg16.md") if d["Ghi chú"] == "ĐƯỢC CHỌN")
    seeds = j("L14/metrics.json")["a_vgg16"]["test_macro_f1_seeds"]
    assert seeds[0] == max(seeds), "lời viết cho: seed 42 là seed có test cao nhất của a_vgg16"
    fus_lo, fus_hi = fin("trad_fusion")["macro_f1_ci95"]
    s.append({"key": "chung-compare", "title": f"4.6 So sánh {len(CNN_TRAD)} mô hình trên test ({n_test} ảnh)", "stack": True, "tab_h": "0.50\\textheight", "bsize": "\\footnotesize",
              "src": ["final/table.md", "G/summary.json", "L14/table_a_vgg16.md"], "table": rows, "colspec": "p{2.7cm} p{6.2cm} l l l",
              "bullets": [f"Truyền thống học lại trên train + val ({n_trad} ảnh); CNN học trên train ({n_cnn} ảnh), dòng CNN là seed {P.SEED}",
                          f"Hist H-S + HOG + Logistic Regression đúng **{n_test} / {n_test}**; KTC [{f4(fus_lo)}; {f4(fus_hi)}] suy biến vì không có ảnh sai",
                          f"a_vgg16 qua 3 seed: test {vgg3['Macro-F1 test TB ± ĐLC (3 seed, chỉ báo cáo)']}; seed {P.SEED} ({vgg3['Macro-F1 test (seed 42)']}) là seed cao nhất",
                          "Khoảng tin cậy của các mô hình dẫn đầu chồng lên nhau: không xếp hạng trong nhóm này"],
              "why": [("Vì sao macro-F1 là chỉ số chính?", "Dữ liệu lệch lớp 2.2 lần; macro-F1 cho mỗi lớp trọng số như nhau (I1).", None),
                      ("Cấu hình ghép đạt 1.0000 có phải hoàn hảo không?", f"Không: chỉ một mô hình (trad_fusion) đạt mức này, và chỉ đúng trên bộ dữ liệu này. Với 0/{n_test} ảnh sai, KTC bootstrap suy biến; quy tắc 3/n cho cận trên 95% "
                       f"của tỉ lệ lỗi thật khoảng {100 * 3 / n_test:.1f}%. Trên bộ kiểm tra khó (trang sau) cấu hình này tụt mạnh khi hoán đổi nền.", None)],
              "notes": f"Bảng tổng hợp sáu mô hình trên cùng tập test. Mô hình truyền thống học lại trên train cộng val, còn CNN học trên train. "
                       "Cấu hình histogram H-S ghép HOG với Logistic Regression đúng toàn bộ; khoảng tin cậy của nó suy biến vì không có ảnh sai. "
                       f"Khoảng tin cậy của {', '.join(lead)} đều chạm tới một, chồng lên cấu hình này, nên nhóm em không xếp hạng trong nhóm dẫn đầu; "
                       f"của {', '.join(low)} thì nằm hẳn dưới một. "
                       "Dòng VGG16 là seed bốn mươi hai, cũng là seed cao nhất trong ba seed; trung bình ba seed thấp hơn một chút."})

    gm = {m: j(f"G/{m}/metrics.json") for m in CNN_TRAD}
    stress = STRESS
    cols = [STRESS_LABEL[k] for k in stress]
    best = max(CNN_TRAD, key=lambda m: gm[m]["robust_score"])
    grows = [["Mô hình", "Test"] + cols + ["Điểm bền"]]
    for m in CNN_TRAD:
        r = [SHORT_NAME[m], f4(gm[m]["macro_f1"])] + [f4(gm[m]["stress"][k]["macro_f1"]) for k in stress] + [f4(gm[m]["robust_score"])]
        grows.append([f"**{c}**" for c in r] if m == best else r)
    fus = gm["trad_fusion"]
    s.append({"key": "chung-robust", "title": "4.7 Bộ kiểm tra khó (nhánh G)", "stack": True, "tab_h": "0.42\\textheight", "bsize": "\\footnotesize",
              "src": ["G/table.md", "G/summary.json"], "table": grows, "colspec": "p{2.6cm} " + "l " * (len(grows[0]) - 1),
              "lead": f"Macro-F1 trên {n_test} ảnh test đã biến đổi. **Điểm bền** (nhóm tự đặt) = trung bình cộng macro-F1 của {len(stress)} bộ biến đổi.",
              "bullets": [f"Cùng mô hình đã chốt: truyền thống học trên train + val ({n_trad} ảnh), CNN học trên train ({n_cnn} ảnh); không mô hình nào thấy ảnh biến đổi khi học",
                          f"Nền hoán đổi: ghép quả lên nền của ảnh khác lớp; nền có được bằng cách xóa quả bằng inpainting Telea {ref('Telea')} (ngoài bài giảng); "
                          "mask lấy từ mô hình nền bậc hai; cả hai chỉ dùng để tạo ảnh kiểm thử (src/core/stress.py; ví dụ: {PL:G-examples})",
                          f"Ghép H-S + HOG đúng hết test nhưng nền hoán đổi còn {f4(fus['stress']['swapbg']['macro_f1'])}; điểm bền cao nhất là {best} ({f4(gm[best]['robust_score'])})"],
              "notes": f"Để kiểm tra mô hình có bền không, nhóm em chấm sáu mô hình đã chốt trên sáu phiên bản biến đổi của tập test: hoán đổi nền, làm tối, làm sáng, thêm nhiễu, xoay và che một phần. "
                       "Điểm bền là độ đo nhóm em tự đặt: trung bình cộng macro-F1 trên sáu bộ đó. "
                       "Không mô hình nào thấy ảnh biến đổi khi học. Nền hoán đổi tạo bằng inpainting Telea, ngoài bài giảng. "
                       f"Kết quả: cấu hình ghép đúng hết test nhưng tụt mạnh khi hoán đổi nền và khi thêm nhiễu; {SPOKEN[best]} có điểm bền cao nhất. "
                       "Độ chính xác trên test sạch chưa nói được mô hình bền đến đâu."})

    n_cfg = j("L1/summary.json")["n_configs"]
    l3 = dicts("L3/table.md")
    opt = max(l3, key=lambda d: float(d["Mức lạc quan (test chọn theo test - test chọn theo CV)"]))
    d1 = next(d for d in dicts("D1/table.md") if d["Mô hình"].startswith("hsv_hist + knn"))
    cnn_bg = j("S2/cnn_metrics.json")
    vgg_bg = next(v["macro_f1"] for k, v in cnn_bg.items() if k.startswith("a_vgg16") and k.endswith("|Chỉ vùng nền"))
    n_val = g["n_val"]
    erg = ref("Ergün")
    s.append({"key": "chung-vs-paper", "title": "4.8 Thực nghiệm khác với tài liệu tham khảo", "stack": True, "tab_h": "0.62\\textheight", "bsize": "\\footnotesize",
              "src": ["L1/summary.json", "L3/table.md", "D1/table.md", "S2/cnn_metrics.json", "G/a_vgg16/metrics.json"],
              "colspec": "p{2.3cm} p{3.6cm} p{5.0cm} p{4.6cm}",
              "table": [["Nội dung", f"Bài báo {erg}", "Nhóm", "Kết quả đo"],
                        ["Chia dữ liệu", "5-fold trên bản Augmented; ảnh gốc và bản tăng cường của nó có thể ở hai phía",
                         "chia trên ảnh gốc trước (D1); chọn phiên bản dữ liệu bằng thí nghiệm (D2)",
                         f"D1: Hist HSV + KNN {_mean(d1['(a) tăng cường rồi chia'])} nếu tăng cường rồi chia, {_mean(d1['(b) chia rồi tăng cường train'])} nếu chia trước"],
                        ["Nhìn quả hay nền, độ bền", "không có", "tách nền (S2, S2CNN), bộ kiểm tra khó (nhánh G)",
                         f"a_vgg16 chỉ nhìn nền: {f4(vgg_bg)} (val {n_val} ảnh); nền hoán đổi: {f4(gm['a_vgg16']['stress']['swapbg']['macro_f1'])}"],
                        ["Chọn cấu hình", "không nêu siêu tham số và cách chọn",
                         f"lưới {n_cfg} cấu hình truyền thống, lưới riêng từng CNN với 3 seed; quy tắc chọn truyền thống ghi trước khi chạy",
                         f"L3: chọn theo test chỉ lạc quan hơn tối đa {opt['Mức lạc quan (test chọn theo test - test chọn theo CV)']} ({opt['Nhóm']})"]],
              "links": [(f"{erg} Ergün (2025), Scientific Reports 15, 10366", "https://doi.org/10.1038/s41598-025-95466-0")],
              "notes": "Bài báo trên cùng bộ dữ liệu chia fold trên bản đã tăng cường, nên ảnh gốc và bản tăng cường của nó có thể nằm ở hai phía. "
                       "Nhóm em chia trên ảnh gốc trước, và đo được mức thổi phồng nếu làm ngược lại. "
                       "Nhóm em cũng kiểm tra mô hình nhìn quả hay nhìn nền, chấm trên bộ kiểm tra khó, và chọn cấu hình bằng lưới đầy đủ, "
                       "với quy tắc chọn truyền thống ghi trước khi chạy và ba seed cho mỗi ô của CNN."})

    demo = {e["key"]: e for e in json.loads((ROOT / "models" / "models.json").read_text(encoding="utf-8"))}
    demo_cnn = fin("a_lenet")                                            # LeNet của demo là biến thể chốt (export_demo dùng final_run)
    assert demo["a_lenet"]["run"] == demo_cnn["run"], f"LeNet của demo ({demo['a_lenet']['run']}) khác biến thể chốt ({demo_cnn['run']}): chạy export_demo"
    size = demo["a_lenet"]["input_size"]
    # TODO bước 3: chụp lại results/figures/demo_screenshot.png theo app hiện tại (không tự chụp ở bước 1)
    s.append({"key": "chung-demo", "title": "4.9 Chương trình demo", "sec": 80, "image": F / "demo_screenshot.png", "ratio": 0.38, "img_h": "0.66\\textheight",
              "src": ["final/a_lenet/metrics.json", "G/a_lenet/metrics.json", "G/trad_fusion/metrics.json"],
              "bullets": [f"Viết bằng Gradio; mô hình: a_lenet (ảnh {size} × {size}) và cấu hình truyền thống tốt nhất; a_vgg16 không đưa vào vì quá nặng",
                          "Dự đoán một ảnh: giống, xác suất 4 lớp, thời gian; so sánh 2 mô hình trên cùng ảnh",
                          "Grad-CAM (ngoài bài giảng; Selvaraju và cộng sự, 2017): vùng ảnh ảnh hưởng lớn tới điểm của lớp dự đoán",
                          "Thử độ bền: đổi sáng, nhiễu, xoay, che, thay nền",
                          "Tính lại các độ đo và ma trận nhầm lẫn trên val, test"],
              "links": [("Gradio", "https://www.gradio.app"), ("Selvaraju và cộng sự (2017), Grad-CAM", "https://arxiv.org/abs/1610.02391")],
              "notes": "Nhóm em xin chạy chương trình demo, viết bằng Gradio; mô hình CNN là a_lenet, VGG16 không đưa vào vì tệp mô hình quá nặng. "
                       "[Tab 1. Dự đoán: bấm ảnh ví dụ Sabri Kola, bấm Dự đoán.] Đây là một ảnh trong tập test. Chương trình trả về giống, "
                       "kèm xác suất của bốn lớp và thời gian dự đoán trên máy này. "
                       "[Tab 2. So sánh mô hình: bấm ảnh ví dụ Champa Kola, bấm Chạy tất cả mô hình.] Cùng một ảnh chạy qua a_lenet và mô hình truyền thống. "
                       "[Tab 3. Giải thích (Grad-CAM): bấm ảnh ví dụ Sabri Kola, bấm Tạo bản đồ nhiệt.] Grad-CAM tô màu vùng ảnh ảnh hưởng lớn tới điểm của lớp dự đoán. "
                       f"Với a_lenet, vùng sáng nằm chủ yếu ở nền, quả gần như không sáng, như em đã nói ở phần CNN; nhóm em chưa giải thích được điều này. "
                       "[Tab 6. Đánh giá theo metric: chọn LeNet, bấm Tính metric.] Tab này tính lại các độ đo trên toàn bộ tập test ngay trên máy. "
                       f"LeNet trong demo là biến thể đã chốt, ảnh {size}: accuracy {f4(demo_cnn['accuracy'])}, macro-F1 {f4(demo_cnn['macro_f1'])}, "
                       f"sai {demo_cnn['n_errors']} trên {sum(map(sum, demo_cnn['confusion_matrix']))} ảnh, khớp bảng kết quả trên test. "
                       "[Nếu còn thời gian: tab 4. Thử độ bền, mô hình mặc định a_lenet, ảnh Sabri Kola, chọn mẫu Nhiễu σ=10.] Với a_lenet, ảnh thêm nhiễu thì dự đoán vẫn không đổi. "
                       f"Trên bộ kiểm tra khó, nhiễu này chỉ làm macro-F1 của a_lenet giảm từ {f4(gm['a_lenet']['macro_f1'])} xuống {f4(gm['a_lenet']['stress']['noise10']['macro_f1'])}, "
                       f"còn cấu hình ghép tụt còn {f4(gm['trad_fusion']['stress']['noise10']['macro_f1'])}.",
              "handoff": f"Bạn {QD} trình bày nhận xét và kết luận."})

    bg = sorted(v["macro_f1"] for k, v in j("S2/metrics.json").items() if k.endswith("|Chỉ vùng nền"))
    s.append({"key": "chung-review", "section": "Nhận xét và kết luận", "title": "Nhận xét: ưu điểm và hạn chế",
              "src": ["S2/metrics.json", "S2/cnn_metrics.json", "L1/summary.json"],
              "bullets": ["**Ưu điểm**",
                          (f"Cấu hình ghép truyền thống đúng {n_test} / {n_test} ảnh test", 1),
                          (f"Mọi lựa chọn có thực nghiệm: lưới {n_cfg} cấu hình truyền thống (cấu hình chốt hạng 1), lưới từng CNN với 3 seed", 1),
                          ("Đo được thiên lệch theo nền, độ bền và rò rỉ dữ liệu, điều chỉ nhìn accuracy sẽ không thấy", 1),
                          "**Hạn chế**",
                          (f"Dữ liệu thiên lệch theo nền: chỉ nhìn vùng nền, truyền thống (Hist HSV, HOG, ghép) vẫn đạt {f4(bg[0])} đến {f4(bg[-1])} (S2, CV); a_vgg16 đạt {f4(vgg_bg)} (val)", 1),
                          ("Mỗi quả chụp nhiều mặt, chia ngẫu nhiên không tách theo quả", 1),
                          (f"Test chỉ {n_test} ảnh và đã bị L3 chấm {n_cfg} cấu hình (chỉ để kiểm chứng); CNN chỉ có 3 seed", 1)],
              "notes": "Về ưu điểm: cấu hình ghép truyền thống đúng toàn bộ tập test; mọi lựa chọn đều có thực nghiệm; "
                       "và nhóm em đo được thiên lệch theo nền, độ bền và rò rỉ dữ liệu, những điều chỉ nhìn accuracy sẽ không thấy. "
                       "Về hạn chế, lớn nhất là thiên lệch theo nền: chỉ nhìn vùng nền, cả mô hình truyền thống lẫn VGG16 vẫn đoán đúng phần lớn, "
                       "nên kết quả tuyệt đối chỉ đúng trong bộ dữ liệu này. "
                       "Thứ hai, ảnh cùng một quả có thể ở cả train và test. Thứ ba, tập test nhỏ và CNN chỉ có ba seed."})
    s.append({"key": "chung-conclusion", "title": "Kết luận",
              "bullets": [f"Đã xây dựng chương trình nhận diện 4 giống chuối; cấu hình truyền thống tốt nhất đúng toàn bộ {n_test} ảnh test",
                          "Phương pháp tốt khi tính chất của nó khớp với dữ liệu: histogram không biết vị trí, HOG không biết màu, ghép hai thứ thì tốt nhất; CNN học từ đầu cần nhiều dữ liệu",
                          "Cách đánh giá quan trọng không kém mô hình: độ chính xác cao chưa chắc mô hình đã học đúng thứ cần học (ở đây mô hình dựa một phần vào nền)",
                          "**Hướng phát triển:** ảnh ở bối cảnh khác, chia dữ liệu theo quả, thêm lớp \"không thuộc 4 giống\""],
              "notes": "Nhóm em đã xây dựng được chương trình nhận diện bốn giống chuối, cấu hình truyền thống tốt nhất đúng toàn bộ tập test. "
                       "Bài học thứ nhất: phương pháp tốt khi tính chất của nó khớp với dữ liệu; histogram không biết vị trí, HOG không biết màu, ghép hai thứ thì tốt nhất. "
                       "Bài học thứ hai: cách đánh giá quan trọng không kém mô hình. Hướng tiếp theo là ảnh ở bối cảnh khác và chia dữ liệu theo quả."})
    opt_refs = [(name, ref(*w, need=False)) for name, w in (("momentum", ("Polyak", "momentum")),
                                                             ("Hellinger", ("Arandjelović",)), ("inpainting", ("Telea",)))]
    s.append({"key": "chung-refs", "title": "Tài liệu tham khảo", "size": 14, "bsize": "\\footnotesize",
              # số [k] đọc từ mục 7.1 của report/report_template.md; dòng không mở đầu bằng [k] để beamer không đọc thành nhãn mục
              "bullets": ["Số trong ngoặc vuông là số thứ tự trong mục 7.1 của báo cáo",
                          f"Dữ liệu: {ref('ptfscwtnyz.2')} Ferdaus và cộng sự (2024), BananaImageBD Version 2, Mendeley Data (CC BY 4.0); {ref('Data in Brief')} bài báo mô tả, Data in Brief 58 (2025)",
                          f"Bài giảng: {ref('CS231')} môn CS231, Nhập môn Thị giác máy tính, Trường ĐH Công nghệ Thông tin",
                          f"Đối chiếu: {erg} Ergün (2025), banana variety identification bằng ViT + SVM, Scientific Reports 15, 10366",
                          f"Đặc trưng, phân đoạn: {ref('Swain')} Swain, Ballard (1991); {ref('Pass, G.')} Pass và cộng sự (1996), CCV; {ref('Dalal')} Dalal, Triggs (2005), HOG; {ref('Otsu')} Otsu (1979)",
                          f"CNN: {ref('LeCun')} LeCun và cộng sự (1998); {ref('Simonyan')} Simonyan, Zisserman (2015); {ref('Kingma')} Adam (2015)",
                          f"Ngoài bài giảng: {ref('Selvaraju')} Grad-CAM (2017); {ref('Efron')} bootstrap (1979); " + "; ".join(f"{r} {n}" for n, r in opt_refs if r),
                          f"Đánh giá: {ref('Kohavi')} Kohavi (1995); {ref('Sokolova')} Sokolova, Lapalme (2009)",
                          f"Thư viện: {ref('Pedregosa')} scikit-learn; {ref('scikit-image')} scikit-image; {ref('OpenCV')} OpenCV; {ref('TensorFlow')} TensorFlow; {ref('Keras')} Keras; {ref('Gradio')} Gradio",
                          "**Khai báo dùng AI:** Claude Code (Anthropic), Codex CLI (OpenAI). AI đề xuất kế hoạch, thiết kế thí nghiệm bổ sung L4a-L4c, L5, L6, L9-L14, dàn ý slide; "
                          "hỗ trợ viết và tổ chức lại code, chạy thí nghiệm, soạn nháp, rà soát chéo. Nhóm xem xét mọi đề xuất trước khi dùng; "
                          "số liệu do code của nhóm sinh ra (cấu hình máy: results/environment*.txt). Chi tiết: mục 7.3 báo cáo"],
              "notes": "Đây là tài liệu tham khảo, kèm khai báo dùng công cụ AI; chi tiết ở mục 7 báo cáo."})
    s.append({"key": "chung-thanks", "title": "Cảm ơn thầy và các bạn đã lắng nghe",
              "bullets": ["Nhóm xin nhận câu hỏi và góp ý", f"Mã nguồn, báo cáo, slide và demo: {REPO}"],
              "notes": "Nhóm em xin hết. Cảm ơn thầy và các bạn đã lắng nghe; nhóm em xin nhận câu hỏi."})
    for x in s:
        x.update(who="chung", speaker=SPEAKER[x["key"]])
    return s

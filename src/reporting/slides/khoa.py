"""Slide phần riêng của Nguyễn Anh Khoa (kế hoạch v2 mục C.2, trang 24-29 và 49-56): transfer learning VGG16, MobileNetV3, ResNet50,
đóng băng rồi fine-tune, Grad-CAM, lệch lớp. Mỗi hàm trả danh sách slide của một khối liền nhau; build.PARTS ghép theo thứ tự."""
from __future__ import annotations

import re

import numpy as np

from ... import params as P
from ...config import CLASS_NAMES, ROOT
from .helpers import (N_VAL, SHORT, num, F, PRESENTERS, R, dicts, err_name, errors, f4, fin, j, l2_best, l2_grid, n_test, test_rows)

ME = "khoa"


def gradcam_fig(name: str, example: str, erase: bool = False):
    """Hình Grad-CAM của MobileNetV3 (mô hình mặc định của demo; app/core.py: Model.gradcam, overlay) trên một ảnh ví dụ của demo,
    mỗi ô 512 × 512 (gấp đôi ô của ảnh chụp giao diện trước đây). erase=False: ảnh vào và bản đồ nhiệt; erase=True: bản đồ nhiệt trên
    ảnh gốc và trên ảnh đã xóa quả (lấp nền bằng inpainting, app/core.py: background_of). Chỉ suy luận bằng mô hình đã lưu (models/),
    ghi slides/figures/<name>.png một lần; xóa file để vẽ lại."""
    f = ROOT / "slides" / "figures" / f"{name}.png"
    if f.exists():
        return f
    import cv2
    from app.core import EXAMPLES, background_of, banana_mask_v2, get_model, label_from_name, overlay, to_rgb256
    from ...core.report_utils import plt
    m = get_model("b_mobilenetv3")
    img = to_rgb256(next(p for p in EXAMPLES if p.name.startswith(example)))
    big = lambda im: cv2.resize(im, (512, 512), interpolation=cv2.INTER_CUBIC)
    def cam(im, what):
        c, p, k, _ = m.gradcam(im)
        return overlay(big(im), c, 0.45), f"{what}\nđoán {SHORT[CLASS_NAMES[k]]} ({p[k]:.4f})"
    panels = ([cam(img, "Grad-CAM, ảnh gốc"), cam(background_of(img, banana_mask_v2(img)), "Grad-CAM, đã xóa quả")] if erase
              else [(big(img), f"Ảnh vào\n(ảnh test {SHORT[CLASS_NAMES[label_from_name(example)]]})"), cam(img, "Grad-CAM")])
    fig, ax = plt.subplots(1, 2, figsize=(7.4, 4.4))
    for a, (im, t) in zip(ax, panels):
        a.imshow(im); a.set_title(t, fontsize=17); a.axis("off")
    fig.tight_layout(); fig.savefig(f, dpi=150); plt.close(fig)
    print("đã ghi", f.relative_to(ROOT))
    return f


def methods():
    """Trang 24-29: VGG16 transfer learning, MobileNetV3, ResNet50, hướng B, Grad-CAM."""
    s = []
    tot = {d["Mô hình"]: d for d in dicts("N1/table_totals.md")}
    s.append({"key": "k-transfer-idea", "title": "Transfer learning với VGG16: ý tưởng", "image": F / "idea_transfer.png", "stack": True, "img_h": "0.46\\textheight",
              "bullets": ["Dùng lại **thân mạng đã học trên ImageNet** làm bộ rút đặc trưng, **đóng băng** (không cập nhật trọng số)",
                          "Chỉ học **phần đầu mới** cho 4 giống chuối: cần ít dữ liệu hơn học từ đầu"],
              "notes": "Transfer learning đã học trên lớp. Thay vì học từ đầu, nhóm em lấy phần thân của VGG16 đã học trên ImageNet, "
                       "dùng nó làm bộ rút đặc trưng và đóng băng, tức không cập nhật trọng số. Chỉ phần đầu mới cho bốn giống chuối được học. "
                       "Nhờ vậy mô hình cần ít dữ liệu hơn nhiều, điều quan trọng với bộ dữ liệu nhỏ như của nhóm em."})
    lr, ep, pat = P.CNN_TRAIN["a_vgg16"]
    s.append({"key": "k-vgg16-apply", "title": "VGG16: cách nhóm áp dụng", "stack": True, "colspec": "l p{11.0cm}", "src": ["N1/table_totals.md"],
              "table": [["Thành phần", "Cách nhóm dùng"],
                        ["Ảnh vào", f"RGB {P.CNN_INPUT_SIZE['a_vgg16']} × {P.CNN_INPUT_SIZE['a_vgg16']}, thang 0-255; **trừ trung bình ImageNet từng kênh** "
                                    "(IMAGENET_MEAN_RGB trong params), **không chia 255**"],
                        ["Thân", "VGG16 ImageNet (Keras), đóng băng, ra 7 × 7 × 512; kernel đầu đảo trục kênh vì trọng số gốc học trên ảnh BGR"],
                        ["Phần đầu mới", "Flatten → Dense(1024) → Dense(256) → Softmax(4), như ví dụ bài giảng"],
                        ["Số tham số", f"{tot['a_vgg16']['Tổng số tham số']}, trong đó **{tot['a_vgg16']['Tham số được huấn luyện']}** được học"],
                        ["Huấn luyện", f"đặc trưng của thân tính một lần rồi lưu; Adam, lô {P.BATCH}, tối đa {ep} epoch, dừng sớm sau {pat} epoch; lr chọn trên val (lưới 1e-5 đến 1e-2)"]],
              "bullets": ["Code: src/models/cnn/models.py (_rgb_backbone, vgg16_head); tham số: src/params.py (CNN_INPUT_SIZE, IMAGENET_MEAN_RGB, CNN_TRAIN)"],
              "links": [("Simonyan và Zisserman (2015), VGG", "https://arxiv.org/abs/1409.1556")],
              "why": [("Vì sao trừ trung bình mà không chia 255?", "Trọng số ImageNet của VGG16 được học với ảnh đã trừ trung bình kiểu caffe; đưa ảnh khác thang thì thân mạng nhận phân bố khác lúc học.", None),
                      ("Vì sao tính đặc trưng thân một lần?", "Thân đóng băng nên đặc trưng không đổi giữa các epoch; máy chỉ có CPU, chạy thân mỗi epoch mất nhiều phút.", None)],
              "notes": f"VGG16 nhận ảnh {P.CNN_INPUT_SIZE['a_vgg16']} nhân {P.CNN_INPUT_SIZE['a_vgg16']}, thang 0 đến 255. Nhóm em trừ trung bình ImageNet của từng kênh và không chia 255, "
                       "vì trọng số gốc được học với ảnh xử lý đúng như vậy; đưa ảnh khác thang vào thì thân mạng nhận phân bố khác lúc học. "
                       "Trọng số gốc học trên ảnh BGR nên nhóm em đảo trục kênh của lớp tích chập đầu. "
                       f"Phần đầu mới giống ví dụ bài giảng: Flatten, hai lớp Dense rồi Softmax bốn lớp, khoảng {int(tot['a_vgg16']['Tham số được huấn luyện']) / 1e6:.0f} triệu tham số được học. "
                       "Thân đóng băng nên đặc trưng chỉ cần tính một lần rồi lưu lại."})
    s.append({"key": "k-mobilenet-idea", "title": "MobileNetV3-Small: ý tưởng", "image": F / "idea_mobilenet.png", "stack": True, "img_h": "0.44\\textheight",
              "bullets": ["**Ngoài bài giảng.** Tách một phép tích chập thành tích chập theo từng kênh + tích chập 1 × 1: ít trọng số và phép tính hơn nhiều",
                          f"Họ mạng thiết kế cho thiết bị di động; bản Small có {tot['b_mobilenetv3']['Tổng số tham số']} tham số",
                          "Lý do dùng: máy chỉ có CPU; fine-tune được toàn mạng và đủ nhẹ cho demo"],
              "links": [("Howard và cộng sự (2019), MobileNetV3", "https://arxiv.org/abs/1905.02244")],
              "why": [("Vì sao MobileNetV3-Small mà không mạng khác?", "Máy chỉ có CPU: bản Small fine-tune được toàn mạng; N6: file 4.3 MB, dự đoán 12.5 ms mỗi ảnh trên CPU.", "N6")],
              "notes": "MobileNetV3 nằm ngoài bài giảng nên em nói ngắn. Ý tưởng chính là tách một phép tích chập thường thành hai bước nhẹ: "
                       "tích chập theo từng kênh riêng, rồi tích chập một nhân một để trộn các kênh; hình đếm số trọng số của hai cách. "
                       f"Nhờ vậy bản Small chỉ có khoảng {int(tot['b_mobilenetv3']['Tổng số tham số']) / 1e6:.1f} triệu tham số. "
                       "Nhóm em chọn nó vì máy chỉ có CPU: mạng đủ nhẹ để fine-tune toàn bộ và để chạy demo."})
    s.append({"key": "k-resnet-idea", "title": "ResNet50: ý tưởng", "image": F / "idea_resnet.png", "stack": True, "img_h": "0.46\\textheight",
              "bullets": ["**Khối có đường tắt:** đầu ra = ReLU(F(x) + x), khối chỉ cần học phần chênh F(x)", "Nhờ đường tắt, mạng rất sâu (50 lớp) vẫn huấn luyện được; đã gặp ở bài T10",
                          f"Lý do dùng: đại diện cho mạng lớn ({tot['b_resnet50']['Tổng số tham số']} tham số) để so với mạng nhẹ"],
              "links": [("He và cộng sự (2016), ResNet", "https://arxiv.org/abs/1512.03385")],
              "why": [("Vì sao ResNet50 mà không mạng lớn khác?", "ResNet có trong bài giảng T10 và có sẵn trọng số ImageNet trong Keras; ResNet50 là bản nhỏ nhất của họ "
                       "vẫn gọi là mạng sâu. Máy chỉ có CPU nên nhóm em chỉ mở băng khối conv5 khi fine-tune. Thời gian và kích thước file: bảng N6.", "N6")],
              "notes": "ResNet đã gặp ở bài 10, em chỉ nhắc ý chính. Mỗi khối có một đường tắt cộng thẳng đầu vào vào đầu ra, nên khối chỉ phải học phần chênh so với đầu vào. "
                       "Nhờ đường tắt, gradient truyền ngược được qua nhiều lớp, nên mạng rất sâu vẫn huấn luyện được. "
                       f"Nhóm em dùng ResNet50, khoảng {int(tot['b_resnet50']['Tổng số tham số']) / 1e6:.1f} triệu tham số, làm đại diện cho mạng lớn, "
                       f"để so với MobileNetV3 nhẹ hơn khoảng {int(tot['b_resnet50']['Tổng số tham số']) / int(tot['b_mobilenetv3']['Tổng số tham số']):.0f} lần."})
    s1, s2 = P.CNN_TRAIN["b_s1"], P.CNN_TRAIN["b_s2"]
    s.append({"key": "k-b-apply", "title": "MobileNetV3 và ResNet50: cách nhóm áp dụng", "stack": True, "colspec": "l p{6.0cm} p{6.0cm}", "tab_h": "0.56\\textheight",
              "src": ["N1/table_totals.md"],
              "table": [["Thành phần", "b_mobilenetv3", "b_resnet50"],
                        ["Ảnh vào", "RGB 224 × 224, 0-255; mô hình tự đưa về -1…1 bên trong", "RGB 224 × 224, 0-255; trừ trung bình ImageNet, không chia 255"],
                        ["Embedding (sau GAP)", "576 chiều", "2048 chiều"],
                        ["Phần đầu mới", f"Dropout({P.DROPOUT['b_head']}) → Softmax(4)", f"Dropout({P.DROPOUT['b_head']}) → Softmax(4)"],
                        ["Giai đoạn 1: đóng băng thân", f"học {tot['b_mobilenetv3']['Tham số được huấn luyện'].split(';')[0].split(': ')[1]} tham số, lr {num(s1[0])}",
                         f"học {tot['b_resnet50']['Tham số được huấn luyện'].split(';')[0].split(': ')[1]} tham số, lr {num(s1[0])}"],
                        ["Giai đoạn 2: fine-tune", "mở băng toàn mạng; lr nhỏ chọn trên val", "mở băng khối conv5; lr nhỏ chọn trên val"],
                        ["BatchNorm", "giữ đóng băng khi fine-tune", "giữ đóng băng khi fine-tune"]],
              "bullets": [f"Chung: Adam, lô {P.BATCH}, dừng sớm theo macro-F1 val; tăng cường ảnh có hoặc không (chọn trên val). Code: src/models/cnn/models.py (b_backbone, unfreeze); tham số: src/params.py"],
              "links": [("Yosinski và cộng sự (2014), transfer learning", "https://arxiv.org/abs/1411.1792"), ("Ioffe và Szegedy (2015), BatchNorm", "https://arxiv.org/abs/1502.03167")],
              "why": [("Vì sao fine-tune sau khi đóng băng?", "Giai đoạn 1 cho đầu mới học xong trên thân cố định; mở băng ngay từ đầu thì gradient lớn của đầu ngẫu nhiên phá trọng số ImageNet. "
                       "N4: MobileNetV3 giai đoạn 1 đạt 0.987 trên val, giai đoạn 2 lr 1e-4 đạt 1.000 (bảng N4, 3 chữ số).", "N4"),
                      ("Vì sao giữ BatchNorm đóng băng?", "N4 (phụ): để BN mở thì embedding đổi 82% đến 84%, đầu phân lớp của giai đoạn 1 chỉ còn đúng 4.7% đến 12.5% số ảnh.", "N4"),
                      ("Vì sao ResNet50 chỉ mở conv5?", "CPU: ResNet50 mở conv5 đã mất khoảng 91 giây mỗi epoch (N4); mở toàn mạng chậm hơn nhiều.", "N4")],
              "notes": "Hai mạng này dùng trọng số ImageNet có sẵn trong Keras, và cách đưa ảnh vào khác nhau, đây là chỗ hay bị hỏi. "
                       "MobileNetV3 nhận ảnh 0 đến 255 và tự đưa về khoảng âm một đến một bên trong mô hình; ResNet50 thì trừ trung bình ImageNet như VGG16, không chia 255. "
                       "Nhóm em bỏ lớp phân loại một nghìn lớp, thay bằng Dropout và Softmax bốn lớp. "
                       "Huấn luyện chia hai giai đoạn: giai đoạn một đóng băng thân, chỉ học phần đầu; giai đoạn hai mở băng với learning rate nhỏ, "
                       "toàn mạng với MobileNetV3, chỉ khối conv5 với ResNet50. Trong cả hai giai đoạn, các lớp BatchNorm luôn giữ đóng băng."})
    s.append({"key": "k-gradcam-idea", "title": "Grad-CAM: ý tưởng", "image": gradcam_fig("gradcam_bangla", "bangla_kola"), "stack": True, "img_h": "0.46\\textheight",
              "bullets": ["**Ngoài bài giảng.** Lấy gradient của điểm một lớp theo bản đồ đặc trưng của lớp tích chập cuối",
                          "Cộng có trọng số các bản đồ đặc trưng: **bản đồ nhiệt** vùng ảnh làm tăng điểm của lớp",
                          "Lý do dùng: xem CNN dựa vào quả hay vào nền (mục 4.6)",
                          "**Cách nhóm áp dụng:** lớp tích chập cuối của MobileNetV3 (bản đồ 7 × 7); code app/core.py (Model.gradcam); hình: ảnh test Bangla Kola và bản đồ nhiệt chồng lên ảnh"],
              "links": [("Selvaraju và cộng sự (2017), Grad-CAM", "https://arxiv.org/abs/1610.02391")],
              "notes": "Grad-CAM nằm ngoài bài giảng. Nó lấy gradient của điểm một lớp theo các bản đồ đặc trưng của lớp tích chập cuối, lấy trung bình làm trọng số cho từng bản đồ, "
                       "cộng lại rồi giữ phần dương, được bản đồ nhiệt như hình. Nhóm em dùng nó để trả lời câu hỏi: CNN nhìn quả hay nhìn nền.",
              "handoff": f"Bạn {PRESENTERS['quocduy']} tóm tắt điểm khác biệt giữa các phương pháp."})
    for x in s:
        x.update(who=ME)
    return s


def experiments():
    """Trang 50-57: VGG16, MobileNetV3, ResNet50: chọn cấu hình, test, phân tích lỗi; lệch lớp; Grad-CAM và thay nền."""
    s = []
    vb = l2_best("a_vgg16"); v = {d["Run"]: d for d in dicts("L2/table_a_vgg16.md")}
    runs = list(v); lrs = [v[r]["Cấu hình"].split(": ")[1] for r in runs]               # thứ tự bảng: lr lớn → nhỏ
    assert vb["Run"] == runs[0], "lời nói viết cho trường hợp lr lớn nhất cao nhất trên val"
    n_err = [int(re.search(r"\((\d+) ảnh sai", v[r]["Macro-F1 test"]).group(1)) for r in runs[:2]]
    s.append({"key": "k-vgg16-dev", "title": "4.6 VGG16: chọn cấu hình trên val", "stack": True, "tab_h": "0.36\\textheight", "src": ["L2/table_a_vgg16.md"],
              "lead": "Lưới learning rate của phần đầu mới (thân đóng băng), chấm trên 371 ảnh val, mỗi ô một lần huấn luyện. In đậm: cao nhất trên val.",
              "table": l2_grid(["a_vgg16"]),
              "bullets": [f"**Phương án chọn:** {vb['Cấu hình'].lower()} ({vb['Macro-F1 val']})"],
              "pending": ["L8a", "L8b"],
              "why": [("Vì sao lr 1e-2 dù trên test kém lr 1e-3 một ảnh?", f"Quy tắc ghi trước: chọn theo val. lr 1e-2: val {v['a_vgg16_lr1e-2']['Macro-F1 val']}, test {v['a_vgg16_lr1e-2']['Macro-F1 test']}; "
                       f"lr 1e-3: val {v['a_vgg16_lr1e-3']['Macro-F1 val']}, test {v['a_vgg16_lr1e-3']['Macro-F1 test']}. Chọn theo test là cách làm lạc quan; hai ô chênh trong nhiễu.", "L2-switch"),
                      ("VGG16 có thử tăng cường ảnh không?", "Nói thật: chưa (đặc trưng thân tính sẵn). L8a (tăng cường ngoại tuyến) và L8b (mở băng block5) đang bổ sung.", None)],
              "notes": f"Với VGG16, thứ cần chọn là learning rate của phần đầu mới; nhóm em quét {len(v)} mức, từ {lrs[-1]} đến {lrs[0]}. "
                       f"Mức {lrs[-1]} quá nhỏ, chỉ đạt {v[runs[-1]]['Macro-F1 val']} trên val. "
                       f"Cao nhất trên val là {lrs[0]} với {vb['Macro-F1 val']}, nhỉnh hơn {lrs[1]} với {v[runs[1]]['Macro-F1 val']}. "
                       f"Theo quy tắc chọn theo val, nhóm em chốt {lrs[0]}, dù trên test nó sai {n_err[0]} ảnh, còn {lrs[1]} sai {n_err[1]} ảnh."})
    rows = l2_grid(["b_mobilenetv3", "b_resnet50"])
    ia = rows[0].index("Accuracy train")
    n4 = j("N4/metrics.json")
    ft = dicts("L2/table_b_mobilenetv3.md") + dicts("L2/table_b_resnet50.md")
    wrong = [round((1 - float(d["Accuracy val"])) * N_VAL) for d in ft]
    mb, rb = l2_best("b_mobilenetv3"), l2_best("b_resnet50")
    n_top = sum(d["Macro-F1 val"] == rb["Macro-F1 val"] for d in dicts("L2/table_b_resnet50.md"))
    s1 = {m: n4[f"{m}_s1"]["metrics"] for m in ("b_mobilenetv3", "b_resnet50")}
    assert s1["b_mobilenetv3"]["lr"] == s1["b_resnet50"]["lr"], "dòng giai đoạn 1 ghi một lr chung"
    it = rows[0].index("Macro-F1 test")                            # bỏ cột accuracy train và cột test (test ở trang sau) cho chữ đủ lớn;
    rows = [[c for k, c in enumerate(r) if k not in (ia, it)] for r in rows]   # giữ loss val vì ResNet50 phân xử bằng nó
    s.append({"key": "k-b-dev", "title": "4.6 MobileNetV3 và ResNet50: chọn cấu hình trên val", "stack": True, "tab_h": "0.66\\textheight", "bsize": "\\footnotesize",
              "src": ["L2/table_b_mobilenetv3.md", "L2/table_b_resnet50.md", "N4/metrics.json"],
              "table": rows,
              "bullets": [f"Giai đoạn 2 (fine-tune) theo lr × tăng cường. Chọn: MobileNetV3 {l2_best('b_mobilenetv3')['Cấu hình'].lower()}; "
                          f"ResNet50 {l2_best('b_resnet50')['Cấu hình'].lower()} (bằng 1.0000 thì xét loss val thấp hơn)",
                          "Giai đoạn 1 (đóng băng thân, lr " + num(s1["b_mobilenetv3"]["lr"]) + "), macro-F1 val: "
                          + "; ".join(f"{n} {f4(s1[m]['macro_f1'])}" for m, n in (("b_mobilenetv3", "MobileNetV3"), ("b_resnet50", "ResNet50")))],
              "pending": ["L8c", "L8d", "L9"],
              "why": [("Vì sao lr nhỏ khi fine-tune?", "N4: MobileNetV3 lr 1e-3 dao động, macro-F1 val tụt tới 0.917 giữa chừng; lr 1e-4 ổn định.", "N4"),
                      ("Chênh 0.001 trên val có ý nghĩa không? Mấy seed?", "Nói thật: mỗi ô 1 seed; nhiễu giữa các seed khoảng 0.005 đến 0.006 (N3). L8d chạy 3 seed (đang bổ sung).", None),
                      ("Fine-tune hơn đóng băng bao nhiêu?", "Xem dòng giai đoạn 1 dưới bảng: mức tăng nhỏ vì giai đoạn 1 đã cao.", None)],
              "notes": "Với hai mạng hướng B, lưới là learning rate của giai đoạn fine-tune nhân có hay không tăng cường; dòng dưới bảng là giai đoạn đóng băng, để thấy fine-tune được thêm bao nhiêu. "
                       f"Mọi ô fine-tune đều rất cao, sai từ {min(wrong)} đến {max(wrong)} ảnh val. "
                       f"MobileNetV3 chọn learning rate {mb['Cấu hình'].split(', ')[0].split(': ')[1]}, {'có' if mb['Cấu hình'].endswith('có') else 'không'} tăng cường, đạt {mb['Macro-F1 val']}. "
                       f"ResNet50 có {n_top} ô cùng đạt {rb['Macro-F1 val']}, nên nhóm em phân xử bằng loss val thấp nhất. "
                       "Mỗi ô mới chạy một seed, nên chênh lệch nhỏ cỡ này nằm trong nhiễu."})
    assert fin("a_vgg16")["macro_f1_ci95"][1] < 1, "lời nói viết cho: khoảng tin cậy của VGG16 nằm dưới 1"
    names = {"a_vgg16": "a_vgg16 (lr 1e-2)", "b_mobilenetv3": "b_mobilenetv3 (lr 1e-4)", "b_resnet50": "b_resnet50 (lr 1e-4, không tăng cường)"}
    s.append({"key": "k-test", "title": "4.6 VGG16, MobileNetV3, ResNet50: đánh giá trên test", "stack": True, "tab_h": "0.34\\textheight",
              "src": ["final/a_vgg16/metrics.json", "final/b_mobilenetv3/metrics.json", "final/b_resnet50/metrics.json"],
              "lead": "Biến thể chốt sau lưới, chấm 371 ảnh test.", "table": test_rows(["a_vgg16", "b_mobilenetv3", "b_resnet50"], names),
              "bullets": [f"MobileNetV3 đúng toàn bộ; ResNet50 sai {fin('b_resnet50')['n_errors']} ảnh; VGG16 sai {fin('a_vgg16')['n_errors']} ảnh"],
              "notes": f"Trên test, MobileNetV3 đúng cả {n_test('b_mobilenetv3')} ảnh, ResNet50 sai {fin('b_resnet50')['n_errors']} ảnh, VGG16 sai {fin('a_vgg16')['n_errors']} ảnh. "
                       "Khoảng tin cậy của MobileNetV3 và ResNet50 chồng lên nhau nên nhóm em không nói mạng nào hơn. "
                       f"Riêng VGG16, cận trên khoảng tin cậy chỉ {f4(fin('a_vgg16')['macro_f1_ci95'][1])}, nằm hẳn dưới một; "
                       "VGG16 đóng băng thân và chỉ học phần đầu, nó sai nhiều hơn hai mạng fine-tune."})
    e = errors("a_vgg16")
    s.append({"key": "k-vgg16-errors", "title": "4.6 VGG16: phân tích lỗi", "image": F / "errors_a_vgg16.png", "ratio": 0.34, "src": ["final/errors.csv"],
              "bullets": [f"**{len(e)} ảnh sai**: " + ", ".join(f"{r['true'].split()[0]} → {r['pred'].split()[0]}" for r in e),
                          f"Sai mà rất tự tin: xác suất của lớp đoán sai từ {f4(min(float(r['prob_pred']) for r in e))} trở lên ở cả {len(e)} ảnh",
                          "Sabri_Kola_267: quả nhỏ, chiếm phần rất nhỏ của ảnh; Sabri_Kola_5: quả to, nhiều vết đen"],
              "notes": f"VGG16 sai {len(e)} ảnh, đều là ảnh " + " và ".join(sorted({r['true'].split()[0] for r in e})) + ". "
                       f"Điều đáng lo là mô hình sai rất tự tin: xác suất của lớp sai từ {f4(min(float(r['prob_pred']) for r in e))} trở lên ở cả {len(e)} ảnh, "
                       "nên dùng ngưỡng xác suất cũng không phát hiện được các lỗi này. "
                       "Ảnh Sabri_Kola_267 có quả rất nhỏ trong khung, còn Sabri_Kola_5 là ảnh khó đã gặp ở các mô hình khác."})
    zp = np.load(R / "final" / "test_probs_b_mobilenetv3.npz")       # error_figs ghi; khóa run phải là biến thể chốt hiện tại
    assert str(zp["run"]) == j("final/b_mobilenetv3/metrics.json")["run"], f"test_probs_b_mobilenetv3.npz là của run {zp['run']}: chạy lại error_figs"
    pb = zp["probs"]
    yt = np.load(R / "final" / "test_predictions.npz")["y"]
    ptrue = pb[range(len(yt)), yt]
    swap = j("so_sanh_nhanh/G/b_mobilenetv3/metrics.json")["stress"]["swapbg"]["macro_f1"]
    s.append({"key": "k-mobilenet-errors", "title": "4.6 MobileNetV3: phân tích lỗi", "image": F / "errors_b_mobilenetv3.png", "ratio": 0.34,
              "src": ["final/test_probs_b_mobilenetv3.npz", "so_sanh_nhanh/G/b_mobilenetv3/metrics.json", "L2/table_b_mobilenetv3.md"],
              "bullets": ["Không sai ảnh nào trên val lẫn test: hình là **6 ảnh test có xác suất lớp đúng thấp nhất**",
                          f"Xác suất lớp đúng thấp nhất: {f4(ptrue.min())}; {int((ptrue < 0.99).sum())}/{len(ptrue)} ảnh dưới 0.99",
                          "Sabri_Kola_5 (ảnh bị nhiều mô hình khác đoán sai) cũng nằm trong 6 ảnh này",
                          f"Khi ghép quả lên nền của ảnh lớp khác: macro-F1 còn **{f4(swap)}** (trang Grad-CAM và thay nền)"],
              "notes": "MobileNetV3 không sai ảnh nào, nên em xem sáu ảnh test mô hình kém chắc chắn nhất. "
                       f"Xác suất lớp đúng thấp nhất vẫn là {f4(ptrue.min())}, và chỉ {int((ptrue < 0.99).sum())} trên {len(ptrue)} ảnh dưới 0.99; ảnh Sabri_Kola_5 cũng nằm trong nhóm này. "
                       f"Nhưng đúng hết trên test chưa có nghĩa là mô hình nhìn đúng chỗ: khi ghép quả lên nền của ảnh lớp khác, macro-F1 chỉ còn {f4(swap)}. "
                       "Em sẽ phân tích ở trang Grad-CAM."})
    e = errors("b_resnet50"); r = e[0]
    hard = {d["Ảnh"].rsplit("/", 1)[-1].rsplit(".", 1)[0]: d for d in dicts("final/table_hard_images.md")}[err_name(r)]
    s.append({"key": "k-resnet-errors", "title": "4.6 ResNet50: phân tích lỗi", "image": F / "errors_b_resnet50.png", "ratio": 0.40, "src": ["final/errors.csv"],
              "bullets": [f"**{len(e)} ảnh sai:** {err_name(r)}, {r['true'].split()[0]} → {r['pred'].split()[0]} (xác suất {f4(float(r['prob_pred']))})",
                          f"Ảnh này bị **{hard['Số mô hình sai / 9']}/9** mô hình đoán sai: {hard['Các mô hình sai → lớp đoán']}",
                          "Quả to, nhiều vết đen lớn trên nền sáng; ảnh Sabri thường có quả nhỏ"],
              "notes": f"ResNet50 chỉ sai {len(e)} ảnh, chính là {err_name(r)}, ảnh bị {hard['Số mô hình sai / 9']} trên chín mô hình đoán sai, "
                       f"và lần này xác suất chỉ {f4(float(r['prob_pred']))}, tức mô hình cũng không chắc. Ảnh này có quả to, nhiều vết đen, khác hẳn quả Sabri thường gặp."})
    i2 = [d for d in j("I2/metrics.json") if d["model"].startswith(("Hướng A", "Hướng B"))]
    rows = [["Mô hình", "Cách xử lý", "Macro-F1 val", "Recall thấp nhất"]]
    for d in i2:
        k = min(range(4), key=lambda c: d["recall"][c])
        rows.append([d["model"].split(": ")[1], d["method"], f4(d["macro_f1"]), f"{f4(d['recall'][k])} ({['Bangla', 'Champa', 'Sabri', 'Sagor'][k]})"])
    s.append({"key": "k-imbalance", "title": "4.6 Lệch lớp: có cần xử lý?", "stack": True, "tab_h": "0.52\\textheight", "src": ["I2/metrics.json"],
              "lead": "Các cách xử lý chỉ áp lên phần huấn luyện; chấm trên val. VGG16 ở đây là biến thể lr 1e-3 (chốt ban đầu).",
              "table": rows,
              "bullets": ["Với hai CNN mạnh, các cách xử lý không cải thiện ổn định: MobileNetV3 đạt 1.0000 ở cả 4 cách"],
              "why": [("Vì sao mô hình cuối không xử lý lệch lớp?", "I2: ở mô hình mạnh, các cách xử lý không tác động; ở mô hình yếu (Cạnh Sobel + LogReg), chúng đổi precision lấy recall.", "I1-I2")],
              "notes": "Dữ liệu lệch lớp nên nhóm em thử ba cách xử lý: trọng số lớp, lấy mẫu lại và tăng cường riêng lớp ít, chỉ áp lên phần huấn luyện. "
                       f"Với MobileNetV3, cả bốn cách đều đạt {f4(max(d['macro_f1'] for d in i2 if 'mobilenet' in d['model']))}; với VGG16, chênh lệch giữa các cách nhỏ và không theo một chiều. "
                       "Vì vậy mô hình cuối không xử lý lệch lớp."})
    cnn = j("S2/cnn_metrics.json")
    xb = j("E1_xu_ly/pipeline_b/b_mobilenetv3/metrics.json")
    s.append({"key": "k-gradcam-bg", "title": "4.6 Grad-CAM và thay nền: CNN nhìn vào đâu?", "image": gradcam_fig("gradcam_sabri_xoa_qua", "sabri_kola", erase=True), "ratio": 0.42, "img_h": "0.60\\textheight",
              "src": ["S2/cnn_metrics.json", "so_sanh_nhanh/G/b_mobilenetv3/metrics.json", "E1_xu_ly/pipeline_b/b_mobilenetv3/metrics.json"],
              "table": [["MobileNetV3 trên test", "Macro-F1"],
                        ["Ảnh gốc", f4(cnn["b_mobilenetv3_lr1e-4|Toàn ảnh"]["macro_f1"])],
                        ["Chỉ vùng nền (quả bị xóa)", f4(cnn["b_mobilenetv3_lr1e-4|Chỉ vùng nền"]["macro_f1"])],
                        ["Nền hoán đổi (quả trên nền ảnh lớp khác)", f4(swap)],
                        ["Học thêm ảnh thay nền ngẫu nhiên: ảnh gốc", f4(xb["macro_f1"])],
                        ["Học thêm ảnh thay nền ngẫu nhiên: nền hoán đổi", f4(xb["stress"]["swapbg"]["macro_f1"])]],
              "bullets": ["Hình (ảnh test Sabri Kola): xóa quả vẫn đoán đúng, bản đồ nhiệt chuyển ra nền. Cả tập test đã xóa quả vẫn đoán đúng phần lớn: CNN cũng dựa một phần vào nền",
                          "Thêm ảnh train có nền thay ngẫu nhiên: bền với nền hoán đổi hơn hẳn, ảnh gốc vẫn đúng hết ({PL:X-b})"],
              "notes": f"Cùng câu hỏi bạn {PRESENTERS['quocduy']} đặt ra, em kiểm tra trên CNN. Hình là một ảnh test Sabri: ở ảnh gốc, Grad-CAM tập trung vào quả; xóa quả đi, mô hình vẫn đoán Sabri và bản đồ nhiệt chuyển ra nền. Để đo bằng số trên cả tập test, em xóa quả chuối khỏi mọi ảnh: "
                       f"MobileNetV3 vẫn đạt {f4(cnn['b_mobilenetv3_lr1e-4|Chỉ vùng nền']['macro_f1'])}, trong khi đoán ngẫu nhiên chỉ khoảng {1 / len(CLASS_NAMES):.2f}. "
                       f"Khi ghép quả lên nền của ảnh lớp khác, điểm còn {f4(swap)}. Cách khắc phục nhóm em thử là thêm ảnh train có nền thay ngẫu nhiên: "
                       f"ảnh gốc vẫn đúng hết, và nền hoán đổi lên lại {f4(xb['stress']['swapbg']['macro_f1'])}.",
              "handoff": f"Bạn {PRESENTERS['quocduy']} tổng hợp kết quả của cả chín mô hình."})
    for x in s:
        x.update(who=ME)
    return s

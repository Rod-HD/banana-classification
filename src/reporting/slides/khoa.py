"""Slide phần riêng của Nguyễn Anh Khoa (phần 3, CNN): LeNet học từ đầu, transfer learning VGG16 đóng băng; số tham số và lượng dữ liệu (N1, N2),
chọn cấu hình (L11-L14, 3 seed), test, phân tích lỗi, embedding (N7, L9), độ bền (N8), quả hay nền (S2CNN, Grad-CAM).
Mỗi hàm trả danh sách slide của một khối liền nhau; build.PARTS ghép theo thứ tự. Số đọc từ results/ (trường src)."""
from __future__ import annotations

import re
from collections import Counter

from ... import params as P
from ...config import CLASS_NAMES, ROOT
from ...experiments.chung.error_figs import pick
from .helpers import (CNN_RUNS, N_VAL, SHORT, num, F, PRESENTERS, dicts, err_name, err_pairs, errors, f4, fin, j, n_test, ref, rule_row, test_rows)

ME = "khoa"
OPT = {"sgd": "SGD (momentum 0.9)", "adam": "Adam"}
opt_of = lambda d: OPT[d.get("optimizer", "adam")]      # train.py chỉ ghi trường optimizer khi khác Adam (mặc định)
# phương pháp ngoài bài giảng: nhắc ngắn kèm nguồn
EARLY_STOP = ("Prechelt (1998), dừng sớm", "https://doi.org/10.1007/3-540-49430-8_3")
MOMENTUM = ("Polyak (1964), momentum", "https://doi.org/10.1016/0041-5553(64)90137-5")
MEAN = "Macro-F1 val TB ± ĐLC (3 seed)"
TEST3 = "Macro-F1 test TB ± ĐLC (3 seed, chỉ báo cáo)"


def cells(path) -> dict:
    """Bảng lưới CNN 3 seed (results/L11-L14/table_*.md): {giá trị các yếu tố theo thứ tự trong cột "Cấu hình": hàng}."""
    return {tuple(kv.split(": ", 1)[1] for kv in d["Cấu hình"].split(", ")): d for d in dicts(path)}


def matrix(d: dict, cols, corner: str, head=lambda c: c) -> list:
    """Bảng hàng × cột từ {(nhãn hàng, giá trị cột): hàng của bảng lưới}; ô: TB ± ĐLC 3 seed, ô được chọn in đậm, ô không chạy là "–"."""
    mark = lambda r: f"**{r[MEAN]}**" if r["Ghi chú"] == "ĐƯỢC CHỌN" else r[MEAN]
    rows = dict.fromkeys(r for r, _ in d)
    return [[corner, *map(head, cols)]] + [[r, *(mark(d[r, c]) if (r, c) in d else "–" for c in cols)] for r in rows]


def mean_of(r) -> float:
    return float(r[MEAN].split(" ±")[0])


def std_of(r) -> float:
    return float(r[MEAN].split("± ")[1])


def gradcam_fig(name: str, example: str, erase: bool = False):
    """Hình Grad-CAM của a_lenet (mô hình CNN của demo, models/a_lenet.keras, ảnh 128; app/core.py: Model.gradcam, overlay) trên một ảnh ví dụ
    của demo, mỗi ô 512 × 512. erase=False: ảnh vào và bản đồ nhiệt; erase=True: bản đồ nhiệt trên ảnh gốc và trên ảnh đã xóa quả (lấp nền
    bằng inpainting, app/core.py: background_of). Chỉ suy luận bằng mô hình đã lưu (models/), ghi slides/figures/<name>.png một lần; xóa file để vẽ lại."""
    f = ROOT / "slides" / "figures" / f"{name}.png"
    if f.exists():
        return f
    import cv2
    from app.core import EXAMPLES, background_of, banana_mask_v2, get_model, label_from_name, overlay, to_rgb256
    from ...core.report_utils import plt
    m = get_model("a_lenet")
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
    """LeNet (ý tưởng, cách nhóm áp dụng), VGG16 transfer learning (ý tưởng, cách nhóm áp dụng), Grad-CAM."""
    s = []
    s.append({"key": "k-lenet-idea", "title": "LeNet: ý tưởng", "image": F / "idea_lenet.png", "stack": True, "img_h": "0.50\\textheight",
              "bullets": ["Tích chập và gộp (pooling) xen kẽ rồi kết nối đầy đủ: **mạng tự học bộ lọc** từ ảnh train, không thiết kế đặc trưng bằng tay",
                          "Đặc trưng do mạng sinh ra là **embedding**; huấn luyện từ đầu (trọng số khởi tạo ngẫu nhiên)"],
              "notes": "LeNet là mạng tích chập nhỏ đã học trên lớp: các lớp tích chập và gộp xen kẽ để rút đặc trưng, cuối cùng là các lớp kết nối đầy đủ để phân lớp. "
                       "Nhóm em huấn luyện từ đầu, trọng số khởi tạo ngẫu nhiên."})
    lr, ep, pat = P.CNN_TRAIN["a_lenet"]
    fl = j(f"cnn/{P.CNN_FINAL['a_lenet'][0]}/metrics.json")          # cấu hình và số tham số đọc từ metrics.json của biến thể chốt, không gõ tay
    grid = " / ".join(dict.fromkeys(c[0].split("×")[0] for c in CNN_RUNS["a_lenet"]["cells"]))
    opt = opt_of(fl)
    s.append({"key": "k-lenet-apply", "title": "LeNet: cách nhóm áp dụng", "stack": True, "colspec": "l p{11.0cm}", "tab_h": "0.50\\textheight",
              "src": [f"cnn/{P.CNN_FINAL['a_lenet'][0]}/metrics.json"],
              "table": [["Thành phần", "a_lenet"],
                        ["Kiến trúc", "Conv(6, 5×5) → Pool → Conv(16, 5×5) → Pool → Dense(120) → Dense(84) → Softmax(4)"],
                        ["Ảnh vào", f"RGB; lưới {grid}; **chốt {fl['input_size']} × {fl['input_size']}**"],
                        ["Thang giá trị", "0-255 vào, lớp Rescaling(1/255) trong mô hình → **0-1**"],
                        ["Số tham số", f"{fl['params']['total']} (ảnh {fl['input_size']})"],
                        ["Huấn luyện", f"{opt}, lr {num(fl['lr'])}, lô {fl['batch']}, tối đa {ep} epoch, dừng sớm (ngoài bài giảng) sau {pat} epoch theo macro-F1 val"]],
              "bullets": ["Ảnh vào, lr, bộ tối ưu và kích thước lô chọn trên val (trang chọn cấu hình)",
                          "Code: src/models/cnn/models.py (a_lenet), src/models/cnn/train.py; tham số: src/params.py (CNN_TRAIN, CNN_FINAL)"],
              "links": [("LeCun và cộng sự (1998), LeNet", "https://doi.org/10.1109/5.726791"), EARLY_STOP],
              "why": [("LeNet bài giảng nhận ảnh xám 32 × 32, sao nhóm dùng ảnh màu?", "Màu là đặc trưng mạnh của bài toán. "
                       "Chưa có thực nghiệm huấn luyện trên ảnh xám.", None)],
              "notes": "a_lenet theo LeNet-5 của bài giảng, dùng ReLU và max pooling, đổi đầu vào thành ảnh màu và lớp ra thành bốn lớp. "
                       f"Biến thể chốt nhận ảnh {fl['input_size']}, huấn luyện bằng {opt}, learning rate {num(fl['lr'])}, lô {fl['batch']}, dừng sớm theo macro-F1 val."})
    tot = {d["Mô hình"]: d for d in dicts("N1/table_totals.md")}
    s.append({"key": "k-transfer-idea", "title": "Transfer learning với VGG16: ý tưởng", "image": F / "idea_transfer.png", "stack": True, "img_h": "0.46\\textheight",
              "bullets": ["Dùng lại **thân mạng đã học trên ImageNet** làm bộ rút đặc trưng, **đóng băng** (không cập nhật trọng số)",
                          "Chỉ học **phần đầu mới** cho 4 giống chuối: cần ít dữ liệu hơn học từ đầu"],
              "notes": "Transfer learning đã học trên lớp. Thay vì học từ đầu, nhóm em lấy phần thân của VGG16 đã học trên ImageNet, "
                       "dùng nó làm bộ rút đặc trưng và đóng băng, tức không cập nhật trọng số. Chỉ phần đầu mới cho bốn giống chuối được học. "
                       "Nhờ vậy mô hình cần ít dữ liệu hơn nhiều, điều quan trọng với bộ dữ liệu nhỏ như của nhóm em."})
    lr, ep, pat = P.CNN_TRAIN["a_vgg16"]
    fv = j(f"cnn/{P.CNN_FINAL['a_vgg16'][0]}/metrics.json")
    s.append({"key": "k-vgg16-apply", "title": "VGG16: cách nhóm áp dụng", "stack": True, "colspec": "l p{11.0cm}", "src": ["N1/table_totals.md"],
              "table": [["Thành phần", "Cách nhóm dùng"],
                        ["Ảnh vào", f"RGB {P.CNN_INPUT_SIZE['a_vgg16']} × {P.CNN_INPUT_SIZE['a_vgg16']}, thang 0-255; **trừ trung bình ImageNet từng kênh** "
                                    "(IMAGENET_MEAN_RGB trong params), **không chia 255**"],
                        ["Thân", "VGG16 ImageNet (Keras), đóng băng, ra 7 × 7 × 512; kernel đầu đảo trục kênh vì trọng số gốc học trên ảnh BGR"],
                        ["Phần đầu mới", "Flatten → Dense(1024) → Dense(256) → Softmax(4), như ví dụ bài giảng"],
                        ["Số tham số", f"{tot['a_vgg16']['Tổng số tham số']}, trong đó **{tot['a_vgg16']['Tham số được huấn luyện']}** được học (phần đầu mới)"],
                        ["Huấn luyện", f"đặc trưng của thân tính một lần rồi lưu; tối đa {ep} epoch, dừng sớm sau {pat} epoch; biến thể chốt: "
                                       f"{opt_of(fv)}, lr {num(fv['lr'])}, lô {fv['batch']}"]],
              "bullets": ["Code: src/models/cnn/models.py (vgg16_features, a_vgg16_head); tham số: src/params.py (CNN_INPUT_SIZE, IMAGENET_MEAN_RGB, CNN_TRAIN, CNN_FINAL)"],
              "links": [("Simonyan và Zisserman (2015), VGG", "https://arxiv.org/abs/1409.1556")],
              "why": [("Vì sao trừ trung bình mà không chia 255?", "Trọng số ImageNet của VGG16 được học với ảnh đã trừ trung bình kiểu caffe; đưa ảnh khác thang thì thân mạng nhận phân bố khác lúc học.", None),
                      ("Vì sao tính đặc trưng thân một lần?", "Thân đóng băng nên đặc trưng không đổi giữa các epoch, chạy lại thân mỗi epoch là thừa.", None)],
              "notes": f"VGG16 nhận ảnh {P.CNN_INPUT_SIZE['a_vgg16']} nhân {P.CNN_INPUT_SIZE['a_vgg16']}, thang 0 đến 255. Nhóm em trừ trung bình ImageNet của từng kênh và không chia 255, "
                       "vì trọng số gốc được học với ảnh xử lý đúng như vậy; đưa ảnh khác thang vào thì thân mạng nhận phân bố khác lúc học. "
                       "Trọng số gốc học trên ảnh BGR nên nhóm em đảo trục kênh của lớp tích chập đầu. "
                       f"Phần đầu mới giống ví dụ bài giảng: Flatten, hai lớp Dense rồi Softmax bốn lớp, khoảng {int(tot['a_vgg16']['Tham số được huấn luyện']) / 1e6:.0f} triệu tham số được học. "
                       "Thân đóng băng nên đặc trưng chỉ cần tính một lần rồi lưu lại.",
              "handoff": f"Bạn {PRESENTERS['quocduy']} tóm tắt điểm khác biệt giữa các phương pháp."})
    for x in s:
        x.update(who=ME)
    return s


def experiments():
    """N1, N2 → chọn cấu hình (L11, L12, rồi L13, L14) → test → phân tích lỗi mỗi mô hình một slide → N7, L9 → N8 → S2CNN và Grad-CAM."""
    s = []
    run = {m: P.CNN_FINAL[m][0] for m in ("a_lenet", "a_vgg16")}

    # ---- N1, N2: số tham số, lượng dữ liệu (N2 dùng run cơ sở của lưới CNN_RUNS, không phải biến thể chốt)
    n1, n2 = j("N1/metrics.json"), j("N2/metrics.json")
    fc1 = next(d["Tính tay"] for d in n1["a_lenet"] if d["Lớp"] == "fc1")
    assert all(d["Khớp"] == "có" for d in n1["a_lenet"]), "chữ viết cho: số tham số tính tay khớp Keras ở mọi lớp"
    tl, tv = n1["totals"]["a_lenet"], n1["totals"]["a_vgg16"]
    fracs = list(n2["a_lenet"])
    base = {"a_lenet": f"a_lenet: ảnh {P.CNN_INPUT_SIZE['a_lenet']}, Adam lr {num(P.CNN_TRAIN['a_lenet'][0])}",
            "a_vgg16": f"a_vgg16: Adam lr {num(P.CNN_TRAIN['a_vgg16'][0])}"}
    m2 = lambda m, fr: f4(n2[m][fr]["macro_f1"])
    n_tr = n2["a_lenet"][fracs[-1]]["n_train"]
    s.append({"key": "k-capacity", "title": "4.5 CNN: số tham số và lượng dữ liệu (N1, N2)", "stack": True, "tab_h": "0.24\\textheight",
              "src": ["N1/metrics.json", "N2/metrics.json"],
              "lead": f"N2: macro-F1 val ({N_VAL} ảnh) khi học trên một phần tập train. Dùng **cấu hình cơ sở** (lô {P.BATCH}, seed {P.SEED}), không phải cấu hình chốt.",
              "table": [["Run cơ sở", *(f"{float(fr):.0%} train ({n2['a_lenet'][fr]['n_train']} ảnh)" for fr in fracs)]]
                       + [[base[m], *(m2(m, fr) for fr in fracs)] for m in base],
              "bullets": [f"**N1:** a_lenet (ảnh {run['a_lenet'].split('_s')[1].split('_')[0]}) có {tl['total']} tham số; tính tay từng lớp theo công thức, khớp model.summary() của Keras; "
                          f"riêng lớp kết nối đầy đủ đầu tiên có {fc1}",
                          f"a_vgg16 có {tv['total']} tham số, chỉ {tv['trainable']} được học (phần đầu mới), thân đóng băng",
                          "Code: src/experiments/khoa/cnn.py (N1, N2); tham số: src/params.py (CNN_INPUT_SIZE, CNN_TRAIN)"],
              "why": [("Vì sao N2 không dùng biến thể chốt?", "N2 dùng cấu hình cơ sở, một seed; mục đích là xem xu hướng theo lượng dữ liệu, không dùng để chọn cấu hình.", None)],
              "notes": "Số tham số của a_lenet em tính tay theo công thức từng lớp, khớp với Keras; gần hết nằm ở lớp kết nối đầy đủ đầu tiên. "
                       f"VGG16 có khoảng {tv['total'] / 1e6:.0f} triệu tham số nhưng chỉ khoảng {tv['trainable'] / 1e6:.0f} triệu được học. "
                       "Bảng N2 dùng run cơ sở, một seed. "
                       f"Từ một phần tư lên toàn bộ tập train, a_lenet tăng từ {m2('a_lenet', fracs[0])} lên {m2('a_lenet', fracs[-1])}, "
                       f"a_vgg16 chỉ từ {m2('a_vgg16', fracs[0])} lên {m2('a_vgg16', fracs[-1])}: "
                       "thân đã học trên ImageNet giúp VGG16 cần ít dữ liệu hơn."})

    # ---- L11, L12: ảnh vào × lr (Adam, lô 32), 3 seed
    l11 = {(f"a_lenet, ảnh {k[0]}", k[1]): d for k, d in cells("L11/table_a_lenet.md").items()}
    l12 = {(f"a_vgg16, ảnh {P.CNN_INPUT_SIZE['a_vgg16']}×{P.CNN_INPUT_SIZE['a_vgg16']}", k[0]): d for k, d in cells("L12/table_a_vgg16.md").items()}
    p11, p12 = (next(d for d in g.values() if d["Ghi chú"] == "ĐƯỢC CHỌN") for g in (l11, l12))
    same_lr = [d for (r, c), d in l11.items() if c == p11["Cấu hình"].split(": ")[-1] and d is not p11]
    assert all(mean_of(p11) - mean_of(d) < std_of(p11) for d in same_lr), "chữ viết cho: ảnh 32 và 64 cùng lr kém ô chọn trong 1 ĐLC"
    collapse = [d for (r, c), d in l11.items() if c == "1e-2"]
    assert all("0.1440" in (d["Seed 43"], d["Seed 44"]) for d in collapse), "chữ viết cho: lr 1e-2 có seed chỉ đoán một lớp (0.1440)"
    v_alt = next(d for (r, c), d in l12.items() if c == "1e-4")
    assert mean_of(p12) - mean_of(v_alt) < std_of(p12)
    s.append({"key": "k-cnn-dev", "title": "4.5 CNN: chọn ảnh vào và learning rate (L11, L12)", "stack": True, "tab_h": "0.30\\textheight",
              "src": ["L11/table_a_lenet.md", "L12/table_a_vgg16.md"],
              "lead": f"Macro-F1 val, TB ± ĐLC 3 seed ({', '.join(map(str, P.CNN_SEEDS))}); Adam, lô {P.BATCH}. Ô được chọn in đậm.",
              "table": matrix({**l11, **l12}, list(dict.fromkeys(c for _, c in [*l11, *l12])), "Mô hình", lambda c: f"lr {c}"),
              "bullets": ["**Quy tắc chọn CNN:** ô có TB 3 seed cao nhất trên val. Quy tắc đặt **sau khi đã xem kết quả lưới**, nên có thể lạc quan hơn một quy tắc ghi trước: hạn chế",
                          f"a_lenet: ảnh 128, lr 1e-3 đạt {p11[MEAN]}; ảnh 32 và 64 cùng lr kém trong 1 ĐLC: gần như ngang. lr 1e-2 không ổn định, có seed chỉ đoán một lớp (0.1440)",
                          f"a_vgg16: lr 1e-3 đạt {p12[MEAN]}, ngang lr 1e-4 ({v_alt[MEAN]})",
                          "Code: src/experiments/khoa/grid_cnn.py (L11, L12); tham số: src/params.py (SCRATCH_LRS, CNN_SEEDS)"],
              "why": [("Quy tắc chọn CNN có ghi trước khi chạy không?", "Không. Quy tắc chọn CNN (trung bình 3 seed cao nhất trên val) được đặt sau khi đã xem kết quả lưới, nên lựa chọn CNN có thể lạc quan hơn một quy tắc ghi trước; đây là hạn chế, báo cáo ghi rõ. Test không dùng để chọn.", None),
                      ("Vì sao chạy 3 seed?", f"Một seed dao động mạnh: ảnh 128, lr 1e-2, seed 42 đạt {l11['a_lenet, ảnh 128×128', '1e-2']['Macro-F1 val']} nhưng seed 43, 44 chỉ đoán một lớp.", "L11")],
              "notes": "Em chọn cấu hình CNN trên val, mỗi ô chạy ba seed, lấy ô có trung bình cao nhất. "
                       "Em nói rõ: quy tắc này đặt sau khi đã xem kết quả lưới, nên lựa chọn CNN có thể lạc quan hơn một quy tắc ghi trước; đây là hạn chế. "
                       "Với a_lenet, ảnh 128, learning rate 1e-3 cao nhất, nhưng ảnh 32 và 64 chỉ kém trong một độ lệch chuẩn, thực chất là ngang. "
                       "Learning rate 1e-2 không ổn định. Với a_vgg16, learning rate 1e-3 ngang 1e-4. Hai ô chọn là điểm xuất phát cho lưới tiếp theo."})

    # ---- L13, L14: bộ tối ưu × lô, từ ô chọn của L11, L12; SGD (momentum 0.9) dò lr ×10, ×1, ×0.1
    on = {"adam": "Adam", "sgd": "SGD"}
    opt_mat = lambda g: matrix({(f"{on[k[0]]}, lr {k[1]}", k[2]): d for k, d in g.items()}, list(dict.fromkeys(k[2] for k in g)), "Bộ tối ưu", lambda c: f"lô {c}")
    l13, l14 = cells("L13/table_a_lenet.md"), cells("L14/table_a_vgg16.md")
    p13, p14 = (next(d for d in g.values() if d["Ghi chú"] == "ĐƯỢC CHỌN") for g in (l13, l14))
    b13, b14 = l13["adam", "1e-3", str(P.BATCH)], l14["adam", "1e-3", str(P.BATCH)]     # ô gốc = ô chọn của L11, L12
    assert b13["Run"] == p11["Run"] and b14["Run"] == p12["Run"] and p13["Run"] == run["a_lenet"] and p14["Run"] == run["a_vgg16"]
    t13, t11 = p13[TEST3], p11[TEST3]
    assert float(t13.split(" ±")[0]) < float(t11.split(" ±")[0]), "chữ viết cho: ô chọn của L13 kém ô L11 trên test"
    s.append({"key": "k-lenet-opt", "title": "4.5 LeNet: chọn bộ tối ưu và kích thước lô (L13)", "stack": True, "tab_h": "0.30\\textheight",
              "src": ["L13/table_a_lenet.md", "L11/table_a_lenet.md"],
              "lead": f"Từ ô chọn của L11 (ảnh 128, Adam lr 1e-3, lô {P.BATCH}). Macro-F1 val, TB ± ĐLC 3 seed; SGD dò lr ×10, ×1, ×0.1 như Adam.",
              "table": opt_mat(l13),
              "bullets": [f"**Ô chọn:** SGD lr 1e-3, lô 16: {p13[MEAN]} (ô L11: {b13[MEAN]})",
                          f"**Test, 3 seed (chỉ báo cáo):** ô chọn {t13}, **kém** ô L11 {t11}: chọn theo val không bảo đảm test",
                          "SGD có **momentum 0.9** (ngoài bài giảng): giá trị mặc định, không dò. lr 1e-1 không đưa vào lưới: ở thử nghiệm sơ bộ (LeNet) nó không học được, đa số run đoán một lớp",
                          "Lưới L13, L14 đặt sau khi xem thử nghiệm sơ bộ",
                          "Code: src/experiments/khoa/grid_cnn.py (L13); tham số: src/params.py (OPT_GRID, BATCH_GRID)"],
              "links": [MOMENTUM],
              "why": [("Test kém hơn sao vẫn chọn ô này?", "Test không được dùng để chọn. Nhóm giữ ô theo quy tắc và báo cáo thẳng rằng ô thắng trên val kém ô L11 trên test.", "L13")],
              "notes": "Lưới thứ hai dò bộ tối ưu và kích thước lô. SGD dùng momentum 0.9, nằm ngoài bài giảng; đây là giá trị mặc định, nhóm em không dò. "
                       "Mức learning rate 1e-1 không đưa vào lưới vì ở thử nghiệm sơ bộ với LeNet, nó không học được: đa số run chỉ đoán một lớp. "
                       "Theo quy tắc, ô thắng là SGD learning rate 1e-3, lô 16, cao hơn ô L11 trên val. "
                       f"Nhưng trên test, trung bình ba seed của nó chỉ {t13.split(' ±')[0]}, thấp hơn ô L11 với {t11.split(' ±')[0]}. "
                       "Đây là ví dụ thật: chọn theo val không bảo đảm tốt hơn trên test. Nhóm em vẫn giữ ô theo quy tắc, vì test không dùng để chọn."})
    sgd2 = [d for k, d in l14.items() if k[:2] == ("sgd", "1e-2")]
    lo, hi = min(sgd2, key=mean_of), max(sgd2, key=mean_of)
    nan_b = [k[2] for k, d in l14.items() if d["Loss val TB"] == "nan"]
    assert nan_b == ["16"] and all(k[:2] == ("sgd", "1e-2") for k, d in l14.items() if d["Loss val TB"] == "nan"), "chữ viết cho: loss NaN chỉ ở SGD lr 1e-2 lô 16"
    assert mean_of(p14) - mean_of(b14) < min(std_of(p14), std_of(b14)), "chữ viết cho: ô chọn hơn ô gốc ít hơn 1 ĐLC"
    diff14 = float(f4(mean_of(p14))) - float(f4(mean_of(b14)))
    s.append({"key": "k-vgg16-opt", "title": "4.5 VGG16: chọn bộ tối ưu và kích thước lô (L14)", "stack": True, "tab_h": "0.30\\textheight",
              "src": ["L14/table_a_vgg16.md"],
              "lead": f"Từ ô chọn của L12 (Adam lr 1e-3, lô {P.BATCH}). Macro-F1 val, TB ± ĐLC 3 seed.",
              "table": opt_mat(l14),
              "bullets": [f"**Ô chọn:** Adam lr 1e-3, lô 16: {p14[MEAN]}; ô L12: {b14[MEAN]}. Chênh nhỏ hơn ĐLC: **coi như ngang**",
                          f"SGD lr 1e-2 không học được: TB val {lo[MEAN].split(' ±')[0]}–{hi[MEAN].split(' ±')[0]}; loss val NaN chỉ ở lô 16",
                          "**Giả thuyết, chưa thí nghiệm:** do đặc trưng VGG chưa chuẩn hóa",
                          "Code: src/experiments/khoa/grid_cnn.py (L14); tham số: src/params.py (OPT_GRID, BATCH_GRID)"],
              "notes": f"Với VGG16, ô thắng là Adam, learning rate 1e-3, lô 16. Trung bình ba seed {f4(mean_of(p14))} so với {f4(mean_of(b14))} của ô gốc lô 32: hơn chỉ {diff14:.4f}, nhỏ hơn độ lệch chuẩn, nên em coi là ngang. "
                       "SGD với learning rate 1e-2 không học được, và loss val thành NaN, nhưng chỉ ở lô 16. "
                       "Nhóm em đoán do đặc trưng của VGG chưa được chuẩn hóa; đây chỉ là giả thuyết, chưa có thí nghiệm kiểm."})

    # ---- test: seed 42; 3 seed lấy từ L13, L14 (chỉ báo cáo)
    names = {m: f"{m} ({run[m]})" for m in run}
    seeds14 = j("L14/metrics.json")["a_vgg16"]["test_macro_f1_seeds"]
    assert seeds14[0] == max(seeds14) and abs(seeds14[0] - fin("a_vgg16")["macro_f1"]) < 1e-6, "chữ viết cho: seed 42 của a_vgg16 là seed cao nhất, trùng số final"
    t14 = p14[TEST3]
    pat = {m: P.CNN_TRAIN[m][2] for m in run}
    s.append({"key": "k-test", "title": "4.5 CNN: đánh giá trên test", "stack": True, "tab_h": "0.26\\textheight",
              "src": ["final/a_lenet/metrics.json", "final/a_vgg16/metrics.json", "L13/table_a_lenet.md", "L14/table_a_vgg16.md", "L14/metrics.json"],
              "lead": f"Biến thể đã chốt, seed {P.SEED}; học trên train ({n_tr} ảnh), chấm {n_test('a_lenet')} ảnh test.", "table": test_rows(list(run), names),
              "bullets": [f"**a_vgg16, 3 seed:** {t14}. Seed 42 ({f4(seeds14[0])}) là **seed cao nhất** trong 3 ({', '.join(map(f4, seeds14))})",
                          f"**a_lenet, 3 seed:** {t13}: ba seed gần như bằng nhau",
                          f"Val ({N_VAL} ảnh) chỉ để chọn cấu hình và **dừng sớm** (ngoài bài giảng: ngừng khi macro-F1 val không tăng sau {pat['a_lenet']} / {pat['a_vgg16']} epoch, giữ epoch tốt nhất); "
                          f"mô hình truyền thống học lại trên train + val ({n_tr + N_VAL} ảnh)"],
              "links": [EARLY_STOP],
              "notes": f"Trên test, a_vgg16 đúng {n_test('a_vgg16') - fin('a_vgg16')['n_errors']} ảnh, a_lenet đúng {n_test('a_lenet') - fin('a_lenet')['n_errors']} ảnh, "
                       f"trên {n_test('a_lenet')} ảnh. Hai CNN chỉ học trên train; val chỉ để chọn cấu hình và dừng sớm, còn mô hình truyền thống học lại trên train và val. "
                       "Dừng sớm nằm ngoài bài giảng: ngừng khi macro-F1 val không tăng sau một số epoch. "
                       f"Bảng là seed 42. Với a_vgg16, trung bình ba seed là {t14.split(' ±')[0]}; seed 42 là seed cao nhất, nên số trên bảng hơi lạc quan. "
                       "Với a_lenet, ba seed gần như bằng nhau."})

    # ---- phân tích lỗi: mỗi mô hình một slide
    n_models = len(j("final/summary.json")["models"])
    hcol = f"Số mô hình sai / {n_models}"
    hard = {d["Ảnh"].rsplit("/", 1)[-1].rsplit(".", 1)[0]: d for d in dicts("final/table_hard_images.md")}
    e = errors("a_lenet")
    top = [p for p, n in err_pairs("a_lenet") if n == err_pairs("a_lenet")[0][1]]
    conf = sum(float(r["prob_pred"]) > 0.8 for r in e)
    shown = {r["path"] for r in pick([{**r, "prob_pred": float(r["prob_pred"])} for r in e])}   # 6 ảnh của hình lỗi (error_figs.pick)
    top_cls = Counter(r["true"] for r in e).most_common(1)[0][0]
    assert {err_name(r) for r in e if r["path"] in shown} == {"Bangla_Kola_189", "Bangla_Kola_422", "Sagor_Kola_151", "Sagor_Kola_110", "Champa_Kola_214", "Bangla_Kola_348"}, \
        "dòng mô tả ảnh sai viết cho 6 ảnh hiện tại của errors_a_lenet.png (đã xem hình)"
    s.append({"key": "k-lenet-errors", "title": "4.5 LeNet: phân tích lỗi", "image": F / "errors_a_lenet.png", "ratio": 0.34, "src": ["final/errors.csv"],
              "bullets": [f"**{len(e)} ảnh sai**; nhiều nhất: " + ", ".join(f"{p} {n}" for p, n in err_pairs("a_lenet")[:2]),
                          "Ảnh bị từ 3 mô hình trở lên đoán sai: " + (", ".join(f"{n} ({hard[n][hcol]}/{n_models})" for n in map(err_name, e) if n in hard and int(hard[n][hcol]) >= 3) or "không có"),
                          "Trong hình: nhiều quả chín, vỏ đầy vết thâm đen; Champa_Kola_214 vỏ còn xanh; Bangla_Kola_348 nhỏ, vàng tươi",
                          f"Sai mà tự tin: {conf}/{len(e)} ảnh có xác suất của lớp đoán sai trên 0.8"],
              "notes": f"a_lenet sai {len(e)} ảnh, nhiều nhất là cặp {' và '.join(p.replace('→', 'bị đoán thành') for p in top)}, và lỗi dồn vào lớp {top_cls}. "
                       f"Có {conf} ảnh sai với xác suất trên 0.8, tức mô hình sai mà vẫn tự tin. "
                       "Trong sáu ảnh của hình, nhiều quả đã chín, vỏ đầy vết thâm đen, nên màu vỏ không còn đặc trưng cho giống; "
                       "có ảnh Champa vỏ còn xanh, và một quả Bangla nhỏ, vàng tươi. Đủ mọi ảnh sai có ở phụ lục."})
    line = lambda r: f"{err_name(r)}: {r['true'].split()[0]} → {r['pred'].split()[0]} ({f4(float(r['prob_pred']))})"
    share = lambda e: "; ".join(f"{err_name(r)} ({hard[err_name(r)][hcol]}/{n_models})" for r in e if err_name(r) in hard) or "không có"
    e = errors("a_vgg16"); lo_p, hi_p = (f(float(r["prob_pred"]) for r in e) for f in (min, max))
    assert {err_name(r) for r in e} == {"Sabri_Kola_5", "Bangla_Kola_348"} and any(err_name(r) == "Bangla_Kola_348" and r["pred"] == "Sabri Kola" for r in errors("a_lenet")), \
        "dòng mô tả ảnh sai viết cho 2 ảnh hiện tại của errors_a_vgg16.png (đã xem hình)"
    s.append({"key": "k-vgg16-errors", "title": "4.5 VGG16: phân tích lỗi", "image": F / "errors_a_vgg16.png", "ratio": 0.34, "src": ["final/errors.csv"],
              "bullets": [f"**{len(e)} ảnh sai**: " + "; ".join(map(line, e)),
                          f"Xác suất của lớp đoán sai: từ {f4(lo_p)} đến {f4(hi_p)}",
                          f"Ảnh cũng bị mô hình khác đoán sai: {share(e)}",
                          "Sabri_Kola_5: quả to, vỏ nhiều mảng đen; Bangla_Kola_348: quả nhỏ, vàng tươi, ít đốm (a_lenet cũng đoán thành Sabri)"],
              "notes": f"VGG16 sai {len(e)} ảnh, thuộc lớp " + ", ".join(sorted({r["true"].split()[0] for r in e})) + ". "
                       f"Xác suất của lớp đoán sai từ {f4(lo_p)} đến {f4(hi_p)}. "
                       f"{'Cả' if (nh := sum(err_name(r) in hard for r in e)) == len(e) else 'Trong đó'} {nh} ảnh cũng bị mô hình khác đoán sai, tức đây là ảnh khó với nhiều cách tiếp cận, không riêng CNN. "
                       "Ảnh Sabri có quả to, vỏ nhiều mảng đen, không giống quả Sabri thường gặp; ảnh Bangla là quả nhỏ, vàng tươi, ít đốm, và LeNet cũng đoán nó thành Sabri."})

    # ---- N7, L9: đặc trưng thủ công so với embedding CNN (N7 dùng Hist HSV, không phải CCV đã chốt)
    n7 = j("N7/metrics.json")
    rows7 = dicts("N7/table.md")
    assert rows7[0]["Đặc trưng"].startswith("Hist HSV"), "chữ viết cho: đặc trưng màu của N7 là Hist HSV"
    l9 = rule_row("L9")
    v7 = lambda name, c: f4(n7[f"{name}|{c}"]["macro_f1"])
    emb0, emb1, fus = (rows7[i]["Đặc trưng"] for i in (3, 4, 2))
    s.append({"key": "k-embedding", "title": "4.5 Đặc trưng thủ công so với embedding của CNN (N7, L9)", "stack": True, "tab_h": "0.34\\textheight",
              "src": ["N7/metrics.json", "L9/table_rule.md"],
              "lead": f"N7: học trên train ({n_tr} ảnh), macro-F1 val ({N_VAL} ảnh). Màu dùng Hist HSV, không phải CCV đã chốt.",
              "table": [["Đặc trưng", "Loại", "Số chiều", "KNN (k=5)", "LogReg"]]
                       + [[d["Đặc trưng"], d["Loại"], d["Số chiều"], v7(d["Đặc trưng"], "knn"), v7(d["Đặc trưng"], "logreg")] for d in rows7],
              "bullets": [f"**L9:** embedding VGG16 ImageNet × lưới bộ phân lớp của L1, 5-fold CV train + val: tốt nhất {l9['CV mới']} ({l9['Cấu hình mới tốt nhất'].split(' + ')[-1]}), "
                          f"trad_fusion {l9['CV đã chốt']} → **{l9['Quyết định']}**",
                          "Quy tắc ghi trước khi chạy: chỉ thay khi hơn quá 1 ĐLC CV",
                          "Code: src/experiments/khoa/cnn.py (N7), src/experiments/khoa/grid_cnn.py (L9); tham số: src/params.py (EMBEDDINGS)"],
              "notes": "Em so feature vector thủ công với embedding của CNN, dùng KNN và Logistic Regression. "
                       "Embedding VGG16 ImageNet, chưa học trên chuối, kém Hist H-S ghép HOG. Embedding của a_vgg16 sau khi học trên chuối cũng không hơn đặc trưng ghép. "
                       "Lưới L9 thử embedding VGG16 với cả lưới bộ phân lớp, chấm bằng cross-validation: "
                       f"tốt nhất {l9['CV mới'].split(' ±')[0]}, thấp hơn cấu hình đã chốt, nên giữ nguyên. Trên bộ dữ liệu này, đặc trưng thủ công đủ tốt."})

    # ---- N8: độ bền (một số phép biến đổi; bảng đủ ở results/N8/table.md)
    n8 = j("N8/metrics.json")
    heads = list(dicts("N8/table.md")[0])[1:]                     # tên cột của bảng, cùng thứ tự với khóa phép biến đổi trong metrics.json
    assert len(heads) == len(next(iter(n8.values())))
    cond = dict(zip(next(iter(n8.values())), heads))
    show = ["clean", "shuffle4", "v0.6", "gray", "noise20", "occlude25", "rot30"]
    inv = {v: k for k, v in run.items()}
    short = lambda name: inv.get(name.split(": ", 1)[1], name.split(": ", 1)[1])
    g8 = lambda who, c: f4(next(v for k, v in n8.items() if short(k).startswith(who))[c]["macro_f1"])
    s.append({"key": "k-robust", "title": "4.5 Độ bền khi ảnh bị biến đổi (N8)", "stack": True, "tab_h": "0.36\\textheight", "src": ["N8/metrics.json"],
              "lead": "Mô hình học trên ảnh train sạch; macro-F1 val khi ảnh chấm bị biến đổi (7 / 13 phép, bảng đủ: results/N8/table.md).",
              "table": [["Mô hình", *(cond[c] for c in show)]] + [[short(k), *(f4(v[c]["macro_f1"]) for c in show)] for k, v in n8.items()],
              "bullets": [f"Nhiễu σ=20: CNN gần như không đổi (a_lenet {g8('a_lenet', 'noise20')}), mô hình ghép còn {g8('Hist H-S', 'noise20')}",
                          f"Đặc trưng màu sụp khi tối đi (CCV, V×0.6: {g8('CCV', 'v0.6')}) hoặc ảnh xám ({g8('CCV', 'gray')})",
                          f"Xáo trộn 4×4 làm CNN sụp (a_vgg16 {g8('a_vgg16', 'shuffle4')}), CCV gần như không đổi ({g8('CCV', 'shuffle4')}): histogram màu bỏ vị trí",
                          "Code: src/experiments/khoa/cnn.py (N8)"],
              "notes": "Em biến đổi ảnh val rồi cho các mô hình đã học trên ảnh sạch chấm lại. Mỗi loại mô hình hỏng ở chỗ khác nhau. "
                       "Thêm nhiễu mạnh, CNN gần như không đổi, còn mô hình ghép tụt rất sâu. "
                       "Ảnh tối đi hoặc thành ảnh xám, đặc trưng màu sụp. "
                       "Ngược lại, xáo trộn các mảnh 4 nhân 4 làm CNN sụp, trong khi CCV gần như không đổi vì histogram màu không giữ vị trí. "
                       f"Che một phần tư ảnh, a_lenet còn {g8('a_lenet', 'occlude25')}."})

    # ---- S2CNN (val) và Grad-CAM (ngoài bài giảng, 1 slide; hình của a_lenet)
    cnn = j("S2/cnn_metrics.json")
    areas = ("Toàn ảnh", "Chỉ vùng chuối", "Chỉ vùng nền")
    bg = {m: f4(cnn[f"{run[m]}|Chỉ vùng nền"]["macro_f1"]) for m in run}
    s.append({"key": "k-gradcam-bg", "title": "4.5 CNN dựa vào quả hay vào nền (S2CNN, Grad-CAM)", "image": gradcam_fig("gradcam_sabri_xoa_qua", "sabri_kola", erase=True),
              "ratio": 0.46, "img_h": "0.44\\textheight", "tab_h": "0.30\\textheight", "src": ["S2/cnn_metrics.json"],
              "table": [["Macro-F1 val", *areas]] + [[m, *(f4(cnn[f"{run[m]}|{a}"]["macro_f1"]) for a in areas)] for m in run],
              "bullets": [f"**S2CNN, val ({N_VAL} ảnh), bỏ nền hoặc xóa quả** (inpainting Telea {ref('Telea')}, ngoài bài giảng)**:** a_vgg16 chỉ nhìn nền vẫn đạt {bg['a_vgg16']}: **dựa nhiều vào nền**; a_lenet chỉ đạt {bg['a_lenet']}",
                          "**Grad-CAM (ngoài bài giảng):** vùng ảnh ảnh hưởng lớn tới điểm của lớp dự đoán; dùng ở demo và slide này",
                          "Hình (a_lenet, ảnh Sabri của demo): vùng ảnh hưởng lớn nằm ở nền, quả gần như không sáng; lấp quả vẫn đoán Sabri. "
                          "**Chưa giải thích được**; một ảnh không đại diện cho cả tập"],
              "links": [("Selvaraju và cộng sự (2017), Grad-CAM", "https://arxiv.org/abs/1610.02391")],
              "notes": "Câu hỏi cuối: CNN dựa vào quả hay vào nền. Em bỏ nền, hoặc xóa quả bằng inpainting Telea, một kỹ thuật ngoài bài giảng, trên mọi ảnh val rồi cho mô hình chấm lại. "
                       f"a_vgg16 chỉ nhìn nền vẫn đạt {bg['a_vgg16']}, tức dựa nhiều vào nền; a_lenet chỉ đạt {bg['a_lenet']}. "
                       "Grad-CAM nằm ngoài bài giảng: từ gradient ở lớp tích chập cuối, nó cho bản đồ nhiệt vùng ảnh ảnh hưởng lớn tới điểm của lớp dự đoán. "
                       "Trên ảnh Sabri này, vùng đó của a_lenet nằm ở nền, quả gần như không sáng, và lấp quả vẫn đoán Sabri. "
                       "Điều này chưa khớp với bảng; nhóm em chưa giải thích được, và một ảnh không đại diện cho cả tập."})
    for x in s:
        x.update(who=ME)
    return s

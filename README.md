# Nhận diện giống chuối từ ảnh: Đồ án CS231

Nhận diện 4 giống chuối Bangladesh (Bangla Kola, Champa Kola, Sabri Kola, Sagor Kola) từ ảnh. Đồ án thử tất cả các phương pháp đã học trong môn: đặc trưng màu, đặc trưng cạnh, HOG, KNN, bộ phân lớp tuyến tính, CNN (hướng theo bài giảng và hướng fine-tune mạng lớn hơn), xử lý mất cân bằng dữ liệu và phân đoạn tách nền. Các phương pháp được so sánh qua 31 thí nghiệm kiểm chứng và một lưới đầy đủ mọi tổ hợp cấu hình (L1-L3), để mỗi lựa chọn chính đều có số liệu so với phương án thay thế.

- **Input:** ảnh chụp chuối. **Output:** giống chuối dự đoán và xác suất từng lớp.
- Kế hoạch thực nghiệm: [docs/ke-hoach-thuc-nghiem.md](docs/ke-hoach-thuc-nghiem.md)
- Nhật ký thực nghiệm (đã làm gì, vì sao, bằng chứng): [docs/nhat-ky-thuc-nghiem.md](docs/nhat-ky-thuc-nghiem.md)
- Báo cáo: [report/report.pdf](report/report.pdf) (LaTeX, template UIT: [report/latex/](report/latex/); bản [.docx](report/report.docx), [.md](report/report.md)) · Slide Beamer style UIT: [slides/bao-cao-do-an.pdf](slides/bao-cao-do-an.pdf) ([.tex](slides/bao-cao-do-an.tex), [bản kèm lời thuyết trình](slides/bao-cao-do-an-ghi-chu.pdf), [.pptx](slides/bao-cao-do-an.pptx)) · Kịch bản thuyết trình và câu hỏi dự trù: [docs/kich-ban-thuyet-trinh.md](docs/kich-ban-thuyet-trinh.md) · Hỏi đáp chi tiết: [docs/hoi-dap-bao-ve.md](docs/hoi-dap-bao-ve.md)
- Tổng hợp mọi kết quả: [results/summary.md](results/summary.md), [results/summary.csv](results/summary.csv)

## Kết quả chính

Đánh giá cuối trên tập test (371 ảnh, không dùng để chọn cấu hình; các lần chấm thêm để kiểm chứng quy trình ghi ở mục 6.3 của báo cáo). Nhóm truyền thống học trên train+val và chọn siêu tham số bằng 5-fold CV; CNN học trên train và chọn theo val. Nguồn: [results/final/table.md](results/final/table.md).

<!-- T:results/final/table.md -->
| Nhóm | Mô hình | Macro-F1 test | KTC 95% (bootstrap) | Accuracy test | Số ảnh sai / 371 | Recall thấp nhất | Macro-F1 lúc chọn (5-fold CV hoặc val) |
|---|---|---|---|---|---|---|---|
| Truyền thống (màu) | Hist HSV (8,8,8) + LogReg C=0.1 | 0.9941 | [0.9844; 1.0000] | 0.9946 | 2 | 0.9851 (Bangla) | 0.9913 ± 0.0051 |
| Truyền thống (cạnh) | Cạnh Roberts + KNN k=1, Manhattan, ưu tiên điểm gần | 0.9641 | [0.9437; 0.9824] | 0.9677 | 12 | 0.8846 (Sagor) | 0.9550 ± 0.0147 |
| Truyền thống (HOG) | HOG 64×128 + LogReg C=0.1 | 0.9899 | [0.9765; 1.0000] | 0.9919 | 3 | 0.9851 (Bangla) | 0.9861 ± 0.0069 |
| Truyền thống (ghép) | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 1.0000 | [1.0000; 1.0000] | 1.0000 | 0 | 1.0000 (Bangla) | 0.9964 ± 0.0031 |
| CNN hướng A | a_lenet (biến thể: a_lenet_s128_aug) | 0.9774 | [0.9588; 0.9927] | 0.9811 | 7 | 0.9403 (Bangla) | 0.9802 |
| CNN hướng A | a_dropout (biến thể: a_dropout_nodrop_aug) | 0.9843 | [0.9690; 0.9966] | 0.9865 | 5 | 0.9552 (Bangla) | 0.9739 |
| CNN hướng A | a_vgg16 (biến thể: a_vgg16_lr1e-2) | 0.9836 | [0.9676; 0.9966] | 0.9865 | 5 | 0.9552 (Bangla) | 0.9907 |
| CNN hướng B | b_mobilenetv3 (biến thể: b_mobilenetv3_lr1e-4) | 1.0000 | [1.0000; 1.0000] | 1.0000 | 0 | 1.0000 (Bangla) | 1.0000 |
| CNN hướng B | b_resnet50 (biến thể: b_resnet50_lr1e-4_noaug) | 0.9968 | [0.9892; 1.0000] | 0.9973 | 1 | 0.9870 (Sabri) | 1.0000 |
<!-- /T -->

- Mô hình tốt nhất của nhóm truyền thống: **Hist H-S + HOG + Logistic Regression**. Hướng A: **`a_vgg16`** (cao nhất theo val; trên test ngang `a_dropout`, cùng sai 5 ảnh). Hướng B: **`b_mobilenetv3`** (4.3 MB, khoảng 12.5 ms/ảnh trên CPU).
- **Lưu ý quan trọng (thí nghiệm S2):** bộ dữ liệu có thiên lệch theo bối cảnh chụp. Chỉ dùng 4 góc ảnh 64×64, hầu như không chứa quả chuối, HOG + LogReg vẫn đạt macro-F1 0.968 (5-fold CV). Con số gần 100% là độ chính xác trên bộ dữ liệu này, không phải trong điều kiện chụp bất kỳ. Xem [results/S2/](results/S2/) và mục 5.10 của báo cáo.

## Lưới đầy đủ: các lựa chọn chính đều so với mọi phương án thay thế (L1-L3)

Mỗi cấu hình đã chốt được đặt cạnh mọi tổ hợp thay thế (mục 13 của kế hoạch, mục 5.15 của báo cáo, nhật ký bước 18). Code: `src/experiments/chung/grid.py` (phần dùng chung, gộp L1, bảng L2 tổng), `src/experiments/quocduy/color_grid.py`, `src/experiments/thaiduy/grid.py` (L1 theo họ, L3); chạy lại: `python -m src.run L1-QD L1-TD L1 L3 L2-QD L2-K L2` (L3 đọc `results/L1/records/` nên chỉ cần chạy sau L1-QD và L1-TD, không phải đợi bước gộp L1).

- **L1** ([results/L1/](results/L1/)): 41 bộ đặc trưng (11 đặc trưng đơn, 30 cặp ghép màu × hình dạng) × mọi cấu hình KNN, Logistic Regression, Linear SVM, chấm bằng 5-fold CV. Bảng so từng cặp phương án của một yếu tố khi mọi yếu tố khác giữ nguyên:

<!-- T:results/L1/table_factors.md -->
| Yếu tố | Phương án A | Phương án B | Số cặp cấu hình | Chênh macro-F1 trung bình (A - B) | A tốt hơn | Bằng nhau | B tốt hơn |
|---|---|---|---|---|---|---|---|
| Cách bình chọn KNN | ưu tiên điểm gần | bình chọn số đông | 785 | +0.0022 | 78.1% | 20.4% | 1.5% |
| Độ đo KNN (z-score) | Manhattan | Euclidean | 710 | +0.0230 | 92.1% | 0.0% | 7.9% |
| Chuẩn hóa cho KNN, đặc trưng histogram | Hellinger | z-score + Euclidean | 40 | +0.0072 | 97.5% | 0.0% | 2.5% |
| Chuẩn hóa cho KNN, đặc trưng đơn | vector đơn vị | z-score | 110 | -0.0253 | 14.5% | 0.0% | 85.5% |
| Cách ghép, KNN | chuẩn hóa từng phần | z-score chung | 600 | +0.0196 | 85.0% | 13.3% | 1.7% |
| Cách ghép, LogReg | chuẩn hóa từng phần | z-score chung | 150 | -0.0554 | 40.7% | 0.0% | 59.3% |
| Cách ghép, Linear SVM | chuẩn hóa từng phần | z-score chung | 150 | -0.0640 | 44.7% | 0.0% | 55.3% |
| Số láng giềng k=3 so với k=1 | k=3 | k=1 | 314 | -0.0049 | 10.2% | 0.0% | 89.8% |
| Số láng giềng k=5 so với k=1 | k=5 | k=1 | 314 | -0.0105 | 3.8% | 0.0% | 96.2% |
| Số láng giềng k=7 so với k=1 | k=7 | k=1 | 314 | -0.0156 | 3.2% | 0.0% | 96.8% |
| Số láng giềng k=9 so với k=1 | k=9 | k=1 | 314 | -0.0213 | 2.5% | 0.0% | 97.5% |
<!-- /T -->

- **L2** ([results/L2/](results/L2/)): lưới giai thừa của từng CNN (kích thước ảnh, Dropout, tăng cường ảnh, learning rate), chọn theo val:

<!-- T:results/L2/table.md -->
| Mô hình | Cấu hình | Run | Macro-F1 val | Accuracy val | Accuracy train | Loss val | Epoch chọn / tổng | Macro-F1 test | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|
| a_lenet | Ảnh vào: 32×32, Tăng cường: không | a_lenet_s32 | 0.9543 | 0.9596 | 0.9838 | 0.1371 | 20 / 30 |  |  |
| a_lenet | Ảnh vào: 32×32, Tăng cường: có | a_lenet_s32_aug | 0.9600 | 0.9650 | 0.9618 | 0.1409 | 23 / 33 |  |  |
| a_lenet | Ảnh vào: 64×64, Tăng cường: không | a_lenet | 0.9735 | 0.9784 | 1.0000 | 0.1572 | 40 / 50 | 0.9777 (7 ảnh sai) | đã chốt ở bước 4-5 |
| a_lenet | Ảnh vào: 64×64, Tăng cường: có | a_lenet_aug | 0.9653 | 0.9730 | 0.9803 | 0.1011 | 9 / 19 |  |  |
| a_lenet | Ảnh vào: 128×128, Tăng cường: không | a_lenet_s128 | 0.9562 | 0.9623 | 1.0000 | 0.1840 | 13 / 23 |  |  |
| a_lenet | Ảnh vào: 128×128, Tăng cường: có | a_lenet_s128_aug | 0.9802 | 0.9838 | 0.9867 | 0.0484 | 25 / 35 | 0.9774 (7 ảnh sai) | cao nhất trên val |
| a_dropout | Dropout(0.5): có, Tăng cường: không | a_dropout | 0.9399 | 0.9461 | 0.9994 | 0.3532 | 25 / 40 |  |  |
| a_dropout | Dropout(0.5): có, Tăng cường: có | a_dropout_aug | 0.9480 | 0.9542 | 0.9670 | 0.1286 | 25 / 40 | 0.9419 (21 ảnh sai) | đã chốt ở bước 4-5 |
| a_dropout | Dropout(0.5): không, Tăng cường: không | a_dropout_nodrop | 0.9512 | 0.9569 | 1.0000 | 0.3368 | 33 / 40 |  |  |
| a_dropout | Dropout(0.5): không, Tăng cường: có | a_dropout_nodrop_aug | 0.9739 | 0.9784 | 0.9867 | 0.0941 | 18 / 40 | 0.9843 (5 ảnh sai) | cao nhất trên val |
| a_vgg16 | Learning rate: 1e-2 | a_vgg16_lr1e-2 | 0.9907 | 0.9919 | 0.9977 | 0.1030 | 6 / 14 | 0.9836 (5 ảnh sai) | cao nhất trên val |
| a_vgg16 | Learning rate: 1e-3 | a_vgg16_lr1e-3 | 0.9895 | 0.9919 | 0.9994 | 0.1303 | 16 / 24 | 0.9861 (4 ảnh sai) | đã chốt ở bước 4-5 |
| a_vgg16 | Learning rate: 1e-4 | a_vgg16 | 0.9835 | 0.9865 | 1.0000 | 0.1181 | 7 / 15 |  |  |
| a_vgg16 | Learning rate: 1e-5 | a_vgg16_lr1e-5 | 0.9413 | 0.9488 | 1.0000 | 0.3386 | 11 / 19 |  |  |
| b_mobilenetv3 | Learning rate (giai đoạn 2): 1e-3, Tăng cường: có | b_mobilenetv3_lr1e-3 | 0.9933 | 0.9946 | 0.9983 | 0.0184 | 4 / 9 |  |  |
| b_mobilenetv3 | Learning rate (giai đoạn 2): 1e-3, Tăng cường: không | b_mobilenetv3_lr1e-3_noaug | 0.9930 | 0.9946 | 0.9983 | 0.0191 | 2 / 7 |  |  |
| b_mobilenetv3 | Learning rate (giai đoạn 2): 1e-4, Tăng cường: có | b_mobilenetv3_lr1e-4 | 1.0000 | 1.0000 | 1.0000 | 0.0045 | 7 / 12 | 1.0000 (0 ảnh sai) | cao nhất trên val; đã chốt ở bước 4-5 |
| b_mobilenetv3 | Learning rate (giai đoạn 2): 1e-4, Tăng cường: không | b_mobilenetv3_lr1e-4_noaug | 1.0000 | 1.0000 | 0.9977 | 0.0140 | 1 / 6 |  |  |
| b_mobilenetv3 | Learning rate (giai đoạn 2): 1e-5, Tăng cường: có | b_mobilenetv3 | 0.9930 | 0.9946 | 0.9965 | 0.0203 | 12 / 17 |  |  |
| b_mobilenetv3 | Learning rate (giai đoạn 2): 1e-5, Tăng cường: không | b_mobilenetv3_noaug | 0.9965 | 0.9973 | 0.9988 | 0.0218 | 4 / 9 |  |  |
| b_resnet50 | Learning rate (giai đoạn 2): 1e-4, Tăng cường: có | b_resnet50_lr1e-4 | 1.0000 | 1.0000 | 0.9988 | 0.0047 | 4 / 9 |  |  |
| b_resnet50 | Learning rate (giai đoạn 2): 1e-4, Tăng cường: không | b_resnet50_lr1e-4_noaug | 1.0000 | 1.0000 | 1.0000 | 0.0002 | 5 / 10 | 0.9968 (1 ảnh sai) | cao nhất trên val |
| b_resnet50 | Learning rate (giai đoạn 2): 1e-5, Tăng cường: có | b_resnet50 | 0.9976 | 0.9973 | 1.0000 | 0.0140 | 3 / 8 | 0.9965 (1 ảnh sai) | đã chốt ở bước 4-5 |
| b_resnet50 | Learning rate (giai đoạn 2): 1e-5, Tăng cường: không | b_resnet50_noaug | 1.0000 | 1.0000 | 1.0000 | 0.0073 | 1 / 6 |  |  |
<!-- /T -->

- **L3** ([results/L3/](results/L3/)): chọn cấu hình theo CV hay theo test. Tập test ở đây chỉ dùng để kiểm chứng quy trình, các cấu hình đã chốt vẫn chọn theo CV.

<!-- T:results/L3/table.md -->
| Nhóm | Số cấu hình | Chọn theo CV | CV của nó | Test của nó | Chọn theo test | CV | Test | Mức lạc quan (test chọn theo test - test chọn theo CV) | Số cấu hình có test cao hơn cấu hình chọn theo CV | Tương quan hạng CV và test (Spearman) |
|---|---|---|---|---|---|---|---|---|---|---|
| màu | 270 | Hist HSV + LogReg C=0.1 | 0.9913 | 0.9941 | Hist H-S + KNN k=1, Euclidean, bình chọn số đông | 0.9835 | 0.9976 | +0.0035 | 6 | 0.7873 |
| cạnh | 160 | Cạnh Roberts + KNN k=1, Manhattan, bình chọn số đông | 0.9550 | 0.9641 | Cạnh Laplacian + KNN k=1, Manhattan, bình chọn số đông | 0.9406 | 0.9731 | +0.0090 | 7 | 0.9535 |
| HOG | 50 | HOG + LogReg C=0.1 | 0.9861 | 0.9899 | HOG + LogReg C=0.01 | 0.9841 | 0.9933 | +0.0035 | 6 | 0.8704 |
| ghép | 1800 | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 0.9964 | 1.0000 | Hist RGB + HOG + LogReg C=10, chuẩn hóa từng phần | 0.9935 | 1.0000 | +0.0000 | 0 | 0.9345 |
| tất cả | 2280 | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 0.9964 | 1.0000 | Hist RGB + HOG + LogReg C=10, chuẩn hóa từng phần | 0.9935 | 1.0000 | +0.0000 | 0 | 0.9302 |
<!-- /T -->

## Phần mở rộng: ba nhánh so sánh độc lập với pipeline gốc

Ba nhánh, mỗi nhánh đổi một thứ so với pipeline gốc (G), cùng chấm trên 371 ảnh test gốc và trên **bộ kiểm tra khó** (6 phiên bản biến đổi của tập test: nền hoán đổi, V×0.6, V×1.4, nhiễu, xoay, che 25%; **điểm bền** là trung bình macro-F1 trên 6 phiên bản). Chi tiết: mục 12 của kế hoạch, mục 5.13 của báo cáo, nhật ký bước 10-14.

- **X: xử lý dữ liệu do nhóm thiết kế** (làm sạch, tiền xử lý, tăng cường): [results/E1_xu_ly/](results/E1_xu_ly/). X-a: nền phẳng + tăng cường hình học/quang học; X-b: tăng cường có thay nền ngẫu nhiên, không đổi ảnh lúc dự đoán.
- **T: bản Augmented của tác giả bộ dữ liệu** (7413 ảnh, chia theo ảnh gốc để không rò rỉ): [results/E2_aug_tac_gia/](results/E2_aug_tac_gia/).
- **B: phương pháp của bài báo** (Ergün 2025: đặc trưng pretrained + SVM): [results/E3_bai_bao/](results/E3_bai_bao/). B1: CNN làm bộ rút đặc trưng (trong phạm vi môn học); B2: ViT như bài báo.

Cấu hình đại diện của mỗi nhánh (nguồn: [results/so_sanh_nhanh/table_stress.md](results/so_sanh_nhanh/table_stress.md)):

<!-- T:results/so_sanh_nhanh/table_stress.md -->
| Nhánh | Cấu hình đại diện | Ảnh gốc | Nền hoán đổi | V×0.6 | V×1.4 | Nhiễu σ=10 | Xoay +30° | Che 25% | Điểm bền |
|---|---|---|---|---|---|---|---|---|---|
| G: pipeline gốc | b_mobilenetv3 | 1.0000 | 0.7939 | 0.9194 | 0.8904 | 0.9890 | 1.0000 | 0.6588 | 0.8753 |
| X-a: xử lý dữ liệu, tiền xử lý lúc suy luận | b_mobilenetv3 | 0.9951 | 0.9951 | 0.9426 | 0.9154 | 0.9879 | 0.9976 | 0.4497 | 0.8814 |
| X-b: xử lý dữ liệu, tăng cường có thay nền | b_mobilenetv3 | 1.0000 | 0.9751 | 0.9537 | 0.9349 | 0.9949 | 1.0000 | 0.4411 | 0.8833 |
| T: Augmented của tác giả (không rò rỉ) | b_mobilenetv3 | 0.9976 | 0.8673 | 0.9543 | 0.9042 | 0.9931 | 1.0000 | 0.7359 | 0.9091 |
| B1: bài báo, trong phạm vi môn học (CNN + bộ phân lớp) | MobileNetV3-Small + SVM tuyến tính | 0.9930 | 0.7421 | 0.9653 | 0.8563 | 0.8966 | 0.9813 | 0.5745 | 0.8360 |
| B2: bài báo, đúng phương pháp (ViT + SVM) | ViT-B/16 + SVM | 0.9968 | 0.8571 | 0.9896 | 0.9776 | 0.9861 | 0.9784 | 0.7281 | 0.9195 |
<!-- /T -->

- Trên ảnh gốc, không nhánh nào hơn pipeline gốc (0-2 ảnh sai trên 371). Khác biệt nằm ở bộ kiểm tra khó: nhánh X gần như xóa được sự phụ thuộc vào nền; nhánh T bền đều hơn một chút; ViT + SVM của bài báo bền nhất nhưng nặng và nằm ngoài môn học.
- Tái hiện kết quả bài báo: ViT + SVM đạt 99.49% theo giao thức của bài báo (công bố: 99.70%); khi giữ các file cùng ảnh gốc trong một fold còn 99.20% ([results/E3_bai_bao/table_protocols.md](results/E3_bai_bao/table_protocols.md)).
- Hạn chế đo được thêm: mỗi quả được chụp nhiều mặt và cách chia ngẫu nhiên không tách theo quả, nên các con số chia ngẫu nhiên lạc quan khoảng 0.02 đến 0.07 so với chia theo khối ảnh liên tiếp ([results/E1_xu_ly/table_blocked_cv.md](results/E1_xu_ly/table_blocked_cv.md)).

## Tải repo

```bash
git clone https://github.com/Rod-HD/banana-classification.git
```

Bản clone đầy đủ tải khoảng 2.1 GB (khoảng 4.3 GB trên đĩa), phần lớn là trọng số CNN trong `checkpoints/`. Nếu chỉ cần code, kết quả, báo cáo, slide và mô hình demo (khoảng 120 MB), clone không kèm `checkpoints/` và `data/aug_author/`:

```bash
git clone --filter=blob:none --sparse https://github.com/Rod-HD/banana-classification.git
```

```bash
cd banana-classification
```

```bash
git sparse-checkout set --no-cone '/*' '!/checkpoints/' '!/data/aug_author/'
```

Với bản clone gọn, demo và mọi kết quả vẫn dùng được; muốn chạy lại các bước có CNN thì cần `checkpoints/` (hoặc huấn luyện lại bằng `RETRAIN=1`).

## Cài đặt

Cần Python 3.13 và kết nối mạng (lần đầu chạy, Keras và torchvision tải trọng số ImageNet của VGG16, ResNet50, MobileNetV3, SqueezeNet, ViT-B/16). Máy chỉ cần CPU. `torch` và `torchvision` (trong `requirements.txt`) là tùy chọn: chỉ nhánh B (bước 12, mã `E3_bai_bao`) cần, bỏ hai dòng đó khi cài nếu không chạy lại nhánh B. `pymupdf` chỉ dùng cho `tests.test_slides`. Slide Beamer và báo cáo PDF cần `pdflatex` (TeX Live hoặc TinyTeX có gói `vntex`); báo cáo cần thêm `pandoc`. Hai công cụ được tìm trên PATH, rồi ở `D:\Programs\TinyTeX\bin\windows` và `D:\Programs\pandoc`; script cài đặt trên Linux thử cài bằng `apt-get`. Nếu không có thì bước dựng slide chỉ sinh file `.tex` và `.pptx`, bước dựng báo cáo bỏ qua file PDF.

```bash
bash scripts/setup_env.sh
```

Trên Windows (PowerShell), cài vào `.venv` của project bằng [uv](https://docs.astral.sh/uv/) và bật UTF-8 cho Python trước khi chạy bất kỳ lệnh nào của repo (code ghi file tiếng Việt):

```powershell
uv venv .venv --python 3.13; uv pip install --python .venv\Scripts\python.exe -r requirements.txt
$env:PYTHONUTF8 = "1"; .venv\Scripts\Activate.ps1
```

Các script `.sh` chạy bằng Git Bash sau khi đã kích hoạt `.venv` (`source .venv/Scripts/activate; export PYTHONUTF8=1`). TensorFlow trên Windows chỉ chạy CPU.

Báo cáo PDF dựng bằng LaTeX theo template UIT: cần `pdflatex` (TinyTeX hoặc TeX Live có gói `vntex`) và `pandoc`; `python -m src.reporting.build_latex` tự tìm hai công cụ này trên PATH, hoặc ở `D:\Programs\TinyTeX\bin\windows` và `D:\Programs\pandoc`.

Lệnh `setup_env.sh` cài đúng các phiên bản trong `requirements.txt`, tức các phiên bản đã dùng để sinh `results/` (`results/environment*.txt`: `environment.txt` của bước chung, `environment_<người>.txt` do `python -m src.run --who <người>` ghi trên máy của từng thành viên). Ảnh gốc đã có sẵn trong `data/raw/`. Để tải lại từ nguồn và kiểm tra mã băm:

```bash
bash scripts/download_data.sh
```

## Những gì có sẵn trong repo (không cần chạy lại)

| Thứ có sẵn | Vị trí | Ghi chú |
|---|---|---|
| Kết quả mọi thí nghiệm | `results/` | bảng, hình, `metrics.json` của từng thí nghiệm |
| Trọng số của 65 lần huấn luyện CNN | `checkpoints/<run>/best.keras` | kiến trúc + trọng số tốt nhất theo macro-F1 trên val; `state.json` là lịch sử huấn luyện |
| Mô hình cho demo | `models/` | chạy `python app/app.py` được ngay |
| Bản Augmented của tác giả | `data/aug_author/` | 7413 ảnh, dùng ở bước 11-12 |
| Log của lần chạy đã sinh ra `results/` | `logs/` | |
| Báo cáo, slide, kịch bản thuyết trình, nhật ký, hỏi đáp | `report/`, `slides/`, `docs/` | |

Kiểm tra trọng số trong repo cho lại đúng kết quả đã ghi (nạp từng `best.keras`, dự đoán lại, so với `metrics.json`; khoảng 5 phút):

```bash
python -m src.models.cnn.checkpoints
```

Kết quả của lần kiểm tra gần nhất: [results/cnn/table_checkpoints.md](results/cnn/table_checkpoints.md).

## Cấu trúc code

Code được chia theo người phụ trách (đợt v2, nhật ký bước 21). Mỗi mã thí nghiệm (M1, C3, L2-QD, ...) đăng ký bằng `@experiment` trong đúng một module, có đúng một chủ và chỉ ghi vào thư mục kết quả của mình.

```
src/
  run.py              chạy theo người hoặc theo mã (--who, --new, --list, --owners, --dry-run)
  params.py           mọi siêu tham số và thang giá trị, mỗi khóa ghi slide nào dùng nó
  config.py           đường dẫn, tên lớp, seed
  core/               dùng chung: đọc ảnh, chia tập, CV, độ đo, tiền xử lý, phân đoạn, bộ kiểm tra khó, registry thí nghiệm
  features/           đặc trưng màu (color.py), cạnh (edge.py), HOG (hog.py); base.py: rút và cache
  models/             traditional.py (bộ phân lớp truyền thống), cnn/ (kiến trúc, huấn luyện, dự đoán, kiểm tra trọng số)
  experiments/
    quocduy/          màu M1-M6, KNN P1-P4, phân đoạn S1-S2, CNN tự học (a_lenet, a_dropout), D1, D2, nhánh T, L1-QD, L2-QD, L5, L6, L7
    thaiduy/          cạnh và HOG C1-C5, tuyến tính P5-P6, chốt cấu hình truyền thống, nhánh X, L1-TD, L3, L4a-L4c
    khoa/             CNN pretrained (a_vgg16, hướng B), N1-N8 phần của mình, mất cân bằng I1-I2, nhánh B (bài báo), L2-K, L8a-L9
    chung/            chia dữ liệu, gộp L1, bảng L2 tổng, đánh giá cuối, phân tích lỗi, hình lỗi, nhánh G, so sánh nhánh, tổng hợp, demo
  reporting/          báo cáo (build_report, build_latex, md2docx), slide (slides/, beamer_builder, pptx_builder), kịch bản (script.py), hình
tests/                kiểm tra tự động (bảng ở mục "Kiểm tra")
```

Danh sách bước của từng người: `STEPS` trong `src/experiments/<người>/__main__.py` (`STEPS_NEW`: thí nghiệm bổ sung L4-L9). Mã nào thuộc ai, ghi vào đâu, đọc kết quả của ai: [results/OWNERS.md](results/OWNERS.md), sinh từ registry bằng `python -m src.run --owners`.

<details>
<summary>Bảng chủ của từng mã thí nghiệm (chép tự động từ results/OWNERS.md)</summary>

<!-- T:results/OWNERS.md#1 -->
| Mã | Chủ | Module | Nội dung | Ghi vào |
|---|---|---|---|---|
| E2_aug_tac_gia | quocduy | `src.experiments.quocduy.arm_t` | Nhánh T: bản Augmented của tác giả | `results/E2_aug_tac_gia/`, `results/figures/E2_aug_tac_gia_*` |
| N1 | quocduy | `src.experiments.quocduy.cnn_scratch` | Số tham số | `results/N1/`, `results/figures/N1_*` |
| N3 | quocduy | `src.experiments.quocduy.cnn_scratch` | Dropout | `results/N3/`, `results/figures/N3_*` |
| L2-QD | quocduy | `src.experiments.quocduy.cnn_scratch` | L2: lưới đầy đủ của a_lenet, a_dropout | `results/L2/table_a_lenet.md`, `results/L2/table_a_dropout.md` |
| M1 | quocduy | `src.experiments.quocduy.color` | Xáo trộn lưới 4×4 | `results/M1/`, `results/figures/M1_*` |
| M2 | quocduy | `src.experiments.quocduy.color` | Đổi độ sáng (kênh V) | `results/M2/`, `results/figures/M2_*` |
| M3 | quocduy | `src.experiments.quocduy.color` | Số bin histogram | `results/M3/`, `results/figures/M3_*` |
| M4 | quocduy | `src.experiments.quocduy.color` | So sánh đặc trưng màu | `results/M4/`, `results/figures/M4_*` |
| M5 | quocduy | `src.experiments.quocduy.color` | CCV | `results/M5/`, `results/figures/M5_*` |
| M6 | quocduy | `src.experiments.quocduy.color` | Ảnh xám | `results/M6/`, `results/figures/M6_*` |
| L1-QD | quocduy | `src.experiments.quocduy.color_grid` | L1: lưới đầy đủ trên họ màu | `results/L1/records/mau.json` |
| D1 | quocduy | `src.experiments.quocduy.data_d1` | Rò rỉ do tăng cường trước khi chia | `results/D1/`, `results/figures/D1_*` |
| D2 | quocduy | `src.experiments.quocduy.data_d2` | Version 1 hay Version 2 của bộ dữ liệu | `results/D2/`, `results/figures/D2_*` |
| L5 | quocduy | `src.experiments.quocduy.grid_l5_l7` | L5: vùng ảnh đưa vào rút đặc trưng (tách nền, cắt theo quả) | `results/L5/`, `results/figures/L5_*` |
| L6 | quocduy | `src.experiments.quocduy.grid_l5_l7` | L6: số bin histogram × bộ phân lớp | `results/L6/`, `results/figures/L6_*` |
| L7 | quocduy | `src.experiments.quocduy.grid_l5_l7` | L7: lưới lr của a_lenet, a_dropout và vòng 2 nhiều seed | `results/L7/`, `results/figures/L7_*` |
| P1 | quocduy | `src.experiments.quocduy.knn` | KNN theo k | `results/P1/`, `results/figures/P1_*` |
| P2 | quocduy | `src.experiments.quocduy.knn` | Độ đo và chuẩn hóa | `results/P2/`, `results/figures/P2_*` |
| P3 | quocduy | `src.experiments.quocduy.knn` | Bình chọn uniform/distance | `results/P3/`, `results/figures/P3_*` |
| P4 | quocduy | `src.experiments.quocduy.knn` | Brute, K-D Tree, Ball Tree | `results/P4/`, `results/figures/P4_*` |
| S1 | quocduy | `src.experiments.quocduy.segment` | Phương pháp phân đoạn | `results/S1/`, `results/figures/S1_*` |
| S2 | quocduy | `src.experiments.quocduy.segment` | Thiên lệch nền (đặc trưng thủ công) | `results/S2/`, `results/figures/S2_*` |
| S2V2 | quocduy | `src.experiments.quocduy.segment` | Kiểm tra lại S2 (đặc trưng thủ công) bằng mask mô hình nền bậc hai | `results/S2/*_mask_v2.*`, `results/figures/S2_*_mask_v2.png` |
| X1 | thaiduy | `src.experiments.thaiduy.arm_x` | Nhánh X: làm sạch, một quả chụp nhiều mặt | `results/E1_xu_ly/`, `results/figures/E1_*` |
| X2 | thaiduy | `src.experiments.thaiduy.arm_x` | Nhánh X: chọn tiền xử lý × tăng cường trên val | `results/E1_xu_ly/`, `results/figures/E1_*` |
| X3 | thaiduy | `src.experiments.thaiduy.arm_x` | Nhánh X: cân bằng trắng theo nền | `results/E1_xu_ly/`, `results/figures/E1_*` |
| XRUN | thaiduy | `src.experiments.thaiduy.arm_x` | Nhánh X: chạy 9 cấu hình | `results/E1_xu_ly/`, `results/figures/E1_*` |
| L1-TD | thaiduy | `src.experiments.thaiduy.grid` | L1: lưới đầy đủ trên họ cạnh, HOG, ghép | `results/L1/records/canh.json`, `results/L1/records/hog.json`, `results/L1/records/ghep.json` |
| L3 | thaiduy | `src.experiments.thaiduy.grid` | L3: chọn cấu hình theo CV hay theo test | `results/L3/`, `results/figures/L3_*` |
| L4a | thaiduy | `src.experiments.thaiduy.grid_l4` | L4a: C mở rộng của LogReg, Linear SVM trên 41 bộ đặc trưng | `results/L4a/`, `results/figures/L4a_*` |
| L4b | thaiduy | `src.experiments.thaiduy.grid_l4` | L4b: ghép 3 phần màu + cạnh + HOG, cạnh + HOG | `results/L4b/`, `results/figures/L4b_*` |
| L4c | thaiduy | `src.experiments.thaiduy.grid_l4` | L4c: tham số HOG × bộ phân lớp | `results/L4c/`, `results/figures/L4c_*` |
| P5 | thaiduy | `src.experiments.thaiduy.linear` | Thời gian huấn luyện/dự đoán | `results/P5/`, `results/figures/P5_*` |
| P6 | thaiduy | `src.experiments.thaiduy.linear` | Tuyến tính so với KNN | `results/P6/`, `results/figures/P6_*` |
| select_traditional | thaiduy | `src.experiments.thaiduy.select` | Chốt cấu hình truyền thống | `results/select_traditional/`, `results/figures/select_traditional_*` |
| C1 | thaiduy | `src.experiments.thaiduy.shape` | Toán tử cạnh và nhiễu | `results/C1/`, `results/figures/C1_*` |
| C2 | thaiduy | `src.experiments.thaiduy.shape` | HOG và độ sáng | `results/C2/`, `results/figures/C2_*` |
| C3 | thaiduy | `src.experiments.thaiduy.shape` | Tham số HOG | `results/C3/`, `results/figures/C3_*` |
| C4 | thaiduy | `src.experiments.thaiduy.shape` | Che 25% | `results/C4/`, `results/figures/C4_*` |
| C5 | thaiduy | `src.experiments.thaiduy.shape` | Ghép màu + HOG | `results/C5/`, `results/figures/C5_*` |
| N2 | khoa | `src.experiments.khoa.cnn_pretrained` | Lượng dữ liệu | `results/N2/`, `results/figures/N2_*` |
| N5 | khoa | `src.experiments.khoa.cnn_pretrained` | Tăng cường ảnh | `results/N5/`, `results/figures/N5_*` |
| N4 | khoa | `src.experiments.khoa.cnn_pretrained` | Đóng băng và fine-tune | `results/N4/`, `results/figures/N4_*` |
| N6 | khoa | `src.experiments.khoa.cnn_pretrained` | Hướng A so với hướng B | `results/N6/`, `results/figures/N6_*` |
| N7 | khoa | `src.experiments.khoa.cnn_pretrained` | Embedding | `results/N7/`, `results/figures/N7_*` |
| N8 | khoa | `src.experiments.khoa.cnn_pretrained` | Độ bền của CNN | `results/N8/`, `results/figures/N8_*` |
| N4BN | khoa | `src.experiments.khoa.cnn_pretrained` | BatchNorm khi fine-tune | `results/N4/bn_check.json` |
| L2-K | khoa | `src.experiments.khoa.cnn_pretrained` | L2: lưới đầy đủ của a_vgg16, b_mobilenetv3, b_resnet50 | `results/L2/table_a_vgg16.md`, `results/L2/table_b_mobilenetv3.md`, `results/L2/table_b_resnet50.md` |
| L8a | khoa | `src.experiments.khoa.grid_l8_l9` | L8a: a_vgg16 đóng băng, lr × tăng cường ngoại tuyến | `results/L8a/`, `results/figures/L8a_*` |
| L8b | khoa | `src.experiments.khoa.grid_l8_l9` | L8b: a_vgg16 mở băng block5 | `results/L8b/`, `results/figures/L8b_*` |
| L8c | khoa | `src.experiments.khoa.grid_l8_l9` | L8c: hướng B mức đóng băng, lưới lr | `results/L8c/`, `results/figures/L8c_*` |
| L8d | khoa | `src.experiments.khoa.grid_l8_l9` | L8d: vòng 2 nhiều seed cho a_vgg16, b_mobilenetv3, b_resnet50 | `results/L8d/`, `results/figures/L8d_*` |
| L9 | khoa | `src.experiments.khoa.grid_l8_l9` | L9: embedding ImageNet × lưới bộ phân lớp của L1 | `results/L9/`, `results/figures/L9_*` |
| I1 | khoa | `src.experiments.khoa.imbalance` | Accuracy và macro-F1 | `results/I1/`, `results/figures/I1_*` |
| I2 | khoa | `src.experiments.khoa.imbalance` | Xử lý mất cân bằng | `results/I2/`, `results/figures/I2_*` |
| E3_bai_bao | khoa | `src.experiments.khoa.papers` | Nhánh B: phương pháp của bài báo | `results/E3_bai_bao/`, `results/figures/E3_*` |
| S2CNN | khoa | `src.experiments.khoa.segment_cnn` | Thiên lệch nền (CNN) | `results/S2/cnn_metrics.json`, `results/S2/table_cnn.md` |
| S2V2CNN | khoa | `src.experiments.khoa.segment_cnn` | Kiểm tra lại S2 (CNN) bằng mask mô hình nền bậc hai | `results/S2/cnn_metrics_mask_v2.json`, `results/S2/table_cnn_mask_v2.md` |
| so_sanh_nhanh | chung | `src.experiments.chung.compare_arms` | So sánh bốn nhánh | `results/so_sanh_nhanh/`, `results/figures/E_compare_*` |
| final | chung | `src.experiments.chung.final_eval` | Đánh giá cuối trên test | `results/final/`, `results/figures/final_*` |
| L1 | chung | `src.experiments.chung.grid` | L1: gộp bản ghi các họ và dựng bảng | `results/L1/`, `results/figures/L1_*` |
| L2 | chung | `src.experiments.chung.grid` | L2: bảng tổng của mọi CNN | `results/L2/`, `results/figures/L2_*` |
| cnn | chung | `src.experiments.chung.grid` | Bảng mọi lần huấn luyện CNN | `results/cnn/table_runs.md`, `results/cnn/summary_rows.json` |
| G | chung | `src.experiments.chung.pipeline` | Nhánh G: pipeline gốc trên test và bộ kiểm tra khó | `results/so_sanh_nhanh/G/` |
<!-- /T -->

</details>

## Chạy thí nghiệm

Chạy lại toàn bộ (mọi người, theo thứ tự chung-truoc, quocduy, thaiduy, khoa, chung-sau):

```bash
bash scripts/run_all.sh
```

Ba lệnh chính của `src/run.py`:

```bash
python -m src.run --list                     # mọi mã thí nghiệm: chủ, tên, module
python -m src.run --who quocduy              # các bước của một người: quocduy | thaiduy | khoa | chung-truoc | chung-sau
python -m src.run M1 S2                      # chạy vài mã
```

Các cờ khác:

```bash
python -m src.run --who khoa --dry-run       # chỉ in danh sách bước, không chạy
python -m src.run --who thaiduy --new        # thí nghiệm bổ sung L4-L9 của một người (mặc định --who không chạy chúng)
python -m src.run --who thaiduy --new --dry-run   # in số cấu hình / ô / lệnh sẽ chạy của L4-L9, không chạy
python -m src.run --owners                   # ghi lại results/OWNERS.md từ registry
```

Mỗi bước chạy trong một tiến trình riêng, log nối vào `logs/<bước>.log`. Mỗi người chỉ ghi vào thư mục của mình, nhưng một số mã đọc kết quả của người khác (bảng "Ai đọc kết quả của ai" trong `results/OWNERS.md`): chạy riêng phần của một người được vì các file đó đã có sẵn; chạy lại toàn bộ thì giữ thứ tự mặc định. `bash scripts/run_all.sh quocduy thaiduy` chỉ chạy vài phần.

Vì trọng số đã có trong `checkpoints/`, các bước huấn luyện CNN không huấn luyện lại: mỗi lệnh nạp trọng số đã lưu rồi chấm lại. Muốn huấn luyện lại từ đầu:

```bash
RETRAIN=1 bash scripts/run_all.sh
```

Thời gian trên CPU 4 nhân (máy đã sinh các run trước lưới L2): chạy lại với trọng số có sẵn (mặc định) mất khoảng 2.5 giờ, đo bằng một bản clone mới từ GitHub, chưa có `data/cache/` (cột "Chạy lại, dùng trọng số có sẵn"); huấn luyện lại từ đầu mất khoảng 8 giờ (bước 1-9: khoảng 3 giờ; phần mở rộng: khoảng 5 giờ; cột "Huấn luyện lại từ đầu"). Bảng dưới giữ cách chia bước cũ (trước đợt v2) để tra thời gian; danh sách bước hiện nay của từng người ở `src/experiments/<người>/__main__.py`.

| Bước | Nội dung | Module chính | Huấn luyện lại từ đầu (ước lượng) | Chạy lại, dùng trọng số có sẵn (đo) |
|---|---|---|---|---|
| 1 | Chia dữ liệu, ảnh gần trùng, D1 | `src.experiments.chung.split_data`, `src.experiments.quocduy.data_d1` | khoảng 2 phút | 1.5 phút |
| 2 | Đặc trưng màu M1-M6, bộ phân lớp P1-P6 | `src.experiments.quocduy.color`, `src.experiments.quocduy.knn`, `src.experiments.thaiduy.linear` | khoảng 6 phút | 5 phút |
| 3 | Cạnh, HOG C1-C5, chốt cấu hình truyền thống | `src.experiments.thaiduy.shape`, `src.experiments.thaiduy.select` | khoảng 25 phút | 19 phút |
| 4 | CNN hướng A | `src.models.cnn.train` | khoảng 20 phút | 3 phút |
| 5 | CNN hướng B, N1-N8 | `src.models.cnn.train`, `src.experiments.quocduy.cnn_scratch`, `src.experiments.khoa.cnn_pretrained` | khoảng 70 phút | 14 phút |
| 6 | Mất cân bằng I1-I2 | `src.models.cnn.train`, `src.experiments.khoa.imbalance` | khoảng 40 phút | 14 phút |
| 7 | Phân đoạn S1-S2 | `src.experiments.quocduy.segment`, `src.experiments.khoa.segment_cnn` | khoảng 10 phút | 7 phút |
| 8 | Đánh giá cuối trên test, phân tích lỗi, tổng hợp | `src.experiments.chung.final_eval`, `src.experiments.chung.error_analysis`, `src.experiments.chung.summarize` | khoảng 2 phút | 1.4 phút |
| 10 | Bộ kiểm tra khó; nhánh G chấm lại | `src.core.stress`, `src.experiments.chung.pipeline` | khoảng 10 phút | 6 phút |
| 11 | Nhánh T: bản Augmented của tác giả (có sẵn trong `data/aug_author/`) | `src.experiments.quocduy.arm_t` | khoảng 100 phút | 13 phút |
| 12 | Nhánh B: phương pháp của bài báo | `src.experiments.khoa.papers` | khoảng 45 phút | 23 phút |
| 13 | Nhánh X: làm sạch, tiền xử lý, tăng cường; S2 chạy lại | `src.experiments.thaiduy.arm_x`, `src.experiments.quocduy.segment --only S2V2`, `src.experiments.khoa.segment_cnn --only S2V2CNN` | khoảng 130 phút | 41 phút |
| 14 | So sánh bốn nhánh, tổng hợp | `src.experiments.chung.compare_arms`, `src.experiments.chung.summarize` | khoảng 1 phút | 45 giây (gồm cả bước 9) |
| 15 | Lưới đầy đủ L1-L3: mọi tổ hợp cấu hình truyền thống, lưới giai thừa CNN, chọn theo CV hay theo test | `src.experiments.quocduy.color_grid`, `src.experiments.thaiduy.grid`, `src.experiments.chung.grid` | khoảng 90 phút (CPU 10 nhân) | L1, L3 luôn tính lại; L2 dùng lại trọng số |
| 9 | Mô hình demo, hình minh họa, báo cáo (md + docx + pdf), slide (Beamer + pptx), kịch bản thuyết trình; chạy sau cùng | `src.experiments.chung.export_demo`, `src.reporting.fig_overview`, `src.reporting.build_report`, `src.reporting.build_latex`, `src.reporting.slides.build` | khoảng 2 phút | chạy cùng bước 14 |

Ghi chú:

- Seed cố định (42) cho `random`, `numpy`, TensorFlow; TensorFlow bật chế độ tính toán tất định. Bước 1-3 (truyền thống) cho lại đúng các con số đã commit. CNN huấn luyện trên máy hoặc phiên bản thư viện khác có thể lệch nhẹ ở chữ số cuối.
- Mọi bảng kết quả in 4 chữ số thập phân (đợt v2). Một số bảng của từng người còn 3 chữ số vì chưa chạy lại (danh sách ở nhật ký bước 21); chạy lại mã đó là có 4 chữ số.
- Đặc trưng đã rút và đầu ra của các thân CNN đóng băng được lưu ở `data/cache/`. Thư mục này không commit (khoảng 8 GB, có file trên 1 GB) và tự sinh lại khi chạy, không cần huấn luyện. `FRESH=1 bash scripts/run_all.sh` xóa cache trước khi chạy.
- Huấn luyện CNN lưu checkpoint mỗi epoch vào `checkpoints/<run>/`. Nếu bị ngắt, chạy lại đúng lệnh cũ sẽ tiếp tục từ epoch dở dang (`--resume`); run đã xong thì dùng lại `best.keras`.
- Bước 11 và 13 mặc định tính lại mọi cấu hình của nhánh. `SKIP_DONE=1 bash scripts/run_all.sh quocduy thaiduy` bỏ qua cấu hình đã có kết quả, dùng khi chạy tiếp một lần chạy bị ngắt.
- Mỗi module có hướng dẫn riêng: `python -m <module> --help`. Ví dụ huấn luyện một CNN:

```bash
python -m src.models.cnn.train --model b_mobilenetv3 --stage 2 --lr 1e-4 --augment --tag lr1e-4
```

## Thí nghiệm bổ sung L4-L9 (đã có code, chưa chạy)

Thiết kế, số cấu hình và quy tắc chọn ghi trước khi chạy ở mục 14 của [docs/ke-hoach-thuc-nghiem.md](docs/ke-hoach-thuc-nghiem.md). Code đã viết và kiểm bằng số giả (`tests/test_new_grids.py`), **chưa chạy mã nào**, nên `results/L4a/` ... `results/L9/` chưa có; báo cáo (mục 5.16) in "(chưa chạy)" và slide chính in dòng xám "(đang bổ sung: ...)" ở đúng chỗ.

```bash
python -m src.run --who thaiduy --new --dry-run    # xem trước
python -m src.run --who thaiduy --new              # chạy; chạy lại là chạy tiếp (cấu hình/run đã có được bỏ qua)
```

Thời gian ước tính (một người chạy một lúc, CPU 16 luồng; ba người chạy cùng lúc trên một máy thì không còn đúng). Bảng chép từ mục 14 của kế hoạch, cùng nguồn với mục 5.16 của báo cáo:

<!-- T:docs/ke-hoach-thuc-nghiem.md#19 -->
| Người | Mã | Ước tính |
|---|---|---|
| quocduy | L5 khoảng 35-45 phút; L6 khoảng 10 phút; L7 vòng 1 khoảng 45 phút, vòng 2 kỳ vọng 10-35 phút | 1.7-2.3 giờ (xấu nhất khoảng 3.7 giờ) |
| thaiduy | L4a khoảng 15, L4b khoảng 30, L4c khoảng 20 phút | khoảng 1.1 giờ |
| khoa | L8a 25-30, L8c 4, L9 5-10, L8b 20-45 phút (chưa đo); L8d 90-145 phút, thêm 30-80 phút nếu ô mở băng vào vòng 2 | 2.5-4 giờ (xấu nhất khoảng 5.5 giờ); bỏ L8b và ngắt ở ResNet50: 1.2-1.5 giờ |
<!-- /T -->

- Đĩa: khoảng 6-7 GB (cache khoảng 4 GB, checkpoint 2-3 GB).
- Giới hạn mỗi file của GitHub là 100 MiB (104857600 byte). Các `best.keras` hiện có đều dưới giới hạn, đẩy lên được (đo ngày 27/11/2026, mọi file trên 90 MB trong repo, không tính `.venv/`, `data/cache/`): 13 file của a_vgg16 (`a_vgg16`, `a_vgg16_lr1e-2` (run chốt), `a_vgg16_lr1e-3`, `a_vgg16_lr1e-3_cw`, `a_vgg16_lr1e-3_minaug`, `a_vgg16_lr1e-3_os`, `a_vgg16_lr1e-5`, `a_vgg16_frac25`, `a_vgg16_frac50`, `T-kr__a_vgg16`, `T-tl__a_vgg16`, `X__a_vgg16`, `Xb__a_vgg16`) mỗi file 103841460 byte = 99.0 MiB; 6 file của b_resnet50 (`b_resnet50`, `b_resnet50_lr1e-4`, `b_resnet50_lr1e-4_noaug` (run chốt), `b_resnet50_noaug`, `T-kr__b_resnet50`, `X__b_resnet50`) mỗi file 95039770-95050280 byte = 90.6 MiB. `data/cache/` có 7 file trên 90 MB (lớn nhất `images_256.npy` 463.3 MiB) nhưng đã nằm trong `.gitignore`.
- Riêng run L8b (`checkpoints/a_vgg16_ft5_*`, mở băng block5) có thể vượt giới hạn: ước khoảng 132 MB, chưa đo. `.gitignore` đã bỏ qua `checkpoints/a_vgg16_ft5*/best.keras` (vẫn commit `state.json` và `results/`). Chạy xong thì đo bằng `ls -l checkpoints/a_vgg16_ft5_*/best.keras`; nếu run đó được chọn làm run chốt thì dùng Git LFS (`git lfs track "checkpoints/a_vgg16_ft5*/best.keras"`) và bỏ dòng đó khỏi `.gitignore`.
- Thứ tự: L8b cần L8a xong; L8d cần L8a-L8c. Bỏ vòng 2 của ResNet50: `python -m src.experiments.khoa.grid_l8_l9 --only L8d --skip b_resnet50`.
- Không mã nào tự đổi cấu hình đã chốt: quy tắc chỉ in bảng (`results/<mã>/table_rule.md`, `table_<mô hình>.md`). Chạy xong thì dựng lại báo cáo, slide, kịch bản (mục dưới) là có số.

## Dựng báo cáo, slide, kịch bản

Bước `chung-sau` dựng tất cả; dựng riêng:

```bash
python -m src.reporting.build_report     # report/report_template.md -> report/report.md, report.docx; cập nhật bảng trong README.md
python -m src.reporting.build_latex      # report/report.pdf (template LaTeX của UIT; cần pdflatex và pandoc)
python -m src.reporting.slides.build     # slides/bao-cao-do-an.{tex,pdf,pptx}, bao-cao-do-an-ghi-chu.pdf, docs/kich-ban-thuyet-trinh.md
```

- Bảng và số trong báo cáo, slide, kịch bản đọc từ `results/` lúc dựng: báo cáo dùng `{{T:bảng.md}}`, `{{T?:bảng.md}}` (thiếu file thì "(chưa chạy)"), `{{V:file.json:khóa}}`; slide và kịch bản đọc thẳng JSON. Bảng trong README nằm giữa `<!-- T:đường_dẫn -->` và `<!-- /T -->` được `build_report` chép lại.
- Lời nói, câu "Nếu thầy hỏi" và chỗ chuyển người của từng slide nằm trong `src/reporting/slides/{common,quocduy,thaiduy,khoa}.py`; phần cố định của kịch bản (hỏi đáp, demo) ở `docs/kich-ban-phan-co-dinh.md`. Trước buổi báo cáo: đặt `SHOW_PENDING = False` trong `src/reporting/slides/helpers.py`.
- Dựng lại các bảng tổng hợp từ kết quả đã lưu, không chạy lại thí nghiệm: `python -m src.experiments.chung.final_eval --tables`, `python -m src.experiments.chung.pipeline --tables`, `python -m src.experiments.chung.compare_arms --tables`, `python -m src.experiments.chung.grid --only L1 --tables`, `python -m src.experiments.chung.grid --only RUNS`, `python -m src.experiments.thaiduy.select --tables`, rồi `python -m src.experiments.chung.summarize` (luôn sau cùng, vì nó chép các bảng kia).

## Kiểm tra

Mọi bài kiểm tra chạy bằng `python -m tests.<tên>`, không huấn luyện, không ghi vào `results/` (trừ khi ghi rõ).

| Lệnh | Kiểm gì | Thời gian |
|---|---|---|
| `tests.test_equivalence` | T1-T7, T10: code sau tổ chức lại cho đúng kết quả của code cũ (đặc trưng trùng từng bit, tên file cache, dự đoán và CV của 4 cấu hình truyền thống, 5 CNN, L1, các bảng dựng lại, bảng L2, demo), so với `tests/golden/` và bản đối chứng `../_v1_snapshot_2026-11-26/results`; chạy riêng: `python -m tests.test_equivalence T1 T6`. T2 cần `data/cache/` đã sinh; T8 luôn in "bỏ qua" (thay bằng `test_slides`, `test_report`) | khoảng 20-25 phút |
| `tests.test_smoke` | T9: import mọi module, `--help` của mọi module có argparse | khoảng 30 giây |
| `tests.test_registry` | T11: mỗi mã một chủ, mọi file trong `results/` có chủ, `OWNERS.md` khớp registry, gộp L1 giống từng byte | vài giây |
| `tests.test_params` | `src/params.py` khớp giá trị còn nằm trong code | vài giây |
| `tests.test_exp_grid` | lưới L1 (2280 cấu hình), quy tắc chọn | vài giây |
| `tests.test_new_grids` | code L4-L9: số cấu hình từng lưới, quy tắc chọn trên số giả, `--dry-run` | vài giây |
| `tests.check_g6` | bảng 4 chữ số: từng ô trùng JSON nguồn của đúng dòng, đúng cột | vài giây |
| `tests.check_g13` | `results/` chỉ khác bản đối chứng ở các file được phép (`../_v2_work/G13_allowed.md`) | vài giây |

Bản đối chứng `../_v1_snapshot_2026-11-26/results` và `../_v2_work/G13_allowed.md` nằm ngoài repo, chỉ có trên máy đã làm đợt v2 (đặt chỗ khác bằng biến môi trường `V1_SNAPSHOT`). Máy không có chúng (ví dụ bản clone mới): T6, T7, `check_g6`, `check_g13` in "bỏ qua" và thoát 0; T3, T4 so dự đoán với `results/final/test_predictions.npz` của repo thay cho bản đối chứng. Các bài còn lại chạy được ngay sau khi clone.
| `tests.test_slides` | slide: số khớp nguồn, 65 trang chính, mỗi phương pháp có slide ý tưởng và cách áp dụng | vài giây (đọc PDF đã dựng) |
| `tests.test_script` | kịch bản: thứ tự trang, số giây mỗi trang theo số tiếng, số khớp nguồn, `file:dòng` đúng, bản rút trong khoảng `CUT_RANGE` của `src/reporting/script.py` (tổng thời lượng in ở đầu `docs/kich-ban-thuyet-trinh.md`) | vài giây |
| `tests.test_report` | báo cáo: bản dựng từ template hiện tại, số 4 chữ số có trong file nguồn của mục, trích dẫn khớp danh mục | vài giây |

## Dùng công cụ AI

Nhóm dùng Claude Code (Anthropic, mô hình Claude Opus và Claude Fable) và Codex CLI (OpenAI). AI **đề xuất**, nhóm xem xét rồi mới dùng: kế hoạch đợt sửa, thiết kế thí nghiệm bổ sung L4-L9 và quy tắc chọn cấu hình (ghi trước khi chạy), dàn ý slide và kịch bản, câu hỏi dự trù. AI **hỗ trợ thực hiện** theo yêu cầu của nhóm: viết và tổ chức lại code, chạy và theo dõi thí nghiệm, soạn bản nháp báo cáo, slide, kịch bản, rà soát chéo kết quả, rà lỗi và đối chiếu tài liệu tham khảo. Cách kiểm soát: mọi số liệu do code của nhóm chạy trên máy của các thành viên sinh ra và lưu trong `results/` (cấu hình máy ghi trong `results/environment*.txt`), tài liệu đọc số từ đó lúc dựng; các bài kiểm tra ở mục trên chứng minh việc tổ chức lại code không đổi kết quả và mọi số trong báo cáo, slide có nguồn. Khai báo đầy đủ: mục 7.3 của [báo cáo](report/report.pdf).

## Demo

```bash
python app/app.py
```

Lệnh trên mở giao diện web tại http://127.0.0.1:7860, chỉ máy đang chạy vào được (thêm `--share` để Gradio cấp một link công khai tạm thời; muốn máy khác trong mạng LAN vào thì đổi `server_name` trong `app/app.py` thành `"0.0.0.0"`). Giao diện có 7 tab:

| Tab | Chức năng | Nút và điều khiển chính |
|---|---|---|
| 1. Dự đoán | Tải ảnh, chụp webcam hoặc dán ảnh; giống dự đoán, xác suất 4 lớp, thời gian dự đoán, thông tin giống; nhắc khi xác suất cao nhất dưới 0.6 | chọn mô hình, **Dự đoán**, **Xóa**, ảnh ví dụ |
| 2. So sánh mô hình | Một ảnh qua cả 4 mô hình trong `models/`: bảng xác suất, thời gian, dung lượng; biểu đồ xác suất | **Chạy tất cả mô hình** |
| 3. Giải thích (Grad-CAM) | Bản đồ nhiệt vùng ảnh CNN dựa vào; ảnh sau khi resize đúng như mô hình nhìn thấy | chọn mô hình CNN, chọn lớp cần giải thích, độ đậm lớp phủ, **Tạo bản đồ nhiệt** |
| 4. Thử độ bền | Biến đổi ảnh bằng đúng các phép của bộ kiểm tra khó (độ sáng V, nhiễu, xoay, che, ảnh xám, lật, thay nền) rồi so dự đoán trước và sau | mẫu phép biến đổi, các thanh trượt, chọn nền, **Áp dụng và dự đoán**, **Đặt lại** |
| 5. Nhiều ảnh | Dự đoán hàng loạt; nếu tên file chứa tên giống thì đếm số ảnh đúng | **Dự đoán tất cả**, **Tải CSV** |
| 6. Đánh giá theo metric | Tính lại accuracy, precision, recall, F1 (từng lớp, macro, weighted), TP/FP/FN, ma trận nhầm lẫn và ảnh bị đoán sai trên val hoặc test, với ảnh gốc hoặc từng phép của bộ kiểm tra khó; đối chiếu với kết quả đã ghi | chọn mô hình, tập, phiên bản ảnh, **Tính metric**, **So sánh mọi mô hình** |
| 7. Kết quả thực nghiệm | Xem mọi bảng `results/**/table*.md` và hình `results/figures/` | chọn bảng, chọn hình |

Số liệu trong demo hoặc tính trực tiếp từ ảnh trong `data/raw` và mô hình trong `models/`, hoặc đọc từ `results/`. Tab 6 cho lại đúng kết quả đã ghi: ví dụ LeNet (biến thể chốt, ảnh 128 có tăng cường) trên test sai 7/371 ảnh, macro-F1 0.9774; MobileNetV3 với nền hoán đổi đạt macro-F1 0.7939 như `results/so_sanh_nhanh/table_stress.md`. Phần xử lý nằm trong `app/core.py`, giao diện trong `app/app.py`.

![Tab Dự đoán](results/figures/demo_screenshot.png)

![Tab Giải thích (Grad-CAM)](results/figures/demo_gradcam.png)

![Tab Đánh giá theo metric](results/figures/demo_metric.png)

Dự đoán một ảnh trên dòng lệnh:

```bash
python app/app.py --image app/examples/sagor_kola_sagor_kola_110.jpg --model b_mobilenetv3
```

Mô hình nằm trong `models/` (`b_mobilenetv3`; `b_mobilenetv3_thay_nen` là bản huấn luyện có thay nền ngẫu nhiên của nhánh X-b, bền hơn khi nền ảnh khác bộ dữ liệu; `a_lenet`; cấu hình truyền thống tốt nhất; mỗi file dưới 50 MB). `app/variety_info.json` chỉ ghi thông tin có nguồn dẫn, chỗ chưa có nguồn để `"TODO"`. Mô hình chỉ học ảnh một quả chuối trên nền trơn của 4 giống; với ảnh khác bối cảnh, kết quả không đáng tin.

## Dữ liệu

| Lớp | Số ảnh gốc | train | val | test |
|---|---|---|---|---|
| Bangla Kola | 444 | 311 | 66 | 67 |
| Champa Kola | 994 | 695 | 150 | 149 |
| Sabri Kola | 509 | 356 | 76 | 77 |
| Sagor Kola | 524 | 367 | 79 | 78 |
| **Tổng** | **2471** | **1729** | **371** | **371** |

Ảnh nằm trong `data/raw/<lớp>/`; danh sách chia tập cố định (stratified 70/15/15, seed 42) nằm trong `data/splits/`. Tên thư mục lớp đã được đổi sang dạng `snake_case` so với bản gốc; nội dung ảnh giữ nguyên.

**Nguồn và giấy phép.** Dữ liệu thuộc bộ *BananaImageBD: A Comprehensive Image Dataset of Common Banana Varieties with Different Ripeness Stages in Bangladesh* (Ferdaus và cộng sự, Mendeley Data, Version 2, DOI: [10.17632/ptfscwtnyz.2](https://doi.org/10.17632/ptfscwtnyz.2); bài báo mô tả: *Data in Brief* 58, 111239), phát hành theo giấy phép [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Repo chứa phần ảnh gốc phân loại giống chuối (`data/raw/`) và bản Augmented của tác giả dùng ở bước 11-12 (`data/aug_author/`, 7413 ảnh, cùng nguồn và giấy phép); tải lại bản Augmented từ nguồn và kiểm tra mã băm bằng `bash scripts/download_data.sh augmented`. Logo trong `slides/figures/uit-logo.png` là logo của Trường ĐH Công nghệ Thông tin, lấy từ trang uit.edu.vn, chỉ dùng cho slide của đồ án. Bốn ảnh trong `app/examples/` được sao từ tập test của bộ dữ liệu này.

## Cấu trúc thư mục

```
data/raw/         ảnh gốc theo lớp
data/splits/      danh sách train/val/test cố định
data/aug_author/  bản Augmented của tác giả (7413 ảnh)
data/cache/       đặc trưng đã rút (không commit; tự sinh lại khi chạy)
src/              code, chia theo người phụ trách (mục "Cấu trúc code"); chạy bằng python -m src.run hoặc python -m <module>
results/          kết quả từng thí nghiệm (results/<mã>/), hình (results/figures/), tổng hợp (summary.*), chủ của từng mã (OWNERS.md)
models/           mô hình dùng cho demo
checkpoints/      trọng số của từng lần huấn luyện CNN: <run>/best.keras, <run>/state.json
logs/             log của các lần chạy (logs/<bước>.log)
app/              demo: giao diện (app.py), phần xử lý (core.py), thông tin giống chuối, ảnh ví dụ
report/           báo cáo (report_template.md → report.md, report.docx; report/latex/ → report.pdf theo template LaTeX của UIT)
slides/           slide trình bày: Beamer LaTeX style UIT (.tex, .pdf, bản kèm ghi chú, theme beamerthemeUIT.sty) và bản .pptx
docs/             kế hoạch, nhật ký thực nghiệm, kịch bản thuyết trình, phần cố định của kịch bản, hỏi đáp khi bảo vệ
scripts/          cài môi trường, tải dữ liệu, chạy toàn bộ thí nghiệm
tests/            kiểm tra tự động (mục "Kiểm tra"); tests/golden/: kết quả của code trước đợt v2
```

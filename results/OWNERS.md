# Chủ của từng mã thí nghiệm

File này do `python -m src.run --owners` sinh từ registry (`@experiment` trong `src/experiments/<người>/`). Một file nằm dưới nhiều mẫu thì thuộc về mẫu cụ thể nhất (ví dụ `results/L1/records/mau.json` thuộc L1-QD dù nằm trong `results/L1/` của bước chung). Kiểm tra: `python -m tests.test_registry`.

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

Ghi thêm ngoài các mã thí nghiệm (khai báo `OUTPUTS` trong `src/experiments/<người>/__main__.py`):

| Chủ | Ghi vào |
|---|---|
| quocduy | `results/environment_quocduy.txt`, `results/cnn/a_lenet*/`, `results/cnn/a_dropout*/`, `checkpoints/a_lenet*/`, `checkpoints/a_dropout*/` |
| thaiduy | `results/environment_thaiduy.txt` |
| khoa | `results/environment_khoa.txt`, `results/cnn/a_vgg16*/`, `results/cnn/b_*/`, `checkpoints/a_vgg16*/`, `checkpoints/b_*/` |
| chung | `results/environment.txt`, `results/data/`, `results/figures/data_*`, `results/figures/near_duplicates_*`, `results/final/`, `results/summary.*`, `results/hand_calc/`, `results/figures/E_stress_examples.png`, `results/figures/problem_io.png`, `results/figures/method_overview.png`, `results/figures/demo_*`, `results/figures/errors_*`, `results/figures/idea_*`, `results/cnn/table_checkpoints.md`, `results/cnn/table_slim.md`, `results/OWNERS.md`, `data/splits/`, `models/`, `report/`, `slides/`, `docs/kich-ban-thuyet-trinh.md` |

## Ai đọc kết quả của ai

Các mã dưới đây đọc file do người khác ghi (bảng `READS` trong `src/run.py`). Chạy riêng phần của một người được vì các file này đã commit; khi chạy lại toàn bộ, người ghi phải chạy trước (hoặc pull) rồi mới chạy mã đọc.

| Mã đọc | Chủ mã | Đọc file (chủ file) |
|---|---|---|
| D2 | quocduy | `results/select_traditional/selected.json` (thaiduy) |
| E2_aug_tac_gia | quocduy | `results/select_traditional/selected.json` (thaiduy) |
| L3 | thaiduy | `results/L1/records/mau.json` (quocduy) |
| N2 | khoa | `results/cnn/a_lenet*/` (quocduy) |
| N5 | khoa | `results/cnn/a_dropout*/` (quocduy) |
| N6 | khoa | `results/cnn/a_lenet*/` (quocduy), `results/cnn/a_dropout*/` (quocduy), `checkpoints/a_lenet*/` (quocduy), `checkpoints/a_dropout*/` (quocduy) |
| N7 | khoa | `results/select_traditional/selected.json` (thaiduy) |
| N8 | khoa | `results/select_traditional/selected.json` (thaiduy), `results/cnn/a_lenet*/` (quocduy), `results/cnn/a_dropout*/` (quocduy) |
| I1 | khoa | `results/select_traditional/selected.json` (thaiduy), `results/cnn/a_lenet*/` (quocduy), `results/cnn/a_dropout*/` (quocduy) |
| I2 | khoa | `results/select_traditional/selected.json` (thaiduy) |
| L4a | thaiduy | `results/L1/records/mau.json` (quocduy) |
| L5 | quocduy | `results/L1/records/canh.json` (thaiduy), `results/L1/records/hog.json` (thaiduy), `results/L1/records/ghep.json` (thaiduy), `results/select_traditional/selected.json` (thaiduy) |
| L6 | quocduy | `results/select_traditional/selected.json` (thaiduy) |
| L9 | khoa | `results/select_traditional/selected.json` (thaiduy) |

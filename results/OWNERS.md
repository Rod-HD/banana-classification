# Chủ của từng mã thí nghiệm

File này do `python -m src.run --owners` sinh từ registry (`@experiment` trong `src/experiments/<người>/`). Một file nằm dưới nhiều mẫu thì thuộc về mẫu cụ thể nhất (ví dụ `results/L1/records/mau.json` thuộc L1-mau dù nằm trong `results/L1/` của bước chung). Kiểm tra: `python -m tests.test_registry`.

| Mã | Chủ | Module | Nội dung | Ghi vào |
|---|---|---|---|---|
| M1 | thaiduy | `src.experiments.thaiduy.color` | Xáo trộn lưới 4×4 | `results/M1/`, `results/figures/M1_*` |
| M2 | thaiduy | `src.experiments.thaiduy.color` | Đổi độ sáng (kênh V) | `results/M2/`, `results/figures/M2_*` |
| M3 | thaiduy | `src.experiments.thaiduy.color` | Số bin histogram | `results/M3/`, `results/figures/M3_*` |
| M4 | thaiduy | `src.experiments.thaiduy.color` | So sánh đặc trưng màu | `results/M4/`, `results/figures/M4_*` |
| M5 | thaiduy | `src.experiments.thaiduy.color` | CCV | `results/M5/`, `results/figures/M5_*` |
| M6 | thaiduy | `src.experiments.thaiduy.color` | Ảnh xám | `results/M6/`, `results/figures/M6_*` |
| L1-mau | thaiduy | `src.experiments.thaiduy.color_grid` | L1: lưới đầy đủ trên họ màu | `results/L1/records/mau.json` |
| C1 | thaiduy | `src.experiments.thaiduy.edge` | Toán tử cạnh và nhiễu | `results/C1/`, `results/figures/C1_*` |
| L1-canh | thaiduy | `src.experiments.thaiduy.edge_grid` | L1: lưới đầy đủ trên họ cạnh | `results/L1/records/canh.json` |
| L5 | thaiduy | `src.experiments.thaiduy.grid` | L5: vùng ảnh đưa vào rút đặc trưng (tách nền, cắt theo quả) | `results/L5/`, `results/figures/L5_*` |
| L6 | thaiduy | `src.experiments.thaiduy.grid` | L6: số bin histogram × bộ phân lớp | `results/L6/`, `results/figures/L6_*` |
| L10 | thaiduy | `src.experiments.thaiduy.grid` | L10: tham số màu chủ đạo và CCV | `results/L10/`, `results/figures/L10_*` |
| P1 | thaiduy | `src.experiments.thaiduy.knn` | KNN theo k | `results/P1/`, `results/figures/P1_*` |
| P2 | thaiduy | `src.experiments.thaiduy.knn` | Độ đo và chuẩn hóa | `results/P2/`, `results/figures/P2_*` |
| P3 | thaiduy | `src.experiments.thaiduy.knn` | Bình chọn uniform/distance | `results/P3/`, `results/figures/P3_*` |
| P4 | thaiduy | `src.experiments.thaiduy.knn` | Brute, K-D Tree, Ball Tree | `results/P4/`, `results/figures/P4_*` |
| S1 | thaiduy | `src.experiments.thaiduy.segment` | Phương pháp phân đoạn | `results/S1/`, `results/figures/S1_*` |
| S2 | thaiduy | `src.experiments.thaiduy.segment` | Thiên lệch nền (đặc trưng thủ công) | `results/S2/`, `results/figures/S2_*` |
| L1-hinh | quocduy | `src.experiments.quocduy.grid` | L1: lưới đầy đủ trên họ HOG, ghép | `results/L1/records/hog.json`, `results/L1/records/ghep.json` |
| L3 | quocduy | `src.experiments.quocduy.grid` | L3: chọn cấu hình theo CV hay theo test | `results/L3/`, `results/figures/L3_*` |
| L4a | quocduy | `src.experiments.quocduy.grid_l4` | L4a: C mở rộng của LogReg trên 41 bộ đặc trưng | `results/L4a/`, `results/figures/L4a_*` |
| L4b | quocduy | `src.experiments.quocduy.grid_l4` | L4b: ghép 3 phần màu + cạnh + HOG, cạnh + HOG | `results/L4b/`, `results/figures/L4b_*` |
| L4c | quocduy | `src.experiments.quocduy.grid_l4` | L4c: tham số HOG × bộ phân lớp | `results/L4c/`, `results/figures/L4c_*` |
| I1 | quocduy | `src.experiments.quocduy.imbalance` | Accuracy và macro-F1 | `results/I1/`, `results/figures/I1_*` |
| P5 | quocduy | `src.experiments.quocduy.linear` | Thời gian huấn luyện/dự đoán | `results/P5/`, `results/figures/P5_*` |
| P6 | quocduy | `src.experiments.quocduy.linear` | Tuyến tính so với KNN | `results/P6/`, `results/figures/P6_*` |
| select_traditional | quocduy | `src.experiments.quocduy.select` | Chốt cấu hình truyền thống | `results/select_traditional/`, `results/figures/select_traditional_*` |
| C2 | quocduy | `src.experiments.quocduy.shape` | HOG và độ sáng | `results/C2/`, `results/figures/C2_*` |
| C3 | quocduy | `src.experiments.quocduy.shape` | Tham số HOG | `results/C3/`, `results/figures/C3_*` |
| C4 | quocduy | `src.experiments.quocduy.shape` | Che 25% | `results/C4/`, `results/figures/C4_*` |
| C5 | quocduy | `src.experiments.quocduy.shape` | Ghép màu + HOG | `results/C5/`, `results/figures/C5_*` |
| N1 | khoa | `src.experiments.khoa.cnn` | Số tham số | `results/N1/`, `results/figures/N1_*` |
| N2 | khoa | `src.experiments.khoa.cnn` | Lượng dữ liệu | `results/N2/`, `results/figures/N2_*` |
| N7 | khoa | `src.experiments.khoa.cnn` | Embedding | `results/N7/`, `results/figures/N7_*` |
| N8 | khoa | `src.experiments.khoa.cnn` | Độ bền của CNN và mô hình truyền thống | `results/N8/`, `results/figures/N8_*` |
| L9 | khoa | `src.experiments.khoa.grid_cnn` | L9: embedding VGG16 ImageNet × lưới bộ phân lớp của L1 | `results/L9/`, `results/figures/L9_*` |
| L11 | khoa | `src.experiments.khoa.grid_cnn` | L11: lưới ảnh vào × lr của a_lenet, 3 seed | `results/L11/`, `results/figures/L11_*` |
| L12 | khoa | `src.experiments.khoa.grid_cnn` | L12: lưới lr của a_vgg16 đóng băng, 3 seed | `results/L12/`, `results/figures/L12_*` |
| L13 | khoa | `src.experiments.khoa.grid_cnn` | L13: bộ tối ưu và kích thước lô (a_lenet) | `results/L13/`, `results/figures/L13_*` |
| L14 | khoa | `src.experiments.khoa.grid_cnn` | L14: bộ tối ưu và kích thước lô (a_vgg16) | `results/L14/`, `results/figures/L14_*` |
| S2CNN | khoa | `src.experiments.khoa.segment_cnn` | Thiên lệch nền (CNN) | `results/S2/cnn_metrics.json`, `results/S2/table_cnn.md` |
| D1 | chung | `src.experiments.chung.data_d1` | Rò rỉ do tăng cường trước khi chia | `results/D1/`, `results/figures/D1_*` |
| D2 | chung | `src.experiments.chung.data_d2` | Version 1 hay Version 2 của bộ dữ liệu | `results/D2/`, `results/figures/D2_*` |
| final | chung | `src.experiments.chung.final_eval` | Đánh giá cuối trên test | `results/final/`, `results/figures/final_*` |
| L1 | chung | `src.experiments.chung.grid` | L1: gộp bản ghi các họ và dựng bảng | `results/L1/`, `results/figures/L1_*` |
| cnn | chung | `src.experiments.chung.grid` | Bảng mọi lần huấn luyện CNN | `results/cnn/table_runs.md`, `results/cnn/summary_rows.json` |
| G | chung | `src.experiments.chung.pipeline` | Nhánh G: pipeline gốc trên test và bộ kiểm tra khó | `results/G/` |

Ghi thêm ngoài các mã thí nghiệm (khai báo `OUTPUTS` trong `src/experiments/<người>/__main__.py`):

| Chủ | Ghi vào |
|---|---|
| thaiduy | `results/environment_thaiduy.txt` |
| quocduy | `results/environment_quocduy.txt` |
| khoa | `results/environment_khoa.txt`, `results/cnn/a_lenet*/`, `results/cnn/a_vgg16*/`, `checkpoints/a_lenet*/`, `checkpoints/a_vgg16*/` |
| chung | `results/environment.txt`, `results/data/`, `results/figures/data_*`, `results/figures/near_duplicates_*`, `results/final/`, `results/summary.*`, `results/hand_calc/`, `results/figures/E_stress_examples.png`, `results/figures/problem_io.png`, `results/figures/method_overview.png`, `results/figures/demo_*`, `results/figures/errors_*`, `results/figures/idea_*`, `results/cnn/table_checkpoints.md`, `results/OWNERS.md`, `data/splits/`, `models/`, `report/`, `slides/`, `docs/kich-ban-thuyet-trinh.md` |

## Ai đọc kết quả của ai

Các mã dưới đây đọc file do người khác ghi (bảng `READS` trong `src/run.py`). Chạy riêng phần của một người được vì các file này đã commit; khi chạy lại toàn bộ, người ghi phải chạy trước (hoặc pull) rồi mới chạy mã đọc.

| Mã đọc | Chủ mã | Đọc file (chủ file) |
|---|---|---|
| L3 | quocduy | `results/L1/records/mau.json` (thaiduy), `results/L1/records/canh.json` (thaiduy) |
| L4a | quocduy | `results/L1/records/mau.json` (thaiduy), `results/L1/records/canh.json` (thaiduy) |
| I1 | quocduy | `results/cnn/a_lenet*/` (khoa), `results/cnn/a_vgg16*/` (khoa), `results/L11/metrics.json` (khoa), `results/L12/metrics.json` (khoa), `results/L13/metrics.json` (khoa), `results/L14/metrics.json` (khoa) |
| L5 | thaiduy | `results/L1/records/hog.json` (quocduy), `results/L1/records/ghep.json` (quocduy), `results/select_traditional/selected.json` (quocduy) |
| L6 | thaiduy | `results/select_traditional/selected.json` (quocduy), `results/L1/records/mau.json` (thaiduy) |
| L10 | thaiduy | `results/select_traditional/selected.json` (quocduy), `results/L1/records/mau.json` (thaiduy) |
| N7 | khoa | `results/select_traditional/selected.json` (quocduy) |
| N8 | khoa | `results/select_traditional/selected.json` (quocduy) |
| L9 | khoa | `results/select_traditional/selected.json` (quocduy) |
| D2 | chung | `results/select_traditional/selected.json` (quocduy) |

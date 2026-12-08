# Nhật ký thực nghiệm

File này ghi từng thí nghiệm của đồ án: câu hỏi, cấu hình, lệnh chạy, file kết quả và quyết định rút ra. Số liệu đọc từ `results/`, mỗi kết luận ghi kèm đường dẫn file nguồn. Giả thuyết và thiết kế thí nghiệm nằm ở [kế hoạch thực nghiệm](ke-hoach-thuc-nghiem.md). Danh sách mã thí nghiệm, người phụ trách, module và nơi ghi kết quả nằm ở `results/OWNERS.md`.

Nhãn:

- **[đo]**: có số liệu, kèm đường dẫn tới file kết quả.
- **[lập luận]**: dựa trên tính chất phương pháp hoặc quan sát, chưa có phép đo riêng.

Quy ước chung cho mọi thí nghiệm:

- Chỉ số chính là macro-F1, vì dữ liệu lệch lớp (I1).
- Nhóm truyền thống: 5-fold stratified CV trên train+val (2100 ảnh). "a ± b" là trung bình ± độ lệch chuẩn (ĐLC) qua 5 fold.
- CNN: học trên train (1729 ảnh), dừng sớm và chọn trên val (371 ảnh). Số ảnh học của hai nhóm ghi ở tiêu đề `results/G/table.md`.
- Các phép biến đổi dùng để kiểm chứng (xáo trộn, đổi độ sáng, nhiễu, che, ảnh xám, xoay) chỉ áp lên phần chấm (fold giữ lại hoặc val). Mô hình luôn học trên ảnh sạch.
- Tập test không dùng để chọn. L3 và cột test 3 seed của L11–L14 chỉ để báo cáo.

---

## 1. Môi trường và cách chạy

### Máy chạy

- Cấu hình máy và phiên bản thư viện: `results/environment.txt` (bước chung) và `results/environment_thaiduy.txt`, `results/environment_quocduy.txt`, `results/environment_khoa.txt` (mỗi người). Cả bốn file ghi cùng một máy: WSL2 trên Windows, 16 CPU, RAM 11.2 GB, GPU NVIDIA GeForce RTX 4060 Laptop GPU, Python 3.13.18, TensorFlow 2.21.0, Keras 3.15.1, scikit-learn 1.9.1, OpenCV 5.0.0, scikit-image 0.26.0.
- Huấn luyện CNN và các lưới chạy trên WSL2 + GPU. KNN và Logistic Regression chạy trên CPU.
- Các lưới thí nghiệm chạy trên WSL2 ngày 04/12/2026. Lưới L11–L14 chạy trên WSL2 + GPU; lưới bộ tối ưu L13, L14 được nhóm chốt ngày 07/12, xong lúc 04:35 ngày 08/12.
- Bước đánh giá cuối ngày 08/12 chạy trên Windows CPU, cùng phiên bản thư viện, không huấn luyện (L4a–c, L5, L6, L9, L10 chỉ dựng lại bảng từ bản ghi đã có): gộp L1, L3, M4, C3, C5, P5/P6, S1, S2, `select_traditional`, L4a–c, L5, L6, L10, L9, `final`, I1, N1, N2, N7, N8, S2CNN, nhánh G, D2, hình lỗi, xuất mô hình demo. Phần chạy trên Windows không có file môi trường riêng trong `results/`.
- Dự đoán CNN chạy trên CPU trùng số ghi lúc huấn luyện trên GPU (đối chiếu ngày 08/12). `results/cnn/table_checkpoints.md` ghi phép dự đoán lại bằng `best.keras`: khớp 29/29 run được chấm lại. **[đo]**

### Chênh lệch số giữa WSL và Windows

Ngày 08/12 nhóm chạy lại vài cấu hình Logistic Regression trên Windows để kiểm. Lần chạy này chỉ đọc, không ghi vào `results/`, nên các số 6 chữ số dưới đây không có trong `results/`.

| Cấu hình | Chạy lại trên Windows (08/12) | Số trong `results/` |
|---|---|---|
| Hist HSV + LogReg C=0.1 | 0.991333 ± 0.005117 | 0.9913 ± 0.0051 (`results/L10/table_rule.md`) |
| CCV (8 mức, ngưỡng 0.5%) + LogReg C=10 | 0.996697 ± 0.001967 | 0.9967 ± 0.0020 (`results/L10/table_rule.md`) |
| `trad_hog`, `trad_fusion` | trùng 6 chữ số | `results/select_traditional/table_selected.md` |
| Cạnh Roberts + LogReg C=1 | 0.9315 ± 0.0084 | 0.9311 ± 0.0092 (`results/C1/table.md`, bản WSL) |

Đặc trưng rút lại trên Windows trùng cache từng bit.

Kết luận: Phần vượt ngưỡng của L10 chỉ 0.0003 (0.0054 so với 0.0051) nên là quyết định sát ngưỡng. Hai cấu hình này tính trên WSL và trên Windows cho cùng số. Riêng vector cạnh + LogReg (C1, L1 họ cạnh) lệch giữa các lần chạy tới chữ số thập phân thứ ba; số của C1 và L1 họ cạnh tính trên WSL, bảng chốt cấu hình truyền thống tính trên Windows (Roberts + LogReg C=1: 0.9311 ở C1, 0.9315 ở bảng chốt). L10 trên Windows vẫn cho "thay" (chênh 0.005364 > ĐLC 0.005117). Nguyên nhân lệch ở vector cạnh chưa kiểm.

Ghi thêm: `results/select_traditional/table.md` chạy trên Windows ở bước đánh giá cuối, nên dòng Cạnh Roberts + LogReg C=1 trong bảng này là 0.9315 ± 0.0084 (bản Windows), khác `results/C1/table.md`. **[đo]**

### Cách chạy

- Cài thư viện: `bash scripts/setup_env.sh`. Ảnh gốc có sẵn trong `data/raw/`; tải lại và kiểm SHA-256: `bash scripts/download_data.sh`.
- Mọi lệnh chạy từ gốc repo, với `PYTHONUTF8=1` (`scripts/run_all.sh` tự đặt).
- Chạy lại toàn bộ theo thứ tự chuẩn: `bash scripts/run_all.sh`. Thứ tự này đặt `select_traditional` trước L10 và dựng lại `table_selected.md` sau L10 (`python -m src.experiments.quocduy.select --tables`), vì L10 ghi đè `trad_color` trong `results/select_traditional/selected.json`.
- Theo người: `python -m src.run --who thaiduy|quocduy|khoa|chung-truoc|chung-sau`. Lưới bổ sung của mỗi người: thêm `--new`. Xem trước các bước: `--dry-run`. Mọi mã: `python -m src.run --list`. Sinh `results/OWNERS.md`: `python -m src.run --owners`.
- Theo mã: `python -m src.run M1 M2 S2`.
- Mỗi bước chạy trong một tiến trình riêng, log nối vào `logs/<bước>.log`.
- Lưới chạy lại là chạy tiếp: cấu hình đã có trong `results/<mã>/records.jsonl` được bỏ qua. Lệnh huấn luyện CNN luôn kèm `--resume`: run đã có `checkpoints/<run>/best.keras` thì dùng lại trọng số. `FRESH=1` xóa `data/cache/`; `RETRAIN=1` xóa `checkpoints/` để huấn luyện lại.
- Mọi siêu tham số nằm ở `src/params.py`.
- Notebook `notebooks/phan1_thaiduy.ipynb`, `notebooks/phan2_quocduy.ipynb`, `notebooks/phan3_khoa.ipynb`, `notebooks/chung.ipynb` chỉ hiển thị kết quả đã lưu và tính lại nhanh vài số, không ghi vào `results/`.

### Quy tắc chọn

- **Truyền thống** (L4a–c, L5, L6, L9, L10): chỉ thay cấu hình đã chốt khi cấu hình mới hơn nó quá một ĐLC CV của cấu hình đã chốt; bằng hoặc kém thì giữ ("chưa đủ cơ sở phân biệt"). Quy tắc ghi trước khi chạy, cài ở `keep_or_replace` trong `src/experiments/chung/grid.py`. Mỗi lưới in quyết định ra `results/<mã>/table_rule.md`. Quyết định "thay" được ghi vào `results/select_traditional/selected.json` (hàm `adopt`).
- **CNN** (L11–L14): chọn ô có trung bình macro-F1 val qua 3 seed (42, 43, 44) cao nhất; bằng nhau thì lấy ô đứng trước (`pick_cell` trong `src/experiments/chung/grid.py`). Quy tắc chọn CNN (trung bình 3 seed cao nhất trên val) được đặt sau khi đã xem kết quả lưới, nên lựa chọn CNN có thể lạc quan hơn một quy tắc ghi trước; đây là hạn chế. **[lập luận]**
- Lưới bộ tối ưu L13, L14 đặt sau khi xem thử nghiệm sơ bộ. SGD lr 1e-1 không đưa vào lưới vì ở thử nghiệm sơ bộ (LeNet) đa số run đoán một lớp. Số liệu của thử nghiệm sơ bộ không nằm trong `results/`. **[lập luận]**
- Biến thể CNN dùng cho đánh giá cuối là ô được chọn ở L13, L14 (`final_run` trong `src/models/cnn/runs.py`; ghi lại ở `CNN_FINAL` trong `src/params.py`).

---

## 2. Dữ liệu và chia tập (phần chung)

### Dữ liệu gốc

- Bộ BananaImageBD, Version 2, phần phân loại giống, tải từ Mendeley Data. `scripts/download_data.sh` tải file zip và kiểm SHA-256 với giá trị Mendeley công bố.
- 4 lớp, 2471 ảnh (`results/data/near_duplicates.json`): Bangla Kola 444, Champa Kola 994, Sabri Kola 509, Sagor Kola 524 (`results/data/data_stats.json`). Lớp đông nhất gấp khoảng 2.2 lần lớp ít nhất, nên dùng macro-F1 làm chỉ số chính.
- Đọc ảnh nhận cả `.jpg` và `.JPG`, luôn resize về 256×256 (`src/core/data.py`), không giả định mọi ảnh đều đúng 256×256. Ảnh được cache vào `data/cache/`.

### Chia tập

- Lệnh: `python -m src.experiments.chung.split_data` (bước `chung-truoc`). Chia stratified 70/15/15 với seed 42 (`SPLIT`, `SEED` trong `src/params.py`), ghi `data/splits/train.csv`, `data/splits/val.csv`, `data/splits/test.csv`.
- Số ảnh mỗi tập (`results/data/data_stats.json`, hình `results/figures/data_split_counts.png`, ảnh mẫu `results/figures/data_samples.png`):

| Tập | Bangla Kola | Champa Kola | Sabri Kola | Sagor Kola | Tổng |
|---|---|---|---|---|---|
| train | 311 | 695 | 356 | 367 | 1729 |
| val | 66 | 150 | 76 | 79 | 371 |
| test | 67 | 149 | 77 | 78 | 371 |

- CNN học 1729 ảnh train; nhóm truyền thống học lại trên train+val (2100 ảnh) trước khi chấm test (ghi ở tiêu đề `results/G/table.md`).

### Ảnh gần trùng

- Cùng lệnh trên tính perceptual hash (pHash 64 bit) cho 2471 ảnh và đếm cặp ảnh theo khoảng cách Hamming (`results/data/near_duplicates.json`, hình `results/figures/near_duplicates_by_distance.png`, `results/figures/near_duplicates_closest_pairs.png`).

| Ngưỡng Hamming | Số cặp | Cặp khác lớp | Cặp train-test | Cặp train-val | Cặp val-test | Ảnh test có ảnh gần trùng trong train |
|---|---|---|---|---|---|---|
| = 0 | 3 | 0 | 0 | 1 | 0 | 0 |
| ≤ 2 | 42 | 1 | 7 | 8 | 2 | 7 |
| ≤ 4 | 383 | 10 | 83 | 86 | 15 | 44 |
| ≤ 6 | 1527 | 56 | 336 | 355 | 62 | 103 |

- Chọn Hamming ≤ 2 làm ngưỡng "gần trùng chắc chắn", ≤ 4 làm cận trên: trên hình theo từng mức, Hamming ≤ 2 là cùng một quả chụp lại gần như y hệt; từ 4 trở lên phần lớn là hai quả khác nhau có bố cục giống nhau. **[đo]** `results/figures/near_duplicates_by_distance.png`.
- pHash không bắt được trường hợp cùng một quả chụp ở tư thế khác, nên số cặp trên là cận dưới. Ghi vào hạn chế. **[lập luận]**
- Ảnh hưởng của ảnh gần trùng tới kết quả: xem D1b (mục 6) và `results/final/table_near_duplicates.md`.

---

## 3. Phần của Nguyễn Thái Duy (màu, toán tử cạnh, KNN, phân đoạn)

Chạy cả phần: `python -m src.run --who thaiduy` (M1–M6, C1, P1–P4, S1, S2, L1-mau, L1-canh). Lưới bổ sung: `python -m src.run --who thaiduy --new` (L5, L6, L10).

### M1–M6: đặc trưng màu

- **Cấu hình chung.** Đặc trưng ở `src/features/color.py`: Hist RGB (3×32), Hist HSV (8,8,8), Hist H-S (8,8), moment màu (9 chiều), màu chủ đạo (k-means, k=3), CCV và Hist 64 màu (4 mức mỗi kênh). Mỗi đặc trưng chấm bằng hai bộ phân lớp cố định: KNN k=5, Euclidean, z-score; LogReg C=1, z-score. Tinh chỉnh siêu tham số để riêng cho P1–P3, L1 và `select_traditional`. Phép biến đổi ở `src/core/transforms.py`.
- **Lệnh.** `python -m src.experiments.thaiduy.color` (tất cả) hoặc `python -m src.experiments.thaiduy.color --only M3`; tương đương `python -m src.run M1 M2 M3 M4 M5 M6`.
- **Kết quả.** `results/M1/table.md` … `results/M6/table.md`; hình `results/figures/M1_shuffle.png`, `results/figures/M2_brightness.png`, `results/figures/M3_bins.png`, `results/figures/M4_color_features.png`, `results/figures/M5_ccv.png`, `results/figures/M6_grayscale.png`.

**M1. Histogram có bỏ qua bố cục không?** Xáo trộn lưới 4×4 trên ảnh chấm. Hist RGB, Hist HSV và moment màu sụt đúng +0.000. CCV sụt +0.082 (KNN) và +0.052 (LogReg). HOG sụt +0.687 và +0.699; cạnh Sobel sụt +0.658 và +0.688. Kết luận: histogram và moment không mang thông tin vị trí; HOG và vector cạnh phụ thuộc vị trí. **[đo]** `results/M1/table.md`.

**M2. HSV có bền với độ sáng hơn RGB không?** Nhân kênh V với 0.6 và 1.4. Với V×0.6: Hist RGB sụt +0.764 đến +0.873; Hist HSV (8,8,8) vẫn sụt +0.663 đến +0.673; Hist H-S chỉ sụt +0.000 (KNN) và +0.027 (LogReg). Kết luận: chuyển sang HSV chưa đủ, phải bỏ hẳn kênh V khỏi đặc trưng. **[đo]** `results/M2/table.md`.

**M3. Số bin ảnh hưởng thế nào?** Hist RGB 4 bin mỗi kênh kém rõ (KNN 0.9358 ± 0.0154, LogReg 0.9140 ± 0.0148); từ 8 đến 256 bin các mức gần ngang nhau. Hist HSV 16×16×16 (4096 chiều, 87% phần tử bằng 0): KNN giảm còn 0.9166 ± 0.0150 nhưng LogReg vẫn 0.9916 ± 0.0042. Kết luận: dùng (8,8,8) cho Hist HSV (`HSV_BINS` trong `src/params.py`); L6 kiểm lại với lưới bộ phân lớp đầy đủ. **[đo]** `results/M3/table.md`.

**M4. So sánh các đặc trưng màu.** Moment màu (9 chiều) với KNN đạt 0.9716 ± 0.0084 nhưng với LogReg chỉ 0.9079 ± 0.0093. Hist HSV + LogReg cao nhất bảng: 0.9913 ± 0.0051. Kết luận: thứ hạng đặc trưng đổi theo bộ phân lớp, nên mỗi đặc trưng phải chấm bằng cả KNN và LogReg. **[đo]** `results/M4/table.md`.

**M5. CCV có hơn histogram cùng mức lượng tử không?** So với Hist 64 màu: LogReg 0.9752 ± 0.0058 so với 0.9683 ± 0.0082 (chênh nhỏ hơn ĐLC); KNN 0.9465 ± 0.0112 so với 0.9656 ± 0.0098 (CCV kém hơn). Khi xáo trộn 4×4, CCV sụt +0.052 đến +0.082, histogram sụt ≤ +0.003. Kết luận: CCV nhạy với bố cục như dự đoán, nhưng ở tham số mặc định không hơn histogram. L10 dò tham số của CCV. **[đo]** `results/M5/table.md`. Giải thích: ảnh một quả chuối trên nền trơn có hầu hết điểm ảnh cùng màu nằm trong vùng liên thông lớn, nên phần "không liên kết" gần như rỗng. **[lập luận]**

**M6. Bỏ màu thì còn phân biệt được không?** Chế độ "học xám, chấm xám": đặc trưng màu sụt +0.038 đến +0.232; HOG gần như không đổi (LogReg 0.9865 ± 0.0049). Kết luận: bốn giống phân biệt được bằng hình dạng lẫn màu. **[đo]** `results/M6/table.md`. S2 cho thấy một phần của con số này đến từ nền ảnh.

### P1–P4: KNN

- **Cấu hình.** Ba đặc trưng đại diện: moment màu (9 chiều), Hist HSV (512 chiều), HOG 64×128 (3780 chiều). 5-fold CV.
- **Lệnh.** `python -m src.experiments.thaiduy.knn` hoặc `python -m src.experiments.thaiduy.knn --only P4`; tương đương `python -m src.run P1 P2 P3 P4`.
- **Kết quả.** `results/P1/table.md`, `results/P1/table_all_k.md`, `results/P2/table.md`, `results/P2/table_rank_agreement.md`, `results/P3/table.md`, `results/P4/table.md`, `results/P4/table_scaling.md`; hình `results/figures/P1_knn_k.png`, `results/figures/P2_metrics.png`, `results/figures/P3_weights.png`, `results/figures/P4_knn_algorithms.png`.

**P1. Quy tắc k = số lớp + 1 có tốt không?** k=1 tốt nhất ở cả ba đặc trưng: moment 0.9772 ± 0.0029, Hist HSV 0.9753 ± 0.0053, HOG 0.9665 ± 0.0110; k=31 thấp nhất. Kết luận: chọn k bằng CV; lưới L1 quét k ∈ {1, 3, 5, 7, 9}. **[đo]** `results/P1/table.md`. Giải thích: các lớp tách nhau rõ và mỗi quả thường được chụp nhiều lần ở tư thế gần giống nhau, nên láng giềng gần nhất hầu như luôn cùng lớp; tăng k kéo thêm điểm xa, phần nhiều thuộc lớp đông nhất. **[lập luận]**

**P2. Độ đo và chuẩn hóa.** Sau khi chuẩn hóa về vector đơn vị, Euclidean và cosine cho cùng tập 10 láng giềng ở 100.0% ảnh truy vấn (chưa chuẩn hóa: 11.2% với moment, 18.1% với Hist HSV), và cùng macro-F1 (moment 0.9698, Hist HSV 0.9364, HOG 0.9542). Manhattan tốt nhất trên HOG (0.9782 ± 0.0075). Hellinger trên Hist HSV đạt 0.9756 ± 0.0146. Kết luận: lưới L1 dùng Euclidean và Manhattan trên z-score, Euclidean trên vector đơn vị (đặc trưng đơn) và Hellinger (histogram). **[đo]** `results/P2/table.md`, `results/P2/table_rank_agreement.md`.

**P3. Ưu tiên điểm gần có giúp lớp ít ảnh không?** Chênh macro-F1 giữa hai cách bình chọn nhỏ hơn ĐLC ở mọi dòng; lớn nhất ở moment màu k=15: 0.9551 ± 0.0080 (bình chọn số đông) so với 0.9613 ± 0.0063 (ưu tiên điểm gần). Kết luận: chưa đủ cơ sở phân biệt; giữ cả hai cách trong lưới L1. **[đo]** `results/P3/table.md`.

**P4. Brute Force, K-D Tree hay Ball Tree?** Kết quả cây trùng brute ở mọi trường hợp. Với 3780 chiều, dự đoán 420 ảnh: brute 76.2 ms, K-D Tree 2318.0 ms. Với 9 chiều và 1680 điểm tham chiếu, chênh thời gian ở mức nhiễu đo (bảng chính: brute 2.3 ms, K-D Tree 3.4 ms; bảng phụ: brute 5.3 ms, K-D Tree 5.0 ms). Từ 8400 điểm, K-D Tree nhanh hơn rõ (5.9 ms so với 25.5 ms). Kết luận: cây chỉ có lợi khi ít chiều và tập tham chiếu lớn; với dữ liệu này dùng brute (`KNN_DEFAULT` trong `src/params.py`). **[đo]** `results/P4/table.md`, `results/P4/table_scaling.md`.

### C1: toán tử cạnh và nhiễu

- **Câu hỏi.** Toán tử nào bền với nhiễu? Dự đoán: Prewitt, Sobel (có làm trơn) bền hơn Roberts; Laplacian (bậc hai) nhạy nhất.
- **Cấu hình.** Vector cạnh 512 chiều: tổng độ lớn gradient theo 256 hàng và 256 cột (`src/features/edge.py`). Bốn toán tử Roberts, Prewitt, Sobel, Laplacian. Nhiễu Gauss σ ∈ {2, 5, 10, 20} trên ảnh chấm. KNN k=5 và LogReg mặc định.
- **Lệnh.** `python -m src.experiments.thaiduy.edge` (hoặc `python -m src.run C1`).
- **Kết quả.** `results/C1/table.md`, `results/C1/table_feature_change.md`, hình `results/figures/C1_edge_noise.png`.
- **Kết luận.** Thay đổi tương đối của vector ở σ = 5: Prewitt 0.43, Sobel 0.46, Roberts 1.00, Laplacian 2.16. Ở σ = 2, độ sụt macro-F1 theo đúng thứ tự đó (Prewitt, Sobel +0.023 đến +0.223; Roberts +0.461 đến +0.671; Laplacian +0.601 đến +0.825). Từ σ = 10 mọi toán tử sụt ≥ +0.798. Khớp dự đoán. Ngoài dự đoán: vector "tổng theo hàng/cột" rất kém bền với mọi toán tử. Lưới nhiễu có mức σ = 2 vì từ σ = 10 các toán tử không còn phân biệt được. Trên ảnh gốc, Roberts + LogReg cao nhất (0.9311 ± 0.0092, bản WSL; xem mục 1). **[đo]** `results/C1/table.md`, `results/C1/table_feature_change.md`.

### L1 họ màu và họ cạnh

- **Câu hỏi.** Trong lưới đầy đủ, mỗi lựa chọn của KNN và LogReg có hơn mọi phương án thay thế không?
- **Cấu hình.** Mọi đặc trưng màu (6 loại) và 4 vector cạnh × mọi cấu hình KNN (k ∈ {1, 3, 5, 7, 9} × bình chọn số đông/ưu tiên điểm gần × các cặp độ đo-chuẩn hóa `KNN_SCALINGS`) và LogReg (C ∈ {0.01, 0.1, 1, 10, 100}). 35 đến 45 cấu hình mỗi đặc trưng.
- **Lệnh.** `python -m src.experiments.thaiduy.color_grid` (mã L1-mau, ghi `results/L1/records/mau.json`); `python -m src.experiments.thaiduy.edge_grid` (mã L1-canh, ghi `results/L1/records/canh.json`). Bảng dựng ở bước chung L1 (mục 6).
- **Kết quả.** `results/L1/table_single.md`, `results/L1/table_knn.md`, `results/L1/table_knn_scale.md`, `results/L1/table_factors.md`.
- **Kết luận.** **[đo]**
  - k=1 tốt nhất trên 11/11 đặc trưng đơn (`results/L1/table_knn.md`). So từng cặp cấu hình chỉ khác k: k=3 kém k=1 ở 89.8% số cặp, k=9 kém ở 97.5% (`results/L1/table_factors.md`).
  - Manhattan hơn Euclidean (cùng z-score) ở 92.1% trong 710 cặp, trung bình +0.0230. Ưu tiên điểm gần hơn bình chọn số đông ở 78.1%, bằng ở 20.4% (k=1 cho hai cách như nhau), kém ở 1.5% trong 785 cặp, trung bình +0.0022. Vector đơn vị kém z-score ở 85.5% trong 110 cặp. Hellinger hơn z-score + Euclidean ở 97.5% trong 40 cặp trên histogram (`results/L1/table_factors.md`).
  - Họ màu: tốt nhất Hist HSV + LogReg C=0.1, 0.9913 ± 0.0051. Đây là cấu hình chọn ở L1 cho `trad_color`; sau đó L10 thay bằng CCV.
  - Họ cạnh: Roberts + KNN k=1, Manhattan đạt 0.9550 ± 0.0147, so với Prewitt 0.9527, Sobel 0.9524, Laplacian 0.9406 (`results/L1/table_single.md`). Chênh với Prewitt và Sobel nhỏ hơn ĐLC; giữ Roberts vì CV cao nhất. Đây là `trad_edge` (với k=1, hai cách bình chọn cho cùng kết quả; `selected.json` ghi bản ưu tiên điểm gần).

### S1: phương pháp phân đoạn

- **Câu hỏi.** Cách nào tách quả chuối khỏi nền tốt nhất, để dùng làm mask cho S2 và L5?
- **Cấu hình.** Ngưỡng toàn cục (T=127), Otsu trên ảnh xám, ngưỡng thích nghi, k-means màu (k=2), Otsu trên khoảng cách màu tới màu nền ở viền ảnh, và phương án thứ sáu thêm hậu xử lý hình thái (đóng/mở, giữ vùng liên thông lớn nhất, lấp lỗ). Code: `src/core/segmentation.py`; tham số `SEGMENT` trong `src/params.py`. Hậu xử lý do nhóm thêm, ngoài bài giảng.
- **Lệnh.** `python -m src.experiments.thaiduy.segment --only S1`.
- **Kết quả.** `results/S1/table.md` (400 ảnh, 100 ảnh mỗi lớp), hình `results/figures/S1_segmentation.png`.
- **Kết luận.** Otsu trên khoảng cách màu tới nền có ít mảnh rời nhất (trung vị 1) và ít lỗ thủng nhất (0.010) trong các phương pháp chưa hậu xử lý; ngưỡng toàn cục và ngưỡng thích nghi thủng nhiều (0.085 và 0.282). Thêm hậu xử lý thì còn 1 mảnh, không lỗ. Chọn cách này làm mask (`banana_mask`). Dữ liệu không có nhãn mask, nên cột IoU chỉ đo mức giống nhau giữa các phương pháp, không phải độ chính xác. **[đo]** `results/S1/table.md`.

### S2: thiên lệch nền với đặc trưng thủ công

- **Câu hỏi.** Mô hình dựa vào quả chuối hay vào nền ảnh?
- **Cấu hình.** Ba phiên bản ảnh: toàn ảnh; chỉ vùng chuối (nền tô màu trung vị); chỉ vùng nền (mask nới rộng 12 điểm ảnh, vùng chuối lấp bằng inpainting Telea, ngoài bài giảng). Ba cấu hình: Hist HSV (8,8,8) + LogReg C=0.1 (cấu hình màu chọn ở L1, đặt cố định trong code), HOG + LogReg C=0.1, Hist H-S + HOG + LogReg C=100. Thêm các phép thử không cần mask: chỉ dùng 4 góc ảnh 64×64; chỉ màu nền; chỉ diện tích quả; chỉ hình bóng.
- **Lệnh.** `python -m src.experiments.thaiduy.segment --only S2`.
- **Kết quả.** `results/S2/table.md`, `results/S2/table_corners.md`, `results/S2/table_extreme.md`, `results/S2/table_background_stats.md`, `results/S2/table_leak.md`; hình `results/figures/S2_background_bias.png`, `results/figures/S2_versions.png`, `results/figures/S2_corners.png`.
- **Kết luận.** **[đo]**
  - Chỉ vùng nền: cấu hình ghép vẫn đạt 0.9862 ± 0.0050, HOG 0.9797 ± 0.0086, Hist HSV 0.9335 ± 0.0077. Chỉ vùng chuối: ghép 0.9584 ± 0.0054, Hist HSV 0.9639 ± 0.0102, HOG 0.8844 ± 0.0090 (`results/S2/table.md`).
  - 4 góc ảnh: HOG + LogReg 0.9679 ± 0.0084. Chỉ 3 số màu Lab của nền + KNN: 0.9375 ± 0.0112. Chỉ tỉ lệ diện tích quả (1 số) + KNN: 0.6189 ± 0.0220 (`results/S2/table_corners.md`, `results/S2/table_extreme.md`).
  - Vết viền trên ảnh chỉ nền: gradient dọc viền vùng đã lấp bằng 1.18 lần (trung vị) gradient vùng nền xa quả (`results/S2/table_leak.md`).
  - Kết luận: mô hình dựa nhiều vào nền và bối cảnh chụp. Macro-F1 gần 1.0 là độ chính xác trên bộ dữ liệu này, không phải khả năng nhận diện giống chuối nói chung. Ghi là hạn chế chính.

### L5: vùng ảnh đưa vào rút đặc trưng

- **Câu hỏi.** Làm phẳng nền hoặc cắt theo quả có giúp không?
- **Cấu hình.** Ba mức: nền phẳng; cắt theo khung bao của mask S1 (lề 12% mỗi phía, `L5_CROP_MARGIN`); cả hai. Mức toàn ảnh lấy từ L1. Mỗi mức × 11 đặc trưng đơn + 6 cặp màu + HOG × lưới bộ phân lớp của L1. Cấu hình tốt nhất theo CV của mỗi mức được chấm thêm trên test gốc và test nền hoán đổi (`src/core/stress.py`).
- **Lệnh.** `python -m src.experiments.thaiduy.grid --only L5` (hoặc `python -m src.run L5`).
- **Kết quả.** `results/L5/table.md`, `results/L5/table_features.md`, `results/L5/table_rule.md`.
- **Kết luận.** Toàn ảnh: CV 0.9964 ± 0.0031, test 1.0000, nền hoán đổi 0.4099. Nền phẳng: CV 0.9928 ± 0.0029, test 0.9906, nền hoán đổi 0.9217. Cắt nhưng giữ nền: nền hoán đổi 0.1757. Theo quy tắc 1 ĐLC, giữ cấu hình toàn ảnh (mọi mức đều có CV thấp hơn). Làm phẳng nền làm mô hình bền với đổi nền nhưng không tăng CV, vì CV và test cùng bối cảnh chụp. **[đo]** `results/L5/table.md`, `results/L5/table_rule.md`.

### L6: số bin histogram × bộ phân lớp

- **Câu hỏi.** Với lưới bộ phân lớp đầy đủ, số bin khác có tốt hơn (8,8,8) không?
- **Cấu hình.** Hist RGB 16/32/64 bin, Hist HSV 4/8/16 bin, Hist H-S 4/8/16 bin mỗi kênh (`COLOR_BINS_GRID`) × lưới L1. Ba mức đã có ở L1 không chạy lại.
- **Lệnh.** `python -m src.experiments.thaiduy.grid --only L6`.
- **Kết quả.** `results/L6/table.md`, `results/L6/table_rule.md`.
- **Kết luận.** Tốt nhất: Hist HSV 16×16×16 + LogReg C=0.1, 0.9927 ± 0.0034, hơn cấu hình đã chốt (0.9913 ± 0.0051) +0.0013, nhỏ hơn một ĐLC. Giữ (8,8,8). **[đo]** `results/L6/table_rule.md`.

### L10: tham số màu chủ đạo và CCV

- **Câu hỏi.** Màu chủ đạo và CCV ở tham số mặc định (M4, M5) có bị đánh giá thấp không?
- **Cấu hình.** Số màu chủ đạo k ∈ {2, 3, 4, 5, 8}; CCV với mức lượng tử {2, 4, 8} mỗi kênh × ngưỡng liên kết {0.5%, 1%, 2%} (`DOMINANT_GRID`, `CCV_GRID`). Mỗi đặc trưng dùng riêng và ghép với HOG, với lưới bộ phân lớp của L1. Cấu hình thắng theo quy tắc được ghi vào `results/select_traditional/selected.json`.
- **Lệnh.** `python -m src.experiments.thaiduy.grid --only L10`, sau đó `python -m src.experiments.quocduy.select --tables` để dựng lại `results/select_traditional/table_selected.md`.
- **Kết quả.** `results/L10/table.md`, `results/L10/table_rule.md`.
- **Kết luận.** CCV (8 mức, ngưỡng 0.5%) + LogReg C=10 đạt 0.9967 ± 0.0020, so với cấu hình chọn ở L1 cho `trad_color` (Hist HSV + LogReg C=0.1, 0.9913 ± 0.0051): chênh +0.0054, lớn hơn ĐLC 0.0051. Quyết định: thay `trad_color` bằng CCV. Đây là quyết định sát ngưỡng (xem mục 1). Với `trad_fusion`, CCV + HOG đạt 0.9938 ± 0.0028, kém cấu hình đã chốt: giữ. **[đo]** `results/L10/table_rule.md`.

---

## 4. Phần của Hoàng Quốc Duy (HOG, Logistic Regression, ghép, đánh giá và chọn mô hình)

Chạy cả phần: `python -m src.run --who quocduy` (C2–C5, P5 (ghi cả P6), `select_traditional`, L1-hinh, L3, I1). Lưới bổ sung: `python -m src.run --who quocduy --new` (L4a, L4b, L4c). L3 và L4a đọc `results/L1/records/mau.json`, `results/L1/records/canh.json` của Thái Duy; I1 đọc run CNN của Khoa. Không chạy `--who quocduy` sau L10: bước `select_traditional` ghi đè `trad_color` trong `selected.json` về Hist HSV.

### C2–C5: HOG và ghép đặc trưng

- **Cấu hình chung.** HOG theo bài giảng (`src/features/hog.py`): ảnh xám 64×128, cell 8×8, block 2×2 cell, 9 bin, chia phiếu cho hai bin gần nhất, chuẩn hóa block L2, 3780 chiều (`HOG` trong `src/params.py`). Có tùy chọn bỏ chuẩn hóa block, phiếu cứng, ảnh màu. KNN k=5 và LogReg mặc định, 5-fold CV.
- **Lệnh.** `python -m src.experiments.quocduy.shape` hoặc `python -m src.experiments.quocduy.shape --only C3`; tương đương `python -m src.run C2 C3 C4 C5`.
- **Kết quả.** `results/C2/table.md`, `results/C2/table_feature_change.md`, `results/C2/table_saturation.md`, `results/C3/table.md`, `results/C3/table_variants.md`, `results/C4/table.md`, `results/C4/table_hist_scaling.md`, `results/C5/table.md`; hình `results/figures/C2_hog_brightness.png`, `results/figures/C3_hog_params.png`, `results/figures/C4_occlusion.png`, `results/figures/C5_fusion.png`.

**C2. Chuẩn hóa block có làm HOG bền với độ sáng không?** V×0.6: HOG có chuẩn hóa sụt +0.009 (KNN) và +0.004 (LogReg); bỏ chuẩn hóa sụt +0.394 và +0.079. V×1.4: có chuẩn hóa sụt +0.163 và +0.215; bỏ chuẩn hóa chỉ -0.032 và +0.057. Khớp khi làm tối, trái dự đoán khi làm sáng. Giải thích: V×1.4 làm 68.7% điểm ảnh bão hòa (ảnh gốc 0.5%) và 14.1% số cell mất gradient (ảnh gốc 0.2%); đây không còn là phép nhân tuyến tính mà chuẩn hóa block khử được. **[đo]** `results/C2/table.md`, `results/C2/table_saturation.md`, `results/C2/table_feature_change.md`.

**C3. Tham số HOG.** Với LogReg, phần lớn cấu hình nằm trong một ĐLC của nhau (64×128, cell 8, 9 bin: 0.9853 ± 0.0042; 128×128, cell 8, 9 bin: 0.9861 ± 0.0040). Cell 16×16 trên ảnh 64×128 kém rõ (0.9588 đến 0.9598). Phiếu cứng: LogReg ngang (0.9855 ± 0.0042), KNN kém (0.9280 ± 0.0085 so với 0.9462 ± 0.0074). Ảnh màu: 0.9817 ± 0.0053. Kết luận: giữ cấu hình của bài giảng; chỉ tỉ lệ cell so với kích thước ảnh có tác dụng đo được. L4c kiểm lại với lưới bộ phân lớp đầy đủ. **[đo]** `results/C3/table.md`, `results/C3/table_variants.md`.

**C4. Che 25% diện tích.** Với z-score, Hist RGB rơi về 0.0853 ± 0.0004 và Hist HSV + KNN về 0.0773 ± 0.0026; HOG còn 0.7837 ± 0.0295 (KNN) và 0.7936 ± 0.0274 (LogReg). Khi bỏ z-score hoặc dùng Hellinger, Hist HSV + KNN chỉ sụt +0.032 và +0.012 (0.9638 ± 0.0135 sau khi che). Kết luận: histogram sụt mạnh chủ yếu do bước z-score (bin màu đen gần như luôn bằng 0 trên ảnh huấn luyện), không phải do tính toàn cục. **[đo]** `results/C4/table.md`, `results/C4/table_hist_scaling.md`.

**C5. Cách ghép màu và HOG.** Chuẩn hóa từng phần (z-score từng chiều rồi chia mỗi phần cho căn bậc hai số chiều của phần đó) giúp KNN rõ: Hist H-S + HOG từ 0.9476 ± 0.0093 (z-score chung) lên 0.9772 ± 0.0050; Hist HSV + moment + HOG từ 0.9452 ± 0.0079 lên 0.9854 ± 0.0090. Với LogReg hai cách gần ngang (Hist H-S + HOG: 0.9890 ± 0.0029 so với 0.9921 ± 0.0031). Kết luận: dùng chuẩn hóa từng phần cho ghép; L1 so hai cách ở siêu tham số tốt nhất. **[đo]** `results/C5/table.md`.

### P5, P6: bộ phân lớp tuyến tính

- **Câu hỏi.** P5: KNN và LogReg tốn thời gian ở đâu? P6: biên tuyến tính có yếu ở đặc trưng ít chiều không?
- **Lệnh.** `python -m src.experiments.quocduy.linear` (hoặc `python -m src.run P5`; P5 ghi cả P6).
- **Kết quả.** `results/P5/table.md`, `results/P6/table.md`; hình `results/figures/P5_time.png`, `results/figures/P6_linear_vs_knn.png`.
- **Kết luận.** P5, HOG: KNN huấn luyện 82.4 ms, dự đoán 0.2764 ms/ảnh; LogReg huấn luyện 523.9 ms, dự đoán 0.0151 ms/ảnh. P6, LogReg trừ KNN: moment (9 chiều) -0.064, Hist HSV (512 chiều) +0.027, HOG (3780 chiều) +0.039. Kết luận: KNN không tốn huấn luyện nhưng dự đoán chậm; biên tuyến tính yếu ở 9 chiều. Bộ phân lớp phải chọn riêng cho từng đặc trưng. **[đo]** `results/P5/table.md`, `results/P6/table.md`.

### Chốt cấu hình truyền thống (`select_traditional`)

- **Câu hỏi.** Mỗi họ đặc trưng (màu, cạnh, HOG, ghép) dùng cấu hình nào?
- **Cấu hình.** Quét KNN (k ∈ {1, 3, 5}, Euclidean/Manhattan/Hellinger, hai cách bình chọn) và C của LogReg trên các đặc trưng ứng viên, 5-fold CV. Mỗi họ lấy cấu hình CV cao nhất.
- **Lệnh.** `python -m src.experiments.quocduy.select`; chỉ dựng lại bảng từ `selected.json`: `python -m src.experiments.quocduy.select --tables`.
- **Kết quả.** `results/select_traditional/selected.json`, `results/select_traditional/table.md`, `results/select_traditional/table_selected.md`, `results/select_traditional/trad_*/`.
- **Bốn cấu hình đang chốt** (`results/select_traditional/table_selected.md`) **[đo]**:

| Vai trò | Cấu hình | Macro-F1 (5-fold) |
|---|---|---|
| `trad_color` | CCV (8 mức, ngưỡng 0.5%) + LogReg C=10 (L10 thay Hist HSV + LogReg C=0.1) | 0.9967 ± 0.0020 |
| `trad_edge` | Cạnh Roberts + KNN k=1, Manhattan, ưu tiên điểm gần | 0.9550 ± 0.0147 |
| `trad_hog` | HOG 64×128 + LogReg C=0.1 | 0.9861 ± 0.0069 |
| `trad_fusion` | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 0.9964 ± 0.0031 |

- Bước này chạy trên Windows CPU ngày 08/12 (mục 1).

### L1 họ HOG và ghép

- **Câu hỏi.** Ghép màu với HOG hay với vector cạnh? Cách ghép nào, bộ phân lớp nào?
- **Cấu hình.** HOG × lưới bộ phân lớp; 6 đặc trưng màu × 5 đặc trưng hình dạng (4 vector cạnh, HOG) = 30 cặp, mỗi cặp 50 cấu hình (2 cách ghép × KNN và LogReg). Toàn lưới L1 có 1925 cấu hình trên 41 bộ đặc trưng.
- **Lệnh.** `python -m src.experiments.quocduy.grid --only L1-hinh` (ghi `results/L1/records/hog.json`, `results/L1/records/ghep.json`).
- **Kết quả.** `results/L1/table_top.md`, `results/L1/table_top_features.md`, `results/L1/table_fusion.md`, `results/L1/table_fusion_hog.md`, `results/L1/table_fusion_best.md`, `results/L1/table_fusion_by_c.md`, `results/L1/table_clf.md`, `results/L1/table_matrix.md`; hình `results/figures/L1_fusion_matrix.png`.
- **Kết luận.** **[đo]**
  - Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần đứng hạng 1/1925 (0.9964 ± 0.0031); 9 cấu hình nằm trong một ĐLC của nó, không cấu hình nào hơn (`results/L1/table_top.md`).
  - Ghép với HOG cao hơn màu riêng ở cả 6 đặc trưng màu (ví dụ Hist HSV 0.9913 → 0.9962). Ghép với vector cạnh luôn thấp hơn ghép với HOG; Hist HSV ghép với cạnh còn thấp hơn Hist HSV riêng (0.9883 đến 0.9899) (`results/L1/table_fusion.md`, `results/L1/table_fusion_hog.md`).
  - Khi mỗi cách ghép dùng siêu tham số tốt nhất của nó, chuẩn hóa từng phần tốt hơn ở 26/30 cặp với cả KNN và LogReg (`results/L1/table_fusion_best.md`). So cùng C thì kết luận đổi dấu theo C (LogReg C=0.01: -0.2597; C=100: +0.0121), vì chuẩn hóa từng phần làm đặc trưng nhỏ đi nên cần C lớn hơn. Vì vậy so hai cách ở siêu tham số tốt nhất của từng cách (`results/L1/table_fusion_by_c.md`).
  - KNN cho macro-F1 cao nhất ở 20/41 bộ đặc trưng, LogReg ở 21/41 (`results/L1/table_clf.md`). Với Hist H-S + HOG, LogReg 0.9964 so với KNN 0.9898 (`results/L1/table_top_features.md`): cấu hình ghép dùng LogReg.

### L3: chọn theo CV hay theo test

- **Câu hỏi.** Nếu chọn cấu hình theo test thì điểm báo cáo lạc quan bao nhiêu?
- **Cấu hình.** Mỗi cấu hình của L1 chấm thêm trên test. Chỉ để kiểm chứng quy trình, không dùng để chọn.
- **Lệnh.** `python -m src.experiments.quocduy.grid --only L3`.
- **Kết quả.** `results/L3/table.md`, `results/L3/table_short.md`, hình `results/figures/L3_cv_vs_test.png`.
- **Kết luận.** Mức lạc quan (test của cấu hình chọn theo test trừ test của cấu hình chọn theo CV): màu +0.0035, cạnh +0.0090, HOG +0.0035, ghép +0.0000 (cả hai đạt 1.0000). Tương quan hạng Spearman giữa CV và test từ 0.7580 (màu) đến 0.9511 (cạnh). Kết luận: chọn trên test làm điểm lạc quan ở các họ đặc trưng đơn; giữ quy tắc chọn theo CV. **[đo]** `results/L3/table_short.md`.

### L4a–c: lưới bổ sung của phần truyền thống

- **Lệnh.** `python -m src.experiments.quocduy.grid_l4 --only L4a L4b L4c` (xem trước số cấu hình: thêm `--dry-run`).
- **Kết quả.** `results/L4a/table.md`, `results/L4a/table_sets.md`, `results/L4a/table_selected.md`, `results/L4a/table_rule.md`, `results/L4b/table.md`, `results/L4b/table_rule.md`, `results/L4c/table.md`, `results/L4c/table_rule.md`.

**L4a. C của LogReg có cần vượt biên 100 của L1 không?** Thêm C ∈ {1000, 10000} trên 41 bộ đặc trưng (142 cấu hình). Với ghép chuẩn hóa từng phần, 23/30 bộ có C tốt nhất ở biên trên của L1; thêm mức mới chỉ tăng nhiều nhất +0.0026. `trad_fusion` với C=10000 đạt 0.9951 ± 0.0028, kém C=100 (0.9964 ± 0.0031). Mọi cấu hình đã chốt được giữ. Dòng `trad_color` của bảng quy tắc so với Hist HSV, là cấu hình đang chốt lúc chạy L4a (trước L10). **[đo]** `results/L4a/table.md`, `results/L4a/table_selected.md`, `results/L4a/table_rule.md`.

**L4b. Ghép ba phần màu + cạnh + HOG có hơn không?** 24 bộ ba phần và 4 bộ cạnh + HOG, mỗi bộ dùng lưới ghép của L1 và C mở rộng (1512 cấu hình; số cấu hình của L4a–c theo docstring `src/experiments/quocduy/grid_l4.py`). Tốt nhất: Hist HSV + Cạnh Laplacian + HOG + LogReg C=100, 0.9963 ± 0.0023, kém cấu hình đã chốt -0.0002. Giữ. **[đo]** `results/L4b/table_rule.md`.

**L4c. Tham số HOG với lưới bộ phân lớp đầy đủ.** 12 biến thể HOG × lưới đặc trưng đơn (495 cấu hình). Tốt nhất: HOG 128×128, cell 8, 12 bin + LogReg C=0.01, 0.9871 ± 0.0045, hơn `trad_hog` +0.0009, nhỏ hơn ĐLC 0.0069. Giữ HOG 64×128 của bài giảng. **[đo]** `results/L4c/table_rule.md`.

### I1: accuracy so với macro-F1

- **Câu hỏi.** Accuracy có che khuất lớp kém khi dữ liệu lệch lớp không?
- **Cấu hình.** Các mô hình học trên dữ liệu gốc (lệch lớp), cả mô hình yếu (KNN k=31, moment màu, cạnh) và bộ "luôn đoán lớp đông nhất". Truyền thống chấm out-of-fold 5-fold; CNN đọc kết quả val trong `results/cnn/`. Dòng `a_lenet_frac25` dùng run cơ sở (64×64, Adam lr 1e-3, lô 32).
- **Lệnh.** `python -m src.experiments.quocduy.imbalance` (hoặc `python -m src.run I1`).
- **Kết quả.** `results/I1/table.md`, hình `results/figures/I1_accuracy_vs_macro_f1.png`.
- **Kết luận.** Luôn đoán Champa Kola: accuracy 0.402, macro-F1 0.143. HOG + KNN k=31: accuracy 0.884, macro-F1 0.871, recall Sagor chỉ 0.552. Ở mô hình mạnh hai chỉ số gần bằng nhau (ghép: 0.997 và 0.996). Kết luận: dùng macro-F1 làm chỉ số chính và báo cáo kèm recall thấp nhất. Các mô hình tốt nhất có accuracy trên 0.99 nên phải thêm mô hình yếu mới thấy hiện tượng. **[đo]** `results/I1/table.md`.

---

## 5. Phần của Nguyễn Anh Khoa (CNN)

Chạy cả phần: `python -m src.run --who khoa` (huấn luyện lưới cơ sở và các run 25%, 50% dữ liệu, rồi N1, N2, N7, N8, S2CNN). Lưới bổ sung: `python -m src.run --who khoa --new` (L9, L11, L12, L13, L14; L13 cần L11, L14 cần L12).

- **Kiến trúc** (`src/models/cnn/models.py`). `a_lenet`: kiểu LeNet-5, học từ đầu: Conv(6, 5×5) → MaxPool → Conv(16, 5×5) → MaxPool → Flatten → Dense(120) → Dense(84) → Softmax(4); lớp Rescaling(1/255) nằm trong mô hình. `a_vgg16`: phần tích chập VGG16 ImageNet đóng băng (ảnh 224, trừ trung bình ImageNet) + đầu Flatten → Dense(1024) → Dense(256) → Softmax(4). Đầu ra thân đóng băng được tính trước một lần và cache trong `data/cache/`.
- **Huấn luyện** (`src/models/cnn/train.py`). Cross-entropy, Adam hoặc SGD momentum 0.9, dừng sớm theo macro-F1 val, giữ trọng số tốt nhất, checkpoint mỗi epoch. Mặc định (`CNN_TRAIN` trong `src/params.py`): `a_lenet` lr 1e-3, tối đa 60 epoch, patience 10; `a_vgg16` lr 1e-4, tối đa 40 epoch, patience 8; lô 32. Ví dụ: `python -m src.models.cnn.train --model a_lenet --size 128 --tag s128 --resume`.
- **Kết quả mỗi run.** `results/cnn/<run>/` (metrics, history, đường cong). Bảng mọi run: `results/cnn/table_runs.md` (bước chung). Trọng số: `checkpoints/<run>/best.keras` (với `a_vgg16` chỉ commit `best.keras` của run được chọn, seed 42, vì mỗi file khoảng 99 MiB; các run khác chỉ có `state.json`).

### L11: ảnh vào × learning rate của `a_lenet`

- **Câu hỏi.** `a_lenet` nên dùng ảnh vào cỡ nào và lr nào?
- **Cấu hình.** Ảnh vào {32, 64, 128} × lr {1e-2, 1e-3, 1e-4}, Adam, lô 32: 9 ô × 3 seed.
- **Lệnh.** `python -m src.experiments.khoa.grid_cnn --only L11`.
- **Kết quả.** `results/L11/table_a_lenet.md`, `results/L11/metrics.json`.
- **Kết luận.** Chọn `a_lenet_s128` (128×128, lr 1e-3): val 0.9633 ± 0.0035. Hai ô lr 1e-3 còn lại gần ngang (32×32: 0.9627 ± 0.0074; 64×64: 0.9625 ± 0.0038). lr 1e-2 không ổn định: nhiều seed dừng ở macro-F1 0.1440, tức đoán toàn lớp đông nhất. Test (chỉ báo cáo): seed 42 0.9802; 3 seed 0.9712 ± 0.0064. **[đo]** `results/L11/table_a_lenet.md`.

### L12: learning rate của `a_vgg16` đóng băng

- **Cấu hình.** lr {1e-2, 1e-3, 1e-4, 1e-5}, Adam, lô 32: 4 ô × 3 seed.
- **Lệnh.** `python -m src.experiments.khoa.grid_cnn --only L12`.
- **Kết quả.** `results/L12/table_a_vgg16.md`, `results/L12/metrics.json`.
- **Kết luận.** Chọn `a_vgg16_lr1e-3`: val 0.9899 ± 0.0024. lr 1e-4 nằm trong một ĐLC (0.9883 ± 0.0037); lr 1e-5 kém rõ (0.9523 ± 0.0078). Test (chỉ báo cáo): seed 42 0.9868; 3 seed 0.9867 ± 0.0024. **[đo]** `results/L12/table_a_vgg16.md`.

### L13: bộ tối ưu × kích thước lô của `a_lenet`

- **Cấu hình.** Quanh ô chọn ở L11: Adam ở lr của ô đó, và SGD momentum 0.9 ở lr ×10, ×1, ×0.1 (1e-2, 1e-3, 1e-4) × lô {16, 32, 64}: 12 ô × 3 seed (`OPT_GRID`, `BATCH_GRID`). Lưới duyệt ngày 07/12, chạy xong 04:35 ngày 08/12. Lưới bộ tối ưu L13, L14 đặt sau khi xem thử nghiệm sơ bộ. SGD lr 1e-1 không đưa vào lưới vì ở thử nghiệm sơ bộ (LeNet) đa số run đoán một lớp.
- **Lệnh.** `python -m src.experiments.khoa.grid_cnn --only L13`.
- **Kết quả.** `results/L13/table_a_lenet.md`, `results/L13/metrics.json`.
- **Kết luận.** Chọn `a_lenet_s128_sgd1e-3_b16` (SGD lr 1e-3, lô 16): val 0.9689 ± 0.0027, cao hơn ô L11 (0.9633 ± 0.0035). Nhưng test của ô này là 0.9583 (seed 42) và 0.9583 ± 0.0005 (3 seed), thấp hơn ô L11 (0.9712 ± 0.0064, `results/L11/table_a_lenet.md`). Đây là ví dụ thật của việc chọn theo val không bảo đảm test; không coi là cải thiện. Theo quy tắc, ô này là biến thể `a_lenet` dùng cho đánh giá cuối. Ô SGD lr 1e-4, lô 64 không ổn định (seed 43 dừng ở 0.1440). **[đo]** `results/L13/table_a_lenet.md`.

### L14: bộ tối ưu × kích thước lô của `a_vgg16`

- **Cấu hình.** Như L13, quanh ô chọn ở L12 (lr 1e-3): 12 ô × 3 seed. Cùng ngày chạy với L13.
- **Lệnh.** `python -m src.experiments.khoa.grid_cnn --only L14`.
- **Kết quả.** `results/L14/table_a_vgg16.md`, `results/L14/metrics.json`.
- **Kết luận.** Chọn `a_vgg16_lr1e-3_adam1e-3_b16` (Adam lr 1e-3, lô 16): val 0.9910 ± 0.0016, cao hơn ô L12 (0.9899 ± 0.0024) chưa tới một ĐLC; coi như ngang. Test: seed 42 0.9933; 3 seed 0.9879 ± 0.0038 (chỉ báo cáo). SGD lr 1e-2 không học được: val trung bình 0.0983 đến 0.1465, loss NaN ở lô 16. Nguyên nhân (đặc trưng VGG chưa chuẩn hóa) mới là giả thuyết. **[đo]** `results/L14/table_a_vgg16.md`; nguyên nhân: **[lập luận]**.

### N1: số tham số

- **Câu hỏi.** Số tham số tính tay theo công thức có khớp Keras không? Tham số tập trung ở đâu?
- **Lệnh.** `python -m src.experiments.khoa.cnn --only N1`.
- **Kết quả.** `results/N1/table.md`, `results/N1/table_totals.md`, hình `results/figures/N1_params.png`.
- **Kết luận.** Tính tay khớp `model.summary()` ở mọi lớp. `a_lenet` (ảnh vào 128) có 1628216 tham số, trong đó lớp fc1 chiếm 1614840. `a_vgg16` có 40669252 tham số, 25954564 được huấn luyện (phần đầu). **[đo]** `results/N1/table.md`, `results/N1/table_totals.md`.

### N2: lượng dữ liệu

- **Câu hỏi.** Học từ đầu có cần nhiều dữ liệu hơn transfer learning không?
- **Cấu hình.** Run cơ sở (`a_lenet` 64×64, lr 1e-3; `a_vgg16` lr 1e-4) học trên 25%, 50%, 100% tập train, chấm val.
- **Lệnh.** `python -m src.experiments.khoa.cnn --only N2` (sau khi huấn luyện các run `*_frac25`, `*_frac50`).
- **Kết quả.** `results/N2/table.md`, hình `results/figures/N2_learning_curve.png`.
- **Kết luận.** `a_lenet`: 0.923 → 0.955 → 0.968 (tăng +0.045). `a_vgg16`: 0.970 → 0.967 → 0.988 (tăng +0.017). Mô hình học từ đầu phụ thuộc lượng dữ liệu nhiều hơn. **[đo]** `results/N2/table.md`.

### N7: đặc trưng thủ công so với embedding của CNN

- **Cấu hình.** Học trên train, chấm val, với KNN k=5 và LogReg. Phần thủ công dùng Hist HSV (không phải CCV), HOG, Hist H-S + HOG.
- **Lệnh.** `python -m src.experiments.khoa.cnn --only N7`.
- **Kết quả.** `results/N7/table.md`, hình `results/figures/N7_embedding.png`.
- **Kết luận.** Embedding VGG16 ImageNet (trung bình 7×7, chưa học trên chuối) + LogReg: 0.986, không hơn Hist HSV + LogReg (0.997) hay ghép (0.998). Embedding Dense(256) của `a_vgg16` + KNN: 0.990. Trên bộ dữ liệu này, embedding chưa học trên chuối không hơn đặc trưng thủ công. **[đo]** `results/N7/table.md`.

### N8: độ bền của CNN và mô hình truyền thống

- **Cấu hình.** Mô hình học trên ảnh sạch, chấm val sau 12 phép biến đổi.
- **Lệnh.** `python -m src.experiments.khoa.cnn --only N8`.
- **Kết quả.** `results/N8/table.md`, hình `results/figures/N8_robustness.png`.
- **Kết luận.** CNN bền với nhiễu (σ=20: `a_lenet` 0.967, `a_vgg16` 0.955; ghép H-S + HOG chỉ 0.101). Khi che 25%, ghép giữ 0.918, `a_vgg16` 0.862, `a_lenet` 0.407. Xáo trộn 4×4 làm `a_vgg16` còn 0.128, vì Flatten gắn mỗi trọng số với một vị trí cố định. Không mô hình nào bền với mọi phép. **[đo]** `results/N8/table.md`; giải thích về Flatten: **[lập luận]**.

### L9: embedding VGG16 ImageNet với lưới bộ phân lớp của L1

- **Câu hỏi.** Embedding ImageNet đóng băng, dùng như một đặc trưng, có thay được cấu hình ghép không?
- **Cấu hình.** VGG16 ImageNet, trung bình 7×7 (512 chiều) × lưới đặc trưng đơn của L1 (KNN 30, LogReg 5 cấu hình), 5-fold CV trên train+val. Test chỉ chấm cho cấu hình chọn theo CV.
- **Lệnh.** `python -m src.experiments.khoa.grid_cnn --only L9`.
- **Kết quả.** `results/L9/table.md`, `results/L9/table_rule.md`.
- **Kết luận.** LogReg C=1 đạt 0.9928 ± 0.0012, kém `trad_fusion` (0.9964 ± 0.0031) -0.0036. Giữ. Test của cấu hình này 0.9965 (chỉ báo cáo). **[đo]** `results/L9/table_rule.md`, `results/L9/table.md`.

### S2 với CNN (S2CNN)

- **Câu hỏi.** CNN dựa vào quả hay vào nền?
- **Cấu hình.** Hai CNN đã chốt, học trên ảnh đầy đủ, chấm 371 ảnh val ở ba phiên bản: toàn ảnh, chỉ vùng chuối, chỉ vùng nền (quả bị xóa bằng inpainting Telea; mask S2).
- **Lệnh.** `python -m src.experiments.khoa.segment_cnn --only S2CNN` (hoặc `python -m src.run S2CNN`).
- **Kết quả.** `results/S2/cnn_metrics.json`, `results/S2/table_cnn.md`.
- **Kết luận.** `a_vgg16`: toàn ảnh 0.9933, chỉ chuối 0.9254, chỉ nền 0.8681. `a_lenet`: toàn ảnh 0.9695, chỉ chuối 0.9340, chỉ nền 0.2043. `a_vgg16` đoán đúng phần lớn ảnh khi chỉ còn nền, nên cũng dựa nhiều vào nền như mô hình truyền thống. `a_lenet` chỉ nền rất thấp; chưa đếm lớp dự đoán trên ảnh chỉ nền nên chưa giải thích được. **[đo]** `results/S2/cnn_metrics.json`.

### Grad-CAM

- **Mục đích.** Xem vùng ảnh `a_lenet` dựa vào khi cho điểm lớp. Grad-CAM nằm ngoài bài giảng.
- **Code.** `app/core.py` (`Model.gradcam`: trọng số mỗi kênh là trung bình gradient của điểm lớp trước softmax, trên lớp tích chập cuối); tab 3 của demo (`app/app.py`). Hình cho slide: hàm `gradcam_fig` trong `src/reporting/slides/khoa.py`, ghi `slides/figures/gradcam_bangla.png` và `slides/figures/gradcam_sabri_xoa_qua.png`. Ảnh chụp demo: `results/figures/demo_gradcam.png`.
- **Quan sát.** Grad-CAM của `a_lenet` sáng ở nền, quả gần như không sáng. Chưa giải thích được, không khẳng định nguyên nhân. **[lập luận]**

---

## 6. Phần chung

Chạy: `python -m src.run --who chung-truoc` (môi trường, chia dữ liệu, D1) và `python -m src.run --who chung-sau` (bảng run CNN, gộp L1, đánh giá cuối, hình lỗi, nhánh G, D2, tổng hợp, mô hình demo, báo cáo, slide).

### D1: rò rỉ khi tăng cường ảnh trước lúc chia tập

- **Câu hỏi.** Tăng cường ảnh rồi mới chia tập thì kết quả bị thổi phồng bao nhiêu?
- **Cấu hình.** Chỉ dùng train+val (2100 ảnh), không chạm test. Mỗi ảnh gốc thêm 1 bản lật ngang và 1 bản xoay. Ba cách, lặp 5 lần chia 80/20: (a) tăng cường rồi chia; (b) chia rồi chỉ tăng cường phần huấn luyện, chấm trên ảnh gốc; (c) chia theo ảnh gốc rồi tăng cường cả hai phía. (a) và (c) có cùng thành phần tập chấm, nên (a) − (c) là phần thổi phồng do rò rỉ. Phần phụ D1b: so StratifiedKFold với StratifiedGroupKFold giữ các ảnh gần trùng (pHash) trong cùng fold.
- **Lệnh.** `python -m src.experiments.chung.data_d1` (hoặc `python -m src.run D1`).
- **Kết quả.** `results/D1/table.md`, `results/D1/table_near_duplicates.md`, `results/D1/metrics.json`, hình `results/figures/D1_leakage.png`.
- **Kết luận.** **[đo]**
  - Hist HSV: accuracy (a) 0.9992 ± 0.0009 (KNN k=1) và 0.9987 ± 0.0006 (LogReg); thổi phồng (a) − (c) +0.021 và +0.009, lớn hơn ĐLC. Histogram gần như không đổi khi lật/xoay, nên bản tăng cường của ảnh chấm nằm trong phần huấn luyện là "đáp án có sẵn".
  - HOG: (a) − (c) chỉ +0.005 (KNN) và +0.000 (LogReg), chưa phân biệt được với 0, vì bản lật/xoay cho vector HOG khác hẳn. Rò rỉ chỉ gây hại khi đặc trưng bất biến với phép tăng cường. Vector cạnh: +0.034.
  - D1b: chênh macro-F1 giữa hai cách chia nằm trong khoảng -0.007 đến +0.002, nhỏ hơn ĐLC giữa các fold (`results/D1/table_near_duplicates.md`). Giữ cách chia stratified ngẫu nhiên.
  - Quyết định: không dùng bản Augmented; chia trên ảnh gốc trước.

### D2: Version 1 hay Version 2 của bộ dữ liệu

- **Câu hỏi.** Thêm các ảnh chỉ có ở Version 1 vào phần huấn luyện có giúp không?
- **Cấu hình.** Tải ảnh gốc Version 1, tìm ảnh chỉ có ở một phiên bản, kiểm gần trùng bằng pHash, thêm vào phần huấn luyện của 4 cấu hình đã chốt. Tập đánh giá giữ nguyên.
- **Lệnh.** `python -m src.experiments.chung.data_d2` (hoặc `python -m src.run D2`).
- **Kết quả.** `results/D2/table.md`, `results/D2/table_versions.md`.
- **Kết luận.** Version 1 có 2512 ảnh, nhiều hơn Version 2 (2471) đúng 41 ảnh Champa Kola, không ảnh nào gần trùng (Hamming ≤ 2) với ảnh Version 2. Thêm 41 ảnh làm CV đổi -0.0019 đến -0.0000; test không tốt lên (`trad_fusion` từ 1.0000 xuống 0.9976). Giữ Version 2. **[đo]** `results/D2/table_versions.md`, `results/D2/table.md`.

### L1 gộp và bảng mọi run CNN

- **Lệnh.** `python -m src.experiments.chung.grid --only L1` (nối `results/L1/records/` thành `results/L1/metrics.json` rồi dựng bảng; thêm `--tables` để chỉ dựng lại bảng); `python -m src.experiments.chung.grid --only RUNS` (mã `cnn`, ghi `results/cnn/table_runs.md`).
- **Kết quả.** Bảng L1 ở mục 3 và mục 4; `results/L1/summary.json`; `results/cnn/table_runs.md`, `results/cnn/summary_rows.json`. Lưới L1 có 1925 cấu hình (`results/L1/table_top.md`).

### Đánh giá cuối trên test (`final`)

- **Cấu hình.** 6 mô hình đã chốt: 4 cấu hình truyền thống (học lại trên train+val, 2100 ảnh) và 2 CNN (biến thể chọn ở L13, L14, seed 42, học trên train 1729 ảnh). Số ảnh học ghi ở tiêu đề `results/G/table.md`. KTC 95% bằng bootstrap 2000 lần trên ảnh test (`BOOTSTRAP_N` trong `src/params.py`). Test (371 ảnh) chỉ dùng ở bước này và các bảng chỉ để báo cáo.
- **Lệnh.** `python -m src.experiments.chung.final_eval` (chỉ dựng lại bảng: `--tables`); phân tích lỗi `python -m src.experiments.chung.error_analysis`; hình lỗi `python -m src.experiments.chung.error_figs`.
- **Kết quả.** `results/final/table.md`, `results/final/summary.json`, `results/final/errors.csv`, `results/final/test_predictions.npz`, `results/final/test_probs.npz`, `results/final/table_error_pairs.md`, `results/final/table_hard_images.md`, `results/final/table_error_context.md`, `results/final/table_near_duplicates.md`; hình `results/figures/final_test_macro_f1.png`, `results/figures/final_errors_all.png`, `results/figures/errors_<mô hình>.png`.

| Mô hình | Macro-F1 test | KTC 95% | Ảnh sai / 371 | Lúc chọn |
|---|---|---|---|---|
| `trad_color`: CCV (8 mức, ngưỡng 0.5%) + LogReg C=10 | 0.9965 | [0.9884; 1.0000] | 1 | 0.9967 ± 0.0020 (CV) |
| `trad_edge`: Cạnh Roberts + KNN k=1 | 0.9641 | [0.9437; 0.9824] | 12 | 0.9550 ± 0.0147 (CV) |
| `trad_hog`: HOG 64×128 + LogReg C=0.1 | 0.9899 | [0.9765; 1.0000] | 3 | 0.9861 ± 0.0069 (CV) |
| `trad_fusion`: Hist H-S + HOG + LogReg C=100 | 1.0000 | [1.0000; 1.0000] | 0 | 0.9964 ± 0.0031 (CV) |
| `a_lenet` (`a_lenet_s128_sgd1e-3_b16`) | 0.9583 | [0.9357; 0.9780] | 14 | 0.9689 ± 0.0027 (TB 3 seed val) |
| `a_vgg16` (`a_vgg16_lr1e-3_adam1e-3_b16`) | 0.9933 | [0.9826; 1.0000] | 2 | 0.9910 ± 0.0016 (TB 3 seed val) |

- **Kết luận.** **[đo]** `results/final/table.md`
  - `trad_fusion` đúng 371/371. KTC [1.0000; 1.0000] suy biến vì không có ảnh sai, không có nghĩa là chắc chắn đúng 100%.
  - Một ảnh sai tương ứng 0.27% accuracy; các cấu hình tốt nhất cách nhau vài ảnh, nên phải đọc kèm KTC.
  - Kết quả CNN là seed 42. Test 3 seed của `a_vgg16` là 0.9879 ± 0.0038, thấp hơn 0.9933 của seed 42 (`results/L14/table_a_vgg16.md`).
  - Cặp nhầm nhiều nhất cộng trên 6 mô hình: Sagor → Bangla (10 lượt), Sagor → Champa (8 lượt) (`results/final/table_error_pairs.md`). Ảnh `Sabri_Kola_5.jpg` bị 4/6 mô hình đoán sai (`results/final/table_hard_images.md`).
  - Ảnh test có ảnh gần trùng trong train+val (Hamming ≤ 2): 9 ảnh; `trad_fusion` đúng cả hai nhóm, `a_vgg16` accuracy 0.8889 ở nhóm có và 0.9972 ở nhóm không có. Không thấy ảnh gần trùng làm kết quả tốt lên (`results/final/table_near_duplicates.md`).
  - Hình lỗi của `trad_fusion` dùng ảnh sai out-of-fold trên train+val, vì mô hình không sai ảnh test nào (`src/experiments/chung/error_figs.py`).

### Nhánh G: pipeline trên test và bộ kiểm tra khó

- **Câu hỏi.** Ngoài ảnh test gốc, 6 mô hình đã chốt bền đến đâu?
- **Cấu hình.** Bộ kiểm tra khó (`src/core/stress.py`): 6 phiên bản biến đổi của tập test: nền hoán đổi (mask theo mô hình nền bậc hai, chỉ dùng để tạo ảnh kiểm thử), V×0.6, V×1.4, nhiễu σ=10, xoay +30°, che 25%. Điểm bền là trung bình macro-F1 trên 6 phiên bản. CNN nạp trọng số từ `checkpoints/`, không huấn luyện lại.
- **Lệnh.** `python -m src.core.stress` (sinh bộ kiểm tra khó), `python -m src.experiments.chung.pipeline` (hoặc `python -m src.run G`; chỉ dựng lại bảng: `--tables`; bỏ qua cấu hình đã có: `SKIP_DONE=1 bash scripts/run_all.sh chung-sau`).
- **Kết quả.** `results/G/table.md`, `results/G/summary.json`, `results/G/<mô hình>/`; ảnh mẫu `results/figures/E_stress_examples.png`.
- **Kết luận.** Điểm bền: `a_vgg16` 0.8971 cao nhất, `a_lenet` 0.7961, `trad_fusion` 0.7276, `trad_color` 0.5504 thấp nhất. Nền hoán đổi làm `trad_fusion` còn 0.4099 và `trad_hog` còn 0.1449. Nhiễu σ=10 làm `trad_fusion` còn 0.1716, trong khi `a_lenet` giữ 0.9546. Che 25%: `trad_fusion` 0.9587, `a_lenet` 0.3890. Mô hình đúng nhất trên ảnh gốc không phải mô hình bền nhất; kết luận phải theo từng phép thử. **[đo]** `results/G/table.md`.

### Demo và các bước tổng hợp

- **Xuất mô hình demo.** `python -m src.experiments.chung.export_demo` ghi `models/a_lenet.keras` (biến thể chốt `a_lenet_s128_sgd1e-3_b16`), `models/trad_best.joblib` (`trad_fusion`, học trên train+val) và `models/models.json`. `a_vgg16` không xuất được vì file vượt giới hạn 50 MB.
- **Chạy demo.** `python app/app.py` (giao diện Gradio 7 tab: dự đoán, so sánh mô hình, Grad-CAM, thử độ bền, nhiều ảnh, đánh giá theo metric, kết quả thực nghiệm); `python app/app.py --image <ảnh> --model trad_best` cho một ảnh trên dòng lệnh. Ảnh chụp: `results/figures/demo_screenshot.png`, `results/figures/demo_metric.png`, `results/figures/demo_gradcam.png`. Demo ghi rõ mô hình chỉ đáng tin với ảnh một quả chuối trên nền trơn (kết luận của S2).
- **Tổng hợp.** `python -m src.experiments.chung.summarize` ghi `results/summary.csv`, `results/summary.md` (chạy sau L10 và `select --tables`, theo `scripts/run_all.sh`). `python -m src.experiments.chung.hand_calc` sinh số cho các ví dụ tính tay trong báo cáo (`results/hand_calc/`).

---

## 7. Bảng quyết định

| Quyết định | Phương án thay thế | Bằng chứng | Nhãn |
|---|---|---|---|
| Dùng ảnh gốc Version 2, chia stratified 70/15/15 | Version 1; chia theo nhóm ảnh gần trùng | `results/D2/table.md`; `results/D1/table_near_duplicates.md` | [đo] |
| Không dùng bản Augmented; chia trên ảnh gốc trước | Tăng cường rồi chia | `results/D1/table.md`: Hist HSV thổi phồng +0.021 (KNN), +0.009 (LogReg) | [đo] |
| macro-F1 là chỉ số chính | Accuracy | `results/I1/table.md`: luôn đoán lớp đông nhất có accuracy 0.402, macro-F1 0.143 | [đo] |
| Chọn trên CV (truyền thống) / val (CNN), không chọn trên test | Chọn trên test | `results/L3/table_short.md`: lạc quan +0.0035 đến +0.0090 ở họ đặc trưng đơn | [đo] |
| Đặc trưng màu bền độ sáng: Hist H-S (bỏ V) | Hist HSV đủ 3 kênh | `results/M2/table.md` | [đo] |
| KNN: k chọn bằng CV (k=1), Manhattan trên z-score, brute | k = số lớp + 1; Euclidean; K-D Tree, Ball Tree | `results/P1/table.md`, `results/L1/table_factors.md`, `results/P4/table.md` | [đo] |
| HOG theo bài giảng (64×128, cell 8, 9 bin, chuẩn hóa block L2) | 11 biến thể khác | `results/C3/table.md`, `results/L4c/table_rule.md` | [đo] |
| Ghép màu với HOG, chuẩn hóa từng phần, LogReg | Ghép với vector cạnh; z-score chung; KNN | `results/L1/table_fusion.md`, `results/L1/table_fusion_best.md`, `results/L1/table_top_features.md` | [đo] |
| `trad_fusion` = Hist H-S + HOG + LogReg C=100 | Các cấu hình khác của L1; L4a–c, L5, L9, L10 | `results/L1/table_top.md` (hạng 1/1925); `results/L4a/table_rule.md`, `results/L4b/table_rule.md`, `results/L5/table_rule.md`, `results/L9/table_rule.md`, `results/L10/table_rule.md`: giữ | [đo] |
| `trad_color` = CCV (8 mức, ngưỡng 0.5%) + LogReg C=10 | Hist HSV + LogReg C=0.1 (chọn ở L1) | `results/L10/table_rule.md`: +0.0054 > ĐLC 0.0051, sát ngưỡng | [đo] |
| `trad_edge` = Roberts + KNN k=1, Manhattan | Prewitt, Sobel, Laplacian | `results/L1/table_single.md`: chênh nhỏ hơn ĐLC, Roberts CV cao nhất | [đo] |
| Mask cho S2, L5: Otsu trên khoảng cách màu tới nền + hậu xử lý | Ngưỡng toàn cục, Otsu xám, ngưỡng thích nghi, k-means | `results/S1/table.md` | [đo] |
| Biến thể CNN: `a_lenet_s128_sgd1e-3_b16`, `a_vgg16_lr1e-3_adam1e-3_b16` | Các ô khác của L11–L14 | `results/L13/table_a_lenet.md`, `results/L14/table_a_vgg16.md`; quy tắc đặt sau khi xem lưới | [đo] (quy tắc: [lập luận]) |
| Demo dùng `a_lenet` và `trad_fusion` | `a_vgg16`; `trad_color` | File `a_vgg16` vượt 50 MB (`src/experiments/chung/export_demo.py`); `trad_color` chỉ hơn `trad_fusion` 0.0003 CV, trong ĐLC | [lập luận] |
| Ghi thiên lệch nền là hạn chế chính | - | `results/S2/table.md`, `results/S2/cnn_metrics.json`, `results/G/table.md` | [đo] |

## 8. Hạn chế ghi nhận

- Mô hình dựa nhiều vào nền và bối cảnh chụp (S2, S2CNN, L5, nhánh G). Muốn đánh giá đúng khả năng nhận diện giống cần ảnh chụp ở bối cảnh khác. **[đo]** `results/S2/table.md`, `results/S2/cnn_metrics.json`.
- Val và test chỉ có 371 ảnh; các cấu hình tốt nhất cách nhau vài ảnh. **[đo]** `results/final/table.md`.
- Quy tắc chọn CNN đặt sau khi xem kết quả lưới; lưới L13, L14 đặt sau thử nghiệm sơ bộ (mục 1). **[lập luận]**
- Quyết định L10 sát ngưỡng; số của vector cạnh + LogReg lệch giữa WSL và Windows tới chữ số thập phân thứ ba (mục 1).
- Số ảnh gần trùng theo pHash là cận dưới; dữ liệu không có nhãn mask nên chưa đo được IoU thật của phân đoạn. **[lập luận]**

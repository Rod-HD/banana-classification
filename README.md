# Nhận diện giống chuối từ ảnh: Đồ án CS231

Nhận diện 4 giống chuối Bangladesh (Bangla Kola, Champa Kola, Sabri Kola, Sagor Kola) từ ảnh. Đồ án chỉ dùng các phương pháp trong bài giảng CS231: đặc trưng màu (histogram, moment, màu chủ đạo, CCV), vector cạnh (Roberts, Prewitt, Sobel, Laplacian), HOG, KNN, Logistic Regression, CNN (LeNet học từ đầu, VGG16 transfer learning đóng băng) và phân đoạn tách nền. Các phương pháp được so sánh qua 26 thí nghiệm kiểm chứng và các lưới chọn cấu hình (L1, L3-L6, L9-L14), để mỗi lựa chọn chính đều có số liệu so với phương án thay thế. Kết quả cuối là 6 mô hình: 4 truyền thống, 2 CNN.

- **Input:** ảnh chụp chuối. **Output:** giống chuối dự đoán và xác suất từng lớp.
- Kế hoạch thực nghiệm: [docs/ke-hoach-thuc-nghiem.md](docs/ke-hoach-thuc-nghiem.md)
- Nhật ký thực nghiệm (đã làm gì, vì sao, bằng chứng): [docs/nhat-ky-thuc-nghiem.md](docs/nhat-ky-thuc-nghiem.md)
- Báo cáo: [report/report.pdf](report/report.pdf) (LaTeX, template UIT: [report/latex/](report/latex/); bản [.docx](report/report.docx), [.md](report/report.md)) · Slide Beamer style UIT: bản nộp [slides/bao-cao-do-an-nop.pdf](slides/bao-cao-do-an-nop.pdf) (chỉ các trang chính), bản đủ có phụ lục [slides/bao-cao-do-an.pdf](slides/bao-cao-do-an.pdf) ([.tex](slides/bao-cao-do-an.tex), [bản kèm lời thuyết trình](slides/bao-cao-do-an-ghi-chu.pdf), [.pptx](slides/bao-cao-do-an.pptx)) · Kịch bản thuyết trình và câu hỏi dự trù: [docs/kich-ban-thuyet-trinh.md](docs/kich-ban-thuyet-trinh.md) · Hỏi đáp chi tiết: [docs/hoi-dap-bao-ve.md](docs/hoi-dap-bao-ve.md)
- Tổng hợp mọi kết quả: [results/summary.md](results/summary.md), [results/summary.csv](results/summary.csv)

## Ba phần của đồ án

Mỗi người: 4 mảng kiến thức và 2 mô hình cuối.

| Phần | Người phụ trách | 4 mảng kiến thức | Thí nghiệm | Mô hình cuối |
|---|---|---|---|---|
| 1 | Nguyễn Thái Duy (`thaiduy`) | màu; toán tử cạnh; KNN; phân đoạn (ngưỡng, Otsu) | M1-M6, C1, P1-P4, S1, S2, L1 họ màu và họ cạnh, L5, L6, L10 | `trad_color`, `trad_edge` |
| 2 | Hoàng Quốc Duy (`quocduy`) | HOG; Logistic Regression; ghép đặc trưng; đánh giá và chọn mô hình (I1, L3, quy tắc 1 ĐLC) | C2-C5, P5, P6, I1, L3, L1 họ HOG/ghép, chốt cấu hình truyền thống, L4a-L4c | `trad_hog`, `trad_fusion` |
| 3 | Nguyễn Anh Khoa (`khoa`) | LeNet; huấn luyện (SGD momentum, Adam, lr, lô, dừng sớm); transfer learning VGG16 và embedding; Grad-CAM, độ bền, S2 với CNN | N1, N2, N7, N8, L9, L11-L14, S2 với CNN, Grad-CAM | `a_lenet`, `a_vgg16` |

Phần chung (`chung`): chia dữ liệu, D1, D2, lưới L1 gộp, đánh giá cuối, nhánh G, phân tích lỗi, demo. Phần chung không tính vào khối lượng của ai; khi thuyết trình Quốc Duy nói mở đầu, bài toán, tổng quan, tổng kết, kết luận; Thái Duy nói dữ liệu, chia dữ liệu, độ đo; Khoa nói so sánh, độ bền, khác tài liệu tham khảo, demo. Chủ của từng mã: `python -m src.run --list` hoặc [results/OWNERS.md](results/OWNERS.md).

## Kết quả chính

Đánh giá cuối trên tập test (371 ảnh, không dùng để chọn cấu hình). Nhóm truyền thống học lại trên train+val (2100 ảnh) và chọn siêu tham số bằng 5-fold CV; CNN học trên train (1729 ảnh), chọn theo trung bình macro-F1 val của 3 seed, bảng dùng mô hình seed 42. Nguồn: [results/final/table.md](results/final/table.md).

<!-- T:results/final/table.md -->
| Nhóm | Mô hình | Macro-F1 test | KTC 95% (bootstrap) | Accuracy test | Số ảnh sai / 371 | Recall thấp nhất | Macro-F1 lúc chọn (5-fold CV hoặc val) |
|---|---|---|---|---|---|---|---|
| Truyền thống (màu) | CCV (8 mức, ngưỡng 0.5%) + LogReg C=10 | 0.9965 | [0.9884; 1.0000] | 0.9973 | 1 | 0.9872 (Sagor) | 0.9967 ± 0.0020 |
| Truyền thống (cạnh) | Cạnh Roberts + KNN k=1, Manhattan, ưu tiên điểm gần | 0.9641 | [0.9437; 0.9824] | 0.9677 | 12 | 0.8846 (Sagor) | 0.9550 ± 0.0147 |
| Truyền thống (HOG) | HOG 64×128 + LogReg C=0.1 | 0.9899 | [0.9765; 1.0000] | 0.9919 | 3 | 0.9851 (Bangla) | 0.9861 ± 0.0069 |
| Truyền thống (ghép) | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 1.0000 | [1.0000; 1.0000] | 1.0000 | 0 | 1.0000 (Bangla) | 0.9964 ± 0.0031 |
| CNN | a_lenet (biến thể: a_lenet_s128_sgd1e-3_b16) | 0.9583 | [0.9357; 0.9780] | 0.9623 | 14 | 0.9103 (Sagor) | 0.9689 ± 0.0027 (TB 3 seed val) |
| CNN | a_vgg16 (biến thể: a_vgg16_lr1e-3_adam1e-3_b16) | 0.9933 | [0.9826; 1.0000] | 0.9946 | 2 | 0.9851 (Bangla) | 0.9910 ± 0.0016 (TB 3 seed val) |
<!-- /T -->

- Mô hình đại diện của nhóm truyền thống: **Hist H-S + HOG + Logistic Regression**, hạng 1 lưới L1 (`trad_color` sau L10 có CV cao hơn 0.0003, nhỏ hơn ĐLC, nên coi như ngang); đúng 371/371 ( khoảng tin cậy [1.0000; 1.0000] là suy biến vì không có ảnh sai). CNN tốt nhất: **`a_vgg16`** (VGG16 đóng băng, Adam lr 1e-3, lô 16, sai 2 ảnh; seed 42 là seed có test cao nhất, trung bình 3 seed 0.9879 ± 0.0038).
- **Lưu ý quan trọng (thí nghiệm S2):** bộ dữ liệu có thiên lệch theo bối cảnh chụp. Chỉ dùng 4 góc ảnh 64×64, hầu như không chứa quả chuối, HOG + LogReg vẫn đạt macro-F1 0.968 (5-fold CV); `a_vgg16` chỉ nhìn vùng nền vẫn đạt 0.8681 trên val ([results/S2/cnn_metrics.json](results/S2/cnn_metrics.json)). Con số gần 100% là độ chính xác trên bộ dữ liệu này, không phải trong điều kiện chụp bất kỳ.

## Pipeline của 6 mô hình

Chung: ảnh RGB resize 256×256; chia 70/15/15 (train/val/test) phân tầng theo lớp, seed 42. Truyền thống chọn cấu hình bằng 5-fold CV trên train + val rồi học lại trên train + val; CNN học trên train, dừng sớm và chọn cấu hình theo macro-F1 trên val. Test chỉ để báo cáo.

| Mô hình | Pipeline | Cấu hình được chọn thế nào |
|---|---|---|
| `trad_color` | ảnh → lượng tử 8 mức mỗi kênh (512 màu) → CCV: mỗi màu tách phần liên kết (vùng liền ≥ 0.5% ảnh) và không liên kết, 1024 chiều → z-score → LogReg C=10 | L1 chọn họ màu; L10 dò số mức và ngưỡng của CCV; quy tắc "chỉ thay khi hơn quá 1 ĐLC" cho thay Hist HSV (sát ngưỡng) |
| `trad_edge` | ảnh xám → toán tử Roberts → độ lớn gradient → cộng theo 256 hàng và 256 cột (512 chiều) → z-score → KNN k=1, Manhattan | cả 4 toán tử (Sobel, Prewitt, Roberts, Laplacian) vào lưới L1; C1 đo riêng độ nhạy nhiễu |
| `trad_hog` | ảnh xám 64×128 → gradient → histogram 9 hướng mỗi cell 8×8 (phiếu chia cho 2 bin gần nhất) → chuẩn hóa L2 theo block 2×2, 3780 chiều → z-score → LogReg C=0.1 | tham số theo bài giảng (`HOG` trong `src/params.py`); C3, L4c dò tham số |
| `trad_fusion` | Hist H-S (8×8, bỏ kênh V) ghép HOG → z-score rồi nhân mỗi phần với 1/√(số chiều) → LogReg C=100 | hạng 1 trong 1925 cấu hình của L1 |
| `a_lenet` | ảnh 128×128 → chia 255 → Conv(6, 5×5) → MaxPool → Conv(16, 5×5) → MaxPool → Dense 120 → Dense 84 → Softmax 4 | học từ đầu, SGD momentum 0.9, lr 1e-3, lô 16; chọn qua L11, L13 (mỗi ô 3 seed) |
| `a_vgg16` | ảnh 224×224 → trừ trung bình ImageNet → thân VGG16 ImageNet đóng băng → Flatten → Dense 1024 → Dense 256 → Softmax 4 | transfer learning, chỉ học phần đầu, Adam lr 1e-3, lô 16; chọn qua L12, L14 (mỗi ô 3 seed) |

Phân đoạn tách nền (Otsu trên khoảng cách màu tới nền + hậu xử lý) không nằm trong 6 mô hình; nó dùng cho S1, S2, L5 để kiểm tra mô hình dựa vào quả hay vào nền.

## Lưới chọn cấu hình

Mỗi cấu hình đã chốt được đặt cạnh mọi tổ hợp thay thế. Code: `src/experiments/chung/grid.py` (phần dùng chung, gộp L1), `src/experiments/thaiduy/` (L1 họ màu và họ cạnh, L5, L6, L10), `src/experiments/quocduy/` (L1 họ HOG/ghép, L3, L4a-L4c), `src/experiments/khoa/` (L9, L11-L14).

- **L1** ([results/L1/](results/L1/)): 41 bộ đặc trưng (11 đặc trưng đơn, 30 cặp ghép màu × hình dạng) × mọi cấu hình KNN và Logistic Regression, 1925 cấu hình, chấm bằng 5-fold CV. Bảng so từng cặp phương án của một yếu tố khi mọi yếu tố khác giữ nguyên:

<!-- T:results/L1/table_factors.md -->
| Yếu tố | Phương án A | Phương án B | Số cặp cấu hình | Chênh macro-F1 trung bình (A - B) | A tốt hơn | Bằng nhau | B tốt hơn |
|---|---|---|---|---|---|---|---|
| Cách bình chọn KNN | ưu tiên điểm gần | bình chọn số đông | 785 | +0.0022 | 78.1% | 20.4% | 1.5% |
| Độ đo KNN (z-score) | Manhattan | Euclidean | 710 | +0.0230 | 92.1% | 0.0% | 7.9% |
| Chuẩn hóa cho KNN, đặc trưng histogram | Hellinger | z-score + Euclidean | 40 | +0.0072 | 97.5% | 0.0% | 2.5% |
| Chuẩn hóa cho KNN, đặc trưng đơn | vector đơn vị | z-score | 110 | -0.0253 | 14.5% | 0.0% | 85.5% |
| Cách ghép, KNN | chuẩn hóa từng phần | z-score chung | 600 | +0.0196 | 85.0% | 13.3% | 1.7% |
| Cách ghép, LogReg | chuẩn hóa từng phần | z-score chung | 150 | -0.0554 | 40.7% | 0.0% | 59.3% |
| Số láng giềng k=3 so với k=1 | k=3 | k=1 | 314 | -0.0049 | 10.2% | 0.0% | 89.8% |
| Số láng giềng k=5 so với k=1 | k=5 | k=1 | 314 | -0.0105 | 3.8% | 0.0% | 96.2% |
| Số láng giềng k=7 so với k=1 | k=7 | k=1 | 314 | -0.0156 | 3.2% | 0.0% | 96.8% |
| Số láng giềng k=9 so với k=1 | k=9 | k=1 | 314 | -0.0213 | 2.5% | 0.0% | 97.5% |
<!-- /T -->

- **L3** ([results/L3/](results/L3/)): chọn cấu hình theo CV hay theo test. Tập test ở đây chỉ dùng để kiểm chứng quy trình, các cấu hình đã chốt vẫn chọn theo CV.

<!-- T:results/L3/table_short.md -->
| Nhóm | Số cấu hình | CV của cấu hình chọn theo CV | Test của cấu hình chọn theo CV | Test cao nhất trong nhóm (chọn theo test) | Mức lạc quan | Số cấu hình có test cao hơn | Tương quan hạng CV và test (Spearman) |
|---|---|---|---|---|---|---|---|
| màu | 240 | 0.9913 | 0.9941 | 0.9976 | +0.0035 | 6 | 0.7580 |
| cạnh | 140 | 0.9550 | 0.9641 | 0.9731 | +0.0090 | 7 | 0.9511 |
| HOG | 45 | 0.9861 | 0.9899 | 0.9933 | +0.0035 | 1 | 0.8639 |
| ghép | 1500 | 0.9964 | 1.0000 | 1.0000 | +0.0000 | 0 | 0.9260 |
| tất cả | 1925 | 0.9964 | 1.0000 | 1.0000 | +0.0000 | 0 | 0.9205 |
<!-- /T -->

- **L4a-L4c, L5, L6, L9, L10** (hướng truyền thống): mỗi mã ghi phép so với cấu hình đã chốt ở `results/<mã>/table_rule.md`, theo quy tắc ghi trước khi chạy: chỉ thay khi hơn quá 1 độ lệch chuẩn CV. Chỉ L10 "thay": `trad_color` đổi từ Hist HSV sang CCV (+0.0054 so với ĐLC 0.0051, quyết định sát ngưỡng).
- **L11-L14** (CNN): kích thước ảnh, learning rate, bộ tối ưu (Adam, SGD momentum 0.9) và lô; mỗi ô 3 seed, chọn theo trung bình macro-F1 val của 3 seed. Quy tắc này và lưới bộ tối ưu được đặt sau khi đã xem kết quả, nên lựa chọn CNN có thể lạc quan hơn một quy tắc ghi trước (mục 4.6 và 6.3 của báo cáo). Ở L13, ô được chọn hơn theo val nhưng kém trên test: chọn theo val không bảo đảm test.

## Bộ kiểm tra khó (nhánh G)

6 mô hình cuối được chấm thêm trên 6 bản biến đổi của tập test: nền hoán đổi, V×0.6, V×1.4, nhiễu σ=10, xoay +30°, che 25%. **Điểm bền** là trung bình macro-F1 trên 6 bản (độ đo nhóm tự định nghĩa). Code: `src/core/stress.py`. Nguồn: [results/G/table.md](results/G/table.md).

<!-- T:results/G/table.md -->
| Nhóm | Mô hình | Macro-F1 val | Macro-F1 test | KTC 95% | Accuracy test | Số ảnh sai / 371 | Nền hoán đổi | V×0.6 | V×1.4 | Nhiễu σ=10 | Xoay +30° | Che 25% | Điểm bền |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Truyền thống (màu) | CCV (8 mức, ngưỡng 0.5%) + LogReg C=10 | 1.0000 | 0.9965 | [0.9884; 1.0000] | 0.9973 | 1 | 0.6356 | 0.1413 | 0.4690 | 0.7642 | 0.9930 | 0.2994 | 0.5504 |
| Truyền thống (cạnh) | Cạnh Roberts + KNN k=1, Manhattan, ưu tiên điểm gần | 0.9570 | 0.9641 | [0.9437; 0.9824] | 0.9677 | 12 | 0.7594 | 0.6907 | 0.9012 | 0.0850 | 0.7301 | 0.7548 | 0.6535 |
| Truyền thống (HOG) | HOG 64×128 + LogReg C=0.1 | 0.9834 | 0.9899 | [0.9765; 1.0000] | 0.9919 | 3 | 0.1449 | 0.9867 | 0.7755 | 0.4842 | 0.5051 | 0.8047 | 0.6169 |
| Truyền thống (ghép) | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 0.9976 | 1.0000 | [1.0000; 1.0000] | 1.0000 | 0 | 0.4099 | 0.9973 | 0.8562 | 0.1716 | 0.9716 | 0.9587 | 0.7276 |
| CNN | a_lenet | 0.9695 | 0.9583 | [0.9357; 0.9780] | 0.9623 | 14 | 0.7713 | 0.8834 | 0.9298 | 0.9546 | 0.8487 | 0.3890 | 0.7961 |
| CNN | a_vgg16 | 0.9933 | 0.9933 | [0.9826; 1.0000] | 0.9946 | 2 | 0.6875 | 0.9846 | 0.9753 | 0.9815 | 0.8986 | 0.8550 | 0.8971 |
<!-- /T -->

## Tải repo

```bash
git clone https://github.com/Rod-HD/banana-classification.git
```

Bản clone đầy đủ khoảng 320 MB, trong đó `checkpoints/` khoảng 165 MB. Nếu chỉ cần code, kết quả, báo cáo, slide và mô hình demo (khoảng 160 MB), clone không kèm `checkpoints/`:

```bash
git clone --filter=blob:none --sparse https://github.com/Rod-HD/banana-classification.git
```

```bash
cd banana-classification
```

```bash
git sparse-checkout set --no-cone '/*' '!/checkpoints/'
```

Với bản clone gọn, demo và mọi kết quả vẫn dùng được; muốn chạy lại các bước có CNN thì cần `checkpoints/` (hoặc huấn luyện lại bằng `RETRAIN=1`).

## Cài đặt

Cần Python 3.13 và kết nối mạng (lần đầu chạy, Keras tải trọng số ImageNet của VGG16; thí nghiệm D2 tải ảnh Version 1 từ Mendeley Data). Máy chỉ cần CPU. `pymupdf` chỉ dùng cho `tests.test_slides`. Slide Beamer và báo cáo PDF cần `pdflatex` (TeX Live hoặc TinyTeX có gói `vntex`); báo cáo cần thêm `pandoc`. Hai công cụ được tìm trên PATH, rồi ở `D:\Programs\TinyTeX\bin\windows` và `D:\Programs\pandoc`; script cài đặt trên Linux thử cài bằng `apt-get`. Nếu không có thì bước dựng slide chỉ sinh file `.tex` và `.pptx`, bước dựng báo cáo bỏ qua file PDF.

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

Lệnh `setup_env.sh` cài đúng các phiên bản trong `requirements.txt`, tức các phiên bản đã dùng để sinh `results/` (`results/environment*.txt`: `environment.txt` của bước chung, `environment_<người>.txt` do `python -m src.run --who <người>` ghi khi chạy phần của người đó). Ảnh gốc đã có sẵn trong `data/raw/`. Để tải lại từ nguồn và kiểm tra mã băm:

```bash
bash scripts/download_data.sh
```

## Những gì có sẵn trong repo (không cần chạy lại)

| Thứ có sẵn | Vị trí | Ghi chú |
|---|---|---|
| Kết quả mọi thí nghiệm | `results/` | bảng, hình, `metrics.json` của từng thí nghiệm |
| Trọng số của các lần huấn luyện CNN | `checkpoints/<run>/best.keras` | kiến trúc + trọng số tốt nhất theo macro-F1 trên val; `state.json` là lịch sử huấn luyện. Có trọng số LeNet của các run cơ sở và của ô được chọn ở L11-L14 (cả 3 seed). VGG16 (mỗi file ~99 MiB) chỉ commit `best.keras` của run được chọn, seed 42 (`a_vgg16_lr1e-3_adam1e-3_b16`); các run VGG16 khác chỉ có `state.json`, muốn chạy lại thì phải huấn luyện lại phần đầu |
| Mô hình cho demo | `models/` | chạy `python app/app.py` được ngay |
| Log của bước đánh giá cuối (08/12) | `logs/` | |
| Báo cáo, slide, kịch bản thuyết trình, nhật ký, hỏi đáp | `report/`, `slides/`, `docs/` | |

Kiểm tra trọng số trong repo cho lại kết quả đã ghi (nạp từng `best.keras`, dự đoán lại, so với `metrics.json`; ghi bảng `results/cnn/table_checkpoints.md`):

```bash
python -m src.models.cnn.checkpoints
```

Bản clone có `best.keras` của 19 run nên lệnh này chấm lại 19 run và ghi đè bảng; bảng đã commit (29 run) chấm khi còn đủ trọng số của các run VGG16.


## Cấu trúc code

Code được chia theo người phụ trách. Mỗi mã thí nghiệm (M1, C3, L11, ...) đăng ký bằng `@experiment` trong đúng một module, có đúng một chủ và chỉ ghi vào thư mục kết quả của mình.

```
src/
  run.py              chạy theo người hoặc theo mã (--who, --new, --list, --owners, --dry-run)
  params.py           mọi siêu tham số và thang giá trị, mỗi khóa ghi slide nào dùng nó
  config.py           đường dẫn, tên lớp, seed
  core/               dùng chung: đọc ảnh, chia tập, CV, độ đo, tiền xử lý, phân đoạn, bộ kiểm tra khó, registry thí nghiệm
  features/           đặc trưng màu (color.py), cạnh (edge.py), HOG (hog.py); base.py: rút và cache
  models/             traditional.py (KNN, Logistic Regression), cnn/ (LeNet, VGG16, huấn luyện, dự đoán, kiểm tra trọng số)
  experiments/
    thaiduy/          phần 1: màu M1-M6, cạnh C1 (edge.py), KNN P1-P4, phân đoạn S1-S2, L1 họ màu (color_grid.py), L1 họ cạnh (edge_grid.py), L5, L6, L10
    quocduy/          phần 2: HOG và ghép C2-C5 (shape.py), Logistic Regression P5-P6, I1, chốt cấu hình truyền thống, L1 họ HOG/ghép (grid.py), L3, L4a-L4c
    khoa/             phần 3: CNN N1, N2, N7, N8, L9, L11-L14, S2 với CNN
    chung/            chia dữ liệu, D1, D2, gộp L1, bảng các lần huấn luyện CNN, đánh giá cuối, phân tích lỗi, hình lỗi, nhánh G, tổng hợp, demo
  reporting/          báo cáo (build_report, build_latex, md2docx), slide (slides/, beamer_builder, pptx_builder), kịch bản (script.py), hình
notebooks/            notebook của từng phần (phan1_thaiduy, phan2_quocduy, phan3_khoa, chung), sinh bằng notebooks/build_notebooks.py;
                      bản trong repo đã chạy sẵn; chạy lại: python -m nbconvert --to notebook --execute --inplace notebooks/<tên>.ipynb
tests/                kiểm tra tự động (bảng ở mục "Kiểm tra")
```

Danh sách bước của từng người: `STEPS` trong `src/experiments/<người>/__main__.py` (`STEPS_NEW`: các lưới bổ sung, chạy bằng `--new`). Mã nào thuộc ai, ghi vào đâu, đọc kết quả của ai: [results/OWNERS.md](results/OWNERS.md), sinh từ registry bằng `python -m src.run --owners`.

<details>
<summary>Bảng chủ của từng mã thí nghiệm (chép tự động từ results/OWNERS.md)</summary>

<!-- T:results/OWNERS.md#1 -->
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
<!-- /T -->

</details>

## Chạy thí nghiệm

Chạy lại toàn bộ bằng `bash scripts/run_all.sh`, theo thứ tự chuẩn sau (không chạy lần lượt `--who` của từng người, vì `select_traditional` chạy lại sau L10 sẽ ghi đè trad_color về Hist HSV):

1. chung-truoc, `select_traditional`, L4a L4b L4c, L5 L6, L10, `quocduy.select --tables`
2. M1-M6 P1-P4 S1 S2 L1-mau L1-canh, C1-C5 P5 L1-hinh
3. L9, L11-L14, `cnn` L1 L3, I1 N1 N2 N7 N8 S2CNN
4. `final`, error_analysis, error_figs, G D2, summarize, export_demo, hand_calc, `src.run --owners`

Ba lệnh chính của `src/run.py`:

```bash
python -m src.run --list                     # mọi mã thí nghiệm: chủ, tên, module
python -m src.run --who quocduy              # các bước của một người: quocduy | thaiduy | khoa | chung-truoc | chung-sau
python -m src.run M1 S2                      # chạy vài mã
```

Các cờ khác:

```bash
python -m src.run --who khoa --dry-run       # chỉ in danh sách bước, không chạy
python -m src.run --who thaiduy --new        # các lưới bổ sung của một người (STEPS_NEW; mặc định --who không chạy chúng)
python -m src.run --who thaiduy --new --dry-run   # in số cấu hình / ô / lệnh sẽ chạy, không chạy
python -m src.run --owners                   # ghi lại results/OWNERS.md từ registry
```

Mỗi bước chạy trong một tiến trình riêng, log nối vào `logs/<bước>.log`. Mỗi người chỉ ghi vào thư mục của mình, nhưng một số mã đọc kết quả của người khác (bảng "Ai đọc kết quả của ai" trong `results/OWNERS.md`): chạy riêng phần của một người được vì các file đó đã có sẵn; chạy lại toàn bộ thì giữ thứ tự mặc định. `bash scripts/run_all.sh quocduy thaiduy` chỉ chạy vài phần.

Vì trọng số đã có trong `checkpoints/`, các bước huấn luyện CNN không huấn luyện lại: mỗi lệnh nạp trọng số đã lưu rồi chấm lại. Riêng các run VGG16 không có `best.keras` trong repo (mọi run trừ `a_vgg16_lr1e-3_adam1e-3_b16`) sẽ huấn luyện lại phần đầu khi chạy `--who khoa`. Muốn huấn luyện lại từ đầu:

```bash
RETRAIN=1 bash scripts/run_all.sh
```

Huấn luyện CNN chạy trên WSL2 Ubuntu 24.04 với GPU RTX 4060 Laptop, TensorFlow 2.21; bước đánh giá cuối chạy trên Windows CPU, cùng phiên bản thư viện, không huấn luyện lại (mục 4.3.3 của báo cáo). Thời gian chạy phụ thuộc máy nên README không ghi. Bảng dưới liệt kê nội dung theo phần; danh sách bước của từng người ở `src/experiments/<người>/__main__.py`.

| Phần | Nội dung | Module chính |
|---|---|---|
| chung (trước) | Môi trường, chia dữ liệu, ảnh gần trùng, D1 | `src.experiments.chung.env_info`, `src.experiments.chung.split_data`, `src.experiments.chung.data_d1` |
| thaiduy | Màu M1-M6, cạnh C1, KNN P1-P4, phân đoạn S1-S2, L1 họ màu và họ cạnh, L5, L6, L10 | `src.experiments.thaiduy.color`, `.edge`, `.knn`, `.segment`, `.color_grid`, `.edge_grid`, `.grid` |
| quocduy | HOG và ghép C2-C5, P5-P6, I1, chốt cấu hình truyền thống, L1 họ HOG/ghép, L3, L4a-L4c | `src.experiments.quocduy.shape`, `.linear`, `.imbalance`, `.select`, `.grid`, `.grid_l4` |
| khoa | CNN N1, N2, N7, N8, L9, L11-L14, S2 với CNN | `src.models.cnn.train`, `src.experiments.khoa.cnn`, `.grid_cnn`, `.segment_cnn` |
| chung (sau) | Gộp L1, bảng các lần huấn luyện CNN, đánh giá cuối, phân tích lỗi, nhánh G, D2, tổng hợp, demo, ví dụ tính tay | `src.experiments.chung.grid`, `.final_eval`, `.error_analysis`, `.error_figs`, `.pipeline`, `.data_d2`, `.summarize`, `.export_demo`, `.hand_calc` |
| dựng tài liệu | Hình minh họa, báo cáo (md + docx + pdf), slide (Beamer + pptx), kịch bản thuyết trình; chạy sau cùng | `src.reporting.fig_overview`, `src.reporting.build_report`, `src.reporting.build_latex`, `src.reporting.slides.build` |

Ghi chú:

- Seed cố định (42) cho `random`, `numpy`, TensorFlow; TensorFlow bật chế độ tính toán tất định. Phần truyền thống không phụ thuộc GPU. CNN huấn luyện trên máy hoặc phiên bản thư viện khác có thể lệch nhẹ ở chữ số cuối.
- Phần lớn bảng kết quả in 4 chữ số thập phân; một số bảng in 3 chữ số.
- Đặc trưng đã rút và đầu ra của các thân CNN đóng băng được lưu ở `data/cache/`. Thư mục này không commit (khoảng 8-11 GB, file lớn nhất gần 0.5 GB) và tự sinh lại khi chạy, không cần huấn luyện. `FRESH=1 bash scripts/run_all.sh` xóa cache trước khi chạy.
- Huấn luyện CNN lưu checkpoint mỗi epoch vào `checkpoints/<run>/`. Nếu bị ngắt, chạy lại đúng lệnh cũ sẽ tiếp tục từ epoch dở dang (`--resume`); run đã xong thì dùng lại `best.keras`.
- Nhánh G mặc định tính lại mọi cấu hình. `SKIP_DONE=1 bash scripts/run_all.sh chung-sau` bỏ qua cấu hình đã có kết quả, dùng khi chạy tiếp một lần chạy bị ngắt.
- Mỗi module có hướng dẫn riêng: `python -m <module> --help`. Ví dụ huấn luyện một CNN:

```bash
python -m src.models.cnn.train --model a_lenet --size 128 --optimizer sgd --lr 1e-3 --batch 16 --tag s128_sgd1e-3_b16 --resume
```

## Lưới bổ sung (L4a-L4c, L5, L6, L9-L14)

Thiết kế, số cấu hình và quy tắc chọn ở mục 14 và 15 của [docs/ke-hoach-thuc-nghiem.md](docs/ke-hoach-thuc-nghiem.md); kết quả ở `results/<mã>/` và mục 5.5-5.7 của báo cáo. Tóm tắt: L4a-L4c, L5, L6, L9 giữ cấu hình truyền thống đã chốt; L10 thay `trad_color` từ Hist HSV sang CCV (quyết định sát ngưỡng); L11-L14 chọn biến thể của hai CNN (`a_lenet_s128_sgd1e-3_b16`, `a_vgg16_lr1e-3_adam1e-3_b16`).

```bash
python -m src.run --who thaiduy --new --dry-run    # xem trước
python -m src.run --who thaiduy --new              # chạy; chạy lại là chạy tiếp (cấu hình/run đã có được bỏ qua)
```

- Quy tắc của hướng truyền thống, ghi trước khi chạy: chỉ thay cấu hình đã chốt khi cấu hình mới hơn nó quá 1 độ lệch chuẩn CV. Các mã chỉ in bảng (`results/<mã>/table_rule.md`); riêng L10 ghi `trad_color` mới vào `results/select_traditional/selected.json`, nên `select_traditional` phải chạy trước L10 (thứ tự ở mục "Chạy thí nghiệm").
- Quy tắc của CNN: chọn ô có trung bình macro-F1 val của 3 seed cao nhất. Quy tắc này được đặt sau khi đã xem kết quả lưới, nên lựa chọn CNN có thể lạc quan hơn một quy tắc ghi trước (mục 4.6 và 6.3 của báo cáo). `final_run` (`src/models/cnn/runs.py`) đọc ô được chọn ở L13, L14.

## Dựng báo cáo, slide, kịch bản

Bước `chung-sau` dựng tất cả; dựng riêng:

```bash
python -m src.reporting.build_report     # report/report_template.md -> report/report.md, report.docx; cập nhật bảng trong README.md
python -m src.reporting.build_latex      # report/report.pdf (template LaTeX của UIT; cần pdflatex và pandoc)
python -m src.reporting.slides.build     # slides/bao-cao-do-an.{tex,pdf,pptx}, bao-cao-do-an-ghi-chu.pdf, docs/kich-ban-thuyet-trinh.md
```

- Bảng và số trong báo cáo, slide, kịch bản đọc từ `results/` lúc dựng: báo cáo dùng `{{T:bảng.md}}`, `{{V:file.json:khóa}}`, `{{N:file.csv}}`, `{{C:bảng.md|regex}}`, `{{IF?:file|chữ}}`; slide và kịch bản đọc thẳng JSON. Bảng trong README nằm giữa `<!-- T:đường_dẫn -->` và `<!-- /T -->` được `build_report` chép lại.
- Lời nói, câu "Nếu thầy hỏi" và chỗ chuyển người của từng slide nằm trong `src/reporting/slides/{common,thaiduy,quocduy,khoa,appendix}.py`; phần cố định của kịch bản (hỏi đáp, demo) ở `docs/kich-ban-phan-co-dinh.md`.
- Dựng lại các bảng tổng hợp từ kết quả đã lưu, không chạy lại thí nghiệm: `python -m src.experiments.chung.final_eval --tables`, `python -m src.experiments.chung.pipeline --tables`, `python -m src.experiments.chung.grid --only L1 --tables`, `python -m src.experiments.chung.grid --only RUNS`, `python -m src.experiments.quocduy.select --tables`, rồi `python -m src.experiments.chung.summarize` (luôn sau cùng, vì nó chép các bảng kia).

## Kiểm tra

Mọi bài kiểm tra chạy bằng `python -m tests.<tên>`, không huấn luyện, không ghi vào `results/` (trừ khi ghi rõ).

| Lệnh | Kiểm gì | Thời gian |
|---|---|---|
| `tests.test_equivalence` | code hiện tại cho đúng kết quả đã lưu, so với `tests/golden/`: T1 đặc trưng trên 8 ảnh trùng từng bit, T2 tên file cache của 11 đặc trưng đơn (cần `data/cache/` đã sinh), T10 demo cho lại số đã ghi; chạy riêng: `python -m tests.test_equivalence T1 T2` | vài giây |
| `tests.test_smoke` | T9: import mọi module, `--help` của mọi module có argparse | 1-2 phút |
| `tests.test_registry` | T11: mỗi mã một chủ, `STEPS` của mỗi người chỉ gồm mã của người đó, mọi file trong `results/` có đúng một chủ, gộp `results/L1/records/` cho lại đúng `results/L1/metrics.json` | vài giây |
| `tests.test_params` | `src/params.py` khớp giá trị còn nằm trong code | vài giây |
| `tests.test_exp_grid` | code lưới L1 (`src/experiments/chung/grid.py`): 1925 cấu hình, quy tắc chọn | vài giây |
| `tests.test_new_grids` | code các lưới bổ sung: số cấu hình hoặc ô từng lưới, tên run, quy tắc chọn trên số giả (kể cả ca sát ngưỡng), chạy tiếp từ chỗ dở, CNN trên đầu vào giả | vài giây |
| `tests.test_slides` | slide: số trang chính, mỗi phương pháp có slide ý tưởng và cách áp dụng, mỗi mô hình cuối có slide phân tích lỗi, số khớp nguồn, người nói và cân thời lượng giữa ba người, câu chữ bắt buộc, pptx khớp Beamer | vài giây (đọc PDF đã dựng) |
| `tests.test_script` | kịch bản: thứ tự trang, số giây mỗi trang theo số tiếng, số khớp nguồn, `file:dòng` đúng, bản rút trong khoảng `CUT_RANGE` của `src/reporting/script.py` (tổng thời lượng in ở đầu `docs/kich-ban-thuyet-trinh.md`) | vài giây |
| `tests.test_report` | báo cáo: bản dựng từ template hiện tại, số 4 chữ số có trong file nguồn của mục, trích dẫn khớp danh mục, đường dẫn code và hình có thật, không có tên phương pháp ngoài phạm vi đồ án, các điểm phải viết đúng có mặt, có khai báo AI | vài giây |

Mọi bài chạy được ngay sau khi clone; riêng T2 của `tests.test_equivalence` cần `data/cache/` đã sinh.

## Dùng công cụ AI

Nhóm dùng Claude Code (Anthropic, mô hình Claude Opus và Claude Fable) và Codex CLI (OpenAI). AI **đề xuất**, nhóm xem xét rồi mới dùng: kế hoạch thực hiện, thiết kế các lưới bổ sung và quy tắc chọn cấu hình, dàn ý slide và kịch bản, câu hỏi dự trù. AI **hỗ trợ thực hiện** theo yêu cầu của nhóm: viết và tổ chức lại code, chạy và theo dõi thí nghiệm, soạn bản nháp báo cáo, slide, kịch bản, rà soát chéo kết quả, rà lỗi và đối chiếu tài liệu tham khảo. Cách kiểm soát: mọi số liệu do code của nhóm sinh ra và lưu trong `results/` (cấu hình máy ghi trong `results/environment*.txt`), tài liệu đọc số từ đó lúc dựng; các bài kiểm tra ở mục trên chứng minh code hiện tại cho đúng kết quả đã lưu và mọi số trong báo cáo, slide có nguồn. Khai báo đầy đủ: mục 7.3 của [báo cáo](report/report.pdf).

## Demo

```bash
python app/app.py
```

Lệnh trên mở giao diện web tại http://127.0.0.1:7860, chỉ máy đang chạy vào được (thêm `--share` để Gradio cấp một link công khai tạm thời; muốn máy khác trong mạng LAN vào thì đổi `server_name` trong `app/app.py` thành `"0.0.0.0"`). Giao diện có 7 tab:

| Tab | Chức năng | Nút và điều khiển chính |
|---|---|---|
| 1. Dự đoán | Tải ảnh, chụp webcam hoặc dán ảnh; giống dự đoán, xác suất 4 lớp, thời gian dự đoán, thông tin giống; nhắc khi xác suất cao nhất dưới 0.6 | chọn mô hình, **Dự đoán**, **Xóa**, ảnh ví dụ |
| 2. So sánh mô hình | Một ảnh qua cả 2 mô hình trong `models/`: bảng xác suất, thời gian, dung lượng; biểu đồ xác suất | **Chạy tất cả mô hình** |
| 3. Giải thích (Grad-CAM) | Bản đồ nhiệt: vùng ảnh ảnh hưởng lớn tới điểm của lớp dự đoán (`a_lenet`); ảnh sau khi resize đúng như mô hình nhìn thấy | chọn mô hình CNN, chọn lớp cần giải thích, độ đậm lớp phủ, **Tạo bản đồ nhiệt** |
| 4. Thử độ bền | Biến đổi ảnh bằng đúng các phép của bộ kiểm tra khó (độ sáng V, nhiễu, xoay, che, ảnh xám, lật, thay nền) rồi so dự đoán trước và sau | mẫu phép biến đổi, các thanh trượt, chọn nền, **Áp dụng và dự đoán**, **Đặt lại** |
| 5. Nhiều ảnh | Dự đoán hàng loạt; nếu tên file chứa tên giống thì đếm số ảnh đúng | **Dự đoán tất cả**, **Tải CSV** |
| 6. Đánh giá theo metric | Tính lại accuracy, precision, recall, F1 (từng lớp, macro, weighted), TP/FP/FN, ma trận nhầm lẫn và ảnh bị đoán sai trên val hoặc test, với ảnh gốc hoặc từng phép của bộ kiểm tra khó; đối chiếu với kết quả đã ghi | chọn mô hình, tập, phiên bản ảnh, **Tính metric**, **So sánh mọi mô hình** |
| 7. Kết quả thực nghiệm | Xem mọi bảng `results/**/table*.md` và hình `results/figures/` | chọn bảng, chọn hình |

Số liệu trong demo hoặc tính trực tiếp từ ảnh trong `data/raw` và mô hình trong `models/`, hoặc đọc từ `results/`. Kết quả của tab 6 đối chiếu được với `results/final/table.md` (ảnh gốc; ví dụ `a_lenet` trên test sai 14/371 ảnh, macro-F1 0.9583) và `results/G/table.md` (các phép của bộ kiểm tra khó). Phần xử lý nằm trong `app/core.py`, giao diện trong `app/app.py`.

![Tab Dự đoán](results/figures/demo_screenshot.png)

![Tab Giải thích (Grad-CAM)](results/figures/demo_gradcam.png)

![Tab Đánh giá theo metric](results/figures/demo_metric.png)

Dự đoán một ảnh trên dòng lệnh:

```bash
python app/app.py --image app/examples/sabri_kola_sabri_kola_104.jpg --model a_lenet
```

Mô hình nằm trong `models/` (`models/models.json`): `a_lenet` (run `a_lenet_s128_sgd1e-3_b16`, ảnh 128 × 128) và `trad_best` (Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần, tức `trad_fusion`). `a_vgg16` không có trong demo vì quá nặng (khoảng 40.7 triệu tham số, phần thân VGG16 chạy trên ảnh 224 × 224 cho mỗi lần dự đoán). `app/variety_info.json` chỉ ghi thông tin có nguồn dẫn, chỗ chưa có nguồn để `"TODO"`. Mô hình chỉ học ảnh một quả chuối trên nền trơn của 4 giống; với ảnh khác bối cảnh, kết quả không đáng tin.

## Dữ liệu

| Lớp | Số ảnh gốc | train | val | test |
|---|---|---|---|---|
| Bangla Kola | 444 | 311 | 66 | 67 |
| Champa Kola | 994 | 695 | 150 | 149 |
| Sabri Kola | 509 | 356 | 76 | 77 |
| Sagor Kola | 524 | 367 | 79 | 78 |
| **Tổng** | **2471** | **1729** | **371** | **371** |

Ảnh nằm trong `data/raw/<lớp>/`; danh sách chia tập cố định (stratified 70/15/15, seed 42) nằm trong `data/splits/`. Tên thư mục lớp đã được đổi sang dạng `snake_case` so với bản gốc; nội dung ảnh giữ nguyên.

**Nguồn và giấy phép.** Dữ liệu thuộc bộ *BananaImageBD: A Comprehensive Image Dataset of Common Banana Varieties with Different Ripeness Stages in Bangladesh* (Ferdaus và cộng sự, Mendeley Data, Version 2, DOI: [10.17632/ptfscwtnyz.2](https://doi.org/10.17632/ptfscwtnyz.2); bài báo mô tả: *Data in Brief* 58, 111239), phát hành theo giấy phép [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Repo chứa phần ảnh gốc phân loại giống chuối (`data/raw/`). Bản Augmented của tác giả (7413 ảnh) không dùng nên không có trong repo (lý do: thí nghiệm D1). Logo trong `slides/figures/uit-logo.png` là logo của Trường ĐH Công nghệ Thông tin, lấy từ trang uit.edu.vn, chỉ dùng cho slide của đồ án. Bốn ảnh trong `app/examples/` được sao từ tập test của bộ dữ liệu này.

## Cấu trúc thư mục

```
data/raw/         ảnh gốc theo lớp
data/splits/      danh sách train/val/test cố định
data/cache/       đặc trưng đã rút (không commit; tự sinh lại khi chạy)
notebooks/        notebook của từng phần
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
tests/            kiểm tra tự động (mục "Kiểm tra"); tests/golden/: kết quả đối chứng của tests.test_equivalence
```

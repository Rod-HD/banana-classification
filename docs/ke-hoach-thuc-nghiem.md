# Kế hoạch thực nghiệm: Nhận diện giống chuối từ ảnh (CS231)

Tài liệu này là đặc tả của đồ án: phạm vi, phương pháp, các thí nghiệm phải chạy và sản phẩm phải nộp. Khi thực tế thay đổi so với kế hoạch thì sửa tài liệu này trước rồi mới sửa code.

## 1. Bài toán

- **Input:** một ảnh màu chụp quả hoặc nải chuối.
- **Output:** tên giống chuối (1 trong 4 lớp) kèm xác suất từng lớp.
- **Ngoài phạm vi:** không xác định hàm lượng dinh dưỡng của quả chuối cụ thể, không nhận diện giống ngoài 4 lớp, không phân loại độ chín.

## 2. Dữ liệu

`data/raw/<lớp>/` chứa 2471 ảnh gốc của bộ BananaImageBD (Mendeley Data, DOI 10.17632/ptfscwtnyz.2, CC BY 4.0). Hai điểm code đọc ảnh phải xử lý: có 93 file đuôi `.JPG` viết hoa; 2469 ảnh có kích thước 256×256 nhưng 2 ảnh thì không, nên luôn resize trước khi rút đặc trưng.

| Thư mục | Lớp | Số ảnh |
|---|---|---|
| `bangla_kola` | Bangla Kola | 444 |
| `champa_kola` | Champa Kola | 994 |
| `sabri_kola` | Sabri Kola | 509 |
| `sagor_kola` | Sagor Kola | 524 |

Lớp lớn nhất gấp khoảng 2.2 lần lớp nhỏ nhất. Đồ án không dùng bản Augmented (7413 ảnh) của tác giả; lý do được đo ở D1.

## 3. Sản phẩm phải nộp (theo buổi giới thiệu đồ án)

1. **Báo cáo tổng kết** (pdf hoặc docx) gồm: thông tin thành viên và đánh giá mức độ hoàn thành; lý do và tầm quan trọng của bài toán; phát biểu bài toán (Input, Output); phương pháp giải quyết; kết quả thực nghiệm (dataset, độ đo, lập trình, kết quả); đánh giá ưu điểm và hạn chế; tài liệu tham khảo.
2. **Source code** (link GitHub).
3. **Slide trình bày** trên lớp, cùng các mục như báo cáo.

## 4. Phạm vi phương pháp

Đồ án dùng các phương pháp trong bài giảng CS231 áp dụng được cho bài toán phân loại ảnh, so sánh chúng bằng thực nghiệm và giải thích kết quả bằng tính chất của từng phương pháp.

| Bài học | Kỹ thuật dùng trong đồ án |
|---|---|
| Ảnh số | Không gian màu RGB, HSV, Lab, ảnh xám. Độ đo khoảng cách (Euclidean, Manhattan) và độ đo tương đồng (cosine). Chuẩn hóa vector về vector đơn vị trước khi đo. |
| Đặc trưng màu | Histogram RGB từng kênh; histogram HSV 3 chiều (8,8,8); histogram H-S; moment màu (mean, std, skewness trên HSV, 9 chiều); màu chủ đạo bằng k-means (k=3, sắp theo tỉ lệ giảm dần); Color Coherence Vector (CCV). |
| Phân loại ảnh | Hai giai đoạn huấn luyện và phân lớp; hướng truyền thống (rút đặc trưng + bộ phân lớp) và hướng học sâu. Độ đo: Accuracy, Precision, Recall, F-score, Confusion Matrix. |
| KNN và bộ phân lớp tuyến tính | KNN: chọn k, độ đo khoảng cách, bình chọn đa số so với ưu tiên điểm gần, Brute Force so với K-D Tree và Ball Tree. Bộ phân lớp tuyến tính: Logistic Regression. |
| Đặc trưng cạnh | Gradient; toán tử Roberts, Prewitt, Sobel, Laplacian. Vector đặc trưng cạnh: tổng độ lớn gradient theo hàng và theo cột của ảnh 256×256 (512 chiều). |
| HOG | Resize, tính gradient, histogram 9 bin trên cell 8×8, block 16×16 chuẩn hóa L2, ghép thành vector. |
| CNN | `a_lenet` (LeNet học từ đầu) và `a_vgg16` (VGG16 transfer learning, đóng băng phần tích chập), mục 6.5. Bộ tối ưu Adam và SGD. |
| Phân đoạn ảnh | Ngưỡng toàn cục, Otsu, ngưỡng thích nghi; gom cụm k-means. Dùng để tách quả chuối khỏi nền (S1, S2, L5) và tạo ảnh kiểm thử. |
| Xác định vị trí, phát hiện đối tượng | Không làm: đây không phải bài toán phân loại, và dữ liệu không có nhãn bounding box nên không tính được IoU hay mAP. |

Vài kỹ thuật ngoài bài giảng được dùng, mỗi cái giới thiệu ngắn kèm lý do: Grad-CAM (demo và một slide), hậu xử lý mask sau Otsu (`src/core/segmentation.py`), mask v2 (chỉ để tạo ảnh "nền hoán đổi" cho bộ kiểm tra khó và demo), momentum 0.9 của SGD (mặc định, không dò), dừng sớm, chuẩn hóa Hellinger, K-D Tree và Ball Tree, bootstrap KTC 95% (`BOOTSTRAP_N = 2000`), inpainting Telea (chỉ để tạo dữ liệu kiểm thử) và "điểm bền" (mục 12).

Thư viện: OpenCV, scikit-image, scikit-learn cho phần truyền thống; TensorFlow/Keras cho CNN (cùng thư viện với ví dụ trong bài giảng).

## 5. Quy trình đánh giá

- Chia một lần, cố định: stratified 70/15/15 (train/val/test), `seed=42`, lưu `data/splits/{train,val,test}.csv`. Tỉ lệ chia không được dò: đổi tỉ lệ làm đổi cả tập test, điểm không so được với nhau.
- **Tập test không dùng để chọn.** Chỉ các cấu hình đã chốt được chấm trên test cho bảng kết quả chính. L3 và test 3 seed của ô CNN được chọn chỉ để báo cáo.
- Ở mục 6, cụm "ảnh test" trong các thí nghiệm kiểm chứng (D1, M1, M2, M6, C1, C2, C4, N8) nghĩa là phần ảnh giữ lại để chấm trong giai đoạn phát triển: fold giữ lại của cross-validation (nhóm truyền thống) hoặc tập val (CNN). D1 chạy trong tập train+val. Tập test chính thức không dùng cho các thí nghiệm này.
- Nhóm truyền thống: gộp train+val, chọn siêu tham số bằng 5-fold stratified cross-validation, báo cáo trung bình ± độ lệch chuẩn. Chênh lệch nhỏ hơn độ lệch chuẩn thì kết luận là "chưa đủ cơ sở phân biệt", không tuyên bố hơn kém.
- Nhóm CNN: huấn luyện trên train, chọn epoch và siêu tham số theo val; mỗi ô của lưới chạy 3 seed (42, 43, 44).
- Chỉ số chính: **macro-F1** (vì dữ liệu mất cân bằng). Luôn báo cáo kèm Accuracy, Precision và Recall từng lớp, Confusion Matrix dạng số lượng và dạng chuẩn hóa theo hàng.
- Kiểm tra ảnh gần trùng giữa các tập (perceptual hash) và báo cáo số lượng; nếu có thì nêu trong phần hạn chế.
- Ghi thời gian rút đặc trưng, huấn luyện và dự đoán của mỗi cấu hình.

## 6. Giả thuyết và thí nghiệm kiểm chứng

Mỗi nhận định trong báo cáo đi theo ba bước: tính chất của phương pháp (lý thuyết) → dự đoán → thí nghiệm kiểm chứng. Kết quả trái dự đoán vẫn phải báo cáo đúng như đo được và thử giải thích.

### 6.1 Dữ liệu

| # | Tính chất | Thí nghiệm |
|---|---|---|
| D1 | Tăng cường ảnh *trước khi* chia tập làm bản sao của cùng một ảnh rơi vào cả train lẫn test, kết quả bị thổi phồng. Đây là lý do không dùng bản "Augmented" có sẵn của bộ dữ liệu. | Tự tạo bản biến đổi (lật, xoay) của ảnh gốc. So hai cách với cùng một mô hình: (a) biến đổi rồi mới chia ngẫu nhiên, (b) chia trước rồi chỉ biến đổi tập train, (c) chia theo ảnh gốc rồi biến đổi cả hai phía; (a) − (c) là mức thổi phồng do rò rỉ. |
| D2 | Vì sao dùng Version 2 của bộ dữ liệu mà không dùng Version 1 (2512 ảnh gốc)? | Tải ảnh gốc Version 1, tìm các ảnh chỉ có ở một trong hai bản (md5), kiểm tra chúng có gần trùng ảnh Version 2 không (pHash), rồi thêm chúng vào phần huấn luyện của 4 cấu hình truyền thống đã chốt. Phần đánh giá giữ nguyên: fold giữ lại của 5-fold CV và tập test của Version 2. |

### 6.2 Đặc trưng màu

| # | Tính chất | Thí nghiệm |
|---|---|---|
| M1 | Histogram chỉ đếm tần suất màu, bỏ thông tin vị trí. | Cắt ảnh test thành lưới 4×4 rồi xáo trộn các ô. Đặc trưng histogram không đổi nên độ chính xác phải giữ nguyên; HOG và CNN phải giảm. |
| M2 | HSV tách độ sáng (V) khỏi sắc màu (H, S). | Nhân kênh V của ảnh test với 0.6 và 1.4. So độ sụt của histogram RGB, histogram HSV và histogram chỉ dùng H-S. |
| M3 | Ít bin thì mất khả năng phân biệt, nhiều bin thì vector thưa và nhạy nhiễu. | Quét số bin: 4, 8, 16, 32, 64, 256 mỗi kênh. |
| M4 | Moment màu rất gọn (9 chiều) nhưng mô tả thô. | So moment với histogram về độ chính xác và thời gian. |
| M5 | CCV bổ sung thông tin liên kết không gian cho histogram. | So CCV với histogram cùng mức lượng tử hóa; lặp lại phép xáo trộn M1 để xem CCV có nhạy với bố cục không. |
| M6 | Giống chuối khác nhau ở màu hay ở hình dạng? | Chuyển ảnh sang xám: đặc trưng màu mất tác dụng, đặc trưng cạnh và HOG gần như không đổi. So mức sụt. |

### 6.3 Đặc trưng cạnh và HOG

| # | Tính chất | Thí nghiệm |
|---|---|---|
| C1 | Roberts dùng mặt nạ 2×2 nên nhạy nhiễu; Prewitt và Sobel có làm trơn; Laplacian là đạo hàm bậc hai nên nhạy nhiễu nhất. | Rút vector cạnh với từng toán tử; thêm nhiễu Gauss (σ = 2, 5, 10, 20) vào ảnh test và so độ sụt. |
| C2 | HOG mô tả hình dạng cục bộ và chuẩn hóa theo block nên bền với thay đổi độ sáng. | Lặp lại M2 với HOG; so HOG có và không chuẩn hóa block. |
| C3 | Tham số HOG quyết định mức chi tiết. | Quét kích thước ảnh (64×128 như bài giảng, 128×128), cell (8, 16), số bin (6, 9, 12). Ghi số chiều của vector. |
| C4 | Histogram màu là đặc trưng toàn cục, HOG ghép từ đặc trưng cục bộ. | Che một vùng vuông 25% diện tích ảnh test (occlusion); so độ sụt của hai loại. |
| C5 | Màu và hình dạng bổ sung cho nhau. | Ghép màu + HOG (chuẩn hóa từng phần trước khi ghép); so với từng đặc trưng riêng lẻ. |

### 6.4 Bộ phân lớp

| # | Tính chất | Thí nghiệm |
|---|---|---|
| P1 | k nhỏ thì nhạy nhiễu, k lớn thì kém nhạy với đặc điểm cục bộ. | Vẽ đường cong theo k = 1, 3, 5, …, 31. So quy tắc k = số lớp + 1 với k chọn bằng cross-validation. |
| P2 | KNN phụ thuộc độ đo và thang đo của đặc trưng. | Euclidean, Manhattan, cosine, Hellinger; có và không chuẩn hóa về vector đơn vị. Kiểm chứng: sau khi chuẩn hóa đơn vị, Euclidean và cosine cho cùng thứ hạng láng giềng. |
| P3 | Ưu tiên điểm gần giúp khi các lớp chồng lấn. | `weights='uniform'` so với `'distance'`; xem riêng recall của lớp ít ảnh nhất. |
| P4 | K-D Tree và Ball Tree chỉ tăng tốc, không đổi kết quả, và kém hiệu quả khi số chiều lớn. | Đo thời gian dự đoán của brute, kd_tree, ball_tree trên đặc trưng 9 chiều và trên đặc trưng hàng nghìn chiều; kiểm tra kết quả trùng nhau. |
| P5 | KNN không tốn thời gian huấn luyện nhưng dự đoán chậm; mô hình tuyến tính thì ngược lại. | Bảng thời gian huấn luyện và dự đoán của KNN và Logistic Regression. |
| P6 | Bộ phân lớp tuyến tính chỉ tạo biên quyết định tuyến tính. | So Logistic Regression với KNN trên cùng đặc trưng, ở đặc trưng ít chiều (moment) và nhiều chiều (HOG). |

### 6.5 CNN

| Mô hình | Mô tả |
|---|---|
| `a_lenet` | Kiểu LeNet-5, huấn luyện từ đầu: Conv(6, 5×5) → MaxPool → Conv(16, 5×5) → MaxPool → Flatten → Dense(120) → Dense(84) → Softmax(4). Kích thước ảnh vào chọn ở L11. |
| `a_vgg16` | Transfer learning đúng ví dụ bài giảng: VGG16 ImageNet, đóng băng phần tích chập, thêm Flatten → Dense(1024) → Dense(256) → Softmax(4). |

Cấu hình chung: cross-entropy, lưu đồ thị loss và accuracy theo epoch, dừng sớm theo macro-F1 trên val. Learning rate, kích thước ảnh, bộ tối ưu và kích thước lô chọn bằng các lưới L11-L14 (mục 15).

| # | Tính chất | Thí nghiệm |
|---|---|---|
| N1 | Số tham số tính được từ kiến trúc: lớp tích chập (F×F×C+1)×K, lớp kết nối đầy đủ (N_in+1)×N_out. | Tính tay số tham số từng lớp của `a_lenet`, đối chiếu với `model.summary()`. Ghi tổng số tham số của hai mô hình. |
| N2 | CNN học đặc trưng từ dữ liệu nên cần nhiều dữ liệu; transfer learning tận dụng đặc trưng đã học. | Huấn luyện `a_lenet`, `a_vgg16` với 25%, 50%, 100% tập train; vẽ đường cong học. |
| N7 | Feature vector do người thiết kế, embedding vector do mạng học được. | Lấy embedding ở lớp áp chót của `a_vgg16` và embedding VGG16 ImageNet chưa học trên chuối, đưa vào KNN và Logistic Regression; so với cùng bộ phân lớp trên đặc trưng thủ công. |
| N8 | CNN có bền với thay đổi hơn đặc trưng thủ công không? | Chạy lại các phép biến đổi M1, M2, M6, C1, C4 và xoay ±15°, ±30° cho hai CNN và các cấu hình truyền thống đã chốt. |

### 6.6 Mất cân bằng dữ liệu

| # | Tính chất | Thí nghiệm |
|---|---|---|
| I1 | Accuracy có thể cao trong khi lớp ít ảnh bị nhận kém. | So Accuracy với macro-F1 và recall từng lớp. |

### 6.7 Phân đoạn tách nền

| # | Tính chất | Thí nghiệm |
|---|---|---|
| S1 | Ngưỡng toàn cục chỉ tốt khi nền và vật tách biệt về mức xám; Otsu tự chọn ngưỡng; k-means gom theo màu. | Áp dụng ngưỡng toàn cục, Otsu, ngưỡng thích nghi, k-means trên một mẫu ảnh mỗi lớp. Đánh giá bằng hình và chỉ số không cần nhãn. Nếu nhóm tự gán nhãn mask cho khoảng 20 ảnh thì tính thêm IoU và Dice. |
| S2 | Mô hình có thể dựa vào nền thay vì quả chuối. | Rút đặc trưng trên ba dạng ảnh: toàn ảnh, chỉ vùng chuối, chỉ vùng nền. Nếu "chỉ nền" vẫn cho độ chính xác cao thì dữ liệu có thiên lệch theo bối cảnh chụp và phải nêu trong phần hạn chế. S2CNN làm như vậy với hai CNN. |

## 7. Nhật ký thực nghiệm (bắt buộc)

File `docs/nhat-ky-thuc-nghiem.md` ghi từng thí nghiệm, gồm: câu hỏi; cấu hình; lệnh chạy; file kết quả; kết luận và quyết định, kèm nhãn.

Quy tắc ghi:

- Mỗi lý do chọn hoặc không chọn phải gắn một trong hai nhãn. **[đo]**: có số liệu so sánh, kèm đường dẫn tới file trong `results/`. **[lập luận]**: dựa trên tính chất phương pháp hoặc giới hạn tài nguyên, chưa đo.
- Ưu tiên **[đo]**. Phương án nào kiểm chứng được trong vài phút thì phải chạy để có số, không dừng ở lập luận.
- So sánh hiệu quả giữa các cách phải có bảng số cụ thể (chỉ số, độ lệch chuẩn nếu có, thời gian), không viết chung chung "tốt hơn".
- Ghi cả những gì thất bại hoặc trái dự đoán.
- Cuối file có **Bảng quyết định** tổng hợp: quyết định, phương án thay thế, bằng chứng, nhãn.

Phần "Phương pháp" và "Kết quả thực nghiệm" của báo cáo được viết từ nhật ký này.

## 8. Cấu trúc sản phẩm trong repo

- `src/`: code Python chạy bằng dòng lệnh (`python -m src.<module> --help`), chia theo người phụ trách: chia dữ liệu, rút đặc trưng, huấn luyện, đánh giá, các phép biến đổi kiểm chứng.
- `results/<thí_nghiệm>/`: `metrics.json`, `classification_report.txt`, hình Confusion Matrix; `results/summary.csv` và `results/summary.md` tổng hợp mọi cấu hình.
- `results/figures/`: hình dùng trong báo cáo (đường cong theo k, đường cong học, biểu đồ độ sụt theo từng phép biến đổi, ảnh phân đoạn, ảnh dự đoán sai).
- `models/`: mô hình dùng cho demo (mỗi file dưới 50 MB).
- `checkpoints/<run>/`: trọng số của từng lần huấn luyện CNN (`best.keras`: kiến trúc và trọng số tốt nhất theo macro-F1 trên val, không kèm trạng thái bộ tối ưu; `state.json`: lịch sử huấn luyện). Commit vào repo để chạy lại không phải huấn luyện lại: các run LeNet cơ sở và các ô được chọn ở L11-L14 (cả 3 seed); với VGG16 (mỗi file ~99 MiB) chỉ run được chọn seed 42 (`a_vgg16_lr1e-3_adam1e-3_b16`), các run khác chỉ có `state.json`.
- `logs/`: log của các lần chạy.
- `app/app.py`: demo tải ảnh lên và nhận giống chuối dự đoán cùng xác suất 4 lớp. `app/variety_info.json` chỉ ghi thông tin có nguồn dẫn; chỗ chưa có nguồn để `"TODO"`.
- `report/`: báo cáo `report.md`, bản `.docx` và bản `.pdf` theo đúng các mục ở phần 3. Bảng thành viên và mức độ hoàn thành do nhóm xác nhận.
- `slides/`: slide trình bày theo các mục ở phần 3, có ghi chú thuyết trình cho từng slide. Bản chính là Beamer LaTeX theo style UIT (`.tex` và `.pdf`): bản nộp chỉ có các trang chính, bản đủ có thêm phụ lục để trả lời câu hỏi; bản `.pptx` cùng nội dung được sinh từ cùng một nguồn.
- `docs/nhat-ky-thuc-nghiem.md`: nhật ký theo mục 7.
- `docs/hoi-dap-bao-ve.md`: các câu hỏi có thể gặp khi trình bày, mỗi câu trả lời dẫn tới một bảng hoặc hình cụ thể của đồ án.
- `README.md`: cách cài đặt, cách chạy lại toàn bộ thí nghiệm và demo, bảng kết quả chính.

## 9. Nguyên tắc

- **Không ghi số liệu không có thật.** Mọi con số trong báo cáo, slide, README, nhật ký lấy từ file trong `results/` do code sinh ra. Thí nghiệm chưa chạy thì ghi là chưa có.
- Mỗi nhận định trong báo cáo dẫn tới một bảng hoặc hình cụ thể.
- Cố định seed (`random`, `numpy`, `tensorflow`) và lưu phiên bản thư viện vào `results/environment*.txt`.
- Trong báo cáo có ít nhất một ví dụ tính tay: Precision và Recall của một lớp từ Confusion Matrix, số tham số của một lớp CNN, khoảng cách giữa hai vector đặc trưng.

## 10. Lưu ý khi chạy

- Lưu đặc trưng đã rút vào `data/cache/` để không tính lại. Với mô hình đóng băng, tính trước đầu ra phần tích chập một lần rồi chỉ huấn luyện phần đầu phân lớp.
- Lệnh chạy lâu thì chạy nền, ghi log vào `logs/`, lưu checkpoint mỗi epoch vào `checkpoints/` và hỗ trợ `--resume`.
- Khi tiếp tục công việc sau khi bị gián đoạn, đọc nhật ký để biết đã làm tới đâu.

## 11. Thứ tự thực hiện

1. Chia dữ liệu, kiểm tra ảnh gần trùng, thống kê dữ liệu, thí nghiệm D1.
2. Đặc trưng màu + KNN và Logistic Regression (mục 6.2, 6.4).
3. Đặc trưng cạnh, HOG, ghép đặc trưng (mục 6.3); chốt cấu hình truyền thống.
4. CNN (mục 6.5) và các lưới L11-L14 (mục 15).
5. Mất cân bằng dữ liệu (mục 6.6), phân đoạn tách nền (mục 6.7).
6. Lưới đầy đủ L1, L3 và D2 (mục 13); lưới bổ sung của hướng truyền thống (mục 14).
7. Đánh giá cuối trên test, bộ kiểm tra khó (mục 12), phân tích lỗi, tổng hợp bảng và hình.
8. Demo, báo cáo, slide, tài liệu hỏi đáp, README.

## 12. Bộ kiểm tra khó (nhánh G)

Các mô hình tốt nhất đã đúng gần hết tập test, nên điểm trên ảnh gốc không đủ để phân biệt. Nhánh G chấm 6 mô hình cuối trên 371 ảnh test gốc và trên 6 bản biến đổi của tập test:

- **Nền hoán đổi:** quả chuối được cắt bằng mask v2 rồi ghép lên nền lấy từ ảnh của một lớp khác. Nền có được bằng cách xóa quả khỏi ảnh bằng inpainting Telea.
- V×0.6, V×1.4, nhiễu Gauss σ = 10, xoay +30°, che 25%.

**Điểm bền** là trung bình macro-F1 trên 6 bản này (độ đo nhóm tự định nghĩa, chỉ để mô tả, không dùng để chọn mô hình). Chỉ số khác: macro-F1 (chính), Accuracy, số ảnh sai, khoảng tin cậy bootstrap trên test. Code: `src/core/stress.py`, `src/experiments/chung/pipeline.py`; kết quả: `results/G/`.

## 13. Lưới đầy đủ: mọi lựa chọn đều so với mọi phương án thay thế (L1, L3)

Các thí nghiệm ở mục 6 đổi từng yếu tố một (ví dụ P1 chỉ đổi k, C5 chỉ đổi cách ghép trên một cặp đặc trưng). Cách đó trả lời "yếu tố này có tác dụng gì" nhưng chưa chứng minh được cấu hình đã chốt là tốt nhất trong mọi tổ hợp. Mục này thêm lưới đầy đủ (full factorial): mỗi lựa chọn được so với mọi phương án thay thế, trong khi các yếu tố còn lại cũng lần lượt nhận mọi giá trị.

| # | Câu hỏi | Thí nghiệm |
|---|---|---|
| L1 | Trong mọi tổ hợp đặc trưng × bộ phân lớp × siêu tham số của nhóm truyền thống, tổ hợp nào tốt nhất? Cấu hình đã chốt đứng ở đâu? Từng lựa chọn (bình chọn, độ đo, chuẩn hóa, cách ghép, k) có hơn phương án thay thế trên mọi cấu hình còn lại không? | 11 đặc trưng đơn (6 màu, 4 toán tử cạnh, HOG) và 30 cặp ghép (6 màu × 5 hình dạng), tức 41 bộ đặc trưng. Mỗi bộ: KNN với k ∈ {1, 3, 5, 7, 9} × độ đo và chuẩn hóa (Euclidean hoặc Manhattan trên z-score; Euclidean trên vector đơn vị; Hellinger cho đặc trưng dạng histogram) × hai cách bình chọn; Logistic Regression với C ∈ {0.01, 0.1, 1, 10, 100}. Đặc trưng ghép: mọi cấu hình chạy với cả hai cách ghép (z-score chung, chuẩn hóa từng phần). Tổng cộng 1925 cấu hình, 5-fold CV trên train+val. So từng cặp phương án của một yếu tố trên mọi cặp cấu hình chỉ khác nhau ở yếu tố đó. |
| L3 | Vì sao chọn cấu hình theo cross-validation mà không theo tập test? | Mỗi cấu hình của L1 được học trên train+val rồi chấm thêm trên test. So cấu hình "chọn theo CV" với cấu hình "chọn theo test": chênh lệch điểm test giữa hai cách chọn là mức lạc quan nếu dùng test để chọn. Đo thêm tương quan hạng giữa điểm CV và điểm test. |

Quy tắc:

- L3 dùng tập test nhiều lần, nên **chỉ để kiểm chứng quy trình**. Mọi cấu hình đã chốt và mọi con số trong bảng kết quả chính vẫn được chọn theo CV hoặc val như mục 5.
- Cấu hình truyền thống đã chốt chỉ bị thay nếu lưới tìm ra cấu hình hơn nó quá một độ lệch chuẩn CV. Nếu chênh lệch nằm trong độ lệch chuẩn thì giữ và ghi rõ là "chưa đủ cơ sở phân biệt".
- Với yếu tố "cách ghép", không kết luận từ phép so từng cặp cùng C: chuẩn hóa từng phần chia mỗi phần cho căn bậc hai số chiều, nên cùng một C nó ứng với mức điều chuẩn mạnh hơn nhiều. Hai cách ghép được so theo từng mức C (`table_fusion_by_c.md`) và ở siêu tham số tốt nhất của từng cách (`table_fusion_best.md`, `table_fusion_hog.md`).
- Code: L1 ghi theo họ: `L1-mau` (`src/experiments/thaiduy/color_grid.py`) ghi `results/L1/records/mau.json`, `L1-canh` (`src/experiments/thaiduy/edge_grid.py`) ghi `canh.json`, `L1-hinh` (`src/experiments/quocduy/grid.py`) ghi `hog.json`, `ghep.json`; bước chung `L1` (`src/experiments/chung/grid.py`) nối 4 file thành `results/L1/metrics.json` rồi dựng bảng. L3 (`src/experiments/quocduy/grid.py`) đọc bản ghi qua `load_l1()`: đủ 4 file trong `results/L1/records/` thì nối chúng theo thứ tự họ, thiếu thì đọc `results/L1/metrics.json`. Dựng lại bảng của L1 mà không tính lại: `python -m src.experiments.chung.grid --only L1 --tables`.

## 14. Lưới bổ sung của hướng truyền thống và quy tắc chọn (ghi trước khi chạy)

Quy tắc chọn của mục này ghi ngày 26/11/2026, **trước khi chạy bất kỳ mã nào của L4a-L4c, L5, L6, L9**; L10 ghi ngày 04/12/2026, trước khi chạy. Sau khi chạy, quy tắc được áp dụng nguyên văn; mọi ghi chú thêm sau khi thấy số liệu phải ghi rõ là ghi sau.

| Mã | Yếu tố và các mức | Số cấu hình | Chủ |
|---|---|---|---|
| L4a | Mở rộng C: LogReg C ∈ {1000, 10000} trên cả 41 bộ đặc trưng của L1, bộ ghép chạy cả 2 cách ghép | 142 | quocduy |
| L4b | Ghép 3 phần: 6 màu × 4 toán tử cạnh × HOG = 24 bộ; thêm cạnh + HOG = 4 bộ. Mỗi bộ: lưới ghép của L1 và C mở rộng | 1512 | quocduy |
| L4c | Tham số HOG: kích thước {64×128, 128×128} × cell {8, 16} × bin {6, 9, 12} (trừ biến thể đã có ở L1), mỗi biến thể lưới đặc trưng đơn của L1 | 495 | quocduy |
| L5 | Vùng ảnh đưa vào rút đặc trưng: {nền phẳng (mask Otsu trên khoảng cách màu, phương pháp S1 đã chọn); cắt theo khung bao của mask, lề 12%, giữ nền; nền phẳng + cắt}, so với toàn ảnh của L1, trên đặc trưng đơn, cặp màu + HOG và lưới bộ phân lớp của L1. Với cấu hình tốt nhất theo CV của mỗi mức: chấm thêm test gốc và test "nền hoán đổi" (không dùng để chọn) | 2175 | thaiduy |
| L6 | Số bin histogram: Hist RGB {16, 32, 64} mỗi kênh; Hist HSV {(4,4,4), (8,8,8), (16,16,16)}; Hist H-S {(4,4), (8,8), (16,16)} (trừ các biến thể đã có ở L1) × lưới đặc trưng đơn | 270 | thaiduy |
| L9 | Embedding VGG16 ImageNet đóng băng (trung bình 7×7, 512 chiều) × lưới bộ phân lớp đặc trưng đơn của L1, 5-fold CV trên train+val | 35 | khoa |
| L10 | Số màu chủ đạo k {2, 3, 4, 5, 8}; CCV mức mỗi kênh {2, 4, 8} × ngưỡng {0.5%, 1%, 2%}. Mỗi biến thể: lưới đặc trưng đơn của L1 và lưới ghép với HOG của L1 | 1020 | thaiduy |

Quy tắc chọn: chỉ thay khi hơn quá 1 ĐLC CV. Cấu hình đã chốt chỉ bị thay nếu cấu hình mới hơn nó **quá** một độ lệch chuẩn CV của cấu hình đã chốt (0.0031 với cấu hình ghép). Chênh đúng bằng một độ lệch chuẩn là chưa quá. Không thì ghi "chưa đủ cơ sở phân biệt" và giữ. L10 so biến thể đơn với `trad_color`, biến thể ghép HOG với `trad_fusion`. Với L9, embedding không phải đặc trưng thủ công: "thay" ở `results/L9/table_rule.md` đọc là "vượt quá một độ lệch chuẩn", không thay `trad_fusion`.

Mỗi mã in phép so ở `results/<mã>/table_rule.md`; riêng L10 ghi `trad_color` mới vào `results/select_traditional/selected.json`, nên `select_traditional` phải chạy trước L10. Đổi cấu hình chốt thì chạy lại `final_eval`, `error_figs`, `summarize`.

Chỗ code (`src/experiments/chung/grid.py`, kiểm bằng số giả ở `tests/test_new_grids.py`): `keep_or_replace(sel_f1, sel_std, new_f1)` là quy tắc truyền thống (so `> sel_std + 1e-12`, dung sai số thực); `rule_table` ghi `results/<mã>/table_rule.md`; `run_sets` chạy lưới truyền thống, chạy lại là chạy tiếp. Lưới của từng người: `src/experiments/quocduy/grid_l4.py` (L4a, L4b, L4c), `src/experiments/thaiduy/grid.py` (L5, L6, L10), `src/experiments/khoa/grid_cnn.py` (L9). Chạy: `python -m src.run --who <người> --new [--dry-run]`.

## 15. Lưới CNN L11-L14 và quy tắc chọn CNN

| Mã | Yếu tố và các mức | Số ô | Chủ |
|---|---|---|---|
| L11 | `a_lenet`: ảnh vào {32, 64, 128} × lr {1e-2, 1e-3, 1e-4}, Adam, lô 32 | 9 ô × 3 seed | khoa |
| L12 | `a_vgg16`: lr {1e-2, 1e-3, 1e-4, 1e-5}, Adam, lô 32 | 4 ô × 3 seed | khoa |
| L13 | `a_lenet`, trên ô được chọn ở L11: {Adam ở lr đã chọn; SGD momentum 0.9 ở lr × 10, × 1, × 0.1} × lô {16, 32, 64} (`OPT_GRID`, `BATCH_GRID` ở `src/params.py`) | 12 ô × 3 seed | khoa |
| L14 | `a_vgg16`, trên ô được chọn ở L12: cùng lưới như L13 | 12 ô × 3 seed | khoa |

- **Quy tắc chọn CNN:** lấy ô có trung bình macro-F1 val của 3 seed (42, 43, 44, `CNN_SEEDS`) cao nhất (`pick_cell` trong `src/experiments/chung/grid.py`); ô thiếu seed thì không chọn (code dừng). Quy tắc chọn CNN (trung bình 3 seed cao nhất trên val) được đặt sau khi đã xem kết quả lưới, nên lựa chọn CNN có thể lạc quan hơn một quy tắc ghi trước; đây là hạn chế.
- Lưới bộ tối ưu L13, L14 đặt sau khi xem thử nghiệm sơ bộ; lưới được đề xuất và duyệt ngày 07/12/2026, chạy xong lúc 04:35 ngày 08/12/2026. SGD lr 1e-1 không đưa vào lưới vì ở thử nghiệm sơ bộ (LeNet) đa số run đoán một lớp. Số đó nằm ngoài repo, chỉ nói định tính.
- Biến thể chốt là ô được chọn ở L13, L14. Bảng kết quả cuối chấm test bằng mô hình seed 42 của ô được chọn, kèm trung bình ± độ lệch chuẩn test của 3 seed (chỉ báo cáo, không dùng để chọn). Số epoch tối đa và patience giữ cố định, nên kết luận về SGD chỉ đúng trong số epoch đó.
- Các thí nghiệm N7, N8, S2CNN và nhánh G dùng biến thể chốt. N2 và dòng `a_lenet_frac25` của I1 dùng run cơ sở.
- Kết quả (ghi sau khi chạy): L13 chọn `a_lenet_s128_sgd1e-3_b16`, val 0.9689 ± 0.0027, nhưng test 0.9583 ± 0.0005 thấp hơn ô Adam lô 32 của L11 (val 0.9633, test 0.9712 ± 0.0064); không viết là "cải thiện". L14 chọn `a_vgg16_lr1e-3_adam1e-3_b16`, val 0.9910 ± 0.0016, hơn ô Adam lô 32 của L12 0.0011, nhỏ hơn ĐLC: coi như ngang. SGD lr 1e-2 trên VGG16 cho val trung bình 0.0983 đến 0.1465 (loss NaN ở lô 16); nguyên nhân chỉ là giả thuyết. → `results/L13/table_a_lenet.md`, `results/L14/table_a_vgg16.md`.
- Code: `src/experiments/khoa/grid_cnn.py` (dùng `cnn_grid`, `opt_cells`, `seeded` của `src/experiments/chung/grid.py`); huấn luyện: `src/models/cnn/train.py`.

## 16. Phân công và mô hình cuối

Mỗi người: 4 mảng kiến thức + 2 mô hình cuối. Phần chung không tính vào khối lượng của ai.

| Phần | Người | 4 mảng kiến thức | Mô hình cuối | Mã |
|---|---|---|---|---|
| 1 | thaiduy | màu; toán tử cạnh; KNN; phân đoạn (ngưỡng, Otsu) | `trad_color`, `trad_edge` | M1-M6, C1, P1-P4, S1, S2, L1 họ màu (`L1-mau`), L1 họ cạnh (`L1-canh`), L5, L6, L10 |
| 2 | quocduy | HOG; Logistic Regression; ghép đặc trưng; đánh giá và chọn mô hình (I1, L3, quy tắc 1 ĐLC) | `trad_hog`, `trad_fusion` | C2-C5, P5, P6, I1, L1 họ HOG và ghép (`L1-hinh`), L3, L4a-L4c, select_traditional |
| 3 | khoa | LeNet; huấn luyện (SGD momentum, Adam, lr, lô, dừng sớm); transfer VGG16 + embedding; Grad-CAM, độ bền, S2CNN | `a_lenet`, `a_vgg16` | N1, N2, N7, N8, L9, L11-L14, S2CNN, Grad-CAM |

Phần chung: chia dữ liệu, D1, D2, gộp L1, đánh giá cuối, nhánh G, demo, ví dụ tính tay. Chủ từng mã: `python -m src.run --list`, hoặc `results/OWNERS.md`.

Người nói phần chung khi trình bày (không tính khối lượng): Quốc Duy nói mở đầu, bài toán, tổng quan, tổng kết, kết luận, tài liệu tham khảo, cảm ơn; Thái Duy nói dữ liệu, chia dữ liệu, độ đo; Khoa nói so sánh mô hình, độ bền, khác tài liệu tham khảo, demo.

Sáu mô hình cuối: `trad_color` CCV + LogReg C=10; `trad_edge` Roberts + KNN k=1 Manhattan; `trad_hog` HOG 64×128 + LogReg C=0.1; `trad_fusion` Hist H-S + HOG + LogReg C=100; `a_lenet` (`a_lenet_s128_sgd1e-3_b16`); `a_vgg16` (`a_vgg16_lr1e-3_adam1e-3_b16`).

Điều cần nói rõ khi trình bày:

- S2CNN chấm trên val (371 ảnh), không phải test; `a_vgg16` chỉ nhìn nền vẫn đạt 0.8681, `a_lenet` 0.2043 (`results/S2/cnn_metrics.json`).
- Đánh giá cuối: CNN học trên train (1729 ảnh), truyền thống học lại trên train+val (2100 ảnh); CNN là seed 42 (test 3 seed của `a_vgg16`: 0.9879 ± 0.0038).
- Huấn luyện CNN trên WSL2 + GPU; đánh giá cuối trên Windows CPU. Dự đoán CNN trùng. Phần vượt ngưỡng của L10 chỉ 0.0003 (0.0054 so với 0.0051) nên là quyết định sát ngưỡng. Hai cấu hình này tính trên WSL và trên Windows cho cùng số. Riêng vector cạnh + LogReg (C1, L1 họ cạnh) lệch giữa các lần chạy tới chữ số thập phân thứ ba; số của C1 và L1 họ cạnh tính trên WSL, bảng chốt cấu hình truyền thống tính trên Windows.
- `trad_fusion` không sai ảnh test nào (KTC suy biến [1.0000; 1.0000]).

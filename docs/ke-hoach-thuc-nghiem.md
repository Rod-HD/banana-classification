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

Lớp lớn nhất gấp khoảng 2.2 lần lớp nhỏ nhất.

## 3. Sản phẩm phải nộp (theo buổi giới thiệu đồ án)

1. **Báo cáo tổng kết** (pdf hoặc docx) gồm: thông tin thành viên và đánh giá mức độ hoàn thành; lý do và tầm quan trọng của bài toán; phát biểu bài toán (Input, Output); phương pháp giải quyết; kết quả thực nghiệm (dataset, độ đo, lập trình, kết quả); đánh giá ưu điểm và hạn chế; tài liệu tham khảo.
2. **Source code** (link GitHub).
3. **Slide trình bày** trên lớp, cùng các mục như báo cáo.

## 4. Phạm vi phương pháp

**Quyết định đã chốt:** thử *tất cả* phương pháp đã học mà áp dụng được cho bài toán phân loại ảnh, so sánh chúng bằng thực nghiệm và giải thích kết quả bằng tính chất của từng phương pháp.

| Bài học | Kỹ thuật dùng trong đồ án |
|---|---|
| Ảnh số | Không gian màu RGB, HSV, Lab, ảnh xám. Độ đo khoảng cách (Euclidean, Manhattan) và độ đo tương đồng (cosine). Chuẩn hóa vector về vector đơn vị trước khi đo. |
| Đặc trưng màu | Histogram RGB từng kênh; histogram HSV 3 chiều (8,8,8); moment màu (mean, std, skewness trên HSV, 9 chiều); màu chủ đạo bằng k-means (k=3, sắp theo tỉ lệ giảm dần); Color Coherence Vector (CCV). |
| Phân loại ảnh | Hai giai đoạn huấn luyện và phân lớp; hướng truyền thống (rút đặc trưng + bộ phân lớp) và hướng học sâu. Độ đo: Accuracy, Precision, Recall, F-score, Confusion Matrix. |
| KNN và bộ phân lớp tuyến tính | KNN: chọn k, độ đo khoảng cách, bình chọn đa số so với ưu tiên điểm gần, Brute Force so với K-D Tree và Ball Tree. Bộ phân lớp tuyến tính: Logistic Regression. |
| Đặc trưng cạnh | Gradient; toán tử Roberts, Prewitt, Sobel, Laplacian. Vector đặc trưng cạnh: tổng độ lớn gradient theo hàng và theo cột của ảnh 256×256 (512 chiều). |
| HOG | Resize, tính gradient, histogram 9 bin trên cell 8×8, block 16×16 chuẩn hóa L2, ghép thành vector. Khoảng cách Hellinger cho đặc trưng dạng histogram. HOG + SVM. |
| CNN | Hai hướng tách riêng, xem mục 6.5. |
| Phân đoạn ảnh | Ngưỡng toàn cục, Otsu, ngưỡng thích nghi; gom cụm k-means. Dùng để tách quả chuối khỏi nền trước khi rút đặc trưng. |
| Xác định vị trí, phát hiện đối tượng | Không phải bài toán phân loại: dữ liệu không có nhãn bounding box nên không tính được IoU hay mAP. Phần mở rộng tùy chọn: sliding window + bộ phân lớp tốt nhất + NMS, chỉ minh họa định tính. |

Linear SVM chỉ được nhắc trong môn như bộ phân lớp đi kèm đặc trưng (HOG + SVM), nên dùng như một bộ phân lớp bổ sung và ghi rõ điều này trong báo cáo.

Thư viện: OpenCV, scikit-image, scikit-learn cho phần truyền thống; TensorFlow/Keras cho CNN (cùng thư viện với ví dụ trong bài giảng).

## 5. Quy trình đánh giá

- Chia một lần, cố định: stratified 70/15/15 (train/val/test), `seed=42`, lưu `data/splits/{train,val,test}.csv`.
- **Tập test chỉ dùng một lần ở cuối** cho các cấu hình đã chốt.
- Ở mục 6, cụm "ảnh test" trong các thí nghiệm kiểm chứng (D1, M1, M2, M6, C1, C2, C4, N8) nghĩa là phần ảnh giữ lại để chấm trong giai đoạn phát triển: fold giữ lại của cross-validation (nhóm truyền thống) hoặc tập val (CNN). D1 chạy trong tập train+val. Tập test chính thức không dùng cho các thí nghiệm này (cập nhật ở bước 1 của nhật ký).
- Nhóm truyền thống: gộp train+val, chọn siêu tham số bằng 5-fold stratified cross-validation, báo cáo trung bình ± độ lệch chuẩn. Chênh lệch nhỏ hơn độ lệch chuẩn thì kết luận là "chưa đủ cơ sở phân biệt", không tuyên bố hơn kém.
- Nhóm CNN: huấn luyện trên train, chọn epoch và siêu tham số theo val.
- Chỉ số chính: **macro-F1** (vì dữ liệu mất cân bằng). Luôn báo cáo kèm Accuracy, Precision và Recall từng lớp, Confusion Matrix dạng số lượng và dạng chuẩn hóa theo hàng.
- Kiểm tra ảnh gần trùng giữa các tập (perceptual hash) và báo cáo số lượng; nếu có thì nêu trong phần hạn chế.
- Ghi thời gian rút đặc trưng, huấn luyện và dự đoán của mỗi cấu hình.

## 6. Giả thuyết và thí nghiệm kiểm chứng

Mỗi nhận định trong báo cáo đi theo ba bước: tính chất của phương pháp (lý thuyết) → dự đoán → thí nghiệm kiểm chứng. Kết quả trái dự đoán vẫn phải báo cáo đúng như đo được và thử giải thích.

### 6.1 Dữ liệu

| # | Tính chất | Thí nghiệm |
|---|---|---|
| D1 | Tăng cường ảnh *trước khi* chia tập làm bản sao của cùng một ảnh rơi vào cả train lẫn test, kết quả bị thổi phồng. Đây là lý do không dùng bản "Augmented" có sẵn của bộ dữ liệu. | Tự tạo bản tăng cường (lật, xoay) của ảnh gốc. So hai cách với cùng một mô hình: (a) tăng cường rồi mới chia ngẫu nhiên, (b) chia trước rồi chỉ tăng cường tập train. Chênh lệch độ chính xác trên test là mức thổi phồng do rò rỉ. |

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
| C1 | Roberts dùng mặt nạ 2×2 nên nhạy nhiễu; Prewitt và Sobel có làm trơn; Laplacian là đạo hàm bậc hai nên nhạy nhiễu nhất. | Rút vector cạnh với từng toán tử; thêm nhiễu Gauss (σ = 5, 10, 20) vào ảnh test và so độ sụt. |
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
| P5 | KNN không tốn thời gian huấn luyện nhưng dự đoán chậm; mô hình tuyến tính thì ngược lại. | Bảng thời gian huấn luyện và dự đoán của KNN, Logistic Regression, Linear SVM. |
| P6 | Bộ phân lớp tuyến tính chỉ tạo biên quyết định tuyến tính. | So Logistic Regression với KNN trên cùng đặc trưng, ở đặc trưng ít chiều (moment) và nhiều chiều (HOG). |

### 6.5 CNN: hai hướng tách riêng

**Hướng A: CNN theo bài giảng**

| Mô hình | Mô tả |
|---|---|
| `a_lenet` | Kiểu LeNet-5, huấn luyện từ đầu: Conv(6, 5×5) → MaxPool → Conv(16, 5×5) → MaxPool → Flatten → Dense(120) → Dense(84) → Softmax(4). |
| `a_dropout` | Conv(32, 5×5) → MaxPool → Conv(16, 5×5) → MaxPool → Flatten → Dense(128) → Dropout(0.5) → Dense(64) → Softmax(4), đầu vào 128×128×3, huấn luyện từ đầu. |
| `a_vgg16` | Transfer learning đúng ví dụ bài giảng: VGG16 ImageNet, đóng băng phần tích chập, thêm Flatten → Dense(1024) → Dense(256) → Softmax(4). |

**Hướng B: CNN lớn hơn, fine-tune**

| Mô hình | Mô tả |
|---|---|
| `b_mobilenetv3` | MobileNetV3-Small ImageNet, 224×224. Giai đoạn 1: đóng băng thân, huấn luyện đầu phân lớp. Giai đoạn 2: mở băng, fine-tune toàn mạng với learning rate nhỏ, có tăng cường ảnh. |
| `b_resnet50` | ResNet50 ImageNet (kiến trúc đã gặp ở bài xác định vị trí). Giai đoạn 1 như trên là bắt buộc. Giai đoạn 2 mở băng khối tích chập cuối nếu thời gian chạy trên CPU cho phép; nếu không chạy thì ghi rõ lý do kèm thời gian đo được của 1 epoch. |

Hướng B dùng kiến trúc ngoài ví dụ của bài giảng nhưng vẫn là khái niệm đã học (transfer learning: tái sử dụng kiến trúc và trọng số). Báo cáo phải ghi rõ điều này và trình bày hai hướng trong hai mục riêng trước khi so sánh.

Cấu hình chung: Adam, cross-entropy, lưu đồ thị loss và accuracy theo epoch, dừng sớm theo macro-F1 trên val.

| # | Tính chất | Thí nghiệm |
|---|---|---|
| N1 | Số tham số tính được từ kiến trúc: lớp tích chập (F×F×C+1)×K, lớp kết nối đầy đủ (N_in+1)×N_out. | Tính tay số tham số từng lớp của `a_lenet` và `a_dropout`, đối chiếu với `model.summary()`. Ghi tổng số tham số của cả năm mô hình. |
| N2 | CNN học đặc trưng từ dữ liệu nên cần nhiều dữ liệu; transfer learning tận dụng đặc trưng đã học. | Huấn luyện `a_lenet`, `a_vgg16`, `b_mobilenetv3` với 25%, 50%, 100% tập train; vẽ đường cong học. |
| N3 | Dropout giảm quá khớp. | `a_dropout` có và không có Dropout; so khoảng cách giữa đường train và đường val. |
| N4 | Đóng băng giữ nguyên đặc trưng đã học; fine-tune thích nghi đặc trưng với dữ liệu mới nhưng learning rate lớn sẽ phá trọng số đã học. | Hướng B: so giai đoạn 1 với giai đoạn 2; ở giai đoạn 2 so learning rate 1e-3 với 1e-5. |
| N5 | Tăng cường ảnh giảm quá khớp khi dữ liệu ít. | `a_dropout` và `b_mobilenetv3` có và không có tăng cường ảnh. |
| N6 | Mạng lớn hơn và pretrained cho kết quả tốt hơn nhưng tốn tài nguyên hơn. | Bảng so sánh hướng A với hướng B: macro-F1, Accuracy, số tham số, dung lượng file mô hình, thời gian huấn luyện, thời gian dự đoán mỗi ảnh. |
| N7 | Feature vector do người thiết kế, embedding vector do mạng học được. | Lấy embedding ở lớp áp chót của `a_vgg16` và `b_mobilenetv3`, đưa vào KNN và Logistic Regression; so với cùng bộ phân lớp trên đặc trưng thủ công. |
| N8 | CNN có bền với thay đổi hơn đặc trưng thủ công không? | Chạy lại các phép biến đổi M1, M2, M6, C1, C4 và xoay ±15°, ±30° cho mô hình tốt nhất của hướng A và của hướng B. |

### 6.6 Mất cân bằng dữ liệu

| # | Tính chất | Thí nghiệm |
|---|---|---|
| I1 | Accuracy có thể cao trong khi lớp ít ảnh bị nhận kém. | So Accuracy với macro-F1 và recall từng lớp ở mô hình chưa xử lý. |
| I2 | Mỗi cách xử lý tác động khác nhau lên precision và recall của lớp thiểu số. | Trên mô hình tốt nhất của nhóm truyền thống, của hướng A và của hướng B: không xử lý, class weight, oversampling, tăng cường ảnh cho lớp thiểu số. Mọi phép lấy mẫu lại chỉ áp dụng trên phần huấn luyện. |

### 6.7 Phân đoạn tách nền

| # | Tính chất | Thí nghiệm |
|---|---|---|
| S1 | Ngưỡng toàn cục chỉ tốt khi nền và vật tách biệt về mức xám; Otsu tự chọn ngưỡng; k-means gom theo màu. | Áp dụng ngưỡng toàn cục, Otsu, ngưỡng thích nghi, k-means trên một mẫu ảnh mỗi lớp. Đánh giá định tính bằng hình. Nếu nhóm tự gán nhãn mask cho khoảng 20 ảnh thì tính thêm IoU và Dice. |
| S2 | Mô hình có thể dựa vào nền thay vì quả chuối. | Rút đặc trưng tốt nhất trên ba phiên bản: toàn ảnh, chỉ vùng chuối, chỉ vùng nền. Nếu "chỉ nền" vẫn cho độ chính xác cao thì dữ liệu có thiên lệch theo bối cảnh chụp và phải nêu trong phần hạn chế. |

## 7. Nhật ký thực nghiệm (bắt buộc)

File `docs/nhat-ky-thuc-nghiem.md` ghi lại toàn bộ quá trình. Sau mỗi bước hoàn chỉnh, thêm một mục theo đúng mẫu ở đầu file, gồm: mục tiêu; đã làm gì (file code, lệnh chạy); lý do chọn cách này; phương án khác đã cân nhắc và vì sao không chọn; bằng chứng; kết quả và kết luận; ảnh hưởng tới bước sau.

Quy tắc ghi:

- Mỗi lý do chọn hoặc không chọn phải gắn một trong hai nhãn. **[đo]**: có số liệu so sánh, kèm đường dẫn tới file trong `results/`. **[lập luận]**: dựa trên tính chất phương pháp hoặc giới hạn tài nguyên, chưa đo.
- Ưu tiên **[đo]**. Phương án nào kiểm chứng được trong vài phút thì phải chạy để có số, không dừng ở lập luận.
- So sánh hiệu quả giữa các cách phải có bảng số cụ thể (chỉ số, độ lệch chuẩn nếu có, thời gian), không viết chung chung "tốt hơn".
- Ghi cả những gì thất bại hoặc trái dự đoán.
- Cuối file có **Bảng quyết định** tổng hợp: quyết định, phương án thay thế, bằng chứng, nhãn.

Phần "Phương pháp" và "Kết quả thực nghiệm" của báo cáo được viết lại từ nhật ký này.

## 8. Cấu trúc sản phẩm trong repo

- `src/`: code Python chạy bằng dòng lệnh (`python -m src.<module> --help`): chia dữ liệu, rút đặc trưng, huấn luyện, đánh giá, các phép biến đổi kiểm chứng.
- `results/<thí_nghiệm>/`: `metrics.json`, `classification_report.txt`, hình Confusion Matrix; `results/summary.csv` và `results/summary.md` tổng hợp mọi cấu hình.
- `results/figures/`: hình dùng trong báo cáo (đường cong theo k, đường cong học, biểu đồ độ sụt theo từng phép biến đổi, ảnh phân đoạn, ảnh dự đoán sai).
- `models/`: mô hình dùng cho demo (mỗi file dưới 50 MB).
- `checkpoints/<run>/`: trọng số của từng lần huấn luyện CNN (`best.keras`: kiến trúc và trọng số tốt nhất theo macro-F1 trên val, không kèm trạng thái bộ tối ưu; `state.json`: lịch sử huấn luyện). Commit vào repo để chạy lại không phải huấn luyện lại.
- `data/aug_author/`: bản Augmented của tác giả bộ dữ liệu, dùng ở mục 12. `logs/`: log của các lần chạy.
- `app/app.py`: demo tải ảnh lên và nhận giống chuối dự đoán cùng xác suất 4 lớp. `app/variety_info.json` chỉ ghi thông tin có nguồn dẫn; chỗ chưa có nguồn để `"TODO"`.
- `report/`: báo cáo `report.md` và bản `.docx` theo đúng các mục ở phần 3. Bảng thành viên và mức độ hoàn thành để trống cho nhóm tự điền.
- `slides/`: slide trình bày theo các mục ở phần 3, có ghi chú thuyết trình cho từng slide. Bản chính là Beamer LaTeX theo style UIT (`.tex` và `.pdf`); bản `.pptx` cùng nội dung được sinh từ cùng một nguồn.
- `docs/nhat-ky-thuc-nghiem.md`: nhật ký theo mục 7.
- `docs/hoi-dap-bao-ve.md`: các câu hỏi có thể gặp khi trình bày, mỗi câu trả lời dẫn tới một bảng hoặc hình cụ thể của đồ án.
- `README.md`: cách cài đặt, cách chạy lại toàn bộ thí nghiệm và demo, bảng kết quả chính.

## 9. Nguyên tắc

- **Không ghi số liệu không có thật.** Mọi con số trong báo cáo, slide, README, nhật ký lấy từ file trong `results/` do code sinh ra. Thí nghiệm chưa chạy thì ghi là chưa có.
- Mỗi nhận định trong báo cáo dẫn tới một bảng hoặc hình cụ thể.
- Cố định seed (`random`, `numpy`, `tensorflow`) và lưu phiên bản thư viện vào `results/environment.txt`.
- Trong báo cáo có ít nhất một ví dụ tính tay: Precision và Recall của một lớp từ Confusion Matrix, số tham số của một lớp CNN, khoảng cách giữa hai vector đặc trưng.

## 10. Lưu ý khi chạy

- Máy chỉ có CPU. Lưu đặc trưng đã rút vào `data/cache/` để không tính lại. Với mô hình đóng băng, tính trước đầu ra phần tích chập một lần rồi chỉ huấn luyện phần đầu phân lớp.
- Lệnh chạy lâu thì chạy nền, ghi log vào `logs/`, lưu checkpoint mỗi epoch vào `checkpoints/` và hỗ trợ `--resume`.
- Commit sau mỗi bước hoàn chỉnh, làm trên branch `dev`. Mỗi commit của một bước thí nghiệm đi kèm mục nhật ký tương ứng.
- Khi tiếp tục công việc sau khi bị gián đoạn, đọc nhật ký để biết đã làm tới đâu.

## 11. Thứ tự thực hiện

1. Chia dữ liệu, kiểm tra ảnh gần trùng, thống kê dữ liệu, thí nghiệm D1.
2. Đặc trưng màu + KNN và Logistic Regression (mục 6.2, 6.4).
3. Đặc trưng cạnh, HOG, ghép đặc trưng (mục 6.3).
4. CNN hướng A.
5. CNN hướng B, rồi so sánh hai hướng (mục 6.5).
6. Mất cân bằng dữ liệu (mục 6.6).
7. Phân đoạn tách nền (mục 6.7).
8. Đánh giá cuối trên test, phân tích lỗi, tổng hợp bảng và hình.
9. Demo, báo cáo, slide, tài liệu hỏi đáp, README.
10. Phần mở rộng (mục 12): ba nhánh so sánh độc lập với pipeline gốc.

## 12. Phần mở rộng: ba nhánh so sánh độc lập

Sau khi hoàn tất mục 1-11, đồ án thêm ba nhánh. Mỗi nhánh chỉ đổi **một thứ** so với pipeline gốc và được so sánh độc lập với nhau và với pipeline gốc; các nhánh không chồng lên nhau.

| Nhánh | Thay đổi so với pipeline gốc | Giữ nguyên |
|---|---|---|
| **G**: gốc | (mốc so sánh: ảnh gốc resize 256×256, 9 cấu hình đã chốt ở bước 8) | - |
| **X**: xử lý dữ liệu | Thêm làm sạch, tiền xử lý và tăng cường dữ liệu do nhóm thiết kế | 9 cấu hình và siêu tham số của G; cách chia tập |
| **T**: bản Augmented của tác giả | Tập huấn luyện lấy từ bản "Augmented Banana Classification Dataset" (7413 ảnh) của tác giả bộ dữ liệu | 9 cấu hình và siêu tham số của G |
| **B**: phương pháp của bài báo | Phương pháp phân loại lấy từ bài báo đã công bố trên chính bộ dữ liệu này | Dữ liệu và cách chia tập của G |

### 12.1 Quy tắc chung

- **Cùng một tập chấm.** Mọi nhánh báo cáo kết quả trên 371 ảnh test gốc của mục 5 (nhánh X chấm trên chính các ảnh đó sau khi qua bước tiền xử lý của nhánh). Mọi lựa chọn bên trong một nhánh chỉ dựa trên train và val.
- **Bộ kiểm tra khó.** Vì các mô hình tốt nhất của nhánh G đã đúng gần hết tập test, điểm trên ảnh gốc không đủ để phân biệt các nhánh. Mỗi mô hình được chấm thêm trên 6 phiên bản biến đổi của tập chấm: nền hoán đổi (quả chuối được ghép lên nền lấy từ ảnh của một lớp khác), V×0.6, V×1.4, nhiễu Gauss σ = 10, xoay +30°, che 25%. Phép biến đổi áp lên ảnh thô, trước mọi bước tiền xử lý của nhánh. **Điểm bền** là trung bình macro-F1 trên 6 phiên bản này.
- Chỉ số: macro-F1 (chính), Accuracy, số ảnh sai, khoảng tin cậy bootstrap trên test, điểm bền.
- Kết quả từng nhánh nằm ở `results/E1_xu_ly/`, `results/E2_aug_tac_gia/`, `results/E3_bai_bao/`; bảng so sánh bốn nhánh ở `results/so_sanh_nhanh/`.

### 12.2 Nhánh X: xử lý dữ liệu (E1)

| # | Tính chất | Thí nghiệm |
|---|---|---|
| X1 | Làm sạch: ảnh gần trùng vắt qua các tập làm kết quả lạc quan; ảnh mờ và nhãn sai làm nhiễu việc học. | Thống kê ảnh lỗi, ảnh gần trùng, độ nét, ảnh nghi sai nhãn. Loại khỏi train các ảnh gần trùng (pHash, Hamming ≤ 2) với ảnh val/test và các bản lặp trong train. Kiểm tra thêm: mỗi quả được chụp nhiều mặt (theo bài báo dữ liệu), nên so cross-validation chia ngẫu nhiên với cross-validation chia theo khối ảnh liên tiếp. |
| X2 | Tiền xử lý: cân bằng trắng theo nền giấy trắng khử sai khác ánh sáng; tách nền khử thiên lệch bối cảnh đo được ở S2; cắt theo quả khử khác biệt khoảng cách chụp. | Bốn mức: không xử lý; cân bằng trắng; cân bằng trắng + nền phẳng; cân bằng trắng + nền phẳng + cắt theo quả. |
| X3 | Tăng cường dữ liệu chỉ trên train làm mô hình bền hơn với đúng loại biến đổi được tăng cường. | Ba mức: không; hình học + quang học (lật, xoay 90°, xoay ±15°, độ sáng ±15%, làm mờ, nhiễu: cùng loại phép với công thức của tác giả, 2 bản mỗi ảnh); thêm thay nền ngẫu nhiên. |
| X4 | Tổ hợp được chọn trên val theo **điểm chọn** = trung bình macro-F1 của 7 phép thử (ảnh gốc và 6 phép của bộ kiểm tra khó), lấy trung bình hai mô hình đại diện: cấu hình truyền thống tốt nhất và embedding MobileNetV3 đóng băng + Logistic Regression. Sai số của điểm chọn ước lượng bằng bootstrap trên ảnh val. | Bảng tổ hợp × phép thử. Hai tổ hợp được chạy lại đủ 9 cấu hình của G: **X-a** là tổ hợp có điểm chọn cao nhất; **X-b** là tổ hợp có điểm chọn cao nhất trong các tổ hợp không xử lý ảnh lúc suy luận (chỉ can thiệp vào tập train). |

Ghi chú: quy tắc chạy thêm X-b được bổ sung sau khi có bảng chọn (nhật ký bước 13), vì các tổ hợp đứng đầu cách nhau ít hơn sai số của điểm chọn và thuộc hai chiến lược khác nhau: sửa ảnh lúc suy luận, hoặc chỉ làm đa dạng tập train.

### 12.3 Nhánh T: bản Augmented của tác giả (E2)

Bản Augmented là bản xuất từ Roboflow: mỗi ảnh gốc có 3 file (1 bản gần như nguyên gốc và 2 bản tăng cường), tên file giữ tên ảnh gốc nên ánh xạ được về ảnh gốc.

| # | Cách dùng | Thí nghiệm |
|---|---|---|
| T-kr | **Không rò rỉ:** train = 3 file của mỗi ảnh gốc thuộc tập train của G; val và test = ảnh gốc của G. | Chạy 9 cấu hình; so trực tiếp với G trên cùng tập test. |
| T-tl | **Theo thông lệ:** gộp 7413 file, chia ngẫu nhiên phân tầng 70/15/15 (seed 42), không quan tâm ảnh gốc. | Chạy 9 cấu hình; báo cáo trên tập test của chính cách chia này, kèm tỉ lệ ảnh test có "anh em" cùng ảnh gốc nằm trong train. Chênh lệch với T-kr là mức thổi phồng (đối chiếu D1). |

### 12.4 Nhánh B: phương pháp của bài báo (E3)

Hai bài báo trên bộ dữ liệu này:

- Ferdaus và cộng sự (2025), *Data in Brief* 58, 111239: bài báo mô tả dữ liệu; không huấn luyện mô hình và không công bố kết quả phân loại. Phần "phương pháp" là quy trình xử lý và tăng cường dữ liệu, đã được kiểm chứng ở nhánh T.
- Ergün (2025), *Scientific Reports* 15, 10366: rút đặc trưng bằng Vision Transformer (ViT) pretrained rồi phân lớp bằng SVM; so với đặc trưng ResNet, SqueezeNet và các bộ phân lớp GBM, MLP, CNN. Dùng bản Augmented, 5-fold cross-validation. Kết quả công bố trên BananaImageBD: ViT + SVM đạt accuracy 99.70%, F1 0.9965.

Hai hướng:

| Hướng | Nội dung |
|---|---|
| **B1: trong phạm vi môn học (tới mức CNN)** | Giữ ý tưởng "mạng pretrained làm bộ rút đặc trưng + bộ phân lớp", nhưng bộ rút đặc trưng là CNN: ResNet50, MobileNetV3-Small (đã dùng ở hướng B của mục 6.5), SqueezeNet (CNN đối chứng của bài báo). Bộ phân lớp: SVM, Logistic Regression, KNN, MLP (các lớp Dense). |
| **B2: đúng như bài báo** | ViT-B/16 pretrained ImageNet làm bộ rút đặc trưng (vector 768 chiều của token phân lớp) + SVM; thêm GBM và MLP như bài báo. ViT nằm ngoài nội dung môn học; hướng này chỉ để đối chiếu. |

Mỗi hướng chấm theo ba giao thức: (i) như bài báo: bản Augmented, 5-fold phân tầng, không giữ nhóm; (ii) cùng dữ liệu nhưng 5-fold giữ các file cùng ảnh gốc trong một fold; (iii) giao thức của đồ án: học trên train+val gốc, chấm trên test gốc và bộ kiểm tra khó. (i) để so với số bài báo công bố; (i) - (ii) là mức thổi phồng do rò rỉ; (iii) để so với nhánh G.

Bài báo không nêu tên checkpoint ViT, kernel và siêu tham số của SVM, kiến trúc của bộ phân lớp "CNN"; đồ án ghi rõ lựa chọn của mình cho từng chỗ thiếu và không tái hiện bộ phân lớp "CNN" trên đặc trưng vì không có mô tả. Cả hai bài báo đều không dùng YOLO.

## 13. Lưới đầy đủ: mọi lựa chọn đều so với mọi phương án thay thế (L1-L3)

Các thí nghiệm ở mục 6 đổi từng yếu tố một (ví dụ P1 chỉ đổi k, C5 chỉ đổi cách ghép trên một cặp đặc trưng), và bước chốt cấu hình truyền thống chỉ quét 8 bộ đặc trưng với k ∈ {1, 3, 5}. Cách đó trả lời "yếu tố này có tác dụng gì" nhưng chưa chứng minh được cấu hình đã chốt là tốt nhất trong mọi tổ hợp. Mục này bổ sung lưới đầy đủ (full factorial): mỗi lựa chọn được so với mọi phương án thay thế, trong khi các yếu tố còn lại cũng lần lượt nhận mọi giá trị.

| # | Câu hỏi | Thí nghiệm |
|---|---|---|
| L1 | Trong mọi tổ hợp đặc trưng × bộ phân lớp × siêu tham số của nhóm truyền thống, tổ hợp nào tốt nhất? Cấu hình đã chốt ở bước 3 đứng ở đâu? Từng lựa chọn (bình chọn, độ đo, chuẩn hóa, cách ghép, k) có hơn phương án thay thế trên mọi cấu hình còn lại không? | 11 đặc trưng đơn (6 màu, 4 toán tử cạnh, HOG) và 30 cặp ghép (6 màu × 5 hình dạng), tức 41 bộ đặc trưng. Mỗi bộ: KNN với k ∈ {1, 3, 5, 7, 9} × độ đo và chuẩn hóa (Euclidean hoặc Manhattan trên z-score; Euclidean trên vector đơn vị; Hellinger cho đặc trưng dạng histogram) × hai cách bình chọn; Logistic Regression với C ∈ {0.01, 0.1, 1, 10, 100}; Linear SVM với C ∈ {0.001, 0.01, 0.1, 1, 10}. Đặc trưng ghép: mọi cấu hình chạy với cả hai cách ghép (z-score chung, chuẩn hóa từng phần). 5-fold CV trên train+val. So từng cặp phương án của một yếu tố trên mọi cặp cấu hình chỉ khác nhau ở yếu tố đó. |
| L2 | Với từng CNN, tổ hợp cấu hình huấn luyện nào tốt nhất trên val? Có trùng với biến thể đã chốt ở bước 4-5 không? | Lưới đầy đủ của từng mô hình, cùng tập train, cùng seed: `a_lenet` (ảnh vào 32, 64, 128 × có/không tăng cường), `a_dropout` (có/không Dropout × có/không tăng cường), `a_vgg16` (learning rate 1e-2, 1e-3, 1e-4, 1e-5), `b_mobilenetv3` giai đoạn 2 (learning rate 1e-3, 1e-4, 1e-5 × có/không tăng cường), `b_resnet50` giai đoạn 2 (learning rate 1e-4, 1e-5 × có/không tăng cường). Chọn theo macro-F1 trên val; test chỉ chấm cho cấu hình được chọn. |
| L3 | Vì sao chọn cấu hình theo cross-validation mà không theo tập test? | Mỗi cấu hình của L1 được học trên train+val rồi chấm thêm trên test. So cấu hình "chọn theo CV" với cấu hình "chọn theo test": chênh lệch điểm test giữa hai cách chọn là mức lạc quan nếu dùng test để chọn. Đo thêm tương quan hạng giữa điểm CV và điểm test. |
| D2 | Vì sao dùng Version 2 của bộ dữ liệu mà không dùng Version 1 (2512 ảnh gốc)? | Tải ảnh gốc Version 1, tìm các ảnh chỉ có ở một phiên bản (md5), kiểm tra chúng có gần trùng ảnh Version 2 không (pHash), rồi thêm chúng vào phần huấn luyện của 4 cấu hình truyền thống đã chốt. Phần đánh giá giữ nguyên: fold giữ lại của 5-fold CV và tập test của Version 2. |

Quy tắc:

- L3 dùng tập test nhiều lần, nên **chỉ để kiểm chứng quy trình**. Mọi cấu hình đã chốt và mọi con số trong bảng kết quả chính vẫn được chọn theo CV hoặc val như mục 5.
- Cấu hình đã chốt ở bước 3 và bước 4-5 chỉ bị thay nếu lưới đầy đủ tìm ra cấu hình hơn nó quá một độ lệch chuẩn (nhóm truyền thống) hoặc cao hơn trên val (CNN). Nếu chênh lệch nằm trong độ lệch chuẩn thì giữ cấu hình cũ và ghi rõ là "chưa đủ cơ sở phân biệt", để các nhánh mở rộng (mục 12) vẫn so được với pipeline gốc.
- Các run CNN mới của L2 được huấn luyện trên máy khác với máy đã sinh các run cũ (Windows, CPU 10 nhân, so với Linux, CPU 4 nhân), cùng mã nguồn, cùng seed, cùng phiên bản thư viện. Bảng L2 vì vậy không so thời gian huấn luyện giữa các run.
- Ghi chú thêm sau khi L2 chạy xong (bước 19 của nhật ký), không phải quy tắc đặt trước: quy tắc "cao hơn trên val thì đổi" được áp dụng nguyên văn cho bảng kết quả cuối, 4/5 CNN đổi biến thể. Quy tắc không có ngưỡng hòa và nhóm không thêm ngưỡng sau khi thấy số liệu. Các nhánh mở rộng (mục 12) và các thí nghiệm N6 đến N8, I1, I2, S2 giữ biến thể của bước 4-5, vì nhánh X và T đã huấn luyện theo công thức đó.
- Với yếu tố "cách ghép", không kết luận từ phép so từng cặp cùng C: chuẩn hóa từng phần chia mỗi phần cho căn bậc hai số chiều, nên cùng một C nó ứng với mức điều chuẩn mạnh hơn nhiều. Hai cách ghép được so theo từng mức C (`table_fusion_by_c.md`) và ở siêu tham số tốt nhất của từng cách (`table_fusion_best.md`, `table_fusion_hog.md`).
- Code: `src/experiments/chung/grid.py`, `src/experiments/quocduy/data_d2.py`; kết quả: `results/L1/`, `results/L2/`, `results/L3/`, `results/D2/`; chạy lại: `python -m src.run L1-QD L1-TD L1 L3 L2-QD L2-K L2`. Từ đợt v2, L1 ghi theo họ: L1-QD ghi `results/L1/records/mau.json`, L1-TD ghi `canh.json`, `hog.json`, `ghep.json`; bước chung `L1` nối 4 file thành `results/L1/metrics.json` rồi dựng bảng. L3 và `--tables` đọc bản ghi qua `load_l1()` (`src/experiments/chung/grid.py`): đủ 4 file trong `results/L1/records/` thì nối chúng theo thứ tự họ (cho đúng nội dung của `metrics.json`), thiếu thì đọc `results/L1/metrics.json`; nhờ vậy L3 chỉ cần chạy sau L1-QD và L1-TD, không phải đợi bước gộp. Dựng lại bảng của L1 và L3 mà không tính lại: `python -m src.experiments.chung.grid --only L1 --tables` rồi `python -m src.experiments.thaiduy.grid --only L3`.

## 14. Thí nghiệm bổ sung L4-L9 và quy tắc chọn (ghi trước khi chạy)

Mục này ghi ngày 26/11/2026, **trước khi chạy bất kỳ mã nào của L4-L9** (bài học của bước 19: ngưỡng hòa phải ghi trước khi thấy số liệu). Văn bản lấy từ kế hoạch v2 (mục A.3) và các điểm nhóm chốt sau khi rà soát thiết kế. Sau khi chạy, quy tắc dưới đây được áp dụng nguyên văn; mọi ghi chú thêm sau khi thấy số liệu phải ghi rõ là ghi sau.

| Mã | Yếu tố và các mức | Số cấu hình / run mới | Chủ |
|---|---|---|---|
| L4a | Mở rộng C: LogReg C ∈ {1000, 10000}; Linear SVM C ∈ {100, 1000}; trên cả 41 bộ đặc trưng của L1, bộ ghép chạy cả 2 cách ghép | 11×4 + 30×8 = 284 | thaiduy |
| L4b | Ghép 3 phần: 6 màu × 4 toán tử cạnh × HOG = 24 bộ; thêm cạnh + HOG = 4 bộ. Mỗi bộ: lưới ghép của L1 (60) + C mở rộng (8) | 28 × 68 = 1904 | thaiduy |
| L4c | Tham số HOG: kích thước {64×128, 128×128} × cell {8, 16} × bin {6, 9, 12} = 12 biến thể (1 đã có), mỗi biến thể lưới đặc trưng đơn (50) | 11 × 50 = 550 | thaiduy |
| L5 | Vùng ảnh đưa vào rút đặc trưng: {toàn ảnh (= L1, không chạy lại); nền phẳng (mask Otsu trên khoảng cách màu, phương pháp S1 đã chọn); cắt theo khung bao của mask, lề 12%, giữ nền; nền phẳng + cắt} × 11 đặc trưng đơn + 6 cặp màu + HOG × lưới bộ phân lớp L1. Với cấu hình tốt nhất theo CV của mỗi mức: chấm thêm test gốc và test "nền hoán đổi" (không dùng để chọn) | 3 mức × (480 + 360) = 2520 | quocduy |
| L6 | Số bin histogram: Hist RGB {16, 32, 64} mỗi kênh; Hist HSV {(4,4,4), (8,8,8), (16,16,16)}; Hist H-S {(4,4), (8,8), (16,16)} = 9 biến thể (3 đã có) × lưới đặc trưng đơn (50) | 6 × 50 = 300 | quocduy |
| L7 | a_lenet: ảnh vào {32, 64, 128} × tăng cường {không, có} × lr {1e-2, 1e-3, 1e-4} (18 ô, 6 đã có). a_dropout: Dropout {có, không} × tăng cường × lr {1e-2, 1e-3, 1e-4} (12 ô, 4 đã có). Sau đó vòng 2 nhiều seed | 12 + 8 = 20 run; vòng 2 ước tính không quá 16 run, không có trần | quocduy |
| L8a | a_vgg16 đóng băng: lr {1e-2, 1e-3, 1e-4, 1e-5} × tăng cường {không, ngoại tuyến ×2} (mỗi ảnh train sinh 2 bản bằng lớp tăng cường của `models/cnn/models.augmentation`, seed cố định; đặc trưng VGG16 tính một lần) | 4 run | khoa |
| L8b | a_vgg16 fine-tune block5 (đầu lấy từ run đóng băng tốt nhất của L8a theo val seed 42): lr {1e-4, 1e-5}, không tăng cường; cache đầu ra block4 | 2 run | khoa |
| L8c | Hướng B, mức "đóng băng" (giai đoạn 1): lr {1e-2, 1e-3, 1e-4} cho MobileNetV3 và ResNet50 (lr 1e-3 đã có) | 4 run | khoa |
| L8d | Vòng 2 nhiều seed cho a_vgg16 (ô của L8a + L8b), b_mobilenetv3, b_resnet50 (ô của L2 + L8c) | ≈ 6 + 6 + 8 run | khoa |
| L9 | Embedding ImageNet đóng băng {VGG16 trung bình 7×7 (512), ResNet50 sau GAP (2048), MobileNetV3-Small sau GAP (576)} × lưới bộ phân lớp đặc trưng đơn của L1 (KNN 30, LogReg 5, SVM 5), 5-fold CV trên train+val, chấm test cho cấu hình chọn theo CV | 3 × 40 = 120 | khoa |

Quy tắc chọn:

- **Truyền thống (L4, L5, L6, L9):** giữ quy tắc mục 13. Chỉ thay cấu hình đã chốt nếu cấu hình mới hơn nó **quá** một độ lệch chuẩn CV của cấu hình đã chốt (0.0031 với cấu hình ghép). Chênh đúng bằng một độ lệch chuẩn là chưa quá. Không thì ghi "chưa đủ cơ sở phân biệt" và giữ. Với L9, embedding không phải đặc trưng thủ công: "thay" ở `results/L9/table_rule.md` đọc là "vượt quá một độ lệch chuẩn", không thay `trad_fusion`.
- **CNN (L7, L8), hai vòng:**
  - Vòng 1: mọi ô của lưới chạy seed 42.
  - Vòng 2: mọi ô có macro-F1 val ≥ (cao nhất của mô hình đó − **0.006**) chạy thêm seed 43 và 44, tức **3 seed** (42, 43, 44). Ngưỡng 0.006 = độ lệch chuẩn giữa các seed đã đo ở N3 (`results/N3/table_seeds.md`).
  - **Vòng 2 không có trần số run.** Con số "16 run" của L7 chỉ là ước tính. Lý do (AI đề xuất, nhóm duyệt): muốn đặt trần thì phải xếp hạng các ô trong cửa sổ theo macro-F1 seed 42, mà ngưỡng 0.006 nói chính thứ hạng đó là nhiễu; trần sẽ đưa lại đúng thiên lệch một seed mà vòng 2 sinh ra để bỏ (bài học bước 19). Thời gian bị chặn: xấu nhất lý thuyết khoảng 2 giờ cho L7, và chạy lại là chạy tiếp.
  - Seed khác thì mọi phần học được đều học lại với seed đó: hướng B giai đoạn 2 lấy đầu từ run giai đoạn 1 cùng seed; a_vgg16 mở băng block5 lấy đầu từ run đóng băng cùng seed (cùng ô đóng băng đã làm đầu cho seed 42).
  - Chọn ô có trung bình 3 seed cao nhất. Hai ô chênh nhau không quá độ lệch chuẩn (lấy ô lớn hơn trong hai ô, `np.std` như N3) thì coi là hòa; hòa tính so với ô đứng đầu. Trong nhóm hòa: giữ ô đang chốt (`final_run` hiện tại) nếu nó nằm trong nhóm, không thì lấy ô có loss val trung bình thấp hơn. Ô thiếu seed thì không chọn (code dừng).
  - Bảng kết quả cuối chấm test bằng mô hình seed 42 của ô được chọn, kèm trung bình ± độ lệch chuẩn test của 3 seed (chỉ báo cáo, không dùng để chọn).
- Nhánh X, T và các thí nghiệm N6–N8, I2, S2 vẫn giữ biến thể của bước 4–5 (như bước 19), không huấn luyện lại.
- Không mã nào tự sửa `results/select_traditional/selected.json` hay `final_run`: quy tắc chỉ in bảng (`table_rule.md`, `table_<mô hình>.md`). Đổi cấu hình chốt là bước riêng, chạy lại `final_eval`, `error_figs`, `summarize`.

Chỗ code (`src/experiments/chung/grid.py`, kiểm bằng số giả ở `tests/test_new_grids.py`):

- `keep_or_replace(sel_f1, sel_std, new_f1)`: quy tắc truyền thống (so `> sel_std + 1e-12`, dung sai số thực); `rule_table` ghi `results/<mã>/table_rule.md`.
- `round2_cells(f1, tol=SEED_TOL)`: ô vào vòng 2 (`SEED_TOL = 0.006`, `CNN_SEEDS = (42, 43, 44)` ở `src/params.py`).
- `pick_cell(stats, chosen)`: chọn ô sau vòng 2, nhóm hòa, ô đang chốt.
- `seeded(model, run, args, seed, args_of)`: lệnh huấn luyện seed 43, 44 (kể cả run khởi tạo cùng seed); `cnn_grid`: vòng 1, vòng 2, bảng, chấm test ô được chọn; `run_sets`: lưới truyền thống chạy tiếp được.
- Lưới của từng người: `src/experiments/thaiduy/grid_l4.py` (L4a, L4b, L4c), `src/experiments/quocduy/grid_l5_l7.py` (L5, L6, L7), `src/experiments/khoa/grid_l8_l9.py` (L8a–L8d, L9).
- Chạy: `python -m src.run --who <người> --new [--dry-run]`. L8b cần L8a xong; L8d cần L8a–L8c. Bỏ vòng 2 của ResNet50 (mục "nên"): `python -m src.experiments.khoa.grid_l8_l9 --only L8d --skip b_resnet50`.

Hai lưới tùy chọn của kế hoạch v2 (mục A.3, mức "nên") **chưa có code lưới**, ghi ở đây để không bị thêm vào sau khi thấy số liệu:

| Mã | Yếu tố và các mức (nguyên văn A.3) | Số cấu hình / run | Chủ |
|---|---|---|---|
| L5 (tùy chọn) | Thêm mức "nền phẳng bằng mask k-means" (phương pháp thứ hai của T12) | ≈ 840 | quocduy |
| L7 (tùy chọn) | a_lenet kênh màu {RGB, xám} × 3 kích thước, lr tốt nhất | 3 run | quocduy |

Nếu làm, hai lưới này dùng đúng quy tắc chọn ở trên (L5: quy tắc truyền thống; L7: hai vòng của CNN) và phải có code, số cấu hình kiểm bằng `tests/test_new_grids.py`, trước khi chạy. Cờ `--gray` của `src/models/cnn/train.py` đã có.

### Thời gian ước tính của L4-L9 (một người chạy một lúc, CPU 16 luồng)

Ước lượng từ log của L1 và L2, chưa đo; riêng L8b chưa có số đo nào. Ba người chạy cùng lúc trên một máy thì không còn đúng. Báo cáo (mục 5.16) và README chép bảng này khi dựng.

| Người | Mã | Ước tính |
|---|---|---|
| quocduy | L5 khoảng 35-45 phút; L6 khoảng 10 phút; L7 vòng 1 khoảng 45 phút, vòng 2 kỳ vọng 10-35 phút | 1.7-2.3 giờ (xấu nhất khoảng 3.7 giờ) |
| thaiduy | L4a khoảng 15, L4b khoảng 30, L4c khoảng 20 phút | khoảng 1.1 giờ |
| khoa | L8a 25-30, L8c 4, L9 5-10, L8b 20-45 phút (chưa đo); L8d 90-145 phút, thêm 30-80 phút nếu ô mở băng vào vòng 2 | 2.5-4 giờ (xấu nhất khoảng 5.5 giờ); bỏ L8b và ngắt ở ResNet50: 1.2-1.5 giờ |

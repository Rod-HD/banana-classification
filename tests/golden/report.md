<!-- cover -->

ĐẠI HỌC QUỐC GIA THÀNH PHỐ HỒ CHÍ MINH

TRƯỜNG ĐẠI HỌC CÔNG NGHỆ THÔNG TIN

## BÁO CÁO ĐỒ ÁN MÔN HỌC

## CS231.R12: NHẬP MÔN THỊ GIÁC MÁY TÍNH

# NHẬN DIỆN GIỐNG CHUỐI TỪ ẢNH

Giảng viên hướng dẫn: TS. Mai Tiến Dũng

Nhóm sinh viên thực hiện:

| STT | Họ và tên | MSSV |
|---|---|---|
| 1 | Hoàng Quốc Duy | 24520373 |
| 2 | Nguyễn Thái Duy | 24520390 |
| 3 | Nguyễn Anh Khoa | 24520819 |

Mã nguồn: https://github.com/Rod-HD/banana-classification

TP. Hồ Chí Minh, năm 2026

<!-- /cover -->

## Mục lục

1. Thông tin thành viên và mức độ hoàn thành
2. Lý do chọn đề tài và tầm quan trọng của bài toán
3. Phát biểu bài toán
4. Phương pháp giải quyết
5. Kết quả thực nghiệm
6. Đánh giá, nhận xét và kết luận
7. Tài liệu tham khảo

Quy ước trong báo cáo: số thập phân viết bằng dấu chấm (ví dụ 0.994). Kích thước ảnh ghi theo thứ tự chiều rộng × chiều cao. Mọi con số lấy từ các file trong thư mục `results/` do code của đồ án sinh ra, mỗi bảng và hình đều ghi đường dẫn tới file gốc. Cách chạy lại toàn bộ thí nghiệm: `bash scripts/run_all.sh` (xem file README trong mã nguồn).

<!-- pagebreak -->

## 1. Thông tin thành viên và mức độ hoàn thành

Lớp CS231.R12, môn Nhập môn Thị giác máy tính.

| STT | Họ và tên | MSSV | Công việc phụ trách | Mức độ hoàn thành |
|---|---|---|---|---|
| 1 | Hoàng Quốc Duy | 24520373 |  |  |
| 2 | Nguyễn Thái Duy | 24520390 |  |  |
| 3 | Nguyễn Anh Khoa | 24520819 |  |  |

Mức độ hoàn thành chung của đồ án:

Các thành phần của đồ án:

| Thành phần | Vị trí |
|---|---|
| Báo cáo tổng kết | file này (`report/report.pdf`, `report/report.docx`) |
| Mã nguồn | https://github.com/Rod-HD/banana-classification |
| Slide trình bày | `slides/bao-cao-do-an.pdf` (Beamer LaTeX, nguồn ở `slides/bao-cao-do-an.tex`) |
| Chương trình demo | `app/app.py` (chạy bằng lệnh `python app/app.py`) |
| Kết quả thực nghiệm | thư mục `results/` (bảng, hình, số liệu thô) |
| Nhật ký thực nghiệm | `docs/nhat-ky-thuc-nghiem.md` |

## 2. Lý do chọn đề tài và tầm quan trọng của bài toán

### 2.1 Bối cảnh

Chuối có nhiều giống, mỗi giống khác nhau về hình dáng, màu vỏ, giá bán và cách dùng. Ở chợ đầu mối và cửa hàng trái cây, việc nhận ra giống chuối hiện vẫn dựa vào mắt và kinh nghiệm của người bán. Người không quen thì khó phân biệt, nhất là khi các giống có kích thước gần nhau hoặc khi quả đã chín và vỏ ngả cùng một màu vàng.

Bộ dữ liệu BananaImageBD do nhóm tác giả của East West University (Bangladesh) thu thập từ chính các chợ đầu mối và cửa hàng bán lẻ ở Dhaka và Rangpur. Theo mô tả của tác giả, bốn giống trong bộ dữ liệu là bốn giống chuối phổ biến nhất ở Bangladesh, và bộ dữ liệu nhắm tới các ứng dụng nông nghiệp chính xác, chế biến thực phẩm và quản lý chuỗi cung ứng [1], [17]. Một chương trình nhận ra giống chuối từ ảnh chụp có thể dùng ở khâu phân loại hàng, kiểm tra hàng nhập, hoặc giúp người mua tra cứu.

### 2.2 Lý do nhóm chọn đề tài

Trong các bài toán thuộc phạm vi môn học (phân loại ảnh, xác định vị trí, phát hiện đối tượng, phân đoạn), nhóm chọn phân loại ảnh vì đây là bài toán mà hầu hết kiến thức của môn học đều áp dụng được: đặc trưng màu, đặc trưng cạnh, HOG, KNN, bộ phân lớp tuyến tính và CNN. Bộ ảnh giống chuối phù hợp để so sánh các phương pháp đó vì ba lý do:

- Bốn giống khác nhau cả về màu vỏ lẫn hình dạng quả, nên có thể trả lời bằng thực nghiệm câu hỏi "đặc trưng màu hay đặc trưng hình dạng quan trọng hơn".
- Dữ liệu nhỏ (2471 ảnh) và mất cân bằng (lớp nhiều ảnh nhất gấp 2.2 lần lớp ít ảnh nhất). Đây là hoàn cảnh mà các hiện tượng đã học như quá khớp, lợi ích của transfer learning và ảnh hưởng của mất cân bằng dữ liệu thể hiện rõ.
- Mỗi ảnh chụp một quả trên nền trơn, nên áp dụng được cả các kỹ thuật phân đoạn tách nền, và kiểm tra được mô hình đang dựa vào quả chuối hay dựa vào nền ảnh.

### 2.3 Cơ sở thực hiện

- **Dữ liệu:** bộ BananaImageBD được công bố công khai trên Mendeley Data với giấy phép CC BY 4.0, có bài báo mô tả cách thu thập [1], [17].
- **Kết quả đối chiếu:** đã có một bài báo công bố kết quả phân loại trên chính bộ dữ liệu này (Vision Transformer kết hợp SVM, accuracy 99.70%) [18], nên nhóm có mốc để so sánh.
- **Kiến thức:** các phương pháp dùng trong đồ án đều nằm trong nội dung bài giảng của môn học [2]. Riêng Vision Transformer nằm ngoài nội dung môn học, nhóm chỉ dùng ở một nhánh đối chiếu (mục 5.13.4).
- **Tài nguyên:** nhóm chỉ có máy CPU. Với 2471 ảnh kích thước 256 × 256, mọi thí nghiệm, kể cả fine-tune CNN, chạy được trên CPU trong thời gian chấp nhận được.

### 2.4 Mục tiêu của đồ án

1. Xây dựng chương trình nhận một ảnh quả chuối và trả về giống chuối cùng xác suất của từng giống.
2. Thử các phương pháp đã học áp dụng được cho phân loại ảnh, so sánh chúng trên cùng một quy trình đánh giá, và giải thích kết quả bằng tính chất của từng phương pháp.
3. Kiểm tra mức độ đáng tin của kết quả: mô hình có dựa vào quả chuối không, kết quả có bị thổi phồng do cách chia dữ liệu không.

## 3. Phát biểu bài toán

### 3.1 Mô tả

Đây là bài toán phân loại ảnh nhiều lớp (multi-class image classification): mỗi ảnh thuộc đúng một trong bốn lớp, tương ứng bốn giống chuối Bangla Kola, Champa Kola, Sabri Kola và Sagor Kola.

### 3.2 Phát biểu hình thức

**Cho:**

- Tập nhãn C = {Bangla Kola, Champa Kola, Sabri Kola, Sagor Kola}, số lớp K = 4.
- Tập huấn luyện D = {(x_i, y_i)}, i = 1, ..., N, trong đó x_i là ảnh màu RGB kích thước W × H = 256 × 256 (mỗi điểm ảnh gồm 3 giá trị nguyên từ 0 đến 255) chụp một quả chuối, và y_i ∈ C là giống của quả chuối trong ảnh.

**Tìm:** hàm phân loại f nhận một ảnh x và trả về vector xác suất p = f(x) = (p_1, p_2, p_3, p_4), với p_k ≥ 0 và p_1 + p_2 + p_3 + p_4 = 1, sao cho nhãn dự đoán ŷ = argmax_k p_k trùng với nhãn thật y trên những ảnh không nằm trong tập huấn luyện.

Khi chương trình đã có f, việc sử dụng gồm:

- **Input:** một ảnh màu x chụp một quả chuối. Ảnh có kích thước bất kỳ, chương trình tự đưa về 256 × 256.
- **Output:** nhãn ŷ ∈ C (tên giống chuối) và vector xác suất p của 4 lớp.

Chất lượng của f được đo trên tập kiểm tra (test) tách riêng, bằng macro-F1 là chính, kèm accuracy, precision, recall của từng lớp và ma trận nhầm lẫn (mục 5.2).

### 3.3 Hình minh họa

![Minh họa bài toán: mỗi hàng là một ảnh trong tập test của bộ BananaImageBD [1] đi qua mô hình f (ở đây là MobileNetV3-Small của đồ án), cho ra xác suất của 4 lớp và nhãn dự đoán](../results/figures/problem_io.png)

### 3.4 Ràng buộc và phạm vi

- **Ảnh vào chụp một quả chuối** đã tách khỏi nải, đặt trên nền trơn, giống điều kiện thu thập của bộ dữ liệu.
- **Quả chuối thuộc một trong 4 giống** của tập nhãn C. Đầu ra của f chỉ gồm 4 lớp, không có lớp "khác". Vì vậy với một ảnh nằm ngoài phạm vi (giống chuối khác, một loại quả khác, hoặc ảnh không có chuối), chương trình vẫn chạy và vẫn trả về một trong 4 giống. Kết quả đó đúng với ràng buộc của bài toán nhưng không có ý nghĩa sử dụng. Muốn chương trình từ chối ảnh ngoài phạm vi thì phải phát biểu lại bài toán với lớp thứ năm "không thuộc 4 giống" và thu thêm dữ liệu cho lớp đó, phần này đồ án chưa làm.
- **Không xác định vị trí quả chuối** trong ảnh (không phải bài toán xác định vị trí hay phát hiện đối tượng), **không phân loại độ chín** và không xác định hàm lượng dinh dưỡng.

## 4. Phương pháp giải quyết

### 4.1 Tổng quan

Đồ án giải bài toán theo hai hướng, dùng chung một cách chia dữ liệu và một bộ độ đo để so sánh được với nhau:

- **Hướng truyền thống:** rút từ mỗi ảnh một feature vector do con người thiết kế (màu, cạnh, HOG), rồi đưa vào một bộ phân lớp (KNN, Logistic Regression, Linear SVM).
- **Hướng học sâu:** dùng mạng nơ-ron tích chập (CNN), mạng tự học đặc trưng từ dữ liệu. Phần này tách thành hướng A (các mô hình đúng như ví dụ trong bài giảng) và hướng B (mạng lớn hơn huấn luyện sẵn trên ImageNet, fine-tune lại).

![Sơ đồ tổng quan hai hướng giải quyết (hình do nhóm tự vẽ)](../results/figures/method_overview.png)

Phần lớn các phương pháp trong đồ án là phương pháp đã có, và được trình bày theo hai nhóm:

- **Phương pháp đã học trong bài giảng [2]:** báo cáo không trình bày lại nội dung của phương pháp. Mỗi mục chỉ nêu nhóm dùng nó như thế nào (tham số, số chiều của đặc trưng), khác bài giảng ở đâu và vì sao.
- **Phương pháp ngoài bài giảng** (Linear SVM, Dropout, Batch Normalization, tăng cường ảnh, MobileNetV3, ResNet, fine-tune, ngưỡng Otsu, khoảng cách Hellinger, cross-validation, bootstrap, Grad-CAM): báo cáo giới thiệu ngắn, nêu lý do dùng và dẫn nguồn.

Mỗi lựa chọn trong đồ án (đặc trưng nào, tham số nào, bộ phân lớp nào, chuẩn hóa và ghép ra sao, kích thước ảnh, learning rate, có tăng cường hay không) đều có thực nghiệm so sánh với các phương án thay thế, theo hai lớp:

- **Từng yếu tố một:** nêu tính chất của phương pháp, nêu dự đoán, rồi làm thí nghiệm để xem dự đoán có đúng không. Có 30 thí nghiệm kiểu này (mục 5.4 đến 5.10), kết quả nào trái dự đoán cũng được ghi lại.
- **Mọi tổ hợp cùng lúc (lưới đầy đủ):** 2280 cấu hình truyền thống và lưới giai thừa của từng CNN (mục 5.15), để kiểm tra cấu hình đã chốt có đứng đầu khi so với mọi phương án thay thế hay không.

**Thuật ngữ.** Báo cáo dùng các thuật ngữ của bài giảng [2] mà không định nghĩa lại: *feature vector* cho đặc trưng thủ công (màu, cạnh, HOG), *embedding* cho vector lấy từ mạng học sâu, *đặc trưng toàn cục* và *đặc trưng cục bộ*. Mục 4.5 xếp từng phương pháp của đồ án vào các loại này.

### 4.2 Hướng truyền thống: feature vector và bộ phân lớp

#### 4.2.1 Histogram màu

Histogram màu RGB và HSV là nội dung đã học [2], [3].

**Nhóm dùng như thế nào** (`src/features/color.py`):

- Histogram RGB: mỗi kênh 32 bin, ghép 3 kênh thành vector 96 chiều.
- Histogram HSV 3 chiều với (8, 8, 8) bin cho (H, S, V), thành 512 chiều.
- Mỗi histogram được chia cho tổng số điểm ảnh để tổng các phần tử bằng 1.

**Khác bài giảng.** Nhóm thêm histogram H-S: chỉ dùng hai kênh H và S với (8, 8) bin, thành 64 chiều, bỏ hẳn kênh độ sáng V. Lý do: thí nghiệm M2 cho thấy histogram HSV đủ 3 kênh vẫn sụt 0.33 đến 0.67 khi ảnh đổi độ sáng, còn bản H-S sụt không quá 0.027. Số bin được chọn bằng thí nghiệm M3.

#### 4.2.2 Moment màu

Moment màu là nội dung đã học [2], [4]. Nhóm tính ba moment (trung bình, độ lệch chuẩn, độ lệch) trên 3 kênh H, S, V đã chia về đoạn [0, 1], được vector 9 chiều.

#### 4.2.3 Màu chủ đạo

Màu chủ đạo bằng k-means là nội dung đã học [2], [21]. Nhóm dùng k = 3 trên giá trị RGB của điểm ảnh. Mỗi cụm cho 4 số (tỉ lệ điểm ảnh, R, G, B), các cụm sắp theo tỉ lệ giảm dần, được vector 12 chiều.

#### 4.2.4 Color Coherence Vector (CCV)

CCV là nội dung đã học [2], [5]. Nhóm lượng tử hóa ảnh về 64 màu, coi vùng liên thông có diện tích từ 1% ảnh trở lên là liên kết. Mỗi màu cho 2 số nên vector có 128 chiều.

#### 4.2.5 Đặc trưng cạnh

Bốn toán tử Roberts, Prewitt, Sobel, Laplacian và vector cạnh 512 chiều là nội dung đã học [2], [22], [39].

**Nhóm dùng như thế nào** (`src/features/edge.py`). Chuyển ảnh sang xám 256 × 256, tính độ lớn gradient bằng từng toán tử, rồi cộng độ lớn gradient theo từng hàng và từng cột: 256 tổng theo hàng và 256 tổng theo cột, tức 512 chiều. Nhóm chạy cả bốn toán tử. Toán tử dùng cho cấu hình cuối được chọn bằng thực nghiệm (thí nghiệm C1 và lưới L1 ở mục 5.15), không chọn trước.

#### 4.2.6 HOG (Histogram of Oriented Gradients)

HOG là nội dung đã học [2], [6]. Nhóm giữ đúng tham số của bài giảng (`src/features/hog.py`): ảnh xám 64 × 128, cell 8 × 8, 9 bin hướng không dấu, độ lớn gradient chia cho hai bin gần nhất, block 16 × 16 trượt mỗi lần 1 cell, chuẩn hóa L2 từng block, vector 7 × 15 × 36 = 3780 chiều. Thí nghiệm C3 thử 11 bộ tham số khác: với Logistic Regression (bộ phân lớp dùng cho HOG ở cấu hình cuối), không bộ nào hơn bộ của bài giảng quá độ lệch chuẩn.

**Khác bài giảng.** Nhóm tự cài đặt HOG thay vì gọi thư viện, để có thể bỏ bước chuẩn hóa block trong thí nghiệm C2. Khi đối chiếu với hàm `skimage.feature.hog` của thư viện scikit-image [29], hai kết quả lệch nhau nhiều nhất 2.2·10⁻⁷.

#### 4.2.7 Chuẩn hóa, ghép đặc trưng và độ đo khoảng cách

Ba việc dưới đây là phần nhóm tự thêm vào pipeline, nên mỗi lựa chọn có lý do và thực nghiệm kiểm chứng.

- **Chuẩn hóa trước khi đo khoảng cách.** Các chiều của một feature vector có thang đo khác nhau, chiều có giá trị lớn sẽ chi phối khoảng cách. Đồ án thử ba cách: z-score từng chiều (trừ trung bình, chia độ lệch chuẩn tính trên phần huấn luyện), chuẩn hóa về vector đơn vị, và Hellinger. Thí nghiệm P2 và lưới L1 so ba cách trên từng đặc trưng.
- **Độ đo khoảng cách:** Euclidean, Manhattan, cosine và Hellinger. Khoảng cách Hellinger nằm ngoài bài giảng: đó là khoảng cách Euclidean tính trên căn bậc hai của histogram đã chuẩn hóa tổng bằng 1 (cùng độ đo với phương án Hellinger trong hàm so sánh histogram của OpenCV [33], sai khác một hằng số nhân), chỉ dùng được cho đặc trưng không âm. Lý do dùng: nó không chia cho độ lệch chuẩn của từng bin nên không khuếch đại các bin hiếm như z-score (đo ở thí nghiệm C4).
- **Ghép đặc trưng màu với đặc trưng hình dạng (chuẩn hóa từng phần):** mỗi phần được chuẩn hóa z-score rồi chia cho căn bậc hai số chiều của phần đó. Lý do: sau z-score mỗi chiều có phương sai 1, nên bình phương khoảng cách Euclidean của một phần tỉ lệ với số chiều của nó, và phần HOG (3780 chiều) góp gấp 59 lần phần Hist H-S (64 chiều). Chia cho căn bậc hai số chiều đưa hai phần về cùng mức đóng góp. Phương án thay thế là ghép thẳng rồi z-score chung. Lưới L1 so hai cách trên 30 cặp đặc trưng và 3 bộ phân lớp (mục 5.15.3). Kết quả cần lưu ý: với bộ phân lớp tuyến tính, phép chia này làm đổi mức điều chuẩn, nên phải chọn lại C.

#### 4.2.8 Bộ phân lớp

- **KNN** (đã học [2], [8]): nhóm khảo sát số láng giềng k, độ đo khoảng cách, cách bình chọn (số đông, hoặc ưu tiên điểm gần) và thuật toán tìm láng giềng (Brute Force, K-D Tree, Ball Tree).
- **Logistic Regression** (đã học [2], [23]): bài toán có 4 lớp nên nhóm dùng bản đa lớp của scikit-learn (đầu ra softmax thay cho sigmoid), điều chuẩn L2. Nhóm khảo sát hệ số C (C càng nhỏ thì điều chuẩn càng mạnh).
- **Linear SVM** (ngoài bài giảng [24]): bộ phân lớp tuyến tính tìm siêu phẳng tách các lớp với lề lớn nhất. So với Logistic Regression, nó khác ở hàm mất mát (hinge bình phương, mặc định của `LinearSVC` trong scikit-learn) và không cho ra xác suất. Lý do dùng: bài báo gốc của HOG dùng Linear SVM làm bộ phân lớp [6], nên cần nó để biết kết quả của HOG có phụ thuộc vào bộ phân lớp hay không. Kết quả ở lưới L1: Linear SVM ngang Logistic Regression trên các đặc trưng nhiều chiều, và nhóm chọn Logistic Regression vì bài toán yêu cầu vector xác suất.

Cả ba bộ phân lớp dùng cài đặt của thư viện scikit-learn [16]. Siêu tham số của từng bộ phân lớp không chọn trước mà chọn bằng lưới đầy đủ (mục 5.7 và 5.15).

### 4.3 Hướng học sâu: CNN

#### 4.3.1 Hướng A: CNN theo ví dụ của bài giảng

**LeNet** (đã học [2], [9]). Mô hình `a_lenet` giữ kiến trúc LeNet. Khác LeNet gốc: ảnh vào là ảnh màu 64 × 64 và lớp ra có 4 lớp. Mô hình có 337976 tham số, huấn luyện từ đầu. Kích thước ảnh vào không chọn trước mà chọn bằng thực nghiệm trong ba mức 32, 64, 128 (mục 5.8.1 và lưới L2 ở mục 5.15.6). Biến thể dùng cho bảng kết quả cuối, chọn bằng lưới L2, có ảnh vào 128 × 128 và có tăng cường ảnh (1628216 tham số, vì lớp Dense đầu tiên lớn hơn).

**CNN có Dropout.** Mô hình `a_dropout` là CNN hai lớp tích chập, ảnh vào 128 × 128, có 1746260 tham số, huấn luyện từ đầu, với Dropout(0.5) đặt giữa hai lớp kết nối đầy đủ. Dropout nằm ngoài bài giảng [13]: trong lúc huấn luyện, mỗi nơ-ron bị tắt ngẫu nhiên với một xác suất cho trước; lúc dự đoán thì dùng đủ mọi nơ-ron. Lý do dùng: mô hình có 1.7 triệu tham số trong khi tập train chỉ có 1729 ảnh nên dễ quá khớp, và Dropout là cách giảm quá khớp không cần thêm dữ liệu. Thí nghiệm N3 và lưới L2 đo xem nó có tác dụng ở đây không. Kết quả là không, nên biến thể dùng cho bảng kết quả cuối bỏ lớp Dropout và có tăng cường ảnh (mục 5.15.6).

**VGG16 với transfer learning** (đã học [2], [10]). Mô hình `a_vgg16` làm theo ví dụ transfer learning của bài giảng: giữ và đóng băng phần tích chập của VGG16 với trọng số ImageNet [26] làm bộ rút đặc trưng (ảnh 224 × 224 cho ra bản đồ đặc trưng 7 × 7 × 512), bỏ 3 lớp kết nối đầy đủ, thêm phần đầu mới gồm Flatten, Dense(1024), Dense(256) và Softmax(4). Chỉ phần đầu mới được huấn luyện. Khác bài giảng: lớp ra có 4 lớp, và learning rate được chọn theo val trong bốn mức từ 1e-5 đến 1e-2 (lưới L2).

| Mô hình | Kiến trúc | Ảnh vào | Số tham số | Huấn luyện |
|---|---|---|---|---|
| `a_lenet` | Conv(6, 5×5) → MaxPool → Conv(16, 5×5) → MaxPool → Flatten → Dense(120) → Dense(84) → Softmax(4) | 64 × 64 × 3 | 337976 | từ đầu |
| `a_dropout` | Conv(32, 5×5) → MaxPool → Conv(16, 5×5) → MaxPool → Flatten → Dense(128) → Dropout(0.5) → Dense(64) → Softmax(4) | 128 × 128 × 3 | 1746260 | từ đầu |
| `a_vgg16` | VGG16 ImageNet (đóng băng phần tích chập) → Flatten → Dense(1024) → Dense(256) → Softmax(4) | 224 × 224 × 3 | 40669252 (huấn luyện 25954564) | chỉ phần đầu mới |

Bảng trên là cấu hình gốc của ba mô hình, dùng trong các thí nghiệm N1 đến N8. Mỗi mô hình còn các yếu tố huấn luyện (kích thước ảnh vào, có Dropout hay không, có tăng cường ảnh hay không, learning rate). Biến thể dùng cho bảng kết quả cuối được chọn theo val trong lưới đầy đủ của các yếu tố đó (mục 5.15.6).

#### 4.3.2 Hướng B: mạng huấn luyện sẵn trên ImageNet, fine-tune

Toàn bộ hướng B nằm ngoài bài giảng. **Lý do có hướng B:** bài giảng dừng ở transfer learning với phần thân đóng băng (VGG16). Hướng B trả lời hai câu hỏi mà hướng A không trả lời được: mở băng phần thân để huấn luyện tiếp có hơn đóng băng không (thí nghiệm N4), và một mạng ra đời sau VGG16, nhẹ hơn hoặc sâu hơn, có đáng dùng không (thí nghiệm N6).

**MobileNetV3-Small.** MobileNetV3 do Howard và cộng sự đề xuất [12], là họ mạng thiết kế cho thiết bị di động, có hai phiên bản Large và Small. Lý do chọn: máy của nhóm chỉ có CPU, và bản Small đủ nhẹ (0.94 triệu tham số) để fine-tune toàn bộ mạng trên CPU và để đưa vào demo. Đồ án dùng trọng số ImageNet có sẵn trong Keras [28], ảnh vào 224 × 224. Bỏ lớp phân loại 1000 lớp của mạng gốc, lấy đầu ra của phần thân qua GlobalAveragePooling được embedding **576 chiều**, rồi thêm Dropout(0.2) và Softmax(4). Mô hình `b_mobilenetv3` có 941428 tham số.

**ResNet50.** ResNet do He và cộng sự đề xuất [11], dùng kết nối tắt để huấn luyện được mạng rất sâu. Lý do chọn: đây là đại diện cho mạng lớn (23.6 triệu tham số), dùng để kiểm tra "mạng lớn hơn có tốt hơn không". Đồ án dùng phiên bản **ResNet50** (50 lớp) với trọng số ImageNet, ảnh vào 224 × 224, embedding sau GlobalAveragePooling có **2048 chiều**, phần đầu giống MobileNetV3. Mô hình `b_resnet50` có 23595908 tham số.

**Fine-tune** [28], [39]: sau khi lớp phân loại mới đã học xong trên phần thân đóng băng, mở băng phần thân và huấn luyện tiếp với learning rate nhỏ, để các đặc trưng học từ ImageNet thích nghi với ảnh chuối. Nhóm làm hai giai đoạn:

- Giai đoạn 1: đóng băng toàn bộ phần thân, chỉ huấn luyện lớp Softmax(4) mới thêm (2308 tham số với MobileNetV3, 8196 tham số với ResNet50).
- Giai đoạn 2: mở băng phần thân (toàn bộ mạng với MobileNetV3, riêng khối tích chập cuối conv5 với ResNet50 vì máy chỉ có CPU) và huấn luyện tiếp với learning rate nhỏ, có tăng cường ảnh. Learning rate và việc có tăng cường hay không được chọn theo val (thí nghiệm N4, N5 và lưới L2).

**Tăng cường ảnh** [28], [39]: ở mỗi epoch, mỗi ảnh train được biến đổi ngẫu nhiên (lật, xoay trong khoảng ±30°, phóng to hoặc thu nhỏ trong khoảng ±10%) và giữ nguyên nhãn, nên mạng không gặp lại đúng một ảnh hai lần. Lý do dùng: tập train nhỏ, và tăng cường là cách giảm quá khớp tác động thẳng vào đầu vào. Thí nghiệm N5 đo tác dụng này, thí nghiệm D1 đo điều kiện để dùng đúng (chỉ tăng cường sau khi chia tập).

**Batch Normalization** [14]: lớp chuẩn hóa đầu ra của lớp trước nó theo trung bình và phương sai. Lúc huấn luyện, lớp này dùng thống kê của từng lô ảnh; lúc dự đoán, nó dùng thống kê đã tích lũy. Nhóm không tự thêm lớp này, nó có sẵn trong MobileNetV3 và ResNet50. Khi fine-tune, các lớp Batch Normalization được giữ đóng băng. Lý do được đo ở thí nghiệm N4 (mục 5.8.2).

#### 4.3.3 Cấu hình huấn luyện chung

Tất cả CNN dùng bộ tối ưu Adam [25], hàm mất mát cross-entropy, lô 32 ảnh, seed cố định. Sau mỗi epoch, mô hình được chấm trên tập val, quá trình huấn luyện dừng sớm khi macro-F1 trên val không tăng sau một số epoch, và trọng số được giữ lại là trọng số của epoch tốt nhất. Cài đặt bằng TensorFlow và Keras [27], [28] (`src/cnn/`).

### 4.4 Phân đoạn tách nền

Ngưỡng toàn cục và gom cụm k-means [21] là nội dung đã học [2]. Nhóm thêm ba phương pháp ngoài bài giảng (`src/segmentation.py`):

- **Ngưỡng Otsu** [7]: tự chọn ngưỡng sao cho phương sai giữa hai nhóm điểm ảnh (nền và vật) lớn nhất. Lý do dùng: mỗi ảnh có độ sáng khác nhau, một ngưỡng cố định không hợp với mọi ảnh.
- **Ngưỡng thích nghi** (hàm có sẵn của OpenCV [33]): ngưỡng tính riêng cho từng điểm ảnh theo vùng lân cận của nó. Lý do dùng: ánh sáng trên nền không đều, một ngưỡng chung cho cả ảnh có thể không hợp.
- **Otsu trên khoảng cách màu tới màu nền** (do nhóm tự ghép): lấy màu nền ở viền ảnh, tính khoảng cách màu của từng điểm ảnh tới màu đó, rồi tách ngưỡng Otsu trên khoảng cách. Lý do dùng: nền giấy trắng khác quả chuối về màu rõ hơn về mức xám.

Thí nghiệm S1 so năm phương pháp này bằng số liệu. Trong đồ án, phân đoạn không phải là một bước của mô hình phân loại. Nó được dùng để tách ảnh thành "chỉ quả chuối" và "chỉ nền", từ đó kiểm tra mô hình dựa vào phần nào của ảnh (thí nghiệm S2).

### 4.5 Điểm khác biệt giữa các phương pháp

| Phương pháp | Loại biểu diễn | Toàn cục hay cục bộ | Số chiều | Giữ thông tin vị trí | Thông tin chính | Cần huấn luyện bộ rút đặc trưng |
|---|---|---|---|---|---|---|
| Histogram màu (RGB, HSV, H-S) | feature vector | toàn cục | 64 đến 512 | không | màu | không |
| Moment màu | feature vector | toàn cục | 9 | không | màu | không |
| Màu chủ đạo (k-means) | feature vector | toàn cục | 12 | không | màu | không |
| CCV | feature vector | toàn cục | 128 | một phần (tính liên thông) | màu | không |
| Vector cạnh (tổng theo hàng, cột) | feature vector | cục bộ theo hàng và cột | 512 | có | cạnh | không |
| HOG | feature vector | cục bộ theo cell 8 × 8 | 3780 | có | hình dạng | không |
| CNN học từ đầu (`a_lenet`, `a_dropout`) | embedding | cục bộ theo cửa sổ tích chập | 84, 64 (lớp áp chót) | có | do mạng tự học | có, trên ảnh chuối |
| CNN ImageNet đóng băng (`a_vgg16`) | embedding | cục bộ theo cửa sổ tích chập | 7 × 7 × 512 | có | học từ ImageNet | không (chỉ huấn luyện phần đầu) |
| CNN ImageNet fine-tune (`b_mobilenetv3`, `b_resnet50`) | embedding | cục bộ theo cửa sổ tích chập | 576, 2048 | mất sau GlobalAveragePooling | học từ ImageNet rồi chỉnh trên ảnh chuối | có |

Từ bảng này, nhóm rút ra các dự đoán để kiểm chứng ở mục 5: đặc trưng không giữ vị trí sẽ không đổi khi xáo trộn các mảnh ảnh (M1), đặc trưng màu sẽ mất tác dụng trên ảnh xám còn HOG thì không (M6), đặc trưng cục bộ chịu được che khuất tốt hơn đặc trưng toàn cục (C4), CNN học từ đầu cần nhiều dữ liệu hơn CNN dùng trọng số ImageNet (N2).

Về bộ phân lớp, các tính chất đã học cũng được kiểm chứng bằng số đo chứ không nhắc lại: KNN phụ thuộc vào độ đo và cách chuẩn hóa (P2, lưới L1), thời gian huấn luyện và dự đoán của KNN so với bộ phân lớp tuyến tính (P5), và biên quyết định tuyến tính cần đặc trưng nhiều chiều (P6).

### 4.6 Phần mở rộng: ba nhánh so sánh độc lập

Pipeline ở các mục trên được gọi là nhánh G (gốc). Sau khi hoàn tất, nhóm chạy thêm ba nhánh, mỗi nhánh chỉ thay một thứ so với nhánh G (mục 5.13):

- **Nhánh X:** thêm các bước xử lý dữ liệu do nhóm thiết kế (làm sạch, tiền xử lý, tăng cường).
- **Nhánh T:** huấn luyện bằng bản Augmented do chính tác giả bộ dữ liệu cung cấp.
- **Nhánh B:** chạy lại phương pháp của bài báo đã công bố trên bộ dữ liệu này [18] (đặc trưng từ mạng huấn luyện sẵn kết hợp SVM). Hướng B1 chỉ dùng CNN, nằm trong phạm vi môn học. Hướng B2 dùng Vision Transformer [19] đúng như bài báo, nằm ngoài nội dung môn học và chỉ để đối chiếu.

### 4.7 Quy trình đánh giá

- Chia dữ liệu một lần, cố định: 70% train, 15% val, 15% test, giữ nguyên tỉ lệ các lớp ở mỗi tập (stratified), `seed = 42` (file trong `data/splits/`).
- **Tập test chỉ dùng một lần ở cuối**, cho các cấu hình đã chốt (mục 5.11).
- Nhóm truyền thống: gộp train và val (2100 ảnh), chọn siêu tham số bằng 5-fold stratified cross-validation, báo cáo trung bình ± độ lệch chuẩn qua 5 fold. Chênh lệch nhỏ hơn độ lệch chuẩn được kết luận là "chưa đủ cơ sở phân biệt".
- **Cross-validation** (bài giảng chỉ nhắc tên; [16], [23]): chia 2100 ảnh thành 5 phần giữ nguyên tỉ lệ các lớp, lần lượt giữ lại một phần để chấm và học trên bốn phần còn lại, rồi lấy trung bình 5 lần chấm. Lý do dùng thay cho một tập val duy nhất: mỗi ảnh đều được dùng để chấm đúng một lần, và 5 lần chấm cho độ lệch chuẩn, tức thước đo để biết chênh lệch giữa hai cấu hình có đáng tin không. Thí nghiệm L3 (mục 5.15.4) kiểm chứng rằng chọn theo cross-validation cho đúng cấu hình tốt trên test.
- Nhóm CNN: huấn luyện trên train, chọn epoch và siêu tham số theo val. CNN không dùng cross-validation vì huấn luyện lặp 5 lần mỗi cấu hình trên CPU tốn quá nhiều thời gian.
- Các thí nghiệm biến đổi ảnh (xáo trộn, đổi độ sáng, nhiễu, che, xoay) chỉ áp phép biến đổi lên ảnh dùng để chấm. Mô hình luôn học trên ảnh sạch.
- Chỉ số chính là **macro-F1** vì dữ liệu mất cân bằng, báo cáo kèm accuracy, precision và recall từng lớp, ma trận nhầm lẫn.

## 5. Kết quả thực nghiệm

### 5.1 Dataset

Nhóm dùng bộ **BananaImageBD**, Version 2, phần ảnh gốc dành cho phân loại giống [1]. Đây là bộ dữ liệu có sẵn, không phải do nhóm thu thập.

- **Nguồn:** Mendeley Data, DOI 10.17632/ptfscwtnyz.2, giấy phép CC BY 4.0. Bài báo mô tả dữ liệu: Ferdaus và cộng sự, Data in Brief, 2025 [17].
- **Cách thu thập (theo [17]):** chuối mua ở chợ đầu mối và cửa hàng bán lẻ tại Dhaka và Rangpur (Bangladesh). Mỗi quả được tách khỏi nải, đặt trên giấy trắng dưới đèn LED trắng và chụp từ bốn mặt bằng camera sau của điện thoại iPhone 13 Pro Max. Ảnh được resize về 256 × 256.
- **Quy mô:** 2471 ảnh JPEG của 4 giống. 2469 ảnh có kích thước 256 × 256, 2 ảnh lệch kích thước nên code luôn resize. Không có file nào trùng nhau tuyệt đối (kiểm tra bằng md5).
- **Mất cân bằng:** Champa Kola có 994 ảnh, gấp 2.2 lần Bangla Kola (444 ảnh).

![Ảnh mẫu của 4 giống chuối trong bộ BananaImageBD [1]](../results/figures/data_samples.png)

Số ảnh mỗi lớp trong từng tập sau khi chia (`data/splits/`):

| Tập | Bangla Kola | Champa Kola | Sabri Kola | Sagor Kola | Tổng |
|---|---|---|---|---|---|
| train | 311 | 695 | 356 | 367 | 1729 |
| val | 66 | 150 | 76 | 79 | 371 |
| test | 67 | 149 | 77 | 78 | 371 |
| Tổng | 444 | 994 | 509 | 524 | 2471 |

![Số ảnh mỗi lớp trong ba tập train, val, test](../results/figures/data_split_counts.png)

**Ảnh gần trùng.** Nhóm dùng perceptual hash (pHash 64 bit) [30], [31] để tìm ảnh gần giống nhau. Có 42 cặp ảnh cách nhau khoảng cách Hamming không quá 2, tức cùng một quả chụp lại gần như y hệt, và 7 ảnh test có bản gần trùng trong train. Chia lại dữ liệu sao cho các ảnh gần trùng nằm cùng một fold không làm macro-F1 đổi quá ±0.007, nhỏ hơn độ lệch chuẩn giữa các fold (`results/D1/table_near_duplicates.md`). Trên tập test, hai mô hình tốt nhất cũng đúng 100% ở các ảnh không có bản gần trùng (`results/final/table_near_duplicates.md`).

Ngoài bản ảnh gốc, tác giả còn cung cấp bản Augmented (7413 ảnh). Đồ án không dùng bản này cho pipeline chính, lý do được đo ở thí nghiệm D1 (mục 5.4), và chỉ dùng ở nhánh mở rộng T và B. Bộ dữ liệu còn có Version 1 với 2512 ảnh gốc. Lý do dùng Version 2 mà không dùng Version 1 được đo ở thí nghiệm D2 (mục 5.4).

### 5.2 Độ đo

Đồ án dùng các độ đo đã học trong môn học [2]: accuracy, precision, recall và F1 của từng lớp, macro-F1, và ma trận nhầm lẫn (hàng là lớp thật, cột là lớp dự đoán, như bài giảng). Báo cáo không nhắc lại định nghĩa, chỉ nêu cách nhóm dùng:

- **Chỉ số chính là macro-F1**, không phải accuracy. Lý do: dữ liệu mất cân bằng (lớp nhiều ảnh nhất gấp 2.2 lần lớp ít ảnh nhất), và macro-F1 cho mỗi lớp trọng số như nhau nên một lớp bị nhận kém sẽ kéo nó xuống rõ. Thí nghiệm I1 (mục 5.9) so hai chỉ số bằng số liệu: bộ phân lớp luôn đoán lớp đông nhất có accuracy 0.402 nhưng macro-F1 chỉ 0.143.
- **Precision, recall từng lớp và ma trận nhầm lẫn** dùng để tìm lớp bị nhận kém và cặp lớp hay bị nhầm (mục 5.11).
- **Khi so hai cấu hình:** điểm của nhóm truyền thống ghi kèm độ lệch chuẩn qua 5 fold, và chênh lệch nhỏ hơn độ lệch chuẩn được kết luận là "chưa đủ cơ sở phân biệt". Các bảng của lưới đầy đủ (mục 5.15) ghi 4 chữ số thập phân vì các cấu hình dẫn đầu chỉ khác nhau từ chữ số thứ ba.
- **Khoảng tin cậy 95% bằng bootstrap** cho kết quả cuối trên test (ngoài bài giảng [32]): lấy mẫu lại có hoàn lại 371 ảnh test 2000 lần, tính macro-F1 của mỗi lần, rồi lấy phân vị 2.5% và 97.5%. Lý do dùng: tập test chỉ có 371 ảnh, nên cần biết chênh lệch giữa hai mô hình có vượt sai số do lấy mẫu hay không.

**Ví dụ tính tay 1: precision và recall từ ma trận nhầm lẫn.** Ma trận nhầm lẫn của `a_vgg16` trên tập test (`results/hand_calc/table_cm_a_vgg16.md`):

| Thực tế \ Dự đoán | Bangla Kola | Champa Kola | Sabri Kola | Sagor Kola |
|---|---|---|---|---|
| Bangla Kola | 64 | 1 | 0 | 2 |
| Champa Kola | 0 | 149 | 0 | 0 |
| Sabri Kola | 1 | 0 | 75 | 1 |
| Sagor Kola | 0 | 0 | 0 | 78 |

Với lớp Bangla Kola: TP = 64 (ô trên đường chéo). FP = tổng cột Bangla trừ TP = (64 + 0 + 1 + 0) - 64 = 1, là một ảnh Sabri bị đoán thành Bangla. FN = tổng hàng Bangla trừ TP = (64 + 1 + 0 + 2) - 64 = 3, là ba ảnh Bangla bị đoán thành Champa (1 ảnh) và Sagor (2 ảnh). Precision = 64 / (64 + 1) = 0.985, Recall = 64 / (64 + 3) = 0.955, F1 = 2 × 0.985 × 0.955 / (0.985 + 0.955) = 0.970. Kết quả khớp với `classification_report` trong `results/final/a_vgg16/`.

**Cách đọc ma trận nhầm lẫn theo tỉ lệ.** Chia mỗi ô cho tổng của hàng thì được tỉ lệ, và tổng mỗi hàng bằng 1. Hàng Bangla Kola có 67 ảnh: 64 / 67 = 0.955, 1 / 67 = 0.015 và 2 / 67 = 0.030. Nghĩa là 95.5% số ảnh Bangla Kola được đoán đúng (đây chính là recall của lớp Bangla Kola), 1.5% bị đoán nhầm thành Champa Kola và 3.0% bị đoán nhầm thành Sagor Kola. Tương tự, hàng Sabri Kola có 77 ảnh: 1 / 77 = 0.013, tức 1.3% số ảnh Sabri Kola bị đoán nhầm thành Bangla Kola và 1.3% bị đoán nhầm thành Sagor Kola.

**Ví dụ tính tay 2: khoảng cách giữa hai feature vector.** Vector moment màu 9 chiều (HSV đã chia về [0, 1]) của ảnh x = `Bangla_Kola_1.jpg` và y = `Champa_Kola_1.jpg` (`results/hand_calc/`):

| Thành phần | x (Bangla_Kola_1.jpg) | y (Champa_Kola_1.jpg) | x − y | (x − y)² | Trị tuyệt đối của x − y |
|---|---|---|---|---|---|
| mean H | 0.5101 | 0.5277 | -0.0177 | 0.000312 | 0.0177 |
| mean S | 0.0807 | 0.1471 | -0.0664 | 0.004414 | 0.0664 |
| mean V | 0.7770 | 0.6726 | +0.1044 | 0.010891 | 0.1044 |
| std H | 0.3993 | 0.1485 | +0.2508 | 0.062896 | 0.2508 |
| std S | 0.1833 | 0.1824 | +0.0009 | 0.000001 | 0.0009 |
| std V | 0.1433 | 0.1116 | +0.0317 | 0.001006 | 0.0317 |
| skew H | 0.0747 | -0.1999 | +0.2746 | 0.075392 | 0.2746 |
| skew S | 0.2600 | 0.2628 | -0.0028 | 0.000008 | 0.0028 |
| skew V | -0.2072 | -0.1558 | -0.0514 | 0.002643 | 0.0514 |

- Euclidean: d = √(Σ(x - y)²) = √0.157561 = 0.3969.
- Manhattan: d = Σ|x - y| = 0.8006.
- Cosine: x·y = 0.99805, ‖x‖ = 1.09546, ‖y‖ = 0.97654, nên cos = 0.99805 / (1.09546 × 0.97654) = 0.9330.
- Sau khi chuẩn hóa hai vector về vector đơn vị, khoảng cách Euclidean bằng √(2 - 2·cos) = √(2 - 2 × 0.9330) = 0.3662, khớp với kết quả tính trực tiếp (0.3662). Vì khoảng cách Euclidean trên vector đơn vị chỉ phụ thuộc vào cosine, hai độ đo cho cùng thứ hạng láng giềng. Thí nghiệm P2 kiểm chứng điều này trên toàn bộ dữ liệu.

Ví dụ tính tay 3 (số tham số của một lớp CNN) nằm ở mục 5.8, thí nghiệm N1.

### 5.3 Lập trình

- **Ngôn ngữ và thư viện:** Python 3.13, OpenCV 5.0 [33], scikit-image 0.26 [29], scikit-learn 1.9 [16], imbalanced-learn 0.14 [34], TensorFlow 2.21 và Keras 3.15 bản CPU [27], [28], NumPy [40], Matplotlib [35] để vẽ hình, Gradio [36] cho chương trình demo. Phiên bản đầy đủ ghi trong `results/environment.txt`.
- **Máy chạy:** CPU 4 nhân, 16 GB RAM, không có GPU. Đặc trưng thủ công và đầu ra của các thân mạng đóng băng chỉ tính một lần rồi lưu lại để dùng cho các thí nghiệm sau.
- **Mã nguồn:** https://github.com/Rod-HD/banana-classification. File README mô tả cách cài đặt, cách chạy lại và cấu trúc thư mục.

| Thư mục | Nội dung |
|---|---|
| `src/features/` | rút đặc trưng màu, cạnh, HOG |
| `src/cnn/` | định nghĩa mô hình CNN, huấn luyện, dự đoán |
| `src/exp_*.py` | các thí nghiệm, mỗi file ứng với một nhóm thí nghiệm ở mục 5.4 đến 5.15 |
| `src/final_eval.py` | đánh giá cuối trên tập test |
| `app/` | chương trình demo |
| `scripts/run_all.sh` | chạy lại toàn bộ theo thứ tự |
| `results/` | bảng, hình và số liệu thô do code sinh ra |
| `checkpoints/`, `models/` | trọng số của 54 lần huấn luyện CNN và mô hình dùng cho demo |

- Mỗi bước là một module chạy được từ dòng lệnh (`python -m src.<module> --help`). Trọng số đã huấn luyện có sẵn trong mã nguồn, nên chạy lại `scripts/run_all.sh` không phải huấn luyện lại CNN và cho ra đúng các con số trong báo cáo (trừ số đo thời gian, vốn phụ thuộc máy).
- Kết quả từng thí nghiệm nằm ở `results/<mã thí nghiệm>/` (bảng `table*.md`, số liệu thô `metrics.json`), hình ở `results/figures/`, bảng tổng hợp ở `results/summary.csv` (968 dòng, gồm cả phần mở rộng).

### 5.4 Thí nghiệm dữ liệu: D1 và D2

Hai thí nghiệm trả lời hai câu hỏi "dùng dữ liệu nào": vì sao không dùng bản Augmented có sẵn (D1), và vì sao dùng Version 2 mà không dùng Version 1 (D2).

**D1: Rò rỉ do tăng cường ảnh trước khi chia tập.**

**Tính chất.** Tăng cường ảnh trước khi chia tập làm bản sao của cùng một ảnh rơi vào cả train lẫn test.
**Dự đoán.** Kết quả trên test bị thổi phồng; đây là lý do không dùng bản "Augmented" có sẵn của bộ dữ liệu.
**Thí nghiệm.** Trong tập train+val, tạo 2 bản tăng cường cho mỗi ảnh (lật ngang, xoay từ ±10° đến ±30°). So ba cách: (a) tăng cường rồi chia ngẫu nhiên 80/20; (b) chia trước, chỉ tăng cường phần huấn luyện; (c) chia theo ảnh gốc rồi tăng cường cả hai phía. (c) có tập chấm cùng thành phần với (a), nên (a) - (c) là phần thổi phồng thuần do rò rỉ. Lặp 5 lần.

| Mô hình | (a) tăng cường rồi chia | (b) chia rồi tăng cường train | (c) chia theo ảnh gốc, tăng cường 2 phía | Thổi phồng (a)−(b) | Thổi phồng (a)−(c) | Macro-F1 (a) | Macro-F1 (b) |
|---|---|---|---|---|---|---|---|
| hsv_hist + knn (k=1) | 0.999 ± 0.001 | 0.978 ± 0.010 | 0.978 ± 0.008 | +0.022 ± 0.010 | +0.021 ± 0.009 | 0.999 ± 0.001 | 0.974 ± 0.011 |
| hsv_hist + logreg | 0.999 ± 0.001 | 0.991 ± 0.002 | 0.990 ± 0.002 | +0.008 ± 0.002 | +0.009 ± 0.002 | 0.999 ± 0.001 | 0.989 ± 0.003 |
| hog + knn (k=1) | 0.974 ± 0.003 | 0.974 ± 0.003 | 0.970 ± 0.002 | +0.000 ± 0.003 | +0.005 ± 0.004 | 0.972 ± 0.003 | 0.974 ± 0.004 |
| hog + logreg | 0.973 ± 0.006 | 0.981 ± 0.003 | 0.973 ± 0.003 | -0.008 ± 0.004 | +0.000 ± 0.004 | 0.969 ± 0.006 | 0.978 ± 0.004 |
| edge + knn (k=1) | 0.896 ± 0.012 | 0.889 ± 0.014 | 0.862 ± 0.012 | +0.007 ± 0.020 | +0.034 ± 0.020 | 0.895 ± 0.013 | 0.885 ± 0.016 |

![D1: Accuracy theo ba cách chia](../results/figures/D1_leakage.png)

**Kết luận.** Khớp dự đoán với đặc trưng màu: histogram HSV gần như không đổi khi lật hay xoay, nên bản sao trong train là "đáp án có sẵn". Accuracy bị đẩy lên 0.999, thổi phồng +0.021 (KNN k = 1) và +0.009 (LogReg). **Trái dự đoán với HOG:** mức thổi phồng ≈ 0 (+0.005 ± 0.004 và +0.000 ± 0.004), vì HOG mã hóa hướng cạnh theo vị trí nên bản lật hay xoay có vector khác hẳn ảnh gốc. Rò rỉ chỉ gây hại khi đặc trưng bất biến với phép tăng cường.

**D2: Version 1 hay Version 2 của bộ dữ liệu.**

**Câu hỏi.** Bộ BananaImageBD có hai phiên bản trên Mendeley Data. Version 1 có nhiều ảnh gốc hơn (2512 so với 2471). Dùng thêm ảnh của Version 1 có cho kết quả tốt hơn không?
**Dự đoán.** Nếu các ảnh chỉ có ở Version 1 mang thêm thông tin thì thêm chúng vào phần huấn luyện phải cải thiện kết quả. Nếu không cải thiện thì dùng Version 2 không mất gì.
**Thí nghiệm** (`src/exp_d2.py`). Tải ảnh gốc của Version 1 (kiểm tra mã băm SHA-256 do Mendeley công bố), so md5 từng file với Version 2 để tìm ảnh chỉ có ở một phiên bản, rồi tính khoảng cách pHash từ các ảnh đó tới ảnh gần nhất của Version 2. Sau đó thêm các ảnh chỉ có ở Version 1 vào phần huấn luyện của 4 cấu hình truyền thống đã chốt. Phần đánh giá giữ nguyên ở cả hai phía: cùng fold giữ lại của 5-fold CV và cùng tập test của Version 2, nên hai cột so được trực tiếp với nhau.

| Lớp | Version 1 | Version 2 | Chỉ có ở Version 1 | Trong đó gần trùng với ảnh Version 2 (Hamming ≤ 2) |
|---|---|---|---|---|
| Bangla Kola | 444 | 444 | 0 | 0 |
| Champa Kola | 1035 | 994 | 41 | 0 |
| Sabri Kola | 509 | 509 | 0 | 0 |
| Sagor Kola | 524 | 524 | 0 | 0 |
| Tổng | 2512 | 2471 | 41 | 0 |

| Cấu hình | CV, Version 2 | CV, thêm 41 ảnh của Version 1 vào phần huấn luyện | Chênh CV | Test, Version 2 | Test, thêm ảnh Version 1 |
|---|---|---|---|---|---|
| Hist HSV (8,8,8) + LogReg C=0.1 | 0.9913 ± 0.0051 | 0.9918 ± 0.0067 | +0.0005 | 0.9941 (2 ảnh sai) | 0.9941 (2 ảnh sai) |
| Cạnh Roberts + KNN k=1, Manhattan, ưu tiên điểm gần | 0.9550 ± 0.0147 | 0.9547 ± 0.0157 | -0.0003 | 0.9641 (12 ảnh sai) | 0.9641 (12 ảnh sai) |
| HOG 64×128 + LogReg C=0.1 | 0.9861 ± 0.0069 | 0.9842 ± 0.0063 | -0.0019 | 0.9899 (3 ảnh sai) | 0.9899 (3 ảnh sai) |
| Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 0.9964 ± 0.0031 | 0.9964 ± 0.0036 | -0.0000 | 1.0000 (0 ảnh sai) | 0.9976 (1 ảnh sai) |

**Kết luận.** Thêm ảnh của Version 1 không cải thiện kết quả, nên dùng Version 2 không mất gì.

- Hai phiên bản chỉ khác nhau ở 41 ảnh Champa Kola có trong Version 1 mà không có trong Version 2. Mọi ảnh của Version 2 đều có trong Version 1.
- 41 ảnh này không phải bản gần trùng của ảnh nào trong Version 2: khoảng cách Hamming tới ảnh gần nhất từ 6 đến 16, trong khi ngưỡng gần trùng là 2 (`results/D2/metrics.json`). Tức chúng là ảnh khác thật sự, không phải ảnh thừa.
- Chênh lệch CV khi thêm 41 ảnh nằm trong khoảng -0.0019 đến +0.0005, ở cả 4 cấu hình đều nhỏ hơn độ lệch chuẩn giữa các fold (0.0031 đến 0.0147). Trên test, ba cấu hình giữ nguyên số ảnh sai, cấu hình ghép từ 0 thành 1 ảnh sai. Một ảnh trên 371 nằm trong sai số, nên nhóm không kết luận Version 1 làm kết quả kém đi, chỉ kết luận nó không có lợi.
- **Vì sao không cải thiện:** 41 ảnh thêm vào đều thuộc Champa Kola, vốn đã là lớp đông nhất (994 ảnh, 40% dữ liệu) và không phải lớp bị nhận kém (lỗi tập trung ở Sagor Kola và Bangla Kola, mục 5.11). Thêm 4% ảnh cho lớp đã đủ dữ liệu không bổ sung thông tin còn thiếu, mà chỉ làm tỉ lệ mất cân bằng tăng từ 2.24 lên 2.33 lần.

Nhóm giữ Version 2: đây là bản tác giả cập nhật sau, và phép đo cho thấy dùng thêm ảnh của Version 1 không có lợi.

### 5.5 Thí nghiệm đặc trưng màu: M1-M6

Mọi số liệu dưới đây là macro-F1, 5-fold CV trên train+val; phép biến đổi chỉ áp lên fold giữ lại.

**M1: Histogram bỏ thông tin vị trí.** *Dự đoán:* xáo trộn ảnh chấm thành lưới 4×4 thì histogram giữ nguyên, HOG giảm.

| Đặc trưng | Bộ phân lớp | Macro-F1 ảnh gốc | Macro-F1 ảnh xáo trộn 4×4 | Độ sụt |
|---|---|---|---|---|
| Hist RGB (3×32) | KNN (k=5) | 0.964 ± 0.012 | 0.964 ± 0.012 | +0.000 ± 0.000 |
| Hist RGB (3×32) | LogReg | 0.976 ± 0.013 | 0.976 ± 0.013 | +0.000 ± 0.000 |
| Hist HSV (8,8,8) | KNN (k=5) | 0.965 ± 0.014 | 0.965 ± 0.014 | +0.000 ± 0.000 |
| Hist HSV (8,8,8) | LogReg | 0.991 ± 0.005 | 0.991 ± 0.005 | +0.000 ± 0.000 |
| Moment màu | KNN (k=5) | 0.972 ± 0.008 | 0.972 ± 0.008 | +0.000 ± 0.000 |
| Moment màu | LogReg | 0.908 ± 0.009 | 0.908 ± 0.009 | +0.000 ± 0.000 |
| CCV (64 màu) | KNN (k=5) | 0.946 ± 0.011 | 0.864 ± 0.018 | +0.082 ± 0.015 |
| CCV (64 màu) | LogReg | 0.975 ± 0.006 | 0.922 ± 0.011 | +0.053 ± 0.009 |
| Cạnh Sobel | KNN (k=5) | 0.890 ± 0.019 | 0.231 ± 0.021 | +0.658 ± 0.028 |
| Cạnh Sobel | LogReg | 0.894 ± 0.008 | 0.201 ± 0.040 | +0.692 ± 0.042 |
| HOG 64×128 | KNN (k=5) | 0.946 ± 0.007 | 0.260 ± 0.017 | +0.687 ± 0.011 |
| HOG 64×128 | LogReg | 0.985 ± 0.004 | 0.287 ± 0.020 | +0.699 ± 0.024 |

![M1: Xáo trộn lưới 4×4](../results/figures/M1_shuffle.png)

*Kết luận:* khớp. Histogram và moment màu không đổi đúng đến chữ số cuối (độ sụt 0.000); HOG và vector cạnh rơi về mức đoán mò (0.20 đến 0.29); CCV sụt 0.05 đến 0.08 vì có thông tin liên kết không gian.

**M2: HSV tách độ sáng khỏi sắc màu.** *Dự đoán:* khi nhân kênh V với 0.6 hoặc 1.4, histogram RGB sụt nhiều nhất, HSV ít hơn, H-S bền nhất.

| Đặc trưng | Bộ phân lớp | Ảnh gốc | V×0.6 | Sụt (V×0.6) | V×1.4 | Sụt (V×1.4) |
|---|---|---|---|---|---|---|
| Hist RGB (3×32) | KNN (k=5) | 0.964 ± 0.012 | 0.092 ± 0.002 | +0.873 ± 0.013 | 0.205 ± 0.019 | +0.760 ± 0.024 |
| Hist RGB (3×32) | LogReg | 0.976 ± 0.013 | 0.212 ± 0.054 | +0.763 ± 0.064 | 0.279 ± 0.038 | +0.696 ± 0.036 |
| Hist HSV (8,8,8) | KNN (k=5) | 0.965 ± 0.014 | 0.302 ± 0.042 | +0.663 ± 0.043 | 0.589 ± 0.020 | +0.376 ± 0.025 |
| Hist HSV (8,8,8) | LogReg | 0.991 ± 0.005 | 0.318 ± 0.035 | +0.673 ± 0.035 | 0.662 ± 0.004 | +0.329 ± 0.009 |
| Hist H-S (8,8) | KNN (k=5) | 0.976 ± 0.006 | 0.975 ± 0.009 | +0.000 ± 0.008 | 0.975 ± 0.006 | +0.001 ± 0.002 |
| Hist H-S (8,8) | LogReg | 0.985 ± 0.008 | 0.959 ± 0.014 | +0.027 ± 0.011 | 0.974 ± 0.007 | +0.011 ± 0.004 |

*Kết luận:* khớp một phần. Chỉ histogram H-S (bỏ hẳn kênh V) là bền (sụt ≤ 0.027). Histogram HSV đủ 3 kênh vẫn sụt 0.33 đến 0.67 vì kênh V vẫn nằm trong đặc trưng: tách V ra thành một trục riêng thôi chưa đủ, phải bỏ nó khỏi vector.

**M3: Số bin.** *Dự đoán:* ít bin thì mất khả năng phân biệt, nhiều bin thì vector thưa và nhạy nhiễu.

| Đặc trưng | Số bin mỗi kênh | Số chiều | KNN (k=5) | LogReg | Tỉ lệ phần tử bằng 0 |
|---|---|---|---|---|---|
| Hist RGB từng kênh | 4 | 12 | 0.936 ± 0.015 | 0.914 ± 0.015 | 0.00 |
| Hist RGB từng kênh | 8 | 24 | 0.966 ± 0.010 | 0.968 ± 0.007 | 0.03 |
| Hist RGB từng kênh | 16 | 48 | 0.969 ± 0.011 | 0.979 ± 0.012 | 0.06 |
| Hist RGB từng kênh | 32 | 96 | 0.964 ± 0.012 | 0.976 ± 0.013 | 0.08 |
| Hist RGB từng kênh | 64 | 192 | 0.963 ± 0.015 | 0.977 ± 0.012 | 0.09 |
| Hist RGB từng kênh | 256 | 768 | 0.962 ± 0.015 | 0.975 ± 0.011 | 0.12 |
| Hist HSV 3 chiều | 2 | 8 | 0.932 ± 0.011 | 0.885 ± 0.012 | 0.20 |
| Hist HSV 3 chiều | 4 | 64 | 0.963 ± 0.009 | 0.965 ± 0.012 | 0.55 |
| Hist HSV 3 chiều | 8 | 512 | 0.965 ± 0.014 | 0.991 ± 0.005 | 0.72 |
| Hist HSV 3 chiều | 16 | 4096 | 0.917 ± 0.015 | 0.992 ± 0.004 | 0.87 |

![M3: Quét số bin](../results/figures/M3_bins.png)

*Kết luận:* vế "ít bin" khớp (4 bin mỗi kênh: 0.914 đến 0.936). Vế "nhiều bin" chỉ thấy ở KNN trên histogram 3 chiều: 16³ = 4096 chiều, 87% phần tử bằng 0, KNN giảm còn 0.917, trong khi LogReg vẫn 0.992. Histogram RGB từng kênh từ 8 đến 256 bin cho kết quả ngang nhau (chênh nhỏ hơn độ lệch chuẩn).

**M4: Moment màu gọn nhưng thô.** *Dự đoán:* 9 chiều nhanh nhưng kém histogram.

| Đặc trưng | Số chiều | Rút đặc trưng (ms/ảnh) | KNN (k=5) | Huấn luyện KNN (k=5) (s) | Dự đoán KNN (k=5) (ms/ảnh) | LogReg | Huấn luyện LogReg (s) | Dự đoán LogReg (ms/ảnh) | Linear SVM |
|---|---|---|---|---|---|---|---|---|---|
| Hist RGB (3×32) | 96 | 0.15 | 0.964 ± 0.012 | 0.003 | 0.010 | 0.976 ± 0.013 | 0.038 | 0.002 | 0.960 ± 0.012 |
| Hist HSV (8,8,8) | 512 | 0.23 | 0.965 ± 0.014 | 0.008 | 0.024 | 0.991 ± 0.005 | 0.774 | 0.007 | 0.989 ± 0.008 |
| Hist H-S (8,8) | 64 | 0.20 | 0.976 ± 0.006 | 0.002 | 0.009 | 0.985 ± 0.008 | 0.017 | 0.001 | 0.958 ± 0.007 |
| Moment màu | 9 | 4.04 | 0.972 ± 0.008 | 0.002 | 0.007 | 0.908 ± 0.009 | 0.017 | 0.001 | 0.838 ± 0.011 |
| Màu chủ đạo (k=3) | 12 | 1.58 | 0.945 ± 0.005 | 0.002 | 0.007 | 0.899 ± 0.009 | 0.018 | 0.001 | 0.826 ± 0.013 |
| CCV (64 màu) | 128 | 1.90 | 0.946 ± 0.011 | 0.003 | 0.012 | 0.975 ± 0.006 | 0.016 | 0.001 | 0.965 ± 0.014 |
| Hist 64 màu | 64 | 0.50 | 0.966 ± 0.010 | 0.002 | 0.008 | 0.968 ± 0.008 | 0.014 | 0.001 | 0.945 ± 0.020 |

![M4: Các đặc trưng màu](../results/figures/M4_color_features.png)

*Kết luận:* khớp với bộ phân lớp tuyến tính (LogReg 0.908, Linear SVM 0.838). **Trái dự đoán với KNN** (0.972, ngang histogram) và về thời gian: rút moment màu (khoảng 4 ms/ảnh) chậm hơn rút histogram (0.2 ms/ảnh) vì phải tính lũy thừa trên từng điểm ảnh. Giải thích ở P6: 9 con số đủ tách 4 lớp nếu biên quyết định được phép cong.

**M5: CCV bổ sung thông tin liên kết không gian.** *Dự đoán:* CCV tốt hơn histogram cùng mức lượng tử hóa và nhạy với bố cục.

| Đặc trưng | Số chiều | Bộ phân lớp | Ảnh gốc | Xáo trộn 4×4 | Độ sụt |
|---|---|---|---|---|---|
| Hist 64 màu | 64 | KNN (k=5) | 0.966 ± 0.010 | 0.962 ± 0.008 | +0.003 ± 0.004 |
| Hist 64 màu | 64 | LogReg | 0.968 ± 0.008 | 0.966 ± 0.009 | +0.002 ± 0.004 |
| CCV (64 màu) | 128 | KNN (k=5) | 0.946 ± 0.011 | 0.864 ± 0.018 | +0.082 ± 0.015 |
| CCV (64 màu) | 128 | LogReg | 0.975 ± 0.006 | 0.922 ± 0.011 | +0.053 ± 0.009 |

*Kết luận:* vế "nhạy với bố cục" khớp (xáo trộn làm CCV sụt 0.05 đến 0.08, histogram ≤ 0.003). Vế "tốt hơn histogram" không được xác nhận: với LogReg 0.975 so với 0.968 (chênh nhỏ hơn độ lệch chuẩn), với KNN còn kém hơn. Trên ảnh một quả chuối nền trơn, hầu hết điểm ảnh cùng màu nằm trong vùng liên thông lớn, nên phần "không liên kết" gần như rỗng và mang ít thông tin.

**M6: Giống chuối khác nhau ở màu hay ở hình dạng?** *Dự đoán:* chuyển ảnh sang xám thì đặc trưng màu mất tác dụng, đặc trưng cạnh và HOG gần như không đổi.

| Đặc trưng | Bộ phân lớp | Học màu, chấm màu | Học màu, chấm xám | Học xám, chấm xám | Sụt khi bỏ màu (học lại) |
|---|---|---|---|---|---|
| Hist RGB (3×32) | KNN (k=5) | 0.964 ± 0.012 | 0.631 ± 0.026 | 0.927 ± 0.015 | +0.038 |
| Hist RGB (3×32) | LogReg | 0.976 ± 0.013 | 0.456 ± 0.030 | 0.865 ± 0.012 | +0.111 |
| Hist HSV (8,8,8) | KNN (k=5) | 0.965 ± 0.014 | 0.121 ± 0.021 | 0.912 ± 0.020 | +0.052 |
| Hist HSV (8,8,8) | LogReg | 0.991 ± 0.005 | 0.154 ± 0.022 | 0.804 ± 0.010 | +0.187 |
| Moment màu | KNN (k=5) | 0.972 ± 0.008 | 0.120 ± 0.041 | 0.748 ± 0.038 | +0.223 |
| Moment màu | LogReg | 0.908 ± 0.009 | 0.320 ± 0.063 | 0.676 ± 0.018 | +0.232 |
| CCV (64 màu) | KNN (k=5) | 0.946 ± 0.011 | 0.403 ± 0.014 | 0.782 ± 0.028 | +0.164 |
| CCV (64 màu) | LogReg | 0.975 ± 0.006 | 0.292 ± 0.035 | 0.762 ± 0.020 | +0.213 |
| Cạnh Sobel | KNN (k=5) | 0.890 ± 0.019 | 0.890 ± 0.019 | 0.890 ± 0.019 | +0.000 |
| Cạnh Sobel | LogReg | 0.894 ± 0.008 | 0.894 ± 0.008 | 0.894 ± 0.008 | +0.000 |
| HOG 64×128 | KNN (k=5) | 0.946 ± 0.007 | 0.946 ± 0.012 | 0.945 ± 0.012 | +0.001 |
| HOG 64×128 | LogReg | 0.985 ± 0.004 | 0.987 ± 0.006 | 0.986 ± 0.005 | -0.001 |
| HOG 64×128 (màu, kênh gradient lớn nhất) | KNN (k=5) | 0.944 ± 0.013 | 0.943 ± 0.012 | 0.945 ± 0.012 | -0.001 |
| HOG 64×128 (màu, kênh gradient lớn nhất) | LogReg | 0.982 ± 0.005 | 0.984 ± 0.005 | 0.986 ± 0.005 | -0.005 |

![M6: Ảnh xám](../results/figures/M6_grayscale.png)

*Kết luận:* khớp. Khi học lại trên ảnh xám, đặc trưng màu sụt 0.04 đến 0.23; cạnh và HOG đổi ≤ 0.005, và HOG trên ảnh xám vẫn đạt 0.986. Bốn giống phân biệt được bằng cả màu (hist HSV 0.991) lẫn hình dạng (HOG 0.986). Mục 5.10 (S2) cho thấy một phần của cả hai con số này đến từ nền ảnh.

### 5.6 Thí nghiệm đặc trưng cạnh và HOG: C1-C5

**C1: Toán tử cạnh và nhiễu.** *Tính chất:* Roberts dùng mặt nạ 2×2 nên nhạy nhiễu; Prewitt và Sobel có làm trơn; Laplacian là đạo hàm bậc hai nên nhạy nhiễu nhất. *Dự đoán:* thêm nhiễu Gauss thì độ sụt xếp theo thứ tự Prewitt ≈ Sobel < Roberts < Laplacian. Nhóm thêm mức σ = 2 vì từ σ = 10 mọi toán tử đều rơi về mức đoán mò.

| Toán tử | Bộ phân lớp | Ảnh gốc | Sụt σ=2 | Sụt σ=5 | Sụt σ=10 | Sụt σ=20 |
|---|---|---|---|---|---|---|
| Roberts (2×2) | KNN (k=5) | 0.901 ± 0.019 | +0.461 ± 0.017 | +0.789 ± 0.019 | +0.813 ± 0.019 | +0.813 ± 0.019 |
| Roberts (2×2) | LogReg | 0.932 ± 0.011 | +0.669 ± 0.015 | +0.839 ± 0.007 | +0.844 ± 0.010 | +0.844 ± 0.010 |
| Prewitt (3×3) | KNN (k=5) | 0.890 ± 0.019 | +0.026 ± 0.020 | +0.523 ± 0.025 | +0.799 ± 0.014 | +0.803 ± 0.019 |
| Prewitt (3×3) | LogReg | 0.892 ± 0.007 | +0.198 ± 0.019 | +0.768 ± 0.013 | +0.805 ± 0.007 | +0.805 ± 0.007 |
| Sobel (3×3) | KNN (k=5) | 0.890 ± 0.019 | +0.023 ± 0.022 | +0.535 ± 0.021 | +0.800 ± 0.017 | +0.802 ± 0.019 |
| Sobel (3×3) | LogReg | 0.894 ± 0.008 | +0.226 ± 0.020 | +0.776 ± 0.013 | +0.806 ± 0.007 | +0.806 ± 0.007 |
| Laplacian (bậc hai) | KNN (k=5) | 0.886 ± 0.014 | +0.601 ± 0.008 | +0.797 ± 0.014 | +0.798 ± 0.014 | +0.798 ± 0.014 |
| Laplacian (bậc hai) | LogReg | 0.914 ± 0.015 | +0.826 ± 0.015 | +0.827 ± 0.015 | +0.827 ± 0.015 | +0.827 ± 0.015 |

| Toán tử | σ=2 | σ=5 | σ=10 | σ=20 |
|---|---|---|---|---|
| Roberts (2×2) | 0.35 | 1.00 | 2.14 | 4.47 |
| Prewitt (3×3) | 0.14 | 0.43 | 0.98 | 2.11 |
| Sobel (3×3) | 0.15 | 0.46 | 1.03 | 2.22 |
| Laplacian (bậc hai) | 0.78 | 2.16 | 4.55 | 9.37 |

![C1: Toán tử cạnh và nhiễu](../results/figures/C1_edge_noise.png)

*Kết luận:* khớp. Ở σ = 5, vector đặc trưng thay đổi 43 đến 46% với Prewitt/Sobel, 100% với Roberts và 216% với Laplacian. Ngoài dự đoán: vector "tổng theo hàng/cột" kém bền với mọi toán tử, sập hoàn toàn từ σ = 10, vì nhiễu cộng thêm gradient ở mọi điểm ảnh nền và tổng theo hàng/cột cộng dồn hết phần đó.

**C2: HOG chuẩn hóa block bền với độ sáng.** *Dự đoán:* lặp lại M2 với HOG; bản có chuẩn hóa bền hơn bản không chuẩn hóa.

| Đặc trưng | Số chiều | Bộ phân lớp | Ảnh gốc | Sụt (V×0.6) | Sụt (V×1.4) |
|---|---|---|---|---|---|
| HOG, chuẩn hóa block L2 | 3780 | KNN (k=5) | 0.946 ± 0.007 | +0.009 ± 0.007 | +0.163 ± 0.008 |
| HOG, chuẩn hóa block L2 | 3780 | LogReg | 0.985 ± 0.004 | +0.004 ± 0.004 | +0.215 ± 0.033 |
| HOG, không chuẩn hóa block | 1152 | KNN (k=5) | 0.845 ± 0.015 | +0.394 ± 0.023 | -0.032 ± 0.011 |
| HOG, không chuẩn hóa block | 1152 | LogReg | 0.960 ± 0.005 | +0.080 ± 0.009 | +0.057 ± 0.006 |
| Hist RGB (3×32) | 96 | KNN (k=5) | 0.964 ± 0.012 | +0.873 ± 0.013 | +0.760 ± 0.024 |
| Hist RGB (3×32) | 96 | LogReg | 0.976 ± 0.013 | +0.763 ± 0.064 | +0.696 ± 0.036 |
| Hist HSV (8,8,8) | 512 | KNN (k=5) | 0.965 ± 0.014 | +0.663 ± 0.043 | +0.376 ± 0.025 |
| Hist HSV (8,8,8) | 512 | LogReg | 0.991 ± 0.005 | +0.673 ± 0.035 | +0.329 ± 0.009 |
| Hist H-S (8,8) | 64 | KNN (k=5) | 0.976 ± 0.006 | +0.000 ± 0.008 | +0.001 ± 0.002 |
| Hist H-S (8,8) | 64 | LogReg | 0.985 ± 0.008 | +0.027 ± 0.011 | +0.011 ± 0.004 |

| Ảnh | Tỉ lệ cell gần như không có gradient | Tỉ lệ điểm ảnh bão hòa (kênh lớn nhất = 255) |
|---|---|---|
| Ảnh gốc | 0.002 | 0.005 |
| V×0.6 | 0.003 | 0.000 |
| V×1.4 | 0.141 | 0.687 |

*Kết luận:* khớp khi làm tối (V×0.6: sụt 0.004 đến 0.009 so với 0.08 đến 0.39). **Trái dự đoán khi làm sáng** (V×1.4: bản chuẩn hóa sụt 0.16 đến 0.22, bản không chuẩn hóa chỉ -0.03 đến +0.06). Nguyên nhân: V×1.4 làm 68.7% điểm ảnh bão hòa ở 255 và 14.1% số cell mất hẳn gradient. Đây không còn là phép đổi độ sáng tuyến tính mà chuẩn hóa khử được. Chuẩn hóa L2 còn khuếch đại các block nền có gradient yếu lên độ dài đơn vị, nên khi nền bão hòa thì vector đã chuẩn hóa đổi nhiều hơn.

**C3: Tham số HOG.** *Dự đoán:* kích thước ảnh, cell và số bin quyết định mức chi tiết.

| Kích thước ảnh (rộng×cao) | Cell | Số bin | Số chiều | Rút đặc trưng (ms/ảnh) | KNN (k=5) | LogReg | Linear SVM |
|---|---|---|---|---|---|---|---|
| 64×128 | 8×8 | 6 | 2520 | 0.76 | 0.954 ± 0.007 | 0.982 ± 0.007 | 0.977 ± 0.003 |
| 64×128 | 8×8 | 9 | 3780 | 0.94 | 0.946 ± 0.007 | 0.985 ± 0.004 | 0.982 ± 0.004 |
| 64×128 | 8×8 | 12 | 5040 | 1.31 | 0.939 ± 0.011 | 0.985 ± 0.006 | 0.979 ± 0.006 |
| 64×128 | 16×16 | 6 | 504 | 0.96 | 0.920 ± 0.010 | 0.959 ± 0.006 | 0.959 ± 0.008 |
| 64×128 | 16×16 | 9 | 756 | 0.83 | 0.911 ± 0.010 | 0.959 ± 0.005 | 0.958 ± 0.009 |
| 64×128 | 16×16 | 12 | 1008 | 1.00 | 0.910 ± 0.008 | 0.960 ± 0.006 | 0.959 ± 0.009 |
| 128×128 | 8×8 | 6 | 5400 | 1.86 | 0.952 ± 0.013 | 0.986 ± 0.005 | 0.978 ± 0.006 |
| 128×128 | 8×8 | 9 | 8100 | 1.88 | 0.942 ± 0.017 | 0.986 ± 0.004 | 0.982 ± 0.007 |
| 128×128 | 8×8 | 12 | 10800 | 2.32 | 0.941 ± 0.013 | 0.985 ± 0.005 | 0.978 ± 0.010 |
| 128×128 | 16×16 | 6 | 1176 | 1.35 | 0.961 ± 0.007 | 0.983 ± 0.007 | 0.981 ± 0.005 |
| 128×128 | 16×16 | 9 | 1764 | 1.96 | 0.951 ± 0.014 | 0.982 ± 0.007 | 0.981 ± 0.011 |
| 128×128 | 16×16 | 12 | 2352 | 1.89 | 0.954 ± 0.011 | 0.984 ± 0.006 | 0.981 ± 0.010 |

*Kết luận:* khớp một phần. Chỉ tỉ lệ kích thước cell so với kích thước ảnh tạo khác biệt đo được: cell 16×16 trên ảnh 64×128 còn 0.959. Với LogReg, 9/12 cấu hình nằm trong khoảng 0.982 đến 0.986 và số bin (6, 9, 12) không tạo khác biệt vượt độ lệch chuẩn. Đồ án giữ cấu hình của bài giảng (64×128, cell 8, 9 bin, 3780 chiều).

**C4: Đặc trưng toàn cục và cục bộ khi bị che.** *Dự đoán:* che một hình vuông 25% diện tích thì histogram (toàn cục) sụt nhiều hơn HOG (ghép từ đặc trưng cục bộ).

| Đặc trưng | Loại | Bộ phân lớp | Ảnh gốc | Che 25% | Độ sụt |
|---|---|---|---|---|---|
| Hist RGB (3×32) | toàn cục | KNN (k=5) | 0.964 ± 0.012 | 0.085 ± 0.000 | +0.879 ± 0.012 |
| Hist RGB (3×32) | toàn cục | LogReg | 0.976 ± 0.013 | 0.085 ± 0.000 | +0.890 ± 0.014 |
| Hist HSV (8,8,8) | toàn cục | KNN (k=5) | 0.965 ± 0.014 | 0.077 ± 0.003 | +0.887 ± 0.013 |
| Hist HSV (8,8,8) | toàn cục | LogReg | 0.991 ± 0.005 | 0.222 ± 0.113 | +0.769 ± 0.117 |
| Hist H-S (8,8) | toàn cục | KNN (k=5) | 0.976 ± 0.006 | 0.843 ± 0.030 | +0.133 ± 0.029 |
| Hist H-S (8,8) | toàn cục | LogReg | 0.985 ± 0.008 | 0.762 ± 0.028 | +0.224 ± 0.021 |
| Moment màu | toàn cục | KNN (k=5) | 0.972 ± 0.008 | 0.312 ± 0.042 | +0.659 ± 0.043 |
| Moment màu | toàn cục | LogReg | 0.908 ± 0.009 | 0.227 ± 0.006 | +0.681 ± 0.010 |
| HOG 64×128 | cục bộ ghép lại | KNN (k=5) | 0.946 ± 0.007 | 0.784 ± 0.030 | +0.162 ± 0.028 |
| HOG 64×128 | cục bộ ghép lại | LogReg | 0.985 ± 0.004 | 0.794 ± 0.027 | +0.192 ± 0.026 |
| Cạnh Sobel | cục bộ ghép lại | KNN (k=5) | 0.890 ± 0.019 | 0.322 ± 0.006 | +0.568 ± 0.023 |
| Cạnh Sobel | cục bộ ghép lại | LogReg | 0.894 ± 0.008 | 0.272 ± 0.014 | +0.621 ± 0.017 |

| Đặc trưng | KNN (k=5), chuẩn hóa | Ảnh gốc | Che 25% | Độ sụt |
|---|---|---|---|---|
| Hist RGB (3×32) | z-score | 0.964 ± 0.012 | 0.085 ± 0.000 | +0.879 ± 0.012 |
| Hist RGB (3×32) | không chuẩn hóa | 0.952 ± 0.013 | 0.859 ± 0.024 | +0.093 ± 0.027 |
| Hist RGB (3×32) | Hellinger | 0.974 ± 0.011 | 0.870 ± 0.028 | +0.104 ± 0.026 |
| Hist HSV (8,8,8) | z-score | 0.965 ± 0.014 | 0.077 ± 0.003 | +0.887 ± 0.013 |
| Hist HSV (8,8,8) | không chuẩn hóa | 0.953 ± 0.006 | 0.920 ± 0.021 | +0.032 ± 0.019 |
| Hist HSV (8,8,8) | Hellinger | 0.976 ± 0.015 | 0.964 ± 0.013 | +0.012 ± 0.002 |
| Hist H-S (8,8) | z-score | 0.976 ± 0.006 | 0.843 ± 0.030 | +0.133 ± 0.029 |
| Hist H-S (8,8) | không chuẩn hóa | 0.947 ± 0.011 | 0.556 ± 0.103 | +0.391 ± 0.107 |
| Hist H-S (8,8) | Hellinger | 0.979 ± 0.005 | 0.605 ± 0.136 | +0.374 ± 0.138 |

![C4: Che 25%](../results/figures/C4_occlusion.png)

*Kết luận:* với cấu hình mặc định (z-score) thì khớp: Hist RGB/HSV rơi về 0.08 đến 0.22, HOG còn 0.78 đến 0.79. Nhưng phép đo phụ cho thấy **nguyên nhân chính là bước chuẩn hóa z-score**, không phải tính "toàn cục". Hình vuông đen dồn 25% khối lượng histogram vào một bin hầu như luôn bằng 0 trên ảnh huấn luyện; z-score chia cho độ lệch chuẩn rất nhỏ của bin đó nên một chiều chi phối khoảng cách. Dùng Hellinger thì Hist HSV chỉ sụt 0.012.

**C5: Màu và hình dạng bổ sung cho nhau.** *Dự đoán:* ghép màu + HOG (chuẩn hóa từng phần) tốt hơn từng đặc trưng riêng lẻ.

| Đặc trưng | Cách ghép | Số chiều | KNN (k=5) | LogReg | Linear SVM |
|---|---|---|---|---|---|
| Hist HSV (8,8,8) | - | 512 | 0.965 ± 0.014 | 0.991 ± 0.005 | 0.989 ± 0.008 |
| Hist H-S (8,8) | - | 64 | 0.976 ± 0.006 | 0.985 ± 0.008 | 0.958 ± 0.007 |
| HOG 64×128 | - | 3780 | 0.946 ± 0.007 | 0.985 ± 0.004 | 0.982 ± 0.004 |
| Hist HSV + HOG | ghép thẳng, z-score chung | 4292 | 0.943 ± 0.008 | 0.993 ± 0.003 | 0.991 ± 0.003 |
| Hist HSV + HOG | chuẩn hóa từng phần rồi ghép | 4292 | 0.956 ± 0.012 | 0.993 ± 0.004 | 0.961 ± 0.007 |
| Hist H-S + HOG | ghép thẳng, z-score chung | 3844 | 0.948 ± 0.009 | 0.989 ± 0.003 | 0.989 ± 0.003 |
| Hist H-S + HOG | chuẩn hóa từng phần rồi ghép | 3844 | 0.977 ± 0.005 | 0.992 ± 0.003 | 0.966 ± 0.014 |
| Hist HSV + moment + HOG | ghép thẳng, z-score chung | 4301 | 0.945 ± 0.008 | 0.993 ± 0.003 | 0.992 ± 0.003 |
| Hist HSV + moment + HOG | chuẩn hóa từng phần rồi ghép | 4301 | 0.985 ± 0.009 | 0.991 ± 0.004 | 0.959 ± 0.007 |

![C5: Ghép đặc trưng](../results/figures/C5_fusion.png)

*Kết luận:* khớp với KNN: chuẩn hóa từng phần nâng Hist H-S + HOG từ 0.948 (ghép thẳng) lên 0.977. Sau khi chọn siêu tham số (mục 5.7), cấu hình ghép đạt 0.996 ± 0.003, hơn HOG riêng 0.010 (lớn hơn độ lệch chuẩn) và hơn màu riêng 0.005 (bằng độ lệch chuẩn, chưa đủ cơ sở phân biệt). Bảng trên cũng có một dấu hiệu chưa giải thích được ở bước này: với Linear SVM, chuẩn hóa từng phần lại kém ghép thẳng (0.966 so với 0.989). Lưới L1 (mục 5.15.3) tìm ra nguyên nhân: C5 dùng một giá trị C cố định cho cả hai cách ghép, trong khi chuẩn hóa từng phần cần C lớn hơn. Khi mỗi cách ghép được chọn C tốt nhất của nó, chuẩn hóa từng phần tốt hơn ở cả ba bộ phân lớp.

### 5.7 Thí nghiệm bộ phân lớp: P1-P6 và cấu hình truyền thống đã chốt

**P1: Chọn k.** *Dự đoán:* k nhỏ nhạy nhiễu, k lớn kém nhạy với đặc điểm cục bộ; so quy tắc k = số lớp + 1 với k chọn bằng cross-validation.

| Đặc trưng | k = số lớp + 1 = 5 | k tốt nhất theo CV | Macro-F1 tại k tốt nhất | Chênh so với k=5 | k=1 | k=31 |
|---|---|---|---|---|---|---|
| Moment màu (9 chiều) | 0.972 ± 0.008 | 1 | 0.977 ± 0.003 | +0.006 | 0.977 ± 0.003 | 0.937 ± 0.012 |
| Hist HSV (512 chiều) | 0.965 ± 0.014 | 1 | 0.975 ± 0.005 | +0.011 | 0.975 ± 0.005 | 0.867 ± 0.026 |
| HOG 64×128 (3780 chiều) | 0.946 ± 0.007 | 1 | 0.967 ± 0.011 | +0.020 | 0.967 ± 0.011 | 0.871 ± 0.012 |

![P1: KNN theo k](../results/figures/P1_knn_k.png)

*Kết luận:* vế "k lớn" khớp (k = 31 thấp nhất). Vế "k nhỏ nhạy nhiễu" **không xuất hiện**: k = 1 tốt nhất với cả ba đặc trưng, hơn quy tắc k = 5 từ 0.006 đến 0.020. Các lớp tách nhau rõ và mỗi quả thường có nhiều ảnh gần giống nhau, nên láng giềng gần nhất hầu như luôn cùng lớp; tăng k chỉ kéo thêm điểm ở xa, phần nhiều thuộc lớp đông nhất. P1 mới thử 3 đặc trưng với độ đo Euclidean. Lưới L1 (mục 5.15.3) thử k ∈ {1, 3, 5, 7, 9} với mọi đặc trưng, độ đo và cách chuẩn hóa, và cho cùng kết luận: k = 1 tốt nhất trên 11/11 đặc trưng đơn.

**P2: Độ đo và thang đo.** *Dự đoán:* KNN phụ thuộc độ đo và chuẩn hóa; sau khi chuẩn hóa về vector đơn vị, Euclidean và cosine cho cùng thứ hạng láng giềng.

| Độ đo | Chuẩn hóa | Moment màu (9 chiều) | Hist HSV (512 chiều) | HOG 64×128 (3780 chiều) |
|---|---|---|---|---|
| Euclidean | không | 0.977 ± 0.005 | 0.953 ± 0.006 | 0.954 ± 0.008 |
| Euclidean | vector đơn vị (L2) | 0.970 ± 0.005 | 0.936 ± 0.011 | 0.954 ± 0.008 |
| Euclidean | z-score | 0.972 ± 0.008 | 0.965 ± 0.014 | 0.946 ± 0.007 |
| Manhattan | không | 0.977 ± 0.004 | 0.964 ± 0.009 | 0.978 ± 0.007 |
| Manhattan | vector đơn vị (L2) | 0.967 ± 0.006 | 0.956 ± 0.013 | 0.978 ± 0.007 |
| Manhattan | z-score | 0.974 ± 0.008 | 0.961 ± 0.009 | 0.975 ± 0.010 |
| Cosine | không | 0.970 ± 0.005 | 0.936 ± 0.011 | 0.954 ± 0.008 |
| Cosine | vector đơn vị (L2) | 0.970 ± 0.005 | 0.936 ± 0.011 | 0.954 ± 0.008 |
| Hellinger | L1 rồi lấy căn | không áp dụng (có giá trị âm) | 0.976 ± 0.015 | 0.957 ± 0.011 |

| Đặc trưng | Đã chuẩn hóa đơn vị: cùng 10 láng giềng, cùng thứ tự | Đã chuẩn hóa đơn vị: cùng tập 10 láng giềng | Chưa chuẩn hóa: cùng tập 10 láng giềng |
|---|---|---|---|
| Moment màu (9 chiều) | 99.5% | 100.0% | 11.2% |
| Hist HSV (512 chiều) | 100.0% | 100.0% | 18.1% |
| HOG 64×128 (3780 chiều) | 100.0% | 100.0% | 99.3% |

*Kết luận:* khớp. Sau chuẩn hóa đơn vị, 100% ảnh truy vấn có cùng tập 10 láng giềng theo Euclidean và theo cosine (trước chuẩn hóa: 11% với moment, 18% với hist HSV); macro-F1 của hai cách trùng nhau. Manhattan tốt nhất trên HOG (0.978 so với 0.954 của Euclidean). P2 cố định k = 5. Lưới L1 (mục 5.15.3) so các độ đo và cách chuẩn hóa ở mọi k và trên 11 đặc trưng: Manhattan hơn Euclidean ở 92.1% số cặp cấu hình, z-score hơn vector đơn vị ở 85.5% số cặp (ngoại lệ là HOG), Hellinger hơn z-score + Euclidean ở 97.5% số cặp trên đặc trưng dạng histogram.

**P3: Ưu tiên điểm gần.** *Dự đoán:* `weights='distance'` giúp khi các lớp chồng lấn, nhất là với lớp ít ảnh.

| Đặc trưng | k | Macro-F1 uniform | Macro-F1 distance | Recall Bangla Kola (lớp ít ảnh nhất) uniform | Recall Bangla Kola distance | Recall thấp nhất trong 4 lớp uniform → distance |
|---|---|---|---|---|---|---|
| Moment màu (9 chiều) | 5 | 0.972 ± 0.008 | 0.972 ± 0.008 | 0.984 ± 0.013 | 0.984 ± 0.013 | 0.922 → 0.924 |
| Moment màu (9 chiều) | 15 | 0.955 ± 0.008 | 0.961 ± 0.006 | 0.942 ± 0.026 | 0.968 ± 0.018 | 0.888 → 0.888 |
| Hist HSV (512 chiều) | 5 | 0.965 ± 0.014 | 0.966 ± 0.013 | 0.981 ± 0.007 | 0.981 ± 0.007 | 0.879 → 0.888 |
| Hist HSV (512 chiều) | 15 | 0.931 ± 0.013 | 0.933 ± 0.014 | 0.952 ± 0.018 | 0.955 ± 0.022 | 0.756 → 0.765 |
| HOG 64×128 (3780 chiều) | 5 | 0.946 ± 0.007 | 0.949 ± 0.008 | 0.955 ± 0.021 | 0.952 ± 0.026 | 0.816 → 0.830 |
| HOG 64×128 (3780 chiều) | 15 | 0.912 ± 0.011 | 0.914 ± 0.010 | 0.920 ± 0.033 | 0.923 ± 0.036 | 0.697 → 0.706 |

*Kết luận:* trong từng phép so riêng lẻ ở bảng này thì chưa đủ cơ sở phân biệt. Macro-F1 đổi ≤ 0.006; recall của Bangla Kola (lớp ít ảnh nhất) đổi từ -0.003 đến +0.026, nhỏ hơn hoặc xấp xỉ độ lệch chuẩn giữa các fold. Lưới L1 (mục 5.15.3) bổ sung bằng chứng về dấu: trên 785 cặp cấu hình, ưu tiên điểm gần tốt hơn ở 78.1% số cặp và kém hơn ở 1.5% số cặp, dù mức hơn trung bình vẫn nhỏ (+0.0022). Với k = 1, giá trị k được chọn, hai cách bình chọn cho cùng kết quả.

**P4: K-D Tree và Ball Tree.** *Dự đoán:* chỉ tăng tốc, không đổi kết quả, và kém hiệu quả khi nhiều chiều.

| Đặc trưng | brute: dựng (ms) | brute: dự đoán 420 ảnh (ms) | kd_tree: dựng (ms) | kd_tree: dự đoán 420 ảnh (ms) | kd_tree: kết quả trùng brute | ball_tree: dựng (ms) | ball_tree: dự đoán 420 ảnh (ms) | ball_tree: kết quả trùng brute |
|---|---|---|---|---|---|---|---|---|
| Moment màu (9 chiều) | 0.7 | 1.8 | 1.5 | 4.0 | có | 1.6 | 4.9 | có |
| Hist HSV (512 chiều) | 1.5 | 8.1 | 38.1 | 363.7 | có | 32.7 | 271.6 | có |
| HOG 64×128 (3780 chiều) | 7.3 | 63.3 | 276.2 | 3795.9 | có | 303.9 | 3196.5 | có |

| Số điểm tham chiếu | brute: dự đoán 420 ảnh (ms) | kd_tree: dự đoán 420 ảnh (ms) | ball_tree: dự đoán 420 ảnh (ms) |
|---|---|---|---|
| 1680 | 1.9 | 3.7 | 4.5 |
| 8400 | 21.3 | 5.8 | 8.4 |
| 33600 | 111.3 | 10.6 | 24.0 |
| 100800 | 487.0 | 20.6 | 68.3 |

![P4: Thuật toán tìm láng giềng](../results/figures/P4_knn_algorithms.png)

*Kết luận:* khớp, kèm điều kiện. Kết quả trùng Brute Force trong mọi trường hợp. Với 3780 chiều, K-D Tree chậm hơn Brute Force khoảng 60 lần. Ngay cả với 9 chiều, khi chỉ có 1680 ảnh tham chiếu thì cây vẫn chậm hơn; từ 8400 điểm trở lên K-D Tree mới nhanh hơn (6.1 ms so với 22.3 ms). Cây chỉ có lợi khi **ít chiều và tập tham chiếu đủ lớn**.

**P5: Thời gian huấn luyện và dự đoán.** *Dự đoán:* KNN không tốn thời gian huấn luyện nhưng dự đoán chậm; mô hình tuyến tính thì ngược lại.

| Đặc trưng | Bộ phân lớp | Huấn luyện 1680 ảnh (ms) | Dự đoán 420 ảnh (ms) | Dự đoán (ms/ảnh) | Macro-F1 |
|---|---|---|---|---|---|
| Moment màu (9 chiều) | KNN (k=5) | 2.2 | 3.9 | 0.0094 | 0.972 ± 0.008 |
| Moment màu (9 chiều) | Logistic Regression | 14.7 | 0.4 | 0.0010 | 0.908 ± 0.009 |
| Moment màu (9 chiều) | Linear SVM | 5.0 | 0.4 | 0.0011 | 0.838 ± 0.011 |
| Hist HSV (512 chiều) | KNN (k=5) | 8.0 | 21.7 | 0.0518 | 0.965 ± 0.014 |
| Hist HSV (512 chiều) | Logistic Regression | 479.1 | 4.0 | 0.0095 | 0.991 ± 0.005 |
| Hist HSV (512 chiều) | Linear SVM | 464.2 | 2.7 | 0.0065 | 0.989 ± 0.008 |
| HOG 64×128 (3780 chiều) | KNN (k=5) | 70.7 | 84.6 | 0.2014 | 0.946 ± 0.007 |
| HOG 64×128 (3780 chiều) | Logistic Regression | 1019.2 | 13.8 | 0.0328 | 0.985 ± 0.004 |
| HOG 64×128 (3780 chiều) | Linear SVM | 2211.7 | 8.3 | 0.0197 | 0.982 ± 0.004 |

*Kết luận:* khớp. Trên HOG, KNN "huấn luyện" 0.07 s (chỉ lưu dữ liệu) nhưng dự đoán 0.22 ms/ảnh; LogReg huấn luyện 1.2 s nhưng dự đoán chỉ 0.02 ms/ảnh.

**P6: Biên quyết định tuyến tính.** *Dự đoán:* LogReg kém KNN khi đặc trưng ít chiều, tốt hơn khi nhiều chiều.

| Đặc trưng | KNN (k=5) | Logistic Regression | Linear SVM | LogReg − KNN |
|---|---|---|---|---|
| Moment màu (9 chiều) | 0.972 ± 0.008 | 0.908 ± 0.009 | 0.838 ± 0.011 | -0.064 |
| Hist HSV (512 chiều) | 0.965 ± 0.014 | 0.991 ± 0.005 | 0.989 ± 0.008 | +0.027 |
| HOG 64×128 (3780 chiều) | 0.946 ± 0.007 | 0.985 ± 0.004 | 0.982 ± 0.004 | +0.039 |

![P6: KNN so với bộ phân lớp tuyến tính](../results/figures/P6_linear_vs_knn.png)

*Kết luận:* khớp. Với 9 chiều, LogReg kém KNN 0.064; với 512 và 3780 chiều thì hơn 0.027 và 0.039. Trong không gian nhiều chiều, các lớp dễ tách tuyến tính hơn. Lưới L1 (mục 5.15.2) cho thấy phải đọc hai con số sau kèm điều kiện: P6 dùng KNN với k = 5 và Euclidean. Khi KNN được chọn cấu hình tốt nhất của nó (k = 1, Manhattan hoặc Hellinger), LogReg chỉ còn hơn 0.004 trên Hist HSV và 0.003 trên HOG, nhỏ hơn độ lệch chuẩn. Vế "ít chiều thì KNN hơn" vẫn giữ nguyên (moment màu: 0.978 so với 0.911).

**Cấu hình truyền thống đã chốt.** Quét k ∈ {1, 3, 5}, độ đo (Euclidean, Manhattan, Hellinger) cho KNN và tham số C cho LogReg, Linear SVM trên 8 bộ đặc trưng (`results/select_traditional/table.md`):

| Vai trò | Cấu hình | Macro-F1 (5-fold) | Accuracy |
|---|---|---|---|
| trad_color | Hist HSV (8,8,8) + LogReg C=0.1 | 0.991 ± 0.005 | 0.992 |
| trad_edge | Cạnh Roberts + KNN k=1, Manhattan, ưu tiên điểm gần | 0.955 ± 0.015 | 0.959 |
| trad_hog | HOG 64×128 + LogReg C=0.1 | 0.986 ± 0.007 | 0.989 |
| trad_fusion | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 0.996 ± 0.003 | 0.997 |

Bước chốt này mới quét 8 bộ đặc trưng và ba giá trị k, nên chưa chứng minh được bốn cấu hình trên là tốt nhất khi so với mọi phương án thay thế. Bằng chứng đầy đủ nằm ở lưới L1 (mục 5.15), gồm 2280 cấu hình trên 41 bộ đặc trưng:

- Cả bốn cấu hình trên trùng với cấu hình có điểm CV cao nhất của họ đặc trưng tương ứng trong lưới (màu: 0.9913 trong 270 cấu hình; cạnh: 0.9550 trong 160 cấu hình; HOG: 0.9861 trong 50 cấu hình; ghép: 0.9964 trong 1800 cấu hình).
- Cấu hình ghép Hist H-S + HOG + LogReg C=100 đứng hạng 1 trên toàn bộ 2280 cấu hình.
- Cấu hình họ cạnh ghi "ưu tiên điểm gần" còn bảng của lưới ghi "bình chọn số đông": với k = 1 hai cách bình chọn là cùng một mô hình và cho cùng kết quả.

### 5.8 CNN hướng A và hướng B: N1-N8

Hai hướng được trình bày riêng (5.8.1, 5.8.2) trước khi so sánh (5.8.3). Số liệu CNN trong mục này chấm trên val (371 ảnh); kết quả trên test ở mục 5.11.

Các thí nghiệm trong mục này đổi từng yếu tố huấn luyện một, và dùng biến thể của mỗi mô hình được chốt ngay sau các thí nghiệm đó (gọi là biến thể của bước 4-5): `a_lenet` ảnh 64 × 64 không tăng cường, `a_dropout` có Dropout và có tăng cường, `a_vgg16` với learning rate 1e-3, `b_mobilenetv3` với learning rate 1e-4, `b_resnet50` với learning rate 1e-5. Về sau, lưới đầy đủ L2 (mục 5.15.6) chạy mọi tổ hợp của các yếu tố này và chọn lại biến thể cho bảng kết quả cuối ở 4/5 mô hình. Các bảng N6, N7, N8 dưới đây, cùng I1, I2 (mục 5.9) và S2 (mục 5.10), vẫn là số đo trên biến thể của bước 4-5.

#### 5.8.1 Hướng A: CNN theo bài giảng

**N1: Số tham số tính được từ kiến trúc.** Lớp tích chập có (F×F×C + 1)×K tham số, lớp kết nối đầy đủ có (N_in + 1)×N_out tham số.

**Ví dụ tính tay 3.** Lớp `conv2` của `a_lenet`: kernel 5×5, đầu vào 6 kênh, 16 bộ lọc, nên có (5×5×6 + 1) × 16 = 151 × 16 = 2416 tham số. Lớp `fc1`: ảnh 64×64 qua Conv 5×5 còn 60×60, qua MaxPool còn 30×30, qua Conv 5×5 còn 26×26, qua MaxPool còn 13×13; Flatten cho 13 × 13 × 16 = 2704 giá trị, nên lớp này có (2704 + 1) × 120 = 324600 tham số.

| Mô hình | Lớp | Công thức | Tính tay | model.summary() | Khớp | Ghi chú |
|---|---|---|---|---|---|---|
| a_lenet | conv1 | (5×5×3+1)×6 | 456 | 456 | có |  |
| a_lenet | conv2 | (5×5×6+1)×16 | 2416 | 2416 | có |  |
| a_lenet | fc1 | (2704+1)×120 | 324600 | 324600 | có | Flatten: 13×13×16 = 2704 |
| a_lenet | fc2 | (120+1)×84 | 10164 | 10164 | có |  |
| a_lenet | softmax | (84+1)×4 | 340 | 340 | có |  |
| a_lenet | Tổng |  | 337976 | 337976 | có | đầu vào 64×64×3 |
| a_dropout | conv1 | (5×5×3+1)×32 | 2432 | 2432 | có |  |
| a_dropout | conv2 | (5×5×32+1)×16 | 12816 | 12816 | có |  |
| a_dropout | fc1 | (13456+1)×128 | 1722496 | 1722496 | có | Flatten: 29×29×16 = 13456 |
| a_dropout | fc2 | (128+1)×64 | 8256 | 8256 | có |  |
| a_dropout | softmax | (64+1)×4 | 260 | 260 | có |  |
| a_dropout | Tổng |  | 1746260 | 1746260 | có | đầu vào 128×128×3 |

| Mô hình | Tổng số tham số | Tham số được huấn luyện |
|---|---|---|
| a_lenet | 337976 | 337976 |
| a_dropout | 1746260 | 1746260 |
| a_vgg16 | 40669252 | 25954564 |
| b_mobilenetv3 | 941428 | giai đoạn 1: 2308; giai đoạn 2: 917204 |
| b_resnet50 | 23595908 | giai đoạn 1: 8196; giai đoạn 2: 14961668 |

*Kết luận:* 10/10 lớp khớp đúng `model.summary()`. Lớp Dense đầu tiên chiếm 96% số tham số của `a_lenet` và 99% của `a_dropout`.

Kết quả huấn luyện của hướng A trên val: `a_lenet` 0.973 (ảnh vào 64×64; 32×32 cho 0.954; 128×128 cho 0.956), `a_dropout` 0.940 (0.948 khi có tăng cường ảnh), `a_vgg16` 0.984 với learning rate 1e-4 và 0.990 với 1e-3 (`results/cnn/table_runs.md`). Mỗi con số này mới so một yếu tố khi yếu tố kia giữ nguyên; bảng đủ mọi tổ hợp nằm ở mục 5.15.6.

**N2: Lượng dữ liệu.** *Tính chất:* CNN học đặc trưng từ dữ liệu nên cần nhiều dữ liệu; transfer learning tận dụng đặc trưng đã học. *Dự đoán:* khi giảm dữ liệu, `a_lenet` sụt nhiều hơn `a_vgg16` và `b_mobilenetv3`.

| Mô hình | 25% train (432 ảnh) | 50% train (864 ảnh) | 100% train (1729 ảnh) | Tăng từ 25% lên 100% |
|---|---|---|---|---|
| a_lenet (LeNet, từ đầu) | 0.924 | 0.950 | 0.973 | +0.050 |
| a_vgg16 (đóng băng) | 0.967 | 0.963 | 0.984 | +0.016 |
| b_mobilenetv3 (fine-tune) | 0.975 | 0.974 | 0.993 | +0.018 |

![N2: Đường cong học](../results/figures/N2_learning_curve.png)

*Kết luận:* khớp. Từ 25% lên 100% train, `a_lenet` tăng 0.050, hai mô hình pretrained chỉ tăng 0.016 đến 0.018. Với 25% train (432 ảnh), `a_vgg16` (0.967) và `b_mobilenetv3` (0.975) đã ngang hoặc hơn `a_lenet` dùng đủ 1729 ảnh (0.973).

**N3: Dropout giảm quá khớp.** *Dự đoán:* `a_dropout` có Dropout có khoảng cách train-val nhỏ hơn và kết quả trên val tốt hơn bản không Dropout.

| Cấu hình | Số lần chạy | Macro-F1 val từng seed | Macro-F1 val (TB ± ĐLC) | Khoảng cách loss val − train ở epoch 40 (TB ± ĐLC) | Loss val thấp nhất (TB ± ĐLC) |
|---|---|---|---|---|---|
| Có Dropout(0.5) | 3 | 0.940, 0.947, 0.935 | 0.941 ± 0.005 | 0.456 ± 0.061 | 0.248 ± 0.021 |
| Không Dropout | 3 | 0.951, 0.960, 0.947 | 0.953 ± 0.006 | 0.376 ± 0.081 | 0.202 ± 0.055 |

![N3: Dropout](../results/figures/N3_dropout.png)

*Kết luận:* **trái dự đoán**. Qua 3 seed khởi tạo, bản có Dropout(0.5) kém hơn 0.012 (0.941 ± 0.005 so với 0.953 ± 0.006), và khoảng cách loss val - train không nhỏ hơn. Giải thích của nhóm: 99% tham số nằm ở lớp Dense ngay sau Flatten, trước lớp Dropout; lớp này vẫn khớp tập train đến accuracy 0.999 ở cả hai cấu hình. Dropout chỉ làm nhiễu 128 đầu ra của lớp đó nên không chặn được quá khớp ở nơi nó xảy ra, lại làm quá trình tối ưu ồn hơn.

**N5: Tăng cường ảnh giảm quá khớp.** (Hướng A và B chung một bảng.)

| Cấu hình | Epoch chọn / tổng | Macro-F1 val | Accuracy train (epoch chọn) | Accuracy val (epoch chọn) | Loss train (epoch cuối) | Loss val (epoch cuối) | Khoảng cách loss val − train (epoch cuối) | Loss val thấp nhất |
|---|---|---|---|---|---|---|---|---|
| a_dropout, không tăng cường | 25 / 40 | 0.940 | 0.999 | 0.946 | 0.0022 | 0.5444 | 0.5422 | 0.2713 |
| a_dropout, có tăng cường | 25 / 40 | 0.948 | 0.967 | 0.954 | 0.2613 | 0.3150 | 0.0536 | 0.1286 |
| b_mobilenetv3 giai đoạn 2, không tăng cường | 4 / 9 | 0.997 | 0.999 | 0.997 | 0.0045 | 0.0107 | 0.0062 | 0.0107 |
| b_mobilenetv3 giai đoạn 2, có tăng cường | 12 / 17 | 0.993 | 0.997 | 0.995 | 0.0125 | 0.0183 | 0.0058 | 0.0183 |

![N5: a_dropout có và không có tăng cường](../results/figures/N5_augment_a_dropout.png)

*Kết luận:* khớp với mô hình học từ đầu. Với `a_dropout`, khoảng cách loss val - train giảm từ 0.542 xuống 0.054 và macro-F1 tăng từ 0.940 lên 0.948; tăng cường tác động vào đầu vào nên hiệu quả hơn Dropout rõ rệt. Với `b_mobilenetv3` pretrained, quá khớp vốn đã nhỏ nên tăng cường không tăng điểm trên val (0.993 so với 0.997), nhưng làm mô hình bền hơn với phép xoay ±30°: 0.987 đến 0.993 so với 0.958 đến 0.978 (bảng N8).

#### 5.8.2 Hướng B: CNN lớn hơn, fine-tune

**N4: Đóng băng và fine-tune.** *Tính chất:* đóng băng giữ nguyên đặc trưng đã học; fine-tune thích nghi đặc trưng với dữ liệu mới, nhưng learning rate lớn sẽ phá trọng số đã học. *Dự đoán:* giai đoạn 2 tốt hơn giai đoạn 1; lr 1e-3 kém và kém ổn định hơn lr 1e-5.

| Cấu hình | Tham số được huấn luyện | Macro-F1 val | Accuracy val | Loss val (epoch chọn) | Macro-F1 val sau epoch 1 | Macro-F1 val thấp nhất | Epoch chọn / tổng | Thời gian mỗi epoch (s) |
|---|---|---|---|---|---|---|---|---|
| MobileNetV3-Small, giai đoạn 1 (đóng băng thân) | 2308 | 0.987 | 0.989 | 0.0505 | 0.872 | 0.872 | 21 / 31 | 0.1 |
| MobileNetV3-Small, giai đoạn 2, lr = 1e-5 | 917204 | 0.993 | 0.995 | 0.0203 | 0.981 | 0.978 | 12 / 17 | 20.1 |
| MobileNetV3-Small, giai đoạn 2, lr = 1e-4 | 917204 | 1.000 | 1.000 | 0.0045 | 0.974 | 0.974 | 7 / 12 | 26.9 |
| MobileNetV3-Small, giai đoạn 2, lr = 1e-3 | 917204 | 0.993 | 0.995 | 0.0184 | 0.964 | 0.917 | 4 / 9 | 26.3 |
| ResNet50, giai đoạn 1 (đóng băng thân) | 8196 | 0.996 | 0.997 | 0.0269 | 0.942 | 0.942 | 10 / 20 | 0.2 |
| ResNet50, giai đoạn 2 (mở băng conv5), lr = 1e-5 | 14961668 | 0.998 | 0.997 | 0.0140 | 0.984 | 0.984 | 3 / 8 | 91.2 |

![N4: Giai đoạn 1 và giai đoạn 2 theo learning rate](../results/figures/N4_finetune_lr.png)

*Kết luận:* vế đầu khớp, nhưng mức tăng nhỏ vì giai đoạn 1 đã rất cao: MobileNetV3 từ 0.987 lên 0.993 đến 1.000, ResNet50 từ 0.996 lên 0.998. Vế learning rate: lr 1e-3 làm quá trình huấn luyện mất ổn định (macro-F1 tụt xuống 0.917 ở epoch 2 và dao động tới cuối, trong khi lr 1e-5 không xuống dưới 0.978). Tuy vậy, nhờ dừng sớm theo val, kết quả cuối không kém. ResNet50 chạy được giai đoạn 2 trên CPU (mở băng khối conv5, khoảng 61 s mỗi epoch, 8 epoch).

**Một chi tiết cài đặt quan trọng.** Lần fine-tune đầu để các lớp BatchNormalization mở băng: accuracy trên train ở epoch 1 chỉ 0.356. Phép đo lặp lại được cho thấy nguyên nhân:

| Thân mạng | Cách mở băng | Thay đổi tương đối của embedding (training=True so với suy luận) | Accuracy đầu phân lớp GĐ1, embedding chế độ suy luận | Accuracy đầu phân lớp GĐ1, embedding chế độ huấn luyện |
|---|---|---|---|---|
| b_mobilenetv3 | BN mở (trainable=True) | 0.820 | 1.000 | 0.047 |
| b_mobilenetv3 | BN đóng băng (cách đồ án dùng) | 0.000 | 1.000 | 1.000 |
| b_resnet50 | BN mở (trainable=True) | 0.838 | 1.000 | 0.125 |
| b_resnet50 | BN đóng băng (cách đồ án dùng) | 0.000 | 1.000 | 1.000 |

Khi BN ở chế độ huấn luyện, nó dùng thống kê của từng lô thay cho thống kê đã học trên ImageNet. Embedding đổi 82 đến 84%, và đầu phân lớp học ở giai đoạn 1 chỉ còn đoán đúng 4.7 đến 12.5% ảnh. Giữ BN đóng băng khi fine-tune thì vấn đề biến mất.

#### 5.8.3 So sánh hai hướng

**N6: Mạng lớn hơn, pretrained, tốt hơn nhưng tốn tài nguyên hơn.**

| Hướng | Mô hình | Biến thể được chốt | Macro-F1 val | Accuracy val | Số tham số | File mô hình (MB) | Thời gian huấn luyện (s) | Dự đoán 1 ảnh (ms, CPU) | Dự đoán theo lô 32 (ms/ảnh) | Cách tính thời gian huấn luyện |
|---|---|---|---|---|---|---|---|---|---|---|
| A | a_lenet | a_lenet | 0.973 | 0.978 | 337976 | 1.4 | 30 | 1.4 | 0.2 | 50 epoch × 0.6 s |
| A | a_dropout | a_dropout_aug | 0.948 | 0.954 | 1746260 | 7.0 | 192 | 2.5 | 0.7 | 40 epoch × 4.8 s |
| A | a_vgg16 | a_vgg16_lr1e-3 | 0.990 | 0.992 | 40669252 | 162.8 | 226 | 130.4 | 67.5 | tính đặc trưng thân đóng băng cho 1729 ảnh train: 129 s; đầu phân lớp 24 epoch × 4.0 s |
| B | b_mobilenetv3 | b_mobilenetv3_lr1e-4 | 1.000 | 1.000 | 941428 | 4.3 | 216 | 12.5 | 2.6 | tính đặc trưng thân đóng băng cho 1729 ảnh train: 25 s; giai đoạn 1: 31 epoch, 4 s; giai đoạn 2: 12 epoch × 15.6 s |
| B | b_resnet50 | b_resnet50 | 0.998 | 0.997 | 23595908 | 95.1 | 591 | 61.1 | 28.0 | tính đặc trưng thân đóng băng cho 1729 ảnh train: 98 s; giai đoạn 1: 20 epoch, 4 s; giai đoạn 2: 8 epoch × 61.2 s |

![N6: Hướng A và hướng B](../results/figures/N6_a_vs_b.png)

*Kết luận:* vế "tốt hơn" khớp: hướng B đạt 0.998 đến 1.000 trên val, hướng A 0.948 đến 0.990. Vế "tốn tài nguyên hơn" chỉ đúng với ResNet50. MobileNetV3-Small có 0.94 triệu tham số, file 4.3 MB, dự đoán 12.5 ms mỗi ảnh; trong khi `a_vgg16` của hướng A có 40.7 triệu tham số, file 163 MB, dự đoán 130 ms mỗi ảnh. Dung lượng là của file `.keras` chỉ gồm kiến trúc và trọng số (khoảng 4 byte mỗi tham số), không kèm trạng thái của bộ tối ưu. Một kiến trúc được thiết kế cho thiết bị di động có thể vừa chính xác hơn vừa nhẹ hơn mô hình theo bài giảng.

**N7: Feature vector thủ công và embedding.** *Dự đoán:* embedding do mạng học tốt hơn đặc trưng thủ công với cùng bộ phân lớp.

| Đặc trưng | Loại | Số chiều | KNN (k=5) | LogReg |
|---|---|---|---|---|
| Hist HSV (8,8,8) | thủ công | 512 | 0.982 | 0.997 |
| HOG 64×128 | thủ công | 3780 | 0.945 | 0.987 |
| Hist H-S + HOG (ghép, chuẩn hóa từng phần) | thủ công | 3844 | 0.990 | 0.998 |
| VGG16 ImageNet, trung bình 7×7 (chưa học trên chuối) | embedding | 512 | 0.932 | 0.986 |
| a_vgg16, lớp Dense(256) áp chót | embedding | 256 | 0.986 | 0.986 |
| MobileNetV3 ImageNet, sau GAP (chưa fine-tune) | embedding | 576 | 0.981 | 0.993 |
| b_mobilenetv3_lr1e-4, sau GAP (đã fine-tune) | embedding | 576 | 1.000 | 0.996 |

![N7: Đặc trưng thủ công và embedding](../results/figures/N7_embedding.png)

*Kết luận:* khớp với KNN (embedding MobileNetV3 đã fine-tune: 1.000; đặc trưng thủ công tốt nhất: 0.990). Với LogReg thì ngang nhau (0.996 so với 0.998). Embedding ImageNet **chưa học trên chuối** (VGG16) cho KNN chỉ 0.932, kém histogram HSV (0.982). Embedding chỉ vượt trội sau khi được học trên chính dữ liệu này.

**N8: CNN có bền với thay đổi hơn đặc trưng thủ công không?**

![N8: Độ bền theo phép biến đổi](../results/figures/N8_robustness.png)

*Kết luận:* CNN bền hơn hẳn với **nhiễu** (MobileNetV3 0.953 ở σ = 20, histogram và H-S + HOG ≤ 0.101), **xoay** và **ảnh xám**. **Trái dự đoán** với phép che 25%: MobileNetV3 còn 0.659, kém HOG (0.801) và H-S + HOG (0.918). Với xáo trộn 4×4, `a_vgg16` sập về 0.097 vì dùng Flatten, mỗi trọng số gắn với một vị trí cố định; MobileNetV3 dùng GlobalAveragePooling nên giữ được 0.850. Không có phương pháp nào bền với mọi phép biến đổi; mỗi phương pháp bền với đúng loại thay đổi mà cấu trúc của nó bất biến.

Số liệu của hình trên (`results/N8/table.md`):

| Mô hình | Ảnh gốc | Xáo trộn 4×4 | V×0.6 | V×1.4 | Ảnh xám | Nhiễu σ=5 | Nhiễu σ=10 | Nhiễu σ=20 | Che 25% | Xoay −30° | Xoay −15° | Xoay +15° | Xoay +30° |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Truyền thống: Hist HSV (8,8,8) | 0.997 | 0.997 | 0.280 | 0.705 | 0.145 | 0.451 | 0.085 | 0.085 | 0.076 | 0.987 | 0.993 | 0.992 | 0.994 |
| Truyền thống: HOG 64×128 | 0.983 | 0.302 | 0.984 | 0.800 | 0.981 | 0.537 | 0.461 | 0.318 | 0.801 | 0.679 | 0.929 | 0.886 | 0.550 |
| Truyền thống: Hist H-S + HOG | 0.998 | 0.898 | 0.995 | 0.888 | 0.770 | 0.706 | 0.180 | 0.101 | 0.918 | 0.978 | 0.987 | 0.988 | 0.974 |
| Hướng A tốt nhất: a_vgg16_lr1e-3 | 0.990 | 0.097 | 0.984 | 0.969 | 0.953 | 0.981 | 0.976 | 0.932 | 0.850 | 0.888 | 0.973 | 0.980 | 0.906 |
| Hướng B tốt nhất: b_mobilenetv3_lr1e-4 | 1.000 | 0.850 | 0.913 | 0.907 | 0.963 | 0.997 | 0.987 | 0.953 | 0.659 | 0.993 | 1.000 | 0.997 | 0.996 |
| Hướng B, lr 1e-5, có tăng cường (N5): b_mobilenetv3 | 0.993 | 0.775 | 0.899 | 0.936 | 0.914 | 0.980 | 0.972 | 0.949 | 0.506 | 0.987 | 0.990 | 0.993 | 0.993 |
| Hướng B, lr 1e-5, không tăng cường (N5): b_mobilenetv3_noaug | 0.997 | 0.717 | 0.952 | 0.911 | 0.959 | 0.977 | 0.955 | 0.908 | 0.555 | 0.958 | 0.977 | 0.993 | 0.978 |

### 5.9 Mất cân bằng dữ liệu: I1-I2

**I1: Accuracy che khuất lớp bị nhận kém.**

| Mô hình (chưa xử lý mất cân bằng) | Chấm trên | Accuracy | Macro-F1 | Accuracy − Macro-F1 | Recall Bangla | Recall Champa | Recall Sabri | Recall Sagor | Recall thấp nhất |
|---|---|---|---|---|---|---|---|---|---|
| Luôn đoán lớp đông nhất (Champa Kola) | train+val | 0.402 | 0.143 | +0.259 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 (Bangla) |
| HOG 64×128 + KNN k=31 | out-of-fold 5-fold | 0.884 | 0.871 | +0.014 | 0.899 | 1.000 | 0.988 | 0.552 | 0.552 (Sagor) |
| Hist HSV + KNN k=31 | out-of-fold 5-fold | 0.883 | 0.868 | +0.015 | 0.870 | 0.998 | 0.986 | 0.576 | 0.576 (Sagor) |
| Moment màu + LogReg | out-of-fold 5-fold | 0.925 | 0.908 | +0.017 | 0.870 | 0.992 | 0.986 | 0.785 | 0.785 (Sagor) |
| Cạnh Sobel + LogReg | out-of-fold 5-fold | 0.900 | 0.894 | +0.007 | 0.822 | 0.920 | 0.977 | 0.857 | 0.822 (Bangla) |
| Cạnh Roberts + KNN k=1, Manhattan, ưu tiên điểm gần | out-of-fold 5-fold | 0.959 | 0.955 | +0.004 | 0.950 | 0.995 | 0.988 | 0.870 | 0.870 (Sagor) |
| HOG 64×128 + LogReg C=0.1 | out-of-fold 5-fold | 0.989 | 0.986 | +0.002 | 0.968 | 0.998 | 0.993 | 0.984 | 0.968 (Bangla) |
| Hist HSV (8,8,8) + LogReg C=0.1 | out-of-fold 5-fold | 0.992 | 0.991 | +0.001 | 0.992 | 0.998 | 0.998 | 0.978 | 0.978 (Sagor) |
| Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | out-of-fold 5-fold | 0.997 | 0.996 | +0.000 | 0.995 | 0.996 | 1.000 | 0.996 | 0.995 (Bangla) |
| CNN a_lenet_frac25 | val | 0.930 | 0.924 | +0.006 | 0.879 | 0.953 | 0.961 | 0.899 | 0.879 (Bangla) |
| CNN a_lenet | val | 0.978 | 0.973 | +0.005 | 1.000 | 0.993 | 0.987 | 0.924 | 0.924 (Sagor) |
| CNN a_dropout | val | 0.946 | 0.940 | +0.006 | 0.924 | 0.987 | 0.987 | 0.848 | 0.848 (Sagor) |
| CNN a_vgg16_lr1e-3 | val | 0.992 | 0.990 | +0.002 | 0.985 | 1.000 | 0.987 | 0.987 | 0.985 (Bangla) |
| CNN b_mobilenetv3_s1 | val | 0.989 | 0.987 | +0.002 | 0.970 | 1.000 | 1.000 | 0.975 | 0.970 (Bangla) |
| CNN b_mobilenetv3_lr1e-4 | val | 1.000 | 1.000 | +0.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 (Bangla) |
| CNN b_resnet50_s1 | val | 0.997 | 0.996 | +0.001 | 0.985 | 1.000 | 1.000 | 1.000 | 0.985 (Bangla) |
| CNN b_resnet50 | val | 0.997 | 0.998 | -0.000 | 1.000 | 1.000 | 1.000 | 0.987 | 0.987 (Sagor) |

*Kết luận:* khớp. Bộ phân lớp "luôn đoán Champa Kola" đạt accuracy 0.402 nhưng macro-F1 chỉ 0.143. KNN k = 31 trên HOG đạt accuracy 0.884 nhưng recall Sagor Kola chỉ 0.552. Ở các mô hình tốt, accuracy và macro-F1 chênh ≤ 0.003. Lớp bị nhận kém nhất thường là Sagor Kola (524 ảnh) chứ không phải lớp ít ảnh nhất (Bangla Kola, 444 ảnh).

**I2: Các cách xử lý mất cân bằng.** Mọi phép lấy mẫu lại chỉ áp dụng trên phần huấn luyện.

<!-- table-size: footnotesize -->

| Mô hình | Cách xử lý | Chấm | Macro-F1 | Accuracy | Precision Bangla (ít nhất) | Recall Bangla (ít nhất) | Precision Champa (đông nhất) | Recall Champa (đông nhất) | Recall thấp nhất |
|---|---|---|---|---|---|---|---|---|---|
| Truyền thống tốt nhất: Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | Không xử lý | 5-fold CV | 0.996 ± 0.003 | 0.997 | 0.995 | 0.995 | 0.999 | 0.996 | 0.995 (Bangla) |
| Truyền thống tốt nhất: Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | Class weight | 5-fold CV | 0.996 ± 0.003 | 0.997 | 0.995 | 0.995 | 0.999 | 0.996 | 0.995 (Bangla) |
| Truyền thống tốt nhất: Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | Oversampling | 5-fold CV | 0.995 ± 0.005 | 0.996 | 0.992 | 0.992 | 0.999 | 0.996 | 0.992 (Bangla) |
| Truyền thống tốt nhất: Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | Tăng cường lớp ít | 5-fold CV | 0.996 ± 0.002 | 0.996 | 0.992 | 0.997 | 0.999 | 0.995 | 0.993 (Sagor) |
| Truyền thống yếu hơn (minh họa): Cạnh Sobel + LogReg | Không xử lý | 5-fold CV | 0.894 ± 0.008 | 0.900 | 0.849 | 0.822 | 0.921 | 0.920 | 0.822 (Bangla) |
| Truyền thống yếu hơn (minh họa): Cạnh Sobel + LogReg | Class weight | 5-fold CV | 0.888 ± 0.007 | 0.895 | 0.823 | 0.828 | 0.925 | 0.902 | 0.828 (Bangla) |
| Truyền thống yếu hơn (minh họa): Cạnh Sobel + LogReg | Oversampling | 5-fold CV | 0.888 ± 0.005 | 0.895 | 0.821 | 0.825 | 0.926 | 0.905 | 0.825 (Bangla) |
| Truyền thống yếu hơn (minh họa): Cạnh Sobel + LogReg | Tăng cường lớp ít | 5-fold CV | 0.884 ± 0.011 | 0.892 | 0.776 | 0.857 | 0.957 | 0.892 | 0.852 (Sagor) |
| Hướng A tốt nhất: a_vgg16_lr1e-3 | Không xử lý | val | 0.990 | 0.992 | 0.970 | 0.985 | 1.000 | 1.000 | 0.985 (Bangla) |
| Hướng A tốt nhất: a_vgg16_lr1e-3 | Class weight | val | 0.987 | 0.989 | 0.970 | 0.985 | 0.993 | 1.000 | 0.975 (Sagor) |
| Hướng A tốt nhất: a_vgg16_lr1e-3 | Oversampling | val | 0.987 | 0.989 | 0.956 | 0.985 | 1.000 | 0.993 | 0.985 (Bangla) |
| Hướng A tốt nhất: a_vgg16_lr1e-3 | Tăng cường lớp ít | val | 0.994 | 0.995 | 1.000 | 1.000 | 0.993 | 1.000 | 0.987 (Sabri) |
| Hướng B tốt nhất: b_mobilenetv3_lr1e-4 | Không xử lý | val | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 (Bangla) |
| Hướng B tốt nhất: b_mobilenetv3_lr1e-4 | Class weight | val | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 (Bangla) |
| Hướng B tốt nhất: b_mobilenetv3_lr1e-4 | Oversampling | val | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 (Bangla) |
| Hướng B tốt nhất: b_mobilenetv3_lr1e-4 | Tăng cường lớp ít | val | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 (Bangla) |

*Kết luận:* ở mô hình yếu (cạnh Sobel + LogReg), các cách xử lý **đổi precision lấy recall** của lớp ít: tăng cường lớp ít nâng recall Bangla từ 0.822 lên 0.857 nhưng hạ precision Bangla từ 0.849 xuống 0.776. Ở các mô hình mạnh không đo được tác động (truyền thống tốt nhất: cả bốn cách 0.995 đến 0.996; `b_mobilenetv3`: cả bốn cách 1.000 trên val). Với tỉ lệ mất cân bằng 2.2 lần, mất cân bằng không phải vấn đề chính của bộ dữ liệu này, nên cấu hình cuối không thêm bước xử lý.

### 5.10 Phân đoạn tách nền: S1-S2

**S1: Các phương pháp phân đoạn.** *Tính chất:* ngưỡng toàn cục chỉ tốt khi nền và vật tách biệt về mức xám; Otsu tự chọn ngưỡng; k-means gom theo màu. Dữ liệu không có nhãn mask, nên nhóm đánh giá định tính bằng hình, kèm hai chỉ số không cần nhãn: số mảnh rời và tỉ lệ lỗ thủng.

| Phương pháp | Số mảnh rời (trung bình) | Số mảnh rời (trung vị) | Tỉ lệ lỗ thủng trong vật | Tỉ lệ diện tích vật | IoU với phương pháp được chọn |
|---|---|---|---|---|---|
| Ngưỡng toàn cục (T=127) | 11.6 | 9 | 0.085 | 0.105 | 0.689 |
| Otsu (ảnh xám) | 2.9 | 2 | 0.052 | 0.149 | 0.799 |
| Ngưỡng thích nghi | 16.9 | 14 | 0.282 | 0.081 | 0.561 |
| K-means màu (k=2) | 2.5 | 1 | 0.027 | 0.140 | 0.859 |
| Otsu trên khoảng cách màu tới nền | 2.5 | 1 | 0.010 | 0.145 | 0.971 |
| Otsu khoảng cách màu + hậu xử lý (dùng cho S2) | 1.0 | 1 | 0.000 | 0.144 | 1.000 |

![S1: Các phương pháp phân đoạn](../results/figures/S1_segmentation.png)

*Kết luận:* khớp. Ngưỡng toàn cục và ngưỡng thích nghi tách cả vết thâm trên vỏ thành nền (lỗ thủng 0.085 và 0.282). Ngưỡng thích nghi chỉ bắt được viền và vân. Các cách dựa trên màu (k-means, Otsu trên khoảng cách màu tới nền) cho mask liền nhất, vì nền trơn sáng khác quả chuối về màu rõ hơn về mức xám.

**S2: Mô hình dựa vào quả chuối hay vào nền?** *Dự đoán:* nếu chỉ dùng vùng nền mà vẫn phân loại tốt thì dữ liệu có thiên lệch theo bối cảnh chụp.

| Đặc trưng + bộ phân lớp | Phiên bản ảnh | Macro-F1 | Accuracy |
|---|---|---|---|
| Hist HSV (8,8,8) + LogReg C=0.1 [màu tốt nhất] | Toàn ảnh | 0.991 ± 0.005 | 0.992 ± 0.005 |
| HOG 64×128 + LogReg C=0.1 | Toàn ảnh | 0.986 ± 0.007 | 0.989 ± 0.006 |
| Hist H-S + HOG + LogReg C=100 [truyền thống tốt nhất] | Toàn ảnh | 0.996 ± 0.003 | 0.997 ± 0.003 |
| Hist HSV (8,8,8) + LogReg C=0.1 [màu tốt nhất] | Chỉ vùng chuối | 0.964 ± 0.010 | 0.967 ± 0.008 |
| HOG 64×128 + LogReg C=0.1 | Chỉ vùng chuối | 0.884 ± 0.010 | 0.888 ± 0.009 |
| Hist H-S + HOG + LogReg C=100 [truyền thống tốt nhất] | Chỉ vùng chuối | 0.958 ± 0.005 | 0.961 ± 0.005 |
| Hist HSV (8,8,8) + LogReg C=0.1 [màu tốt nhất] | Chỉ vùng nền | 0.933 ± 0.008 | 0.943 ± 0.008 |
| HOG 64×128 + LogReg C=0.1 | Chỉ vùng nền | 0.980 ± 0.009 | 0.983 ± 0.008 |
| Hist H-S + HOG + LogReg C=100 [truyền thống tốt nhất] | Chỉ vùng nền | 0.986 ± 0.005 | 0.988 ± 0.005 |

| Đặc trưng + bộ phân lớp | Số chiều | Macro-F1 | Accuracy |
|---|---|---|---|
| HOG của 4 góc ảnh (128×128) + LogReg C=0.1 | 8100 | 0.968 ± 0.008 | 0.973 ± 0.007 |
| Hist HSV (8,8,8) của 4 góc ảnh + LogReg C=0.1 | 512 | 0.939 ± 0.009 | 0.948 ± 0.008 |

| Đặc trưng + bộ phân lớp | Số chiều | Macro-F1 | Accuracy |
|---|---|---|---|
| Màu Lab trung bình của nền (3 số) + KNN k=5 | 3 | 0.937 ± 0.011 | 0.948 ± 0.011 |
| Màu Lab trung bình của nền (3 số) + LogReg | 3 | 0.618 ± 0.027 | 0.693 ± 0.018 |
| Tỉ lệ diện tích quả chuối trong ảnh (1 số) + KNN k=5 | 1 | 0.619 ± 0.022 | 0.642 ± 0.016 |
| HOG của mask nhị phân (chỉ hình bóng) + LogReg C=0.1 | 3780 | 0.857 ± 0.017 | 0.861 ± 0.014 |

| Lớp | Nền: L trung bình ± std | Nền: a | Nền: b | Tỉ lệ diện tích quả chuối |
|---|---|---|---|---|
| Bangla Kola | 201.1 ± 13.7 | 128.1 ± 1.1 | 128.3 ± 2.1 | 0.136 |
| Champa Kola | 190.2 ± 11.7 | 127.2 ± 0.4 | 123.6 ± 0.9 | 0.164 |
| Sabri Kola | 207.4 ± 12.4 | 127.3 ± 1.0 | 119.9 ± 10.4 | 0.054 |
| Sagor Kola | 196.1 ± 20.1 | 128.2 ± 0.7 | 128.2 ± 2.3 | 0.220 |

| Mô hình (học trên ảnh đầy đủ) | Toàn ảnh | Chỉ vùng chuối | Chỉ vùng nền |
|---|---|---|---|
| a_vgg16_lr1e-3 | 0.990 | 0.952 | 0.792 |
| b_mobilenetv3_lr1e-4 | 1.000 | 0.927 | 0.683 |
| b_resnet50 | 0.998 | 0.926 | 0.725 |

![S2: Toàn ảnh, chỉ chuối, chỉ nền](../results/figures/S2_background_bias.png)

![S2: Ba phiên bản ảnh](../results/figures/S2_versions.png)

*Kết luận:* **dữ liệu có thiên lệch theo bối cảnh chụp.** Chỉ dùng 4 góc ảnh 64×64, nơi trung bình chỉ 2.5% điểm ảnh thuộc vùng chuối, HOG vẫn đạt 0.968 và histogram màu 0.939. Chỉ 3 con số là màu trung bình của nền đã cho KNN đạt 0.937. CNN học trên ảnh đầy đủ, khi đoán trên ảnh đã xóa quả chuối, vẫn đạt 0.683 đến 0.792 (đoán mò ≈ 0.25). Mỗi lớp được chụp trong điều kiện riêng: nền Sabri Kola xanh hơn (b = 119.9 so với 123.6 đến 128.3 ở các lớp khác), quả Sabri chiếm 5.4% diện tích ảnh so với 22.0% ở Sagor. Khi chỉ nhìn quả chuối, cấu hình truyền thống tốt nhất còn 0.958 và CNN còn 0.926 đến 0.952; các con số này gần với khả năng phân biệt giống bằng chính quả chuối hơn.

### 5.11 Đánh giá cuối trên tập test

Bảng dưới đây chấm 9 cấu hình đã chốt trên tập test (371 ảnh). Nhóm truyền thống học lại trên train+val; CNN học trên train. Khoảng tin cậy 95% tính bằng bootstrap (2000 lần lấy mẫu lại).

Biến thể của mỗi CNN là run có macro-F1 trên val cao nhất trong lưới đầy đủ L2 (mục 5.15.6), theo quy tắc ghi trong kế hoạch trước khi chạy lưới. So với lần đánh giá đầu tiên (dùng biến thể của bước 4-5), 4/5 CNN đổi biến thể: `a_lenet`, `a_dropout`, `a_vgg16`, `b_resnet50`. Số liệu của cả hai lần nằm cạnh nhau ở mục 5.15.6; bốn cấu hình truyền thống và `b_mobilenetv3` không đổi.

| Nhóm | Mô hình | Macro-F1 test | KTC 95% (bootstrap) | Accuracy test | Số ảnh sai / 371 | Recall thấp nhất | Macro-F1 lúc chọn (5-fold CV hoặc val) |
|---|---|---|---|---|---|---|---|
| Truyền thống (màu) | Hist HSV (8,8,8) + LogReg C=0.1 | 0.994 | [0.984; 1.000] | 0.995 | 2 | 0.985 (Bangla) | 0.991 ± 0.005 |
| Truyền thống (cạnh) | Cạnh Roberts + KNN k=1, Manhattan, ưu tiên điểm gần | 0.964 | [0.944; 0.982] | 0.968 | 12 | 0.885 (Sagor) | 0.955 ± 0.015 |
| Truyền thống (HOG) | HOG 64×128 + LogReg C=0.1 | 0.990 | [0.977; 1.000] | 0.992 | 3 | 0.985 (Bangla) | 0.986 ± 0.007 |
| Truyền thống (ghép) | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 1.000 | [1.000; 1.000] | 1.000 | 0 | 1.000 (Bangla) | 0.996 ± 0.003 |
| CNN hướng A | a_lenet (biến thể: a_lenet_s128_aug) | 0.977 | [0.959; 0.993] | 0.981 | 7 | 0.940 (Bangla) | 0.980 |
| CNN hướng A | a_dropout (biến thể: a_dropout_nodrop_aug) | 0.984 | [0.969; 0.997] | 0.987 | 5 | 0.955 (Bangla) | 0.974 |
| CNN hướng A | a_vgg16 (biến thể: a_vgg16_lr1e-2) | 0.984 | [0.968; 0.997] | 0.987 | 5 | 0.955 (Bangla) | 0.991 |
| CNN hướng B | b_mobilenetv3 (biến thể: b_mobilenetv3_lr1e-4) | 1.000 | [1.000; 1.000] | 1.000 | 0 | 1.000 (Bangla) | 1.000 |
| CNN hướng B | b_resnet50 (biến thể: b_resnet50_lr1e-4_noaug) | 0.997 | [0.989; 1.000] | 0.997 | 1 | 0.987 (Sabri) | 1.000 |

![Macro-F1 trên test kèm khoảng tin cậy](../results/figures/final_test_macro_f1.png)

**Mô hình tốt nhất của từng nhóm (chọn theo CV/val, kết quả trên test):**

- Truyền thống: **Hist H-S + HOG + Logistic Regression** (C = 100, chuẩn hóa từng phần): macro-F1 1.000, đúng 371/371 ảnh.
- CNN hướng A: **a_vgg16** (VGG16 đóng băng, lr 1e-2): macro-F1 0.984, sai 5 ảnh.
- CNN hướng B: **b_mobilenetv3** (MobileNetV3-Small fine-tune, lr 1e-4): macro-F1 1.000, đúng 371/371 ảnh. `b_resnet50` cũng đạt 1.000 trên val; khi hai mô hình bằng điểm, quy tắc có sẵn là lấy mô hình đứng trước trong danh sách, và `b_mobilenetv3` cũng là mô hình nhẹ hơn.

Hai cấu hình đúng toàn bộ tập test không phân biệt được với nhau. Khoảng tin cậy của các cấu hình từ 0.977 trở lên chồng lên nhau; chỉ kết luận được rằng cạnh Roberts + KNN (0.964, khoảng tin cậy tới 0.982) kém hơn nhóm dẫn đầu. Ba CNN hướng A (0.977 đến 0.984, sai 5 đến 7 ảnh) thấp hơn hai cấu hình đúng 371/371 ảnh, nhưng chưa phân biệt được với Hist HSV, HOG hay `b_resnet50`. Với 0/371 ảnh sai, cận trên 95% của tỉ lệ lỗi thật xấp xỉ 3/371 ≈ 0.8% (quy tắc ba). Điểm trên test bằng hoặc cao hơn điểm lúc chọn ở 6/9 cấu hình; 3 cấu hình còn lại giảm trong khoảng 1 đến 2 ảnh. Không thấy dấu hiệu quá khớp vào tập chọn siêu tham số.

**Phân tích lỗi.** Gộp trên 9 mô hình, có 25 ảnh test bị ít nhất một mô hình đoán sai.

| Thực tế | Đoán thành | Số lượt sai (cộng trên 9 mô hình) |
|---|---|---|
| Bangla Kola | Sagor Kola | 7 |
| Sagor Kola | Bangla Kola | 6 |
| Sagor Kola | Champa Kola | 5 |
| Sabri Kola | Sagor Kola | 4 |
| Sabri Kola | Bangla Kola | 4 |
| Bangla Kola | Champa Kola | 3 |
| Bangla Kola | Sabri Kola | 2 |
| Champa Kola | Bangla Kola | 2 |
| Champa Kola | Sagor Kola | 2 |

| Lớp | Số ảnh test | Ảnh bị ≥ 1 mô hình đoán sai | Diện tích quả TB (ảnh đúng hết) | Diện tích quả TB (ảnh bị sai) |
|---|---|---|---|---|
| Bangla Kola | 67 | 8 | 0.126 | 0.148 |
| Champa Kola | 149 | 3 | 0.167 | 0.126 |
| Sabri Kola | 77 | 3 | 0.054 | 0.079 |
| Sagor Kola | 78 | 11 | 0.234 | 0.172 |

![Ảnh test bị đoán sai](../results/figures/final_errors_all.png)

Lỗi tập trung ở hai lớp Sagor Kola và Bangla Kola: 11/78 ảnh Sagor và 8/67 ảnh Bangla bị ít nhất một mô hình đoán sai, và ba cặp nhầm nhiều nhất đều thuộc hai lớp này (Bangla thành Sagor 7 lượt, Sagor thành Bangla 6 lượt, Sagor thành Champa 5 lượt). Ảnh Sagor bị sai có quả nhỏ hơn trung bình của lớp (diện tích 0.172 so với 0.234). Ảnh bị nhiều mô hình đoán sai nhất (`Sabri_Kola_5.jpg`, 6/9 mô hình) là một quả Sabri to trên nền trắng, không giống ảnh Sabri điển hình (quả nhỏ, nền xanh nhạt). Cả hai quan sát khớp với thiên lệch theo kích thước quả và nền đã đo ở S2.

### 5.12 Demo

`app/app.py` (Gradio, chạy bằng `python app/app.py`) có 7 tab. (1) **Dự đoán**: tải ảnh, chụp webcam hoặc dán ảnh, chọn mô hình (`b_mobilenetv3`, bản X-b có thay nền, `a_lenet` bản 64 × 64 của bước 4-5, hoặc cấu hình truyền thống tốt nhất), nhận giống dự đoán, xác suất 4 lớp, thời gian dự đoán và thông tin giống. (2) **So sánh mô hình**: một ảnh qua cả 4 mô hình. (3) **Giải thích**: Grad-CAM [37] trên lớp tích chập cuối của CNN. Grad-CAM nằm ngoài bài giảng: nó tô sáng vùng ảnh ảnh hưởng nhiều nhất tới điểm của lớp được dự đoán, tính từ gradient của điểm đó theo bản đồ đặc trưng của lớp tích chập cuối. Lý do dùng: để người xem tự kiểm tra mô hình nhìn vào quả chuối hay nhìn vào nền, câu hỏi mà thí nghiệm S2 đặt ra. (4) **Thử độ bền**: áp đúng các phép của bộ kiểm tra khó (độ sáng, nhiễu, xoay, che, thay nền) lên một ảnh rồi so dự đoán trước và sau. (5) **Nhiều ảnh**: dự đoán hàng loạt, tải CSV. (6) **Đánh giá theo metric**: tính lại accuracy, precision, recall, F1 từng lớp, macro, weighted, ma trận nhầm lẫn và ảnh bị đoán sai trên val hoặc test, với ảnh gốc hoặc từng phép thử khó; kết quả trùng với số đã ghi ở mục 5.13 (nhánh G). (7) **Kết quả thực nghiệm**: xem các bảng và hình trong `results/`. Thông tin về giống trong `app/variety_info.json` chỉ ghi những gì có nguồn dẫn; chỗ chưa có nguồn thì để trống.

![Giao diện demo: tab Dự đoán](../results/figures/demo_screenshot.png)

![Giao diện demo: tab Giải thích (Grad-CAM)](../results/figures/demo_gradcam.png)

![Giao diện demo: tab Đánh giá theo metric](../results/figures/demo_metric.png)

### 5.13 Phần mở rộng: ba nhánh so sánh độc lập với pipeline gốc

Sau khi hoàn tất 30 thí nghiệm, đồ án thêm ba nhánh (mục 12 của kế hoạch). Mỗi nhánh chỉ đổi **một thứ** so với pipeline gốc và được so sánh độc lập với nhau và với pipeline gốc; các nhánh không chồng lên nhau.

| Nhánh | Thay đổi so với pipeline gốc | Giữ nguyên |
|---|---|---|
| **G**: gốc | (mốc so sánh: ảnh gốc resize 256×256; 4 cấu hình truyền thống ở mục 5.11 và 5 CNN với biến thể của bước 4-5) | - |
| **X**: xử lý dữ liệu | Thêm làm sạch, tiền xử lý và tăng cường dữ liệu do nhóm thiết kế | 9 cấu hình, siêu tham số, cách chia tập |
| **T**: bản Augmented của tác giả | Tập huấn luyện lấy từ bản "Augmented Banana Classification Dataset" (7413 ảnh) của tác giả bộ dữ liệu [1] | 9 cấu hình, siêu tham số |
| **B**: phương pháp của bài báo | Phương pháp phân loại lấy từ bài báo của Ergün [18] trên chính bộ dữ liệu này | Dữ liệu và cách chia tập |

**Cùng một tập chấm.** Mọi nhánh báo cáo trên 371 ảnh test gốc; mọi lựa chọn bên trong một nhánh chỉ dùng train và val.

**Biến thể CNN của các nhánh.** Các nhánh được chạy trước lưới L2. Nhánh X và nhánh T huấn luyện lại 5 CNN theo đúng công thức của bước 4-5 (ví dụ `a_dropout` có Dropout và có tăng cường, `a_vgg16` với learning rate 1e-3). Vì vậy nhánh G trong mục này cũng giữ biến thể của bước 4-5, để các nhánh chỉ khác nhau ở đúng một thứ. Hệ quả: với 4 CNN mà lưới L2 đổi biến thể, dòng của nhánh G ở đây không trùng bảng ở mục 5.11 (ví dụ `a_dropout`: 0.942 ở đây, 0.984 ở mục 5.11). Bốn cấu hình truyền thống và `b_mobilenetv3`, mô hình đại diện của các nhánh, giống hệt mục 5.11. Huấn luyện lại các nhánh X và T theo công thức mới cần nhiều giờ trên CPU nên nhóm chưa làm (mục 6.3).

**Bộ kiểm tra khó.** Hai cấu hình của nhánh G đã đúng 371/371 ảnh test gốc, nên điểm trên ảnh gốc không còn chỗ để phân biệt các nhánh. Mỗi mô hình được chấm thêm trên 6 phiên bản biến đổi của tập test: **nền hoán đổi** (quả chuối được ghép lên nền của một ảnh thuộc lớp khác, nền đó có được bằng cách xóa quả chuối khỏi ảnh bằng inpainting [15]), V×0.6, V×1.4, nhiễu Gauss σ = 10, xoay +30°, che 25%. Phép biến đổi áp lên ảnh thô, trước mọi bước tiền xử lý riêng của nhánh. **Điểm bền** là trung bình macro-F1 trên 6 phiên bản này. Các phép này là biến đổi tổng hợp; chúng không thay được một tập ảnh chụp thật ở bối cảnh khác.

![Bộ kiểm tra khó](../results/figures/E_stress_examples.png)

#### 5.13.1 Nhánh G trên bộ kiểm tra khó

Bảng của nhánh G nằm ở trang sau (`results/so_sanh_nhanh/G/table.md`). Macro-F1 trên ảnh gốc là 0.94 đến 1.00, nhưng điểm bền chỉ 0.49 đến 0.90, và thứ hạng thay đổi: `b_resnet50` (0.895) và `a_vgg16` (0.886) bền hơn `b_mobilenetv3` (0.875), dù `b_mobilenetv3` đúng 371/371 ảnh gốc. Phép **nền hoán đổi** làm mọi cấu hình tụt: HOG còn 0.145, cấu hình truyền thống tốt nhất còn 0.410, các CNN còn 0.66 đến 0.86. Đây là xác nhận thứ hai, bằng một phép đo khác, cho kết luận của S2: các mô hình dựa một phần vào nền ảnh.

| Nhóm | Mô hình | Macro-F1 val | Macro-F1 test | KTC 95% | Accuracy test | Số ảnh sai / 371 | Nền hoán đổi | V×0.6 | V×1.4 | Nhiễu σ=10 | Xoay +30° | Che 25% | Điểm bền |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Truyền thống (màu) | Hist HSV (8,8,8) + LogReg C=0.1 | 0.997 | 0.994 | [0.984; 1.000] | 0.995 | 2 | 0.726 | 0.304 | 0.673 | 0.086 | 0.983 | 0.150 | 0.487 |
| Truyền thống (cạnh) | Cạnh Roberts + KNN k=1, Manhattan, ưu tiên điểm gần | 0.957 | 0.964 | [0.944; 0.982] | 0.968 | 12 | 0.759 | 0.691 | 0.901 | 0.085 | 0.730 | 0.755 | 0.654 |
| Truyền thống (HOG) | HOG 64×128 + LogReg C=0.1 | 0.983 | 0.990 | [0.977; 1.000] | 0.992 | 3 | 0.145 | 0.987 | 0.776 | 0.484 | 0.505 | 0.805 | 0.617 |
| Truyền thống (ghép) | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 0.998 | 1.000 | [1.000; 1.000] | 1.000 | 0 | 0.410 | 0.997 | 0.856 | 0.172 | 0.972 | 0.959 | 0.728 |
| CNN hướng A | a_lenet | 0.973 | 0.978 | [0.960; 0.993] | 0.981 | 7 | 0.744 | 0.979 | 0.977 | 0.978 | 0.874 | 0.469 | 0.837 |
| CNN hướng A | a_dropout | 0.948 | 0.942 | [0.917; 0.965] | 0.943 | 21 | 0.855 | 0.864 | 0.932 | 0.940 | 0.925 | 0.100 | 0.769 |
| CNN hướng A | a_vgg16 | 0.990 | 0.986 | [0.971; 0.997] | 0.989 | 4 | 0.657 | 0.979 | 0.963 | 0.984 | 0.887 | 0.843 | 0.886 |
| CNN hướng B | b_mobilenetv3 | 1.000 | 1.000 | [1.000; 1.000] | 1.000 | 0 | 0.794 | 0.919 | 0.890 | 0.989 | 1.000 | 0.659 | 0.875 |
| CNN hướng B | b_resnet50 | 0.998 | 0.997 | [0.988; 1.000] | 0.997 | 1 | 0.792 | 0.916 | 0.966 | 0.990 | 0.993 | 0.714 | 0.895 |

#### 5.13.2 Nhánh X: xử lý dữ liệu do nhóm thiết kế

**Pipeline gốc xử lý dữ liệu tới đâu?** Chỉ resize ảnh về 256×256 và chuẩn hóa giá trị điểm ảnh bên trong mô hình. Không có bước làm sạch, không cân bằng trắng, không tách nền. Tăng cường ảnh chỉ bật lúc huấn luyện cho các CNN có tăng cường (`a_dropout`, hướng B); nhóm truyền thống không có. Nhánh X bổ sung cả ba phần: làm sạch, tiền xử lý, tăng cường, và chọn tổ hợp bằng số liệu trên val.

**X1: Làm sạch và kiểm tra dữ liệu** (`results/E1_xu_ly/table_cleaning.md`):

| Kiểm tra | Kết quả |
|---|---|
| File không đọc được | 0 |
| Ảnh không phải 256×256 (được resize khi đọc) | 2 |
| File trùng tuyệt đối (md5) | 0 |
| Ảnh train gần trùng (pHash, Hamming ≤ 2) với ảnh val hoặc test → loại khỏi train | 15 |
| Bản lặp gần trùng trong nội bộ train → giữ 1 ảnh mỗi nhóm, loại | 20 |
| Số ảnh train sau khi làm sạch | 1694 / 1729 |
| Độ nét (phương sai Laplacian): phân vị 5% / trung vị / phân vị 95% | 56 / 153 / 280 |
| Ảnh có độ nét dưới 1/4 trung vị (nghi mờ; giữ lại, chỉ liệt kê) | 18 |
| Mask của bước S1 lớn hơn mask mới từ 1.5 lần (mask cũ tràn ra nền) | 129 / 2471 (5.2%) |

Không có ảnh nào bị cả hai mô hình kiểm tra (truyền thống tốt nhất, embedding CNN) cùng đoán sai ngoài phần học, nên không có ảnh nghi sai nhãn. Bài báo mô tả dữ liệu [17] cho biết **mỗi quả chuối được chụp từ bốn mặt**. Điều này để lại dấu vết trong dữ liệu:

| Chỉ số | Đo được | Nếu ngẫu nhiên |
|---|---|---|
| Ảnh có láng giềng gần nhất cùng lớp (embedding MobileNetV3) mang số thứ tự cách ≤ 3 | 20.0% | 1.0% |
| … cách đúng 1 | 10.1% | 0.3% |

| Mô hình | 5-fold ngẫu nhiên phân tầng | 5-fold theo khối ảnh liên tiếp | Chênh |
|---|---|---|---|
| Hist HSV (8,8,8) + LogReg C=0.1 | 0.991 ± 0.005 | 0.922 ± 0.042 | +0.069 |
| HOG 64×128 + LogReg C=0.1 | 0.986 ± 0.007 | 0.933 ± 0.062 | +0.053 |
| Hist H-S + HOG + LogReg C=100 | 0.996 ± 0.003 | 0.973 ± 0.017 | +0.024 |
| Embedding MobileNetV3 (ImageNet) + LogReg | 0.995 ± 0.005 | 0.964 ± 0.025 | +0.031 |

*Kết luận X1.* Làm sạch chỉ loại 35/1729 ảnh train. Quan trọng hơn là phát hiện về cách chia tập: ảnh mang số thứ tự liền kề giống nhau gấp khoảng 20 lần mức ngẫu nhiên (20.0% so với 1.0%), và cross-validation chia theo khối ảnh liên tiếp cho macro-F1 thấp hơn chia ngẫu nhiên 0.024 đến 0.069. Ảnh của cùng một quả hoặc cùng một đợt chụp nằm ở cả train lẫn test khi chia ngẫu nhiên, nên mọi con số chấm bằng cách chia ngẫu nhiên (kể cả bảng ở mục 5.11) lạc quan hơn so với khi gặp quả chuối chưa từng thấy. pHash không bắt được hiện tượng này (mục 5.1) vì các mặt của một quả không giống nhau từng điểm ảnh.

**X2: Tiền xử lý.** Năm mức, áp dụng giống nhau cho ảnh train và ảnh cần dự đoán:

| Mức | Nội dung |
|---|---|
| Không xử lý | Chỉ resize (như pipeline gốc) |
| Cân bằng trắng theo nền | Chia ảnh cho mô hình nền bậc hai (màu giấy trắng ước lượng tại từng vị trí), khử sắc màu nguồn sáng và độ sáng không đều |
| Nền phẳng | Tách quả chuối bằng mask (mô hình nền bậc hai + Otsu), giữ nguyên màu quả, thay toàn bộ nền bằng một màu trắng |
| Cân bằng trắng + nền phẳng | Cả hai bước trên |
| Cân bằng trắng + nền phẳng + cắt theo quả | Thêm: cắt theo khung bao của quả, đệm thành hình vuông, resize |

Mask của bước S1 không dùng lại được: nó tràn ra nền ở 5.2% số ảnh (những ảnh có vệt sáng của đèn quanh quả). Nhánh X dùng mask mới: khớp một mặt bậc hai theo (x, y) cho màu nền rồi tách ngưỡng Otsu trên khoảng cách màu tới mặt đó.

**X3: Tăng cường dữ liệu (chỉ trên train).** Ba mức: không; hình học + quang học (lật, xoay bội số 90°, xoay ±15°, độ sáng ±15%, làm mờ, nhiễu muối tiêu; 2 bản mỗi ảnh, cùng loại phép với công thức của tác giả [17]); thêm **thay nền ngẫu nhiên** (ghép quả chuối lên nền của một ảnh train bất kỳ, để màu và kết cấu nền không còn đi kèm với nhãn).

![Nhánh X: các mức tiền xử lý và tăng cường](../results/figures/E1_preprocess_examples.png)

**X4: Chọn tổ hợp trên val.** Điểm chọn là trung bình macro-F1 trên val của 7 phép thử (ảnh gốc và 6 phép của bộ kiểm tra khó), lấy trung bình hai mô hình đại diện: TT = cấu hình truyền thống tốt nhất, CNN = embedding MobileNetV3 đóng băng + Logistic Regression. Sai số là độ lệch chuẩn bootstrap trên ảnh val. Hình dưới đây vẽ điểm chọn của từng tổ hợp; bảng số liệu của hình nằm ở cuối mục này.

![Nhánh X: điểm trên val theo tổ hợp xử lý dữ liệu](../results/figures/E1_selection.png)

Hai tổ hợp được chạy lại đủ pipeline:

- **X-a: nền phẳng + tăng cường hình học/quang học:** điểm chọn cao nhất (0.889 ± 0.006), phân biệt được với mọi tổ hợp khác.
- **X-b: không xử lý ảnh lúc suy luận, tăng cường có thay nền ngẫu nhiên:** tổ hợp tốt nhất trong nhóm chỉ can thiệp vào tập train (0.835 ± 0.006). Chạy cho 6 cấu hình đại diện.

*Kết luận X2-X4.*

- So với không xử lý (0.804), tách nền là thay đổi có tác dụng lớn nhất: nền phẳng không tăng cường đạt 0.878, có tăng cường 0.889. Phần tăng đến chủ yếu từ phép nền hoán đổi (từ 0.57 lên 0.95 đến 0.97, trung bình hai mô hình) và nhiễu.
- **Cân bằng trắng theo nền làm kết quả kém đi** (cân bằng trắng + nền phẳng: 0.843 so với nền phẳng: 0.878). Phép đo riêng cho thấy lý do: hệ số cân bằng trắng tính từ màu nền rồi nhân vào cả quả chuối, nên khi nền đổi thì màu quả cũng đổi theo.

| Tiền xử lý | Hist HSV + LogReg: val gốc | Hist HSV + LogReg: val nền hoán đổi | Sụt | Màu quả chuối lệch đi khi đổi nền (khoảng cách Lab trung bình) |
|---|---|---|---|---|
| Không xử lý | 0.997 | 0.718 | +0.278 | 0.0 |
| Nền phẳng (không cân bằng trắng) | 0.997 | 0.973 | +0.023 | 0.0 |
| Cân bằng trắng theo nền | 0.977 | 0.750 | +0.226 | 12.9 |
| Cân bằng trắng + nền phẳng | 0.983 | 0.632 | +0.351 | 12.9 |

- **Cắt theo quả không giúp** (0.804 đến 0.813): nó xóa thông tin kích thước quả và làm phép che 25% tệ hẳn (0.20 đến 0.30), vì ô đen bị coi là vật thể và khung cắt sai.
- Tăng cường hình học + quang học giúp ở 4/5 mức tiền xử lý (+0.009 đến +0.031); riêng với cân bằng trắng + nền phẳng thì giảm 0.006. Thay nền ngẫu nhiên nâng phép nền hoán đổi từ 0.57 lên 0.91 mà không cần tách nền lúc suy luận.

**Bảng số liệu của nhánh X.** Ba bảng ở các trang sau, theo thứ tự: (1) điểm chọn trên val của mọi tổ hợp ở bước X4, là số liệu của hình trên (`results/E1_xu_ly/table_selection.md`); (2) kết quả chạy lại pipeline của X-a với 9 cấu hình (`results/E1_xu_ly/pipeline/table.md`); (3) kết quả chạy lại pipeline của X-b với 6 cấu hình đại diện (`results/E1_xu_ly/pipeline_b/table.md`).

<!-- table-size: scriptsize -->

| Tiền xử lý | Tăng cường (train) | Số ảnh train | Ảnh gốc (TT / CNN) | Nền hoán đổi (TT / CNN) | V×0.6 (TT / CNN) | V×1.4 (TT / CNN) | Nhiễu σ=10 (TT / CNN) | Xoay +30° (TT / CNN) | Che 25% (TT / CNN) | TB 7 phép thử (TT) | TB 7 phép thử (CNN) | Điểm chọn | Kém tổ hợp đứng đầu (KTC 95%) | Phân biệt được với tổ hợp đứng đầu |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Không xử lý | Không tăng cường | 1694 | 1.000 / 0.993 | 0.354 / 0.788 | 0.995 / 0.955 | 0.900 / 0.906 | 0.190 / 0.930 | 0.970 / 0.961 | 0.947 / 0.372 | 0.765 | 0.843 | 0.804 ± 0.006 | 0.085 [+0.073; +0.098] | có |
| Không xử lý | Hình học + quang học | 5082 | 0.997 / 0.986 | 0.479 / 0.768 | 0.994 / 0.896 | 0.992 / 0.881 | 0.245 / 0.924 | 0.963 / 0.971 | 0.965 / 0.502 | 0.805 | 0.847 | 0.826 ± 0.006 | 0.064 [+0.052; +0.075] | có |
| Không xử lý | Hình học + quang học + thay nền ngẫu nhiên | 5082 | 0.998 / 0.987 | 0.859 / 0.960 | 0.988 / 0.952 | 0.945 / 0.916 | 0.141 / 0.945 | 0.932 / 0.954 | 0.834 / 0.284 | 0.814 | 0.857 | 0.835 ± 0.006 | 0.054 [+0.043; +0.065] | có |
| Cân bằng trắng theo nền | Không tăng cường | 1694 | 0.988 / 0.987 | 0.661 / 0.788 | 0.982 / 0.985 | 0.874 / 0.948 | 0.172 / 0.926 | 0.906 / 0.932 | 0.770 / 0.304 | 0.765 | 0.838 | 0.802 ± 0.007 | 0.088 [+0.074; +0.102] | có |
| Cân bằng trắng theo nền | Hình học + quang học | 5082 | 0.976 / 0.980 | 0.727 / 0.855 | 0.973 / 0.985 | 0.973 / 0.944 | 0.221 / 0.942 | 0.912 / 0.960 | 0.836 / 0.379 | 0.802 | 0.863 | 0.833 ± 0.006 | 0.056 [+0.045; +0.068] | có |
| Cân bằng trắng theo nền | Hình học + quang học + thay nền ngẫu nhiên | 5082 | 0.967 / 0.970 | 0.836 / 0.944 | 0.974 / 0.978 | 0.939 / 0.943 | 0.165 / 0.927 | 0.888 / 0.924 | 0.802 / 0.522 | 0.796 | 0.887 | 0.841 ± 0.007 | 0.048 [+0.036; +0.059] | có |
| Nền phẳng (không cân bằng trắng) | Không tăng cường | 1694 | 0.985 / 0.978 | 0.962 / 0.973 | 0.985 / 0.923 | 0.974 / 0.945 | 0.678 / 0.955 | 0.964 / 0.962 | 0.744 / 0.271 | 0.899 | 0.858 | 0.878 ± 0.006 | 0.011 [+0.003; +0.020] | có |
| Nền phẳng (không cân bằng trắng) | Hình học + quang học | 5082 | 0.984 / 0.971 | 0.933 / 0.974 | 0.988 / 0.930 | 0.982 / 0.949 | 0.633 / 0.955 | 0.965 / 0.967 | 0.822 / 0.398 | 0.901 | 0.878 | 0.889 ± 0.006 | - | - |
| Cân bằng trắng + nền phẳng | Không tăng cường | 1694 | 0.957 / 0.981 | 0.844 / 0.974 | 0.953 / 0.981 | 0.946 / 0.974 | 0.624 / 0.967 | 0.882 / 0.970 | 0.513 / 0.231 | 0.817 | 0.868 | 0.843 ± 0.006 | 0.047 [+0.037; +0.057] | có |
| Cân bằng trắng + nền phẳng | Hình học + quang học | 5082 | 0.963 / 0.965 | 0.758 / 0.952 | 0.961 / 0.965 | 0.936 / 0.961 | 0.505 / 0.948 | 0.911 / 0.961 | 0.540 / 0.394 | 0.796 | 0.878 | 0.837 ± 0.007 | 0.052 [+0.042; +0.061] | có |
| Cân bằng trắng + nền phẳng + cắt theo quả | Không tăng cường | 1694 | 0.950 / 0.977 | 0.759 / 0.968 | 0.956 / 0.977 | 0.938 / 0.983 | 0.635 / 0.974 | 0.788 / 0.952 | 0.289 / 0.113 | 0.759 | 0.849 | 0.804 ± 0.005 | 0.085 [+0.071; +0.099] | có |
| Cân bằng trắng + nền phẳng + cắt theo quả | Hình học + quang học | 5082 | 0.937 / 0.961 | 0.752 / 0.940 | 0.952 / 0.963 | 0.929 / 0.970 | 0.652 / 0.930 | 0.839 / 0.951 | 0.287 / 0.316 | 0.764 | 0.862 | 0.813 ± 0.007 | 0.077 [+0.063; +0.091] | có |

| Nhóm | Mô hình | Macro-F1 val | Macro-F1 test | KTC 95% | Accuracy test | Số ảnh sai / 371 | Nền hoán đổi | V×0.6 | V×1.4 | Nhiễu σ=10 | Xoay +30° | Che 25% | Điểm bền |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Truyền thống (màu) | Hist HSV (8,8,8) + LogReg C=0.1 | 0.990 | 0.993 | [0.981; 1.000] | 0.995 | 2 | 0.966 | 0.834 | 0.784 | 0.354 | 0.993 | 0.169 | 0.683 |
| Truyền thống (cạnh) | Cạnh Roberts + KNN k=1, Manhattan, ưu tiên điểm gần | 0.814 | 0.842 | [0.802; 0.878] | 0.849 | 56 | 0.838 | 0.799 | 0.820 | 0.792 | 0.686 | 0.381 | 0.719 |
| Truyền thống (HOG) | HOG 64×128 + LogReg C=0.1 | 0.836 | 0.828 | [0.790; 0.864] | 0.830 | 63 | 0.836 | 0.810 | 0.831 | 0.822 | 0.629 | 0.294 | 0.704 |
| Truyền thống (ghép) | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 0.984 | 0.982 | [0.965; 0.996] | 0.987 | 5 | 0.951 | 0.978 | 0.979 | 0.651 | 0.974 | 0.805 | 0.890 |
| CNN hướng A | a_lenet | 0.947 | 0.922 | [0.892; 0.950] | 0.930 | 26 | 0.925 | 0.861 | 0.846 | 0.922 | 0.797 | 0.317 | 0.778 |
| CNN hướng A | a_dropout | 0.979 | 0.959 | [0.936; 0.978] | 0.960 | 15 | 0.959 | 0.880 | 0.942 | 0.962 | 0.946 | 0.207 | 0.816 |
| CNN hướng A | a_vgg16 | 0.982 | 0.958 | [0.936; 0.977] | 0.957 | 16 | 0.951 | 0.933 | 0.954 | 0.964 | 0.926 | 0.413 | 0.857 |
| CNN hướng B | b_mobilenetv3 | 1.000 | 0.995 | [0.987; 1.000] | 0.995 | 2 | 0.995 | 0.943 | 0.915 | 0.988 | 0.998 | 0.450 | 0.881 |
| CNN hướng B | b_resnet50 | 0.987 | 0.997 | [0.989; 1.000] | 0.997 | 1 | 0.997 | 0.983 | 0.956 | 0.985 | 0.990 | 0.397 | 0.885 |

| Nhóm | Mô hình | Macro-F1 val | Macro-F1 test | KTC 95% | Accuracy test | Số ảnh sai / 371 | Nền hoán đổi | V×0.6 | V×1.4 | Nhiễu σ=10 | Xoay +30° | Che 25% | Điểm bền |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Truyền thống (màu) | Hist HSV (8,8,8) + LogReg C=0.1 | 0.980 | 0.988 | [0.974; 0.998] | 0.989 | 4 | 0.963 | 0.459 | 0.714 | 0.184 | 0.982 | 0.143 | 0.574 |
| Truyền thống (cạnh) | Cạnh Roberts + KNN k=1, Manhattan, ưu tiên điểm gần | 0.934 | 0.960 | [0.938; 0.979] | 0.962 | 14 | 0.799 | 0.691 | 0.892 | 0.179 | 0.708 | 0.617 | 0.648 |
| Truyền thống (HOG) | HOG 64×128 + LogReg C=0.1 | 0.946 | 0.953 | [0.931; 0.974] | 0.957 | 16 | 0.495 | 0.922 | 0.720 | 0.662 | 0.615 | 0.571 | 0.664 |
| Truyền thống (ghép) | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 0.998 | 0.984 | [0.969; 0.995] | 0.984 | 6 | 0.853 | 0.977 | 0.930 | 0.128 | 0.908 | 0.842 | 0.773 |
| CNN hướng A | a_vgg16 | 0.987 | 0.977 | [0.960; 0.991] | 0.978 | 8 | 0.907 | 0.960 | 0.953 | 0.965 | 0.943 | 0.516 | 0.874 |
| CNN hướng B | b_mobilenetv3 | 1.000 | 1.000 | [1.000; 1.000] | 1.000 | 0 | 0.975 | 0.954 | 0.935 | 0.995 | 1.000 | 0.441 | 0.883 |

*Kết luận nhánh X.*

- **X-a khử được sự phụ thuộc vào nền.** Sau khi tách nền, điểm ở cột "nền hoán đổi" xấp xỉ điểm trên ảnh gốc ở cả 9 cấu hình (`b_mobilenetv3`: 0.995 và 0.995; nhánh G: 1.000 và 0.794). Điểm bền trung bình tăng từ 0.750 lên 0.801.
- **Cái giá của X-a.** Điểm trên ảnh gốc giảm ở những mô hình trước đó dựa nhiều vào nền: HOG từ 0.990 xuống 0.828, cạnh từ 0.964 xuống 0.842, `a_lenet` từ 0.978 xuống 0.922, `a_vgg16` từ 0.986 xuống 0.958; trung bình 9 cấu hình từ 0.983 xuống 0.942. Các mô hình mạnh nhất gần như giữ nguyên (`b_resnet50` 0.997; `b_mobilenetv3` 0.995; Hist HSV 0.993). Phép che 25% là điểm yếu (0.17 đến 0.45 ở 8/9 cấu hình), vì ô đen làm hỏng bước phân đoạn.
- **X-b đạt gần bằng mà không cần xử lý ảnh lúc dự đoán.** Chỉ thêm ảnh train có nền thay ngẫu nhiên: `b_mobilenetv3` vẫn đúng 371/371 ảnh gốc và đạt 0.975 ở phép nền hoán đổi; Hist H-S + HOG đạt 0.984 và 0.853 (G: 1.000 và 0.410).
- **Xử lý nào là tối ưu?** Không tổ hợp nào tốt hơn ở mọi mặt, và trên ảnh gốc không bước xử lý nào cải thiện được pipeline gốc (nó đã đúng 371/371 ảnh). Nếu mục tiêu là mô hình nhìn quả chuối thay vì nền, thì với mô hình tốt nhất (`b_mobilenetv3`) X-b là lựa chọn cân bằng nhất: không mất điểm trên ảnh gốc, nền hoán đổi từ 0.794 lên 0.975, không phụ thuộc vào bước phân đoạn. Mô hình này được thêm vào demo.
- **S2 chạy lại với mask mới** cho cùng kết luận: chỉ vùng nền vẫn đạt 0.933 đến 0.983 với đặc trưng thủ công (`results/S2/table_mask_v2.md`).

#### 5.13.3 Nhánh T: bản Augmented của tác giả bộ dữ liệu

Bản Augmented là bản xuất từ Roboflow: mỗi ảnh gốc có đúng 3 file, gồm 1 bản gần như nguyên gốc và 2 bản tăng cường (lật, xoay bội số 90°, xoay nhỏ, đổi sáng ±15%, làm mờ, nhiễu trên tối đa 1.5% điểm ảnh, theo [17]). Tên file giữ tên ảnh gốc, nên ánh xạ được 7413/7413 file về ảnh gốc. Đồ án chạy pipeline theo hai cách:

- **T-kr (không rò rỉ):** train = 3 file của mỗi ảnh gốc thuộc tập train của G (5187 ảnh); val và test là ảnh gốc của G. So được trực tiếp với G.
- **T-tl (theo thông lệ):** gộp 7413 file rồi chia ngẫu nhiên phân tầng 70/15/15, không quan tâm ảnh gốc (5189 / 1112 / 1112). Đây là cách dùng trực tiếp nhất và là cách của bài báo [18].

T-kr, chấm trên test gốc và bộ kiểm tra khó (`results/E2_aug_tac_gia/khong_ro_ri/table.md`):

| Nhóm | Mô hình | Macro-F1 val | Macro-F1 test | KTC 95% | Accuracy test | Số ảnh sai / 371 | Nền hoán đổi | V×0.6 | V×1.4 | Nhiễu σ=10 | Xoay +30° | Che 25% | Điểm bền |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Truyền thống (màu) | Hist HSV (8,8,8) + LogReg C=0.1 | 0.993 | 0.997 | [0.989; 1.000] | 0.997 | 1 | 0.637 | 0.350 | 0.628 | 0.086 | 0.994 | 0.637 | 0.555 |
| Truyền thống (cạnh) | Cạnh Roberts + KNN k=1, Manhattan, ưu tiên điểm gần | 0.933 | 0.948 | [0.924; 0.969] | 0.951 | 18 | 0.825 | 0.659 | 0.890 | 0.340 | 0.736 | 0.682 | 0.689 |
| Truyền thống (HOG) | HOG 64×128 + LogReg C=0.1 | 0.950 | 0.972 | [0.952; 0.990] | 0.978 | 8 | 0.254 | 0.950 | 0.731 | 0.492 | 0.688 | 0.606 | 0.620 |
| Truyền thống (ghép) | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 0.993 | 0.989 | [0.976; 0.998] | 0.989 | 4 | 0.255 | 0.989 | 0.971 | 0.313 | 0.982 | 0.963 | 0.745 |
| CNN hướng A | a_lenet | 0.959 | 0.966 | [0.944; 0.986] | 0.973 | 10 | 0.616 | 0.693 | 0.962 | 0.964 | 0.944 | 0.501 | 0.780 |
| CNN hướng A | a_dropout | 0.982 | 0.963 | [0.941; 0.982] | 0.965 | 13 | 0.910 | 0.750 | 0.721 | 0.963 | 0.949 | 0.483 | 0.796 |
| CNN hướng A | a_vgg16 | 0.994 | 0.985 | [0.970; 0.997] | 0.987 | 5 | 0.807 | 0.979 | 0.959 | 0.982 | 0.942 | 0.762 | 0.905 |
| CNN hướng B | b_mobilenetv3 | 1.000 | 0.998 | [0.991; 1.000] | 0.997 | 1 | 0.867 | 0.954 | 0.904 | 0.993 | 1.000 | 0.736 | 0.909 |
| CNN hướng B | b_resnet50 | 1.000 | 0.997 | [0.989; 1.000] | 0.997 | 1 | 0.817 | 0.925 | 0.971 | 0.991 | 0.997 | 0.844 | 0.924 |

T-tl, chấm trên tập test của chính cách chia này (`results/E2_aug_tac_gia/thong_le/table.md`; không chạy `a_dropout` và `b_resnet50`):

| Nhóm | Mô hình | Macro-F1 val | Macro-F1 test | KTC 95% | Accuracy test | Số ảnh sai / 1112 |
|---|---|---|---|---|---|---|
| Truyền thống (màu) | Hist HSV (8,8,8) + LogReg C=0.1 | 0.980 | 0.991 | [0.984; 0.997] | 0.993 | 8 |
| Truyền thống (cạnh) | Cạnh Roberts + KNN k=1, Manhattan, ưu tiên điểm gần | 0.590 | 0.620 | [0.589; 0.650] | 0.640 | 400 |
| Truyền thống (HOG) | HOG 64×128 + LogReg C=0.1 | 0.817 | 0.847 | [0.825; 0.868] | 0.854 | 162 |
| Truyền thống (ghép) | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 0.978 | 0.976 | [0.966; 0.985] | 0.978 | 24 |
| CNN hướng A | a_lenet | 0.964 | 0.952 | [0.937; 0.965] | 0.960 | 44 |
| CNN hướng A | a_vgg16 | 0.971 | 0.967 | [0.956; 0.978] | 0.970 | 33 |
| CNN hướng B | b_mobilenetv3 | 0.999 | 0.995 | [0.990; 0.999] | 0.996 | 5 |

| Chỉ số | Giá trị |
|---|---|
| Số ảnh test | 1112 |
| Ảnh test có ít nhất 1 file cùng ảnh gốc trong train | 1008 (90.6%) |
| … có đúng 2 file cùng ảnh gốc trong train | 546 (49.1%) |
| Ảnh test không có file cùng ảnh gốc trong train | 104 |

| Mô hình | Accuracy (ảnh test có anh em trong train) | Số ảnh | Accuracy (ảnh test không có) | Số ảnh  |
|---|---|---|---|---|
| Hist HSV (8,8,8) + LogReg C=0.1 | 0.993 | 1008 | 0.990 | 104 |
| Cạnh Roberts + KNN k=1, Manhattan, ưu tiên điểm gần | 0.640 | 1008 | 0.644 | 104 |
| HOG 64×128 + LogReg C=0.1 | 0.859 | 1008 | 0.808 | 104 |
| Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 0.976 | 1008 | 1.000 | 104 |
| a_lenet | 0.959 | 1008 | 0.971 | 104 |
| a_vgg16 | 0.970 | 1008 | 0.971 | 104 |
| b_mobilenetv3 | 0.997 | 1008 | 0.981 | 104 |

*Kết luận.*

- **Trên ảnh gốc, bản Augmented của tác giả không cải thiện kết quả** so với G: trung bình 9 cấu hình 0.979 so với 0.983 (bảng ở mục 5.13.5). Các mô hình nhạy với hướng và vị trí giảm: HOG + LogReg từ 0.990 xuống 0.972, Hist H-S + HOG từ 1.000 xuống 0.989, `a_lenet` từ 0.978 xuống 0.966. Ảnh xoay 90° và lật thêm độ đa dạng mà các mô hình này không biểu diễn được, trong khi ảnh test gốc không bị xoay. `a_dropout` tăng (từ 0.942 lên 0.963), khớp N5. Hai mô hình hướng B gần như không đổi (chênh 1 ảnh).
- **Trên bộ kiểm tra khó, bản Augmented giúp một ít:** điểm bền trung bình 0.769 so với 0.750; các mô hình pretrained tăng 0.02 đến 0.03. Phần tăng đến đúng từ các phép có trong công thức tăng cường (HOG với xoay +30°: từ 0.505 lên 0.688); phép không có trong công thức thì không cải thiện (nền hoán đổi).
- **T-tl trái với suy đoán thông thường:** điểm của cách chia ngẫu nhiên không cao hơn mà thấp hơn T-kr ở phần lớn mô hình (HOG 0.847; `a_vgg16` 0.967), vì tập test của T-tl gồm cả ảnh đã xoay, lật, thêm nhiễu nên khó hơn tập test gốc. Hai con số không cùng thước đo. Mức rò rỉ phải đọc ở bảng tách nhóm: 90.6% ảnh test có file cùng ảnh gốc trong train; trên nhóm đó HOG đúng 0.859 so với 0.808 ở nhóm còn lại, `b_mobilenetv3` 0.997 so với 0.981, còn histogram màu gần như không chênh. Nhóm "không có" chỉ gồm 104 ảnh nên sai số lớn. Phép đo chặt hơn nằm ở nhánh B (5-fold có và không giữ nhóm).

#### 5.13.4 Nhánh B: phương pháp của bài báo trên chính bộ dữ liệu này

Hai bài báo:

- **Ferdaus và cộng sự (2025)** [17]: bài báo mô tả dữ liệu. Chuối được đặt trên giấy trắng dưới đèn LED trắng, mỗi quả chụp từ bốn mặt; ảnh được loại trùng, resize 256×256; bản Augmented gồm ảnh gốc và 2 bản tăng cường mỗi ảnh. Bài báo **không huấn luyện mô hình** và không công bố kết quả phân loại; phần xử lý dữ liệu của bài báo đã được kiểm chứng ở nhánh T.
- **Ergün (2025)** [18]: rút đặc trưng bằng Vision Transformer (ViT) pretrained rồi phân lớp bằng SVM; so với đặc trưng ResNet, SqueezeNet và các bộ phân lớp GBM, MLP, CNN. Dùng bản Augmented, ảnh 224×224, 5-fold cross-validation. Kết quả công bố tốt nhất trên BananaImageBD: ViT + SVM, accuracy 99.70%, F1 0.9965.

Cả hai bài báo đều không dùng YOLO. Đồ án chạy phương pháp của [18] theo hai hướng:

| Hướng | Bộ rút đặc trưng | Bộ phân lớp |
|---|---|---|
| **B1: trong phạm vi môn học (tới mức CNN)** | CNN pretrained ImageNet: ResNet50, MobileNetV3-Small, SqueezeNet 1.1 [20] (hai CNN đối chứng của bài báo là ResNet và SqueezeNet) | SVM (RBF và tuyến tính), Logistic Regression, KNN, MLP |
| **B2: đúng như bài báo** | ViT-B/16 [19] pretrained ImageNet (trọng số của torchvision [38]), vector 768 chiều của token phân lớp. ViT nằm ngoài nội dung môn học; hướng này chỉ để đối chiếu | SVM (RBF và tuyến tính), MLP, GBM |

Bài báo không nêu tên checkpoint ViT, kernel và siêu tham số của SVM, biến thể ResNet/SqueezeNet; các lựa chọn của đồ án ghi ở `src/exp_papers.py`. Bộ phân lớp "CNN" trên vector đặc trưng không được tái hiện vì bài báo không mô tả kiến trúc.

Ba giao thức chấm: (i) như bài báo: bản Augmented (7413 ảnh), 5-fold phân tầng; (ii) cùng dữ liệu nhưng giữ 3 file của cùng ảnh gốc trong một fold; (iii) giao thức của đồ án: học trên train+val gốc, chấm trên test gốc và bộ kiểm tra khó.

Giao thức (i) và (ii) (`results/E3_bai_bao/table_protocols.md`):

| Hướng | Bộ rút đặc trưng | Bộ phân lớp | Bài báo công bố: accuracy (%) | (i) Như bài báo: accuracy (%) | (i) Macro-F1 | (ii) Giữ nhóm theo ảnh gốc: accuracy (%) | (ii) Macro-F1 | Thổi phồng (i) − (ii), điểm % |
|---|---|---|---|---|---|---|---|---|
| B1 | ResNet50 (ImageNet), sau GAP, 2048 chiều | SVM (RBF, C=1) | 96.69 | 99.16 ± 0.15 | 0.9900 | 98.97 ± 0.38 | 0.9881 | +0.19 |
| B1 | ResNet50 (ImageNet), sau GAP, 2048 chiều | SVM tuyến tính (C=0.01) | - | 99.15 ± 0.16 | 0.9901 | 98.85 ± 0.33 | 0.9864 | +0.30 |
| B1 | ResNet50 (ImageNet), sau GAP, 2048 chiều | MLP (1 lớp ẩn 256) | 97.76 | 98.97 ± 0.28 | 0.9881 | 98.87 ± 0.20 | 0.9868 | +0.11 |
| B1 | ResNet50 (ImageNet), sau GAP, 2048 chiều | Logistic Regression | - | 99.12 ± 0.15 | 0.9894 | 98.96 ± 0.29 | 0.9876 | +0.16 |
| B1 | ResNet50 (ImageNet), sau GAP, 2048 chiều | KNN (k=5) | - | 93.96 ± 0.47 | 0.9356 | 93.05 ± 0.75 | 0.9258 | +0.90 |
| B1 | MobileNetV3-Small (ImageNet), sau GAP, 576 chiều | SVM (RBF, C=1) | - | 99.27 ± 0.21 | 0.9912 | 99.08 ± 0.31 | 0.9891 | +0.19 |
| B1 | MobileNetV3-Small (ImageNet), sau GAP, 576 chiều | SVM tuyến tính (C=0.01) | - | 98.80 ± 0.34 | 0.9858 | 98.60 ± 0.39 | 0.9836 | +0.20 |
| B1 | MobileNetV3-Small (ImageNet), sau GAP, 576 chiều | MLP (1 lớp ẩn 256) | - | 99.22 ± 0.11 | 0.9909 | 98.91 ± 0.32 | 0.9875 | +0.31 |
| B1 | MobileNetV3-Small (ImageNet), sau GAP, 576 chiều | Logistic Regression | - | 98.68 ± 0.22 | 0.9844 | 98.50 ± 0.36 | 0.9828 | +0.18 |
| B1 | MobileNetV3-Small (ImageNet), sau GAP, 576 chiều | KNN (k=5) | - | 96.07 ± 0.62 | 0.9572 | 95.55 ± 0.81 | 0.9516 | +0.53 |
| B1 | SqueezeNet 1.1 (ImageNet), sau GAP, 512 chiều | SVM (RBF, C=1) | 97.63 | 98.58 ± 0.42 | 0.9836 | 98.12 ± 0.29 | 0.9783 | +0.46 |
| B1 | SqueezeNet 1.1 (ImageNet), sau GAP, 512 chiều | SVM tuyến tính (C=0.01) | - | 98.03 ± 0.43 | 0.9772 | 97.65 ± 0.14 | 0.9726 | +0.38 |
| B1 | SqueezeNet 1.1 (ImageNet), sau GAP, 512 chiều | MLP (1 lớp ẩn 256) | 95.88 | 98.57 ± 0.20 | 0.9837 | 98.35 ± 0.24 | 0.9815 | +0.22 |
| B1 | SqueezeNet 1.1 (ImageNet), sau GAP, 512 chiều | Logistic Regression | - | 97.59 ± 0.41 | 0.9727 | 97.33 ± 0.40 | 0.9693 | +0.26 |
| B1 | SqueezeNet 1.1 (ImageNet), sau GAP, 512 chiều | KNN (k=5) | - | 91.73 ± 0.33 | 0.9079 | 91.61 ± 0.70 | 0.9064 | +0.12 |
| B2 | ViT-B/16 (ImageNet), token phân lớp, 768 chiều | SVM (RBF, C=1) | 99.70 | 99.49 ± 0.15 | 0.9937 | 99.20 ± 0.33 | 0.9905 | +0.28 |
| B2 | ViT-B/16 (ImageNet), token phân lớp, 768 chiều | SVM tuyến tính (C=0.01) | - | 99.41 ± 0.19 | 0.9929 | 99.12 ± 0.37 | 0.9895 | +0.28 |
| B2 | ViT-B/16 (ImageNet), token phân lớp, 768 chiều | MLP (1 lớp ẩn 256) | 99.29 | 99.50 ± 0.21 | 0.9942 | 99.03 ± 0.38 | 0.9886 | +0.47 |
| B2 | ViT-B/16 (ImageNet), token phân lớp, 768 chiều | GBM (HistGradientBoosting) | 97.39 | 97.71 ± 0.36 | 0.9734 | 97.14 ± 0.60 | 0.9666 | +0.57 |

![Nhánh B: 5-fold như bài báo so với 5-fold giữ nhóm theo ảnh gốc](../results/figures/E3_papers_protocols.png)

Giao thức (iii) (`results/E3_bai_bao/table_test.md`):

| Hướng | Bộ rút đặc trưng | Bộ phân lớp | Macro-F1 5-fold (train+val) | Macro-F1 test | KTC 95% | Số ảnh sai / 371 | Nền hoán đổi | V×0.6 | V×1.4 | Nhiễu σ=10 | Xoay +30° | Che 25% | Điểm bền |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B1 | ResNet50 (ImageNet) | SVM (RBF, C=1) | 0.993 ± 0.003 | 0.997 | [0.988; 1.000] | 1 | 0.824 | 0.961 | 0.928 | 0.901 | 0.964 | 0.087 | 0.778 |
| B1 | ResNet50 (ImageNet) | SVM tuyến tính (C=0.01) | 0.994 ± 0.002 | 0.997 | [0.989; 1.000] | 1 | 0.718 | 0.969 | 0.908 | 0.977 | 0.972 | 0.502 | 0.841 |
| B1 | ResNet50 (ImageNet) | MLP (1 lớp ẩn 256) | 0.990 ± 0.004 | 0.997 | [0.988; 1.000] | 1 | 0.849 | 0.966 | 0.938 | 0.979 | 0.968 | 0.534 | 0.873 |
| B1 | ResNet50 (ImageNet) | Logistic Regression | 0.995 ± 0.003 | 0.997 | [0.988; 1.000] | 1 | 0.744 | 0.988 | 0.897 | 0.986 | 0.983 | 0.513 | 0.852 |
| B1 | ResNet50 (ImageNet) | KNN (k=5) | 0.971 ± 0.008 | 0.982 | [0.966; 0.995] | 6 | 0.921 | 0.933 | 0.978 | 0.977 | 0.956 | 0.572 | 0.890 |
| B1 | MobileNetV3-Small (ImageNet) | SVM (RBF, C=1) | 0.994 ± 0.006 | 0.990 | [0.976; 1.000] | 3 | 0.805 | 0.984 | 0.898 | 0.945 | 0.946 | 0.130 | 0.785 |
| B1 | MobileNetV3-Small (ImageNet) | SVM tuyến tính (C=0.01) | 0.996 ± 0.003 | 0.993 | [0.982; 1.000] | 2 | 0.742 | 0.965 | 0.856 | 0.897 | 0.981 | 0.575 | 0.836 |
| B1 | MobileNetV3-Small (ImageNet) | MLP (1 lớp ẩn 256) | 0.994 ± 0.003 | 0.993 | [0.982; 1.000] | 2 | 0.831 | 0.974 | 0.905 | 0.966 | 0.952 | 0.451 | 0.846 |
| B1 | MobileNetV3-Small (ImageNet) | Logistic Regression | 0.995 ± 0.001 | 0.997 | [0.989; 1.000] | 1 | 0.746 | 0.969 | 0.847 | 0.933 | 0.964 | 0.367 | 0.805 |
| B1 | MobileNetV3-Small (ImageNet) | KNN (k=5) | 0.975 ± 0.008 | 0.973 | [0.953; 0.990] | 9 | 0.887 | 0.950 | 0.956 | 0.962 | 0.958 | 0.569 | 0.880 |
| B1 | SqueezeNet 1.1 (ImageNet) | SVM (RBF, C=1) | 0.990 ± 0.004 | 0.997 | [0.988; 1.000] | 1 | 0.680 | 0.861 | 0.885 | 0.279 | 0.984 | 0.087 | 0.629 |
| B1 | SqueezeNet 1.1 (ImageNet) | SVM tuyến tính (C=0.01) | 0.993 ± 0.003 | 0.997 | [0.988; 1.000] | 1 | 0.647 | 0.939 | 0.827 | 0.906 | 0.986 | 0.409 | 0.786 |
| B1 | SqueezeNet 1.1 (ImageNet) | MLP (1 lớp ẩn 256) | 0.994 ± 0.005 | 0.997 | [0.988; 1.000] | 1 | 0.727 | 0.942 | 0.880 | 0.816 | 0.980 | 0.553 | 0.816 |
| B1 | SqueezeNet 1.1 (ImageNet) | Logistic Regression | 0.995 ± 0.003 | 0.997 | [0.988; 1.000] | 1 | 0.637 | 0.932 | 0.852 | 0.783 | 0.975 | 0.428 | 0.768 |
| B1 | SqueezeNet 1.1 (ImageNet) | KNN (k=5) | 0.962 ± 0.006 | 0.979 | [0.962; 0.992] | 8 | 0.713 | 0.939 | 0.923 | 0.835 | 0.921 | 0.405 | 0.789 |
| B2 | ViT-B/16 (ImageNet) | SVM (RBF, C=1) | 0.994 ± 0.004 | 0.997 | [0.989; 1.000] | 1 | 0.857 | 0.990 | 0.978 | 0.986 | 0.978 | 0.728 | 0.919 |
| B2 | ViT-B/16 (ImageNet) | SVM tuyến tính (C=0.01) | 0.996 ± 0.004 | 1.000 | [1.000; 1.000] | 0 | 0.827 | 0.994 | 0.977 | 0.990 | 0.983 | 0.854 | 0.937 |
| B2 | ViT-B/16 (ImageNet) | MLP (1 lớp ẩn 256) | 0.995 ± 0.004 | 0.994 | [0.984; 1.000] | 2 | 0.864 | 0.988 | 0.958 | 0.988 | 0.981 | 0.751 | 0.922 |
| B2 | ViT-B/16 (ImageNet) | GBM (HistGradientBoosting) | 0.975 ± 0.005 | 0.972 | [0.952; 0.988] | 9 | 0.849 | 0.958 | 0.942 | 0.939 | 0.943 | 0.658 | 0.881 |

*Kết luận.*

- **Tái hiện được kết quả chính của bài báo:** ViT + SVM đạt 99.49 ± 0.15% theo giao thức (i); bài báo công bố 99.70%. Thứ hạng bộ phân lớp trên đặc trưng ViT cũng khớp: SVM ≈ MLP > GBM.
- **Không tái hiện được khoảng cách lớn giữa ViT và CNN.** Bài báo công bố ViT + SVM hơn ResNet + SVM 3.01 điểm phần trăm; đo được chỉ 0.22 đến 0.90 điểm (ResNet50 + SVM 99.16%, MobileNetV3 + SVM 99.27%, SqueezeNet + SVM 98.58%). CNN pretrained làm bộ rút đặc trưng, một kỹ thuật trong phạm vi môn học, gần như đạt cùng mức với ViT trên giao thức này.
- **Giao thức của bài báo có rò rỉ, mức thổi phồng nhỏ nhưng nhất quán:** (i) cao hơn (ii) ở cả 19/19 tổ hợp, từ +0.11 đến +0.90 điểm phần trăm (ViT + SVM: từ 99.49 xuống 99.20). Từng tổ hợp riêng lẻ thì chênh lệch xấp xỉ độ lệch chuẩn giữa các fold; dấu nhất quán ở 19/19 tổ hợp mới là bằng chứng. KNN bị thổi phồng nhiều nhất (+0.90), khớp D1.
- **Theo giao thức của đồ án:** trên ảnh gốc, phương pháp của bài báo ngang pipeline gốc (ViT + SVM RBF sai 1/371 ảnh; ViT + SVM tuyến tính đúng 371/371; nhánh G có hai cấu hình đúng 371/371). Trên bộ kiểm tra khó, đặc trưng ViT bền hơn mọi cấu hình của nhánh G: điểm bền 0.919 đến 0.937 so với cao nhất 0.895, dù ViT không được fine-tune. Đổi lại, ViT-B/16 có khoảng 86 triệu tham số và rút đặc trưng chậm hơn MobileNetV3 khoảng 23 lần trên CPU (105.7 ms so với 4.5 ms mỗi ảnh).
- **Hướng B1 ngang ViT trên ảnh gốc nhưng kém bền hơn:** macro-F1 test 0.990 đến 0.997 với SVM, LogReg, MLP; điểm bền 0.63 đến 0.89. So với fine-tune cùng mạng ở nhánh G: MobileNetV3 đóng băng + SVM tuyến tính 0.836, MobileNetV3 fine-tune có tăng cường 0.875.
- **Ngoài dự đoán:** SVM kernel RBF sập khi ảnh bị che 25% trên đặc trưng CNN (0.087 đến 0.130), còn SVM tuyến tính giữ 0.41 đến 0.58. Với ảnh lệch xa phân bố huấn luyện, giá trị kernel RBF tới mọi vector hỗ trợ đều gần 0, nên mọi ảnh rơi vào cùng một lớp.

#### 5.13.5 So sánh bốn nhánh

Từng cấu hình qua các nhánh dữ liệu (`results/so_sanh_nhanh/table_models.md`; X-b chỉ có 6 cấu hình):

| Cấu hình | G: macro-F1 test | G: số ảnh sai | G: điểm bền | X-a: macro-F1 test | X-a: số ảnh sai | X-a: điểm bền | X-b: macro-F1 test | X-b: số ảnh sai | X-b: điểm bền | T: macro-F1 test | T: số ảnh sai | T: điểm bền |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hist HSV + LogReg | 0.994 | 2 | 0.487 | 0.993 | 2 | 0.683 | 0.988 | 4 | 0.574 | 0.997 | 1 | 0.555 |
| Cạnh Roberts + KNN | 0.964 | 12 | 0.654 | 0.842 | 56 | 0.719 | 0.960 | 14 | 0.648 | 0.948 | 18 | 0.689 |
| HOG + LogReg | 0.990 | 3 | 0.617 | 0.828 | 63 | 0.704 | 0.953 | 16 | 0.664 | 0.972 | 8 | 0.620 |
| Hist H-S + HOG + LogReg | 1.000 | 0 | 0.728 | 0.982 | 5 | 0.890 | 0.984 | 6 | 0.773 | 0.989 | 4 | 0.745 |
| a_lenet | 0.978 | 7 | 0.837 | 0.922 | 26 | 0.778 | - | - | - | 0.966 | 10 | 0.780 |
| a_dropout | 0.942 | 21 | 0.769 | 0.959 | 15 | 0.816 | - | - | - | 0.963 | 13 | 0.796 |
| a_vgg16 | 0.986 | 4 | 0.886 | 0.958 | 16 | 0.857 | 0.977 | 8 | 0.874 | 0.985 | 5 | 0.905 |
| b_mobilenetv3 | 1.000 | 0 | 0.875 | 0.995 | 2 | 0.881 | 1.000 | 0 | 0.883 | 0.998 | 1 | 0.909 |
| b_resnet50 | 0.997 | 1 | 0.895 | 0.997 | 1 | 0.885 | - | - | - | 0.997 | 1 | 0.924 |
| **Trung bình 9 cấu hình** | **0.983** | **5.6** | **0.750** | **0.942** | **20.7** | **0.801** | - | - | - | **0.979** | **6.8** | **0.769** |
| **Trung bình 6 cấu hình có ở mọi nhánh** | **0.989** | **3.5** | **0.708** | **0.933** | **24.0** | **0.789** | **0.977** | **8.0** | **0.736** | **0.981** | **6.2** | **0.737** |

![So sánh các nhánh dữ liệu trên 9 cấu hình](../results/figures/E_compare_arms.png)

Cấu hình đại diện của mỗi nhánh, chọn theo điểm lúc phát triển (`results/so_sanh_nhanh/table_arms.md`, `results/so_sanh_nhanh/table_stress.md`):

| Nhánh | Cấu hình đại diện | Điểm lúc chọn | Macro-F1 test | KTC 95% | Số ảnh sai / 371 | Điểm bền |
|---|---|---|---|---|---|---|
| G: pipeline gốc | b_mobilenetv3 | 1.000 (macro-F1 trên val) | 1.000 | [1.000; 1.000] | 0 | 0.875 |
| X-a: xử lý dữ liệu, tiền xử lý lúc suy luận | b_mobilenetv3 | 1.000 (macro-F1 trên val) | 0.995 | [0.987; 1.000] | 2 | 0.881 |
| X-b: xử lý dữ liệu, tăng cường có thay nền | b_mobilenetv3 | 1.000 (macro-F1 trên val) | 1.000 | [1.000; 1.000] | 0 | 0.883 |
| T: Augmented của tác giả (không rò rỉ) | b_mobilenetv3 | 1.000 (macro-F1 trên val) | 0.998 | [0.991; 1.000] | 1 | 0.909 |
| B1: bài báo, trong phạm vi môn học (CNN + bộ phân lớp) | MobileNetV3-Small + SVM tuyến tính | 0.996 (5-fold trên train+val) | 0.993 | [0.982; 1.000] | 2 | 0.836 |
| B2: bài báo, đúng phương pháp (ViT + SVM) | ViT-B/16 + SVM | 0.994 (5-fold trên train+val) | 0.997 | [0.989; 1.000] | 1 | 0.919 |

| Nhánh | Cấu hình đại diện | Ảnh gốc | Nền hoán đổi | V×0.6 | V×1.4 | Nhiễu σ=10 | Xoay +30° | Che 25% | Điểm bền |
|---|---|---|---|---|---|---|---|---|---|
| G: pipeline gốc | b_mobilenetv3 | 1.000 | 0.794 | 0.919 | 0.890 | 0.989 | 1.000 | 0.659 | 0.875 |
| X-a: xử lý dữ liệu, tiền xử lý lúc suy luận | b_mobilenetv3 | 0.995 | 0.995 | 0.943 | 0.915 | 0.988 | 0.998 | 0.450 | 0.881 |
| X-b: xử lý dữ liệu, tăng cường có thay nền | b_mobilenetv3 | 1.000 | 0.975 | 0.954 | 0.935 | 0.995 | 1.000 | 0.441 | 0.883 |
| T: Augmented của tác giả (không rò rỉ) | b_mobilenetv3 | 0.998 | 0.867 | 0.954 | 0.904 | 0.993 | 1.000 | 0.736 | 0.909 |
| B1: bài báo, trong phạm vi môn học (CNN + bộ phân lớp) | MobileNetV3-Small + SVM tuyến tính | 0.993 | 0.742 | 0.965 | 0.856 | 0.897 | 0.981 | 0.575 | 0.836 |
| B2: bài báo, đúng phương pháp (ViT + SVM) | ViT-B/16 + SVM | 0.997 | 0.857 | 0.990 | 0.978 | 0.986 | 0.978 | 0.728 | 0.919 |

![Cấu hình đại diện của mỗi nhánh theo từng phép thử](../results/figures/E_compare_stress.png)

Phép che 25% tách theo mức quả chuối bị che (`results/so_sanh_nhanh/table_occlusion_split.md`):

| Nhánh | Cấu hình | Quả bị che ≥ 90% (40 ảnh) | Quả bị che 30-90% (286 ảnh) | Quả bị che < 30% (45 ảnh) |
|---|---|---|---|---|
| G | b_mobilenetv3 | 0.175 | 0.699 | 0.911 |
| G | Hist H-S + HOG + LogReg | 0.950 | 0.965 | 0.978 |
| X-a | b_mobilenetv3 | 0.125 | 0.451 | 0.667 |
| X-a | Hist H-S + HOG + LogReg | 0.750 | 0.850 | 0.844 |
| X-b | b_mobilenetv3 | 0.125 | 0.448 | 0.822 |
| X-b | Hist H-S + HOG + LogReg | 0.975 | 0.815 | 0.933 |
| T | b_mobilenetv3 | 0.550 | 0.717 | 1.000 |
| T | Hist H-S + HOG + LogReg | 0.975 | 0.962 | 1.000 |

*Kết luận chung của phần mở rộng.*

1. **Trên ảnh gốc, không nhánh nào hơn pipeline gốc.** Cấu hình đại diện của cả sáu dòng sai từ 0 đến 2 ảnh trên 371; khoảng tin cậy chồng lên nhau. Pipeline gốc đã ở mức trần của tập test này.
2. **Khác biệt nằm ở bộ kiểm tra khó, và mỗi nhánh mạnh ở một chỗ khác nhau.** Nhánh X gần như xóa được sự phụ thuộc vào nền (nền hoán đổi 0.975 đến 0.995 so với 0.794 của G). Nhánh T tăng độ bền đều hơn ở các phép có trong công thức tăng cường của tác giả (điểm bền 0.909). Nhánh B2 (ViT + SVM) có điểm bền cao nhất (0.919) mà không cần huấn luyện mạng, đổi lại mô hình nặng và nằm ngoài môn học. Nhánh B1 (CNN đóng băng + SVM) kém bền nhất (0.836).
3. **Điểm bền trung bình che mất sự đánh đổi.** X-a và X-b có điểm bền (0.881; 0.883) chỉ nhỉnh hơn G (0.875) vì phần được ở nền hoán đổi bị trừ đi ở phép che 25% (0.44 đến 0.45 so với 0.66). Một phần lợi thế của pipeline gốc ở phép che đến từ nền: ở 40 ảnh mà quả bị che gần hết, cấu hình truyền thống của nhánh G vẫn đúng 0.950 vì nhận ra Sabri Kola từ nền; với `b_mobilenetv3` thì chưa tách được nguyên nhân.
4. **Về dữ liệu tăng cường:** tăng cường chỉ có ích khi (a) áp dụng sau khi chia tập và (b) nhắm đúng loại biến đổi cần bền. Bản Augmented của tác giả không có phép nào liên quan tới nền nên không giảm được thiên lệch nền; phép thay nền ngẫu nhiên của nhánh X thì có.
5. **Về các con số đã công bố:** kết quả 99.70% của bài báo tái hiện được (99.49%) nhưng lạc quan khoảng 0.3 điểm do rò rỉ trong cách chia fold; và giống mọi kết quả chia ngẫu nhiên trên bộ dữ liệu này, nó còn chịu hai nguồn lạc quan mà đồ án đo được: thiên lệch nền (S2) và ảnh của cùng một quả nằm ở cả hai phía (X1).

### 5.14 Những thực nghiệm khác với tài liệu tham khảo

Bài báo đã công bố trên bộ dữ liệu này [18] báo cáo một con số accuracy theo 5-fold cross-validation trên bản Augmented. So với tài liệu tham khảo, đồ án có các thực nghiệm sau do nhóm tự thiết kế:

| Thực nghiệm | Tài liệu tham khảo | Đồ án |
|---|---|---|
| Cách chia dữ liệu | Chia fold ngẫu nhiên trên bản Augmented, ảnh gốc và bản tăng cường của nó có thể nằm ở hai phía [18] | Chia trên ảnh gốc trước, chỉ tăng cường phần huấn luyện. Đo được mức thổi phồng của cách chia trong bài báo (mục 5.4, 5.13.4) |
| Phương pháp so sánh | ViT, ResNet, SqueezeNet kết hợp SVM, GBM, MLP [18] | Thêm toàn bộ đặc trưng thủ công (màu, cạnh, HOG), KNN, bộ phân lớp tuyến tính và CNN huấn luyện từ đầu, fine-tune (mục 5.5 đến 5.8) |
| Kiểm chứng tính chất của phương pháp | Không có | 30 thí nghiệm theo kiểu dự đoán rồi kiểm chứng (mục 5.4 đến 5.10) |
| Mô hình dựa vào quả hay vào nền | Không có | Thí nghiệm S2 và phép nền hoán đổi của bộ kiểm tra khó (mục 5.10, 5.13) |
| Độ bền khi ảnh thay đổi | Không có | Bộ kiểm tra khó gồm 6 phép biến đổi trên tập test (mục 5.13) |
| Ảnh của cùng một quả ở cả train và test | Không đề cập | Đo bằng cross-validation chia theo khối ảnh liên tiếp (mục 5.13.2) |
| Chương trình demo | Không có | Giao diện 7 tab, có Grad-CAM và tính lại các độ đo (mục 5.12) |
| Cách chọn cấu hình | Không nêu kernel và siêu tham số của SVM, không nêu cách chọn [18] | Lưới đầy đủ 2280 cấu hình truyền thống và lưới giai thừa của từng CNN, mỗi lựa chọn so với mọi phương án thay thế; đo mức lạc quan nếu chọn theo tập test (mục 5.15) |
| Phiên bản dữ liệu | Không so sánh hai phiên bản của bộ dữ liệu | Đo việc thêm 41 ảnh chỉ có ở Version 1 (thí nghiệm D2, mục 5.4) |

### 5.15 Lưới đầy đủ: mọi lựa chọn đều so với mọi phương án thay thế

Các thí nghiệm ở mục 5.4 đến 5.10 đổi từng yếu tố một và giữ các yếu tố khác ở giá trị mặc định. Ví dụ P1 chỉ đổi k với độ đo Euclidean, C5 chỉ đổi cách ghép với k = 5 và C mặc định, bước chốt ở mục 5.7 chỉ quét 8 bộ đặc trưng. Cách đó cho biết một yếu tố có tác dụng gì, nhưng chưa chứng minh được hai điều:

1. Cấu hình đã chốt có phải tốt nhất trong mọi tổ hợp hay không.
2. Kết luận về một yếu tố có còn đúng khi các yếu tố khác đổi hay không.

Mục này bổ sung lưới đầy đủ (full factorial): mỗi mức của một yếu tố được chạy với mọi mức của các yếu tố còn lại. Nhờ vậy mỗi câu "vì sao chọn A mà không chọn B" trong đồ án có một bảng số liệu trả lời.

#### 5.15.1 Thiết kế

| Lưới | Câu hỏi | Các yếu tố và các mức | Số cấu hình | Chấm bằng |
|---|---|---|---|---|
| L1 | Trong mọi tổ hợp của hướng truyền thống, tổ hợp nào tốt nhất? Cấu hình đã chốt đứng thứ mấy? | Đặc trưng: 11 đặc trưng đơn (6 đặc trưng màu, 4 toán tử cạnh, HOG) và 30 cặp ghép (6 màu × 5 hình dạng). Bộ phân lớp: KNN, LogReg, Linear SVM. KNN: k ∈ {1, 3, 5, 7, 9} × chuẩn hóa và độ đo (z-score + Euclidean, z-score + Manhattan, vector đơn vị + Euclidean, Hellinger) × cách bình chọn (số đông, ưu tiên điểm gần). LogReg: C ∈ {0.01, 0.1, 1, 10, 100}. Linear SVM: C ∈ {0.001, 0.01, 0.1, 1, 10}. Cặp ghép: mọi cấu hình chạy với cả hai cách ghép (z-score chung, chuẩn hóa từng phần) | 2280 | 5-fold CV trên train+val |
| L3 | Vì sao chọn cấu hình theo cross-validation mà không theo tập test? | 2280 cấu hình của L1, mỗi cấu hình học lại trên train+val rồi chấm trên test | 2280 | test (chỉ để kiểm chứng quy trình) |
| L2 | Với từng CNN, tổ hợp cấu hình huấn luyện nào tốt nhất? | Kích thước ảnh vào, Dropout, tăng cường ảnh, learning rate (chi tiết ở mục 5.15.6) | 24 | val |

Ghi chú về L1: vector đơn vị và Hellinger chỉ chạy cho đặc trưng đơn, và Hellinger chỉ áp dụng cho đặc trưng dạng histogram (Hist RGB, Hist HSV, Hist H-S, HOG). Vì vậy mỗi đặc trưng đơn có 40 hoặc 50 cấu hình, mỗi cặp ghép có 60 cấu hình, tổng cộng 4 × 50 + 7 × 40 + 30 × 60 = 2280. Code ở `src/exp_grid.py`, số liệu thô của từng cấu hình ở `results/L1/metrics.json`.

Quy tắc đọc kết quả giữ như mục 4.7: A chỉ được coi là hơn B khi chênh lệch lớn hơn độ lệch chuẩn giữa các fold. Cấu hình đã chốt chỉ bị thay nếu lưới tìm ra cấu hình hơn nó quá một độ lệch chuẩn.

#### 5.15.2 L1: cấu hình đã chốt so với 2279 cấu hình còn lại

**Vị trí của cấu hình đã chốt.**

| Hạng (CV) | Đặc trưng | Bộ phân lớp | Cấu hình | Số chiều | Macro-F1 (5-fold CV) | Accuracy (CV) | Ghi chú |
|---|---|---|---|---|---|---|---|
| 1 | Hist H-S + HOG | LogReg | C=100, chuẩn hóa từng phần | 3844 | 0.996 ± 0.003 | 0.9967 | cấu hình đã chốt ở bước 3 |
| 2 | Hist H-S + HOG | Linear SVM | C=1, chuẩn hóa từng phần | 3844 | 0.996 ± 0.003 | 0.9967 |  |
| 3 | Hist HSV + HOG | LogReg | C=10, chuẩn hóa từng phần | 4292 | 0.996 ± 0.003 | 0.9967 |  |
| 4 | Hist HSV + HOG | LogReg | C=100, chuẩn hóa từng phần | 4292 | 0.996 ± 0.003 | 0.9967 |  |
| 5 | Hist H-S + HOG | Linear SVM | C=10, chuẩn hóa từng phần | 3844 | 0.996 ± 0.003 | 0.9962 |  |
| 6 | Hist HSV + HOG | Linear SVM | C=1, chuẩn hóa từng phần | 4292 | 0.996 ± 0.004 | 0.9962 |  |
| 7 | Hist HSV + HOG | Linear SVM | C=10, chuẩn hóa từng phần | 4292 | 0.995 ± 0.003 | 0.9957 |  |
| 8 | Hist H-S + HOG | LogReg | C=10, chuẩn hóa từng phần | 3844 | 0.995 ± 0.004 | 0.9957 |  |
| 9 | CCV + HOG | Linear SVM | C=10, chuẩn hóa từng phần | 3908 | 0.995 ± 0.002 | 0.9957 |  |
| 10 | CCV + HOG | LogReg | C=100, chuẩn hóa từng phần | 3908 | 0.994 ± 0.003 | 0.9952 |  |
| 11 | Hist RGB + HOG | Linear SVM | C=10, chuẩn hóa từng phần | 3876 | 0.994 ± 0.002 | 0.9952 |  |
| 12 | Hist HSV + HOG | LogReg | C=0.1, z-score chung | 4292 | 0.994 ± 0.003 | 0.9948 |  |
| 13 | Hist RGB + HOG | LogReg | C=100, chuẩn hóa từng phần | 3876 | 0.994 ± 0.005 | 0.9943 |  |
| 14 | Hist RGB + HOG | LogReg | C=10, chuẩn hóa từng phần | 3876 | 0.994 ± 0.003 | 0.9943 |  |
| 15 | Hist HSV + HOG | Linear SVM | C=0.1, chuẩn hóa từng phần | 4292 | 0.993 ± 0.004 | 0.9943 |  |

Cấu hình nhóm chốt ở mục 5.7 (Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần) đứng **hạng 1 trên 2280 cấu hình**, với macro-F1 0.9964 ± 0.0031. Lưới không tìm ra cấu hình nào tốt hơn, nên cấu hình đã chốt được giữ nguyên.

Lưới cũng cho thấy đây không phải cấu hình duy nhất ở mức này: 17 cấu hình, kể cả chính nó, nằm trong một độ lệch chuẩn của cấu hình đứng đầu (`results/L1/summary.json`). Cả 15 cấu hình đầu bảng có chung ba đặc điểm: đặc trưng là một histogram màu hoặc CCV ghép với HOG, bộ phân lớp là tuyến tính (8 LogReg, 7 Linear SVM), và 14/15 dùng chuẩn hóa từng phần. Theo quy tắc ở trên, các cấu hình này chưa đủ cơ sở để phân biệt với nhau. Trong nhóm đó, nhóm giữ Hist H-S + HOG + LogReg vì ba lý do:

- Điểm CV cao nhất.
- Hist H-S bền với thay đổi độ sáng hơn Hist HSV (thí nghiệm M2) và ít chiều hơn (3844 so với 4292 chiều sau khi ghép).
- Logistic Regression cho ra vector xác suất mà phát biểu bài toán yêu cầu (mục 3.2), còn Linear SVM thì không.

**Đặc trưng đơn: vì sao không dùng riêng màu, riêng cạnh hay riêng HOG.**

| Họ | Đặc trưng | Số chiều | Số cấu hình | KNN | LogReg | Linear SVM |
|---|---|---|---|---|---|---|
| màu | Hist HSV | 512 | 50 | 0.987 ± 0.006 | 0.991 ± 0.005 | 0.990 ± 0.004 |
| màu | Hist H-S | 64 | 50 | 0.986 ± 0.004 | 0.985 ± 0.008 | 0.973 ± 0.004 |
| HOG | HOG | 3780 | 50 | 0.983 ± 0.004 | 0.986 ± 0.007 | 0.983 ± 0.003 |
| màu | Hist RGB | 96 | 50 | 0.985 ± 0.006 | 0.976 ± 0.014 | 0.974 ± 0.013 |
| màu | Moment màu | 9 | 40 | 0.978 ± 0.004 | 0.911 ± 0.010 | 0.877 ± 0.010 |
| màu | CCV | 128 | 40 | 0.967 ± 0.014 | 0.975 ± 0.006 | 0.967 ± 0.010 |
| màu | Màu chủ đạo | 12 | 40 | 0.960 ± 0.008 | 0.909 ± 0.006 | 0.869 ± 0.017 |
| cạnh | Cạnh Roberts | 512 | 40 | 0.955 ± 0.015 | 0.931 ± 0.008 | 0.925 ± 0.014 |
| cạnh | Cạnh Prewitt | 512 | 40 | 0.953 ± 0.012 | 0.892 ± 0.008 | 0.884 ± 0.014 |
| cạnh | Cạnh Sobel | 512 | 40 | 0.952 ± 0.014 | 0.894 ± 0.008 | 0.883 ± 0.014 |
| cạnh | Cạnh Laplacian | 512 | 40 | 0.941 ± 0.014 | 0.916 ± 0.016 | 0.909 ± 0.013 |

- Đặc trưng đơn tốt nhất là Hist HSV (0.991), kế đó là Hist H-S, HOG và Hist RGB (0.985 đến 0.986). Không đặc trưng đơn nào lọt vào nhóm 17 cấu hình dẫn đầu.
- Bốn vector cạnh thấp nhất (0.941 đến 0.955), dù có 512 chiều. Vì sao: tổng độ lớn gradient theo hàng và theo cột chỉ giữ lại hình chiếu của các cạnh lên hai trục, mất hướng của cạnh và vị trí hai chiều. HOG giữ cả hai thứ đó nên hơn vector cạnh 0.031 đến 0.045.
- Trong bốn toán tử cạnh, Roberts cao nhất (0.955), nhưng chỉ hơn Prewitt và Sobel 0.002 đến 0.003, nhỏ hơn nhiều so với độ lệch chuẩn (0.012 đến 0.015). Trên ảnh sạch, ba toán tử đạo hàm bậc nhất chưa đủ cơ sở để phân biệt; Laplacian thấp hơn Roberts 0.014, xấp xỉ một độ lệch chuẩn. Nhóm lấy Roberts cho cấu hình họ cạnh vì nó có điểm CV cao nhất, và ghi rõ cái giá đã đo ở C1: Roberts kém bền với nhiễu hơn Prewitt và Sobel.
- Moment màu và màu chủ đạo (9 và 12 chiều) chỉ tốt với KNN (0.978 và 0.960), kém hẳn với bộ phân lớp tuyến tính (0.869 đến 0.911). Lý do đã nêu ở P6: quá ít chiều để một biên tuyến tính tách được 4 lớp.

**Ghép màu với hình dạng: ghép cái gì với cái gì.**

![L1: macro-F1 5-fold CV tốt nhất của từng cặp ghép màu × hình dạng. Hàng đầu và cột đầu là điểm của từng đặc trưng khi dùng riêng. Số liệu ở results/L1/table_fusion.md](../results/figures/L1_fusion_matrix.png)

- **Ghép với HOG giúp ở cả 6/6 đặc trưng màu.** So với phần tốt hơn trong hai phần khi dùng riêng, cặp ghép tăng từ 0.0031 (màu chủ đạo) đến 0.0103 (Hist H-S). Mức tăng lớn hơn độ lệch chuẩn ở 4 cặp: Hist RGB, Hist HSV, Hist H-S và CCV.
- **Ghép với vector cạnh hầu như không giúp.** Với ba histogram màu, moment màu và CCV, cặp ghép thay đổi từ -0.0063 đến +0.0041 so với phần tốt hơn, đều nhỏ hơn độ lệch chuẩn. Riêng màu chủ đạo, đặc trưng màu yếu nhất, tăng 0.0046 đến 0.0143.
- **Vì sao:** ghép chỉ có lợi khi phần thêm vào vừa mang thông tin mà phần kia không có, vừa đủ mạnh. Histogram màu không biết vị trí (thí nghiệm M1), HOG không biết màu (thí nghiệm M6), nên hai phần bù cho nhau. Vector cạnh cũng là thông tin hình dạng nhưng yếu hơn HOG nhiều (0.941 đến 0.955), nên khi đứng cạnh một histogram đã đạt 0.985 đến 0.991 nó thêm nhiễu nhiều hơn thêm thông tin.

**Bộ phân lớp: vì sao là Logistic Regression.**

| Bộ phân lớp | Số bộ đặc trưng mà nó cho macro-F1 cao nhất | Macro-F1 trung bình của cấu hình tốt nhất trên 41 bộ đặc trưng |
|---|---|---|
| KNN | 19 | 0.9744 |
| LogReg | 13 | 0.9684 |
| Linear SVM | 9 | 0.9640 |

- Không bộ phân lớp nào thắng ở mọi nơi. KNN cho điểm cao nhất ở 19/41 bộ đặc trưng: các đặc trưng ít chiều (moment màu, màu chủ đạo, Hist H-S, Hist RGB), cả bốn vector cạnh, và 11 cặp ghép giữa đặc trưng màu ít chiều với vector cạnh. Bộ phân lớp tuyến tính thắng ở Hist HSV, CCV, HOG và ở cả 6 cặp ghép với HOG (`results/L1/table_matrix.md`).
- Ở các cặp ghép với HOG, tức nơi có điểm cao nhất, bộ phân lớp tuyến tính hơn KNN: trên Hist H-S + HOG, LogReg và Linear SVM cùng đạt 0.996 ± 0.003, KNN đạt 0.990 ± 0.003 (`results/L1/table_top_features.md`). Vì sao: vector ghép có 3844 chiều, nhiều hơn số ảnh huấn luyện của mỗi fold (1680), nên các lớp tách được bằng siêu phẳng. Bộ phân lớp tuyến tính còn tự học được chiều nào quan trọng, trong khi KNN coi mọi chiều như nhau khi đo khoảng cách.
- LogReg và Linear SVM không phân biệt được với nhau (cùng 0.996 ± 0.003). Nhóm chọn LogReg vì nó cho ra xác suất.
- Bảng đặc trưng đơn cho thấy số chiều không phải yếu tố duy nhất quyết định "KNN hay tuyến tính": vector cạnh có 512 chiều nhưng KNN hơn LogReg 0.024 đến 0.061. Giải thích của nhóm (chưa đo riêng): tổng gradient theo hàng và cột dịch chuyển theo vị trí của quả trong ảnh, nên ảnh của cùng một giống không nằm về một phía của một siêu phẳng; KNN chỉ cần một ảnh huấn luyện có quả ở vị trí tương tự.

#### 5.15.3 L1: từng lựa chọn so với phương án thay thế

Bảng dưới đây so từng cặp phương án của một yếu tố. Với mỗi yếu tố, lấy mọi cặp cấu hình giống hệt nhau ở mọi yếu tố khác và chỉ khác nhau ở yếu tố đang xét. Cột "A tốt hơn" là tỉ lệ số cặp mà phương án A có macro-F1 cao hơn phương án B.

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

**Số láng giềng: vì sao k = 1.**

| Đặc trưng | k=1 | k=3 | k=5 | k=7 | k=9 | Cấu hình tốt nhất | Accuracy | Macro-F1 |
|---|---|---|---|---|---|---|---|---|
| Hist RGB | 0.9854 | 0.9811 | 0.9763 | 0.9748 | 0.9690 | k=1, Manhattan, bình chọn số đông | 0.9867 | 0.985 ± 0.006 |
| Hist HSV | 0.9875 | 0.9803 | 0.9765 | 0.9719 | 0.9703 | k=1, Hellinger, bình chọn số đông | 0.9890 | 0.987 ± 0.006 |
| Hist H-S | 0.9861 | 0.9813 | 0.9803 | 0.9784 | 0.9745 | k=1, Manhattan, bình chọn số đông | 0.9862 | 0.986 ± 0.004 |
| Moment màu | 0.9785 | 0.9775 | 0.9755 | 0.9726 | 0.9714 | k=1, Manhattan, bình chọn số đông | 0.9814 | 0.978 ± 0.004 |
| Màu chủ đạo | 0.9601 | 0.9576 | 0.9538 | 0.9491 | 0.9486 | k=1, Euclidean, bình chọn số đông | 0.9624 | 0.960 ± 0.008 |
| CCV | 0.9674 | 0.9609 | 0.9552 | 0.9553 | 0.9442 | k=1, Manhattan, bình chọn số đông | 0.9714 | 0.967 ± 0.014 |
| Cạnh Roberts | 0.9550 | 0.9499 | 0.9464 | 0.9398 | 0.9340 | k=1, Manhattan, bình chọn số đông | 0.9590 | 0.955 ± 0.015 |
| Cạnh Prewitt | 0.9527 | 0.9448 | 0.9389 | 0.9331 | 0.9292 | k=1, Manhattan, bình chọn số đông | 0.9562 | 0.953 ± 0.012 |
| Cạnh Sobel | 0.9524 | 0.9446 | 0.9403 | 0.9343 | 0.9299 | k=1, Manhattan, bình chọn số đông | 0.9562 | 0.952 ± 0.014 |
| Cạnh Laplacian | 0.9406 | 0.9373 | 0.9355 | 0.9328 | 0.9248 | k=1, Manhattan, bình chọn số đông | 0.9462 | 0.941 ± 0.014 |
| HOG | 0.9831 | 0.9818 | 0.9770 | 0.9714 | 0.9671 | k=1, Manhattan, bình chọn số đông | 0.9838 | 0.983 ± 0.004 |

- k = 1 tốt nhất trên 11/11 đặc trưng đơn, và điểm giảm đều khi k tăng (ví dụ HOG: từ 0.9831 ở k = 1 xuống 0.9671 ở k = 9).
- Trên toàn lưới, k = 3, 5, 7, 9 kém k = 1 ở 89.8%, 96.2%, 96.8%, 97.5% số cặp cấu hình, và mức kém tăng dần từ 0.0049 lên 0.0213. Kết luận của P1 (mới thử 3 đặc trưng với Euclidean) vì vậy đúng với mọi đặc trưng, mọi độ đo và mọi cách chuẩn hóa.
- **Vì sao:** k nhỏ chỉ có hại khi dữ liệu có nhiễu, mà ở đây bước làm sạch X1 không tìm thấy ảnh nào nghi sai nhãn. Thêm vào đó, mỗi quả được chụp bốn mặt nên láng giềng gần nhất của một ảnh thường là ảnh khác của chính quả đó (X1: 20.0% số ảnh có láng giềng gần nhất mang số thứ tự liền kề). Tăng k chỉ kéo thêm ảnh của quả khác, phần nhiều thuộc lớp đông nhất.
- **Điều kiện kèm theo:** ưu thế của k = 1 một phần đến từ việc ảnh của cùng một quả nằm ở cả phần học lẫn phần chấm khi chia ngẫu nhiên (hạn chế ở mục 6.3). Với quả chưa từng thấy, k tốt nhất có thể khác.
- Cột "Cấu hình tốt nhất" ghi "bình chọn số đông" vì khi hai cấu hình bằng điểm, bảng lấy cấu hình đứng trước. Với k = 1 hai cách bình chọn là cùng một mô hình.

**Độ đo và chuẩn hóa cho KNN: vì sao Manhattan trên z-score.**

| Đặc trưng | z-score, Euclidean | z-score, Manhattan | Vector đơn vị, Euclidean | Hellinger |
|---|---|---|---|---|
| Hist RGB | 0.9806 | 0.9854 | 0.9636 | 0.9813 |
| Hist HSV | 0.9753 | 0.9822 | 0.9501 | 0.9875 |
| Hist H-S | 0.9835 | 0.9861 | 0.9567 | 0.9847 |
| Moment màu | 0.9772 | 0.9785 | 0.9757 | - |
| Màu chủ đạo | 0.9601 | 0.9599 | 0.9601 | - |
| CCV | 0.9579 | 0.9674 | 0.9539 | - |
| Cạnh Roberts | 0.9116 | 0.9550 | 0.8498 | - |
| Cạnh Prewitt | 0.9026 | 0.9527 | 0.8438 | - |
| Cạnh Sobel | 0.9023 | 0.9524 | 0.8439 | - |
| Cạnh Laplacian | 0.8904 | 0.9406 | 0.8764 | - |
| HOG | 0.9665 | 0.9831 | 0.9731 | 0.9711 |

- **Manhattan hơn Euclidean** (cùng z-score) ở 92.1% trong 710 cặp cấu hình, trung bình +0.0230. Mức hơn lớn nhất ở vector cạnh (Roberts: 0.9116 lên 0.9550) và HOG (0.9665 lên 0.9831). Vì sao: Euclidean bình phương từng hiệu, nên vài chiều lệch lớn chi phối khoảng cách. Sau z-score, các chiều gần như không đổi trên tập huấn luyện (bin hiếm của histogram, cell nền của HOG) bị chia cho một độ lệch chuẩn rất nhỏ nên dễ thành chiều lệch lớn (cơ chế đã đo ở C4). Manhattan cộng trị tuyệt đối nên ít bị vài chiều đó chi phối. P2 thấy điều này trên HOG; L1 cho thấy nó đúng trên 10/11 đặc trưng (ngoại lệ là màu chủ đạo, hai độ đo ngang nhau: 0.9599 và 0.9601).
- **Hellinger hơn z-score + Euclidean** ở 97.5% trong 40 cặp cấu hình (+0.0072), và là cấu hình KNN tốt nhất của Hist HSV (0.9875). Nhưng nó không hơn z-score + Manhattan trên Hist RGB, Hist H-S và HOG, nên không được chọn làm mặc định.
- **Vector đơn vị kém z-score** ở 85.5% trong 110 cặp cấu hình (-0.0253): kém trên mọi histogram màu và mọi vector cạnh (Roberts: 0.8498 so với 0.9116). Vì sao: chuẩn hóa về vector đơn vị chỉ đổi độ dài của cả vector, không cân bằng thang đo giữa các chiều, nên các chiều có giá trị lớn vẫn chi phối khoảng cách. HOG là ngoại lệ (0.9731 so với 0.9665): mỗi block của HOG đã được chuẩn hóa L2 nên các chiều vốn cùng thang đo, và z-score khi đó chỉ khuếch đại các cell nền gần như không đổi.

**Cách bình chọn: số đông hay ưu tiên điểm gần.**

- Ưu tiên điểm gần tốt hơn ở 78.1% trong 785 cặp cấu hình, bằng nhau ở 20.4% và kém hơn ở 1.5%; trung bình +0.0022.
- Phần "bằng nhau" chính là các cấu hình k = 1, chiếm một phần năm số cặp: chỉ có một láng giềng thì không có gì để bình chọn.
- So với P3: P3 kết luận "chưa đủ cơ sở phân biệt" vì từng phép so riêng lẻ chênh không quá 0.006, nhỏ hơn độ lệch chuẩn. L1 không đổi độ lớn đó nhưng bổ sung bằng chứng về dấu: với k từ 3 trở lên, ưu tiên điểm gần gần như không bao giờ kém hơn. Vì sao: trọng số 1/khoảng cách giảm tiếng nói của các láng giềng ở xa, tức đưa KNN về gần hành vi của k = 1, vốn là k tốt nhất trên dữ liệu này.
- Lựa chọn này không ảnh hưởng tới cấu hình đã chốt vì k = 1.

**Cách ghép: chuẩn hóa từng phần hay z-score chung.** Đây là chỗ bảng so từng cặp ở đầu mục dễ bị đọc sai nhất, nên được tách ra kỹ.

Với KNN, kết quả rõ ràng: chuẩn hóa từng phần tốt hơn ở 85.0% số cặp cấu hình, trung bình +0.0196. Nhưng với LogReg và Linear SVM, tính trên mọi cặp cấu hình cùng C thì chuẩn hóa từng phần lại **kém hơn** (-0.0554 và -0.0640, chỉ thắng 40.7% và 44.7% số cặp), dù cấu hình đứng hạng 1 dùng chính cách này. Nhóm tìm nguyên nhân bằng cách tách theo từng mức C:

| Bộ phân lớp | C | z-score chung | Chuẩn hóa từng phần | Chênh (từng phần - chung) | Số cặp đặc trưng (trên 30) mà chuẩn hóa từng phần tốt hơn |
|---|---|---|---|---|---|
| LogReg | 0.01 | 0.9631 | 0.7034 | -0.2597 | 0 |
| LogReg | 0.1 | 0.9706 | 0.9328 | -0.0378 | 0 |
| LogReg | 1 | 0.9704 | 0.9696 | -0.0008 | 12 |
| LogReg | 10 | 0.9672 | 0.9763 | +0.0091 | 23 |
| LogReg | 100 | 0.9648 | 0.9769 | +0.0121 | 26 |
| Linear SVM | 0.001 | 0.9581 | 0.6775 | -0.2807 | 0 |
| Linear SVM | 0.01 | 0.9677 | 0.9080 | -0.0596 | 0 |
| Linear SVM | 0.1 | 0.9669 | 0.9633 | -0.0037 | 8 |
| Linear SVM | 1 | 0.9637 | 0.9749 | +0.0112 | 30 |
| Linear SVM | 10 | 0.9625 | 0.9755 | +0.0130 | 29 |

Chênh lệch âm đến hoàn toàn từ các mức C nhỏ. Ở C nhỏ nhất, chuẩn hóa từng phần sập còn 0.7034 (LogReg) và 0.6775 (Linear SVM), trong khi z-score chung vẫn đạt 0.9631 và 0.9581. Từ C = 10 (LogReg) và C = 1 (Linear SVM) trở lên, chiều đảo lại: chuẩn hóa từng phần hơn 0.0091 đến 0.0130 và thắng ở 23 đến 30 trên 30 cặp đặc trưng.

**Vì sao.** Chuẩn hóa từng phần chia mỗi phần cho căn bậc hai số chiều d của nó, nên giá trị đặc trưng nhỏ đi √d lần. Với bộ phân lớp tuyến tính có điều chuẩn L2, chia đặc trưng cho √d tương đương với giữ nguyên đặc trưng và chia C của phần đó cho d. Từ đó có ba hệ quả:

1. **Cùng một giá trị C, hai cách ghép ứng với hai mức điều chuẩn rất khác nhau.** Với Hist H-S + HOG, C = 100 của chuẩn hóa từng phần tương đương C = 100 / 3780 ≈ 0.026 cho phần HOG và C = 100 / 64 ≈ 1.6 cho phần màu trên thang z-score. Còn C = 0.01 tương đương khoảng 0.000003 cho phần HOG: điều chuẩn mạnh tới mức mô hình gần như không dùng được phần này, và điểm trung bình trên 30 cặp sập về 0.70.
2. **Lưới C dùng chung chứa hai mức quá nhỏ đối với chuẩn hóa từng phần**, và hai mức đó kéo trung bình của nó xuống. So từng cặp cùng C vì vậy không công bằng với cách ghép này. (Ở bước chốt cấu hình tại mục 5.7, nhóm đã dùng lưới C cao hơn cho chuẩn hóa từng phần; L1 dùng chung một lưới cho cả hai cách nên hiện tượng mới lộ ra.)
3. **Điểm khác biệt thật của chuẩn hóa từng phần** là nó điều chuẩn phần màu nhẹ hơn phần HOG (59 lần, với Hist H-S + HOG). Một giá trị C chung trên z-score chung không làm được điều này.

Phép so công bằng là cho mỗi cách ghép dùng siêu tham số tốt nhất của chính nó, trên từng cặp đặc trưng:

| Bộ phân lớp | z-score chung | Chuẩn hóa từng phần | Chênh trung bình | Từng phần tốt hơn / bằng / kém hơn | Hơn quá một độ lệch chuẩn | Kém quá một độ lệch chuẩn | C hoặc k hay gặp nhất, z-score chung | C hoặc k hay gặp nhất, từng phần |
|---|---|---|---|---|---|---|---|---|
| KNN | 0.9672 | 0.9767 | +0.0095 | 26 / 4 / 0 | 17 | 0 | k=1 (27/30) | k=1 (26/30) |
| LogReg | 0.9714 | 0.9776 | +0.0062 | 26 / 0 / 4 | 10 | 0 | C=0.1 (16/30) | C=100 (23/30) |
| Linear SVM | 0.9680 | 0.9762 | +0.0081 | 28 / 0 / 2 | 14 | 0 | C=0.01 (16/30) | C=10 (19/30) |

- Khi mỗi cách được dùng siêu tham số tốt nhất của nó, **chuẩn hóa từng phần tốt hơn ở cả ba bộ phân lớp**: 26/30 cặp đặc trưng với KNN (4 cặp bằng nhau, không cặp nào kém), 26/30 với LogReg, 28/30 với Linear SVM. Mức hơn trung bình từ +0.0062 đến +0.0095.
- Chuẩn hóa từng phần hơn quá một độ lệch chuẩn ở 10 đến 17 cặp, tùy bộ phân lớp. Chiều ngược lại không xảy ra ở cặp nào.
- C tốt nhất dịch đúng như lập luận ở trên: với LogReg từ 0.1 (z-score chung) lên 100 (chuẩn hóa từng phần), với Linear SVM từ 0.01 lên 10.
- Với cặp đã chốt, Hist H-S + HOG + LogReg: 0.9964 (chuẩn hóa từng phần) so với 0.9892 (z-score chung), chênh 0.0072, lớn hơn độ lệch chuẩn 0.0031.

Bảng tiếp theo cho thấy cơ chế "phần nhiều chiều lấn át" mà mục 4.2.7 nêu ra, trên 6 cặp ghép với HOG:

| Đặc trưng màu | KNN: màu riêng | KNN: HOG riêng | KNN: ghép, z-score chung | KNN: ghép, chuẩn hóa từng phần | LogReg: màu riêng | LogReg: HOG riêng | LogReg: ghép, z-score chung | LogReg: ghép, chuẩn hóa từng phần |
|---|---|---|---|---|---|---|---|---|
| Hist RGB | 0.9854 | 0.9831 | 0.9850 | 0.9922 | 0.9759 | 0.9861 | 0.9895 | 0.9935 |
| Hist HSV | 0.9875 | 0.9831 | 0.9850 | 0.9890 | 0.9913 | 0.9861 | 0.9940 | 0.9962 |
| Hist H-S | 0.9861 | 0.9831 | 0.9841 | 0.9898 | 0.9854 | 0.9861 | 0.9892 | 0.9964 |
| Moment màu | 0.9785 | 0.9831 | 0.9829 | 0.9879 | 0.9108 | 0.9861 | 0.9868 | 0.9874 |
| Màu chủ đạo | 0.9601 | 0.9831 | 0.9829 | 0.9853 | 0.9090 | 0.9861 | 0.9861 | 0.9884 |
| CCV | 0.9674 | 0.9831 | 0.9834 | 0.9844 | 0.9752 | 0.9861 | 0.9879 | 0.9944 |

- **Với KNN, z-score chung đúng là để HOG lấn át.** Dù ghép với đặc trưng màu nào (điểm riêng từ 0.9601 đến 0.9875), cặp ghép theo z-score chung luôn cho 0.9829 đến 0.9850, gần như trùng điểm của HOG dùng riêng (0.9831). Phần màu hầu như không có tiếng nói trong khoảng cách. Chuẩn hóa từng phần đưa điểm lên 0.9844 đến 0.9922, cao hơn cả hai phần dùng riêng ở cả 6 cặp.
- **Với LogReg, cơ chế khác.** Bộ phân lớp tuyến tính tự học trọng số cho từng chiều, nên ngay cả z-score chung cũng dùng được một phần thông tin màu (Hist HSV + HOG: 0.9940, hơn HOG riêng 0.0079). Chuẩn hóa từng phần vẫn cao hơn ở cả 6 cặp (0.9874 đến 0.9964) nhờ điều chuẩn khác nhau cho hai phần, như hệ quả 3 ở trên.

**Kết luận về cách ghép.** Lựa chọn "chuẩn hóa từng phần" đứng vững ở cả ba bộ phân lớp, với một điều kiện mà báo cáo trước đây chưa nêu: với bộ phân lớp tuyến tính phải chọn lại C cho nó (C lớn hơn khoảng 100 đến 1000 lần so với z-score chung). Nếu giữ C mặc định thì chuẩn hóa từng phần cho kết quả kém hơn, đúng như cột Linear SVM của bảng C5 đã cho thấy. Còn một giới hạn: C tốt nhất của chuẩn hóa từng phần nằm ở mức cao nhất của lưới ở phần lớn số cặp (C = 100 ở 23/30 cặp với LogReg, C = 10 ở 19/30 cặp với Linear SVM), nên lưới chưa bao hết phía C lớn và nhóm chưa thử C lớn hơn.

#### 5.15.4 L3: vì sao chọn cấu hình theo cross-validation mà không theo tập test

**Câu hỏi.** Có 2280 cấu hình và một tập test. Sao không lấy luôn cấu hình có điểm test cao nhất?
**Dự đoán.** Chọn theo test cho con số lạc quan, vì con số đó vừa được dùng để chọn vừa được dùng để báo cáo.
**Thí nghiệm.** Mỗi cấu hình của L1 học lại trên train+val rồi chấm trên test. Trong từng họ đặc trưng, so cấu hình "chọn theo CV" với cấu hình "chọn theo test". Chênh lệch điểm test giữa hai cách chọn là mức lạc quan của cách chọn theo test. Thí nghiệm này dùng tập test 2280 lần, nên nó **chỉ để kiểm chứng quy trình**: mọi cấu hình đã chốt và mọi con số ở mục 5.11 vẫn được chọn theo CV hoặc val.

| Nhóm | Số cấu hình | CV của cấu hình chọn theo CV | Test của cấu hình chọn theo CV | Test cao nhất trong nhóm (chọn theo test) | Mức lạc quan | Số cấu hình có test cao hơn | Tương quan hạng CV và test (Spearman) |
|---|---|---|---|---|---|---|---|
| màu | 270 | 0.9913 | 0.9941 | 0.9976 | +0.0035 | 6 | 0.787 |
| cạnh | 160 | 0.9550 | 0.9641 | 0.9731 | +0.0090 | 7 | 0.954 |
| HOG | 50 | 0.9861 | 0.9899 | 0.9933 | +0.0035 | 6 | 0.870 |
| ghép | 1800 | 0.9964 | 1.0000 | 1.0000 | +0.0000 | 0 | 0.935 |
| tất cả | 2280 | 0.9964 | 1.0000 | 1.0000 | +0.0000 | 0 | 0.930 |

![L3: điểm 5-fold CV (trục ngang) và điểm trên test (trục dọc) của 2280 cấu hình. Đường đứt nét là đường hai điểm bằng nhau](../results/figures/L3_cv_vs_test.png)

Tên cấu hình được chọn ở từng dòng có trong `results/L3/table.md`.

**Kết luận.** Dự đoán khớp ở ba họ đặc trưng đơn, và không thể hiện ở nhóm dẫn đầu vì hiệu ứng trần.

- **Ở từng họ đặc trưng đơn, chọn theo test lạc quan thật:** +0.0035 (màu), +0.0090 (cạnh), +0.0035 (HOG). Ví dụ ở họ cạnh: chọn theo test sẽ lấy Laplacian (test 0.9731) thay cho Roberts (test 0.9641), trong khi theo CV thì Laplacian là toán tử kém nhất (0.9406 so với 0.9550). Con số 0.9731 khi đó phản ánh một phần may mắn trên 371 ảnh test, không còn là ước lượng trung thực.
- **Ở nhóm "ghép" và "tất cả", mức lạc quan bằng 0.0000**, vì cấu hình chọn theo CV đã đúng 371/371 ảnh test. Đây là hiệu ứng trần: 73 trong 2280 cấu hình đúng toàn bộ tập test (`results/L3/metrics.json`), nên tập test không còn phân biệt được chúng với nhau. Chọn theo test khi đó là chọn tùy ý một trong 73 cấu hình.
- **Chọn theo CV gần như không mất gì:** thứ hạng theo CV và theo test tương quan cao (hệ số Spearman 0.787 đến 0.954), và trong mỗi họ chỉ có 0 đến 7 cấu hình có điểm test cao hơn cấu hình chọn theo CV.
- **CV hơi bi quan chứ không lạc quan:** trên hình, phần lớn điểm nằm phía trên đường đứt nét. Trung bình trên 2280 cấu hình, điểm test cao hơn điểm CV 0.0132. Vì sao: mô hình chấm trên test được học trên cả 2100 ảnh train+val, còn mỗi mô hình trong CV chỉ học trên 1680 ảnh.

Vậy quy trình "chọn theo CV, tập test chỉ dùng một lần" vừa giữ được tập test làm thước đo chưa bị dùng, vừa không tốn điểm: cấu hình chọn theo CV đạt đúng mức cao nhất có thể trên test.

#### 5.15.5 Tổng hợp: mỗi lựa chọn của hướng truyền thống và bằng chứng của nó

| Lựa chọn của nhóm | Phương án thay thế đã chạy | Kết quả so sánh (macro-F1, 5-fold CV) | Kết luận |
|---|---|---|---|
| Đặc trưng Hist H-S + HOG | 40 bộ đặc trưng khác | Hạng 1/2280 (0.9964 ± 0.0031); 17 cấu hình trong một độ lệch chuẩn, đều là histogram màu hoặc CCV ghép với HOG | Giữ. Chưa phân biệt được với Hist HSV + HOG |
| Ghép màu với HOG, không ghép với vector cạnh | 24 cặp màu + cạnh | Ghép với HOG tăng 0.0031 đến 0.0103 ở 6/6 đặc trưng màu; ghép với cạnh đổi -0.0063 đến +0.0041 ở 5/6 đặc trưng màu | Giữ |
| Bộ phân lớp Logistic Regression | KNN, Linear SVM | Trên Hist H-S + HOG: LogReg 0.996, Linear SVM 0.996, KNN 0.990 | Giữ. Ngang Linear SVM, chọn LogReg vì cho xác suất |
| Cách ghép: chuẩn hóa từng phần | z-score chung | Tốt hơn ở 26 đến 28 trên 30 cặp đặc trưng khi mỗi cách dùng siêu tham số tốt nhất; +0.0062 đến +0.0095 | Giữ, kèm điều kiện phải chọn lại C |
| C = 100 cho LogReg | 0.01, 0.1, 1, 10 | Với chuẩn hóa từng phần: 0.7034, 0.9328, 0.9696, 0.9763, 0.9769 (trung bình 30 cặp, C tăng dần) | Giữ. C = 100 là mức cao nhất của lưới |
| KNN: k = 1 | 3, 5, 7, 9 | k = 1 tốt nhất trên 11/11 đặc trưng đơn; k lớn hơn kém ở 89.8% đến 97.5% số cặp | Giữ, kèm điều kiện về cách chia dữ liệu |
| KNN: Manhattan trên z-score | Euclidean, vector đơn vị, Hellinger | Hơn Euclidean ở 92.1% số cặp (+0.0230); z-score hơn vector đơn vị ở 85.5% số cặp | Giữ. Ngoại lệ: Hist HSV tốt nhất với Hellinger |
| KNN: ưu tiên điểm gần | Bình chọn số đông | Tốt hơn 78.1%, bằng 20.4%, kém 1.5% số cặp (+0.0022) | Giữ. Với k = 1 hai cách trùng nhau |
| Toán tử cạnh Roberts | Prewitt, Sobel, Laplacian | 0.9550 so với 0.9527, 0.9524, 0.9406 | Cao nhất, nhưng chưa phân biệt được với Prewitt và Sobel |
| Chọn cấu hình theo CV | Chọn theo test | Mức lạc quan của chọn theo test: 0.0000 đến +0.0090; Spearman 0.787 đến 0.954 | Giữ |
| Dữ liệu Version 2 | Version 1 (thêm 41 ảnh) | Thí nghiệm D2: chênh CV -0.0019 đến +0.0005, nhỏ hơn độ lệch chuẩn | Giữ |

#### 5.15.6 L2: lưới đầy đủ của từng CNN

**Câu hỏi.** Ở mục 5.8, các yếu tố huấn luyện của CNN mới được đổi từng cái một. Ví dụ kích thước ảnh vào của `a_lenet` chỉ thử khi không có tăng cường ảnh, và Dropout của `a_dropout` chỉ so khi không có tăng cường. Biến thể đã chốt của từng mô hình có phải tổ hợp tốt nhất trên val không?

**Thiết kế** (`CNN_RUNS` trong `src/exp_grid.py`). Mỗi mô hình có một lưới đầy đủ của các yếu tố huấn luyện của nó. Mọi run dùng cùng tập train, cùng seed và cùng cấu hình huấn luyện chung ở mục 4.3.3.

| Mô hình | Các yếu tố và các mức | Số run | Biến thể đã chốt ở mục 5.8 |
|---|---|---|---|
| `a_lenet` | Ảnh vào (32 × 32, 64 × 64, 128 × 128) × tăng cường ảnh (không, có) | 6 | 64 × 64, không tăng cường |
| `a_dropout` | Dropout(0.5) (có, không) × tăng cường ảnh (không, có); mỗi run chạy đủ 40 epoch | 4 | Có Dropout, có tăng cường |
| `a_vgg16` | Learning rate (1e-2, 1e-3, 1e-4, 1e-5) | 4 | 1e-3 |
| `b_mobilenetv3` | Learning rate của giai đoạn 2 (1e-3, 1e-4, 1e-5) × tăng cường ảnh (có, không) | 6 | 1e-4, có tăng cường |
| `b_resnet50` | Learning rate của giai đoạn 2 (1e-4, 1e-5) × tăng cường ảnh (có, không) | 4 | 1e-5, có tăng cường |

Tổng cộng 24 run. Quy tắc chọn:

- Chọn theo macro-F1 trên val. Nếu hai run bằng điểm thì giữ run đã chốt, sau đó mới xét run có loss trên val thấp hơn.
- Tập test chỉ được chấm cho run được chọn và run đã chốt, không dùng để chọn.
- CNN không dùng cross-validation vì giới hạn CPU (mục 4.7), nên lưới này chấm trên một tập val 371 ảnh, mỗi ảnh ứng với khoảng 0.003 accuracy.
- Các run mới được huấn luyện trên máy khác với máy đã sinh các run cũ (cùng mã nguồn, cùng seed, cùng phiên bản thư viện), nên bảng không so thời gian huấn luyện giữa các run.

**Kết quả.** Mỗi bảng dưới đây là lưới của một mô hình. Cột "Accuracy train" đo ở chế độ suy luận trên tập train; cột "Macro-F1 test" chỉ có ở hai run: run cao nhất trên val và run đã chốt ở bước 4-5.

**a_lenet: kích thước ảnh vào × tăng cường ảnh.**

| Cấu hình | Run | Macro-F1 val | Accuracy val | Accuracy train | Loss val | Epoch chọn / tổng | Macro-F1 test | Ghi chú |
|---|---|---|---|---|---|---|---|---|
| Ảnh vào: 32×32, Tăng cường: không | a_lenet_s32 | 0.9543 | 0.9596 | 0.9838 | 0.1371 | 20 / 30 |  |  |
| Ảnh vào: 32×32, Tăng cường: có | a_lenet_s32_aug | 0.9600 | 0.9650 | 0.9618 | 0.1409 | 23 / 33 |  |  |
| Ảnh vào: 64×64, Tăng cường: không | a_lenet | 0.9735 | 0.9784 | 1.0000 | 0.1572 | 40 / 50 | 0.9777 (7 ảnh sai) | đã chốt ở bước 4-5 |
| Ảnh vào: 64×64, Tăng cường: có | a_lenet_aug | 0.9653 | 0.9730 | 0.9803 | 0.1011 | 9 / 19 |  |  |
| Ảnh vào: 128×128, Tăng cường: không | a_lenet_s128 | 0.9562 | 0.9623 | 1.0000 | 0.1840 | 13 / 23 |  |  |
| Ảnh vào: 128×128, Tăng cường: có | a_lenet_s128_aug | 0.9802 | 0.9838 | 0.9867 | 0.0484 | 25 / 35 | 0.9774 (7 ảnh sai) | cao nhất trên val |

- Run cao nhất trên val là ảnh 128 × 128 có tăng cường (0.9802). Run đã chốt ở bước 4-5 là ảnh 64 × 64 không tăng cường (0.9735).
- **Hai yếu tố tương tác với nhau.** Không tăng cường thì 64 × 64 tốt nhất (0.9735, so với 0.9543 và 0.9562), đúng như bước 4-5 đã thấy. Có tăng cường thì thứ tự đảo lại: 128 × 128 tốt nhất (0.9802), còn 64 × 64 giảm xuống 0.9653. Kết luận "64 × 64 là kích thước tốt nhất" của bước 4-5 vì vậy chỉ đúng khi không tăng cường. Đây là điều mà cách đổi từng yếu tố một không thấy được.
- **Vì sao:** với ảnh 128 × 128, lớp Dense đầu tiên nhận 13456 giá trị thay vì 2704, nên mô hình có 1.6 triệu tham số thay vì 0.34 triệu. Không tăng cường thì nó khớp hết tập train (accuracy train 1.0000) và loss trên val cao (0.1840). Tăng cường ảnh chặn quá khớp ở đầu vào (accuracy train 0.9867, loss trên val 0.0484), nên mạng dùng được phần chi tiết mà ảnh lớn có thêm.
- **Mức chênh nhỏ:** 0.0067 trên val, tức 2 ảnh (6 so với 8 ảnh sai trên 371). Trên test hai run cùng sai 7 ảnh (0.9774 và 0.9777).

**a_dropout: Dropout × tăng cường ảnh.**

| Cấu hình | Run | Macro-F1 val | Accuracy val | Accuracy train | Loss val | Epoch chọn / tổng | Macro-F1 test | Ghi chú |
|---|---|---|---|---|---|---|---|---|
| Dropout(0.5): có, Tăng cường: không | a_dropout | 0.9399 | 0.9461 | 0.9994 | 0.3532 | 25 / 40 |  |  |
| Dropout(0.5): có, Tăng cường: có | a_dropout_aug | 0.9480 | 0.9542 | 0.9670 | 0.1286 | 25 / 40 | 0.9419 (21 ảnh sai) | đã chốt ở bước 4-5 |
| Dropout(0.5): không, Tăng cường: không | a_dropout_nodrop | 0.9512 | 0.9569 | 1.0000 | 0.3368 | 33 / 40 |  |  |
| Dropout(0.5): không, Tăng cường: có | a_dropout_nodrop_aug | 0.9739 | 0.9784 | 0.9867 | 0.0941 | 18 / 40 | 0.9843 (5 ảnh sai) | cao nhất trên val |

- Run cao nhất trên val là **không Dropout, có tăng cường** (0.9739). Run đã chốt ở bước 4-5 là có Dropout, có tăng cường (0.9480).
- **Dropout làm giảm điểm ở cả hai mức tăng cường:** -0.0113 khi không tăng cường (0.9399 so với 0.9512) và -0.0259 khi có tăng cường (0.9480 so với 0.9739). **Tăng cường làm tăng điểm ở cả hai mức Dropout:** +0.0081 khi có Dropout và +0.0227 khi không có.
- **Vì sao Dropout không giúp:** như đã đo ở N3, 99% tham số nằm ở lớp Dense ngay sau Flatten, đứng trước lớp Dropout. Lớp Dropout chỉ làm nhiễu 128 đầu ra của lớp đó nên không chặn được quá khớp tại nơi nó xảy ra: không tăng cường thì cả hai bản đều khớp gần hết tập train (0.9994 và 1.0000) và có loss trên val gần bằng nhau (0.3532 và 0.3368). Khi đã có tăng cường, quá khớp được xử lý từ đầu vào, và bản có Dropout khớp dữ liệu kém hơn sau cùng 40 epoch (accuracy train 0.9670 so với 0.9867).
- **Vì sao tăng cường giúp:** nó tác động vào ảnh đầu vào, tức trước lớp Dense lớn. Loss trên val giảm từ 0.34 đến 0.35 xuống 0.09 đến 0.13.
- **Mức chênh lớn:** 0.0259 trên val, tức 9 ảnh (8 so với 17 ảnh sai), gấp nhiều lần nhiễu giữa các lần huấn luyện đo ở N3 (độ lệch chuẩn 0.005 đến 0.006 qua 3 seed). Trên test: 0.9843 (5 ảnh sai) so với 0.9419 (21 ảnh sai).

**a_vgg16: learning rate của phần đầu mới.**

| Cấu hình | Run | Macro-F1 val | Accuracy val | Accuracy train | Loss val | Epoch chọn / tổng | Macro-F1 test | Ghi chú |
|---|---|---|---|---|---|---|---|---|
| Learning rate: 1e-2 | a_vgg16_lr1e-2 | 0.9907 | 0.9919 | 0.9977 | 0.1030 | 6 / 14 | 0.9836 (5 ảnh sai) | cao nhất trên val |
| Learning rate: 1e-3 | a_vgg16_lr1e-3 | 0.9895 | 0.9919 | 0.9994 | 0.1303 | 16 / 24 | 0.9861 (4 ảnh sai) | đã chốt ở bước 4-5 |
| Learning rate: 1e-4 | a_vgg16 | 0.9835 | 0.9865 | 1.0000 | 0.1181 | 7 / 15 |  |  |
| Learning rate: 1e-5 | a_vgg16_lr1e-5 | 0.9413 | 0.9488 | 1.0000 | 0.3386 | 11 / 19 |  |  |

- Learning rate 1e-5 kém hẳn (0.9413): sau 19 epoch, loss trên val còn 0.3386, gấp khoảng ba lần các mức khác. Từ 1e-4 trở lên điểm tăng dần: 0.9835, 0.9895, 0.9907.
- **Vì sao learning rate lớn vẫn ổn:** phần thân VGG16 đóng băng, chỉ phần đầu mới được huấn luyện trên các đặc trưng cố định, nên learning rate lớn không phá được đặc trưng đã học. Điều này khác với fine-tune ở N4, nơi learning rate 1e-3 làm quá trình huấn luyện dao động.
- **Hai mức cao nhất không phân biệt được:** 1e-2 và 1e-3 có cùng accuracy trên val (0.9919, cùng 3 ảnh sai). Macro-F1 lệch 0.0012 chỉ vì ảnh sai rơi vào các lớp khác nhau. Trên test, run 1e-2 sai 5 ảnh, run 1e-3 sai 4 ảnh.

**b_mobilenetv3: learning rate của giai đoạn 2 × tăng cường ảnh.**

| Cấu hình | Run | Macro-F1 val | Accuracy val | Accuracy train | Loss val | Epoch chọn / tổng | Macro-F1 test | Ghi chú |
|---|---|---|---|---|---|---|---|---|
| Learning rate (giai đoạn 2): 1e-3, Tăng cường: có | b_mobilenetv3_lr1e-3 | 0.9933 | 0.9946 | 0.9983 | 0.0184 | 4 / 9 |  |  |
| Learning rate (giai đoạn 2): 1e-3, Tăng cường: không | b_mobilenetv3_lr1e-3_noaug | 0.9930 | 0.9946 | 0.9983 | 0.0191 | 2 / 7 |  |  |
| Learning rate (giai đoạn 2): 1e-4, Tăng cường: có | b_mobilenetv3_lr1e-4 | 1.0000 | 1.0000 | 1.0000 | 0.0045 | 7 / 12 | 1.0000 (0 ảnh sai) | cao nhất trên val; đã chốt ở bước 4-5 |
| Learning rate (giai đoạn 2): 1e-4, Tăng cường: không | b_mobilenetv3_lr1e-4_noaug | 1.0000 | 1.0000 | 0.9977 | 0.0140 | 1 / 6 |  |  |
| Learning rate (giai đoạn 2): 1e-5, Tăng cường: có | b_mobilenetv3 | 0.9930 | 0.9946 | 0.9965 | 0.0203 | 12 / 17 |  |  |
| Learning rate (giai đoạn 2): 1e-5, Tăng cường: không | b_mobilenetv3_noaug | 0.9965 | 0.9973 | 0.9988 | 0.0218 | 4 / 9 |  |  |

- Run cao nhất trên val trùng với run đã chốt: learning rate 1e-4 có tăng cường (1.0000 trên val, 1.0000 trên test). Ô 1e-4 không tăng cường cũng đạt 1.0000; khi bằng điểm thì giữ run đã chốt, run này cũng có loss trên val thấp hơn (0.0045 so với 0.0140).
- Cả 6 ô nằm trong khoảng 0.9930 đến 1.0000, tức sai từ 0 đến 2 ảnh val. Với mạng huấn luyện sẵn, các lựa chọn huấn luyện này gần như không đổi kết quả trên val.
- Tăng cường ảnh không làm tăng điểm trên ảnh val sạch vì điểm đã chạm trần. Lợi ích của nó nằm ở độ bền với phép xoay, đã đo ở N8.

**b_resnet50: learning rate của giai đoạn 2 × tăng cường ảnh.**

| Cấu hình | Run | Macro-F1 val | Accuracy val | Accuracy train | Loss val | Epoch chọn / tổng | Macro-F1 test | Ghi chú |
|---|---|---|---|---|---|---|---|---|
| Learning rate (giai đoạn 2): 1e-4, Tăng cường: có | b_resnet50_lr1e-4 | 1.0000 | 1.0000 | 0.9988 | 0.0047 | 4 / 9 |  |  |
| Learning rate (giai đoạn 2): 1e-4, Tăng cường: không | b_resnet50_lr1e-4_noaug | 1.0000 | 1.0000 | 1.0000 | 0.0002 | 5 / 10 | 0.9968 (1 ảnh sai) | cao nhất trên val |
| Learning rate (giai đoạn 2): 1e-5, Tăng cường: có | b_resnet50 | 0.9976 | 0.9973 | 1.0000 | 0.0140 | 3 / 8 | 0.9965 (1 ảnh sai) | đã chốt ở bước 4-5 |
| Learning rate (giai đoạn 2): 1e-5, Tăng cường: không | b_resnet50_noaug | 1.0000 | 1.0000 | 1.0000 | 0.0073 | 1 / 6 |  |  |

- Ba trong bốn ô đạt 1.0000 trên val. Ô còn lại, chính là run đã chốt ở bước 4-5 (1e-5, có tăng cường), đạt 0.9976, tức sai 1 ảnh val.
- Ba ô bằng điểm được phân xử bằng loss trên val: run 1e-4 không tăng cường thấp nhất (0.0002). Trên test, run này và run đã chốt cùng sai 1 ảnh (0.9968 và 0.9965).

**Nhận xét chung.** Lựa chọn huấn luyện chỉ tạo khác biệt lớn ở mô hình học từ đầu: trong lưới của `a_lenet` và `a_dropout`, điểm trên val trải từ 0.9399 đến 0.9802. Ở hai mô hình fine-tune của hướng B, mọi ô đều từ 0.9930 trở lên. Tăng cường ảnh giúp mô hình học từ đầu khi mô hình đủ lớn để quá khớp (`a_dropout`, `a_lenet` với ảnh 128 × 128), và không đổi điểm trên val của mô hình huấn luyện sẵn.

**Áp dụng quy tắc đã ghi trước.** Kế hoạch thực nghiệm (mục 13, viết trước khi chạy L2) ghi: biến thể CNN đã chốt bị thay nếu lưới tìm ra cấu hình cao hơn trên val. Nhóm áp dụng đúng quy tắc đó cho bảng kết quả cuối ở mục 5.11:

| Mô hình | Biến thể của bước 4-5 | Val | Test | Biến thể chốt sau L2 | Val | Test | Chênh trên val |
|---|---|---|---|---|---|---|---|
| `a_lenet` | 64 × 64, không tăng cường | 0.9735 | 0.9777 (7 ảnh sai) | 128 × 128, có tăng cường | 0.9802 | 0.9774 (7 ảnh sai) | +0.0067 (2 ảnh) |
| `a_dropout` | Có Dropout, có tăng cường | 0.9480 | 0.9419 (21 ảnh sai) | Không Dropout, có tăng cường | 0.9739 | 0.9843 (5 ảnh sai) | +0.0259 (9 ảnh) |
| `a_vgg16` | Learning rate 1e-3 | 0.9895 | 0.9861 (4 ảnh sai) | Learning rate 1e-2 | 0.9907 | 0.9836 (5 ảnh sai) | +0.0012 (0 ảnh) |
| `b_mobilenetv3` | Learning rate 1e-4, có tăng cường | 1.0000 | 1.0000 (0 ảnh sai) | Không đổi | 1.0000 | 1.0000 (0 ảnh sai) | 0 |
| `b_resnet50` | Learning rate 1e-5, có tăng cường | 0.9976 | 0.9965 (1 ảnh sai) | Learning rate 1e-4, không tăng cường | 1.0000 | 0.9968 (1 ảnh sai) | +0.0024 (1 ảnh) |

Những điều cần nói rõ về cách áp dụng:

1. **Chỉ một lần đổi phân biệt được với nhiễu.** Với `a_dropout`, chênh lệch là 9 ảnh val và số ảnh sai trên test giảm từ 21 xuống 5. Ba lần đổi còn lại chênh từ 0 đến 2 ảnh val, cùng cỡ hoặc nhỏ hơn nhiễu giữa các lần huấn luyện (N3 đo trên `a_dropout`: độ lệch chuẩn 0.005 đến 0.006 qua 3 seed), và trên test thay đổi không quá 1 ảnh (7 và 7, 4 và 5, 1 và 1).
2. **Quy tắc không có ngưỡng hòa, và nhóm không thêm ngưỡng sau khi đã thấy số liệu.** Một ngưỡng kiểu "phải hơn ít nhất vài ảnh val" sẽ hợp lý hơn, nhưng đặt ra sau khi biết kết quả thì chính là chọn theo kết quả. Nhóm giữ quy tắc đã ghi và nêu rõ ba lần đổi trên không có ý nghĩa thống kê. Nếu làm lại, ngưỡng hòa phải được ghi trước khi chạy lưới.
3. **Với a_vgg16, quy tắc cho kết quả test kém hơn 1 ảnh** (5 so với 4 ảnh sai). Nhóm vẫn báo cáo biến thể chọn theo val, vì chọn biến thể theo test là điều thí nghiệm L3 đã chỉ ra là lạc quan.
4. **Tập test đã được chấm cho hai bộ biến thể CNN**: bộ của bước 4-5 trong lần đánh giá đầu, và bộ chốt sau L2. Việc chọn chỉ dựa trên val, và bảng trên ghi cả hai để không con số nào bị giấu.
5. **Phạm vi áp dụng.** Bảng kết quả cuối và phân tích lỗi (mục 5.11) dùng biến thể chốt sau L2. Các thí nghiệm N6 đến N8, I1, I2, S2 và mô hình `a_lenet` trong demo giữ biến thể của bước 4-5, vì chúng đã được đo và đối chiếu trên các biến thể đó. Các nhánh mở rộng (mục 5.13) cũng giữ biến thể của bước 4-5: nhánh X và nhánh T đã huấn luyện lại CNN theo công thức đó, nên chỉ khi nhánh G giữ cùng công thức thì các nhánh mới khác nhau ở đúng một thứ.
6. **Các kết luận chính không đổi.** `b_mobilenetv3` và cấu hình truyền thống tốt nhất không đổi và vẫn đúng 371/371 ảnh test. Mô hình tốt nhất của hướng A vẫn là `a_vgg16`. Thay đổi đáng kể duy nhất là `a_dropout`: khi bỏ lớp Dropout, mô hình học từ đầu này lên ngang `a_vgg16` trên test (0.984).

## 6. Đánh giá, nhận xét và kết luận

### 6.1 Nhận xét về kết quả

- **Bài toán trên bộ dữ liệu này được giải gần như trọn vẹn.** Hai cấu hình đúng 371/371 ảnh test: Hist H-S + HOG + Logistic Regression (hướng truyền thống) và MobileNetV3-Small fine-tune (hướng học sâu). Với 0 ảnh sai trên 371 ảnh, tỉ lệ lỗi thật vẫn có thể lên tới khoảng 0.8%, nên nhóm không kết luận mô hình nào hơn mô hình nào trong nhóm dẫn đầu.
- **Giống chuối phân biệt được bằng cả màu lẫn hình dạng.** Histogram HSV đạt macro-F1 0.991, HOG trên ảnh xám đạt 0.986 (5-fold). Ghép hai loại đặc trưng cho kết quả tốt nhất trong hướng truyền thống (0.996).
- **Cấu hình truyền thống đã chốt đứng vững khi so với mọi phương án thay thế.** Trong lưới đầy đủ 2280 cấu hình (mục 5.15), nó đứng hạng 1 theo cross-validation (0.9964 ± 0.0031). Có 17 cấu hình, kể cả chính nó, nằm trong một độ lệch chuẩn của cấu hình đứng đầu, đều là histogram màu hoặc CCV ghép với HOG và dùng bộ phân lớp tuyến tính: thứ quyết định kết quả là cặp "màu + HOG", còn lựa chọn giữa các cấu hình trong nhóm đó chưa đủ cơ sở để phân biệt.
- **Một lựa chọn chỉ đúng kèm điều kiện của nó.** Chuẩn hóa từng phần khi ghép đặc trưng tốt hơn z-score chung ở 26 đến 28 trên 30 cặp đặc trưng, nhưng với bộ phân lớp tuyến tính thì chỉ khi chọn lại C. Nếu so ở cùng một giá trị C thì kết luận đảo ngược (mục 5.15.3). k = 1 tốt nhất cho KNN ở mọi đặc trưng, nhưng một phần nhờ ảnh của cùng một quả nằm ở cả hai phía của cách chia ngẫu nhiên.
- **Với CNN, lựa chọn huấn luyện chỉ quan trọng ở mô hình học từ đầu.** Lưới đầy đủ L2 (24 run, mục 5.15.6) cho thấy điểm trên val của `a_lenet` và `a_dropout` trải từ 0.9399 đến 0.9802 tùy kích thước ảnh, Dropout và tăng cường ảnh, còn mọi ô của hai mô hình fine-tune đều từ 0.9930 trở lên. Theo quy tắc đã ghi trước, 4/5 CNN đổi biến thể cho bảng kết quả cuối, nhưng chỉ một lần đổi vượt nhiễu: `a_dropout` bỏ lớp Dropout, số ảnh sai trên test giảm từ 21 xuống 5. Hai mô hình đúng 371/371 ảnh test không đổi.
- **Đặc trưng thủ công chọn đúng vẫn cạnh tranh được với CNN** trên dữ liệu nhỏ và sạch như bộ này. CNN huấn luyện từ đầu (`a_lenet` 0.977, `a_dropout` 0.984 trên test, sai 7 và 5 ảnh) còn kém cấu hình truyền thống tốt nhất (sai 0 ảnh). CNN chỉ vượt lên khi dùng trọng số huấn luyện sẵn trên ImageNet.
- **Transfer learning là yếu tố quyết định với CNN.** Với 25% dữ liệu huấn luyện, mô hình dùng trọng số ImageNet đã ngang `a_lenet` dùng đủ dữ liệu (thí nghiệm N2). MobileNetV3-Small vừa chính xác hơn vừa nhẹ hơn VGG16 nhiều lần (4.3 MB so với 163 MB).
- **Một số kết quả trái với dự đoán ban đầu**, và nhóm đã tìm được lời giải thích bằng phép đo phụ: Dropout không giảm quá khớp ở `a_dropout` (N3, và lặp lại ở cả hai mức tăng cường trong lưới L2), HOG có chuẩn hóa block lại kém bền khi ảnh bị làm sáng tới mức bão hòa (C2), histogram sập khi bị che là do bước chuẩn hóa z-score chứ không phải do tính toàn cục (C4), k = 1 là lựa chọn tốt nhất cho KNN (P1).
- **Con số gần 100% phải đọc kèm điều kiện.** Chỉ dùng vùng nền của ảnh vẫn phân loại được với macro-F1 từ 0.93 đến 0.99 (S2). Mỗi giống được chụp trong một điều kiện riêng, nên mô hình học được cả đặc điểm của nền. Khi ghép quả chuối lên nền của ảnh thuộc lớp khác, macro-F1 của MobileNetV3 giảm từ 1.000 xuống 0.794.

### 6.2 Ưu điểm

- So sánh đầy đủ các phương pháp đã học trên cùng một quy trình đánh giá: 30 thí nghiệm kiểm chứng và ba nhánh mở rộng, 968 dòng kết quả, mỗi nhận định dẫn tới một bảng hoặc hình.
- **Các lựa chọn quyết định kết quả (dữ liệu, đặc trưng, cách ghép, bộ phân lớp, siêu tham số của bộ phân lớp, cấu hình huấn luyện CNN) đều có thực nghiệm so sánh với phương án thay thế**: đặc trưng, cách ghép, bộ phân lớp, k, độ đo, cách chuẩn hóa, cách bình chọn và toán tử cạnh được so trong lưới đầy đủ 2280 cấu hình (mục 5.15.5 tổng hợp từng lựa chọn kèm số liệu); cách chọn cấu hình theo cross-validation được so với chọn theo test (L3); phiên bản dữ liệu được so ở D2; cấu hình huấn luyện của từng CNN được so trong lưới giai thừa L2.
- Quy trình đánh giá chặt: chia tập cố định, tập test chỉ dùng một lần, chọn siêu tham số bằng cross-validation, báo cáo độ lệch chuẩn và khoảng tin cậy, chỉ số chính là macro-F1. Mức lạc quan nếu chọn theo test được đo riêng (0.0000 đến +0.0090 tùy họ đặc trưng).
- Ghi nhận cả các kết quả trái dự đoán và tìm cách giải thích (D1 với HOG, M5, P1, C2, C4, N3, N8), kể cả khi số liệu mới buộc phải sửa cách đọc kết luận cũ (P3, P6 và cách ghép đặc trưng, mục 5.15).
- Phát hiện và đo được thiên lệch theo bối cảnh chụp của bộ dữ liệu (S2), điều mà chỉ nhìn con số accuracy sẽ không thấy.
- Có hai mô hình đúng 371/371 ảnh test, trong đó một mô hình chỉ 4.3 MB và dự đoán 12.5 ms mỗi ảnh trên CPU.
- Chạy lại được toàn bộ bằng một lệnh, seed cố định, trọng số đã huấn luyện có sẵn trong mã nguồn.
- Đối chiếu với bên ngoài: chạy lại phương pháp của bài báo trên cùng bộ dữ liệu (tái hiện 99.49% so với 99.70% công bố) và bản Augmented của tác giả, trên cùng tập test và cùng bộ kiểm tra khó (mục 5.13).
- Chương trình demo cho phép kiểm tra lại các con số trong báo cáo ngay trên giao diện.

### 6.3 Hạn chế

- **Thiên lệch theo bối cảnh chụp (hạn chế lớn nhất).** Chỉ nhìn nền vẫn phân loại được với macro-F1 từ 0.93 đến 0.99 (S2). Con số 1.000 trên test là độ chính xác trên bộ dữ liệu này, không phải độ chính xác nhận diện giống chuối trong điều kiện bất kỳ. Với ảnh chụp ở bối cảnh khác, kết quả có thể thấp hơn nhiều. Đồ án chưa có dữ liệu như vậy để đo.
- **Mỗi quả được chụp nhiều mặt, và cách chia ngẫu nhiên không tách theo quả.** Theo bài báo mô tả dữ liệu [17], mỗi quả chụp từ bốn mặt. Đo được: 20.0% số ảnh có láng giềng gần nhất mang số thứ tự liền kề (nếu ngẫu nhiên thì chỉ 1.0%), và cross-validation chia theo khối ảnh liên tiếp thấp hơn chia ngẫu nhiên từ 0.024 đến 0.069 (mục 5.13.2). Mọi kết quả chia ngẫu nhiên, kể cả bảng ở mục 5.11, vì vậy lạc quan hơn so với khi gặp quả chuối chưa từng thấy. Dữ liệu không có nhãn "quả nào" nên đồ án chưa chia lại được theo quả.
- **Chương trình không từ chối được ảnh ngoài phạm vi.** Đầu ra chỉ có 4 lớp, nên ảnh của giống khác hoặc ảnh không phải chuối vẫn được gán vào một trong 4 giống (mục 3.4).
- **Ảnh gần trùng:** 42 cặp ảnh gần như y hệt, 7 ảnh test có bản gần trùng trong train. Đo được ảnh hưởng không đáng kể, nhưng pHash không bắt được cùng một quả chụp ở tư thế khác, nên con số này là cận dưới.
- Tập test và val nhỏ (371 ảnh). Các mô hình tốt nhất đều trên 0.99 nên không phân biệt được bằng thống kê.
- CNN không dùng cross-validation do giới hạn CPU. Nhiễu giữa các lần huấn luyện mới ước lượng bằng 3 seed cho một mô hình (N3).
- **Còn một số lựa chọn chưa có thực nghiệm so sánh**, nhóm mới chọn theo cấu hình thường dùng: số cụm k = 3 của màu chủ đạo, 64 màu và ngưỡng 1% diện tích của CCV, tỉ lệ chia 70/15/15, bộ tối ưu Adam và lô 32 ảnh. Các đặc trưng màu chủ đạo và CCV không nằm trong cấu hình cuối, nhưng thứ hạng của chúng trong lưới L1 chỉ đúng với các tham số này.
- Lưới đầy đủ L1 còn hai giới hạn. C tốt nhất của cách ghép "chuẩn hóa từng phần" nằm ở mức cao nhất của lưới ở phần lớn số cặp đặc trưng, và nhóm chưa thử C lớn hơn. Ưu thế của k = 1 đo được trên cách chia ngẫu nhiên, chưa kiểm tra trên cách chia theo quả.
- **Lưới L2 chưa được lan tới mọi phần của đồ án.** Biến thể CNN chốt sau L2 chỉ dùng cho bảng kết quả cuối và phân tích lỗi. Các nhánh mở rộng X và T đã huấn luyện CNN theo công thức của bước 4-5, và huấn luyện lại chúng cần nhiều giờ trên CPU, nên các nhánh (kể cả nhánh G ở mục 5.13), các thí nghiệm N6 đến N8, I1, I2, S2 và mô hình `a_lenet` trong demo vẫn dùng biến thể của bước 4-5. Với 4 CNN đã đổi biến thể, số ở mục 5.13 vì vậy không trùng số ở mục 5.11.
- **Quy tắc chọn biến thể CNN không có ngưỡng hòa.** Ba trong bốn lần đổi biến thể sau L2 chỉ chênh 0 đến 2 ảnh val, nằm trong nhiễu giữa các lần huấn luyện. Nhóm không thêm ngưỡng sau khi đã thấy số liệu, nên ba lần đổi này phải được đọc là "không phân biệt được", không phải "tốt hơn". Mỗi ô của lưới cũng mới chạy một seed, và tập test đã được chấm cho hai bộ biến thể CNN.
- Các run mới của L2 được huấn luyện trên máy khác với máy đã sinh các run cũ (cùng mã nguồn, seed và phiên bản thư viện). Nhóm chưa kiểm tra hai máy có cho kết quả giống hệt nhau khi huấn luyện cùng một cấu hình hay không.
- Thí nghiệm L3 chấm 2280 cấu hình trên tập test. Nó chỉ dùng để kiểm chứng quy trình và không cấu hình nào được chọn theo nó, nhưng sau thí nghiệm này tập test không còn là tập "chưa từng được nhìn" đối với hướng truyền thống.
- Phân đoạn chưa có nhãn mask nên chưa tính được IoU và Dice. Mask của bước S1 tràn ra nền ở 5.2% số ảnh. Phần mở rộng dùng mask khác, và S2 chạy lại với mask mới cho cùng kết luận.
- Bộ kiểm tra khó là các phép biến đổi tổng hợp, không thay được ảnh chụp thật ở bối cảnh khác. Biến thể X-b mới chạy 6/9 cấu hình, cách chia ngẫu nhiên của bản Augmented (T-tl) mới chạy 7/9 cấu hình.
- Thông tin về từng giống chuối trong demo (`app/variety_info.json`) còn nhiều mục để trống vì nhóm chưa tìm được nguồn tin cậy.

### 6.4 Hướng phát triển

- Thu thêm ảnh của cả 4 giống trong cùng một bối cảnh chụp, hoặc một tập test chụp ở bối cảnh khác, để đo đúng khả năng nhận diện giống.
- Chia lại dữ liệu theo quả (cần nhãn "quả nào" từ người thu thập) để đo khả năng nhận diện quả chưa từng thấy.
- Thêm lớp "không thuộc 4 giống" để chương trình từ chối được ảnh ngoài phạm vi.
- Kiểm tra hai cách giảm phụ thuộc vào nền đã thử ở nhánh X (tách nền, thay nền ngẫu nhiên) trên ảnh chụp thật ở bối cảnh khác.
- Gán nhãn mask cho khoảng 20 ảnh để tính IoU và Dice cho phần phân đoạn.

### 6.5 Kết luận

Đồ án đã xây dựng được chương trình nhận diện 4 giống chuối từ ảnh và so sánh các phương pháp đã học trong môn CS231 trên cùng một quy trình đánh giá. Trên tập test 371 ảnh, cấu hình truyền thống tốt nhất (Hist H-S + HOG + Logistic Regression) và CNN tốt nhất (MobileNetV3-Small fine-tune) đều đạt macro-F1 1.000.

Các lựa chọn dẫn tới hai cấu hình này đều có thực nghiệm so sánh với phương án thay thế: cấu hình truyền thống đứng hạng 1 trong lưới đầy đủ 2280 cấu hình, và quy trình chọn theo cross-validation cho đúng cấu hình đạt mức cao nhất trên test.

Qua đồ án, nhóm rút ra ba điều. Thứ nhất, một phương pháp tốt hay không phụ thuộc vào việc tính chất của nó có khớp với dữ liệu không: histogram không biết vị trí, HOG không biết màu, CNN học từ đầu cần nhiều dữ liệu, và các thí nghiệm đều cho thấy đúng những điểm đó. Thứ hai, cách đánh giá quan trọng không kém mô hình: tăng cường ảnh trước khi chia tập, hoặc để ảnh của cùng một quả nằm ở cả hai phía, đều làm kết quả đẹp hơn thực tế. Thứ ba, độ chính xác cao trên một bộ dữ liệu chưa nói lên mô hình đã học đúng thứ cần học: ở đây mô hình dựa một phần vào nền ảnh.

Nhóm đã cố gắng làm đầy đủ và kiểm tra kỹ từng kết quả, tuy vậy đồ án vẫn còn những phần chưa đạt như mong muốn. Chỗ còn thiếu rõ nhất là chưa đánh giá được trên ảnh chụp thật ngoài bộ dữ liệu, và chương trình chưa xử lý được ảnh ngoài phạm vi 4 giống.

## 7. Tài liệu tham khảo

### 7.1 Danh mục tài liệu

1. Ferdaus, M. H., Prito, R. H., Rasel, A. A. S., Ahmed, M., Saykot, M. J. H., Shanta, S. S., Akter, S., Das, A. C., Islam, M. M., Hasan, M., Ali, M. S. (2024). *BananaImageBD: A Comprehensive Image Dataset of Common Banana Varieties with Different Ripeness Stages in Bangladesh* (Version 2) [Data set]. Mendeley Data. DOI: 10.17632/ptfscwtnyz.2. Giấy phép CC BY 4.0. https://data.mendeley.com/datasets/ptfscwtnyz/2
2. Bài giảng môn CS231, Nhập môn Thị giác máy tính, Trường Đại học Công nghệ Thông tin, ĐHQG-HCM: ảnh số, đặc trưng màu, phân loại ảnh, KNN và bộ phân lớp tuyến tính, đặc trưng cạnh, HOG, CNN, phân đoạn ảnh, xác định vị trí và phát hiện đối tượng.
3. Swain, M. J., Ballard, D. H. (1991). Color Indexing. *International Journal of Computer Vision*, 7(1), 11-32.
4. Stricker, M., Orengo, M. (1995). Similarity of Color Images. *Proc. SPIE Storage and Retrieval for Image and Video Databases III*.
5. Pass, G., Zabih, R., Miller, J. (1996). Comparing Images Using Color Coherence Vectors. *Proc. ACM Multimedia*.
6. Dalal, N., Triggs, B. (2005). Histograms of Oriented Gradients for Human Detection. *CVPR*.
7. Otsu, N. (1979). A Threshold Selection Method from Gray-Level Histograms. *IEEE Trans. Systems, Man, and Cybernetics*, 9(1), 62-66.
8. Cover, T., Hart, P. (1967). Nearest Neighbor Pattern Classification. *IEEE Trans. Information Theory*, 13(1), 21-27.
9. LeCun, Y., Bottou, L., Bengio, Y., Haffner, P. (1998). Gradient-Based Learning Applied to Document Recognition. *Proceedings of the IEEE*, 86(11).
10. Simonyan, K., Zisserman, A. (2015). Very Deep Convolutional Networks for Large-Scale Image Recognition. *ICLR*. https://arxiv.org/abs/1409.1556
11. He, K., Zhang, X., Ren, S., Sun, J. (2016). Deep Residual Learning for Image Recognition. *CVPR*. https://arxiv.org/abs/1512.03385
12. Howard, A. et al. (2019). Searching for MobileNetV3. *ICCV*. https://arxiv.org/abs/1905.02244
13. Srivastava, N., Hinton, G., Krizhevsky, A., Sutskever, I., Salakhutdinov, R. (2014). Dropout: A Simple Way to Prevent Neural Networks from Overfitting. *JMLR*, 15.
14. Ioffe, S., Szegedy, C. (2015). Batch Normalization: Accelerating Deep Network Training by Reducing Internal Covariate Shift. *ICML*.
15. Telea, A. (2004). An Image Inpainting Technique Based on the Fast Marching Method. *Journal of Graphics Tools*, 9(1).
16. Pedregosa, F. et al. (2011). Scikit-learn: Machine Learning in Python. *JMLR*, 12.
17. Ferdaus, M. H., Prito, R. H., Rasel, A. A. S., Ahmed, M., Saykot, M. J. H., Shanta, S. S., Akter, S., Das, A. C., Islam, M. M., Hasan, M., Ali, M. S. (2025). BananaImageBD: A comprehensive banana image dataset for classification of banana varieties and detection of ripeness stages in Bangladesh. *Data in Brief*, 58, 111239. DOI: 10.1016/j.dib.2024.111239.
18. Ergün, E. (2025). High precision banana variety identification using vision transformer based feature extraction and support vector machine. *Scientific Reports*, 15, 10366. DOI: 10.1038/s41598-025-95466-0.
19. Dosovitskiy, A. et al. (2021). An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale. *ICLR*. https://arxiv.org/abs/2010.11929
20. Iandola, F. N. et al. (2016). SqueezeNet: AlexNet-level accuracy with 50x fewer parameters and <0.5MB model size. *arXiv:1602.07360*.
21. MacQueen, J. (1967). Some Methods for Classification and Analysis of Multivariate Observations. *Proc. Fifth Berkeley Symposium on Mathematical Statistics and Probability*.
22. Gonzalez, R. C., Woods, R. E. (2018). *Digital Image Processing* (4th ed.). Pearson.
23. Bishop, C. M. (2006). *Pattern Recognition and Machine Learning*. Springer.
24. Cortes, C., Vapnik, V. (1995). Support-Vector Networks. *Machine Learning*, 20(3), 273-297.
25. Kingma, D. P., Ba, J. (2015). Adam: A Method for Stochastic Optimization. *ICLR*. https://arxiv.org/abs/1412.6980
26. Deng, J., Dong, W., Socher, R., Li, L.-J., Li, K., Fei-Fei, L. (2009). ImageNet: A Large-Scale Hierarchical Image Database. *CVPR*.
27. Abadi, M. et al. (2016). TensorFlow: A System for Large-Scale Machine Learning. *OSDI*. https://www.tensorflow.org
28. Chollet, F. và cộng sự (2015). Keras. https://keras.io. Trọng số ImageNet của VGG16, ResNet50, MobileNetV3-Small lấy từ Keras Applications: https://keras.io/api/applications/
29. van der Walt, S. et al. (2014). scikit-image: Image Processing in Python. *PeerJ*, 2, e453.
30. Zauner, C. (2010). *Implementation and Benchmarking of Perceptual Image Hash Functions*. Luận văn thạc sĩ, Upper Austria University of Applied Sciences, Hagenberg.
31. Buchner, J. Thư viện ImageHash. https://github.com/JohannesBuchner/imagehash
32. Efron, B. (1979). Bootstrap Methods: Another Look at the Jackknife. *The Annals of Statistics*, 7(1), 1-26.
33. Bradski, G. (2000). The OpenCV Library. *Dr. Dobb's Journal of Software Tools*. https://opencv.org
34. Lemaître, G., Nogueira, F., Aridas, C. K. (2017). Imbalanced-learn: A Python Toolbox to Tackle the Curse of Imbalanced Datasets in Machine Learning. *JMLR*, 18(17), 1-5.
35. Hunter, J. D. (2007). Matplotlib: A 2D Graphics Environment. *Computing in Science & Engineering*, 9(3), 90-95.
36. Abid, A., Abdalla, A., Abid, A., Khan, D., Alfozan, A., Zou, J. (2019). Gradio: Hassle-Free Sharing and Testing of ML Models in the Wild. *arXiv:1906.02569*. https://www.gradio.app
37. Selvaraju, R. R., Cogswell, M., Das, A., Vedantam, R., Parikh, D., Batra, D. (2017). Grad-CAM: Visual Explanations from Deep Networks via Gradient-Based Localization. *ICCV*. https://arxiv.org/abs/1610.02391
38. Paszke, A. et al. (2019). PyTorch: An Imperative Style, High-Performance Deep Learning Library. *NeurIPS*. Trọng số ViT-B/16 và SqueezeNet 1.1 lấy từ torchvision: https://pytorch.org/vision/stable/models.html
39. Szeliski, R. (2022). *Computer Vision: Algorithms and Applications* (2nd ed.). Springer. https://szeliski.org/Book/
40. Harris, C. R. et al. (2020). Array Programming with NumPy. *Nature*, 585, 357-362.

### 7.2 Nguồn của dữ liệu, hình ảnh và những phần nhóm sử dụng lại

- **Dữ liệu:** toàn bộ ảnh chuối trong báo cáo, slide và chương trình demo lấy từ bộ BananaImageBD [1], giấy phép CC BY 4.0. Thông tin về cách thu thập dữ liệu lấy từ bài báo [17].
- **Hình và bảng:** các biểu đồ, sơ đồ và bảng số liệu trong báo cáo do code của nhóm sinh ra từ dữ liệu [1] (file gốc nằm trong `results/`). Ảnh chụp màn hình là giao diện chương trình demo của nhóm.
- **Mô hình huấn luyện sẵn:** VGG16, ResNet50, MobileNetV3-Small dùng trọng số ImageNet do Keras cung cấp [28]. ViT-B/16 và SqueezeNet 1.1 dùng trọng số do torchvision cung cấp [38]. Nhóm không tự thiết kế các kiến trúc này, chỉ sử dụng lại theo cách mô tả ở mục 4.3 và 5.13.4.
- **Thư viện:** các bộ phân lớp (KNN, Logistic Regression, Linear SVM), k-means, cross-validation dùng cài đặt của scikit-learn [16]. Các phép xử lý ảnh cơ bản dùng OpenCV [33]. Giao diện demo dùng Gradio [36]. HOG, CCV, moment màu, vector cạnh, Grad-CAM và các thí nghiệm do nhóm tự cài đặt dựa trên mô tả trong bài giảng [2] và các bài báo gốc [4], [5], [6], [37].
- **Phương pháp đối chiếu:** nhánh B chạy lại phương pháp của bài báo [18] theo mô tả trong bài báo. Nhóm không dùng mã nguồn của tác giả.
- **Mẫu slide:** màu sắc và logo theo nhận diện của Trường Đại học Công nghệ Thông tin.

### 7.3 Công cụ và sự hỗ trợ khác trong quá trình thực hiện

(Nhóm tự điền: các công cụ, tài liệu hướng dẫn, trang web hoặc người đã hỗ trợ nhóm trong quá trình làm đồ án.)


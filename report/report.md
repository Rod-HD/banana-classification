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
| 1 | Nguyễn Thái Duy | 24520390 |
| 2 | Hoàng Quốc Duy | 24520373 |
| 3 | Nguyễn Anh Khoa | 24520819 |

Mã nguồn: https://github.com/Rod-HD/banana-classification

TP. Hồ Chí Minh, tháng 12 năm 2026

<!-- /cover -->

## Mục lục

1. Thông tin thành viên và mức độ hoàn thành
2. Lý do chọn đề tài và tầm quan trọng của bài toán
3. Phát biểu bài toán
4. Phương pháp giải quyết
5. Kết quả thực nghiệm
6. Đánh giá, nhận xét và kết luận
7. Tài liệu tham khảo

Quy ước trong báo cáo: số thập phân viết bằng dấu chấm (ví dụ 0.9964 trong `results/select_traditional/table_selected.md`). Kích thước ảnh ghi theo thứ tự chiều rộng × chiều cao. Mọi con số lấy từ các file trong thư mục `results/` do code của đồ án sinh ra: bảng chép từ kết quả ghi đường dẫn file gốc ở tên bảng, hình nằm trong `results/figures/`. Bảng chép tự động giữ đúng số chữ số thập phân của file nguồn (có bảng 3 chữ số, có bảng 4 chữ số). Cách chạy lại toàn bộ thí nghiệm: `bash scripts/run_all.sh` (xem file README trong mã nguồn).

<!-- pagebreak -->

## 1. Thông tin thành viên và mức độ hoàn thành

Lớp CS231.R12, môn Nhập môn Thị giác máy tính. Phần thực nghiệm chia làm ba phần theo nhóm phương pháp, theo thứ tự trình bày. Mỗi người phụ trách 4 mảng kiến thức và 2 mô hình cuối. Phần chung (lý do, bài toán, dữ liệu, độ đo, đánh giá cuối, nhánh G, demo, kết luận) do cả nhóm làm và không tính vào khối lượng của ai; khi trình bày, mỗi người nói một số khối của phần chung (cột cuối).

<!-- NHOM-XAC-NHAN -->

| STT | Họ và tên | MSSV | Công việc phụ trách | Mức độ hoàn thành | Khối chung trình bày |
|---|---|---|---|---|---|
| 1 | Nguyễn Thái Duy | 24520390 | Phần 1. Mảng: đặc trưng màu; toán tử cạnh; KNN; phân đoạn (ngưỡng, Otsu). Thí nghiệm M1-M6, C1, P1-P4, S1, S2, lưới L1 họ màu và họ cạnh, L5, L6, L10. Mô hình `trad_color`, `trad_edge` | 100% | dữ liệu, chia dữ liệu, độ đo |
| 2 | Hoàng Quốc Duy | 24520373 | Phần 2. Mảng: HOG; Logistic Regression; ghép đặc trưng; đánh giá và chọn mô hình (I1, L3, quy tắc 1 ĐLC). Thí nghiệm C2-C5, P5, P6, I1, L3, lưới L1 họ HOG và ghép, chốt cấu hình truyền thống, L4a-L4c. Mô hình `trad_hog`, `trad_fusion` | 100% | mở đầu, bài toán, tổng quan; tổng kết, kết luận, tài liệu tham khảo |
| 3 | Nguyễn Anh Khoa | 24520819 | Phần 3. Mảng: LeNet; huấn luyện (SGD momentum, Adam, lr, lô, dừng sớm); transfer learning VGG16 và embedding; Grad-CAM, độ bền, S2 với CNN. Thí nghiệm N1, N2, N7, N8, L9, L11-L14, S2 với CNN. Mô hình `a_lenet`, `a_vgg16` | 100% | so sánh mô hình, độ bền (nhánh G), khác tài liệu tham khảo, demo |

Bảng: Phân công và mức độ hoàn thành của từng thành viên

Nhóm xác nhận ba thành viên có mức độ hoàn thành như nhau (bảng trên).

Mức độ hoàn thành chung của đồ án: **100%**

Các thành phần của đồ án:

| Thành phần | Vị trí |
|---|---|
| Báo cáo tổng kết | file này (`report/report.pdf`, `report/report.docx`) |
| Mã nguồn | https://github.com/Rod-HD/banana-classification |
| Slide trình bày | Bản nộp: `slides/bao-cao-do-an-nop.pdf`, chỉ có các trang chính. Bản đủ: `slides/bao-cao-do-an.pdf`, thêm phụ lục để trả lời câu hỏi. Dựng bằng Beamer LaTeX, nguồn ở `slides/bao-cao-do-an.tex`. Lời nói từng trang: `docs/kich-ban-thuyet-trinh.md` |
| Chương trình demo | `app/app.py` (chạy bằng lệnh `python app/app.py`) |
| Notebook của từng phần | `notebooks/phan1_thaiduy.ipynb`, `notebooks/phan2_quocduy.ipynb`, `notebooks/phan3_khoa.ipynb`, `notebooks/chung.ipynb` |
| Kết quả thực nghiệm | thư mục `results/` (bảng, hình, số liệu thô) |
| Nhật ký thực nghiệm | `docs/nhat-ky-thuc-nghiem.md` |

Bảng: Các thành phần của đồ án

## 2. Lý do chọn đề tài và tầm quan trọng của bài toán

### 2.1 Bối cảnh

Chuối có nhiều giống, mỗi giống khác nhau về hình dáng, màu vỏ, giá bán và cách dùng. Ở chợ đầu mối và cửa hàng trái cây, việc nhận ra giống chuối hiện vẫn dựa vào mắt và kinh nghiệm của người bán. Người không quen thì khó phân biệt, nhất là khi các giống có kích thước gần nhau hoặc khi quả đã chín và vỏ ngả cùng một màu vàng.

Bộ dữ liệu BananaImageBD do nhóm tác giả của East West University (Bangladesh) thu thập từ chính các chợ đầu mối và cửa hàng bán lẻ ở Dhaka và Rangpur. Theo mô tả của tác giả, bốn giống trong bộ dữ liệu là bốn giống chuối phổ biến nhất ở Bangladesh, và bộ dữ liệu nhắm tới các ứng dụng nông nghiệp chính xác, chế biến thực phẩm và quản lý chuỗi cung ứng [1], [13]. Một chương trình nhận ra giống chuối từ ảnh chụp có thể dùng ở khâu phân loại hàng, kiểm tra hàng nhập, hoặc giúp người mua tra cứu.

### 2.2 Lý do nhóm chọn đề tài

Trong các bài toán thuộc phạm vi môn học (phân loại ảnh, xác định vị trí, phát hiện đối tượng, phân đoạn), nhóm chọn phân loại ảnh vì đây là bài toán mà hầu hết kiến thức của môn học đều áp dụng được: đặc trưng màu, đặc trưng cạnh, HOG, KNN, Logistic Regression và CNN. Bộ ảnh giống chuối phù hợp để so sánh các phương pháp đó vì ba lý do:

- Bốn giống khác nhau cả về màu vỏ lẫn hình dạng quả, nên có thể trả lời bằng thực nghiệm câu hỏi "đặc trưng màu hay đặc trưng hình dạng quan trọng hơn".
- Dữ liệu nhỏ (2471 ảnh) và mất cân bằng (lớp nhiều ảnh nhất gấp 2.2 lần lớp ít ảnh nhất). Đây là hoàn cảnh mà các hiện tượng đã học như quá khớp, lợi ích của transfer learning và ảnh hưởng của mất cân bằng dữ liệu thể hiện rõ.
- Mỗi ảnh chụp một quả trên nền trơn, nên áp dụng được cả các kỹ thuật phân đoạn tách nền, và kiểm tra được mô hình đang dựa vào quả chuối hay dựa vào nền ảnh.

### 2.3 Cơ sở thực hiện

- **Dữ liệu:** bộ BananaImageBD được công bố công khai trên Mendeley Data với giấy phép CC BY 4.0, có bài báo mô tả cách thu thập [1], [13].
- **Kết quả đối chiếu:** đã có một bài báo công bố kết quả phân loại trên chính bộ dữ liệu này [14], nên nhóm có mốc để so sánh cách đánh giá (mục 5.11).
- **Kiến thức:** phương pháp dùng trong đồ án nằm trong nội dung bài giảng của môn học [2]. Vài kỹ thuật phụ ngoài bài giảng (Grad-CAM, momentum của SGD, dừng sớm, khoảng cách Hellinger, K-D Tree và Ball Tree, bootstrap) được liệt kê kèm lý do và nguồn ở mục 4.1.
- **Tài nguyên:** bộ dữ liệu nhỏ (2471 ảnh kích thước 256 × 256), nên mọi thí nghiệm chạy được trên máy tính cá nhân với GPU phổ thông (mục 4.3.3, 5.3).

### 2.4 Mục tiêu của đồ án

1. Xây dựng chương trình nhận một ảnh quả chuối và trả về giống chuối cùng xác suất của từng giống.
2. Thử các phương pháp đã học áp dụng được cho phân loại ảnh, so sánh chúng trên cùng một quy trình đánh giá, và giải thích kết quả bằng tính chất của từng phương pháp.
3. Kiểm tra mức độ đáng tin của kết quả: mô hình có dựa vào quả chuối không, kết quả có bị thổi phồng do cách chia dữ liệu hay do cách chọn cấu hình không.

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

![Minh họa bài toán: mỗi hàng là một ảnh trong tập test của bộ BananaImageBD [1] đi qua mô hình f (ở đây là a_lenet, LeNet của đồ án), cho ra xác suất của 4 lớp và nhãn dự đoán](../results/figures/problem_io.png)

### 3.4 Ràng buộc và phạm vi

- **Ảnh vào chụp một quả chuối** đã tách khỏi nải, đặt trên nền trơn, giống điều kiện thu thập của bộ dữ liệu.
- **Quả chuối thuộc một trong 4 giống** của tập nhãn C. Đầu ra của f chỉ gồm 4 lớp, không có lớp "khác". Vì vậy với một ảnh nằm ngoài phạm vi (giống chuối khác, một loại quả khác, hoặc ảnh không có chuối), chương trình vẫn chạy và vẫn trả về một trong 4 giống. Kết quả đó đúng với ràng buộc của bài toán nhưng không có ý nghĩa sử dụng. Muốn chương trình từ chối ảnh ngoài phạm vi thì phải phát biểu lại bài toán với lớp thứ năm "không thuộc 4 giống" và thu thêm dữ liệu cho lớp đó, phần này đồ án chưa làm.
- **Không xác định vị trí quả chuối** trong ảnh (không phải bài toán xác định vị trí hay phát hiện đối tượng), **không phân loại độ chín** và không xác định hàm lượng dinh dưỡng.

## 4. Phương pháp giải quyết

### 4.1 Tổng quan

Đồ án giải bài toán theo hai hướng, dùng chung một cách chia dữ liệu và một bộ độ đo để so sánh được với nhau:

- **Hướng truyền thống:** rút từ mỗi ảnh một feature vector do con người thiết kế (màu, cạnh, HOG), rồi đưa vào một bộ phân lớp (KNN hoặc Logistic Regression).
- **Hướng học sâu:** dùng mạng nơ-ron tích chập (CNN), mạng tự học đặc trưng từ dữ liệu: LeNet học từ đầu và VGG16 transfer learning với phần thân đóng băng, đúng hai ví dụ của bài giảng.

![Sơ đồ tổng quan hai hướng giải quyết (hình do nhóm tự vẽ)](../results/figures/method_overview.png)

Mỗi phương pháp có một người phụ trách (người viết code, chạy thí nghiệm và trình bày phần đó):

| Phương pháp | Người phụ trách | Bài giảng [2] hay nguồn ngoài bài giảng |
|---|---|---|
| Đặc trưng màu: histogram RGB, HSV, H-S, moment màu, màu chủ đạo, CCV | Nguyễn Thái Duy | bài giảng đặc trưng màu |
| KNN, khoảng cách Euclidean và Manhattan | Nguyễn Thái Duy | bài giảng phân loại ảnh và KNN |
| Khoảng cách Hellinger; K-D Tree và Ball Tree | Nguyễn Thái Duy | ngoài bài giảng [37], [47], [48] |
| Phân đoạn: ngưỡng toàn cục, Otsu, ngưỡng thích nghi, k-means | Nguyễn Thái Duy | bài giảng phân đoạn ảnh [7] |
| Hậu xử lý mask sau Otsu trên khoảng cách màu | Nguyễn Thái Duy | nhóm thêm |
| Vector cạnh: Roberts, Prewitt, Sobel, Laplacian | Nguyễn Thái Duy | bài giảng đặc trưng cạnh |
| HOG | Hoàng Quốc Duy | bài giảng HOG |
| Logistic Regression | Hoàng Quốc Duy | bài giảng bộ phân lớp tuyến tính |
| Chuẩn hóa và ghép đặc trưng (chuẩn hóa từng phần) | Hoàng Quốc Duy | bài giảng (chuẩn hóa, ghép); cách chia theo số chiều do nhóm đề xuất |
| Độ đo: accuracy, precision, recall, F1, macro-F1, ma trận nhầm lẫn | phần chung; thí nghiệm I1: Hoàng Quốc Duy | bài giảng độ đo |
| LeNet (`a_lenet`) | Nguyễn Anh Khoa | bài giảng CNN |
| VGG16 transfer learning, đóng băng (`a_vgg16`) | Nguyễn Anh Khoa | bài giảng CNN, phần transfer learning |
| Bộ tối ưu Adam, SGD | Nguyễn Anh Khoa | bài giảng CNN [18] |
| Momentum 0.9 của SGD; dừng sớm | Nguyễn Anh Khoa | ngoài bài giảng [45], [46] |
| Grad-CAM | Nguyễn Anh Khoa | ngoài bài giảng [29] |
| Quy tắc chọn 1 ĐLC; L3 | Hoàng Quốc Duy | quy tắc do nhóm ghi trước khi chạy (mục 4.6) |
| Bootstrap khoảng tin cậy 95%; bộ kiểm tra khó và điểm bền | phần chung | ngoài bài giảng [25]; điểm bền do nhóm định nghĩa |

Bảng: Phương pháp, người phụ trách và nguồn

**Cách trình bày.** Mỗi phương pháp ở mục 4.2 đến 4.4 có hai đoạn:

- **Ý tưởng:** phương pháp là gì, trong hai hoặc ba câu, kèm nguồn. Với phương pháp đã học trong bài giảng [2], báo cáo chỉ nhắc lại ý chính, không trình bày lại chi tiết. Kỹ thuật ngoài bài giảng được giới thiệu ngắn, kèm lý do dùng và nguồn.
- **Cách nhóm áp dụng:** cấu hình cụ thể, thang giá trị của ảnh, file code, và chỗ nhóm làm khác bài giảng.

**Tham số đặt ở đâu.** Tham số của đặc trưng, bộ phân lớp, CNN, phân đoạn và các lưới nằm trong một file, `src/params.py`. Tham số của các phép biến đổi ảnh (σ của nhiễu, hệ số V, góc xoay, tỉ lệ che) nằm ở `TRANSFORMS` trong `src/core/transforms.py`; momentum 0.9 đặt trong `src/models/cnn/train.py`. Các hàm thuật toán lấy giá trị mặc định từ file này. Báo cáo ghi tên khóa trong file đó cạnh mỗi giá trị, ví dụ `HSV_BINS = (8, 8, 8)`.

Mỗi lựa chọn chính trong đồ án (đặc trưng nào, tham số nào, bộ phân lớp nào, chuẩn hóa và ghép ra sao, kích thước ảnh, learning rate, bộ tối ưu, kích thước lô) đều có thực nghiệm so sánh với các phương án thay thế, theo hai lớp:

- **Từng yếu tố một:** nêu tính chất của phương pháp, nêu dự đoán, rồi làm thí nghiệm để xem dự đoán có đúng không. Có 26 thí nghiệm kiểu này (mục 5.4 đến 5.7), kết quả nào trái dự đoán cũng được ghi lại.
- **Mọi tổ hợp cùng lúc (lưới đầy đủ):** lưới L1 gồm mọi tổ hợp đặc trưng × bộ phân lớp × siêu tham số của hướng truyền thống, các lưới bổ sung L4a-L4c, L5, L6, L10 lấp những yếu tố L1 chưa có, và lưới L11-L14 của CNN (mỗi ô 3 seed). Mỗi lưới kiểm tra cấu hình đã chốt có đứng đầu khi so với mọi phương án thay thế hay không, theo quy tắc chọn ghi trước khi chạy (mục 4.6).

**Thuật ngữ.** Báo cáo dùng các thuật ngữ của bài giảng [2] mà không định nghĩa lại: *feature vector* cho đặc trưng thủ công (màu, cạnh, HOG), *embedding* cho vector lấy từ mạng học sâu, *đặc trưng toàn cục* và *đặc trưng cục bộ*. Mục 4.5 xếp từng phương pháp của đồ án vào các loại này.

**Thang giá trị của ảnh đầu vào.** Mọi mô hình đọc cùng một ảnh RGB, rồi mỗi thành phần đưa ảnh về thang riêng của nó. Bảng dưới đây lấy từ code (bản ghi lại ở `INPUT_SCALE` trong `src/params.py`):

| Thành phần | Thang giá trị | Nơi trong code |
|---|---|---|
| Ảnh đọc vào, mọi mô hình | RGB uint8, 0 đến 255, resize về 256 × 256 bằng `cv2.INTER_AREA` (`IMG_SIZE = 256`) | `read_rgb` trong `src/core/data.py` |
| Histogram RGB, HSV, H-S | đếm trên thang 0 đến 255 (kênh H của OpenCV: 0 đến 179), chia tổng bằng 1; trước bộ phân lớp: z-score | `src/features/color.py` |
| Moment màu | H/179, S/255, V/255, tức 0 đến 1 | `color_moments` |
| Màu chủ đạo | RGB/255, tức 0 đến 1 | `dominant_colors` |
| CCV | lượng tử hóa trên thang 0 đến 255, chia cho số điểm ảnh | `ccv` |
| Vector cạnh | ảnh xám 0 đến 255, không chia; z-score trước bộ phân lớp | `src/features/edge.py` |
| HOG | ảnh xám 0 đến 255; chuẩn hóa L2 theo block nên không phụ thuộc thang | `src/features/hog.py` |
| `a_lenet` | 0 đến 255 vào mô hình, lớp `Rescaling(1/255)` trong mô hình đưa về 0 đến 1 | `src/models/cnn/models.py` |
| `a_vgg16` (và embedding VGG16 của L9) | 0 đến 255, trừ trung bình ImageNet từng kênh (`IMAGENET_MEAN_RGB`), không chia 255; kernel tích chập đầu tiên được đảo trục kênh vì trọng số gốc học trên ảnh BGR | `vgg16_features` |

Bảng: Thang giá trị của ảnh đầu vào ở từng thành phần (`INPUT_SCALE` trong `src/params.py`)

### 4.2 Hướng truyền thống: feature vector và bộ phân lớp

#### 4.2.1 Histogram màu

**Ý tưởng.** Histogram màu đếm số điểm ảnh rơi vào từng khoảng màu, nên cho biết ảnh có những màu gì và nhiều đến đâu, bỏ qua vị trí của chúng [2], [3]. Không gian màu HSV [35] tách sắc màu (H) và độ bão hòa (S) khỏi độ sáng (V).

**Cách nhóm áp dụng** (`src/features/color.py`):

- Hist RGB: mỗi kênh `RGB_BINS = 32` bin, ghép 3 kênh thành vector 96 chiều.
- Hist HSV: histogram 3 chiều với `HSV_BINS = (8, 8, 8)` bin cho (H, S, V), thành 512 chiều. HSV theo quy ước của OpenCV: H thuộc [0, 180), S và V thuộc [0, 256).
- Hist H-S: chỉ dùng hai kênh H và S với `HS_BINS = (8, 8)` bin, thành 64 chiều, bỏ hẳn kênh độ sáng V. Đây là chỗ nhóm khác bài giảng. Lý do: thí nghiệm M2 cho thấy histogram HSV đủ 3 kênh vẫn sụt 0.33 đến 0.67 khi ảnh đổi độ sáng, còn bản H-S sụt không quá 0.027.
- Mỗi histogram được chia cho tổng của nó; Hist RGB chia riêng từng kênh, nên vector 96 chiều có tổng bằng 3. Trước bộ phân lớp, mỗi chiều được chuẩn hóa (mục 4.2.7).
- Số bin được chọn bằng thí nghiệm M3 với bộ phân lớp cố định, rồi kiểm lại bằng lưới L6 với đủ lưới bộ phân lớp (mục 5.5.5).

#### 4.2.2 Moment màu

**Ý tưởng.** Tóm tắt phân bố màu của mỗi kênh bằng vài moment thống kê thay vì cả histogram [2], [4].

**Cách nhóm áp dụng** (`color_moments` trong `src/features/color.py`). Đổi ảnh sang HSV, chia về đoạn [0, 1] (H/179, S/255, V/255), rồi tính ba moment (trung bình, độ lệch chuẩn, độ lệch) trên mỗi kênh, được vector 9 chiều.

#### 4.2.3 Màu chủ đạo

**Ý tưởng.** Gom các điểm ảnh thành vài cụm màu bằng k-means [2], [15]. Tâm của mỗi cụm và tỉ lệ điểm ảnh thuộc cụm đó là các màu chủ đạo của ảnh.

**Cách nhóm áp dụng** (`dominant_colors`). Thu nhỏ ảnh về 64 × 64 (`DOMINANT_SIZE = 64`), chia giá trị RGB cho 255, chạy k-means của OpenCV với `DOMINANT_K = 3` cụm, khởi tạo k-means++ [36], 3 lần khởi tạo, seed 42. Mỗi cụm cho 4 số (tỉ lệ điểm ảnh, R, G, B), các cụm sắp theo tỉ lệ giảm dần, được vector 12 chiều. Số cụm k được dò lại trong {2, 3, 4, 5, 8} ở lưới L10 (`DOMINANT_GRID`).

#### 4.2.4 Color Coherence Vector (CCV)

**Ý tưởng.** CCV tách mỗi bin màu thành hai phần: điểm ảnh nằm trong vùng liên thông lớn (liên kết) và điểm ảnh rời rạc (không liên kết), nhờ đó giữ được một phần thông tin không gian mà histogram bỏ đi [2], [5].

**Cách nhóm áp dụng** (`ccv`). Làm mờ ảnh bằng bộ lọc trung bình 3 × 3, lượng tử hóa mỗi kênh RGB còn `CCV_LEVELS` mức, coi vùng liên thông 8 hướng có diện tích từ `CCV_TAU` diện tích ảnh trở lên là liên kết. Mỗi màu cho 2 số (chia cho số điểm ảnh). Mặc định `CCV_LEVELS = 4` (64 màu, 128 chiều), `CCV_TAU = 0.01` (1%) dùng cho các thí nghiệm từng yếu tố và lưới L1. Lưới L10 dò số mức {2, 4, 8} × ngưỡng {0.5%, 1%, 2%} (`CCV_GRID`); cấu hình màu cuối cùng (`trad_color`) dùng 8 mức mỗi kênh (512 màu, 1024 chiều) và ngưỡng 0.5% (mục 5.5.6).

#### 4.2.5 Đặc trưng cạnh

**Ý tưởng.** Cạnh là nơi độ sáng thay đổi nhanh. Độ lớn gradient được tính bằng tích chập ảnh với các mặt nạ đạo hàm [2], [16]: Roberts dùng mặt nạ 2 × 2 [31]; Prewitt [32] và Sobel [33] dùng mặt nạ 3 × 3 có làm trơn; Laplacian là đạo hàm bậc hai, được Marr và Hildreth dùng để tìm cạnh [34].

**Cách nhóm áp dụng** (`src/features/edge.py`). Chuyển ảnh sang xám 256 × 256 (thang 0 đến 255, không chia), tính độ lớn gradient bằng từng toán tử trong `EDGE_OPS = ("roberts", "prewitt", "sobel", "laplacian")`, rồi cộng độ lớn gradient theo từng hàng và từng cột: 256 tổng theo hàng và 256 tổng theo cột, tức 512 chiều. Trước bộ phân lớp, vector được chuẩn hóa z-score. Nhóm chạy cả bốn toán tử. Toán tử dùng cho cấu hình cuối (Roberts) được chọn bằng thực nghiệm (thí nghiệm C1 và lưới L1), không chọn trước. Mặc định của hàm là `EDGE_OP = "sobel"`, dùng ở các thí nghiệm đổi từng yếu tố.

#### 4.2.6 HOG (Histogram of Oriented Gradients)

**Ý tưởng.** HOG chia ảnh thành các ô nhỏ (cell), lập histogram hướng gradient trong mỗi ô có trọng số theo độ lớn gradient, rồi chuẩn hóa theo từng khối ô (block) để bớt phụ thuộc vào độ sáng [2], [6].

**Cách nhóm áp dụng** (`src/features/hog.py`). Nhóm giữ đúng tham số của bài giảng, `HOG = dict(size=(64, 128), cell=8, bins=9, block=2, norm="L2")`: ảnh xám 64 × 128 (thang 0 đến 255), cell 8 × 8, 9 bin hướng không dấu, độ lớn gradient chia cho hai bin gần nhất, block 2 × 2 cell trượt mỗi lần 1 cell, chuẩn hóa L2 từng block, vector 7 × 15 × 36 = 3780 chiều. Thí nghiệm C3 và lưới L4c thử 11 bộ tham số khác (`HOG_GRID`); không bộ nào hơn bộ của bài giảng quá độ lệch chuẩn.

**Khác bài giảng.** Nhóm tự cài đặt HOG thay vì gọi thư viện, để có thể bỏ bước chuẩn hóa block trong thí nghiệm C2. Khi tắt chia phiếu cho hai bin (`soft=False`, mỗi điểm ảnh bỏ phiếu cho một bin như thư viện), kết quả lệch hàm `skimage.feature.hog` của scikit-image [22] nhiều nhất 2.2·10⁻⁷ (kiểm bằng `python -m src.features.hog`). Cấu hình của đồ án chia phiếu cho hai bin gần nhất như bài giảng, nên không trùng thư viện.

#### 4.2.7 Chuẩn hóa, ghép đặc trưng và độ đo khoảng cách

**Ý tưởng.** Các chiều của một feature vector có thang đo khác nhau, nên chiều có giá trị lớn sẽ chi phối khoảng cách nếu không chuẩn hóa. Khi ghép hai feature vector có số chiều chênh lệch, phần nhiều chiều dễ lấn át phần ít chiều. Khoảng cách Hellinger nằm ngoài bài giảng: đó là khoảng cách Euclidean tính trên căn bậc hai của histogram đã chuẩn hóa tổng bằng 1 [37] (cùng độ đo với phương án Hellinger trong hàm so sánh histogram của OpenCV [26], sai khác một hằng số nhân), chỉ dùng được cho đặc trưng không âm.

**Cách nhóm áp dụng** (hàm `make_scaler` và lớp `BlockScaler` trong `src/models/traditional.py`):

- **Chuẩn hóa trước khi đo khoảng cách.** Ba cách: z-score từng chiều (trừ trung bình, chia độ lệch chuẩn tính trên phần huấn luyện), chuẩn hóa về vector đơn vị, và Hellinger. Thí nghiệm P2 và lưới L1 so ba cách trên từng đặc trưng.
- **Độ đo khoảng cách cho KNN:** bốn cặp chuẩn hóa và độ đo trong `KNN_SCALINGS`: z-score + Euclidean, z-score + Manhattan, vector đơn vị + Euclidean, Hellinger. Vector đơn vị chỉ dùng cho đặc trưng đơn, Hellinger chỉ dùng cho đặc trưng dạng histogram. Lý do thêm Hellinger: nó không chia cho độ lệch chuẩn của từng bin nên không khuếch đại các bin hiếm như z-score (đo ở thí nghiệm C4).
- **Ghép đặc trưng màu với đặc trưng hình dạng (chuẩn hóa từng phần, nhóm đề xuất):** mỗi phần được chuẩn hóa z-score rồi chia cho căn bậc hai số chiều của phần đó. Lý do: sau z-score mỗi chiều có phương sai 1, nên bình phương khoảng cách Euclidean của một phần tỉ lệ với số chiều của nó, và phần HOG (3780 chiều) góp gấp 59 lần phần Hist H-S (64 chiều). Chia cho căn bậc hai số chiều đưa hai phần về cùng mức đóng góp. Phương án thay thế là ghép thẳng rồi z-score chung. Lưới L1 so hai cách trên 30 cặp đặc trưng và 2 bộ phân lớp (mục 5.6.3). Kết quả cần lưu ý: với Logistic Regression, phép chia này làm đổi mức điều chuẩn, nên phải chọn lại C.

#### 4.2.8 KNN

**Ý tưởng.** KNN gán cho ảnh cần phân loại nhãn chiếm đa số trong k ảnh huấn luyện gần nó nhất theo một độ đo khoảng cách. KNN không có bước học tham số, chỉ lưu lại tập huấn luyện [2], [8].

**Cách nhóm áp dụng** (`make_clf("knn")` trong `src/models/traditional.py`, cài đặt của scikit-learn [12]). Nhóm khảo sát số láng giềng `KNN_K = (1, 3, 5, 7, 9)`, cách bình chọn `KNN_WEIGHTS = ("uniform", "distance")` (số đông, hoặc ưu tiên điểm gần với trọng số nghịch đảo khoảng cách), bốn cặp chuẩn hóa và độ đo `KNN_SCALINGS` (mục 4.2.7), và tìm láng giềng trực tiếp (`algorithm="brute"` trong `KNN_DEFAULT`). Thí nghiệm P4 so thêm hai cấu trúc tìm láng giềng ngoài bài giảng: K-D Tree [47] (chia không gian bằng các siêu phẳng vuông góc trục) và Ball Tree [48] (chia theo các hình cầu lồng nhau). Lý do: kiểm tra chúng có đổi kết quả hay chỉ đổi thời gian.

#### 4.2.9 Logistic Regression

**Ý tưởng.** Logistic Regression học một hàm tuyến tính cho mỗi lớp rồi đưa qua softmax để ra xác suất của từng lớp [2], [17]. Hệ số C cân bằng giữa khớp dữ liệu và điều chuẩn: C càng nhỏ thì điều chuẩn càng mạnh.

**Cách nhóm áp dụng** (`make_clf("logreg")` trong `src/models/traditional.py`, cài đặt của scikit-learn [12]): bản đa lớp (softmax thay cho sigmoid), điều chuẩn L2, tối đa 2000 vòng lặp (`LOGREG_DEFAULT`), C thuộc `LOGREG_C = (0.01, 0.1, 1.0, 10.0, 100.0)`. C tốt nhất của cấu hình ghép nằm ở biên trên của lưới, nên lưới bổ sung L4a thêm `LOGREG_C_EXT = (1000.0, 10000.0)`. Logistic Regression cho ra vector xác suất, đúng đầu ra mà phát biểu bài toán yêu cầu (mục 3.2); KNN với k = 1 chỉ cho xác suất 0 hoặc 1.

Siêu tham số của từng bộ phân lớp không chọn trước mà chọn bằng lưới đầy đủ (mục 5.5.5 và 5.6.3).

### 4.3 Hướng học sâu: CNN

Mọi CNN nhận ảnh RGB 0 đến 255 và tự chuẩn hóa bên trong mô hình (bảng thang giá trị ở mục 4.1). Kích thước ảnh vào mặc định ở `CNN_INPUT_SIZE`, cấu hình huấn luyện mặc định ở `CNN_TRAIN`, biến thể dùng cho bảng kết quả cuối ở `CNN_FINAL` (đều trong `src/params.py`). Code ở `src/models/cnn/`.

#### 4.3.1 LeNet

**Ý tưởng.** LeNet xếp xen kẽ lớp tích chập và lớp gộp để mạng tự học đặc trưng từ điểm ảnh, rồi phân lớp bằng các lớp kết nối đầy đủ [2], [9].

**Cách nhóm áp dụng.** Mô hình `a_lenet` giữ kiến trúc LeNet (bảng dưới), học từ đầu. Khác LeNet gốc: ảnh vào là ảnh màu và lớp ra có 4 lớp. Ảnh 0 đến 255 qua lớp `Rescaling(1/255)` trong mô hình thành 0 đến 1. Kích thước ảnh vào không chọn trước mà chọn trong ba mức 32, 64, 128 bằng lưới L11 (mặc định của code là 64, `CNN_INPUT_SIZE["a_lenet"] = 64`). Biến thể dùng cho bảng kết quả cuối (`CNN_FINAL["a_lenet"]`, run `a_lenet_s128_sgd1e-3_b16`) có ảnh vào 128 × 128, SGD lr 1e-3, lô 16, được chọn qua L11 và L13 (mục 5.7.3, 5.7.4); với ảnh 128 × 128 mô hình có 1628216 tham số.

#### 4.3.2 VGG16 với transfer learning

**Ý tưởng.** Transfer learning dùng lại phần thân của một mạng đã học trên tập ảnh lớn (ImageNet [19]) làm bộ rút đặc trưng, và chỉ học phần đầu mới cho bài toán của mình [2], [10]. Cách này dựa trên việc đặc trưng ở các lớp đầu của CNN mang tính tổng quát, chuyển được sang dữ liệu khác [41].

**Cách nhóm áp dụng.** Mô hình `a_vgg16` làm theo ví dụ transfer learning của bài giảng: giữ và đóng băng phần tích chập của VGG16 với trọng số ImageNet của Keras [21] làm bộ rút đặc trưng (ảnh 224 × 224 cho ra bản đồ đặc trưng 7 × 7 × 512), bỏ 3 lớp kết nối đầy đủ, thêm phần đầu mới gồm Flatten, Dense(1024), Dense(256) và Softmax(4). Ảnh vào giữ thang 0 đến 255 và được trừ trung bình ImageNet của từng kênh (`IMAGENET_MEAN_RGB`), không chia 255, đúng cách chuẩn hóa mà trọng số gốc được học. Bản đồ đặc trưng của phần thân được tính một lần rồi lưu lại, chỉ phần đầu mới được huấn luyện. Khác bài giảng: lớp ra có 4 lớp; learning rate được chọn trong bốn mức từ 1e-5 đến 1e-2 bằng lưới L12, bộ tối ưu và kích thước lô bằng lưới L14. Biến thể chốt (`CNN_FINAL["a_vgg16"]`, run `a_vgg16_lr1e-3_adam1e-3_b16`): Adam lr 1e-3, lô 16.

| Mô hình | Kiến trúc | Ảnh vào (biến thể chốt) | Số tham số | Huấn luyện |
|---|---|---|---|---|
| `a_lenet` | Conv(6, 5×5) → MaxPool → Conv(16, 5×5) → MaxPool → Flatten → Dense(120) → Dense(84) → Softmax(4) | 128 × 128 × 3 | 1628216 | từ đầu |
| `a_vgg16` | VGG16 ImageNet (đóng băng phần tích chập) → Flatten → Dense(1024) → Dense(256) → Softmax(4) | 224 × 224 × 3 | 40669252 (huấn luyện 25954564) | chỉ phần đầu mới |

Bảng: Kiến trúc của hai CNN (số tham số: `results/N1/table_totals.md`)

#### 4.3.3 Cấu hình huấn luyện

Mọi CNN dùng hàm mất mát cross-entropy và `SEED = 42`. Sau mỗi epoch, mô hình được chấm trên tập val, và trọng số được giữ lại là trọng số của epoch có macro-F1 trên val cao nhất. Cài đặt bằng TensorFlow và Keras [20], [21] (`src/models/cnn/train.py`).

- **Bộ tối ưu** (bài giảng [2], [18]): Adam, hoặc SGD có momentum. Mặc định của code là Adam với lô `BATCH = 32`. Lưới L13 (LeNet) và L14 (VGG16) so {Adam ở lr đã chọn; SGD ở lr × 10, × 1, × 0.1} × lô {16, 32, 64} (`OPT_GRID`, `BATCH_GRID`), mỗi ô 3 seed.
- **Momentum 0.9 của SGD** (ngoài bài giảng [45]): SGD có momentum cộng thêm vào bước cập nhật một phần bước trước đó, nên đi nhanh hơn theo hướng gradient ổn định và bớt dao động. Nhóm dùng giá trị 0.9 thường gặp, đặt cố định trong code (`keras.optimizers.SGD(lr, momentum=0.9)` ở `src/models/cnn/train.py`). Đây là giá trị mặc định, không dò.
- **Dừng sớm** (ngoài bài giảng [46]): dừng huấn luyện khi macro-F1 trên val không tăng sau một số epoch (patience), để không phải chọn trước số epoch và không học quá lâu khi đã quá khớp. `CNN_TRAIN["a_lenet"] = (1e-3, 60, 10)`: lr mặc định 1e-3, tối đa 60 epoch, patience 10; `CNN_TRAIN["a_vgg16"] = (1e-4, 40, 8)`.
- **Nhiều seed:** mọi ô của L11-L14 chạy 3 seed (`CNN_SEEDS = (42, 43, 44)`), chọn theo trung bình macro-F1 trên val của 3 seed (mục 4.6). Bảng kết quả cuối dùng mô hình seed 42 của ô được chọn.
- **Máy chạy:** huấn luyện CNN chạy trên WSL2 với GPU RTX 4060. Bước đánh giá cuối (mọi bảng của mục 5.8, 5.9 và các thí nghiệm chạy lại trên mô hình đã học) chạy trên Windows CPU, cùng phiên bản thư viện, không huấn luyện lại. Dự đoán của CNN trên CPU trùng số ghi lúc huấn luyện trên GPU; hai cấu hình của L10 (Hist HSV + LogReg và CCV + LogReg) chạy lại trên Windows cho cùng số. Riêng vector cạnh + LogReg (C1, L1 họ cạnh) lệch giữa các lần chạy tới chữ số thập phân thứ ba; số của C1 và L1 họ cạnh tính trên WSL, bảng chốt cấu hình truyền thống tính trên Windows.

#### 4.3.4 Grad-CAM

**Ý tưởng.** Grad-CAM nằm ngoài bài giảng [29]. Nó tô sáng vùng ảnh ảnh hưởng lớn tới điểm của lớp dự đoán. Trọng số của mỗi kênh trong bản đồ đặc trưng của lớp tích chập cuối là trung bình gradient của điểm lớp đó theo kênh này; bản đồ nhiệt là tổng có trọng số các kênh, chỉ giữ phần dương.

**Cách nhóm áp dụng** (`gradcam` trong `app/core.py`). Grad-CAM tính trên lớp tích chập cuối của `a_lenet`, với điểm của lớp lấy trước softmax. Lý do dùng: để người xem tự đối chiếu, trên từng ảnh, vùng ảnh ảnh hưởng tới điểm của lớp dự đoán với câu hỏi mà thí nghiệm S2 đặt ra (quả hay nền). Grad-CAM dùng ở demo (mục 5.10) và một slide của phần 3; bản đồ nhiệt chỉ là một cách nhìn định tính trên từng ảnh, không phải phép đo.

### 4.4 Phân đoạn tách nền

**Ý tưởng.** Ngưỡng toàn cục, ngưỡng Otsu (tự chọn ngưỡng sao cho phương sai giữa hai nhóm điểm ảnh lớn nhất [7]), ngưỡng thích nghi và gom cụm k-means [15] là nội dung đã học [2]: tách điểm ảnh thành vật và nền theo mức xám hoặc theo màu.

**Cách nhóm áp dụng** (`src/core/segmentation.py`, tham số ở khóa `SEGMENT` của `src/params.py`): ngưỡng toàn cục 127 trên ảnh xám (`global_t`); ngưỡng thích nghi trên vùng lân cận 51 × 51, trừ 5 (`adaptive_block`, `adaptive_c`); k-means 2 cụm trên màu Lab (`kmeans_k`); Otsu trên ảnh xám; Otsu trên khoảng cách màu tới màu nền. Thí nghiệm S1 so các phương pháp này bằng số liệu.

Hai phần do nhóm thêm, khai rõ ở đây:

- **Otsu trên khoảng cách màu tới nền, cộng hậu xử lý** (`banana_mask`, mask dùng ở S2 và L5): lấy màu Lab trung vị của dải viền ảnh rộng 8 điểm ảnh (`border_ring`) làm màu nền, tính khoảng cách màu của từng điểm ảnh tới màu đó, tách ngưỡng bằng Otsu (bài giảng). Sau đó hậu xử lý do nhóm thêm (`clean`): đóng rồi mở hình thái với phần tử tròn 5 × 5, giữ thành phần liên thông lớn nhất, lấp lỗ. Lý do: nền giấy trắng khác quả chuối về màu rõ hơn về mức xám, và mask thô còn mảnh vụn và lỗ thủng (bảng S1).
- **Mask v2** (`banana_mask_v2`: khớp một mặt bậc hai theo (x, y) cho màu nền, Otsu trên khoảng cách màu tới mặt đó, rồi hậu xử lý). Mask này **chỉ là công cụ tạo dữ liệu kiểm thử**: dùng để tạo ảnh "nền hoán đổi" cho bộ kiểm tra khó (`src/core/stress.py`) và phép thay nền trong demo (`app/core.py`). Nó không phải một bước của mô hình nào.

Trong đồ án, phân đoạn không phải là một bước của mô hình phân loại ở pipeline chính. Nó có hai chỗ dùng: tách ảnh thành "chỉ quả chuối" và "chỉ nền" để kiểm tra mô hình dựa vào phần nào của ảnh (thí nghiệm S2 và S2 với CNN), và làm một yếu tố của lưới L5 với ba mức ở `L5_LEVELS`: nền phẳng, cắt theo khung bao của quả, nền phẳng rồi cắt. **Khung bao** lấy từ mask: hình chữ nhật nhỏ nhất chứa vùng quả. Ảnh được cắt theo một hình vuông cùng tâm, cạnh bằng cạnh dài của khung bao nới thêm lề `L5_CROP_MARGIN = 0.12` mỗi phía, phần nằm ngoài ảnh được đệm trắng, rồi resize về 256 × 256 (`crop_to_object` trong `src/core/preprocess.py`).

### 4.5 Điểm khác biệt giữa các phương pháp

| Phương pháp | Loại biểu diễn | Toàn cục hay cục bộ | Số chiều | Giữ thông tin vị trí | Thông tin chính | Cần huấn luyện bộ rút đặc trưng |
|---|---|---|---|---|---|---|
| Histogram màu (RGB, HSV, H-S) | feature vector | toàn cục | 64 đến 512 | không | màu | không |
| Moment màu | feature vector | toàn cục | 9 | không | màu | không |
| Màu chủ đạo (k-means) | feature vector | toàn cục | 12 | không | màu | không |
| CCV | feature vector | toàn cục | 128 (1024 ở `trad_color`) | một phần (tính liên thông) | màu | không |
| Vector cạnh (tổng theo hàng, cột) | feature vector | cục bộ theo hàng và cột | 512 | có | cạnh | không |
| HOG | feature vector | cục bộ theo cell 8 × 8 | 3780 | có | hình dạng | không |
| CNN học từ đầu (`a_lenet`) | embedding | cục bộ theo cửa sổ tích chập | 84 (lớp áp chót) | có | do mạng tự học | có, trên ảnh chuối |
| CNN ImageNet đóng băng (`a_vgg16`) | embedding | cục bộ theo cửa sổ tích chập | 7 × 7 × 512 | có | học từ ImageNet | không (chỉ huấn luyện phần đầu) |

Bảng: Điểm khác biệt giữa các phương pháp

Từ bảng này, nhóm rút ra các dự đoán để kiểm chứng ở mục 5: đặc trưng không giữ vị trí sẽ không đổi khi xáo trộn các mảnh ảnh (M1), đặc trưng màu sẽ mất tác dụng trên ảnh xám còn HOG thì không (M6), đặc trưng cục bộ chịu được che khuất tốt hơn đặc trưng toàn cục (C4), CNN học từ đầu cần nhiều dữ liệu hơn CNN dùng trọng số ImageNet (N2).

Về bộ phân lớp, các tính chất đã học cũng được kiểm chứng bằng số đo chứ không nhắc lại: KNN phụ thuộc vào độ đo và cách chuẩn hóa (P2, lưới L1), thời gian huấn luyện và dự đoán của KNN so với Logistic Regression (P5), và biên quyết định tuyến tính cần đặc trưng nhiều chiều (P6).

### 4.6 Quy trình đánh giá và quy tắc chọn

- Chia dữ liệu một lần, cố định: 70% train, 15% val, 15% test, giữ nguyên tỉ lệ các lớp ở mỗi tập (stratified), `seed = 42` (file trong `data/splits/`).
- **Tập test không dùng để chọn cấu hình:** chỉ các cấu hình đã chốt được chấm trên test (mục 5.8). Các lần chấm thêm trên test để kiểm chứng quy trình (L3 chấm mọi cấu hình của L1; trung bình test 3 seed của ô được chọn ở L11-L14) không dùng để chọn, nêu ở mục 6.3.
- **Nhóm truyền thống:** gộp train và val (2100 ảnh), chọn siêu tham số bằng 5-fold stratified cross-validation, báo cáo trung bình ± độ lệch chuẩn (ĐLC) qua 5 fold. Cross-validation có trong bài giảng ở mức nhắc tên; cách làm theo [12], [17], [38]. Lý do dùng thay cho một tập val duy nhất: mỗi ảnh đều được dùng để chấm đúng một lần, và 5 lần chấm cho ĐLC, tức thước đo để biết chênh lệch giữa hai cấu hình có đáng tin không. Thí nghiệm L3 (mục 5.6.5) kiểm chứng rằng chọn theo cross-validation cho đúng cấu hình tốt trên test.
- **Quy tắc truyền thống (ghi trước khi chạy, `docs/ke-hoach-thuc-nghiem.md` mục 14):** chỉ thay khi hơn quá 1 ĐLC CV. Cấu hình đã chốt chỉ bị thay nếu cấu hình mới hơn nó **quá** một ĐLC CV của cấu hình đã chốt; không thì ghi "chưa đủ cơ sở phân biệt" và giữ. Mỗi lưới ghi phép so này ở `results/<mã>/table_rule.md`.
- **Nhóm CNN:** huấn luyện trên train (1729 ảnh), chọn epoch và siêu tham số theo val (371 ảnh). CNN không dùng cross-validation vì phải huấn luyện mỗi cấu hình 5 lần; thay vào đó mọi ô của lưới chạy 3 seed. **Quy tắc chọn CNN: trung bình 3 seed cao nhất** (lấy ô có trung bình macro-F1 trên val của 3 seed cao nhất). Quy tắc chọn CNN (trung bình 3 seed cao nhất trên val) được đặt sau khi đã xem kết quả lưới, nên lựa chọn CNN có thể lạc quan hơn một quy tắc ghi trước; đây là hạn chế (mục 6.3).
- Các thí nghiệm biến đổi ảnh (xáo trộn, đổi độ sáng, nhiễu, che, xoay) chỉ áp phép biến đổi lên ảnh dùng để chấm. Mô hình luôn học trên ảnh sạch.
- Chỉ số chính là **macro-F1** vì dữ liệu mất cân bằng, báo cáo kèm accuracy, precision và recall từng lớp, ma trận nhầm lẫn.

## 5. Kết quả thực nghiệm

### 5.1 Dataset

Nhóm dùng bộ **BananaImageBD**, Version 2, phần ảnh gốc dành cho phân loại giống [1]. Đây là bộ dữ liệu có sẵn, không phải do nhóm thu thập.

- **Nguồn:** Mendeley Data, DOI 10.17632/ptfscwtnyz.2, giấy phép CC BY 4.0. Bài báo mô tả dữ liệu: Ferdaus và cộng sự, Data in Brief, 2025 [13].
- **Cách thu thập (theo [13]):** chuối mua ở chợ đầu mối và cửa hàng bán lẻ tại Dhaka và Rangpur (Bangladesh). Mỗi quả được tách khỏi nải, đặt trên giấy trắng dưới đèn LED trắng và chụp từ bốn mặt bằng camera sau của điện thoại iPhone 13 Pro Max. Ảnh được resize về 256 × 256.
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

Bảng: Số ảnh mỗi lớp trong từng tập (`data/splits/`)

![Số ảnh mỗi lớp trong ba tập train, val, test](../results/figures/data_split_counts.png)

**Ảnh gần trùng.** Nhóm dùng perceptual hash (pHash 64 bit) [23], [24] để tìm ảnh gần giống nhau (`results/data/near_duplicates.json`). Có 42 cặp ảnh cách nhau khoảng cách Hamming không quá 2 (41 cặp cùng lớp, gần như chắc chắn là cùng một quả chụp lại; 1 cặp khác lớp), và 7 ảnh test có bản gần trùng trong train. Chia lại dữ liệu sao cho các ảnh gần trùng nằm cùng một fold không làm macro-F1 đổi quá ±0.007, nhỏ hơn độ lệch chuẩn giữa các fold (`results/D1/table_near_duplicates.md`). Trên tập test, ở 362 ảnh không có bản gần trùng trong train và val, `trad_fusion` vẫn đúng 1.0000 và `a_vgg16` đúng 0.9972 (`results/final/table_near_duplicates.md`).

Ngoài bản ảnh gốc, tác giả còn cung cấp bản Augmented (7413 ảnh). Đồ án không dùng bản này, lý do được đo ở thí nghiệm D1 (mục 5.4). Bộ dữ liệu còn có Version 1 với 2512 ảnh gốc [44]. Lý do dùng Version 2 mà không dùng Version 1 được đo ở thí nghiệm D2 (mục 5.4).

### 5.2 Độ đo

Đồ án dùng các độ đo đã học trong môn học [2]: accuracy, precision, recall và F1 của từng lớp, macro-F1, và ma trận nhầm lẫn (hàng là lớp thật, cột là lớp dự đoán, như bài giảng). Báo cáo không nhắc lại định nghĩa, chỉ nêu cách nhóm dùng:

- **Chỉ số chính là macro-F1** (trung bình không trọng số của F1 các lớp [39]), không phải accuracy. Lý do: dữ liệu mất cân bằng (mục 5.1), và macro-F1 cho mỗi lớp trọng số như nhau nên một lớp bị nhận kém sẽ kéo nó xuống rõ. Thí nghiệm I1 (mục 5.6.4) so hai chỉ số bằng số liệu.
- **Precision, recall từng lớp và ma trận nhầm lẫn** dùng để tìm lớp bị nhận kém và cặp lớp hay bị nhầm (phần phân tích lỗi của từng người và mục 5.8).
- **Khi so hai cấu hình:** điểm của nhóm truyền thống ghi kèm độ lệch chuẩn qua 5 fold, điểm của CNN ghi trung bình ± độ lệch chuẩn qua 3 seed (quy tắc đọc ở mục 4.6). Các bảng của lưới ghi 4 chữ số thập phân vì các cấu hình dẫn đầu chỉ khác nhau từ chữ số thứ ba.
- **Khoảng tin cậy 95% bằng bootstrap** cho kết quả cuối trên test (ngoài bài giảng [25]): lấy mẫu lại có hoàn lại 371 ảnh test `BOOTSTRAP_N = 2000` lần (`src/params.py`), tính macro-F1 của mỗi lần, rồi lấy phân vị 2.5% và 97.5% (cột "KTC 95%" của `results/final/table.md` và `results/G/table.md`). Lý do dùng: tập test chỉ có 371 ảnh, nên cần biết chênh lệch giữa hai mô hình có vượt sai số do lấy mẫu hay không. Khi mô hình không sai ảnh nào, mọi mẫu bootstrap đều cho 1.0000 nên khoảng tin cậy suy biến thành một điểm (mục 5.8).

**Ví dụ tính tay 1: precision và recall từ ma trận nhầm lẫn.** Ma trận nhầm lẫn của `a_vgg16` trên tập test (`results/hand_calc/table_cm_a_vgg16.md`):

| Thực tế \ Dự đoán | Bangla Kola | Champa Kola | Sabri Kola | Sagor Kola |
|---|---|---|---|---|
| Bangla Kola | 66 | 0 | 1 | 0 |
| Champa Kola | 0 | 149 | 0 | 0 |
| Sabri Kola | 0 | 0 | 76 | 1 |
| Sagor Kola | 0 | 0 | 0 | 78 |

Bảng: Ma trận nhầm lẫn của a_vgg16 trên test (nguồn: `results/hand_calc/table_cm_a_vgg16.md`)

Với lớp Bangla Kola: TP = 66 (ô trên đường chéo). FP = tổng cột Bangla trừ TP = (66 + 0 + 0 + 0) - 66 = 0. FN = tổng hàng Bangla trừ TP = (66 + 0 + 1 + 0) - 66 = 1, là một ảnh Bangla bị đoán thành Sabri. Precision = 66 / (66 + 0) = 1.0000, Recall = 66 / (66 + 1) = 0.9851, F1 = 2 × 1.0000 × 0.9851 / (1.0000 + 0.9851) = 0.9925. Với lớp Sabri Kola, có một ảnh Bangla bị đoán thành Sabri (FP = 1) và một ảnh Sabri bị đoán thành Sagor (FN = 1): Precision = 76 / (76 + 1) = 0.9870, Recall = 76 / (76 + 1) = 0.9870. Kết quả khớp với `classification_report` trong `results/final/a_vgg16/`.

**Cách đọc ma trận nhầm lẫn theo tỉ lệ.** Chia mỗi ô cho tổng của hàng thì được tỉ lệ, và tổng mỗi hàng bằng 1. Hàng Bangla Kola có 67 ảnh: 66 / 67 = 0.985 và 1 / 67 = 0.015. Nghĩa là 98.5% số ảnh Bangla Kola được đoán đúng (đây chính là recall của lớp Bangla Kola) và 1.5% bị đoán nhầm thành Sabri Kola.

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

Bảng: Vector moment màu (HSV, đã chia về [0, 1]) của hai ảnh (nguồn: `results/hand_calc/table_moments.md`)

- Euclidean: d = √(Σ(x - y)²) = √0.157561 = 0.3969.
- Manhattan: d = Σ|x - y| = 0.8006.
- Cosine: x·y = 0.99805, ‖x‖ = 1.09546, ‖y‖ = 0.97654, nên cos = 0.99805 / (1.09546 × 0.97654) = 0.9330.
- Sau khi chuẩn hóa hai vector về vector đơn vị, khoảng cách Euclidean bằng √(2 - 2·cos) = √(2 - 2 × 0.93297) = 0.3662 (dùng cos chưa làm tròn), khớp với kết quả tính trực tiếp (0.3662). Vì khoảng cách Euclidean trên vector đơn vị chỉ phụ thuộc vào cosine, hai độ đo cho cùng thứ hạng láng giềng. Thí nghiệm P2 kiểm chứng điều này trên toàn bộ dữ liệu.

Ví dụ tính tay 3 (số tham số của một lớp CNN) nằm ở mục 5.7.1, thí nghiệm N1.

### 5.3 Lập trình

- **Ngôn ngữ và thư viện:** Python 3.13, OpenCV 5.0 [26], scikit-image 0.26 [22], scikit-learn 1.9 [12], TensorFlow 2.21 và Keras 3.15 [20], [21], NumPy [30], pandas [43] và SciPy [42] để xử lý bảng và tính thống kê, Matplotlib [27] để vẽ hình, Gradio [28] cho chương trình demo. Phiên bản đầy đủ của môi trường WSL ghi trong `results/environment*.txt`.
- **Máy chạy:** huấn luyện CNN chạy trên WSL2 Ubuntu 24.04 với GPU NVIDIA GeForce RTX 4060 Laptop. Bước đánh giá cuối (chốt cấu hình truyền thống, các lưới truyền thống bổ sung, đánh giá cuối, nhánh G, các thí nghiệm chấm lại CNN đã học, hình lỗi, xuất mô hình demo) chạy trên Windows CPU, cùng phiên bản thư viện, không huấn luyện lại. Dự đoán của CNN trên CPU trùng số ghi lúc huấn luyện trên GPU; hai cấu hình của L10 (Hist HSV + LogReg và CCV + LogReg) chạy lại trên Windows cho cùng số. Riêng vector cạnh + LogReg (C1, L1 họ cạnh) lệch giữa các lần chạy tới chữ số thập phân thứ ba; số của C1 và L1 họ cạnh tính trên WSL, bảng chốt cấu hình truyền thống tính trên Windows. Đặc trưng thủ công và đầu ra của thân VGG16 đóng băng chỉ tính một lần rồi lưu lại để dùng cho các thí nghiệm sau.
- **Mã nguồn:** https://github.com/Rod-HD/banana-classification. File README mô tả cách cài đặt, cách chạy lại và cấu trúc thư mục.

Cấu trúc thư mục của mã nguồn:

| Thư mục, file | Nội dung |
|---|---|
| `src/params.py` | mọi tham số của đồ án (mục 4) |
| `src/config.py` | đường dẫn, tên lớp |
| `src/run.py` | chạy thí nghiệm theo người hoặc theo mã |
| `src/core/` | phần dùng chung: đọc dữ liệu, độ đo, cross-validation, phép biến đổi ảnh, phân đoạn, bộ kiểm tra khó, lớp `Experiment` và registry của các mã thí nghiệm |
| `src/features/` | rút đặc trưng màu, cạnh, HOG (lớp `Feature`) |
| `src/models/traditional.py` | chuẩn hóa, bộ phân lớp truyền thống (lớp `TraditionalModel`) |
| `src/models/cnn/` | định nghĩa CNN, huấn luyện, dự đoán (lớp `CNNModel`) |
| `src/experiments/thaiduy/`, `quocduy/`, `khoa/` | thí nghiệm của từng phần, mỗi người một thư mục |
| `src/experiments/chung/` | bước chung: chia dữ liệu, D1, D2, hàm lưới dùng chung, đánh giá cuối, phân tích lỗi, nhánh G, tổng hợp |
| `notebooks/` | mỗi phần một notebook (`phan1_thaiduy.ipynb`, `phan2_quocduy.ipynb`, `phan3_khoa.ipynb`) và `chung.ipynb`: gọi hàm lõi, chạy các thí nghiệm nhanh, đọc bảng của phần chạy lâu và vẽ hình |
| `src/reporting/` | dựng slide, báo cáo, kịch bản thuyết trình, hình minh họa |
| `app/` | chương trình demo |
| `scripts/run_all.sh` | chạy lại toàn bộ theo thứ tự |
| `tests/` | kiểm tra tự động: mỗi mã thí nghiệm có đúng một chủ, tham số khớp code, số trong báo cáo và slide khớp file nguồn |
| `results/` | bảng, hình và số liệu thô do code sinh ra |
| `checkpoints/`, `models/` | trọng số của các lần huấn luyện CNN và mô hình dùng cho demo |

Bảng: Cấu trúc thư mục của mã nguồn

**Mỗi người một lệnh chạy.** Mỗi người chạy lại phần thí nghiệm của mình bằng một lệnh Python, chạy được trên cả PowerShell lẫn Git Bash:

```
python -m src.run --who thaiduy      # Nguyễn Thái Duy
python -m src.run --who quocduy      # Hoàng Quốc Duy
python -m src.run --who khoa         # Nguyễn Anh Khoa
```

Phần chung chạy bằng `python -m src.run --who chung-truoc` (môi trường, chia dữ liệu) và `python -m src.run --who chung-sau` (đánh giá cuối, tổng hợp, báo cáo, slide). Một số mã đọc kết quả của người khác (bảng "Ai đọc kết quả của ai" trong `results/OWNERS.md`), nên khi chạy lại toàn bộ thì dùng `bash scripts/run_all.sh`, script này chạy các bước theo thứ tự đúng (ví dụ bảng cấu hình đã chốt được dựng lại sau L10). Thêm `--dry-run` để chỉ in danh sách bước, `python -m src.run --list` để xem mọi mã thí nghiệm. Trọng số đã huấn luyện có sẵn trong mã nguồn và lệnh huấn luyện luôn dùng lại trọng số đã có, nên chạy lại không phải huấn luyện lại CNN. Các con số trong báo cáo được dựng lại từ `results/`, trừ số đo thời gian (phụ thuộc máy) và vector cạnh + LogReg (lệch giữa các lần chạy tới chữ số thập phân thứ ba, mục 4.3.3).

**Mã thí nghiệm, chủ và nơi ghi kết quả.** Mỗi mã thí nghiệm có đúng một chủ và chỉ ghi vào thư mục của mình, nên kết quả của người này không ghi đè kết quả của người kia. Bảng dưới đây sinh tự động từ registry (`python -m src.run --owners`, file `results/OWNERS.md`); "chung" là bước dùng chung của cả nhóm.

<!-- table-size: scriptsize -->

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

Bảng: Chủ của từng mã thí nghiệm (nguồn: `results/OWNERS.md`)

Kết quả từng thí nghiệm nằm ở `results/<mã thí nghiệm>/` (bảng `table*.md`, số liệu thô `metrics.json`), hình ở `results/figures/`, bảng tổng hợp ở `results/summary.csv` (656 dòng).

### 5.4 Thí nghiệm dữ liệu: D1 và D2

Hai thí nghiệm của phần chung trả lời hai câu hỏi "dùng dữ liệu nào": vì sao không dùng bản Augmented có sẵn (D1), và vì sao dùng Version 2 mà không dùng Version 1 (D2).

**D1: Rò rỉ do tăng cường ảnh trước khi chia tập.**

**Tính chất.** Biến đổi ảnh (lật, xoay) để sinh thêm ảnh trước khi chia tập làm bản sao của cùng một ảnh rơi vào cả phần học lẫn phần chấm.
**Dự đoán.** Kết quả bị thổi phồng; đây là lý do không dùng bản "Augmented" có sẵn của bộ dữ liệu.
**Thí nghiệm.** Trong tập train+val, tạo 2 bản biến đổi cho mỗi ảnh (lật ngang, xoay từ ±10° đến ±30°). So ba cách: (a) sinh ảnh rồi chia ngẫu nhiên 80/20; (b) chia trước, chỉ sinh ảnh cho phần huấn luyện; (c) chia theo ảnh gốc rồi sinh ảnh cho cả hai phía. (c) có tập chấm cùng thành phần với (a), nên (a) - (c) là phần thổi phồng thuần do rò rỉ. Lặp 5 lần (`results/D1/table.md`).

| Mô hình | (a) tăng cường rồi chia | (b) chia rồi tăng cường train | (c) chia theo ảnh gốc, tăng cường 2 phía | Thổi phồng (a)−(b) | Thổi phồng (a)−(c) | Macro-F1 (a) | Macro-F1 (b) |
|---|---|---|---|---|---|---|---|
| hsv_hist + knn (k=1) | 0.9992 ± 0.0009 | 0.9776 ± 0.0101 | 0.9783 ± 0.0084 | +0.022 ± 0.010 | +0.021 ± 0.009 | 0.9992 ± 0.0010 | 0.9744 ± 0.0110 |
| hsv_hist + logreg | 0.9987 ± 0.0006 | 0.9910 ± 0.0023 | 0.9898 ± 0.0019 | +0.008 ± 0.002 | +0.009 ± 0.002 | 0.9987 ± 0.0006 | 0.9887 ± 0.0028 |
| hog + knn (k=1) | 0.9743 ± 0.0028 | 0.9743 ± 0.0032 | 0.9695 ± 0.0023 | +0.000 ± 0.003 | +0.005 ± 0.004 | 0.9725 ± 0.0031 | 0.9735 ± 0.0042 |
| hog + logreg | 0.9735 ± 0.0057 | 0.9814 ± 0.0035 | 0.9732 ± 0.0032 | -0.008 ± 0.004 | +0.000 ± 0.004 | 0.9693 ± 0.0062 | 0.9781 ± 0.0044 |
| edge + knn (k=1) | 0.8956 ± 0.0121 | 0.8890 ± 0.0140 | 0.8616 ± 0.0121 | +0.007 ± 0.020 | +0.034 ± 0.020 | 0.8946 ± 0.0126 | 0.8852 ± 0.0165 |

Bảng: D1: Accuracy (trung bình ± độ lệch chuẩn qua 5 lần chia 80/20) (nguồn: `results/D1/table.md`)

![D1: Accuracy theo ba cách chia](../results/figures/D1_leakage.png)

**Kết luận.** Khớp dự đoán với đặc trưng màu: histogram HSV gần như không đổi khi lật hay xoay, nên bản sao trong phần học là "đáp án có sẵn". Accuracy bị đẩy lên 0.999, thổi phồng +0.021 (KNN k = 1) và +0.009 (LogReg). **Trái dự đoán với HOG:** mức thổi phồng gần bằng 0 (+0.005 ± 0.004 và +0.000 ± 0.004), vì HOG mã hóa hướng cạnh theo vị trí nên bản lật hay xoay có vector khác hẳn ảnh gốc. Rò rỉ chỉ gây hại khi đặc trưng bất biến với phép biến đổi dùng để sinh ảnh.

**D2: Version 1 hay Version 2 của bộ dữ liệu.**

**Câu hỏi.** Bộ BananaImageBD có hai phiên bản trên Mendeley Data: Version 1 [44] và Version 2 [1]. Version 1 có nhiều ảnh gốc hơn (2512 so với 2471). Dùng thêm ảnh của Version 1 có cho kết quả tốt hơn không?
**Dự đoán.** Nếu các ảnh chỉ có ở Version 1 mang thêm thông tin thì thêm chúng vào phần huấn luyện phải cải thiện kết quả. Nếu không cải thiện thì dùng Version 2 không mất gì.
**Thí nghiệm** (`src/experiments/chung/data_d2.py`). Tải ảnh gốc của Version 1 (kiểm tra mã băm SHA-256 do Mendeley công bố), so md5 từng file với Version 2 để tìm ảnh chỉ có ở một phiên bản, rồi tính khoảng cách pHash từ các ảnh đó tới ảnh gần nhất của Version 2 (`results/D2/metrics.json`). Sau đó thêm các ảnh chỉ có ở Version 1 vào phần huấn luyện của 4 cấu hình truyền thống đã chốt. Phần đánh giá giữ nguyên ở cả hai phía: cùng fold giữ lại của 5-fold CV và cùng tập test của Version 2.

| Lớp | Version 1 | Version 2 | Chỉ có ở Version 1 | Trong đó gần trùng với ảnh Version 2 (Hamming ≤ 2) |
|---|---|---|---|---|
| Bangla Kola | 444 | 444 | 0 | 0 |
| Champa Kola | 1035 | 994 | 41 | 0 |
| Sabri Kola | 509 | 509 | 0 | 0 |
| Sagor Kola | 524 | 524 | 0 | 0 |
| Tổng | 2512 | 2471 | 41 | 0 |

Bảng: D2: số ảnh gốc của Version 1 và Version 2, và các ảnh chỉ có ở Version 1 (nguồn: `results/D2/table_versions.md`)

| Cấu hình | CV, Version 2 | CV, thêm 41 ảnh của Version 1 vào phần huấn luyện | Chênh CV | Test, Version 2 | Test, thêm ảnh Version 1 |
|---|---|---|---|---|---|
| CCV (8 mức, ngưỡng 0.5%) + LogReg C=10 | 0.9967 ± 0.0020 | 0.9957 ± 0.0015 | -0.0010 | 0.9965 (1 ảnh sai) | 0.9965 (1 ảnh sai) |
| Cạnh Roberts + KNN k=1, Manhattan, ưu tiên điểm gần | 0.9550 ± 0.0147 | 0.9547 ± 0.0157 | -0.0003 | 0.9641 (12 ảnh sai) | 0.9641 (12 ảnh sai) |
| HOG 64×128 + LogReg C=0.1 | 0.9861 ± 0.0069 | 0.9842 ± 0.0063 | -0.0019 | 0.9899 (3 ảnh sai) | 0.9899 (3 ảnh sai) |
| Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 0.9964 ± 0.0031 | 0.9964 ± 0.0036 | -0.0000 | 1.0000 (0 ảnh sai) | 0.9976 (1 ảnh sai) |

Bảng: D2: thêm các ảnh chỉ có ở Version 1 vào phần huấn luyện (macro-F1; đánh giá trên cùng fold giữ lại và cùng tập test của Version 2) (nguồn: `results/D2/table.md`)

**Kết luận.** Thêm ảnh của Version 1 không cải thiện kết quả, nên dùng Version 2 không mất gì.

- Hai phiên bản chỉ khác nhau ở 41 ảnh Champa Kola có trong Version 1 mà không có trong Version 2. Mọi ảnh của Version 2 đều có trong Version 1.
- 41 ảnh này không phải bản gần trùng của ảnh nào trong Version 2: khoảng cách Hamming tới ảnh gần nhất từ 6 đến 16, trong khi ngưỡng gần trùng là 2. Tức chúng là ảnh khác thật sự.
- Chênh lệch CV khi thêm 41 ảnh nằm trong khoảng -0.0019 đến -0.0000, ở cả 4 cấu hình đều nhỏ hơn độ lệch chuẩn giữa các fold (0.0020 đến 0.0147). Trên test, ba cấu hình giữ nguyên số ảnh sai, `trad_fusion` từ 0 thành 1 ảnh sai. Một ảnh trên 371 nằm trong sai số, nên nhóm không kết luận Version 1 làm kết quả kém đi, chỉ kết luận nó không có lợi.
- **Vì sao không cải thiện:** 41 ảnh thêm vào đều thuộc Champa Kola, vốn đã là lớp đông nhất (994 ảnh, 40% dữ liệu) và không phải lớp bị nhận kém (lỗi tập trung ở Sagor Kola, mục 5.8). Thêm 4% ảnh cho lớp đã đủ dữ liệu không bổ sung thông tin còn thiếu, mà chỉ làm tỉ lệ mất cân bằng tăng từ 2.24 lên 2.33 lần.

### 5.5 Phần 1 (Nguyễn Thái Duy): đặc trưng màu, toán tử cạnh, KNN, phân đoạn

Phần này đi theo thứ tự: thí nghiệm từng yếu tố (màu M1-M6, toán tử cạnh C1, KNN P1-P4, phân đoạn S1, S2), chọn cấu hình trên dev bằng lưới (L1 họ màu và họ cạnh, L6, L5, L10), rồi test và phân tích lỗi của `trad_color` và `trad_edge`. Mọi số liệu dev là macro-F1 5-fold CV trên train+val; phép biến đổi chỉ áp lên fold giữ lại.

#### 5.5.1 Đặc trưng màu: M1-M6

**M1: Histogram bỏ thông tin vị trí.** *Dự đoán:* xáo trộn ảnh chấm thành lưới 4×4 thì histogram giữ nguyên, HOG giảm.

| Đặc trưng | Bộ phân lớp | Macro-F1 ảnh gốc | Macro-F1 ảnh xáo trộn 4×4 | Độ sụt |
|---|---|---|---|---|
| Hist RGB (3×32) | KNN (k=5) | 0.9645 ± 0.0123 | 0.9645 ± 0.0123 | +0.000 ± 0.000 |
| Hist RGB (3×32) | LogReg | 0.9759 ± 0.0137 | 0.9759 ± 0.0137 | +0.000 ± 0.000 |
| Hist HSV (8,8,8) | KNN (k=5) | 0.9645 ± 0.0139 | 0.9645 ± 0.0139 | +0.000 ± 0.000 |
| Hist HSV (8,8,8) | LogReg | 0.9913 ± 0.0051 | 0.9913 ± 0.0051 | +0.000 ± 0.000 |
| Moment màu | KNN (k=5) | 0.9716 ± 0.0084 | 0.9716 ± 0.0084 | +0.000 ± 0.000 |
| Moment màu | LogReg | 0.9079 ± 0.0093 | 0.9079 ± 0.0093 | +0.000 ± 0.000 |
| CCV (64 màu) | KNN (k=5) | 0.9465 ± 0.0112 | 0.8640 ± 0.0175 | +0.082 ± 0.015 |
| CCV (64 màu) | LogReg | 0.9752 ± 0.0058 | 0.9229 ± 0.0115 | +0.052 ± 0.009 |
| Cạnh Sobel | KNN (k=5) | 0.8899 ± 0.0194 | 0.2315 ± 0.0212 | +0.658 ± 0.028 |
| Cạnh Sobel | LogReg | 0.8917 ± 0.0078 | 0.2034 ± 0.0400 | +0.688 ± 0.038 |
| HOG 64×128 | KNN (k=5) | 0.9462 ± 0.0074 | 0.2595 ± 0.0169 | +0.687 ± 0.011 |
| HOG 64×128 | LogReg | 0.9853 ± 0.0042 | 0.2867 ± 0.0204 | +0.699 ± 0.024 |

Bảng: M1: Xáo trộn lưới 4×4 trên ảnh chấm (nguồn: `results/M1/table.md`)

![M1: Xáo trộn lưới 4×4](../results/figures/M1_shuffle.png)

*Kết luận:* khớp. Histogram và moment màu không đổi đúng đến chữ số cuối (độ sụt 0.000); HOG và vector cạnh rơi về mức đoán mò (0.20 đến 0.29); CCV sụt 0.05 đến 0.08 vì có thông tin liên kết không gian.

**M2: HSV tách độ sáng khỏi sắc màu.** *Dự đoán:* khi nhân kênh V với 0.6 hoặc 1.4, histogram RGB sụt nhiều nhất, HSV ít hơn, H-S bền nhất.

| Đặc trưng | Bộ phân lớp | Ảnh gốc | V×0.6 | Sụt (V×0.6) | V×1.4 | Sụt (V×1.4) |
|---|---|---|---|---|---|---|
| Hist RGB (3×32) | KNN (k=5) | 0.9645 ± 0.0123 | 0.0916 ± 0.0025 | +0.873 ± 0.013 | 0.2045 ± 0.0185 | +0.760 ± 0.024 |
| Hist RGB (3×32) | LogReg | 0.9759 ± 0.0137 | 0.2124 ± 0.0533 | +0.764 ± 0.064 | 0.2763 ± 0.0362 | +0.700 ± 0.032 |
| Hist HSV (8,8,8) | KNN (k=5) | 0.9645 ± 0.0139 | 0.3019 ± 0.0419 | +0.663 ± 0.043 | 0.5888 ± 0.0203 | +0.376 ± 0.025 |
| Hist HSV (8,8,8) | LogReg | 0.9913 ± 0.0051 | 0.3181 ± 0.0349 | +0.673 ± 0.035 | 0.6622 ± 0.0045 | +0.329 ± 0.009 |
| Hist H-S (8,8) | KNN (k=5) | 0.9756 ± 0.0064 | 0.9751 ± 0.0086 | +0.000 ± 0.008 | 0.9747 ± 0.0057 | +0.001 ± 0.002 |
| Hist H-S (8,8) | LogReg | 0.9854 ± 0.0078 | 0.9587 ± 0.0141 | +0.027 ± 0.011 | 0.9744 ± 0.0068 | +0.011 ± 0.004 |

Bảng: M2: Đổi độ sáng (nhân kênh V) trên ảnh chấm; macro-F1 5-fold (nguồn: `results/M2/table.md`)

*Kết luận:* khớp một phần. Chỉ histogram H-S (bỏ hẳn kênh V) là bền (sụt không quá 0.027). Histogram HSV đủ 3 kênh vẫn sụt 0.33 đến 0.67 vì kênh V vẫn nằm trong đặc trưng: tách V ra thành một trục riêng thôi chưa đủ, phải bỏ nó khỏi vector.

**M3: Số bin.** *Dự đoán:* ít bin thì mất khả năng phân biệt, nhiều bin thì vector thưa và nhạy nhiễu.

| Đặc trưng | Số bin mỗi kênh | Số chiều | KNN (k=5) | LogReg | Tỉ lệ phần tử bằng 0 |
|---|---|---|---|---|---|
| Hist RGB từng kênh | 4 | 12 | 0.9358 ± 0.0154 | 0.9140 ± 0.0148 | 0.00 |
| Hist RGB từng kênh | 8 | 24 | 0.9658 ± 0.0098 | 0.9681 ± 0.0075 | 0.03 |
| Hist RGB từng kênh | 16 | 48 | 0.9692 ± 0.0112 | 0.9787 ± 0.0121 | 0.06 |
| Hist RGB từng kênh | 32 | 96 | 0.9645 ± 0.0123 | 0.9759 ± 0.0137 | 0.08 |
| Hist RGB từng kênh | 64 | 192 | 0.9630 ± 0.0154 | 0.9765 ± 0.0120 | 0.09 |
| Hist RGB từng kênh | 256 | 768 | 0.9622 ± 0.0148 | 0.9755 ± 0.0111 | 0.12 |
| Hist HSV 3 chiều | 2 | 8 | 0.9322 ± 0.0111 | 0.8852 ± 0.0123 | 0.20 |
| Hist HSV 3 chiều | 4 | 64 | 0.9628 ± 0.0093 | 0.9655 ± 0.0120 | 0.55 |
| Hist HSV 3 chiều | 8 | 512 | 0.9645 ± 0.0139 | 0.9913 ± 0.0051 | 0.72 |
| Hist HSV 3 chiều | 16 | 4096 | 0.9166 ± 0.0150 | 0.9916 ± 0.0042 | 0.87 |

Bảng: M3: Quét số bin; macro-F1 5-fold (nguồn: `results/M3/table.md`)

![M3: Quét số bin](../results/figures/M3_bins.png)

*Kết luận:* vế "ít bin" khớp (4 bin mỗi kênh: 0.914 đến 0.936). Vế "nhiều bin" chỉ thấy ở KNN trên histogram 3 chiều: 16³ = 4096 chiều, 87% phần tử bằng 0, KNN giảm còn 0.917, trong khi LogReg vẫn 0.992. Histogram RGB từng kênh từ 8 đến 256 bin cho kết quả ngang nhau (chênh nhỏ hơn độ lệch chuẩn).

**M4: Moment màu gọn nhưng thô.** *Dự đoán:* 9 chiều nhanh nhưng kém histogram.

| Đặc trưng | Số chiều | Rút đặc trưng (ms/ảnh) | KNN (k=5) | Huấn luyện KNN (k=5) (s) | Dự đoán KNN (k=5) (ms/ảnh) | LogReg | Huấn luyện LogReg (s) | Dự đoán LogReg (ms/ảnh) |
|---|---|---|---|---|---|---|---|---|
| Hist RGB (3×32) | 96 | 0.12 | 0.9645 ± 0.0123 | 0.003 | 0.058 | 0.9759 ± 0.0137 | 0.057 | 0.001 |
| Hist HSV (8,8,8) | 512 | 0.29 | 0.9645 ± 0.0139 | 0.009 | 0.065 | 0.9913 ± 0.0051 | 0.181 | 0.003 |
| Hist H-S (8,8) | 64 | 0.21 | 0.9756 ± 0.0064 | 0.003 | 0.039 | 0.9854 ± 0.0078 | 0.027 | 0.001 |
| Moment màu | 9 | 2.86 | 0.9716 ± 0.0084 | 0.002 | 0.036 | 0.9079 ± 0.0093 | 0.026 | 0.001 |
| Màu chủ đạo (k=3) | 12 | 1.72 | 0.9447 ± 0.0048 | 0.002 | 0.033 | 0.8979 ± 0.0095 | 0.038 | 0.001 |
| CCV (64 màu) | 128 | 2.65 | 0.9465 ± 0.0112 | 0.004 | 0.049 | 0.9752 ± 0.0058 | 0.034 | 0.001 |
| Hist 64 màu | 64 | 0.88 | 0.9656 ± 0.0098 | 0.002 | 0.038 | 0.9683 ± 0.0082 | 0.025 | 0.001 |

Bảng: M4: So sánh các đặc trưng màu: macro-F1 5-fold, số chiều, thời gian (nguồn: `results/M4/table.md`)

![M4: Các đặc trưng màu](../results/figures/M4_color_features.png)

*Kết luận:* khớp với Logistic Regression (0.908). **Trái dự đoán với KNN** (0.972, ngang histogram) và về thời gian: rút moment màu (khoảng 3 ms/ảnh) chậm hơn rút histogram (0.1 đến 0.3 ms/ảnh) vì phải tính lũy thừa trên từng điểm ảnh. Giải thích ở P6: 9 con số đủ tách 4 lớp nếu biên quyết định được phép cong.

**M5: CCV bổ sung thông tin liên kết không gian.** *Dự đoán:* CCV tốt hơn histogram cùng mức lượng tử hóa và nhạy với bố cục.

| Đặc trưng | Số chiều | Bộ phân lớp | Ảnh gốc | Xáo trộn 4×4 | Độ sụt |
|---|---|---|---|---|---|
| Hist 64 màu | 64 | KNN (k=5) | 0.9656 ± 0.0098 | 0.9622 ± 0.0081 | +0.003 ± 0.004 |
| Hist 64 màu | 64 | LogReg | 0.9683 ± 0.0082 | 0.9661 ± 0.0092 | +0.002 ± 0.004 |
| CCV (64 màu) | 128 | KNN (k=5) | 0.9465 ± 0.0112 | 0.8640 ± 0.0175 | +0.082 ± 0.015 |
| CCV (64 màu) | 128 | LogReg | 0.9752 ± 0.0058 | 0.9229 ± 0.0115 | +0.052 ± 0.009 |

Bảng: M5: CCV so với histogram cùng mức lượng tử hóa (64 màu); macro-F1 5-fold (nguồn: `results/M5/table.md`)

*Kết luận:* vế "nhạy với bố cục" khớp (xáo trộn làm CCV sụt 0.05 đến 0.08, histogram không quá 0.003). Vế "tốt hơn histogram" chưa được xác nhận ở 64 màu: với LogReg 0.975 so với 0.968 (chênh nhỏ hơn độ lệch chuẩn), với KNN còn kém hơn. Trên ảnh một quả chuối nền trơn, hầu hết điểm ảnh cùng màu nằm trong vùng liên thông lớn, nên phần "không liên kết" gần như rỗng. Lưới L10 (mục 5.5.6) cho thấy CCV chỉ vượt lên khi tăng số màu lên 512 và hạ ngưỡng liên kết.

**M6: Giống chuối khác nhau ở màu hay ở hình dạng?** *Dự đoán:* chuyển ảnh sang xám thì đặc trưng màu mất tác dụng, đặc trưng cạnh và HOG gần như không đổi.

| Đặc trưng | Bộ phân lớp | Học màu, chấm màu | Học màu, chấm xám | Học xám, chấm xám | Sụt khi bỏ màu (học lại) |
|---|---|---|---|---|---|
| Hist RGB (3×32) | KNN (k=5) | 0.9645 ± 0.0123 | 0.6310 ± 0.0263 | 0.9269 ± 0.0155 | +0.038 |
| Hist RGB (3×32) | LogReg | 0.9759 ± 0.0137 | 0.4561 ± 0.0299 | 0.8652 ± 0.0123 | +0.111 |
| Hist HSV (8,8,8) | KNN (k=5) | 0.9645 ± 0.0139 | 0.1209 ± 0.0212 | 0.9122 ± 0.0205 | +0.052 |
| Hist HSV (8,8,8) | LogReg | 0.9913 ± 0.0051 | 0.1538 ± 0.0215 | 0.8043 ± 0.0105 | +0.187 |
| Moment màu | KNN (k=5) | 0.9716 ± 0.0084 | 0.1195 ± 0.0407 | 0.7484 ± 0.0380 | +0.223 |
| Moment màu | LogReg | 0.9079 ± 0.0093 | 0.3170 ± 0.0646 | 0.6757 ± 0.0180 | +0.232 |
| CCV (64 màu) | KNN (k=5) | 0.9465 ± 0.0112 | 0.4029 ± 0.0139 | 0.7823 ± 0.0285 | +0.164 |
| CCV (64 màu) | LogReg | 0.9752 ± 0.0058 | 0.2915 ± 0.0349 | 0.7618 ± 0.0200 | +0.213 |
| Cạnh Sobel | KNN (k=5) | 0.8899 ± 0.0194 | 0.8899 ± 0.0194 | 0.8899 ± 0.0194 | +0.000 |
| Cạnh Sobel | LogReg | 0.8917 ± 0.0078 | 0.8917 ± 0.0078 | 0.8917 ± 0.0078 | +0.000 |
| HOG 64×128 | KNN (k=5) | 0.9462 ± 0.0074 | 0.9462 ± 0.0117 | 0.9449 ± 0.0123 | +0.001 |
| HOG 64×128 | LogReg | 0.9853 ± 0.0042 | 0.9869 ± 0.0055 | 0.9865 ± 0.0049 | -0.001 |
| HOG 64×128 (màu, kênh gradient lớn nhất) | KNN (k=5) | 0.9442 ± 0.0127 | 0.9427 ± 0.0124 | 0.9449 ± 0.0123 | -0.001 |
| HOG 64×128 (màu, kênh gradient lớn nhất) | LogReg | 0.9817 ± 0.0053 | 0.9843 ± 0.0051 | 0.9865 ± 0.0049 | -0.005 |

Bảng: M6: Bỏ thông tin màu (ảnh xám); macro-F1 5-fold (nguồn: `results/M6/table.md`)

![M6: Ảnh xám](../results/figures/M6_grayscale.png)

*Kết luận:* khớp. Khi học lại trên ảnh xám, đặc trưng màu sụt 0.04 đến 0.23; cạnh và HOG đổi không quá 0.005, và HOG trên ảnh xám vẫn đạt 0.987. Bốn giống phân biệt được bằng cả màu (Hist HSV 0.991) lẫn hình dạng (HOG 0.985). Thí nghiệm S2 (mục 5.5.4) cho thấy một phần của cả hai con số này đến từ nền ảnh.

#### 5.5.2 Toán tử cạnh: C1

**C1: Toán tử cạnh và nhiễu** (`src/experiments/thaiduy/edge.py`). *Tính chất:* Roberts dùng mặt nạ 2×2 nên nhạy nhiễu; Prewitt và Sobel có làm trơn; Laplacian là đạo hàm bậc hai nên nhạy nhiễu nhất. *Dự đoán:* thêm nhiễu Gauss thì độ sụt xếp theo thứ tự Prewitt ≈ Sobel < Roberts < Laplacian. Nhóm thêm mức σ = 2 vì từ σ = 10 mọi toán tử đều rơi về mức đoán mò.

| Toán tử | Bộ phân lớp | Ảnh gốc | Sụt σ=2 | Sụt σ=5 | Sụt σ=10 | Sụt σ=20 |
|---|---|---|---|---|---|---|
| Roberts (2×2) | KNN (k=5) | 0.9007 ± 0.0194 | +0.461 ± 0.017 | +0.789 ± 0.019 | +0.813 ± 0.019 | +0.813 ± 0.019 |
| Roberts (2×2) | LogReg | 0.9311 ± 0.0092 | +0.671 ± 0.020 | +0.839 ± 0.006 | +0.843 ± 0.009 | +0.843 ± 0.009 |
| Prewitt (3×3) | KNN (k=5) | 0.8902 ± 0.0190 | +0.026 ± 0.020 | +0.523 ± 0.025 | +0.799 ± 0.014 | +0.803 ± 0.019 |
| Prewitt (3×3) | LogReg | 0.8933 ± 0.0078 | +0.195 ± 0.018 | +0.769 ± 0.013 | +0.806 ± 0.007 | +0.806 ± 0.008 |
| Sobel (3×3) | KNN (k=5) | 0.8899 ± 0.0194 | +0.023 ± 0.022 | +0.535 ± 0.021 | +0.800 ± 0.017 | +0.802 ± 0.019 |
| Sobel (3×3) | LogReg | 0.8917 ± 0.0078 | +0.223 ± 0.021 | +0.774 ± 0.014 | +0.804 ± 0.007 | +0.804 ± 0.008 |
| Laplacian (bậc hai) | KNN (k=5) | 0.8859 ± 0.0145 | +0.601 ± 0.008 | +0.797 ± 0.014 | +0.798 ± 0.014 | +0.798 ± 0.014 |
| Laplacian (bậc hai) | LogReg | 0.9136 ± 0.0155 | +0.825 ± 0.015 | +0.826 ± 0.015 | +0.826 ± 0.015 | +0.826 ± 0.015 |

Bảng: C1: Vector cạnh (512 chiều) theo toán tử; nhiễu Gauss trên ảnh chấm; macro-F1 5-fold (nguồn: `results/C1/table.md`)

| Toán tử | σ=2 | σ=5 | σ=10 | σ=20 |
|---|---|---|---|---|
| Roberts (2×2) | 0.35 | 1.00 | 2.14 | 4.47 |
| Prewitt (3×3) | 0.14 | 0.43 | 0.98 | 2.11 |
| Sobel (3×3) | 0.15 | 0.46 | 1.03 | 2.22 |
| Laplacian (bậc hai) | 0.78 | 2.16 | 4.55 | 9.37 |

Bảng: C1: Thay đổi tương đối của vector đặc trưng khi thêm nhiễu (‖f(nhiễu) − f(gốc)‖ / ‖f(gốc)‖) (nguồn: `results/C1/table_feature_change.md`)

![C1: Toán tử cạnh và nhiễu](../results/figures/C1_edge_noise.png)

*Kết luận:* khớp. Ở σ = 2, KNN trên Prewitt và Sobel chỉ sụt 0.026 và 0.023, Roberts sụt 0.461, Laplacian 0.601. Ở σ = 5, vector đặc trưng thay đổi 43 đến 46% với Prewitt/Sobel, 100% với Roberts và 216% với Laplacian. Ngoài dự đoán: vector "tổng theo hàng/cột" kém bền với mọi toán tử, sập hoàn toàn từ σ = 10, vì nhiễu cộng thêm gradient ở mọi điểm ảnh nền và tổng theo hàng/cột cộng dồn hết phần đó.

#### 5.5.3 KNN: P1-P4

**P1: Chọn k.** *Dự đoán:* k nhỏ nhạy nhiễu, k lớn kém nhạy với đặc điểm cục bộ; so quy tắc k = số lớp + 1 với k chọn bằng cross-validation.

| Đặc trưng | k = số lớp + 1 = 5 | k tốt nhất theo CV | Macro-F1 tại k tốt nhất | Chênh so với k=5 | k=1 | k=31 |
|---|---|---|---|---|---|---|
| Moment màu (9 chiều) | 0.9716 ± 0.0084 | 1 | 0.9772 ± 0.0029 | +0.006 | 0.9772 ± 0.0029 | 0.9366 ± 0.0122 |
| Hist HSV (512 chiều) | 0.9645 ± 0.0139 | 1 | 0.9753 ± 0.0053 | +0.011 | 0.9753 ± 0.0053 | 0.8674 ± 0.0260 |
| HOG 64×128 (3780 chiều) | 0.9462 ± 0.0074 | 1 | 0.9665 ± 0.0110 | +0.020 | 0.9665 ± 0.0110 | 0.8706 ± 0.0118 |

Bảng: P1: Quy tắc k = số lớp + 1 so với k chọn bằng cross-validation (nguồn: `results/P1/table.md`)

![P1: KNN theo k](../results/figures/P1_knn_k.png)

*Kết luận:* vế "k lớn" khớp (k = 31 thấp nhất). Vế "k nhỏ nhạy nhiễu" **không xuất hiện**: k = 1 tốt nhất với cả ba đặc trưng, hơn quy tắc k = 5 từ 0.006 đến 0.020. Các lớp tách nhau rõ và mỗi quả thường có nhiều ảnh gần giống nhau (mỗi quả chụp bốn mặt [13]), nên láng giềng gần nhất hầu như luôn cùng lớp; tăng k chỉ kéo thêm điểm ở xa, phần nhiều thuộc lớp đông nhất. Lưới L1 (mục 5.5.5) thử k ∈ {1, 3, 5, 7, 9} với mọi đặc trưng, độ đo và cách chuẩn hóa, và cho cùng kết luận.

**P2: Độ đo và thang đo.** *Dự đoán:* KNN phụ thuộc độ đo và chuẩn hóa; sau khi chuẩn hóa về vector đơn vị, Euclidean và cosine cho cùng thứ hạng láng giềng.

| Độ đo | Chuẩn hóa | Moment màu (9 chiều) | Hist HSV (512 chiều) | HOG 64×128 (3780 chiều) |
|---|---|---|---|---|
| Euclidean | không | 0.9768 ± 0.0047 | 0.9526 ± 0.0057 | 0.9542 ± 0.0076 |
| Euclidean | vector đơn vị (L2) | 0.9698 ± 0.0054 | 0.9364 ± 0.0108 | 0.9542 ± 0.0076 |
| Euclidean | z-score | 0.9716 ± 0.0084 | 0.9645 ± 0.0139 | 0.9462 ± 0.0074 |
| Manhattan | không | 0.9772 ± 0.0039 | 0.9644 ± 0.0090 | 0.9782 ± 0.0075 |
| Manhattan | vector đơn vị (L2) | 0.9671 ± 0.0060 | 0.9562 ± 0.0127 | 0.9782 ± 0.0075 |
| Manhattan | z-score | 0.9741 ± 0.0084 | 0.9610 ± 0.0092 | 0.9751 ± 0.0099 |
| Cosine | không | 0.9698 ± 0.0054 | 0.9364 ± 0.0108 | 0.9542 ± 0.0076 |
| Cosine | vector đơn vị (L2) | 0.9698 ± 0.0054 | 0.9364 ± 0.0108 | 0.9542 ± 0.0076 |
| Hellinger | L1 rồi lấy căn | không áp dụng (có giá trị âm) | 0.9756 ± 0.0146 | 0.9569 ± 0.0106 |

Bảng: P2: KNN (k=5) theo độ đo và cách chuẩn hóa; macro-F1 5-fold (nguồn: `results/P2/table.md`)

| Đặc trưng | Đã chuẩn hóa đơn vị: cùng 10 láng giềng, cùng thứ tự | Đã chuẩn hóa đơn vị: cùng tập 10 láng giềng | Chưa chuẩn hóa: cùng tập 10 láng giềng |
|---|---|---|---|
| Moment màu (9 chiều) | 99.3% | 100.0% | 11.2% |
| Hist HSV (512 chiều) | 100.0% | 100.0% | 18.1% |
| HOG 64×128 (3780 chiều) | 100.0% | 100.0% | 99.3% |

Bảng: P2: Euclidean so với cosine: tỉ lệ ảnh truy vấn có cùng 10 láng giềng gần nhất (420 ảnh truy vấn, 1680 ảnh tham chiếu) (nguồn: `results/P2/table_rank_agreement.md`)

*Kết luận:* khớp. Sau chuẩn hóa đơn vị, 100% ảnh truy vấn có cùng tập 10 láng giềng theo Euclidean và theo cosine (trước chuẩn hóa: 11% với moment, 18% với Hist HSV); macro-F1 của hai cách trùng nhau. Manhattan tốt nhất trên HOG (0.978 so với 0.954 của Euclidean). P2 cố định k = 5; lưới L1 so các độ đo và cách chuẩn hóa ở mọi k.

**P3: Ưu tiên điểm gần.** *Dự đoán:* `weights='distance'` giúp khi các lớp chồng lấn, nhất là với lớp ít ảnh.

| Đặc trưng | k | Macro-F1 uniform | Macro-F1 distance | Recall Bangla Kola (lớp ít ảnh nhất) uniform | Recall Bangla Kola distance | Recall thấp nhất trong 4 lớp uniform → distance |
|---|---|---|---|---|---|---|
| Moment màu (9 chiều) | 5 | 0.9716 ± 0.0084 | 0.9721 ± 0.0079 | 0.9841 ± 0.0129 | 0.9841 ± 0.0129 | 0.922 → 0.924 |
| Moment màu (9 chiều) | 15 | 0.9551 ± 0.0080 | 0.9613 ± 0.0063 | 0.9416 ± 0.0262 | 0.9682 ± 0.0180 | 0.888 → 0.888 |
| Hist HSV (512 chiều) | 5 | 0.9645 ± 0.0139 | 0.9665 ± 0.0129 | 0.9814 ± 0.0066 | 0.9814 ± 0.0066 | 0.879 → 0.888 |
| Hist HSV (512 chiều) | 15 | 0.9305 ± 0.0132 | 0.9334 ± 0.0142 | 0.9523 ± 0.0180 | 0.9549 ± 0.0216 | 0.756 → 0.765 |
| HOG 64×128 (3780 chiều) | 5 | 0.9462 ± 0.0074 | 0.9487 ± 0.0077 | 0.9549 ± 0.0214 | 0.9523 ± 0.0257 | 0.816 → 0.830 |
| HOG 64×128 (3780 chiều) | 15 | 0.9116 ± 0.0107 | 0.9142 ± 0.0102 | 0.9204 ± 0.0327 | 0.9231 ± 0.0362 | 0.697 → 0.706 |

Bảng: P3: Bình chọn đa số (uniform) so với ưu tiên điểm gần (distance); 5-fold (nguồn: `results/P3/table.md`)

*Kết luận:* trong từng phép so riêng lẻ ở bảng này thì chưa đủ cơ sở phân biệt. Macro-F1 đổi khoảng 0.006 trở xuống; recall của Bangla Kola (lớp ít ảnh nhất) đổi từ -0.003 đến +0.027, nhỏ hơn hoặc xấp xỉ độ lệch chuẩn giữa các fold. Lưới L1 bổ sung bằng chứng về dấu (mục 5.5.5).

**P4: K-D Tree và Ball Tree.** *Dự đoán:* chỉ tăng tốc, không đổi kết quả, và kém hiệu quả khi nhiều chiều.

| Đặc trưng | brute: dựng (ms) | brute: dự đoán 420 ảnh (ms) | kd_tree: dựng (ms) | kd_tree: dự đoán 420 ảnh (ms) | kd_tree: kết quả trùng brute | ball_tree: dựng (ms) | ball_tree: dự đoán 420 ảnh (ms) | ball_tree: kết quả trùng brute |
|---|---|---|---|---|---|---|---|---|
| Moment màu (9 chiều) | 0.8 | 2.3 | 1.6 | 3.4 | có | 1.0 | 3.8 | có |
| Hist HSV (512 chiều) | 3.1 | 17.1 | 22.0 | 224.5 | có | 17.5 | 177.8 | có |
| HOG 64×128 (3780 chiều) | 6.1 | 76.2 | 198.2 | 2318.0 | có | 161.6 | 1922.9 | có |

Bảng: P4: Brute Force, K-D Tree, Ball Tree (k=5, 1680 ảnh tham chiếu, 420 ảnh truy vấn, 1 luồng, trung vị 3 lần) (nguồn: `results/P4/table.md`)

| Số điểm tham chiếu | brute: dự đoán 420 ảnh (ms) | kd_tree: dự đoán 420 ảnh (ms) | ball_tree: dự đoán 420 ảnh (ms) |
|---|---|---|---|
| 1680 | 5.3 | 5.0 | 3.8 |
| 8400 | 25.5 | 5.9 | 11.1 |
| 33600 | 125.5 | 8.3 | 13.5 |
| 100800 | 347.5 | 14.6 | 42.0 |

Bảng: P4 (phụ): Đặc trưng 9 chiều, tập tham chiếu nhân bản kèm nhiễu Gauss σ=0.05 (dữ liệu tổng hợp, chỉ để đo thời gian) (nguồn: `results/P4/table_scaling.md`)

![P4: Thuật toán tìm láng giềng](../results/figures/P4_knn_algorithms.png)

*Kết luận:* khớp, kèm điều kiện. Kết quả trùng Brute Force trong mọi trường hợp. Với 3780 chiều, K-D Tree chậm hơn Brute Force khoảng 30 lần. Với 9 chiều và 1680 ảnh tham chiếu, cây chưa có lợi rõ (thời gian chỉ vài ms nên dao động giữa các lần đo); từ 8400 điểm trở lên K-D Tree mới nhanh hơn rõ (0.0059 s so với 0.0255 s cho 420 ảnh). Cây chỉ có lợi khi **ít chiều và tập tham chiếu đủ lớn**, nên cấu hình của đồ án giữ Brute Force.

#### 5.5.4 Phân đoạn tách nền: S1, S2

**S1: Các phương pháp phân đoạn.** *Tính chất:* ngưỡng toàn cục chỉ tốt khi nền và vật tách biệt về mức xám; Otsu tự chọn ngưỡng; k-means gom theo màu. Dữ liệu không có nhãn mask, nên nhóm đánh giá định tính bằng hình, kèm hai chỉ số không cần nhãn: số mảnh rời và tỉ lệ lỗ thủng.

| Phương pháp | Số mảnh rời (trung bình) | Số mảnh rời (trung vị) | Tỉ lệ lỗ thủng trong vật | Tỉ lệ diện tích vật | IoU với phương pháp được chọn |
|---|---|---|---|---|---|
| Ngưỡng toàn cục (T=127) | 11.6 | 9 | 0.085 | 0.105 | 0.689 |
| Otsu (ảnh xám) | 2.9 | 2 | 0.052 | 0.149 | 0.799 |
| Ngưỡng thích nghi | 16.9 | 14 | 0.282 | 0.081 | 0.561 |
| K-means màu (k=2) | 2.5 | 1 | 0.027 | 0.140 | 0.859 |
| Otsu trên khoảng cách màu tới nền | 2.5 | 1 | 0.010 | 0.145 | 0.971 |
| Otsu khoảng cách màu + hậu xử lý (dùng cho S2) | 1.0 | 1 | 0.000 | 0.144 | 1.000 |

Bảng: S1: Chỉ số không cần nhãn mask trên 400 ảnh (100 ảnh mỗi lớp) (nguồn: `results/S1/table.md`)

![S1: Các phương pháp phân đoạn](../results/figures/S1_segmentation.png)

*Kết luận:* khớp. Ngưỡng toàn cục và ngưỡng thích nghi cắt nhầm phần vỏ sáng màu thành nền (lỗ thủng 0.085 và 0.282), vì trên ảnh xám vỏ vàng sáng gần bằng nền. Ngưỡng thích nghi chỉ bắt được viền và vân. Các cách dựa trên màu (k-means, Otsu trên khoảng cách màu tới nền) cho mask liền nhất, vì nền trơn sáng khác quả chuối về màu rõ hơn về mức xám. Mask Otsu trên khoảng cách màu còn trung bình 2.5 mảnh rời; bước hậu xử lý do nhóm thêm (mục 4.4) đưa về đúng 1 mảnh, không lỗ thủng. Mask của S2 và L5 là Otsu (bài giảng) trên ảnh khoảng cách màu tới nền, cộng hậu xử lý do nhóm thêm.

**S2: Mô hình dựa vào quả chuối hay vào nền?** *Dự đoán:* nếu chỉ dùng vùng nền mà vẫn phân loại tốt thì dữ liệu có thiên lệch theo bối cảnh chụp. S2 dùng Hist HSV + LogReg, cấu hình màu chọn ở L1 (trước L10), không phải CCV của `trad_color`; dòng này có nhãn "[màu]" trong bảng. Ảnh "chỉ nền" có được bằng cách xóa quả bằng inpainting theo phương pháp Telea [11] (ngoài bài giảng, chỉ dùng để tạo dữ liệu kiểm thử).

| Đặc trưng + bộ phân lớp | Phiên bản ảnh | Macro-F1 | Accuracy |
|---|---|---|---|
| Hist HSV (8,8,8) + LogReg C=0.1 [màu] | Toàn ảnh | 0.9913 ± 0.0051 | 0.9924 ± 0.0046 |
| HOG 64×128 + LogReg C=0.1 | Toàn ảnh | 0.9861 ± 0.0069 | 0.9886 ± 0.0055 |
| Hist H-S + HOG + LogReg C=100 [truyền thống tốt nhất] | Toàn ảnh | 0.9964 ± 0.0031 | 0.9967 ± 0.0029 |
| Hist HSV (8,8,8) + LogReg C=0.1 [màu] | Chỉ vùng chuối | 0.9639 ± 0.0102 | 0.9671 ± 0.0084 |
| HOG 64×128 + LogReg C=0.1 | Chỉ vùng chuối | 0.8844 ± 0.0090 | 0.8881 ± 0.0087 |
| Hist H-S + HOG + LogReg C=100 [truyền thống tốt nhất] | Chỉ vùng chuối | 0.9584 ± 0.0054 | 0.9610 ± 0.0049 |
| Hist HSV (8,8,8) + LogReg C=0.1 [màu] | Chỉ vùng nền | 0.9335 ± 0.0077 | 0.9433 ± 0.0076 |
| HOG 64×128 + LogReg C=0.1 | Chỉ vùng nền | 0.9797 ± 0.0086 | 0.9829 ± 0.0076 |
| Hist H-S + HOG + LogReg C=100 [truyền thống tốt nhất] | Chỉ vùng nền | 0.9862 ± 0.0050 | 0.9881 ± 0.0050 |

Bảng: S2: Đặc trưng rút trên toàn ảnh, chỉ vùng chuối, chỉ vùng nền; macro-F1 5-fold (train+val) (nguồn: `results/S2/table.md`)

| Đặc trưng + bộ phân lớp | Số chiều | Macro-F1 | Accuracy |
|---|---|---|---|
| HOG của 4 góc ảnh (128×128) + LogReg C=0.1 | 8100 | 0.9679 ± 0.0084 | 0.9733 ± 0.0070 |
| Hist HSV (8,8,8) của 4 góc ảnh + LogReg C=0.1 | 512 | 0.9395 ± 0.0086 | 0.9481 ± 0.0079 |

Bảng: S2: Chỉ dùng 4 góc ảnh 64×64 (không cần mask; trung bình 2.5% điểm ảnh ở góc thuộc vùng chuối đã nới rộng) (nguồn: `results/S2/table_corners.md`)

| Đặc trưng + bộ phân lớp | Số chiều | Macro-F1 | Accuracy |
|---|---|---|---|
| Màu Lab trung bình của nền (3 số) + KNN k=5 | 3 | 0.9375 ± 0.0112 | 0.9476 ± 0.0110 |
| Màu Lab trung bình của nền (3 số) + LogReg | 3 | 0.6180 ± 0.0271 | 0.6933 ± 0.0181 |
| Tỉ lệ diện tích quả chuối trong ảnh (1 số) + KNN k=5 | 1 | 0.6189 ± 0.0220 | 0.6419 ± 0.0162 |
| HOG của mask nhị phân (chỉ hình bóng) + LogReg C=0.1 | 3780 | 0.8577 ± 0.0170 | 0.8619 ± 0.0144 |

Bảng: S2: Hai phép thử cực đoan: chỉ màu nền, chỉ kích thước/hình bóng (nguồn: `results/S2/table_extreme.md`)

| Lớp | Nền: L trung bình ± std | Nền: a | Nền: b | Tỉ lệ diện tích quả chuối |
|---|---|---|---|---|
| Bangla Kola | 201.1 ± 13.7 | 128.1 ± 1.1 | 128.3 ± 2.1 | 0.136 |
| Champa Kola | 190.2 ± 11.7 | 127.2 ± 0.4 | 123.6 ± 0.9 | 0.164 |
| Sabri Kola | 207.4 ± 12.4 | 127.3 ± 1.0 | 119.9 ± 10.4 | 0.054 |
| Sagor Kola | 196.1 ± 20.1 | 128.2 ± 0.7 | 128.2 ± 2.3 | 0.220 |

Bảng: S2: Màu nền (Lab của OpenCV, thang 0-255) và kích thước quả theo lớp (train+val) (nguồn: `results/S2/table_background_stats.md`)

![S2: Toàn ảnh, chỉ chuối, chỉ nền](../results/figures/S2_background_bias.png)

![S2: Ba dạng ảnh](../results/figures/S2_versions.png)

*Kết luận:* **dữ liệu có thiên lệch theo bối cảnh chụp.** Chỉ vùng nền (quả đã bị xóa) vẫn cho 0.9335 đến 0.9862 với ba cấu hình thủ công. Chỉ dùng 4 góc ảnh 64×64, nơi trung bình chỉ 2.5% điểm ảnh thuộc vùng chuối, HOG vẫn đạt 0.9679 và Hist HSV 0.9395. Chỉ 3 con số là màu trung bình của nền đã cho KNN đạt 0.9375. Mỗi lớp được chụp trong điều kiện riêng: nền Sabri Kola ngả xanh lam hơn (b thấp hơn: 119.9 so với 123.6 đến 128.3 ở các lớp khác), quả Sabri chiếm 5.4% diện tích ảnh so với 22.0% ở Sagor. Khi chỉ nhìn quả chuối, cấu hình truyền thống tốt nhất còn 0.9584; con số này gần với khả năng phân biệt giống bằng chính quả chuối hơn. Phần 3 lặp lại phép đo này với CNN (mục 5.7.7).

#### 5.5.5 Chọn cấu hình trên dev: lưới L1 họ màu, họ cạnh và KNN, L6, L5

**Câu hỏi.** Các thí nghiệm trên đổi từng yếu tố một. Trong mọi tổ hợp đặc trưng màu × bộ phân lớp × siêu tham số, tổ hợp nào tốt nhất, và kết luận về từng yếu tố có còn đúng khi các yếu tố khác đổi không?

**Thiết kế lưới L1** (hàm lưới chung ở `src/experiments/chung/grid.py`; họ màu: mã `L1-mau`, `src/experiments/thaiduy/color_grid.py`; họ cạnh: mã `L1-canh`, `src/experiments/thaiduy/edge_grid.py`; HOG và ghép: mã `L1-hinh`, `src/experiments/quocduy/grid.py`). Đặc trưng: 11 đặc trưng đơn (6 màu, 4 cạnh, HOG) và 30 cặp ghép màu × hình dạng (phần ghép ở mục 5.6.3). Bộ phân lớp: KNN với k ∈ {1, 3, 5, 7, 9} × 4 cặp chuẩn hóa và độ đo (`KNN_SCALINGS`) × 2 cách bình chọn, và LogReg với 5 mức C. Vector đơn vị và Hellinger chỉ chạy cho đặc trưng đơn, Hellinger chỉ cho đặc trưng dạng histogram. Tổng cộng 1925 cấu hình, 5-fold CV trên train+val (`results/L1/summary.json`).

| Họ | Đặc trưng | Số chiều | Số cấu hình | KNN | LogReg |
|---|---|---|---|---|---|
| màu | Hist HSV | 512 | 45 | 0.9875 ± 0.0062 | 0.9913 ± 0.0051 |
| màu | Hist H-S | 64 | 45 | 0.9861 ± 0.0038 | 0.9854 ± 0.0078 |
| HOG | HOG | 3780 | 45 | 0.9831 ± 0.0040 | 0.9861 ± 0.0069 |
| màu | Hist RGB | 96 | 45 | 0.9854 ± 0.0063 | 0.9759 ± 0.0137 |
| màu | Moment màu | 9 | 35 | 0.9785 ± 0.0036 | 0.9103 ± 0.0103 |
| màu | CCV | 128 | 35 | 0.9674 ± 0.0145 | 0.9752 ± 0.0058 |
| màu | Màu chủ đạo | 12 | 35 | 0.9601 ± 0.0076 | 0.9089 ± 0.0064 |
| cạnh | Cạnh Roberts | 512 | 35 | 0.9550 ± 0.0147 | 0.9309 ± 0.0086 |
| cạnh | Cạnh Prewitt | 512 | 35 | 0.9527 ± 0.0125 | 0.8926 ± 0.0088 |
| cạnh | Cạnh Sobel | 512 | 35 | 0.9524 ± 0.0138 | 0.8930 ± 0.0137 |
| cạnh | Cạnh Laplacian | 512 | 35 | 0.9406 ± 0.0135 | 0.9157 ± 0.0168 |

Bảng: L1: đặc trưng đơn × bộ phân lớp (macro-F1, 5-fold CV) (nguồn: `results/L1/table_single.md`)

- Đặc trưng màu đơn tốt nhất là Hist HSV (0.9913 với LogReg), kế đó là Hist H-S và Hist RGB với KNN (0.9861 và 0.9854).
- Moment màu và màu chủ đạo (9 và 12 chiều) chỉ tốt với KNN (0.9785 và 0.9601), kém hẳn với LogReg (0.9103 và 0.9089). Lý do đã đo ở P6: quá ít chiều để một biên tuyến tính tách được 4 lớp.
- **Họ cạnh:** Roberts tốt nhất (0.9550 với KNN), Laplacian kém nhất (0.9406). Ở cả bốn toán tử KNN hơn LogReg (Roberts: 0.9550 so với 0.9309). Trên dev không có nhiễu, nên điểm yếu của Roberts với nhiễu đã đo ở C1 không hiện ra trong lưới; hệ quả của nó thấy ở nhánh G (mục 5.5.7). Mọi vector cạnh đều kém các đặc trưng màu tốt và HOG (0.9861).

**Từng lựa chọn của KNN so với phương án thay thế.** Bảng dưới so từng cặp phương án của một yếu tố: lấy mọi cặp cấu hình giống hệt nhau ở mọi yếu tố khác và chỉ khác ở yếu tố đang xét (`results/L1/table_factors.md`).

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

Bảng: L1: so từng cặp phương án của một yếu tố, mọi yếu tố khác giữ nguyên (macro-F1 5-fold CV) (nguồn: `results/L1/table_factors.md`)

| Đặc trưng | k=1 | k=3 | k=5 | k=7 | k=9 | Cấu hình tốt nhất | Accuracy | Macro-F1 |
|---|---|---|---|---|---|---|---|---|
| Hist RGB | 0.9854 | 0.9811 | 0.9763 | 0.9748 | 0.9690 | k=1, Manhattan, bình chọn số đông | 0.9867 | 0.9854 ± 0.0063 |
| Hist HSV | 0.9875 | 0.9803 | 0.9765 | 0.9719 | 0.9703 | k=1, Hellinger, bình chọn số đông | 0.9890 | 0.9875 ± 0.0062 |
| Hist H-S | 0.9861 | 0.9813 | 0.9803 | 0.9784 | 0.9745 | k=1, Manhattan, bình chọn số đông | 0.9862 | 0.9861 ± 0.0038 |
| Moment màu | 0.9785 | 0.9775 | 0.9755 | 0.9726 | 0.9714 | k=1, Manhattan, bình chọn số đông | 0.9814 | 0.9785 ± 0.0036 |
| Màu chủ đạo | 0.9601 | 0.9576 | 0.9538 | 0.9491 | 0.9486 | k=1, Euclidean, bình chọn số đông | 0.9624 | 0.9601 ± 0.0076 |
| CCV | 0.9674 | 0.9609 | 0.9552 | 0.9553 | 0.9442 | k=1, Manhattan, bình chọn số đông | 0.9714 | 0.9674 ± 0.0145 |
| Cạnh Roberts | 0.9550 | 0.9499 | 0.9464 | 0.9398 | 0.9340 | k=1, Manhattan, bình chọn số đông | 0.9590 | 0.9550 ± 0.0147 |
| Cạnh Prewitt | 0.9527 | 0.9448 | 0.9389 | 0.9331 | 0.9292 | k=1, Manhattan, bình chọn số đông | 0.9562 | 0.9527 ± 0.0125 |
| Cạnh Sobel | 0.9524 | 0.9446 | 0.9403 | 0.9343 | 0.9299 | k=1, Manhattan, bình chọn số đông | 0.9562 | 0.9524 ± 0.0138 |
| Cạnh Laplacian | 0.9406 | 0.9373 | 0.9355 | 0.9328 | 0.9248 | k=1, Manhattan, bình chọn số đông | 0.9462 | 0.9406 ± 0.0135 |
| HOG | 0.9831 | 0.9818 | 0.9770 | 0.9714 | 0.9671 | k=1, Manhattan, bình chọn số đông | 0.9838 | 0.9831 ± 0.0040 |

Bảng: L1: KNN trên từng đặc trưng đơn, macro-F1 5-fold CV tốt nhất theo k (mỗi đặc trưng 30 hoặc 40 cấu hình KNN) (nguồn: `results/L1/table_knn.md`)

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

Bảng: L1: KNN theo cách chuẩn hóa và độ đo trên từng đặc trưng đơn, macro-F1 5-fold CV tốt nhất trên mọi k và cách bình chọn (nguồn: `results/L1/table_knn_scale.md`)

- **k = 1** tốt nhất trên 11/11 đặc trưng đơn. Trên toàn lưới, k = 3, 5, 7, 9 kém k = 1 ở 89.8%, 96.2%, 96.8%, 97.5% số cặp cấu hình, mức kém tăng dần từ 0.0049 lên 0.0213. Kết luận của P1 vì vậy đúng với mọi đặc trưng, mọi độ đo và mọi cách chuẩn hóa. Điều kiện kèm theo: một phần ưu thế này có thể đến từ việc ảnh của cùng một quả nằm ở cả phần học lẫn phần chấm khi chia ngẫu nhiên (mục 6.3).
- **Manhattan hơn Euclidean** (cùng z-score) ở 92.1% trong 710 cặp cấu hình, trung bình +0.0230. Vì sao: Euclidean bình phương từng hiệu, nên vài chiều lệch lớn chi phối khoảng cách. Sau z-score, các chiều gần như không đổi trên tập huấn luyện (bin hiếm của histogram, cell nền của HOG) bị chia cho một độ lệch chuẩn rất nhỏ nên dễ thành chiều lệch lớn (cơ chế đo ở C4). Manhattan cộng trị tuyệt đối nên ít bị vài chiều đó chi phối.
- **Hellinger hơn z-score + Euclidean** ở 97.5% trong 40 cặp cấu hình (+0.0072), và là cấu hình KNN tốt nhất của Hist HSV (0.9875). Nhưng nó không hơn z-score + Manhattan trên Hist RGB, Hist H-S và HOG, nên không được chọn làm mặc định.
- **Vector đơn vị kém z-score** ở 85.5% trong 110 cặp cấu hình (-0.0253). Chuẩn hóa về vector đơn vị chỉ đổi độ dài của cả vector, không cân bằng thang đo giữa các chiều. HOG là ngoại lệ (0.9731 so với 0.9665) vì mỗi block của HOG đã được chuẩn hóa L2.
- **Ưu tiên điểm gần** tốt hơn bình chọn số đông ở 78.1% trong 785 cặp, bằng nhau ở 20.4% và kém hơn ở 1.5%; trung bình +0.0022. Phần "bằng nhau" gần như toàn bộ là các cấu hình k = 1: chỉ có một láng giềng thì không có gì để bình chọn. L1 không đổi độ lớn mà P3 đo được nhưng bổ sung bằng chứng về dấu.

**L6: số bin histogram × bộ phân lớp** (`results/L6/table.md`). M3 mới quét số bin với bộ phân lớp cố định; L6 chạy mỗi mức số bin với đủ lưới bộ phân lớp của L1.

| Đặc trưng | Số chiều | KNN | LogReg | Tốt nhất | Nguồn |
|---|---|---|---|---|---|
| Hist RGB (16 bin) | 48 | 0.9848 ± 0.0064 (k=1, Manhattan, bình chọn số đông) | 0.9787 ± 0.0121 (C=1) | 0.9848 | L6 |
| Hist RGB (32 bin) | 96 | 0.9854 ± 0.0063 (k=1, Manhattan, bình chọn số đông) | 0.9759 ± 0.0137 (C=1) | 0.9854 | L1 |
| Hist RGB (64 bin) | 192 | 0.9843 ± 0.0048 (k=1, Manhattan, bình chọn số đông) | 0.9765 ± 0.0120 (C=1) | 0.9843 | L6 |
| Hist HSV (4×4×4 bin) | 64 | 0.9838 ± 0.0032 (k=1, Hellinger, bình chọn số đông) | 0.9670 ± 0.0106 (C=10) | 0.9838 | L6 |
| Hist HSV (8×8×8 bin) | 512 | 0.9875 ± 0.0062 (k=1, Hellinger, bình chọn số đông) | 0.9913 ± 0.0051 (C=0.1) | 0.9913 | L1 |
| Hist HSV (16×16×16 bin) | 4096 | 0.9919 ± 0.0046 (k=1, Hellinger, bình chọn số đông) | 0.9927 ± 0.0034 (C=0.1) | 0.9927 | L6 |
| Hist H-S (4×4 bin) | 16 | 0.9662 ± 0.0066 (k=1, Hellinger, bình chọn số đông) | 0.9382 ± 0.0097 (C=100) | 0.9662 | L6 |
| Hist H-S (8×8 bin) | 64 | 0.9861 ± 0.0038 (k=1, Manhattan, bình chọn số đông) | 0.9854 ± 0.0078 (C=1) | 0.9861 | L1 |
| Hist H-S (16×16 bin) | 256 | 0.9896 ± 0.0056 (k=1, Hellinger, bình chọn số đông) | 0.9870 ± 0.0044 (C=0.1) | 0.9896 | L6 |

Bảng: L6: số bin histogram × bộ phân lớp, macro-F1 5-fold CV của cấu hình tốt nhất mỗi bộ phân lớp (nguồn: `results/L6/table.md`)

| Mô hình | Cấu hình đã chốt | CV đã chốt | Cấu hình mới tốt nhất | CV mới | Chênh (mới - đã chốt) | Quyết định |
|---|---|---|---|---|---|---|
| trad_color | Hist HSV (8,8,8) + LogReg C=0.1 | 0.9913 ± 0.0051 | Hist HSV (16×16×16 bin) + LogReg C=0.1 | 0.9927 ± 0.0034 | +0.0013 | giữ (chưa đủ cơ sở phân biệt) |

Bảng: L6: quy tắc ghi trước khi chạy: chỉ thay cấu hình đã chốt khi cấu hình mới hơn nó quá một độ lệch chuẩn CV (nguồn: `results/L6/table_rule.md`)

*Nhận xét L6: giữ số bin của bài giảng.* Hist HSV 16×16×16 bin đạt 0.9927, hơn Hist HSV (8,8,8) 0.0013, nhỏ hơn độ lệch chuẩn 0.0051, trong khi số chiều gấp 8 lần. Hist H-S 16×16 bin đạt 0.9896, hơn bản 8×8 bin (0.9861) 0.0035, cũng trong nhiễu. Bớt bin thì kém rõ: Hist H-S 4×4 còn 0.9662.

**L5: vùng ảnh đưa vào rút đặc trưng.** Tách nền hoặc cắt theo quả có giúp đặc trưng thủ công không? Ba mức (nền phẳng, cắt theo khung bao giữ nền, nền phẳng rồi cắt; mức toàn ảnh là L1) × 11 đặc trưng đơn và 6 cặp màu + HOG × lưới bộ phân lớp của L1. Cấu hình chọn theo CV của mỗi mức được chấm thêm trên test gốc và test nền hoán đổi, không dùng để chọn (`results/L5/table.md`).

| Vùng ảnh | Cấu hình tốt nhất (theo CV) | Macro-F1 5-fold CV | Macro-F1 test gốc | Macro-F1 test nền hoán đổi |
|---|---|---|---|---|
| Toàn ảnh | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 0.9964 ± 0.0031 | 1.0000 | 0.4099 |
| Nền phẳng | Hist HSV + KNN k=1, Hellinger, bình chọn số đông | 0.9928 ± 0.0029 | 0.9906 | 0.9217 |
| Cắt theo khung bao, giữ nền | Hist HSV + KNN k=1, Hellinger, bình chọn số đông | 0.9904 ± 0.0052 | 0.9864 | 0.1757 |
| Nền phẳng + cắt | Hist HSV + KNN k=1, Hellinger, bình chọn số đông | 0.9945 ± 0.0016 | 0.9931 | 0.9208 |

Bảng: L5: vùng ảnh đưa vào rút đặc trưng; chọn theo 5-fold CV, test gốc và test nền hoán đổi chỉ chấm cho cấu hình được chọn (nguồn: `results/L5/table.md`)

| Bộ đặc trưng | Toàn ảnh | Nền phẳng | Cắt theo khung bao, giữ nền | Nền phẳng + cắt |
|---|---|---|---|---|
| Hist RGB | 0.9854 | 0.9612 | 0.9793 | 0.9548 |
| Hist HSV | 0.9913 | 0.9928 | 0.9904 | 0.9945 |
| Hist H-S | 0.9861 | 0.9878 | 0.9869 | 0.9859 |
| Moment màu | 0.9785 | 0.9337 | 0.9693 | 0.9074 |
| Màu chủ đạo | 0.9601 | 0.9138 | 0.9237 | 0.8500 |
| CCV | 0.9752 | 0.9440 | 0.9550 | 0.9171 |
| Cạnh Roberts | 0.9550 | 0.8767 | 0.7795 | 0.8131 |
| Cạnh Prewitt | 0.9527 | 0.8790 | 0.7839 | 0.8123 |
| Cạnh Sobel | 0.9524 | 0.8797 | 0.7833 | 0.8130 |
| Cạnh Laplacian | 0.9406 | 0.8734 | 0.8280 | 0.8391 |
| HOG | 0.9861 | 0.9158 | 0.9480 | 0.8554 |
| Hist RGB + HOG | 0.9935 | 0.9558 | 0.9758 | 0.9521 |
| Hist HSV + HOG | 0.9962 | 0.9817 | 0.9903 | 0.9742 |
| Hist H-S + HOG | 0.9964 | 0.9665 | 0.9874 | 0.9516 |
| Moment màu + HOG | 0.9879 | 0.9294 | 0.9801 | 0.9026 |
| Màu chủ đạo + HOG | 0.9884 | 0.9297 | 0.9630 | 0.8980 |
| CCV + HOG | 0.9944 | 0.9612 | 0.9824 | 0.9426 |

Bảng: L5: macro-F1 5-fold CV tốt nhất của từng bộ đặc trưng theo vùng ảnh (nguồn: `results/L5/table_features.md`)

| Mô hình | Cấu hình đã chốt | CV đã chốt | Cấu hình mới tốt nhất | CV mới | Chênh (mới - đã chốt) | Quyết định |
|---|---|---|---|---|---|---|
| trad_fusion | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 0.9964 ± 0.0031 | Hist HSV [bg] + KNN k=1, Hellinger, bình chọn số đông | 0.9928 ± 0.0029 | -0.0036 | giữ (kém hơn quá 1 ĐLC) |
| trad_fusion | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 0.9964 ± 0.0031 | Hist HSV [crop] + KNN k=1, Hellinger, bình chọn số đông | 0.9904 ± 0.0052 | -0.0060 | giữ (kém hơn quá 1 ĐLC) |
| trad_fusion | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 0.9964 ± 0.0031 | Hist HSV [bg+crop] + KNN k=1, Hellinger, bình chọn số đông | 0.9945 ± 0.0016 | -0.0019 | giữ (chưa đủ cơ sở phân biệt) |

Bảng: L5: quy tắc ghi trước khi chạy: chỉ thay cấu hình đã chốt khi cấu hình mới hơn nó quá một độ lệch chuẩn CV (nguồn: `results/L5/table_rule.md`)

*Nhận xét L5: giữ dùng toàn ảnh.* Ở cả ba mức của L5, cấu hình tốt nhất theo CV đều thấp hơn cấu hình đã chốt (-0.0036, -0.0060, -0.0019).

- Nền phẳng làm HOG giảm mạnh (0.9861 xuống 0.9158) và cả bốn vector cạnh giảm (Roberts 0.9550 xuống 0.8767). Lời giải thích của nhóm (chưa đo riêng): đường viền mask tạo ra cạnh giả và cắt mất chi tiết ở rìa quả. Hist HSV và H-S là ngoại lệ, giữ hoặc tăng nhẹ (HSV 0.9913 lên 0.9928 và 0.9945).
- Ở test nền hoán đổi, cấu hình toàn ảnh chỉ đạt 0.4099, cắt giữ nền 0.1757, còn hai mức có nền phẳng đạt 0.9217 và 0.9208. Đây là bằng chứng nữa cho thấy cấu hình đã chốt dựa nhiều vào nền. Test nền hoán đổi không dùng để chọn, nên đây là nhận xét về độ bền chứ không phải lý do đổi cấu hình.

#### 5.5.6 Chọn cấu hình màu: L10 (tham số màu chủ đạo và CCV)

**Câu hỏi.** Số cụm k = 3 của màu chủ đạo, 64 màu và ngưỡng 1% của CCV được chọn theo cấu hình thường dùng. Đổi chúng có đổi thứ hạng của đặc trưng màu không? L10 dò k ∈ {2, 3, 4, 5, 8} (`DOMINANT_GRID`) và CCV {2, 4, 8} mức mỗi kênh × ngưỡng {0.5%, 1%, 2%} (`CCV_GRID`), mỗi biến thể chạy lưới đặc trưng đơn và lưới ghép với HOG của L1 (`results/L10/table.md`).

| Đặc trưng | Số chiều | KNN | LogReg | Tốt nhất | Nguồn |
|---|---|---|---|---|---|
| Màu chủ đạo (k=2) | 8 | 0.9646 ± 0.0113 (k=1, Euclidean, bình chọn số đông) | 0.9277 ± 0.0144 (C=100) | 0.9646 | L10 |
| Màu chủ đạo (k=2) + HOG | 3788 | 0.9878 ± 0.0055 (k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9897 ± 0.0048 (C=100, chuẩn hóa từng phần) | 0.9897 | L10 |
| Màu chủ đạo (k=3) | 12 | 0.9601 ± 0.0076 (k=1, Euclidean, bình chọn số đông) | 0.9089 ± 0.0064 (C=100) | 0.9601 | L1 |
| Màu chủ đạo (k=3) + HOG | 3792 | 0.9853 ± 0.0054 (k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9884 ± 0.0050 (C=100, chuẩn hóa từng phần) | 0.9884 | L1 |
| Màu chủ đạo (k=4) | 16 | 0.9543 ± 0.0131 (k=1, Manhattan, bình chọn số đông) | 0.9115 ± 0.0089 (C=10) | 0.9543 | L10 |
| Màu chủ đạo (k=4) + HOG | 3796 | 0.9898 ± 0.0023 (k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9891 ± 0.0030 (C=100, chuẩn hóa từng phần) | 0.9898 | L10 |
| Màu chủ đạo (k=5) | 20 | 0.9499 ± 0.0089 (k=1, Manhattan, bình chọn số đông) | 0.9165 ± 0.0083 (C=10) | 0.9499 | L10 |
| Màu chủ đạo (k=5) + HOG | 3800 | 0.9877 ± 0.0030 (k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9886 ± 0.0050 (C=100, chuẩn hóa từng phần) | 0.9886 | L10 |
| Màu chủ đạo (k=8) | 32 | 0.9383 ± 0.0238 (k=3, Manhattan, ưu tiên điểm gần) | 0.9207 ± 0.0173 (C=100) | 0.9383 | L10 |
| Màu chủ đạo (k=8) + HOG | 3812 | 0.9866 ± 0.0040 (k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9903 ± 0.0029 (C=100, chuẩn hóa từng phần) | 0.9903 | L10 |
| CCV (2 mức, ngưỡng 0.5%) | 16 | 0.8419 ± 0.0184 (k=9, Manhattan, ưu tiên điểm gần) | 0.7932 ± 0.0311 (C=100) | 0.8419 | L10 |
| CCV (2 mức, ngưỡng 0.5%) + HOG | 3796 | 0.9858 ± 0.0048 (k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9883 ± 0.0031 (C=10, chuẩn hóa từng phần) | 0.9883 | L10 |
| CCV (2 mức, ngưỡng 1%) | 16 | 0.8361 ± 0.0121 (k=5, Manhattan, ưu tiên điểm gần) | 0.7820 ± 0.0176 (C=100) | 0.8361 | L10 |
| CCV (2 mức, ngưỡng 1%) + HOG | 3796 | 0.9835 ± 0.0058 (k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9872 ± 0.0042 (C=100, chuẩn hóa từng phần) | 0.9872 | L10 |
| CCV (2 mức, ngưỡng 2%) | 16 | 0.8194 ± 0.0195 (k=9, Manhattan, ưu tiên điểm gần) | 0.7703 ± 0.0191 (C=100) | 0.8194 | L10 |
| CCV (2 mức, ngưỡng 2%) + HOG | 3796 | 0.9836 ± 0.0064 (k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9889 ± 0.0029 (C=10, chuẩn hóa từng phần) | 0.9889 | L10 |
| CCV (4 mức, ngưỡng 0.5%) | 128 | 0.9717 ± 0.0097 (k=1, Manhattan, bình chọn số đông) | 0.9746 ± 0.0115 (C=0.1) | 0.9746 | L10 |
| CCV (4 mức, ngưỡng 0.5%) + HOG | 3908 | 0.9867 ± 0.0025 (k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9938 ± 0.0055 (C=100, chuẩn hóa từng phần) | 0.9938 | L10 |
| CCV (4 mức, ngưỡng 1%) | 128 | 0.9674 ± 0.0145 (k=1, Manhattan, bình chọn số đông) | 0.9752 ± 0.0058 (C=1) | 0.9752 | L1 |
| CCV (4 mức, ngưỡng 1%) + HOG | 3908 | 0.9844 ± 0.0030 (k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9944 ± 0.0032 (C=100, chuẩn hóa từng phần) | 0.9944 | L1 |
| CCV (4 mức, ngưỡng 2%) | 128 | 0.9725 ± 0.0096 (k=1, Manhattan, bình chọn số đông) | 0.9687 ± 0.0050 (C=1) | 0.9725 | L10 |
| CCV (4 mức, ngưỡng 2%) + HOG | 3908 | 0.9855 ± 0.0039 (k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9926 ± 0.0017 (C=100, chuẩn hóa từng phần) | 0.9926 | L10 |
| CCV (8 mức, ngưỡng 0.5%) | 1024 | 0.9894 ± 0.0034 (k=1, Manhattan, bình chọn số đông) | 0.9967 ± 0.0020 (C=10) | 0.9967 | L10 |
| CCV (8 mức, ngưỡng 0.5%) + HOG | 4804 | 0.9871 ± 0.0035 (k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9938 ± 0.0028 (C=100, chuẩn hóa từng phần) | 0.9938 | L10 |
| CCV (8 mức, ngưỡng 1%) | 1024 | 0.9884 ± 0.0049 (k=1, Manhattan, bình chọn số đông) | 0.9927 ± 0.0029 (C=0.1) | 0.9927 | L10 |
| CCV (8 mức, ngưỡng 1%) + HOG | 4804 | 0.9866 ± 0.0031 (k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9937 ± 0.0034 (C=100, chuẩn hóa từng phần) | 0.9937 | L10 |
| CCV (8 mức, ngưỡng 2%) | 1024 | 0.9910 ± 0.0057 (k=1, Manhattan, bình chọn số đông) | 0.9896 ± 0.0013 (C=0.1) | 0.9910 | L10 |
| CCV (8 mức, ngưỡng 2%) + HOG | 4804 | 0.9862 ± 0.0034 (k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9938 ± 0.0023 (C=100, chuẩn hóa từng phần) | 0.9938 | L10 |

Bảng: L10: tham số màu chủ đạo và CCV, riêng và ghép HOG, macro-F1 5-fold CV của cấu hình tốt nhất mỗi bộ phân lớp (nguồn: `results/L10/table.md`)

| Mô hình | Cấu hình đã chốt | CV đã chốt | Cấu hình mới tốt nhất | CV mới | Chênh (mới - đã chốt) | Quyết định |
|---|---|---|---|---|---|---|
| trad_color | Hist HSV (8,8,8) + LogReg C=0.1 | 0.9913 ± 0.0051 | CCV (8 mức, ngưỡng 0.5%) + LogReg C=10 | 0.9967 ± 0.0020 | +0.0054 | thay |
| trad_fusion | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 0.9964 ± 0.0031 | CCV (8 mức, ngưỡng 0.5%) + HOG + LogReg C=100, chuẩn hóa từng phần | 0.9938 ± 0.0028 | -0.0026 | giữ (chưa đủ cơ sở phân biệt) |

Bảng: L10: quy tắc ghi trước khi chạy: chỉ thay cấu hình đã chốt khi cấu hình mới hơn nó quá một độ lệch chuẩn CV (nguồn: `results/L10/table_rule.md`)

**Quyết định L10 (quyết định sát ngưỡng).** Theo quy tắc ghi trước khi chạy, biến thể đơn được so với `trad_color` đang chốt (Hist HSV (8,8,8) + LogReg C=0.1, CV 0.9913 ± 0.0051). CCV 8 mức, ngưỡng 0.5% + LogReg C=10 đạt 0.9967 ± 0.0020, hơn +0.0054 so với ĐLC 0.0051. Quy tắc nói "thay", nên `trad_color` đổi từ Hist HSV sang CCV. Phần vượt ngưỡng chỉ 0.0003 (0.0054 so với 0.0051) nên đây là quyết định sát ngưỡng; hai cấu hình này tính trên WSL và trên Windows cho cùng số (máy chạy và mức lệch giữa các lần chạy: mục 4.3.3). Biến thể ghép CCV + HOG tốt nhất (0.9938) thấp hơn `trad_fusion` 0.0026, nên `trad_fusion` giữ nguyên. Màu chủ đạo không biến thể nào vượt CCV hay Hist HSV (tốt nhất 0.9646 với k = 2).

L6 (mục 5.5.5, `results/L6/table_rule.md`) cũng cho một biến thể màu hơn Hist HSV (16×16×16 bin, +0.0013) nhưng chưa vượt ĐLC nên giữ. Hai lưới dùng cùng một quy tắc, nên một mã "thay" và một mã "giữ" là đúng quy tắc, không mâu thuẫn.

#### 5.5.7 Test và phân tích lỗi: `trad_color`, `trad_edge`

Cấu hình `trad_color` học lại trên 2100 ảnh train+val rồi chấm trên 371 ảnh test: macro-F1 0.9965, sai 1 ảnh (`results/final/table.md`, mục 5.8). Trên nhánh G (mục 5.9), cấu hình này rất kém bền với đổi độ sáng (V×0.6: 0.1413, `results/G/table.md`) và che 25% (0.2994): CCV đếm màu trên thang RGB nên nhạy với độ sáng như Hist RGB ở M2.

![CCV + LogReg (trad_color): 1 ảnh test bị đoán sai (code: `src/experiments/chung/error_figs.py`, nguồn `results/final/errors.csv`)](../results/figures/errors_trad_color.png)

Ảnh sai duy nhất là `Sagor_Kola_413.jpg`, một quả Sagor bị đoán thành Bangla với xác suất khoảng 0.88 (`results/final/errors.csv`). Sagor thành Bangla cũng là cặp nhầm nhiều nhất khi gộp 6 mô hình (mục 5.8), và ảnh Sagor bị đoán sai có quả nhỏ hơn trung bình ảnh Sagor được mọi mô hình đoán đúng (bảng diện tích quả ở mục 5.8).

`trad_edge` (Roberts + KNN k=1, Manhattan) học lại trên 2100 ảnh train+val rồi chấm trên 371 ảnh test: macro-F1 0.9641, sai 12 ảnh. Hình dưới là ảnh bị đoán sai thật (code: `src/experiments/chung/error_figs.py`, nguồn `results/final/errors.csv`), xếp theo xác suất của lớp bị đoán sai giảm dần; hình đủ ở `results/figures/errors_trad_edge_all.png`.

![Cạnh Roberts + KNN (trad_edge): 12 ảnh test bị đoán sai, hình hiện 6 ảnh. KNN với k = 1 luôn cho xác suất 1 nên hình không ghi xác suất](../results/figures/errors_trad_edge.png)

`trad_edge` có recall thấp nhất ở lớp Sagor (0.8846, `results/final/table.md`). Nó cùng `trad_hog` đoán sai `Sabri_Kola_5.jpg` thành Sagor (`results/final/table_hard_images.md`, mục 5.8). Vector cạnh chỉ giữ hình chiếu của cạnh lên hai trục, mất hướng và vị trí hai chiều (mục 4.2.5), nên nó là cấu hình yếu nhất của hướng truyền thống cả trên CV lẫn trên test. Trên nhánh G, nhiễu σ = 10 làm `trad_edge` sập còn 0.0850 (`results/G/table.md`), khớp C1: Roberts dùng mặt nạ 2×2, không làm trơn nên nhạy nhiễu.

### 5.6 Phần 2 (Hoàng Quốc Duy): HOG, Logistic Regression, ghép đặc trưng, đánh giá và chọn mô hình

Phần này đi theo thứ tự: HOG (C2-C4), Logistic Regression (P5, P6), ghép đặc trưng (C5, lưới L1 họ HOG và ghép), đánh giá mô hình (I1, L3), chọn mô hình (quy tắc 1 ĐLC, bước chốt, L4a, L4b, L4c), rồi test và phân tích lỗi của `trad_hog` và `trad_fusion`.

#### 5.6.1 HOG: C2-C4

**C2: HOG chuẩn hóa block bền với độ sáng.** *Dự đoán:* lặp lại M2 với HOG; bản có chuẩn hóa bền hơn bản không chuẩn hóa.

| Đặc trưng | Số chiều | Bộ phân lớp | Ảnh gốc | Sụt (V×0.6) | Sụt (V×1.4) |
|---|---|---|---|---|---|
| HOG, chuẩn hóa block L2 | 3780 | KNN (k=5) | 0.9462 ± 0.0074 | +0.009 ± 0.007 | +0.163 ± 0.008 |
| HOG, chuẩn hóa block L2 | 3780 | LogReg | 0.9853 ± 0.0042 | +0.004 ± 0.004 | +0.215 ± 0.033 |
| HOG, không chuẩn hóa block | 1152 | KNN (k=5) | 0.8447 ± 0.0147 | +0.394 ± 0.023 | -0.032 ± 0.011 |
| HOG, không chuẩn hóa block | 1152 | LogReg | 0.9600 ± 0.0040 | +0.079 ± 0.009 | +0.057 ± 0.006 |
| Hist RGB (3×32) | 96 | KNN (k=5) | 0.9645 ± 0.0123 | +0.873 ± 0.013 | +0.760 ± 0.024 |
| Hist RGB (3×32) | 96 | LogReg | 0.9759 ± 0.0137 | +0.764 ± 0.064 | +0.700 ± 0.032 |
| Hist HSV (8,8,8) | 512 | KNN (k=5) | 0.9645 ± 0.0139 | +0.663 ± 0.043 | +0.376 ± 0.025 |
| Hist HSV (8,8,8) | 512 | LogReg | 0.9913 ± 0.0051 | +0.673 ± 0.035 | +0.329 ± 0.009 |
| Hist H-S (8,8) | 64 | KNN (k=5) | 0.9756 ± 0.0064 | +0.000 ± 0.008 | +0.001 ± 0.002 |
| Hist H-S (8,8) | 64 | LogReg | 0.9854 ± 0.0078 | +0.027 ± 0.011 | +0.011 ± 0.004 |

Bảng: C2: Đổi độ sáng (nhân kênh V) với HOG có và không chuẩn hóa block, so với histogram màu; macro-F1 5-fold (nguồn: `results/C2/table.md`)

| Ảnh | Tỉ lệ cell gần như không có gradient | Tỉ lệ điểm ảnh bão hòa (kênh lớn nhất = 255) |
|---|---|---|
| Ảnh gốc | 0.002 | 0.005 |
| V×0.6 | 0.003 | 0.000 |
| V×1.4 | 0.141 | 0.687 |

Bảng: C2: Bão hòa và vùng phẳng khi đổi độ sáng (tập train+val) (nguồn: `results/C2/table_saturation.md`)

*Kết luận:* khớp khi làm tối (V×0.6: bản chuẩn hóa sụt 0.004 đến 0.009, bản không chuẩn hóa sụt 0.079 đến 0.394). **Trái dự đoán khi làm sáng** (V×1.4: bản chuẩn hóa sụt 0.163 đến 0.215, bản không chuẩn hóa chỉ -0.032 đến +0.057). Nguyên nhân: V×1.4 làm 68.7% điểm ảnh bão hòa ở 255 và 14.1% số cell mất hẳn gradient. Đây không còn là phép đổi độ sáng tuyến tính mà chuẩn hóa khử được. Chuẩn hóa L2 còn khuếch đại các block nền có gradient yếu lên độ dài đơn vị, nên khi nền bão hòa thì vector đã chuẩn hóa đổi nhiều hơn.

**C3: Tham số HOG.** *Dự đoán:* kích thước ảnh, cell và số bin quyết định mức chi tiết.

| Kích thước ảnh (rộng×cao) | Cell | Số bin | Số chiều | Rút đặc trưng (ms/ảnh) | KNN (k=5) | LogReg |
|---|---|---|---|---|---|---|
| 64×128 | 8×8 | 6 | 2520 | 1.27 | 0.9536 ± 0.0075 | 0.9820 ± 0.0065 |
| 64×128 | 8×8 | 9 | 3780 | 1.60 | 0.9462 ± 0.0074 | 0.9853 ± 0.0042 |
| 64×128 | 8×8 | 12 | 5040 | 2.14 | 0.9391 ± 0.0107 | 0.9852 ± 0.0063 |
| 64×128 | 16×16 | 6 | 504 | 1.29 | 0.9202 ± 0.0099 | 0.9588 ± 0.0062 |
| 64×128 | 16×16 | 9 | 756 | 1.71 | 0.9106 ± 0.0101 | 0.9594 ± 0.0047 |
| 64×128 | 16×16 | 12 | 1008 | 2.18 | 0.9097 ± 0.0075 | 0.9598 ± 0.0060 |
| 128×128 | 8×8 | 6 | 5400 | 2.46 | 0.9516 ± 0.0129 | 0.9857 ± 0.0054 |
| 128×128 | 8×8 | 9 | 8100 | 3.08 | 0.9417 ± 0.0167 | 0.9861 ± 0.0040 |
| 128×128 | 8×8 | 12 | 10800 | 3.64 | 0.9410 ± 0.0134 | 0.9853 ± 0.0050 |
| 128×128 | 16×16 | 6 | 1176 | 2.21 | 0.9615 ± 0.0070 | 0.9834 ± 0.0069 |
| 128×128 | 16×16 | 9 | 1764 | 2.83 | 0.9514 ± 0.0136 | 0.9821 ± 0.0066 |
| 128×128 | 16×16 | 12 | 2352 | 3.24 | 0.9542 ± 0.0113 | 0.9842 ± 0.0059 |

Bảng: C3: Quét tham số HOG (ảnh xám, block 2×2 cell, chuẩn hóa L2, chia phiếu cho hai bin gần nhất); macro-F1 5-fold (nguồn: `results/C3/table.md`)

*Kết luận:* khớp một phần. Chỉ tỉ lệ kích thước cell so với kích thước ảnh tạo khác biệt đo được: cell 16×16 trên ảnh 64×128 còn 0.959 đến 0.960 với LogReg. Với LogReg, 9/12 cấu hình nằm trong khoảng 0.982 đến 0.986 và số bin (6, 9, 12) không tạo khác biệt vượt độ lệch chuẩn. C3 dùng bộ phân lớp cố định; lưới L4c (mục 5.6.6) chạy lại 12 cấu hình này với đủ lưới bộ phân lớp.

**C4: Đặc trưng toàn cục và cục bộ khi bị che.** *Dự đoán:* che một hình vuông 25% diện tích thì histogram (toàn cục) sụt nhiều hơn HOG (ghép từ đặc trưng cục bộ).

| Đặc trưng | Loại | Bộ phân lớp | Ảnh gốc | Che 25% | Độ sụt |
|---|---|---|---|---|---|
| Hist RGB (3×32) | toàn cục | KNN (k=5) | 0.9645 ± 0.0123 | 0.0853 ± 0.0004 | +0.879 ± 0.012 |
| Hist RGB (3×32) | toàn cục | LogReg | 0.9759 ± 0.0137 | 0.0853 ± 0.0004 | +0.891 ± 0.014 |
| Hist HSV (8,8,8) | toàn cục | KNN (k=5) | 0.9645 ± 0.0139 | 0.0773 ± 0.0026 | +0.887 ± 0.013 |
| Hist HSV (8,8,8) | toàn cục | LogReg | 0.9913 ± 0.0051 | 0.2220 ± 0.1132 | +0.769 ± 0.117 |
| Hist H-S (8,8) | toàn cục | KNN (k=5) | 0.9756 ± 0.0064 | 0.8430 ± 0.0300 | +0.133 ± 0.029 |
| Hist H-S (8,8) | toàn cục | LogReg | 0.9854 ± 0.0078 | 0.7623 ± 0.0271 | +0.223 ± 0.021 |
| Moment màu | toàn cục | KNN (k=5) | 0.9716 ± 0.0084 | 0.3124 ± 0.0418 | +0.659 ± 0.043 |
| Moment màu | toàn cục | LogReg | 0.9079 ± 0.0093 | 0.2266 ± 0.0057 | +0.681 ± 0.010 |
| HOG 64×128 | cục bộ ghép lại | KNN (k=5) | 0.9462 ± 0.0074 | 0.7837 ± 0.0295 | +0.162 ± 0.028 |
| HOG 64×128 | cục bộ ghép lại | LogReg | 0.9853 ± 0.0042 | 0.7936 ± 0.0274 | +0.192 ± 0.026 |
| Cạnh Sobel | cục bộ ghép lại | KNN (k=5) | 0.8899 ± 0.0194 | 0.3217 ± 0.0055 | +0.568 ± 0.023 |
| Cạnh Sobel | cục bộ ghép lại | LogReg | 0.8917 ± 0.0078 | 0.2748 ± 0.0184 | +0.617 ± 0.022 |

Bảng: C4: Che một hình vuông 25% diện tích (tô đen, vị trí ngẫu nhiên) trên ảnh chấm; macro-F1 5-fold (nguồn: `results/C4/table.md`)

| Đặc trưng | KNN (k=5), chuẩn hóa | Ảnh gốc | Che 25% | Độ sụt |
|---|---|---|---|---|
| Hist RGB (3×32) | z-score | 0.9645 ± 0.0123 | 0.0853 ± 0.0004 | +0.879 ± 0.012 |
| Hist RGB (3×32) | không chuẩn hóa | 0.9522 ± 0.0135 | 0.8587 ± 0.0244 | +0.093 ± 0.027 |
| Hist RGB (3×32) | Hellinger | 0.9737 ± 0.0108 | 0.8697 ± 0.0284 | +0.104 ± 0.026 |
| Hist HSV (8,8,8) | z-score | 0.9645 ± 0.0139 | 0.0773 ± 0.0026 | +0.887 ± 0.013 |
| Hist HSV (8,8,8) | không chuẩn hóa | 0.9526 ± 0.0057 | 0.9202 ± 0.0208 | +0.032 ± 0.019 |
| Hist HSV (8,8,8) | Hellinger | 0.9756 ± 0.0146 | 0.9638 ± 0.0135 | +0.012 ± 0.002 |
| Hist H-S (8,8) | z-score | 0.9756 ± 0.0064 | 0.8430 ± 0.0300 | +0.133 ± 0.029 |
| Hist H-S (8,8) | không chuẩn hóa | 0.9470 ± 0.0115 | 0.5556 ± 0.1031 | +0.391 ± 0.107 |
| Hist H-S (8,8) | Hellinger | 0.9787 ± 0.0054 | 0.6048 ± 0.1361 | +0.374 ± 0.138 |

Bảng: C4 (phụ): Histogram dưới phép che 25% theo cách chuẩn hóa của KNN (nguồn: `results/C4/table_hist_scaling.md`)

![C4: Che 25%](../results/figures/C4_occlusion.png)

*Kết luận:* với cấu hình mặc định (z-score) thì khớp: Hist RGB/HSV rơi về 0.08 đến 0.22, HOG còn 0.78 đến 0.79. Nhưng phép đo phụ cho thấy **nguyên nhân chính là bước chuẩn hóa z-score**, không phải tính "toàn cục". Hình vuông đen dồn 25% khối lượng histogram vào một bin hầu như luôn bằng 0 trên ảnh huấn luyện; z-score chia cho độ lệch chuẩn rất nhỏ của bin đó nên một chiều chi phối khoảng cách. Dùng khoảng cách Hellinger [37] thì Hist HSV chỉ sụt 0.012.

#### 5.6.2 Logistic Regression: P5, P6

**P5: Thời gian huấn luyện và dự đoán.** *Dự đoán:* KNN không tốn thời gian huấn luyện nhưng dự đoán chậm; mô hình tuyến tính thì ngược lại.

| Đặc trưng | Bộ phân lớp | Huấn luyện 1680 ảnh (ms) | Dự đoán 420 ảnh (ms) | Dự đoán (ms/ảnh) | Macro-F1 |
|---|---|---|---|---|---|
| Moment màu (9 chiều) | KNN (k=5) | 2.2 | 21.2 | 0.0505 | 0.9716 ± 0.0084 |
| Moment màu (9 chiều) | Logistic Regression | 29.9 | 0.6 | 0.0013 | 0.9079 ± 0.0093 |
| Hist HSV (512 chiều) | KNN (k=5) | 12.5 | 30.1 | 0.0716 | 0.9645 ± 0.0139 |
| Hist HSV (512 chiều) | Logistic Regression | 198.0 | 1.7 | 0.0041 | 0.9913 ± 0.0051 |
| HOG 64×128 (3780 chiều) | KNN (k=5) | 82.4 | 116.1 | 0.2764 | 0.9462 ± 0.0074 |
| HOG 64×128 (3780 chiều) | Logistic Regression | 523.9 | 6.3 | 0.0151 | 0.9853 ± 0.0042 |

Bảng: P5: Thời gian huấn luyện và dự đoán (trung bình mỗi fold, đặc trưng đã rút sẵn) (nguồn: `results/P5/table.md`)

*Kết luận:* khớp. Trên HOG, KNN "huấn luyện" 82.4 ms (chỉ lưu dữ liệu) nhưng dự đoán 0.2764 ms/ảnh; LogReg huấn luyện 523.9 ms nhưng dự đoán chỉ 0.0151 ms/ảnh, nhanh hơn khoảng 18 lần.

**P6: Biên quyết định tuyến tính.** *Dự đoán:* LogReg kém KNN khi đặc trưng ít chiều, tốt hơn khi nhiều chiều.

| Đặc trưng | KNN (k=5) | Logistic Regression | LogReg − KNN |
|---|---|---|---|
| Moment màu (9 chiều) | 0.9716 ± 0.0084 | 0.9079 ± 0.0093 | -0.064 |
| Hist HSV (512 chiều) | 0.9645 ± 0.0139 | 0.9913 ± 0.0051 | +0.027 |
| HOG 64×128 (3780 chiều) | 0.9462 ± 0.0074 | 0.9853 ± 0.0042 | +0.039 |

Bảng: P6: Bộ phân lớp tuyến tính so với KNN theo số chiều của đặc trưng; macro-F1 5-fold (nguồn: `results/P6/table.md`)

![P6: KNN so với Logistic Regression](../results/figures/P6_linear_vs_knn.png)

*Kết luận:* khớp. Với 9 chiều, LogReg kém KNN 0.064; với 512 và 3780 chiều thì hơn 0.027 và 0.039. Trong không gian nhiều chiều, các lớp dễ tách tuyến tính hơn. P6 dùng KNN với k = 5 và Euclidean. Khi KNN được chọn cấu hình tốt nhất của nó ở bước chốt (mục 5.6.6; k = 1, Manhattan hoặc Hellinger), LogReg chỉ còn hơn 0.004 trên Hist HSV và 0.003 trên HOG, nhỏ hơn độ lệch chuẩn (`results/select_traditional/table.md`). Vế "ít chiều thì KNN hơn" giữ nguyên (moment màu: 0.979 so với 0.910).

#### 5.6.3 Ghép đặc trưng: C5 và lưới L1 họ HOG, ghép

**C5: Màu và hình dạng bổ sung cho nhau.** *Dự đoán:* ghép màu + HOG (chuẩn hóa từng phần) tốt hơn từng đặc trưng riêng lẻ.

| Đặc trưng | Cách ghép | Số chiều | KNN (k=5) | LogReg |
|---|---|---|---|---|
| Hist HSV (8,8,8) | - | 512 | 0.9645 ± 0.0139 | 0.9913 ± 0.0051 |
| Hist H-S (8,8) | - | 64 | 0.9756 ± 0.0064 | 0.9854 ± 0.0078 |
| HOG 64×128 | - | 3780 | 0.9462 ± 0.0074 | 0.9853 ± 0.0042 |
| Hist HSV + HOG | ghép thẳng, z-score chung | 4292 | 0.9428 ± 0.0078 | 0.9932 ± 0.0033 |
| Hist HSV + HOG | chuẩn hóa từng phần rồi ghép | 4292 | 0.9559 ± 0.0117 | 0.9933 ± 0.0041 |
| Hist H-S + HOG | ghép thẳng, z-score chung | 3844 | 0.9476 ± 0.0093 | 0.9890 ± 0.0029 |
| Hist H-S + HOG | chuẩn hóa từng phần rồi ghép | 3844 | 0.9772 ± 0.0050 | 0.9921 ± 0.0031 |
| Hist HSV + moment + HOG | ghép thẳng, z-score chung | 4301 | 0.9452 ± 0.0079 | 0.9925 ± 0.0031 |
| Hist HSV + moment + HOG | chuẩn hóa từng phần rồi ghép | 4301 | 0.9854 ± 0.0090 | 0.9914 ± 0.0040 |

Bảng: C5: Ghép đặc trưng màu và HOG; macro-F1 5-fold (nguồn: `results/C5/table.md`)

![C5: Ghép đặc trưng](../results/figures/C5_fusion.png)

*Kết luận:* khớp với KNN: chuẩn hóa từng phần nâng Hist H-S + HOG từ 0.9476 (ghép thẳng) lên 0.9772, và Hist HSV + moment + HOG từ 0.9452 lên 0.9854. Với LogReg, chênh giữa hai cách ghép nhỏ hơn độ lệch chuẩn (Hist H-S + HOG: 0.9890 và 0.9921). C5 dùng một giá trị C mặc định cho cả hai cách ghép; lưới L1 (ngay dưới) cho thấy chuẩn hóa từng phần cần C lớn hơn, và khi mỗi cách được chọn C tốt nhất của nó thì chuẩn hóa từng phần tốt hơn.

**Lưới L1 họ HOG và ghép.** Thiết kế lưới L1 nêu ở mục 5.5.5 (1925 cấu hình, 5-fold CV trên train+val). Phần này đọc các dòng của HOG và 30 cặp ghép màu × hình dạng (mã `L1-hinh`, `src/experiments/quocduy/grid.py`; lưới chung ở `src/experiments/chung/grid.py`).

**Vị trí của cấu hình đã chốt.**

| Hạng (CV) | Đặc trưng | Bộ phân lớp | Cấu hình | Số chiều | Macro-F1 (5-fold CV) | Accuracy (CV) | Ghi chú |
|---|---|---|---|---|---|---|---|
| 1 | Hist H-S + HOG | LogReg | C=100, chuẩn hóa từng phần | 3844 | 0.9964 ± 0.0031 | 0.9967 | cấu hình đã chốt (select_traditional) |
| 2 | Hist HSV + HOG | LogReg | C=10, chuẩn hóa từng phần | 4292 | 0.9962 ± 0.0030 | 0.9967 |  |
| 3 | Hist HSV + HOG | LogReg | C=100, chuẩn hóa từng phần | 4292 | 0.9961 ± 0.0029 | 0.9967 |  |
| 4 | Hist H-S + HOG | LogReg | C=10, chuẩn hóa từng phần | 3844 | 0.9950 ± 0.0035 | 0.9957 |  |
| 5 | CCV + HOG | LogReg | C=100, chuẩn hóa từng phần | 3908 | 0.9944 ± 0.0032 | 0.9952 |  |
| 6 | Hist HSV + HOG | LogReg | C=0.1, z-score chung | 4292 | 0.9940 ± 0.0031 | 0.9948 |  |
| 7 | Hist RGB + HOG | LogReg | C=100, chuẩn hóa từng phần | 3876 | 0.9935 ± 0.0048 | 0.9943 |  |
| 8 | Hist RGB + HOG | LogReg | C=10, chuẩn hóa từng phần | 3876 | 0.9935 ± 0.0034 | 0.9943 |  |
| 9 | Hist HSV + HOG | LogReg | C=1, chuẩn hóa từng phần | 4292 | 0.9933 ± 0.0041 | 0.9943 |  |
| 10 | Hist HSV + HOG | LogReg | C=1, z-score chung | 4292 | 0.9932 ± 0.0033 | 0.9938 |  |
| 11 | Hist HSV + HOG | LogReg | C=10, z-score chung | 4292 | 0.9927 ± 0.0029 | 0.9933 |  |
| 12 | Hist HSV + HOG | LogReg | C=100, z-score chung | 4292 | 0.9927 ± 0.0029 | 0.9933 |  |
| 13 | CCV + HOG | LogReg | C=10, chuẩn hóa từng phần | 3908 | 0.9926 ± 0.0051 | 0.9938 |  |
| 14 | Hist RGB + HOG | KNN | k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần | 3876 | 0.9922 ± 0.0052 | 0.9933 |  |
| 15 | Hist RGB + HOG | KNN | k=1, Manhattan, ưu tiên điểm gần, chuẩn hóa từng phần | 3876 | 0.9922 ± 0.0052 | 0.9933 |  |

Bảng: L1: 15 cấu hình có macro-F1 5-fold CV cao nhất trong 1925 cấu hình (9 cấu hình nằm trong một độ lệch chuẩn của cấu hình đứng đầu) (nguồn: `results/L1/table_top.md`)

Cấu hình `trad_fusion` (Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần) đứng **hạng 1 trên 1925 cấu hình**, macro-F1 0.9964 ± 0.0031. Lưới không tìm ra cấu hình nào tốt hơn. Cấu hình này cũng không duy nhất: 9 cấu hình, kể cả chính nó, nằm trong một độ lệch chuẩn của cấu hình đứng đầu (`results/L1/summary.json`). Cả 15 cấu hình đầu bảng là một histogram màu hoặc CCV ghép với HOG; 13/15 dùng Logistic Regression. Theo quy tắc ở mục 4.6, các cấu hình này chưa phân biệt được với nhau. Nhóm giữ Hist H-S + HOG vì điểm CV cao nhất, Hist H-S bền với độ sáng hơn Hist HSV (M2) và ít chiều hơn (3844 so với 4292).

**Ghép màu với hình dạng: ghép cái gì với cái gì.**

| Màu \ Hình dạng | (không dùng hình dạng) | Cạnh Roberts | Cạnh Prewitt | Cạnh Sobel | Cạnh Laplacian | HOG |
|---|---|---|---|---|---|---|
| (không dùng màu) |  | 0.9550 | 0.9527 | 0.9524 | 0.9406 | 0.9861 |
| Hist RGB | 0.9854 | 0.9830 | 0.9809 | 0.9823 | 0.9791 | 0.9935 |
| Hist HSV | 0.9913 | 0.9899 | 0.9888 | 0.9883 | 0.9891 | 0.9962 |
| Hist H-S | 0.9861 | 0.9878 | 0.9876 | 0.9878 | 0.9869 | 0.9964 |
| Moment màu | 0.9785 | 0.9774 | 0.9761 | 0.9761 | 0.9763 | 0.9879 |
| Màu chủ đạo | 0.9601 | 0.9744 | 0.9712 | 0.9711 | 0.9647 | 0.9884 |
| CCV | 0.9752 | 0.9773 | 0.9737 | 0.9752 | 0.9772 | 0.9944 |

Bảng: L1: ghép đặc trưng màu × hình dạng, macro-F1 5-fold CV tốt nhất trên mọi bộ phân lớp (nguồn: `results/L1/table_fusion.md`)

![L1: macro-F1 5-fold CV tốt nhất của từng cặp ghép màu × hình dạng. Hàng đầu và cột đầu là điểm của từng đặc trưng khi dùng riêng](../results/figures/L1_fusion_matrix.png)

- **Ghép với HOG giúp ở cả 6/6 đặc trưng màu.** Ví dụ Hist H-S: riêng màu 0.9861, riêng HOG 0.9861, ghép 0.9964. CCV: riêng 0.9752, ghép 0.9944.
- **Ghép với vector cạnh hầu như không giúp** các histogram màu: Hist HSV riêng 0.9913, ghép với bốn toán tử cạnh 0.9883 đến 0.9899. Riêng màu chủ đạo, đặc trưng màu yếu nhất (0.9601), tăng lên 0.9647 đến 0.9744.
- **Vì sao:** ghép chỉ có lợi khi phần thêm vào vừa mang thông tin mà phần kia không có, vừa đủ mạnh. Histogram màu không biết vị trí (M1), HOG không biết màu (M6), nên hai phần bù cho nhau. Vector cạnh cũng là thông tin hình dạng nhưng yếu hơn HOG nhiều (0.9406 đến 0.9550 so với 0.9861).

| Họ | Đặc trưng | Số chiều | Số cấu hình | KNN | LogReg |
|---|---|---|---|---|---|
| ghép | Hist H-S + HOG | 3844 | 50 | 0.9898 ± 0.0032 | 0.9964 ± 0.0031 |
| ghép | Hist HSV + HOG | 4292 | 50 | 0.9890 ± 0.0027 | 0.9962 ± 0.0030 |
| ghép | CCV + HOG | 3908 | 50 | 0.9844 ± 0.0030 | 0.9944 ± 0.0032 |
| ghép | Hist RGB + HOG | 3876 | 50 | 0.9922 ± 0.0052 | 0.9935 ± 0.0048 |
| màu | Hist HSV | 512 | 45 | 0.9875 ± 0.0062 | 0.9913 ± 0.0051 |
| ghép | Hist HSV + Cạnh Roberts | 1024 | 50 | 0.9753 ± 0.0075 | 0.9899 ± 0.0042 |
| ghép | Hist HSV + Cạnh Laplacian | 1024 | 50 | 0.9700 ± 0.0086 | 0.9891 ± 0.0065 |
| ghép | Hist HSV + Cạnh Prewitt | 1024 | 50 | 0.9719 ± 0.0071 | 0.9888 ± 0.0041 |
| ghép | Màu chủ đạo + HOG | 3792 | 50 | 0.9853 ± 0.0054 | 0.9884 ± 0.0050 |
| ghép | Hist HSV + Cạnh Sobel | 1024 | 50 | 0.9724 ± 0.0077 | 0.9883 ± 0.0046 |
| ghép | Moment màu + HOG | 3789 | 50 | 0.9879 ± 0.0060 | 0.9874 ± 0.0048 |
| ghép | Hist H-S + Cạnh Roberts | 576 | 50 | 0.9795 ± 0.0037 | 0.9878 ± 0.0033 |

Bảng: L1: 12 bộ đặc trưng có macro-F1 cao nhất (5-fold CV) (nguồn: `results/L1/table_top_features.md`)

**Bộ phân lớp: KNN hay Logistic Regression.** Không bộ phân lớp nào thắng ở mọi nơi: trên 41 bộ đặc trưng, KNN cho điểm cao nhất ở 20 bộ, LogReg ở 21 bộ (`results/L1/table_clf.md`, `results/L1/table_matrix.md`). KNN thắng ở các đặc trưng ít chiều và cả bốn vector cạnh. Ở các cặp ghép với HOG, nơi có điểm cao nhất, LogReg hơn KNN ở 5/6 cặp: trên Hist H-S + HOG, LogReg 0.9964 ± 0.0031, KNN 0.9898 ± 0.0032. Vì sao: vector ghép có 3844 chiều, nhiều hơn số ảnh huấn luyện của mỗi fold (1680), nên các lớp tách được bằng siêu phẳng; bộ phân lớp tuyến tính còn tự học trọng số cho từng chiều, trong khi KNN coi mọi chiều như nhau. Logistic Regression còn cho ra vector xác suất mà phát biểu bài toán yêu cầu (mục 3.2).

**Cách ghép: chuẩn hóa từng phần hay z-score chung.** Tính trên mọi cặp cấu hình cùng C, với LogReg chuẩn hóa từng phần lại **kém hơn** z-score chung (`results/L1/table_factors.md`: -0.0554, chỉ thắng 40.7% số cặp), dù cấu hình hạng 1 dùng chính cách này. Nhóm tách theo từng mức C:

| Bộ phân lớp | C | z-score chung | Chuẩn hóa từng phần | Chênh (từng phần - chung) | Số cặp đặc trưng (trên 30) mà chuẩn hóa từng phần tốt hơn |
|---|---|---|---|---|---|
| LogReg | 0.01 | 0.9631 | 0.7034 | -0.2597 | 0 |
| LogReg | 0.1 | 0.9706 | 0.9328 | -0.0378 | 0 |
| LogReg | 1 | 0.9703 | 0.9696 | -0.0008 | 12 |
| LogReg | 10 | 0.9672 | 0.9763 | +0.0091 | 23 |
| LogReg | 100 | 0.9648 | 0.9769 | +0.0121 | 26 |

Bảng: L1: hai cách ghép theo từng mức C, macro-F1 5-fold CV trung bình trên 30 cặp đặc trưng màu × hình dạng (nguồn: `results/L1/table_fusion_by_c.md`)

Chênh lệch âm đến hoàn toàn từ các mức C nhỏ. Ở C = 0.01, chuẩn hóa từng phần sập còn 0.7034 trong khi z-score chung vẫn đạt 0.9631. Từ C = 10 trở lên, chiều đảo lại (+0.0091 và +0.0121, thắng ở 23 và 26 trên 30 cặp).

**Vì sao.** Chuẩn hóa từng phần chia mỗi phần cho căn bậc hai số chiều d của nó. Với bộ phân lớp tuyến tính có điều chuẩn L2, chia đặc trưng cho √d tương đương với giữ nguyên đặc trưng và chia C của phần đó cho d. Với Hist H-S + HOG, C = 100 ứng với khoảng 100 / 3780 ≈ 0.026 cho phần HOG và 100 / 64 ≈ 1.6 cho phần màu. Vậy cùng một giá trị C, hai cách ghép ứng với hai mức điều chuẩn khác nhau, và điểm khác thật của chuẩn hóa từng phần là nó điều chuẩn phần màu nhẹ hơn phần HOG. Phép so công bằng là cho mỗi cách ghép dùng siêu tham số tốt nhất của chính nó:

| Bộ phân lớp | z-score chung | Chuẩn hóa từng phần | Chênh trung bình | Từng phần tốt hơn / bằng / kém hơn | Hơn quá một độ lệch chuẩn | Kém quá một độ lệch chuẩn | C hoặc k hay gặp nhất, z-score chung | C hoặc k hay gặp nhất, từng phần |
|---|---|---|---|---|---|---|---|---|
| KNN | 0.9672 | 0.9767 | +0.0095 | 26 / 4 / 0 | 17 | 0 | k=1 (27/30) | k=1 (26/30) |
| LogReg | 0.9713 | 0.9776 | +0.0063 | 26 / 0 / 4 | 9 | 0 | C=0.1 (17/30) | C=100 (23/30) |

Bảng: L1: hai cách ghép, mỗi cách lấy cấu hình tốt nhất của nó trên từng cặp đặc trưng (macro-F1 5-fold CV trung bình trên 30 cặp; các cột sau đếm số cặp) (nguồn: `results/L1/table_fusion_best.md`)

- Khi đó **chuẩn hóa từng phần tốt hơn ở cả hai bộ phân lớp**: 26/30 cặp với KNN (4 cặp bằng, không cặp nào kém), 26/30 với LogReg. Mức hơn trung bình +0.0095 (KNN) và +0.0063 (LogReg); hơn quá một độ lệch chuẩn ở 17 và 9 cặp, chiều ngược lại không xảy ra.
- C tốt nhất của LogReg dịch đúng như lập luận: từ 0.1 (z-score chung, 17/30 cặp) lên 100 (chuẩn hóa từng phần, 23/30 cặp).

| Đặc trưng màu | KNN: màu riêng | KNN: HOG riêng | KNN: ghép, z-score chung | KNN: ghép, chuẩn hóa từng phần | LogReg: màu riêng | LogReg: HOG riêng | LogReg: ghép, z-score chung | LogReg: ghép, chuẩn hóa từng phần |
|---|---|---|---|---|---|---|---|---|
| Hist RGB | 0.9854 | 0.9831 | 0.9850 | 0.9922 | 0.9759 | 0.9861 | 0.9895 | 0.9935 |
| Hist HSV | 0.9875 | 0.9831 | 0.9850 | 0.9890 | 0.9913 | 0.9861 | 0.9940 | 0.9962 |
| Hist H-S | 0.9861 | 0.9831 | 0.9841 | 0.9898 | 0.9854 | 0.9861 | 0.9892 | 0.9964 |
| Moment màu | 0.9785 | 0.9831 | 0.9829 | 0.9879 | 0.9103 | 0.9861 | 0.9868 | 0.9874 |
| Màu chủ đạo | 0.9601 | 0.9831 | 0.9829 | 0.9853 | 0.9089 | 0.9861 | 0.9861 | 0.9884 |
| CCV | 0.9674 | 0.9831 | 0.9834 | 0.9844 | 0.9752 | 0.9861 | 0.9879 | 0.9944 |

Bảng: L1: ghép từng đặc trưng màu với HOG so với dùng riêng từng phần, macro-F1 5-fold CV của cấu hình tốt nhất (nguồn: `results/L1/table_fusion_hog.md`)

- **Với KNN, z-score chung để HOG lấn át:** dù ghép với đặc trưng màu nào, cặp ghép theo z-score chung cho 0.9829 đến 0.9850, gần như trùng HOG riêng (0.9831). Chuẩn hóa từng phần đưa lên 0.9844 đến 0.9922.
- **Với LogReg,** z-score chung cũng dùng được một phần thông tin màu (Hist HSV + HOG: 0.9940), nhưng chuẩn hóa từng phần vẫn cao hơn ở cả 6 cặp (0.9874 đến 0.9964).

**Giới hạn của L1:** C tốt nhất của chuẩn hóa từng phần nằm ở biên trên của lưới (C = 100) ở 23/30 cặp, nên lưới chưa bao hết phía C lớn. L4a (mục 5.6.6) thử tiếp.

#### 5.6.4 Đánh giá khi dữ liệu mất cân bằng: I1

**I1: Accuracy che khuất lớp bị nhận kém.** *Dự đoán:* với dữ liệu mất cân bằng, accuracy cao có thể đi kèm recall thấp ở một lớp, nên cần macro-F1 và recall từng lớp.

| Mô hình | Chấm trên | Accuracy | Macro-F1 | Accuracy − Macro-F1 | Recall Bangla | Recall Champa | Recall Sabri | Recall Sagor | Recall thấp nhất |
|---|---|---|---|---|---|---|---|---|---|
| Luôn đoán lớp đông nhất (Champa Kola) | train+val | 0.402 | 0.143 | +0.259 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 (Bangla) |
| HOG 64×128 + KNN k=31 | out-of-fold 5-fold | 0.884 | 0.871 | +0.014 | 0.899 | 1.000 | 0.988 | 0.552 | 0.552 (Sagor) |
| Hist HSV + KNN k=31 | out-of-fold 5-fold | 0.883 | 0.868 | +0.015 | 0.870 | 0.998 | 0.986 | 0.576 | 0.576 (Sagor) |
| Moment màu + LogReg | out-of-fold 5-fold | 0.925 | 0.908 | +0.017 | 0.870 | 0.992 | 0.986 | 0.785 | 0.785 (Sagor) |
| Cạnh Sobel + LogReg | out-of-fold 5-fold | 0.898 | 0.891 | +0.007 | 0.820 | 0.916 | 0.975 | 0.854 | 0.820 (Bangla) |
| Cạnh Roberts + KNN k=1, Manhattan, ưu tiên điểm gần | out-of-fold 5-fold | 0.959 | 0.955 | +0.004 | 0.950 | 0.995 | 0.988 | 0.870 | 0.870 (Sagor) |
| HOG 64×128 + LogReg C=0.1 | out-of-fold 5-fold | 0.989 | 0.986 | +0.002 | 0.968 | 0.998 | 0.993 | 0.984 | 0.968 (Bangla) |
| CCV (8 mức, ngưỡng 0.5%) + LogReg C=10 | out-of-fold 5-fold | 0.997 | 0.997 | -0.000 | 0.997 | 0.998 | 0.998 | 0.993 | 0.993 (Sagor) |
| Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | out-of-fold 5-fold | 0.997 | 0.996 | +0.000 | 0.995 | 0.996 | 1.000 | 0.996 | 0.995 (Bangla) |
| CNN a_lenet_frac25 | val | 0.930 | 0.923 | +0.007 | 0.909 | 0.960 | 0.961 | 0.861 | 0.861 (Sagor) |
| CNN a_lenet_s128_sgd1e-3_b16 | val | 0.973 | 0.969 | +0.004 | 0.955 | 0.987 | 0.974 | 0.962 | 0.955 (Bangla) |
| CNN a_vgg16_lr1e-3_adam1e-3_b16 | val | 0.995 | 0.993 | +0.001 | 0.985 | 1.000 | 1.000 | 0.987 | 0.985 (Bangla) |

Bảng: I1: Accuracy so với macro-F1 và recall từng lớp (nguồn: `results/I1/table.md`)

![I1: Accuracy so với macro-F1](../results/figures/I1_accuracy_vs_macro_f1.png)

*Kết luận:* khớp. Bộ phân lớp "luôn đoán Champa Kola" đạt accuracy 0.402 nhưng macro-F1 chỉ 0.143. KNN k = 31 trên HOG đạt accuracy 0.884 nhưng recall Sagor Kola chỉ 0.552. Ở các mô hình có macro-F1 từ 0.98 trở lên, accuracy và macro-F1 chênh ≤ 0.002. Ở các mô hình yếu, lớp bị nhận kém nhất thường là Sagor Kola (524 ảnh), không phải Bangla Kola (444 ảnh, lớp ít ảnh nhất): lớp bị nhận kém không phải do ít ảnh. Dòng `a_lenet_frac25` dùng run cơ sở của N2 (ảnh 64 × 64, Adam), không phải biến thể chốt.

#### 5.6.5 L3: vì sao chọn cấu hình theo cross-validation mà không theo tập test

**Câu hỏi.** Có 1925 cấu hình và một tập test. Sao không lấy luôn cấu hình có điểm test cao nhất?
**Dự đoán.** Chọn theo test cho con số lạc quan, vì con số đó vừa được dùng để chọn vừa được dùng để báo cáo.
**Thí nghiệm.** Mỗi cấu hình của L1 học lại trên train+val rồi chấm trên test. Trong từng họ đặc trưng, so cấu hình "chọn theo CV" với cấu hình "chọn theo test"; chênh điểm test giữa hai cách là mức lạc quan. Thí nghiệm này dùng tập test 1925 lần, nên nó **chỉ để kiểm chứng quy trình**: mọi cấu hình đã chốt vẫn được chọn theo CV hoặc val.

| Nhóm | Số cấu hình | CV của cấu hình chọn theo CV | Test của cấu hình chọn theo CV | Test cao nhất trong nhóm (chọn theo test) | Mức lạc quan | Số cấu hình có test cao hơn | Tương quan hạng CV và test (Spearman) |
|---|---|---|---|---|---|---|---|
| màu | 240 | 0.9913 | 0.9941 | 0.9976 | +0.0035 | 6 | 0.7580 |
| cạnh | 140 | 0.9550 | 0.9641 | 0.9731 | +0.0090 | 7 | 0.9511 |
| HOG | 45 | 0.9861 | 0.9899 | 0.9933 | +0.0035 | 1 | 0.8639 |
| ghép | 1500 | 0.9964 | 1.0000 | 1.0000 | +0.0000 | 0 | 0.9260 |
| tất cả | 1925 | 0.9964 | 1.0000 | 1.0000 | +0.0000 | 0 | 0.9205 |

Bảng: L3: mức lạc quan nếu chọn cấu hình theo tập test (macro-F1); bản rút gọn của table.md (nguồn: `results/L3/table_short.md`)

![L3: điểm 5-fold CV (trục ngang) và điểm trên test (trục dọc) của mọi cấu hình. Đường đứt nét là đường hai điểm bằng nhau](../results/figures/L3_cv_vs_test.png)

Tên cấu hình được chọn ở từng dòng có trong `results/L3/table.md`.

**Kết luận.** Dự đoán khớp ở ba họ đặc trưng đơn, và không thể hiện ở nhóm ghép vì hiệu ứng trần.

- **Ở từng họ đặc trưng đơn, chọn theo test lạc quan thật:** +0.0035 (màu), +0.0090 (cạnh), +0.0035 (HOG). Ví dụ ở họ cạnh: chọn theo test sẽ lấy Laplacian (test 0.9731) thay cho Roberts (test 0.9641), trong khi theo CV thì Laplacian là toán tử kém nhất (0.9406 so với 0.9550).
- **Ở nhóm "ghép" và "tất cả", mức lạc quan bằng +0.0000**, vì cấu hình chọn theo CV đã đúng 371/371 ảnh test. 39 cấu hình đúng toàn bộ tập test (`results/L3/metrics.json`), nên tập test không còn phân biệt được chúng.
- **Chọn theo CV gần như không mất gì:** thứ hạng theo CV và theo test tương quan cao (hệ số tương quan hạng Spearman [40], tính bằng SciPy [42]: 0.7580 đến 0.9511), và trong mỗi họ chỉ 0 đến 7 cấu hình có điểm test cao hơn cấu hình chọn theo CV.
- **CV hơi bi quan:** trung bình trên mọi cấu hình, điểm test cao hơn điểm CV 0.0134. Vì sao: mô hình chấm trên test học trên cả 2100 ảnh train+val, còn mỗi mô hình trong CV chỉ học trên 1680 ảnh.

#### 5.6.6 Chọn mô hình: quy tắc 1 ĐLC, chốt cấu hình truyền thống, L4a, L4b, L4c

**Bước chốt** (`src/experiments/quocduy/select.py`): cấu hình tốt nhất của mỗi bộ phân lớp trên từng đặc trưng chính, rồi mỗi họ lấy dòng có CV cao nhất. Bước chốt quét một lưới con của L1 (`grid` trong `select.py`), nên có dòng lệch bảng L1 ở chữ số thứ tư: Moment màu + LogReg ở đây là C=10 (0.9100), ở L1 là C=100 (0.9103).

| Họ | Đặc trưng | Cấu hình tốt nhất của bộ phân lớp | Số chiều | Macro-F1 | Accuracy | Huấn luyện (s) | Dự đoán (ms/ảnh) |
|---|---|---|---|---|---|---|---|
| màu | Hist HSV (8,8,8) | KNN k=1, Hellinger, ưu tiên điểm gần | 512 | 0.9875 ± 0.0062 | 0.9890 ± 0.0058 | 0.00 | 0.070 |
| màu | Hist HSV (8,8,8) | LogReg C=0.1 | 512 | 0.9913 ± 0.0051 | 0.9924 ± 0.0046 | 0.10 | 0.004 |
| màu | Hist H-S (8,8) | KNN k=1, Manhattan, ưu tiên điểm gần | 64 | 0.9861 ± 0.0038 | 0.9862 ± 0.0038 | 0.00 | 0.044 |
| màu | Hist H-S (8,8) | LogReg C=1 | 64 | 0.9854 ± 0.0078 | 0.9857 ± 0.0072 | 0.06 | 0.002 |
| màu | Moment màu | KNN k=1, Manhattan, ưu tiên điểm gần | 9 | 0.9785 ± 0.0036 | 0.9814 ± 0.0028 | 0.00 | 0.040 |
| màu | Moment màu | LogReg C=10 | 9 | 0.9100 ± 0.0107 | 0.9257 ± 0.0084 | 0.08 | 0.001 |
| cạnh | Cạnh Roberts | KNN k=1, Manhattan, ưu tiên điểm gần | 512 | 0.9550 ± 0.0147 | 0.9590 ± 0.0129 | 0.01 | 0.160 |
| cạnh | Cạnh Roberts | LogReg C=1 | 512 | 0.9315 ± 0.0084 | 0.9400 ± 0.0073 | 0.49 | 0.005 |
| cạnh | Cạnh Sobel | KNN k=1, Manhattan, ưu tiên điểm gần | 512 | 0.9524 ± 0.0138 | 0.9562 ± 0.0121 | 0.01 | 0.153 |
| cạnh | Cạnh Sobel | LogReg C=0.1 | 512 | 0.8925 ± 0.0137 | 0.8995 ± 0.0111 | 0.50 | 0.004 |
| HOG | HOG 64×128 | KNN k=1, Manhattan, ưu tiên điểm gần | 3780 | 0.9831 ± 0.0040 | 0.9838 ± 0.0028 | 0.07 | 1.025 |
| HOG | HOG 64×128 | LogReg C=0.1 | 3780 | 0.9861 ± 0.0069 | 0.9886 ± 0.0055 | 0.81 | 0.016 |
| ghép | Hist HSV + HOG | KNN k=1, Manhattan, ưu tiên điểm gần, chuẩn hóa từng phần | 4292 | 0.9890 ± 0.0027 | 0.9890 ± 0.0024 | 0.09 | 1.079 |
| ghép | Hist HSV + HOG | LogReg C=10, chuẩn hóa từng phần | 4292 | 0.9962 ± 0.0030 | 0.9967 ± 0.0024 | 1.67 | 0.023 |
| ghép | Hist H-S + HOG | KNN k=1, Manhattan, ưu tiên điểm gần, chuẩn hóa từng phần | 3844 | 0.9898 ± 0.0032 | 0.9900 ± 0.0028 | 0.08 | 0.973 |
| ghép | Hist H-S + HOG | LogReg C=100, chuẩn hóa từng phần | 3844 | 0.9964 ± 0.0031 | 0.9967 ± 0.0029 | 0.43 | 0.021 |

Bảng: Chốt cấu hình truyền thống: cấu hình tốt nhất của mỗi bộ phân lớp trên từng đặc trưng (5-fold CV) (nguồn: `results/select_traditional/table.md`)

| Vai trò | Cấu hình | Macro-F1 (5-fold) | Accuracy |
|---|---|---|---|
| trad_color | CCV (8 mức, ngưỡng 0.5%) + LogReg C=10 | 0.9967 ± 0.0020 | 0.9967 |
| trad_edge | Cạnh Roberts + KNN k=1, Manhattan, ưu tiên điểm gần | 0.9550 ± 0.0147 | 0.9590 |
| trad_hog | HOG 64×128 + LogReg C=0.1 | 0.9861 ± 0.0069 | 0.9886 |
| trad_fusion | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 0.9964 ± 0.0031 | 0.9967 |

Bảng: Cấu hình truyền thống đã chốt (nguồn: `results/select_traditional/table_selected.md`)

Bốn cấu hình chốt ở bước này trùng với cấu hình có điểm CV cao nhất của họ tương ứng trong lưới L1. Riêng `trad_color` về sau đổi từ Hist HSV + LogReg C=0.1 sang CCV + LogReg C=10 theo L10 (mục 5.5.6). Cấu hình họ cạnh ghi "ưu tiên điểm gần" còn bảng L1 ghi "bình chọn số đông": với k = 1 hai cách là cùng một mô hình.

Ba lưới bổ sung dưới đây đều dùng quy tắc ghi trước khi chạy (mục 4.6): chỉ thay khi hơn quá 1 ĐLC CV. ĐLC CV là thước đo nhiễu của chính cách chấm đã được L3 (mục 5.6.5) kiểm chứng; chênh nhỏ hơn nó thì coi là chưa đủ cơ sở phân biệt. L4a chạy trước L10, nên dòng `trad_color` trong bảng quy tắc của L4a còn là Hist HSV.

**L4a: C mở rộng.** Thêm C ∈ {1000, 10000} (`LOGREG_C_EXT`) cho mọi bộ đặc trưng của L1.

| Họ | Bộ phân lớp | Cách ghép | Số bộ đặc trưng | Số bộ có C tốt nhất ở biên trên của L1 | Số bộ có C tốt nhất ở mức mới | Chênh trung bình | Chênh lớn nhất |
|---|---|---|---|---|---|---|---|
| màu | LogReg | - | 6 | 2 | 2 | +0.0003 | +0.0011 |
| cạnh | LogReg | - | 4 | 0 | 0 | +0.0000 | +0.0000 |
| HOG | LogReg | - | 1 | 0 | 0 | +0.0000 | +0.0000 |
| ghép | LogReg | z-score chung | 30 | 0 | 1 | +0.0000 | +0.0002 |
| ghép | LogReg | chuẩn hóa từng phần | 30 | 23 | 6 | +0.0003 | +0.0026 |

Bảng: L4a: thêm C ∈ {1000, 10000} cho LogReg: C tốt nhất có vượt biên lưới L1 không (nguồn: `results/L4a/table.md`)

| Mô hình | Cấu hình đã chốt | CV đã chốt | Cấu hình mới tốt nhất | CV mới | Chênh (mới - đã chốt) | Quyết định |
|---|---|---|---|---|---|---|
| trad_color | Hist HSV (8,8,8) + LogReg C=0.1 | 0.9913 ± 0.0051 | Hist HSV + LogReg C=1000 | 0.9886 ± 0.0050 | -0.0027 | giữ (chưa đủ cơ sở phân biệt) |
| trad_edge | Cạnh Roberts + KNN k=1, Manhattan, ưu tiên điểm gần | 0.9550 ± 0.0147 | Cạnh Roberts + LogReg C=1000 | 0.9216 ± 0.0059 | -0.0335 | giữ (kém hơn quá 1 ĐLC) |
| trad_hog | HOG 64×128 + LogReg C=0.1 | 0.9861 ± 0.0069 | HOG + LogReg C=1000 | 0.9857 ± 0.0041 | -0.0004 | giữ (chưa đủ cơ sở phân biệt) |
| trad_fusion | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 0.9964 ± 0.0031 | Hist H-S + HOG + LogReg C=10000, chuẩn hóa từng phần | 0.9951 ± 0.0028 | -0.0013 | giữ (chưa đủ cơ sở phân biệt) |

Bảng: L4a: quy tắc ghi trước khi chạy: chỉ thay cấu hình đã chốt khi cấu hình mới hơn nó quá một độ lệch chuẩn CV (nguồn: `results/L4a/table_rule.md`)

*Quyết định L4a: giữ cả bốn.* Cấu hình mới tốt nhất của `trad_fusion` là C=10000 (0.9951 ± 0.0028), thấp hơn cấu hình đã chốt 0.0013. Trên 30 cặp ghép chuẩn hóa từng phần, C mở rộng chỉ đổi điểm trung bình +0.0003, lớn nhất +0.0026 (`results/L4a/table_sets.md`). C lớn hơn 100 không đổi kết luận của L1.

**L4b: ghép ba phần (màu + cạnh + HOG).**

| Bộ đặc trưng | Loại | Số chiều | Tốt nhất | Bỏ phần cạnh (L1) | Chênh (thêm cạnh) |
|---|---|---|---|---|---|
| Hist RGB + Cạnh Roberts + HOG | ghép 3 phần | 4388 | 0.9911 ± 0.0054 (KNN k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9935 ± 0.0048 (Hist RGB + HOG) | -0.0025 |
| Hist RGB + Cạnh Prewitt + HOG | ghép 3 phần | 4388 | 0.9912 ± 0.0053 (KNN k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9935 ± 0.0048 (Hist RGB + HOG) | -0.0023 |
| Hist RGB + Cạnh Sobel + HOG | ghép 3 phần | 4388 | 0.9912 ± 0.0053 (KNN k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9935 ± 0.0048 (Hist RGB + HOG) | -0.0023 |
| Hist RGB + Cạnh Laplacian + HOG | ghép 3 phần | 4388 | 0.9910 ± 0.0065 (LogReg C=1, chuẩn hóa từng phần) | 0.9935 ± 0.0048 (Hist RGB + HOG) | -0.0026 |
| Hist HSV + Cạnh Roberts + HOG | ghép 3 phần | 4804 | 0.9956 ± 0.0039 (LogReg C=100, chuẩn hóa từng phần) | 0.9962 ± 0.0030 (Hist HSV + HOG) | -0.0006 |
| Hist HSV + Cạnh Prewitt + HOG | ghép 3 phần | 4804 | 0.9956 ± 0.0039 (LogReg C=100, chuẩn hóa từng phần) | 0.9962 ± 0.0030 (Hist HSV + HOG) | -0.0006 |
| Hist HSV + Cạnh Sobel + HOG | ghép 3 phần | 4804 | 0.9956 ± 0.0039 (LogReg C=100, chuẩn hóa từng phần) | 0.9962 ± 0.0030 (Hist HSV + HOG) | -0.0006 |
| Hist HSV + Cạnh Laplacian + HOG | ghép 3 phần | 4804 | 0.9963 ± 0.0023 (LogReg C=100, chuẩn hóa từng phần) | 0.9962 ± 0.0030 (Hist HSV + HOG) | +0.0001 |
| Hist H-S + Cạnh Roberts + HOG | ghép 3 phần | 4356 | 0.9954 ± 0.0022 (LogReg C=10, chuẩn hóa từng phần) | 0.9964 ± 0.0031 (Hist H-S + HOG) | -0.0010 |
| Hist H-S + Cạnh Prewitt + HOG | ghép 3 phần | 4356 | 0.9954 ± 0.0025 (LogReg C=10, chuẩn hóa từng phần) | 0.9964 ± 0.0031 (Hist H-S + HOG) | -0.0010 |
| Hist H-S + Cạnh Sobel + HOG | ghép 3 phần | 4356 | 0.9954 ± 0.0025 (LogReg C=10, chuẩn hóa từng phần) | 0.9964 ± 0.0031 (Hist H-S + HOG) | -0.0010 |
| Hist H-S + Cạnh Laplacian + HOG | ghép 3 phần | 4356 | 0.9940 ± 0.0018 (LogReg C=10, chuẩn hóa từng phần) | 0.9964 ± 0.0031 (Hist H-S + HOG) | -0.0025 |
| Moment màu + Cạnh Roberts + HOG | ghép 3 phần | 4301 | 0.9909 ± 0.0048 (KNN k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9879 ± 0.0060 (Moment màu + HOG) | +0.0030 |
| Moment màu + Cạnh Prewitt + HOG | ghép 3 phần | 4301 | 0.9901 ± 0.0053 (KNN k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9879 ± 0.0060 (Moment màu + HOG) | +0.0022 |
| Moment màu + Cạnh Sobel + HOG | ghép 3 phần | 4301 | 0.9901 ± 0.0053 (KNN k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9879 ± 0.0060 (Moment màu + HOG) | +0.0022 |
| Moment màu + Cạnh Laplacian + HOG | ghép 3 phần | 4301 | 0.9889 ± 0.0040 (LogReg C=10, chuẩn hóa từng phần) | 0.9879 ± 0.0060 (Moment màu + HOG) | +0.0010 |
| Màu chủ đạo + Cạnh Roberts + HOG | ghép 3 phần | 4304 | 0.9879 ± 0.0063 (KNN k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9884 ± 0.0050 (Màu chủ đạo + HOG) | -0.0005 |
| Màu chủ đạo + Cạnh Prewitt + HOG | ghép 3 phần | 4304 | 0.9883 ± 0.0051 (KNN k=1, Manhattan, bình chọn số đông, z-score chung) | 0.9884 ± 0.0050 (Màu chủ đạo + HOG) | -0.0001 |
| Màu chủ đạo + Cạnh Sobel + HOG | ghép 3 phần | 4304 | 0.9880 ± 0.0053 (KNN k=3, Manhattan, ưu tiên điểm gần, chuẩn hóa từng phần) | 0.9884 ± 0.0050 (Màu chủ đạo + HOG) | -0.0004 |
| Màu chủ đạo + Cạnh Laplacian + HOG | ghép 3 phần | 4304 | 0.9866 ± 0.0086 (KNN k=3, Manhattan, ưu tiên điểm gần, chuẩn hóa từng phần) | 0.9884 ± 0.0050 (Màu chủ đạo + HOG) | -0.0018 |
| CCV + Cạnh Roberts + HOG | ghép 3 phần | 4420 | 0.9890 ± 0.0049 (LogReg C=10, chuẩn hóa từng phần) | 0.9944 ± 0.0032 (CCV + HOG) | -0.0054 |
| CCV + Cạnh Prewitt + HOG | ghép 3 phần | 4420 | 0.9889 ± 0.0059 (LogReg C=10, chuẩn hóa từng phần) | 0.9944 ± 0.0032 (CCV + HOG) | -0.0055 |
| CCV + Cạnh Sobel + HOG | ghép 3 phần | 4420 | 0.9884 ± 0.0041 (KNN k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9944 ± 0.0032 (CCV + HOG) | -0.0060 |
| CCV + Cạnh Laplacian + HOG | ghép 3 phần | 4420 | 0.9885 ± 0.0037 (LogReg C=10, chuẩn hóa từng phần) | 0.9944 ± 0.0032 (CCV + HOG) | -0.0059 |
| Cạnh Roberts + HOG | cạnh + HOG | 4292 | 0.9877 ± 0.0046 (KNN k=1, Manhattan, bình chọn số đông, z-score chung) | 0.9861 ± 0.0069 (HOG) | +0.0015 |
| Cạnh Prewitt + HOG | cạnh + HOG | 4292 | 0.9878 ± 0.0051 (KNN k=1, Manhattan, bình chọn số đông, z-score chung) | 0.9861 ± 0.0069 (HOG) | +0.0017 |
| Cạnh Sobel + HOG | cạnh + HOG | 4292 | 0.9883 ± 0.0051 (KNN k=1, Manhattan, bình chọn số đông, z-score chung) | 0.9861 ± 0.0069 (HOG) | +0.0021 |
| Cạnh Laplacian + HOG | cạnh + HOG | 4292 | 0.9864 ± 0.0046 (LogReg C=0.1, z-score chung) | 0.9861 ± 0.0069 (HOG) | +0.0003 |

Bảng: L4b: ghép thêm vector cạnh, macro-F1 5-fold CV của cấu hình tốt nhất (lưới ghép của L1 + C mở rộng) (nguồn: `results/L4b/table.md`)

| Mô hình | Cấu hình đã chốt | CV đã chốt | Cấu hình mới tốt nhất | CV mới | Chênh (mới - đã chốt) | Quyết định |
|---|---|---|---|---|---|---|
| trad_fusion | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 0.9964 ± 0.0031 | Hist HSV + Cạnh Laplacian + HOG + LogReg C=100, chuẩn hóa từng phần | 0.9963 ± 0.0023 | -0.0002 | giữ (chưa đủ cơ sở phân biệt) |

Bảng: L4b: quy tắc ghi trước khi chạy: chỉ thay cấu hình đã chốt khi cấu hình mới hơn nó quá một độ lệch chuẩn CV (nguồn: `results/L4b/table_rule.md`)

*Quyết định L4b: giữ.* Cấu hình ba phần tốt nhất là Hist HSV + Laplacian + HOG + LogReg C=100 (0.9963 ± 0.0023), thấp hơn `trad_fusion` 0.0002. Với Hist RGB, Hist HSV và Hist H-S, thêm vector cạnh vào cặp màu + HOG đổi từ -0.0026 đến +0.0001. Chỉ với moment màu, đặc trưng màu yếu, phần cạnh mới thêm được +0.0010 đến +0.0030.

**L4c: tham số HOG × bộ phân lớp.** 12 cấu hình HOG của C3 (`HOG_GRID`), mỗi cấu hình chạy đủ lưới bộ phân lớp của L1.

| Kích thước (rộng×cao) | Cell | Số bin | Số chiều | KNN | LogReg | Tốt nhất | Nguồn |
|---|---|---|---|---|---|---|---|
| 64×128 | 8 | 6 | 2520 | 0.9850 ± 0.0066 (k=3, Manhattan, ưu tiên điểm gần) | 0.9825 ± 0.0058 (C=10) | 0.9850 | L4c |
| 64×128 | 8 | 9 | 3780 | 0.9831 ± 0.0040 (k=1, Manhattan, bình chọn số đông) | 0.9861 ± 0.0069 (C=0.1) | 0.9861 | L1 |
| 64×128 | 8 | 12 | 5040 | 0.9827 ± 0.0038 (k=1, Manhattan, bình chọn số đông) | 0.9858 ± 0.0057 (C=10) | 0.9858 | L4c |
| 64×128 | 16 | 6 | 504 | 0.9561 ± 0.0078 (k=3, Hellinger, ưu tiên điểm gần) | 0.9588 ± 0.0062 (C=1) | 0.9588 | L4c |
| 64×128 | 16 | 9 | 756 | 0.9541 ± 0.0059 (k=1, Manhattan, bình chọn số đông) | 0.9609 ± 0.0067 (C=10) | 0.9609 | L4c |
| 64×128 | 16 | 12 | 1008 | 0.9544 ± 0.0048 (k=1, Hellinger, bình chọn số đông) | 0.9622 ± 0.0068 (C=0.1) | 0.9622 | L4c |
| 128×128 | 8 | 6 | 5400 | 0.9850 ± 0.0057 (k=1, Manhattan, bình chọn số đông) | 0.9857 ± 0.0054 (C=1) | 0.9857 | L4c |
| 128×128 | 8 | 9 | 8100 | 0.9817 ± 0.0061 (k=1, Manhattan, bình chọn số đông) | 0.9861 ± 0.0040 (C=1) | 0.9861 | L4c |
| 128×128 | 8 | 12 | 10800 | 0.9846 ± 0.0068 (k=1, Manhattan, bình chọn số đông) | 0.9871 ± 0.0045 (C=0.01) | 0.9871 | L4c |
| 128×128 | 16 | 6 | 1176 | 0.9814 ± 0.0092 (k=1, Manhattan, bình chọn số đông) | 0.9834 ± 0.0069 (C=1) | 0.9834 | L4c |
| 128×128 | 16 | 9 | 1764 | 0.9802 ± 0.0053 (k=1, Manhattan, bình chọn số đông) | 0.9833 ± 0.0056 (C=10) | 0.9833 | L4c |
| 128×128 | 16 | 12 | 2352 | 0.9799 ± 0.0055 (k=1, Manhattan, bình chọn số đông) | 0.9842 ± 0.0059 (C=1) | 0.9842 | L4c |

Bảng: L4c: tham số HOG × bộ phân lớp, macro-F1 5-fold CV của cấu hình tốt nhất mỗi bộ phân lớp (nguồn: `results/L4c/table.md`)

| Mô hình | Cấu hình đã chốt | CV đã chốt | Cấu hình mới tốt nhất | CV mới | Chênh (mới - đã chốt) | Quyết định |
|---|---|---|---|---|---|---|
| trad_hog | HOG 64×128 + LogReg C=0.1 | 0.9861 ± 0.0069 | HOG 128×128, cell 8, 12 bin + LogReg C=0.01 | 0.9871 ± 0.0045 | +0.0009 | giữ (chưa đủ cơ sở phân biệt) |

Bảng: L4c: quy tắc ghi trước khi chạy: chỉ thay cấu hình đã chốt khi cấu hình mới hơn nó quá một độ lệch chuẩn CV (nguồn: `results/L4c/table_rule.md`)

*Quyết định L4c: giữ HOG 64×128, cell 8, 9 bin của bài giảng.* Tốt nhất là 128×128, cell 8, 12 bin + LogReg C=0.01 (0.9871 ± 0.0045), hơn cấu hình đã chốt +0.0009, nhỏ hơn ĐLC 0.0069. Kết luận của C3 giữ nguyên khi bộ phân lớp được chọn lại: chỉ cell 16 trên ảnh 64×128 kém rõ (0.9588 đến 0.9622).

#### 5.6.7 Test và phân tích lỗi: `trad_hog`, `trad_fusion`

Hai cấu hình học lại trên 2100 ảnh train+val rồi chấm trên 371 ảnh test (`results/final/table.md`, mục 5.8):

- `trad_hog` (HOG + LogReg C=0.1): macro-F1 0.9899, sai 3 ảnh.
- `trad_fusion` (Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần): macro-F1 1.0000, **không sai ảnh test nào**.

Mỗi hình dưới đây là ảnh bị đoán sai thật của một mô hình (code: `src/experiments/chung/error_figs.py`, nguồn `results/final/errors.csv`), xếp theo xác suất của lớp bị đoán sai giảm dần.

![HOG + LogReg (trad_hog): 3 ảnh test bị đoán sai](../results/figures/errors_trad_hog.png)

![Hist H-S + HOG + LogReg (trad_fusion): không sai ảnh test nào. Hình là các ảnh bị đoán sai out-of-fold khi chạy lại 5-fold CV của đúng cấu hình đã chốt trên 2100 ảnh train+val](../results/figures/errors_trad_fusion.png)

`trad_fusion` không sai ảnh test nào, nên hình của nó lấy ảnh sai **out-of-fold**: mỗi ảnh train+val được đoán bởi mô hình học trên 4 fold không chứa nó. Đây không phải ảnh test. `trad_hog` đoán sai `Sabri_Kola_5.jpg` thành Sagor, giống `trad_edge` (mục 5.5.7, `results/final/table_hard_images.md`, mục 5.8).

### 5.7 Phần 3 (Nguyễn Anh Khoa): CNN

Mọi số liệu CNN trong mục này chấm trên **val (371 ảnh)**, trừ cột test ghi rõ và mục 5.7.8. Thứ tự: kiểm chứng tính chất (N1, N2), chọn cấu hình trên val (L11-L14), so với đặc trưng thủ công (N7, L9, N8), mô hình dựa vào quả hay nền (S2 với CNN, Grad-CAM), rồi test và phân tích lỗi.

#### 5.7.1 N1: số tham số tính được từ kiến trúc

Lớp tích chập có (F×F×C + 1)×K tham số, lớp kết nối đầy đủ có (N_in + 1)×N_out tham số [2].

**Ví dụ tính tay 3** (`a_lenet`, ảnh vào 128 × 128 của biến thể chốt). Lớp `conv2`: kernel 5×5, đầu vào 6 kênh, 16 bộ lọc, nên có (5×5×6 + 1) × 16 = 151 × 16 = 2416 tham số. Lớp `fc1`: ảnh 128×128 qua Conv 5×5 còn 124×124, qua MaxPool còn 62×62, qua Conv 5×5 còn 58×58, qua MaxPool còn 29×29; Flatten cho 29 × 29 × 16 = 13456 giá trị, nên lớp này có (13456 + 1) × 120 = 1614840 tham số.

| Mô hình | Lớp | Công thức | Tính tay | model.summary() | Khớp | Ghi chú |
|---|---|---|---|---|---|---|
| a_lenet | conv1 | (5×5×3+1)×6 | 456 | 456 | có |  |
| a_lenet | conv2 | (5×5×6+1)×16 | 2416 | 2416 | có |  |
| a_lenet | fc1 | (13456+1)×120 | 1614840 | 1614840 | có | Flatten: 29×29×16 = 13456 |
| a_lenet | fc2 | (120+1)×84 | 10164 | 10164 | có |  |
| a_lenet | softmax | (84+1)×4 | 340 | 340 | có |  |
| a_lenet | Tổng |  | 1628216 | 1628216 | có | đầu vào 128×128×3 |

Bảng: N1: Số tham số từng lớp: tính tay theo công thức so với Keras (nguồn: `results/N1/table.md`)

| Mô hình | Tổng số tham số | Tham số được huấn luyện |
|---|---|---|
| a_lenet | 1628216 | 1628216 |
| a_vgg16 | 40669252 | 25954564 |

Bảng: N1: Tổng số tham số của hai CNN (nguồn: `results/N1/table_totals.md`)

![N1: số tham số từng lớp](../results/figures/N1_params.png)

*Kết luận:* mọi lớp khớp đúng `model.summary()`. Lớp Dense đầu tiên chiếm khoảng 99% số tham số của `a_lenet` (1614840 trên 1628216). Số tham số của lớp này tăng theo bình phương cạnh ảnh vào: cùng kiến trúc, ảnh 128 × 128 cho Flatten 13456 giá trị, gấp gần 5 lần ảnh 64 × 64 (13 × 13 × 16 = 2704). `a_vgg16` có 40669252 tham số, trong đó 25954564 tham số của phần đầu mới được huấn luyện.

#### 5.7.2 N2: lượng dữ liệu

*Tính chất:* CNN học đặc trưng từ dữ liệu nên cần nhiều dữ liệu; transfer learning dùng lại đặc trưng đã học trên ImageNet. *Dự đoán:* khi giảm dữ liệu train, `a_lenet` sụt nhiều hơn `a_vgg16`.

| Mô hình | 25% train (432 ảnh) | 50% train (864 ảnh) | 100% train (1729 ảnh) | Tăng từ 25% lên 100% |
|---|---|---|---|---|
| a_lenet (LeNet, từ đầu) | 0.923 | 0.955 | 0.968 | +0.045 |
| a_vgg16 (VGG16 đóng băng) | 0.970 | 0.967 | 0.988 | +0.017 |

Bảng: N2: Macro-F1 trên val theo tỉ lệ tập train được dùng (nguồn: `results/N2/table.md`)

![N2: đường cong học](../results/figures/N2_learning_curve.png)

*Kết luận:* khớp. Từ 25% lên 100% train, `a_lenet` tăng 0.045, `a_vgg16` chỉ tăng 0.017. Với 25% train (432 ảnh), `a_vgg16` (0.970) đã hơn `a_lenet` dùng đủ 1729 ảnh (0.968). N2 dùng **run cơ sở** của mỗi mô hình (`a_lenet` ảnh 64 × 64, Adam lr 1e-3; `a_vgg16` Adam lr 1e-4, đều lô 32, seed 42), chạy trước L11-L14, nên số ở cột 100% không trùng biến thể chốt.

#### 5.7.3 Chọn cấu hình trên val: L11 (`a_lenet`) và L12 (`a_vgg16`)

**Câu hỏi.** Kích thước ảnh vào và learning rate của `a_lenet`, learning rate của `a_vgg16`: mức nào tốt nhất? L11 chạy {32, 64, 128} × lr {1e-2, 1e-3, 1e-4}; L12 chạy lr {1e-2, 1e-3, 1e-4, 1e-5}. Mỗi ô 3 seed, chọn theo trung bình macro-F1 val của 3 seed (mục 4.6). Cột test chỉ báo cáo cho ô được chọn và không dùng để chọn.

| Cấu hình | Run | Macro-F1 val | Loss val | Accuracy train | Epoch chọn / tổng | Ghi chú | Seed 43 | Seed 44 | Macro-F1 val TB ± ĐLC (3 seed) | Loss val TB | Macro-F1 test (seed 42) | Macro-F1 test TB ± ĐLC (3 seed, chỉ báo cáo) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ảnh vào: 32×32, Learning rate: 1e-2 | a_lenet_s32_lr1e-2 | 0.9033 | 0.4088 | 0.9728 | 16 / 26 |  | 0.8033 | 0.1440 | 0.6169 ± 0.3369 | 0.7498 |  |  |
| Ảnh vào: 32×32, Learning rate: 1e-3 | a_lenet_s32 | 0.9723 | 0.1040 | 0.9931 | 29 / 39 |  | 0.9614 | 0.9544 | 0.9627 ± 0.0074 | 0.1327 |  |  |
| Ảnh vào: 32×32, Learning rate: 1e-4 | a_lenet_s32_lr1e-4 | 0.9281 | 0.2126 | 0.9560 | 34 / 44 |  | 0.9331 | 0.9512 | 0.9375 ± 0.0099 | 0.2022 |  |  |
| Ảnh vào: 64×64, Learning rate: 1e-2 | a_lenet_lr1e-2 | 0.2289 | 1.2650 | 0.4540 | 1 / 11 |  | 0.1440 | 0.1440 | 0.1723 ± 0.0400 | 1.3097 |  |  |
| Ảnh vào: 64×64, Learning rate: 1e-3 | a_lenet | 0.9678 | 0.0985 | 0.9983 | 16 / 26 |  | 0.9591 | 0.9607 | 0.9625 ± 0.0038 | 0.1213 |  |  |
| Ảnh vào: 64×64, Learning rate: 1e-4 | a_lenet_lr1e-4 | 0.9469 | 0.1534 | 0.9838 | 22 / 32 |  | 0.9643 | 0.9587 | 0.9566 ± 0.0072 | 0.1380 |  |  |
| Ảnh vào: 128×128, Learning rate: 1e-2 | a_lenet_s128_lr1e-2 | 0.8839 | 0.8401 | 1.0000 | 18 / 28 |  | 0.1440 | 0.1440 | 0.3906 ± 0.3488 | 1.1662 |  |  |
| Ảnh vào: 128×128, Learning rate: 1e-3 | a_lenet_s128 | 0.9625 | 0.1856 | 1.0000 | 17 / 27 | ĐƯỢC CHỌN | 0.9595 | 0.9679 | 0.9633 ± 0.0035 | 0.1700 | 0.9802 | 0.9712 ± 0.0064 |
| Ảnh vào: 128×128, Learning rate: 1e-4 | a_lenet_s128_lr1e-4 | 0.9549 | 0.1479 | 0.9867 | 14 / 24 |  | 0.9509 | 0.9677 | 0.9578 ± 0.0071 | 0.1411 |  |  |

Bảng: L11: a_lenet, seed 42, 43, 44; chọn theo trung bình macro-F1 val 3 seed (nguồn: `results/L11/table_a_lenet.md`)

*Nhận xét L11.* Ba kích thước ảnh ở lr 1e-3 ngang nhau: 0.9627 ± 0.0074 (32), 0.9625 ± 0.0038 (64), 0.9633 ± 0.0035 (128); chênh nhỏ hơn nhiều so với ĐLC. Quy tắc lấy ô có trung bình cao nhất nên chọn 128 × 128. lr 1e-2 không ổn định: ở cả ba kích thước ảnh đều có seed chỉ đạt 0.1440, tức mô hình đoán một lớp cho mọi ảnh. Ô được chọn đạt test 0.9802 ở seed 42 và 0.9712 ± 0.0064 trung bình 3 seed (chỉ báo cáo).

| Cấu hình | Run | Macro-F1 val | Loss val | Accuracy train | Epoch chọn / tổng | Ghi chú | Seed 43 | Seed 44 | Macro-F1 val TB ± ĐLC (3 seed) | Loss val TB | Macro-F1 test (seed 42) | Macro-F1 test TB ± ĐLC (3 seed, chỉ báo cáo) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Learning rate: 1e-2 | a_vgg16_lr1e-2 | 0.9738 | 0.2307 | 0.9971 | 3 / 11 |  | 0.9815 | 0.9831 | 0.9794 ± 0.0041 | 0.2134 |  |  |
| Learning rate: 1e-3 | a_vgg16_lr1e-3 | 0.9895 | 0.0650 | 1.0000 | 8 / 16 | ĐƯỢC CHỌN | 0.9871 | 0.9930 | 0.9899 ± 0.0024 | 0.1097 | 0.9868 | 0.9867 ± 0.0024 |
| Learning rate: 1e-4 | a_vgg16 | 0.9879 | 0.1016 | 1.0000 | 5 / 13 |  | 0.9930 | 0.9839 | 0.9883 ± 0.0037 | 0.1078 |  |  |
| Learning rate: 1e-5 | a_vgg16_lr1e-5 | 0.9413 | 0.3369 | 1.0000 | 11 / 19 |  | 0.9576 | 0.9579 | 0.9523 ± 0.0078 | 0.2423 |  |  |

Bảng: L12: a_vgg16, seed 42, 43, 44; chọn theo trung bình macro-F1 val 3 seed (nguồn: `results/L12/table_a_vgg16.md`)

*Nhận xét L12.* lr 1e-3 (0.9899 ± 0.0024) và 1e-4 (0.9883 ± 0.0037) chênh nhỏ hơn ĐLC, tức chưa phân biệt được; quy tắc chọn 1e-3. lr 1e-5 kém rõ (0.9523 ± 0.0078). Ô được chọn đạt test 0.9868 ở seed 42, 0.9867 ± 0.0024 trung bình 3 seed.

#### 5.7.4 Chọn bộ tối ưu và kích thước lô: L13 (`a_lenet`) và L14 (`a_vgg16`)

**Câu hỏi.** Adam hay SGD có momentum, và lô bao nhiêu? Lưới {Adam ở lr đã chọn ở L11/L12; SGD ở lr × 10, × 1, × 0.1} × lô {16, 32, 64} (`OPT_GRID`, `BATCH_GRID`), 12 ô × 3 seed cho mỗi mô hình. Momentum của SGD là 0.9, giá trị mặc định, không dò (mục 4.3.3). Lưới bộ tối ưu L13, L14 đặt sau khi xem thử nghiệm sơ bộ. SGD lr 1e-1 không đưa vào lưới vì ở thử nghiệm sơ bộ (LeNet) đa số run đoán một lớp cho mọi ảnh. Đây chỉ là nhận xét định tính, không có bảng số.

**Thời điểm đặt lưới và quy tắc.** Lưới L13, L14 được nhóm chốt ngày 07/12/2026, chạy xong lúc 04:35 ngày 08/12/2026. Quy tắc chọn CNN (mục 4.6) được đặt sau khi đã xem kết quả lưới, nên lựa chọn CNN có thể lạc quan hơn một quy tắc ghi trước; đây là hạn chế (mục 6.3).

| Cấu hình | Run | Macro-F1 val | Loss val | Accuracy train | Epoch chọn / tổng | Ghi chú | Seed 43 | Seed 44 | Macro-F1 val TB ± ĐLC (3 seed) | Loss val TB | Macro-F1 test (seed 42) | Macro-F1 test TB ± ĐLC (3 seed, chỉ báo cáo) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bộ tối ưu: adam, Learning rate: 1e-3, Lô: 16 | a_lenet_s128_adam1e-3_b16 | 0.9583 | 0.2069 | 1.0000 | 12 / 22 |  | 0.9576 | 0.9445 | 0.9535 ± 0.0063 | 0.2316 |  |  |
| Bộ tối ưu: adam, Learning rate: 1e-3, Lô: 32 | a_lenet_s128 | 0.9625 | 0.1856 | 1.0000 | 17 / 27 |  | 0.9595 | 0.9679 | 0.9633 ± 0.0035 | 0.1700 |  |  |
| Bộ tối ưu: adam, Learning rate: 1e-3, Lô: 64 | a_lenet_s128_adam1e-3_b64 | 0.9550 | 0.1489 | 0.9960 | 10 / 20 |  | 0.9385 | 0.9595 | 0.9510 ± 0.0090 | 0.2036 |  |  |
| Bộ tối ưu: sgd, Learning rate: 1e-2, Lô: 16 | a_lenet_s128_sgd1e-2_b16 | 0.8872 | 0.6748 | 1.0000 | 16 / 26 |  | 0.8942 | 0.9277 | 0.9030 ± 0.0177 | 0.4750 |  |  |
| Bộ tối ưu: sgd, Learning rate: 1e-2, Lô: 32 | a_lenet_s128_sgd1e-2_b32 | 0.9311 | 0.3660 | 1.0000 | 24 / 34 |  | 0.8986 | 0.9168 | 0.9155 ± 0.0133 | 0.4049 |  |  |
| Bộ tối ưu: sgd, Learning rate: 1e-2, Lô: 64 | a_lenet_s128_sgd1e-2_b64 | 0.9295 | 0.4349 | 1.0000 | 19 / 29 |  | 0.8771 | 0.9349 | 0.9138 ± 0.0261 | 0.4376 |  |  |
| Bộ tối ưu: sgd, Learning rate: 1e-3, Lô: 16 | a_lenet_s128_sgd1e-3_b16 | 0.9695 | 0.1168 | 1.0000 | 30 / 40 | ĐƯỢC CHỌN | 0.9654 | 0.9718 | 0.9689 ± 0.0027 | 0.1219 | 0.9583 | 0.9583 ± 0.0005 |
| Bộ tối ưu: sgd, Learning rate: 1e-3, Lô: 32 | a_lenet_s128_sgd1e-3_b32 | 0.9466 | 0.1739 | 0.9682 | 19 / 29 |  | 0.9564 | 0.9456 | 0.9495 ± 0.0049 | 0.1652 |  |  |
| Bộ tối ưu: sgd, Learning rate: 1e-3, Lô: 64 | a_lenet_s128_sgd1e-3_b64 | 0.9299 | 0.2005 | 0.9497 | 25 / 35 |  | 0.9595 | 0.9519 | 0.9471 ± 0.0126 | 0.1569 |  |  |
| Bộ tối ưu: sgd, Learning rate: 1e-4, Lô: 16 | a_lenet_s128_sgd1e-4_b16 | 0.9493 | 0.1401 | 0.9734 | 40 / 50 |  | 0.9603 | 0.9511 | 0.9536 ± 0.0049 | 0.1429 |  |  |
| Bộ tối ưu: sgd, Learning rate: 1e-4, Lô: 32 | a_lenet_s128_sgd1e-4_b32 | 0.9331 | 0.2017 | 0.9532 | 38 / 48 |  | 0.9452 | 0.8909 | 0.9230 ± 0.0233 | 0.2680 |  |  |
| Bộ tối ưu: sgd, Learning rate: 1e-4, Lô: 64 | a_lenet_s128_sgd1e-4_b64 | 0.9254 | 0.2350 | 0.9387 | 60 / 60 |  | 0.1440 | 0.1848 | 0.4180 ± 0.3591 | 0.9882 |  |  |

Bảng: L13: a_lenet, seed 42, 43, 44; chọn theo trung bình macro-F1 val 3 seed (nguồn: `results/L13/table_a_lenet.md`)

*Nhận xét L13: chọn SGD lr 1e-3, lô 16.* Ô này có trung bình val cao nhất, 0.9689 ± 0.0027, hơn ô Adam lô 32 của L11 (0.9633 ± 0.0035) +0.0056, lớn hơn ĐLC. Nhưng trên test thì ngược lại: ô được chọn đạt 0.9583 ± 0.0005 trung bình 3 seed, còn ô Adam lô 32 đạt 0.9712 ± 0.0064 (`results/L11/table_a_lenet.md`). Tức là **chọn theo val không bảo đảm test**: val chỉ có 371 ảnh, và mức hơn 0.0056 trên val không chuyển sang test. Nhóm không đổi lựa chọn sau khi thấy test, vì test không được dùng để chọn (mục 4.6). Ở góc khác của lưới, SGD lr 1e-4 lô 64 có seed không học được (0.4180 ± 0.3591).

| Cấu hình | Run | Macro-F1 val | Loss val | Accuracy train | Epoch chọn / tổng | Ghi chú | Seed 43 | Seed 44 | Macro-F1 val TB ± ĐLC (3 seed) | Loss val TB | Macro-F1 test (seed 42) | Macro-F1 test TB ± ĐLC (3 seed, chỉ báo cáo) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bộ tối ưu: adam, Learning rate: 1e-3, Lô: 16 | a_vgg16_lr1e-3_adam1e-3_b16 | 0.9933 | 0.0597 | 1.0000 | 6 / 14 | ĐƯỢC CHỌN | 0.9901 | 0.9898 | 0.9910 ± 0.0016 | 0.1068 | 0.9933 | 0.9879 ± 0.0038 |
| Bộ tối ưu: adam, Learning rate: 1e-3, Lô: 32 | a_vgg16_lr1e-3 | 0.9895 | 0.0650 | 1.0000 | 8 / 16 |  | 0.9871 | 0.9930 | 0.9899 ± 0.0024 | 0.1097 |  |  |
| Bộ tối ưu: adam, Learning rate: 1e-3, Lô: 64 | a_vgg16_lr1e-3_adam1e-3_b64 | 0.9862 | 0.1400 | 0.9994 | 3 / 11 |  | 0.9863 | 0.9783 | 0.9836 ± 0.0038 | 0.1709 |  |  |
| Bộ tối ưu: sgd, Learning rate: 1e-2, Lô: 16 | a_vgg16_lr1e-3_sgd1e-2_b16 | 0.0755 | nan | 0.1799 | 1 / 9 |  | 0.0755 | 0.1440 | 0.0983 ± 0.0323 | nan |  |  |
| Bộ tối ưu: sgd, Learning rate: 1e-2, Lô: 32 | a_vgg16_lr1e-3_sgd1e-2_b32 | 0.1442 | 1.3681 | 0.4020 | 2 / 10 |  | 0.1445 | 0.1508 | 0.1465 ± 0.0030 | 1.3805 |  |  |
| Bộ tối ưu: sgd, Learning rate: 1e-2, Lô: 64 | a_vgg16_lr1e-3_sgd1e-2_b64 | 0.1440 | 1.3298 | 0.4020 | 2 / 10 |  | 0.1440 | 0.1440 | 0.1440 ± 0.0000 | 4.0922 |  |  |
| Bộ tối ưu: sgd, Learning rate: 1e-3, Lô: 16 | a_vgg16_lr1e-3_sgd1e-3_b16 | 0.9834 | 0.0860 | 0.9994 | 10 / 18 |  | 0.9827 | 0.9835 | 0.9832 ± 0.0003 | 0.0963 |  |  |
| Bộ tối ưu: sgd, Learning rate: 1e-3, Lô: 32 | a_vgg16_lr1e-3_sgd1e-3_b32 | 0.9792 | 0.1138 | 1.0000 | 5 / 13 |  | 0.9840 | 0.9843 | 0.9825 ± 0.0023 | 0.1085 |  |  |
| Bộ tối ưu: sgd, Learning rate: 1e-3, Lô: 64 | a_vgg16_lr1e-3_sgd1e-3_b64 | 0.9845 | 0.0865 | 1.0000 | 13 / 21 |  | 0.9897 | 0.9836 | 0.9860 ± 0.0027 | 0.0868 |  |  |
| Bộ tối ưu: sgd, Learning rate: 1e-4, Lô: 16 | a_vgg16_lr1e-3_sgd1e-4_b16 | 0.9794 | 0.1708 | 1.0000 | 3 / 11 |  | 0.9770 | 0.9860 | 0.9808 ± 0.0038 | 0.1734 |  |  |
| Bộ tối ưu: sgd, Learning rate: 1e-4, Lô: 32 | a_vgg16_lr1e-3_sgd1e-4_b32 | 0.9797 | 0.1335 | 0.9983 | 2 / 10 |  | 0.9810 | 0.9863 | 0.9823 ± 0.0028 | 0.1329 |  |  |
| Bộ tối ưu: sgd, Learning rate: 1e-4, Lô: 64 | a_vgg16_lr1e-3_sgd1e-4_b64 | 0.9653 | 0.2373 | 1.0000 | 4 / 12 |  | 0.9702 | 0.9835 | 0.9730 ± 0.0077 | 0.1780 |  |  |

Bảng: L14: a_vgg16, seed 42, 43, 44; chọn theo trung bình macro-F1 val 3 seed (nguồn: `results/L14/table_a_vgg16.md`)

*Nhận xét L14: chọn Adam lr 1e-3, lô 16.* Trung bình val 0.9910 ± 0.0016, hơn ô Adam lô 32 của L12 (0.9899 ± 0.0024) +0.0011, nhỏ hơn ĐLC: hai ô **coi như ngang**, quy tắc lấy ô cao hơn. SGD ở lr 1e-2 không học được ở cả ba lô (trung bình 0.0983, 0.1465, 0.1440); riêng lô 16 có loss val thành NaN ở 2/3 seed (`results/cnn/a_vgg16_lr1e-3_sgd1e-2_b16/metrics.json`). Một **giả thuyết** (chưa kiểm): bản đồ đặc trưng VGG16 đưa vào phần đầu mới không được chuẩn hóa nên có giá trị lớn, và với SGD lr 1e-2 bước cập nhật đầu tiên đã quá lớn. SGD ở lr 1e-3 và 1e-4 học được (0.9730 đến 0.9860) nhưng không ô nào hơn Adam.

#### 5.7.5 Đặc trưng thủ công và embedding: N7, L9

**N7.** *Dự đoán:* embedding do mạng học tốt hơn đặc trưng thủ công với cùng bộ phân lớp. Bộ phân lớp học trên train (1729 ảnh), chấm trên val.

| Đặc trưng | Loại | Số chiều | KNN (k=5) | LogReg |
|---|---|---|---|---|
| Hist HSV (8,8,8) | thủ công | 512 | 0.982 | 0.997 |
| HOG 64×128 | thủ công | 3780 | 0.945 | 0.987 |
| Hist H-S + HOG (ghép, chuẩn hóa từng phần) | thủ công | 3844 | 0.990 | 0.998 |
| VGG16 ImageNet, trung bình 7×7 (chưa học trên chuối) | embedding | 512 | 0.932 | 0.986 |
| a_vgg16, lớp Dense(256) áp chót | embedding | 256 | 0.990 | 0.991 |

Bảng: N7: Feature vector thủ công so với embedding của CNN: học trên train (1729 ảnh), macro-F1 trên val (371 ảnh) (nguồn: `results/N7/table.md`)

![N7: đặc trưng thủ công và embedding](../results/figures/N7_embedding.png)

*Kết luận:* không khớp. Embedding của `a_vgg16` (lớp Dense(256) áp chót, đã học trên chuối) đạt 0.990 với KNN, bằng đặc trưng ghép Hist H-S + HOG (0.990); với LogReg thì kém hơn (0.991 so với 0.998). Embedding ImageNet **chưa học trên chuối** còn kém Hist HSV với KNN (0.932 so với 0.982). Dòng màu của N7 là Hist HSV (8,8,8), không phải CCV của `trad_color`.

**L9: embedding ImageNet đóng băng × lưới bộ phân lớp của L1.** Embedding VGG16 ImageNet (trung bình 7×7, 512 chiều, khóa `EMBEDDINGS`) được đưa qua đủ lưới KNN và LogReg của L1, 5-fold CV trên train+val.

| Embedding | Số chiều | KNN | LogReg | Tốt nhất | Chọn theo CV | Macro-F1 test (cấu hình chọn theo CV) |
|---|---|---|---|---|---|---|
| VGG16 ImageNet, trung bình 7×7 (512 chiều) | 512 | 0.9840 ± 0.0088 (k=1, Euclidean trên vector đơn vị, bình chọn số đông) | 0.9928 ± 0.0012 (C=1) | 0.9928 | LogReg C=1 | 0.9965 |

Bảng: L9: embedding ImageNet đóng băng × lưới bộ phân lớp của L1, macro-F1 5-fold CV (train+val); test chỉ chấm cho cấu hình chọn theo CV (nguồn: `results/L9/table.md`)

| Mô hình | Cấu hình đã chốt | CV đã chốt | Cấu hình mới tốt nhất | CV mới | Chênh (mới - đã chốt) | Quyết định |
|---|---|---|---|---|---|---|
| trad_fusion | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 0.9964 ± 0.0031 | VGG16 ImageNet, trung bình 7×7 (512 chiều) + LogReg C=1 | 0.9928 ± 0.0012 | -0.0036 | giữ (kém hơn quá 1 ĐLC) |

Bảng: L9: quy tắc ghi trước khi chạy: chỉ thay cấu hình đã chốt khi cấu hình mới hơn nó quá một độ lệch chuẩn CV (nguồn: `results/L9/table_rule.md`)

*Quyết định L9: giữ `trad_fusion`.* Tốt nhất là LogReg C=1 (0.9928 ± 0.0012), thấp hơn `trad_fusion` 0.0036. Điểm test 0.9965 của cấu hình này chỉ để báo cáo.

#### 5.7.6 N8: CNN có bền với thay đổi hơn đặc trưng thủ công không?

| Mô hình | Ảnh gốc | Xáo trộn 4×4 | V×0.6 | V×1.4 | Ảnh xám | Nhiễu σ=5 | Nhiễu σ=10 | Nhiễu σ=20 | Che 25% | Xoay −30° | Xoay −15° | Xoay +15° | Xoay +30° |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Truyền thống: CCV (8 mức, ngưỡng 0.5%) | 1.000 | 0.986 | 0.157 | 0.470 | 0.302 | 0.904 | 0.781 | 0.379 | 0.289 | 1.000 | 1.000 | 1.000 | 0.997 |
| Truyền thống: HOG 64×128 | 0.983 | 0.302 | 0.984 | 0.800 | 0.981 | 0.537 | 0.461 | 0.319 | 0.801 | 0.679 | 0.929 | 0.886 | 0.550 |
| Truyền thống: Hist H-S + HOG | 0.998 | 0.898 | 0.995 | 0.888 | 0.770 | 0.706 | 0.180 | 0.101 | 0.918 | 0.978 | 0.987 | 0.988 | 0.974 |
| CNN: a_lenet_s128_sgd1e-3_b16 | 0.969 | 0.257 | 0.898 | 0.933 | 0.649 | 0.969 | 0.967 | 0.967 | 0.407 | 0.837 | 0.935 | 0.926 | 0.822 |
| CNN: a_vgg16_lr1e-3_adam1e-3_b16 | 0.993 | 0.128 | 0.987 | 0.977 | 0.984 | 0.979 | 0.975 | 0.955 | 0.862 | 0.926 | 0.983 | 0.978 | 0.934 |

Bảng: N8: Macro-F1 trên val khi ảnh chấm bị biến đổi (mô hình học trên ảnh train sạch) (nguồn: `results/N8/table.md`)

![N8: độ bền theo phép biến đổi](../results/figures/N8_robustness.png)

*Kết luận:* không có phương pháp nào bền với mọi phép biến đổi; mỗi phương pháp bền với đúng loại thay đổi mà cấu trúc của nó bất biến.

- **Nhiễu:** CNN bền hơn hẳn (σ = 20: `a_lenet` 0.967, `a_vgg16` 0.955; HOG 0.319, Hist H-S + HOG 0.101, CCV 0.379).
- **Xáo trộn 4×4:** cả hai CNN sập (`a_vgg16` 0.128, `a_lenet` 0.257) vì cùng dùng Flatten, mỗi trọng số gắn với một vị trí cố định. CCV gần như không đổi (0.986) vì là đặc trưng toàn cục.
- **Che 25%:** `a_lenet` còn 0.407, `a_vgg16` 0.862, kém Hist H-S + HOG (0.918).
- **Ảnh xám:** `a_vgg16` (0.984) ngang HOG (0.981); `a_lenet` 0.649; CCV 0.302.
- **Xoay ±30°:** CCV gần như không đổi (0.997 đến 1.000), `a_vgg16` 0.926 đến 0.934, `a_lenet` 0.822 đến 0.837.

#### 5.7.7 CNN dựa vào quả hay vào nền: S2 với CNN và Grad-CAM

**S2 với CNN** (`src/experiments/khoa/segment_cnn.py`). CNN học trên ảnh đầy đủ, rồi dự đoán trên ảnh **val (371 ảnh)** đã xóa nền hoặc đã xóa quả, dùng cùng mask với S2 (Otsu trên khoảng cách màu cộng hậu xử lý, mục 4.4). Vì chấm trên val, các số này không so trực tiếp với điểm test ở mục 5.7.8.

| Mô hình (học trên ảnh đầy đủ) | Toàn ảnh | Chỉ vùng chuối | Chỉ vùng nền |
|---|---|---|---|
| a_lenet_s128_sgd1e-3_b16 | 0.969 | 0.934 | 0.204 |
| a_vgg16_lr1e-3_adam1e-3_b16 | 0.993 | 0.925 | 0.868 |

Bảng: S2: CNN học trên ảnh đầy đủ, dự đoán trên ảnh val đã bỏ nền hoặc bỏ quả chuối (macro-F1, 371 ảnh) (nguồn: `results/S2/table_cnn.md`)

Số đầy đủ ở `results/S2/cnn_metrics.json`: `a_lenet` đạt 0.9695 (toàn ảnh), 0.9340 (chỉ vùng chuối), 0.2043 (chỉ vùng nền); `a_vgg16` đạt 0.9933, 0.9254, 0.8681.

- `a_vgg16` vẫn đạt 0.8681 khi chỉ nhìn nền: mô hình này dựa nhiều vào nền, khớp với S2 của đặc trưng thủ công (mục 5.5.4).
- `a_lenet` chỉ đạt 0.2043 khi chỉ nhìn nền, gần mức đoán mò (khoảng 0.25), và giữ 0.9340 khi chỉ nhìn quả.

**Grad-CAM của `a_lenet`** (mục 4.3.4) trên hai ảnh:

![Grad-CAM của a_lenet trên một ảnh Bangla Kola: bản đồ nhiệt sáng chủ yếu ở vùng nền, quả và bóng của quả gần như không sáng](../slides/figures/gradcam_bangla.png)

![Grad-CAM của a_lenet trên một ảnh Sabri Kola đã xóa quả: mô hình vẫn đoán Sabri với xác suất gần 1, bản đồ nhiệt vẫn nằm ở nền](../slides/figures/gradcam_sabri_xoa_qua.png)

Điều thấy được: trên cả hai ảnh, vùng ảnh ảnh hưởng lớn tới điểm của lớp dự đoán nằm chủ yếu ở nền, không ở quả. Đặt cạnh S2 với CNN, hai quan sát này **chưa giải thích được**: trên toàn bộ val, `a_lenet` gần như đoán mò khi chỉ có nền (0.2043), nhưng trên từng ảnh Grad-CAM lại sáng ở nền. Nhóm chỉ nêu giả thuyết, chưa kiểm: (1) ảnh "chỉ nền" có vùng quả bị xóa bằng inpainting Telea [11], để lại vết khác mọi ảnh huấn luyện, nên con số 0.2043 đo cả việc ảnh lệch phân bố chứ không chỉ việc mô hình có dùng nền; (2) Grad-CAM trên lớp tích chập cuối của một mạng nhỏ có độ phân giải thấp, nên vùng sáng chưa chắc trùng vùng mô hình thật sự dùng. Hai hình là quan sát định tính trên từng ảnh, không phải phép đo.

#### 5.7.8 Test và phân tích lỗi: `a_lenet`, `a_vgg16`

Hai CNN học trên 1729 ảnh train (val để dừng sớm), chấm trên 371 ảnh test bằng mô hình seed 42 của ô được chọn (`results/final/table.md`, mục 5.8):

- `a_lenet` (run `a_lenet_s128_sgd1e-3_b16`): macro-F1 0.9583, sai 14 ảnh. Ba seed cho test gần như bằng nhau (0.9583 ± 0.0005, `results/L13/table_a_lenet.md`).
- `a_vgg16` (run `a_vgg16_lr1e-3_adam1e-3_b16`): macro-F1 0.9933, sai 2 ảnh. Seed 42 là seed có test cao nhất trong 3 seed (0.9933, 0.9844, 0.9862); trung bình 3 seed là 0.9879 ± 0.0038 (`results/L14/table_a_vgg16.md`). Bảng cuối dùng seed 42 theo quy tắc ở mục 4.3.3, không phải vì nó cao nhất, nhưng con số 3 seed mới là ước lượng ít lạc quan hơn.

![a_lenet: 14 ảnh test bị đoán sai, hình hiện 6 ảnh (code: `src/experiments/chung/error_figs.py`, nguồn `results/final/errors.csv`)](../results/figures/errors_a_lenet.png)

![a_vgg16: 2 ảnh test bị đoán sai](../results/figures/errors_a_vgg16.png)

| Mô hình | Thực tế | Đoán thành | Số ảnh |
|---|---|---|---|
| a_vgg16 | Sabri Kola | Sagor Kola | 1 |
| a_vgg16 | Bangla Kola | Sabri Kola | 1 |

Bảng: Các cặp lớp bị nhầm của mô hình tốt nhất mỗi nhóm (test) (nguồn: `results/final/table_confusions.md`)

`a_vgg16` sai 2 ảnh: một Sabri thành Sagor và một Bangla thành Sabri. Ảnh Sabri đó là `Sabri_Kola_5.jpg`, ảnh bị 4/6 mô hình đoán sai (mục 5.8). `a_lenet` có recall thấp nhất ở Sagor (0.9103, `results/final/table.md`), cùng lớp mà `trad_color` và `trad_edge` yếu nhất.

### 5.8 Đánh giá cuối trên tập test

Bảng dưới chấm 6 cấu hình đã chốt trên tập test (371 ảnh). Bốn mô hình truyền thống học lại trên train+val (2100 ảnh); hai CNN học trên train (1729 ảnh, val để chọn epoch và dừng sớm), bằng mô hình seed 42 của ô được chọn. Khoảng tin cậy 95% (KTC) tính bằng bootstrap [25]: lấy mẫu lại có hoàn lại 371 ảnh test `BOOTSTRAP_N = 2000` lần, tính macro-F1 trên mỗi mẫu, lấy phân vị 2.5% và 97.5%. Cột cuối là điểm lúc chọn (5-fold CV với truyền thống, trung bình val 3 seed với CNN).

| Nhóm | Mô hình | Macro-F1 test | KTC 95% (bootstrap) | Accuracy test | Số ảnh sai / 371 | Recall thấp nhất | Macro-F1 lúc chọn (5-fold CV hoặc val) |
|---|---|---|---|---|---|---|---|
| Truyền thống (màu) | CCV (8 mức, ngưỡng 0.5%) + LogReg C=10 | 0.9965 | [0.9884; 1.0000] | 0.9973 | 1 | 0.9872 (Sagor) | 0.9967 ± 0.0020 |
| Truyền thống (cạnh) | Cạnh Roberts + KNN k=1, Manhattan, ưu tiên điểm gần | 0.9641 | [0.9437; 0.9824] | 0.9677 | 12 | 0.8846 (Sagor) | 0.9550 ± 0.0147 |
| Truyền thống (HOG) | HOG 64×128 + LogReg C=0.1 | 0.9899 | [0.9765; 1.0000] | 0.9919 | 3 | 0.9851 (Bangla) | 0.9861 ± 0.0069 |
| Truyền thống (ghép) | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 1.0000 | [1.0000; 1.0000] | 1.0000 | 0 | 1.0000 (Bangla) | 0.9964 ± 0.0031 |
| CNN | a_lenet (biến thể: a_lenet_s128_sgd1e-3_b16) | 0.9583 | [0.9357; 0.9780] | 0.9623 | 14 | 0.9103 (Sagor) | 0.9689 ± 0.0027 (TB 3 seed val) |
| CNN | a_vgg16 (biến thể: a_vgg16_lr1e-3_adam1e-3_b16) | 0.9933 | [0.9826; 1.0000] | 0.9946 | 2 | 0.9851 (Bangla) | 0.9910 ± 0.0016 (TB 3 seed val) |

Bảng: Đánh giá cuối trên tập test (371 ảnh; mỗi ảnh sai tương ứng 0.27% accuracy) (nguồn: `results/final/table.md`)

![Macro-F1 trên test kèm khoảng tin cậy](../results/figures/final_test_macro_f1.png)

**Mô hình đại diện của từng nhóm (kết quả trên test).** Truyền thống: `trad_fusion`, cấu hình hạng 1 của lưới L1. Sau L10, `trad_color` (CCV) có CV cao hơn 0.0003, nhỏ hơn ĐLC, nên hai cấu hình coi như ngang theo CV.

- Truyền thống: **Hist H-S + HOG + Logistic Regression** (C = 100, chuẩn hóa từng phần): macro-F1 1.0000, đúng 371/371 ảnh.
- CNN: **a_vgg16** (VGG16 đóng băng, Adam lr 1e-3, lô 16): macro-F1 0.9933, sai 2 ảnh. Seed 42 là seed có test cao nhất trong 3 seed; trung bình 3 seed là 0.9879 ± 0.0038 (mục 5.7.8, `results/L14/table_a_vgg16.md`).

| Mô hình 1 | Mô hình 2 | Cả hai sai | Chỉ mô hình 1 sai | Chỉ mô hình 2 sai | Cả hai đúng |
|---|---|---|---|---|---|
| trad_fusion | a_vgg16 | 0 | 0 | 2 | 369 |

Bảng: So sánh mô hình tốt nhất của hai nhóm trên tập test (nguồn: `results/final/table_pairs.md`)

**Đọc bảng.**

- **KTC của `trad_fusion` [1.0000; 1.0000] là suy biến.** Mô hình không sai ảnh nào, nên mọi mẫu bootstrap đều cho 1.0000 và khoảng không còn phản ánh độ bất định. Với 0/371 ảnh sai, cận trên 95% của tỉ lệ lỗi thật xấp xỉ 3/371 ≈ 0.8% (quy tắc ba).
- `trad_fusion`, `trad_color` (sai 1 ảnh), `a_vgg16` (2 ảnh) và `trad_hog` (3 ảnh) chưa phân biệt được với nhau: KTC của cả bốn đều chạm 1.0000. Hai mô hình đứng đầu mỗi nhóm không cùng sai ảnh nào (bảng trên).
- `trad_edge` và `a_lenet` kém hơn rõ: sai 12 và 14 ảnh, cận trên KTC chỉ 0.9824 và 0.9780.
- **Điểm test so với điểm lúc chọn:** cao hơn hoặc bằng ở 4/6 mô hình. `trad_color` thấp hơn 0.0002 (0.9965 so với 0.9967, gần như bằng). `a_lenet` thấp hơn 0.0106 (0.9583 so với 0.9689), khoảng 4 ảnh, cùng hiện tượng "chọn theo val không bảo đảm test" ở L13 (mục 5.7.4).
- So sánh không hoàn toàn công bằng về dữ liệu: CNN học trên 1729 ảnh, truyền thống trên 2100 ảnh. Nhóm giữ cách này vì CNN cần val riêng để dừng sớm.

**Phân tích lỗi: tổng hợp.** Gộp trên 6 mô hình, có 26 ảnh test bị ít nhất một mô hình đoán sai và 0 ảnh bị mọi mô hình đoán sai (`results/final/errors.csv`).

| Thực tế | Đoán thành | Số lượt sai (cộng trên 6 mô hình) |
|---|---|---|
| Sagor Kola | Bangla Kola | 10 |
| Sagor Kola | Champa Kola | 8 |
| Sabri Kola | Sagor Kola | 4 |
| Bangla Kola | Sagor Kola | 3 |
| Champa Kola | Bangla Kola | 2 |
| Bangla Kola | Sabri Kola | 2 |
| Champa Kola | Sagor Kola | 2 |
| Bangla Kola | Champa Kola | 1 |

Bảng: Các cặp lớp bị nhầm trên test, cộng dồn qua 6 mô hình đã chốt (nguồn: `results/final/table_error_pairs.md`)

| Lớp | Số ảnh test | Ảnh bị ≥ 1 mô hình đoán sai | Diện tích quả TB (ảnh đúng hết) | Diện tích quả TB (ảnh bị sai) |
|---|---|---|---|---|
| Bangla Kola | 67 | 4 | 0.1264 | 0.1641 |
| Champa Kola | 149 | 4 | 0.1672 | 0.1105 |
| Sabri Kola | 77 | 1 | 0.0535 | 0.1462 |
| Sagor Kola | 78 | 17 | 0.2366 | 0.1846 |

Bảng: Diện tích quả chuối (tỉ lệ trong ảnh, theo mask tách nền của S1, mục 5.5.4) của ảnh test bị đoán sai so với ảnh đoán đúng (nguồn: `results/final/table_error_context.md`)

| Ảnh | Lớp đúng | Số mô hình sai / 6 | Các mô hình sai → lớp đoán |
|---|---|---|---|
| data/raw/sabri_kola/Sabri_Kola_5.jpg | Sabri Kola | 4 | trad_edge→Sagor; trad_hog→Sagor; a_lenet→Sagor; a_vgg16→Sagor |
| data/raw/sagor_kola/Sagor_Kola_151.jpg | Sagor Kola | 2 | trad_hog→Bangla; a_lenet→Champa |
| data/raw/bangla_kola/Bangla_Kola_422.jpg | Bangla Kola | 2 | trad_hog→Sagor; a_lenet→Champa |
| data/raw/bangla_kola/Bangla_Kola_348.JPG | Bangla Kola | 2 | a_lenet→Sabri; a_vgg16→Sabri |

Bảng: Ảnh test bị từ 2 mô hình trở lên đoán sai (nguồn: `results/final/table_hard_images.md`)

![Ảnh test bị đoán sai, gộp 6 mô hình](../results/figures/final_errors_all.png)

- **Lỗi tập trung ở lớp Sagor Kola:** 17/78 ảnh Sagor bị ít nhất một mô hình đoán sai, và hai cặp nhầm nhiều nhất đều bắt đầu từ Sagor (thành Bangla 10 lượt, thành Champa 8 lượt).
- **Ảnh Sagor bị sai có quả nhỏ hơn** ảnh Sagor được mọi mô hình đoán đúng (diện tích trung bình 0.1846 so với 0.2366). Ở các lớp khác không có xu hướng này (số ảnh sai ít: 1 đến 4 ảnh mỗi lớp).
- Ảnh bị nhiều mô hình đoán sai nhất là `Sabri_Kola_5.jpg` (4/6 mô hình, đều đoán Sagor): một quả Sabri to trên nền trắng, không giống ảnh Sabri điển hình (quả nhỏ, diện tích trung bình 0.0535, nền xanh nhạt). Hai quan sát khớp với thiên lệch theo kích thước quả và nền đã đo ở S2 (mục 5.5.4).

**Ảnh gần trùng.** Dùng pHash [23] (thư viện ImageHash [24]), nhóm tách ảnh test theo việc có ảnh gần trùng trong train+val hay không:

| Ngưỡng Hamming | Mô hình | Ảnh test có ảnh gần trùng trong train+val | Accuracy trên nhóm đó | Ảnh test không có | Accuracy trên nhóm không có |
|---|---|---|---|---|---|
| ≤ 2 | trad_fusion | 9 | 1.0000 | 362 | 1.0000 |
| ≤ 2 | a_vgg16 | 9 | 0.8889 | 362 | 0.9972 |
| ≤ 4 | trad_fusion | 50 | 1.0000 | 321 | 1.0000 |
| ≤ 4 | a_vgg16 | 50 | 0.9800 | 321 | 0.9969 |

Bảng: Accuracy trên test tách theo việc có ảnh gần trùng (pHash) trong tập huấn luyện (nguồn: `results/final/table_near_duplicates.md`)

Ở ngưỡng Hamming ≤ 2, chỉ 9 ảnh test có ảnh gần trùng. Trên 362 ảnh còn lại, `trad_fusion` vẫn đạt 1.0000 và `a_vgg16` đạt 0.9972, nên kết quả không đến từ ảnh gần trùng. pHash không bắt được cùng một quả chụp ở mặt khác, nên đây là cận dưới của mức trùng lặp (mục 6.3).

### 5.9 Bộ kiểm tra khó (nhánh G)

Mọi mô hình tốt nhất đều sai 0 đến 3 ảnh trên ảnh test gốc, nên ảnh gốc không còn chỗ để phân biệt. Mỗi mô hình được chấm thêm trên 6 bản biến đổi của tập test (`src/core/stress.py`; tham số của từng phép ở `TRANSFORMS` trong `src/core/transforms.py`):

- **Nền hoán đổi:** quả chuối được cắt bằng mask v2 (mục 4.4) rồi ghép lên nền của một ảnh thuộc lớp khác. Nền đó có được bằng cách xóa quả khỏi ảnh bằng inpainting theo phương pháp Telea [11] (`cv2.INPAINT_TELEA` của OpenCV [26]). Inpainting nằm ngoài bài giảng; nhóm chỉ dùng nó để tạo dữ liệu kiểm thử.
- **V×0.6, V×1.4:** nhân kênh V của HSV (tối đi, sáng lên).
- **Nhiễu Gauss σ = 10, xoay +30°, che 25%** (một hình vuông đen 25% diện tích ở vị trí ngẫu nhiên).

**Điểm bền** là độ đo nhóm tự định nghĩa: trung bình cộng (trọng số bằng nhau) macro-F1 trên 6 bản trên. Điểm bền chỉ dùng để mô tả, không dùng để chọn mô hình. Các phép là biến đổi tổng hợp, không thay được ảnh chụp thật ở bối cảnh khác.

![Bộ kiểm tra khó: ảnh test gốc và 6 bản biến đổi](../results/figures/E_stress_examples.png)

| Nhóm | Mô hình | Macro-F1 val | Macro-F1 test | KTC 95% | Accuracy test | Số ảnh sai / 371 | Nền hoán đổi | V×0.6 | V×1.4 | Nhiễu σ=10 | Xoay +30° | Che 25% | Điểm bền |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Truyền thống (màu) | CCV (8 mức, ngưỡng 0.5%) + LogReg C=10 | 1.0000 | 0.9965 | [0.9884; 1.0000] | 0.9973 | 1 | 0.6356 | 0.1413 | 0.4690 | 0.7642 | 0.9930 | 0.2994 | 0.5504 |
| Truyền thống (cạnh) | Cạnh Roberts + KNN k=1, Manhattan, ưu tiên điểm gần | 0.9570 | 0.9641 | [0.9437; 0.9824] | 0.9677 | 12 | 0.7594 | 0.6907 | 0.9012 | 0.0850 | 0.7301 | 0.7548 | 0.6535 |
| Truyền thống (HOG) | HOG 64×128 + LogReg C=0.1 | 0.9834 | 0.9899 | [0.9765; 1.0000] | 0.9919 | 3 | 0.1449 | 0.9867 | 0.7755 | 0.4842 | 0.5051 | 0.8047 | 0.6169 |
| Truyền thống (ghép) | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 0.9976 | 1.0000 | [1.0000; 1.0000] | 1.0000 | 0 | 0.4099 | 0.9973 | 0.8562 | 0.1716 | 0.9716 | 0.9587 | 0.7276 |
| CNN | a_lenet | 0.9695 | 0.9583 | [0.9357; 0.9780] | 0.9623 | 14 | 0.7713 | 0.8834 | 0.9298 | 0.9546 | 0.8487 | 0.3890 | 0.7961 |
| CNN | a_vgg16 | 0.9933 | 0.9933 | [0.9826; 1.0000] | 0.9946 | 2 | 0.6875 | 0.9846 | 0.9753 | 0.9815 | 0.8986 | 0.8550 | 0.8971 |

Bảng: Nhánh G: 6 mô hình chốt (ảnh gốc resize 256×256; CNN học trên 1729 ảnh train, val 371 ảnh để dừng sớm; 4 mô hình truyền thống học lại trên train+val = 2100 ảnh; chấm trên 371 ảnh test) (nguồn: `results/G/table.md`)

*Nhận xét.*

- **Thứ hạng đổi hẳn.** Trên ảnh gốc, macro-F1 từ 0.9583 đến 1.0000; điểm bền chỉ từ 0.5504 đến 0.8971. `trad_fusion` đúng 371/371 ảnh gốc nhưng điểm bền 0.7276, thấp hơn cả hai CNN (`a_lenet` 0.7961, `a_vgg16` 0.8971).
- **Nền hoán đổi làm mọi mô hình tụt:** HOG còn 0.1449, `trad_fusion` 0.4099, `a_vgg16` 0.6875. Đây là xác nhận thứ hai, bằng một phép đo khác, cho kết luận của S2: các mô hình dựa một phần vào nền.
- `trad_color` (CCV) kém bền nhất (0.5504): rất nhạy với độ sáng (V×0.6: 0.1413) và với phép che (0.2994).
- Nhiễu σ = 10 làm `trad_edge` (0.0850) và `trad_fusion` (0.1716) sập, trong khi CNN gần như không đổi (0.9546 và 0.9815), khớp N8.
- `a_lenet` tụt ít nhất ở nền hoán đổi (0.7713). Điều này khớp với S2 với CNN (`a_lenet` gần như đoán mò khi chỉ có nền) nhưng càng làm Grad-CAM của nó (sáng ở nền) khó giải thích hơn (mục 5.7.7).

### 5.10 Demo

`app/app.py` (Gradio [28], chạy bằng `python app/app.py`) có 7 tab:

1. **Dự đoán:** tải ảnh, chụp webcam hoặc dán ảnh; chọn mô hình; nhận giống dự đoán, xác suất 4 lớp, thời gian dự đoán và thông tin giống.
2. **So sánh mô hình:** một ảnh qua cả hai mô hình.
3. **Giải thích:** Grad-CAM [29] trên lớp tích chập cuối của `a_lenet` (mục 4.3.4).
4. **Thử độ bền:** áp các phép của bộ kiểm tra khó (độ sáng, nhiễu, xoay, che, thay nền) lên một ảnh rồi so dự đoán trước và sau.
5. **Nhiều ảnh:** dự đoán hàng loạt, tải CSV.
6. **Đánh giá theo metric:** tính lại accuracy, precision, recall, F1 từng lớp, macro, weighted, ma trận nhầm lẫn và ảnh bị đoán sai trên val hoặc test, với ảnh gốc hoặc từng phép thử khó.
7. **Kết quả thực nghiệm:** xem các bảng và hình trong `results/`.

Demo có hai mô hình (`models/models.json`, tạo bằng `src/experiments/chung/export_demo.py`): `a_lenet` (`models/a_lenet.keras`, chính là run `a_lenet_s128_sgd1e-3_b16`, ảnh vào 128 × 128) và `trad_best` (Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần, tức `trad_fusion`). `a_vgg16` không có trong demo vì quá nặng: 40669252 tham số (`results/N1/table_totals.md`), và phần thân VGG16 phải chạy trên ảnh 224 × 224 cho mỗi lần dự đoán. Thông tin giống trong `app/variety_info.json` chỉ ghi những gì có nguồn dẫn; chỗ chưa có nguồn thì để trống.

![Giao diện demo: tab Dự đoán](../results/figures/demo_screenshot.png)

![Giao diện demo: tab Giải thích (Grad-CAM)](../results/figures/demo_gradcam.png)

![Giao diện demo: tab Đánh giá theo metric](../results/figures/demo_metric.png)

### 5.11 Những thực nghiệm khác với tài liệu tham khảo

Hai bài báo trên bộ dữ liệu này: Ferdaus và cộng sự [13] mô tả cách thu thập (chuối đặt trên giấy trắng dưới đèn LED trắng, mỗi quả chụp từ bốn mặt, ảnh resize 256×256) và không huấn luyện mô hình. Ergün [14] rút đặc trưng bằng Vision Transformer (ViT) rồi phân lớp bằng SVM trên bản Augmented, 5-fold cross-validation, công bố accuracy 99.70% và F1 0.9965 [14]. So với hai tài liệu đó, đồ án có các thực nghiệm sau do nhóm tự thiết kế. Cột "Ai thực hiện" theo chủ của mã thí nghiệm (`results/OWNERS.md`, mục 5.3).

| Thực nghiệm | Tài liệu tham khảo | Đồ án | Ai thực hiện |
|---|---|---|---|
| Cách chia dữ liệu | Chia fold ngẫu nhiên trên bản Augmented, ảnh gốc và bản biến đổi của nó có thể nằm ở hai phía [14] | Chia trên ảnh gốc, cố định một lần; đo mức thổi phồng khi biến đổi ảnh trước khi chia (D1, mục 5.4) | bước chung (D1) |
| Phiên bản dữ liệu | Không so hai phiên bản của bộ dữ liệu | Đo việc thêm 41 ảnh chỉ có ở Version 1 (D2, mục 5.4) | bước chung (D2) |
| Mô hình dựa vào quả hay vào nền | Không có | S2 với đặc trưng thủ công (mục 5.5.4), S2 với CNN và Grad-CAM (mục 5.7.7), phép nền hoán đổi (mục 5.9) | Nguyễn Thái Duy (S2); Nguyễn Anh Khoa (S2 với CNN) |
| Độ bền khi ảnh thay đổi | Không có | Bộ kiểm tra khó 6 phép biến đổi trên tập test, điểm bền (nhánh G, mục 5.9) | bước chung (G) |
| Cách chọn cấu hình | Không nêu siêu tham số và cách chọn [14] | Lưới đầy đủ 1925 cấu hình truyền thống, lưới L11-L14 cho CNN; đo mức lạc quan nếu chọn theo test (L3, mục 5.6.5) | cả ba người; L3: Hoàng Quốc Duy |
| Quy tắc chọn ghi trước khi chạy | Không có | Quy tắc truyền thống "chỉ thay khi hơn quá 1 ĐLC CV" ghi trước khi chạy L4a-L4c, L5, L6, L9, L10 (mục 4.6) | cả ba người |
| Nhiễu giữa các lần huấn luyện | Không có | Mọi ô của L11-L14 chạy 3 seed, chọn theo trung bình 3 seed (mục 5.7.3, 5.7.4) | Nguyễn Anh Khoa |
| Kiểm chứng tính chất của phương pháp | Không có | 26 thí nghiệm theo kiểu dự đoán rồi kiểm chứng (mục 5.4 đến 5.7) | cả ba người |
| Chương trình demo | Không có | Giao diện 7 tab, có Grad-CAM và tính lại các độ đo (mục 5.10) | bước chung |

Bảng: Thực nghiệm của đồ án so với tài liệu tham khảo

## 6. Đánh giá, nhận xét và kết luận

### 6.1 Nhận xét về kết quả

Số trong mục này lấy từ `results/final/table.md`, `results/G/table.md`, `results/L1/table_top.md`, `results/S2/cnn_metrics.json` và các bảng ở mục 5.5 đến 5.9.

- **Bài toán trên bộ dữ liệu này được giải gần như trọn vẹn.** `trad_fusion` (Hist H-S + HOG + Logistic Regression) đúng 371/371 ảnh test; `trad_color` sai 1 ảnh, `a_vgg16` sai 2 ảnh, `trad_hog` sai 3 ảnh. KTC của bốn mô hình này chồng lên nhau, nên nhóm không kết luận mô hình nào hơn mô hình nào trong nhóm dẫn đầu.
- **Giống chuối phân biệt được bằng cả màu lẫn hình dạng, và ghép hai loại nằm trong nhóm tốt nhất.** Cấu hình ghép đứng hạng 1 trong lưới L1 gồm 1925 cấu hình (0.9964 ± 0.0031); ở L10, CCV đơn đạt 0.9967, ngang cấu hình ghép trong phạm vi ĐLC; 15 cấu hình đầu lưới L1 đều là một đặc trưng màu ghép với HOG.
- **Một lựa chọn chỉ đúng kèm điều kiện của nó.** Chuẩn hóa từng phần tốt hơn z-score chung, nhưng với Logistic Regression thì chỉ khi chọn lại C (mục 5.6.3). k = 1 tốt nhất cho KNN, nhưng một phần nhờ ảnh của cùng một quả nằm ở cả hai phía của cách chia ngẫu nhiên.
- **Với CNN, transfer learning là yếu tố quyết định.** Với 25% dữ liệu, `a_vgg16` đã hơn `a_lenet` dùng đủ dữ liệu (N2). `a_lenet` học từ đầu vẫn kém cấu hình truyền thống tốt nhất trên test.
- **Chọn theo val không bảo đảm test** khi val nhỏ: ở L13, ô SGD hơn ô Adam trên val nhưng kém trên test (mục 5.7.4). Nhiều ô CNN chênh nhau nhỏ hơn dao động giữa các seed.
- **Một số kết quả trái dự đoán**, kèm phép đo phụ để giải thích: HOG có chuẩn hóa kém bền khi ảnh sáng tới mức bão hòa (C2), histogram sập khi bị che là do z-score chứ không do tính toàn cục (C4), k = 1 tốt nhất cho KNN (P1), embedding học trên chuối không hơn đặc trưng thủ công ghép (N7).
- **Con số gần 100% phải đọc kèm điều kiện.** Chỉ nhìn vùng nền, đặc trưng thủ công vẫn phân loại tốt (S2) và `a_vgg16` vẫn đạt 0.8681 trên val. Khi ghép quả lên nền của lớp khác, `trad_fusion` giảm từ 1.0000 xuống 0.4099. Mỗi giống được chụp trong một điều kiện riêng, nên mô hình học cả đặc điểm của nền.

### 6.2 Ưu điểm

- So sánh đầy đủ các phương pháp trong bài giảng trên cùng một quy trình đánh giá: 26 thí nghiệm kiểm chứng, các lưới chọn cấu hình và nhánh G, 656 dòng kết quả; mỗi nhận định dẫn tới một bảng hoặc hình.
- **Các lựa chọn quyết định kết quả đều có thực nghiệm so với phương án thay thế:** đặc trưng, cách ghép, bộ phân lớp, k, độ đo, chuẩn hóa, cách bình chọn và toán tử cạnh trong lưới L1; C mở rộng, ghép ba phần, tham số HOG, số bin, vùng ảnh, tham số màu, embedding (L4a-L4c, L6, L5, L10, L9); kích thước ảnh, learning rate, bộ tối ưu và lô của CNN (L11-L14).
- Quy trình đánh giá chặt: chia tập cố định, tập test không dùng để chọn, chọn bằng cross-validation hoặc val với 3 seed, báo cáo ĐLC và KTC, chỉ số chính là macro-F1. Mức lạc quan nếu chọn theo test được đo riêng (L3). Quy tắc chọn của hướng truyền thống ghi trước khi chạy.
- Ghi nhận cả kết quả trái dự đoán và quyết định sát ngưỡng (L10), kể cả khi kết quả test không ủng hộ lựa chọn trên val (L13).
- Phát hiện và đo được thiên lệch theo bối cảnh chụp bằng ba cách độc lập (S2, S2 với CNN, nền hoán đổi), điều mà chỉ nhìn accuracy sẽ không thấy.
- Mọi bảng trong báo cáo được chép tự động từ `results/`; chạy lại theo thứ tự lệnh trong `README.md`, seed cố định.
- Chương trình demo cho phép kiểm tra lại các con số trong báo cáo ngay trên giao diện.

### 6.3 Hạn chế

- **Thiên lệch theo bối cảnh chụp (hạn chế lớn nhất).** Con số 1.0000 trên test là độ chính xác trên bộ dữ liệu này, không phải độ chính xác nhận diện giống chuối trong điều kiện bất kỳ. Đồ án chưa có ảnh chụp ở bối cảnh khác để đo.
- **Mỗi quả được chụp nhiều mặt, và cách chia ngẫu nhiên không tách theo quả** [13]. Dữ liệu không có nhãn "quả nào", nên đồ án chưa chia lại và chưa đo được mức lạc quan do điều này. pHash chỉ bắt được ảnh gần như y hệt (9 ảnh test ở ngưỡng ≤ 2, mục 5.8), nên đó là cận dưới.
- **Chương trình không từ chối được ảnh ngoài phạm vi:** ảnh giống khác hoặc không phải chuối vẫn được gán vào một trong 4 giống (mục 3.4).
- **Tập test và val nhỏ (371 ảnh).** Các mô hình dẫn đầu không phân biệt được bằng thống kê. Với CNN, val nhỏ làm "chọn theo val không bảo đảm test" (L13).
- **Quy tắc chọn CNN và lưới bộ tối ưu được đặt sau khi thấy số** (mục 4.6, 5.7.4), nên lựa chọn CNN có thể lạc quan hơn một quy tắc ghi trước. Bảng cuối dùng seed 42; với `a_vgg16` đó là seed có test cao nhất, trung bình 3 seed thấp hơn (mục 5.7.8).
- **L10 là quyết định sát ngưỡng:** `trad_color` đổi sang CCV vì hơn +0.0054 so với ĐLC 0.0051, phần vượt ngưỡng chỉ 0.0003. Hai cấu hình này tính trên WSL và trên Windows cho cùng số (mục 4.3.3, `results/L10/table_rule.md`).
- **Tập test đã được nhìn nhiều lần để báo cáo:** L3 chấm mọi cấu hình của L1 trên test, và L11-L14 báo cáo test 3 seed của ô được chọn. Không lần nào dùng để chọn, nhưng tập test không còn là tập "chưa từng nhìn".
- **Grad-CAM của `a_lenet` và S2 với CNN chưa khớp nhau** (mục 5.7.7); giải thích hiện chỉ là giả thuyết. Giả thuyết về SGD lr 1e-2 ở L14 cũng chưa được thí nghiệm.
- Một số lựa chọn chưa có thực nghiệm so sánh: tỉ lệ chia 70/15/15, momentum 0.9 (mặc định, không dò), số epoch tối đa và patience của dừng sớm.
- Phân đoạn chưa có nhãn mask nên chưa tính được IoU và Dice. Bộ kiểm tra khó là biến đổi tổng hợp, không thay được ảnh chụp thật ở bối cảnh khác.
- Demo không có `a_vgg16`, mô hình CNN tốt nhất, vì quá nặng. Thông tin về từng giống trong demo còn nhiều mục để trống vì chưa có nguồn tin cậy.

### 6.4 Hướng phát triển

- Thu thêm ảnh của cả 4 giống trong cùng một bối cảnh chụp, hoặc một tập test chụp ở bối cảnh khác, để đo đúng khả năng nhận diện giống.
- Chia lại dữ liệu theo quả (cần nhãn "quả nào" từ người thu thập) để đo khả năng nhận diện quả chưa từng thấy.
- Thêm lớp "không thuộc 4 giống" để chương trình từ chối được ảnh ngoài phạm vi.
- Kiểm hai giả thuyết còn mở: chuẩn hóa bản đồ đặc trưng VGG16 trước phần đầu mới rồi chạy lại SGD lr 1e-2; so Grad-CAM với phép xóa từng vùng ảnh để kiểm tra vùng sáng của `a_lenet`.
- Gán nhãn mask cho khoảng 20 ảnh để tính IoU và Dice cho phần phân đoạn.

### 6.5 Kết luận

Đồ án đã xây dựng chương trình nhận diện 4 giống chuối từ ảnh và so sánh các phương pháp trong bài giảng CS231 (đặc trưng màu, cạnh, HOG, KNN, Logistic Regression, LeNet, VGG16 transfer learning) trên cùng một quy trình đánh giá. Trên tập test 371 ảnh, cấu hình truyền thống tốt nhất (Hist H-S + HOG + Logistic Regression) đạt macro-F1 1.0000; CNN tốt nhất (`a_vgg16`) đạt 0.9933.

Các lựa chọn chính dẫn tới 6 mô hình cuối có thực nghiệm so với phương án thay thế. Cấu hình truyền thống đứng hạng 1 trong lưới 1925 cấu hình, và trong lưới L1, chọn theo cross-validation cho đúng cấu hình đạt mức cao nhất trên test.

Qua đồ án, nhóm rút ra ba điều. Thứ nhất, một phương pháp tốt hay không phụ thuộc vào việc tính chất của nó có khớp với dữ liệu không: histogram không biết vị trí, HOG không biết màu, CNN học từ đầu cần nhiều dữ liệu, và các thí nghiệm cho thấy những điểm đó. Thứ hai, cách đánh giá quan trọng không kém mô hình: biến đổi ảnh trước khi chia tập, chọn theo tập test, hoặc chọn trên một val nhỏ đều làm con số đẹp hơn thực tế. Thứ ba, độ chính xác cao trên một bộ dữ liệu chưa nói lên mô hình đã học đúng thứ cần học: ở đây mô hình dựa một phần vào nền ảnh.

Nhóm đã cố gắng làm đầy đủ và kiểm tra kỹ từng kết quả, tuy vậy đồ án vẫn còn những phần chưa đạt như mong muốn. Chỗ còn thiếu rõ nhất là chưa đánh giá được trên ảnh chụp thật ngoài bộ dữ liệu, và chương trình chưa xử lý được ảnh ngoài phạm vi 4 giống.

## 7. Tài liệu tham khảo

### 7.1 Danh mục tài liệu

1. Ferdaus, M. H., Prito, R. H., Rasel, A. A. S., Ahmed, M., Saykot, M. J. H., Shanta, S. S., Akter, S., Das, A. C., Islam, M. M., Hasan, M., Ali, S. (2024). *BananaImageBD: A Comprehensive Image Dataset of Common Banana Varieties with Different Ripeness Stages in Bangladesh* (Version 2) [Data set]. Mendeley Data. DOI: 10.17632/ptfscwtnyz.2. Giấy phép CC BY 4.0. https://data.mendeley.com/datasets/ptfscwtnyz/2
2. Bài giảng môn CS231, Nhập môn Thị giác máy tính, Trường Đại học Công nghệ Thông tin, ĐHQG-HCM: ảnh số, đặc trưng màu, phân loại ảnh, KNN và bộ phân lớp tuyến tính, đặc trưng cạnh, HOG, CNN, phân đoạn ảnh, xác định vị trí và phát hiện đối tượng.
3. Swain, M. J., Ballard, D. H. (1991). Color Indexing. *International Journal of Computer Vision*, 7(1), 11-32.
4. Stricker, M., Orengo, M. (1995). Similarity of Color Images. *Proc. SPIE Storage and Retrieval for Image and Video Databases III*, 2420, 381.
5. Pass, G., Zabih, R., Miller, J. (1996). Comparing Images Using Color Coherence Vectors. *Proc. ACM Multimedia*.
6. Dalal, N., Triggs, B. (2005). Histograms of Oriented Gradients for Human Detection. *CVPR*, 1, 886-893.
7. Otsu, N. (1979). A Threshold Selection Method from Gray-Level Histograms. *IEEE Trans. Systems, Man, and Cybernetics*, 9(1), 62-66.
8. Cover, T., Hart, P. (1967). Nearest Neighbor Pattern Classification. *IEEE Trans. Information Theory*, 13(1), 21-27.
9. LeCun, Y., Bottou, L., Bengio, Y., Haffner, P. (1998). Gradient-Based Learning Applied to Document Recognition. *Proceedings of the IEEE*, 86(11), 2278-2324.
10. Simonyan, K., Zisserman, A. (2015). Very Deep Convolutional Networks for Large-Scale Image Recognition. *ICLR*. https://arxiv.org/abs/1409.1556
11. Telea, A. (2004). An Image Inpainting Technique Based on the Fast Marching Method. *Journal of Graphics Tools*, 9(1), 23-34.
12. Pedregosa, F. et al. (2011). Scikit-learn: Machine Learning in Python. *JMLR*, 12, 2825-2830.
13. Ferdaus, M. H., Prito, R. H., Rasel, A. A. S., Ahmed, M., Saykot, M. J. H., Shanta, S. S., Akter, S., Das, A. C., Islam, M. M., Hasan, M., Ali, M. S. (2025). BananaImageBD: A comprehensive banana image dataset for classification of banana varieties and detection of ripeness stages in Bangladesh. *Data in Brief*, 58, 111239. DOI: 10.1016/j.dib.2024.111239.
14. Ergün, E. (2025). High precision banana variety identification using vision transformer based feature extraction and support vector machine. *Scientific Reports*, 15, 10366. DOI: 10.1038/s41598-025-95466-0.
15. MacQueen, J. (1967). Some Methods for Classification and Analysis of Multivariate Observations. *Proc. Fifth Berkeley Symposium on Mathematical Statistics and Probability*.
16. Gonzalez, R. C., Woods, R. E. (2018). *Digital Image Processing* (4th ed.). Pearson.
17. Bishop, C. M. (2006). *Pattern Recognition and Machine Learning*. Springer.
18. Kingma, D. P., Ba, J. (2015). Adam: A Method for Stochastic Optimization. *ICLR*. https://arxiv.org/abs/1412.6980
19. Deng, J., Dong, W., Socher, R., Li, L.-J., Li, K., Fei-Fei, L. (2009). ImageNet: A Large-Scale Hierarchical Image Database. *CVPR*.
20. Abadi, M. et al. (2016). TensorFlow: A System for Large-Scale Machine Learning. *OSDI*. https://www.tensorflow.org
21. Chollet, F. et al. (2015). Keras. https://keras.io. Trọng số ImageNet của VGG16 lấy từ Keras Applications: https://keras.io/api/applications/
22. van der Walt, S. et al. (2014). scikit-image: Image Processing in Python. *PeerJ*, 2, e453.
23. Zauner, C. (2010). *Implementation and Benchmarking of Perceptual Image Hash Functions*. Luận văn thạc sĩ, Upper Austria University of Applied Sciences, Hagenberg.
24. Buchner, J. Thư viện ImageHash. https://github.com/JohannesBuchner/imagehash
25. Efron, B. (1979). Bootstrap Methods: Another Look at the Jackknife. *The Annals of Statistics*, 7(1), 1-26.
26. Bradski, G. (2000). The OpenCV Library. *Dr. Dobb's Journal of Software Tools*. https://opencv.org
27. Hunter, J. D. (2007). Matplotlib: A 2D Graphics Environment. *Computing in Science & Engineering*, 9(3), 90-95.
28. Abid, A., Abdalla, A., Abid, A., Khan, D., Alfozan, A., Zou, J. (2019). Gradio: Hassle-Free Sharing and Testing of ML Models in the Wild. *arXiv:1906.02569*. https://www.gradio.app
29. Selvaraju, R. R., Cogswell, M., Das, A., Vedantam, R., Parikh, D., Batra, D. (2017). Grad-CAM: Visual Explanations from Deep Networks via Gradient-Based Localization. *ICCV*. https://arxiv.org/abs/1610.02391
30. Harris, C. R. et al. (2020). Array Programming with NumPy. *Nature*, 585, 357-362.
31. Roberts, L. G. (1963). *Machine Perception of Three-Dimensional Solids*. Luận án tiến sĩ, Department of Electrical Engineering, Massachusetts Institute of Technology. https://dspace.mit.edu/handle/1721.1/11589
32. Prewitt, J. M. S. (1970). Object Enhancement and Extraction. Trong Lipkin, B. S., Rosenfeld, A. (chủ biên), *Picture Processing and Psychopictorics*. New York: Academic Press. (Nhóm chưa xác minh được số trang của chương từ nguồn chính nên không ghi.)
33. Sobel, I., Feldman, G. (1968). A 3×3 Isotropic Gradient Operator for Image Processing. Bài trình bày tại Stanford Artificial Intelligence Project (SAIL), không xuất bản chính thức. (Tên bài theo cách trích phổ biến ở các nguồn thứ cấp; nhóm chưa xem được bản gốc.)
34. Marr, D., Hildreth, E. (1980). Theory of Edge Detection. *Proceedings of the Royal Society of London. Series B, Biological Sciences*, 207(1167), 187-217. DOI: 10.1098/rspb.1980.0020.
35. Smith, A. R. (1978). Color Gamut Transform Pairs. *Proc. 5th Annual Conference on Computer Graphics and Interactive Techniques (SIGGRAPH '78)*, 12-19. DOI: 10.1145/800248.807361.
36. Arthur, D., Vassilvitskii, S. (2007). k-means++: The Advantages of Careful Seeding. *Proc. 18th Annual ACM-SIAM Symposium on Discrete Algorithms (SODA '07)*, 1027-1035.
37. Arandjelović, R., Zisserman, A. (2012). Three Things Everyone Should Know to Improve Object Retrieval. *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2911-2918. DOI: 10.1109/CVPR.2012.6248018.
38. Kohavi, R. (1995). A Study of Cross-Validation and Bootstrap for Accuracy Estimation and Model Selection. *Proc. 14th International Joint Conference on Artificial Intelligence (IJCAI-95)*, 1137-1144. https://ijcai.org/proceedings/1995/147
39. Sokolova, M., Lapalme, G. (2009). A Systematic Analysis of Performance Measures for Classification Tasks. *Information Processing & Management*, 45(4), 427-437. DOI: 10.1016/j.ipm.2009.03.002.
40. Spearman, C. (1904). The Proof and Measurement of Association between Two Things. *The American Journal of Psychology*, 15(1), 72-101. DOI: 10.2307/1412159.
41. Yosinski, J., Clune, J., Bengio, Y., Lipson, H. (2014). How Transferable Are Features in Deep Neural Networks? *Advances in Neural Information Processing Systems 27 (NIPS 2014)*, 3320-3328. https://arxiv.org/abs/1411.1792
42. Virtanen, P. et al. (2020). SciPy 1.0: Fundamental Algorithms for Scientific Computing in Python. *Nature Methods*, 17(3), 261-272. DOI: 10.1038/s41592-019-0686-2.
43. McKinney, W. (2010). Data Structures for Statistical Computing in Python. *Proc. 9th Python in Science Conference (SciPy 2010)*, 56-61. DOI: 10.25080/Majora-92bf1922-00a.
44. Ferdaus, M. H., Prito, R. H., Saykot, M. J. H., Shanta, S. S., Das, A. C., Akter, S., Islam, M. M., Hasan, M., Ali, S. (2024). *BananaImageBD: An Extensive Image Dataset of Common Bangladeshi Banana Varieties with Different Ripeness Levels* (Version 1) [Data set]. Mendeley Data. DOI: 10.17632/ptfscwtnyz.1. Giấy phép CC BY 4.0. https://data.mendeley.com/datasets/ptfscwtnyz/1
45. Polyak, B. T. (1964). Some Methods of Speeding up the Convergence of Iteration Methods. *USSR Computational Mathematics and Mathematical Physics*, 4(5), 1-17. DOI: 10.1016/0041-5553(64)90137-5.
46. Prechelt, L. (1998). Early Stopping – But When? Trong Orr, G. B., Müller, K.-R. (chủ biên), *Neural Networks: Tricks of the Trade*, LNCS 1524, 55-69. Springer. DOI: 10.1007/3-540-49430-8_3.
47. Bentley, J. L. (1975). Multidimensional Binary Search Trees Used for Associative Searching. *Communications of the ACM*, 18(9), 509-517. DOI: 10.1145/361002.361007.
48. Omohundro, S. M. (1989). *Five Balltree Construction Algorithms*. Technical Report TR-89-063, International Computer Science Institute, Berkeley.

### 7.2 Nguồn của dữ liệu, hình ảnh và những phần nhóm sử dụng lại

- **Dữ liệu:** toàn bộ ảnh chuối trong báo cáo, slide và chương trình demo lấy từ bộ BananaImageBD [1], giấy phép CC BY 4.0. Thông tin về cách thu thập dữ liệu lấy từ bài báo [13].
- **Hình và bảng:** các biểu đồ, sơ đồ và bảng số liệu trong báo cáo do code của nhóm sinh ra từ dữ liệu [1] (file gốc nằm trong `results/`). Ảnh chụp màn hình là giao diện chương trình demo của nhóm.
- **Mô hình huấn luyện sẵn:** VGG16 dùng trọng số ImageNet do Keras cung cấp [21]. Nhóm không tự thiết kế kiến trúc này, chỉ sử dụng lại theo cách mô tả ở mục 4.3.2.
- **Thư viện:** KNN, Logistic Regression, k-means, cross-validation dùng cài đặt của scikit-learn [12]. Các phép xử lý ảnh cơ bản và inpainting dùng OpenCV [26]. Giao diện demo dùng Gradio [28]. HOG, CCV, moment màu, vector cạnh, Grad-CAM, bộ kiểm tra khó và các thí nghiệm do nhóm tự cài đặt dựa trên mô tả trong bài giảng [2] và các bài báo gốc [4], [5], [6], [29].
- **Mẫu slide:** màu sắc và logo theo nhận diện của Trường Đại học Công nghệ Thông tin.
- **Công cụ dựng báo cáo và slide** (không đánh số vì không phải nguồn của nội dung): mẫu LaTeX báo cáo đồ án của Trường Đại học Công nghệ Thông tin, pandoc (chuyển Markdown sang LaTeX), TinyTeX (pdflatex), Beamer (slide LaTeX), python-docx và python-pptx (xuất bản Word và PowerPoint).

### 7.3 Công cụ và sự hỗ trợ khác trong quá trình thực hiện

**Khai báo sử dụng công cụ AI.** Nhóm có dùng hai công cụ AI hỗ trợ lập trình trong quá trình làm đồ án:

| Công cụ | Dùng vào việc gì |
|---|---|
| Claude Code (Anthropic), với các mô hình Claude Opus và Claude Fable | **Đề xuất** (nhóm duyệt rồi mới dùng): kế hoạch thực hiện và thứ tự công việc; thiết kế các lưới bổ sung (L4a-L4c, L5, L6, L9-L14) cùng quy tắc chọn cấu hình; dàn ý slide và kịch bản thuyết trình; danh sách câu hỏi dự trù. **Thực hiện theo yêu cầu của nhóm:** viết và tổ chức lại mã nguồn (gồm tổ chức mã theo người phụ trách, `src/params.py`, các bộ kiểm tra tự động trong `tests/`); chạy và theo dõi thí nghiệm; soạn bản nháp báo cáo, slide và kịch bản; rà soát chéo kết quả, slide, báo cáo và rà lỗi; tra cứu và đối chiếu thông tin trích dẫn của tài liệu tham khảo với nguồn chính (DOI, trang nhà xuất bản) |
| Codex CLI (OpenAI) | các việc lập trình nhỏ, rà soát chéo mã nguồn |

Bảng: Công cụ AI nhóm đã dùng

Cách nhóm kiểm soát phần do AI làm:

- Mọi số liệu trong báo cáo do code của nhóm sinh ra và lưu trong `results/` (CNN huấn luyện trên WSL2 với GPU, bước đánh giá cuối trên Windows CPU, mục 4.3.3); cấu hình máy ghi trong `results/environment*.txt`. AI không tự đặt ra số liệu: bảng trong báo cáo được chép tự động từ các file kết quả, và `tests/test_report.py` kiểm tra mọi số có 4 chữ số thập phân viết tay trong bài đều có trong file kết quả mà mục đó dẫn tới.
- Bộ kiểm tra `tests/test_equivalence.py` so kết quả của code với kết quả đã lưu, không phải huấn luyện lại.
- Tài liệu tham khảo do AI bổ sung được đối chiếu với nguồn chính; mục nào chưa xác minh được đầy đủ thì ghi rõ phần chưa xác minh (mục [32], [33]).
- Kế hoạch, thiết kế thí nghiệm và dàn ý do AI đề xuất là bản đề xuất: nhóm xem xét, sửa rồi mới dùng. Quy tắc chọn của hướng truyền thống được ghi lại trước khi chạy (`docs/ke-hoach-thuc-nghiem.md` mục 14); quy tắc chọn CNN và lưới bộ tối ưu đặt sau khi thấy số, ghi ở mục 4.6 và 5.7.4.

Nhóm đã đọc, chạy lại và kiểm tra code và kết quả, và chịu trách nhiệm về toàn bộ nội dung của báo cáo. Ý tưởng đề tài và phân công do nhóm quyết định; các đề xuất của AI về phương pháp và thí nghiệm được nhóm xem xét rồi mới dùng.

Người, tài liệu khác đã hỗ trợ nhóm (ngoài các mục trên): Không có.

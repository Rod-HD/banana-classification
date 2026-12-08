# Kịch bản thuyết trình đồ án CS231.R12: Nhận diện giống chuối từ ảnh

File này do `python -m src.reporting.slides.build` sinh ra, cùng danh sách slide với `slides/bao-cao-do-an.pdf` (không sửa tay). Lời nói ở trường `notes`, lý giải ở `why`, câu chuyển người ở `handoff` trong `src/reporting/slides/`; demo, cắt giờ, hỏi đáp ở `docs/kich-ban-phan-co-dinh.md`. Mọi số trong lời nói đọc từ `results/` và `src/params.py` lúc dựng.

Phần chính có 66 trang, tổng 1630 giây (khoảng 27.2 phút). Lời nói mỗi trang khoảng 3.5 tiếng mỗi giây, không quá số giây × 3.5 × 1.15 tiếng.

## 1. Phân công và thời lượng

| Phần | Người nói | Trang | Số trang | Giây | Phút |
|---|---|---|---|---|---|
| Phần chung | Hoàng Quốc Duy, Nguyễn Thái Duy, Nguyễn Anh Khoa | 1, 2, 4, 6, 7, 8, 10, 30, 32, 33, 34, 58, 59, 60, 61, 63, 64, 65, 66 | 19 | 470 | 7.8 |
| Phần riêng | Nguyễn Thái Duy | 11, 12, 13, 14, 15, 16, 17, 18, 35, 36, 37, 38, 39, 40 | 14 | 382 | 6.4 |
| Phần riêng | Hoàng Quốc Duy | 19, 20, 21, 22, 23, 24, 25, 41, 42, 43, 44, 45, 46, 47 | 14 | 391 | 6.5 |
| Phần riêng | Nguyễn Anh Khoa | 26, 27, 28, 29, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57 | 14 | 387 | 6.5 |

Lệch giữa ba phần riêng: 2.3% theo giây, 1.7% theo số tiếng (1339, 1362, 1359 tiếng; giới hạn 10%).
Tổng thời gian mỗi người nói: Hoàng Quốc Duy 608 s; Nguyễn Thái Duy 462 s; Nguyễn Anh Khoa 560 s.

## Mục lục theo người (mỗi người đọc riêng phần của mình)

- **Hoàng Quốc Duy:** [1](#trang-1), [2](#trang-2), [3](#trang-3), [4](#trang-4), [5](#trang-5), [6](#trang-6), [7](#trang-7), [8](#trang-8), [9](#trang-9), [10](#trang-10), [19](#trang-19), [20](#trang-20), [21](#trang-21), [22](#trang-22), [23](#trang-23), [24](#trang-24), [25](#trang-25), [30](#trang-30), [41](#trang-41), [42](#trang-42), [43](#trang-43), [44](#trang-44), [45](#trang-45), [46](#trang-46), [47](#trang-47), [62](#trang-62), [63](#trang-63), [64](#trang-64), [65](#trang-65), [66](#trang-66)
- **Nguyễn Thái Duy:** [11](#trang-11), [12](#trang-12), [13](#trang-13), [14](#trang-14), [15](#trang-15), [16](#trang-16), [17](#trang-17), [18](#trang-18), [31](#trang-31), [32](#trang-32), [33](#trang-33), [34](#trang-34), [35](#trang-35), [36](#trang-36), [37](#trang-37), [38](#trang-38), [39](#trang-39), [40](#trang-40)
- **Nguyễn Anh Khoa:** [26](#trang-26), [27](#trang-27), [28](#trang-28), [29](#trang-29), [48](#trang-48), [49](#trang-49), [50](#trang-50), [51](#trang-51), [52](#trang-52), [53](#trang-53), [54](#trang-54), [55](#trang-55), [56](#trang-56), [57](#trang-57), [58](#trang-58), [59](#trang-59), [60](#trang-60), [61](#trang-61)

## 2. Lời thuyết trình theo từng trang

<a id="trang-1"></a>
### Trang 1. Nhận diện giống chuối từ ảnh

*Người nói: Hoàng Quốc Duy (phần chung). 10 giây; lời nói 35 tiếng (giới hạn 40).*

Kính chào thầy và các bạn. Nhóm em gồm ba thành viên: Hoàng Quốc Duy, Nguyễn Thái Duy, Nguyễn Anh Khoa. Hôm nay nhóm em trình bày đồ án nhận diện giống chuối từ ảnh.

<a id="trang-2"></a>
### Trang 2. Nội dung báo cáo

*Người nói: Hoàng Quốc Duy (phần chung). 7 giây; lời nói 24 tiếng (giới hạn 28).*

Bài trình bày gồm năm phần: lý do chọn đề tài, bài toán, các phương pháp, thực nghiệm, rồi nhận xét và kết luận.

<a id="trang-3"></a>
### Trang 3. Tiêu đề phần: Lý do, cơ sở thực hiện đề tài

*Người nói: Hoàng Quốc Duy. Lướt qua, 0 giây.*

<a id="trang-4"></a>
### Trang 4. Lý do chọn đề tài

*Người nói: Hoàng Quốc Duy (phần chung). 25 giây; lời nói 89 tiếng (giới hạn 100).*

Nhóm em chọn đề tài vì hai lý do. Thứ nhất là nhu cầu thực tế: các giống chuối khác nhau về giá và cách dùng, nhưng người mua thường chỉ nhận ra bằng kinh nghiệm. Thứ hai là có cơ sở để làm: bộ dữ liệu BananaImageBD công khai, kèm bài báo để đối chiếu. Bài toán cũng vừa với môn học: bốn giống khác nhau cả về màu lẫn hình dạng, nên so được đặc trưng màu, đặc trưng hình dạng và CNN trên cùng một bài.

<a id="trang-5"></a>
### Trang 5. Tiêu đề phần: Phát biểu và minh họa bài toán

*Người nói: Hoàng Quốc Duy. Lướt qua, 0 giây.*

<a id="trang-6"></a>
### Trang 6. Phát biểu bài toán

*Người nói: Hoàng Quốc Duy (phần chung). 27 giây; lời nói 94 tiếng (giới hạn 108).*

Đây là bài toán phân loại ảnh tĩnh. Đầu vào khi học là tập D gồm N cặp ảnh và nhãn: mỗi ảnh là ảnh màu chụp đúng một quả chuối, nhãn là một trong bốn giống của tập L. Đầu ra là mô hình f. f không chỉ trả về tên giống mà trả về bốn xác suất không âm, cộng lại bằng một; nhãn dự đoán là lớp có xác suất lớn nhất. Khi dùng, người dùng đưa vào một ảnh, nhận lại tên giống và độ tin cậy của từng giống.

<a id="trang-7"></a>
### Trang 7. Phạm vi và giả định

*Người nói: Hoàng Quốc Duy (phần chung). 16 giây; lời nói 56 tiếng (giới hạn 64).*

Phạm vi theo đúng bộ dữ liệu: bốn giống, ảnh tĩnh, mỗi ảnh một quả trên nền trơn; không định vị quả, không phân loại độ chín. Đầu ra chỉ có bốn lớp, không có lớp khác, nên ảnh không phải chuối vẫn bị gán vào một trong bốn giống; đó là đúng theo phát biểu.

<a id="trang-8"></a>
### Trang 8. Minh họa bài toán

*Người nói: Hoàng Quốc Duy (phần chung). 10 giây; lời nói 36 tiếng (giới hạn 40).*

Hình minh họa phát biểu vừa nêu: ảnh đi vào mô hình, đi ra bốn xác suất, cột cao nhất là nhãn dự đoán. Số trong hình là đầu ra thật của mô hình a_lenet.

<a id="trang-9"></a>
### Trang 9. Tiêu đề phần: Phương pháp giải quyết

*Người nói: Hoàng Quốc Duy. Lướt qua, 0 giây.*

<a id="trang-10"></a>
### Trang 10. Tổng quan phương pháp

*Người nói: Hoàng Quốc Duy (phần chung). 30 giây; lời nói 104 tiếng (giới hạn 120).*

Nhóm em giải bài toán theo hai hướng. Hướng truyền thống: rút feature vector do mình thiết kế, như màu, cạnh hay HOG, rồi đưa vào KNN hoặc Logistic Regression. Hướng học sâu: CNN học từ đầu, hoặc dùng lại mạng đã học trên ImageNet. Mỗi phương pháp có một trang ý tưởng ngắn và một trang cấu hình nhóm em dùng. Các lựa chọn đều có thực nghiệm: lưới 1925 cấu hình truyền thống và 109 lần huấn luyện CNN.

**Chuyển người:** Bạn Nguyễn Thái Duy trình bày phần đầu: đặc trưng màu, toán tử cạnh, KNN và phân đoạn.

<a id="trang-11"></a>
### Trang 11. Đặc trưng màu: ý tưởng

*Người nói: Nguyễn Thái Duy (phần riêng). 22 giây; lời nói 76 tiếng (giới hạn 88).*

Phần của em gồm bốn mảng: màu, toán tử cạnh, KNN và phân đoạn. Đặc trưng màu là đếm: chia không gian màu thành các bin, rồi đếm tỉ lệ điểm ảnh rơi vào mỗi bin. CCV đếm thêm điểm ảnh của mỗi màu nằm trong vùng liền lớn hay nằm rời rạc. Xáo trộn các ô thì histogram không đổi, tức đặc trưng màu bỏ hẳn vị trí, và nó chứa cả màu của nền.

<a id="trang-12"></a>
### Trang 12. Đặc trưng màu: cách nhóm áp dụng

*Người nói: Nguyễn Thái Duy (phần riêng). 25 giây; lời nói 86 tiếng (giới hạn 100).*

Bảng là sáu đặc trưng màu nhóm em cài đặt, trên ảnh RGB thang 0 đến 255; kênh H của OpenCV chỉ tới 179. Histogram chia cho tổng, rồi z-score trước bộ phân lớp. Điểm khác bài giảng là nhóm em thêm histogram H-S, bỏ kênh độ sáng V. Số bin dò ở lưới L6, màu chủ đạo và CCV dò ở lưới L10; CCV cuối cùng dùng tám mức mỗi kênh, ngưỡng nửa phần trăm ảnh.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao Hist HSV dùng (8, 8, 8) bin?* Trả lời: L6 (số bin × bộ phân lớp): tốt nhất là Hist HSV (16×16×16 bin) + LogReg C=0.1, CV 0.9927 ± 0.0034, chênh +0.0013 so với 8 bin: chưa quá một độ lệch chuẩn, mà số chiều gấp 8 lần, nên giữ (8, 8, 8). Bảng: PL 97.
- *Nếu thầy hỏi: Vì sao thêm Hist H-S, bỏ kênh V?* Trả lời: M2: nhân kênh V với 0.6 thì Hist HSV + LogReg sụt mạnh, Hist H-S + LogReg gần như không sụt (bảng M2): bỏ V để bền khi ảnh đổi độ sáng. Bảng: PL 23.

<a id="trang-13"></a>
### Trang 13. Đặc trưng cạnh: ý tưởng

*Người nói: Nguyễn Thái Duy (phần riêng). 17 giây; lời nói 60 tiếng (giới hạn 68).*

Đặc trưng màu bỏ hẳn hình dạng; mảng thứ hai, toán tử cạnh, thì ngược lại. Roberts, Prewitt, Sobel xấp xỉ đạo hàm bậc một trên ảnh xám, Laplacian là đạo hàm bậc hai; độ lớn gradient sáng lên ở biên quả và vết thâm, như bốn ảnh trong hình. Đặc trưng này chỉ có hình dạng, không có màu.

<a id="trang-14"></a>
### Trang 14. Đặc trưng cạnh: cách nhóm áp dụng

*Người nói: Nguyễn Thái Duy (phần riêng). 26 giây; lời nói 90 tiếng (giới hạn 104).*

Nhóm em biến bản đồ cạnh thành vector: ảnh xám 256 nhân 256, giữ thang 0 đến 255; lọc bằng toán tử, rồi cộng độ lớn gradient theo từng hàng và từng cột, được 512 số, mô tả dáng quả; mỗi số ứng với một hàng hoặc một cột nên vector giữ một phần vị trí. Sau đó z-score từng chiều. Cả bốn toán tử đều vào lưới; thí nghiệm C1 cho thấy Roberts nhạy nhiễu hơn Prewitt và Sobel.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao chọn Roberts dù Roberts nhạy nhiễu (C1)?* Trả lời: Lưới L1 (KNN): Roberts 0.9550 ± 0.0147, Prewitt 0.9527 ± 0.0125, Sobel 0.9524 ± 0.0138: chênh nhỏ hơn độ lệch chuẩn, chưa đủ cơ sở phân biệt; chọn theo điểm CV cao nhất. C1 đo độ nhạy nhiễu khi thêm nhiễu Gauss vào ảnh chấm, ảnh gốc không có nhiễu đó. Bảng: PL 33.

<a id="trang-15"></a>
### Trang 15. KNN: ý tưởng

*Người nói: Nguyễn Thái Duy (phần riêng). 16 giây; lời nói 55 tiếng (giới hạn 64).*

Hai loại đặc trưng trên cần một bộ phân lớp; mảng thứ ba của em là KNN. KNN không học tham số: gặp ảnh mới thì tìm các ảnh train gần nhất và lấy nhãn theo bỏ phiếu. Bốn thứ phải chọn là số láng giềng, độ đo, cách chuẩn hóa và cách bỏ phiếu.

<a id="trang-16"></a>
### Trang 16. KNN: cách nhóm áp dụng

*Người nói: Nguyễn Thái Duy (phần riêng). 35 giây; lời nói 124 tiếng (giới hạn 140).*

Nhóm em không chọn sẵn k hay độ đo theo kinh nghiệm: mọi yếu tố đều vào lưới L1, chấm bằng cross-validation. Cột cuối là bốn thí nghiệm kiểm tra riêng từng yếu tố. P1: k bằng 1 cao nhất ở cả ba đặc trưng, hơn quy tắc k bằng số lớp cộng một. P2: không độ đo nào thắng ở mọi đặc trưng; trên vector đơn vị, Euclidean và cosine cho cùng láng giềng, nên bỏ cosine. P3: ưu tiên điểm gần chỉ nhỉnh hơn trong một độ lệch chuẩn. P4: cây tìm kiếm cho cùng kết quả nhưng chậm hơn, nên tìm trực tiếp. Ngoài bài giảng có khoảng cách Hellinger và hai cấu trúc cây.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao k nhỏ lại tốt, trái với nhận xét k nhỏ nhạy nhiễu?* Trả lời: Các lớp tách nhau rõ, và mỗi quả được chụp nhiều mặt, nên láng giềng gần nhất thường là ảnh khác của chính quả đó. Với quả chưa từng thấy, k tốt nhất có thể khác. Bảng: PL 48.
- *Nếu thầy hỏi: Cây tìm kiếm có bao giờ nhanh hơn?* Trả lời: P4 phụ: với đặc trưng 9 chiều và tập tham chiếu nhân bản tới 8400 điểm trở lên thì K-D Tree nhanh hơn brute; đặc trưng của nhóm có hàng trăm đến hàng nghìn chiều và chỉ 2100 ảnh, nên không có lợi. Bảng: PL 56.

<a id="trang-17"></a>
### Trang 17. Phân đoạn (tách nền): ý tưởng

*Người nói: Nguyễn Thái Duy (phần riêng). 18 giây; lời nói 62 tiếng (giới hạn 72).*

Mảng cuối là phân đoạn. Đặc trưng màu chứa cả màu nền, nên nhóm em cần tách quả khỏi nền: chọn một ngưỡng, điểm ảnh một phía là quả, phía kia là nền. Trên ảnh xám, vỏ vàng sáng gần bằng nền, nên cả ngưỡng cố định lẫn Otsu đều cắt mất một phần quả. Cột cuối là cách nhóm em dùng.

<a id="trang-18"></a>
### Trang 18. Phân đoạn: cách nhóm áp dụng

*Người nói: Nguyễn Thái Duy (phần riêng). 25 giây; lời nói 89 tiếng (giới hạn 100).*

Nhóm em dựa vào màu thay cho độ sáng. Màu nền là trung vị màu Lab trên viền ảnh, vì quả luôn nằm giữa. Khoảng cách màu tới màu nền cho một ảnh mới, quả sáng, nền tối; rồi dùng Otsu chọn ngưỡng. Ngoài bài giảng là bước hậu xử lý nhóm em thêm, để mask liền một khối. Mask này dùng cho S2 và lưới L5.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao Otsu trên khoảng cách màu mà không trên ảnh xám?* Trả lời: S1 (400 ảnh, không có nhãn mask): ít mảnh rời và ít lỗ thủng nhất trong 5 cách; ngưỡng trên ảnh xám cắt nhầm vỏ sáng màu thành nền. Bảng: PL 65.
- *Nếu thầy hỏi: Vì sao thêm hậu xử lý?* Trả lời: S1: sau hậu xử lý, mask còn đúng một mảnh và không còn lỗ thủng; mask liền là điều kiện để S2 tách được vùng quả và vùng nền. Bảng: PL 65.

**Chuyển người:** Tiếp theo, bạn Hoàng Quốc Duy trình bày HOG, Logistic Regression, ghép đặc trưng và cách nhóm chọn mô hình.

<a id="trang-19"></a>
### Trang 19. HOG: ý tưởng

*Người nói: Hoàng Quốc Duy (phần riêng). 23 giây; lời nói 80 tiếng (giới hạn 92).*

Phần của em gồm HOG, Logistic Regression, ghép đặc trưng, và cách nhóm đánh giá, chọn mô hình. Vector cạnh của bạn Thái Duy chỉ dùng độ lớn gradient; HOG dùng thêm hướng của cạnh, đếm theo từng ô rồi chuẩn hóa theo khối. Thí nghiệm C2: làm tối ảnh thì HOG có chuẩn hóa gần như không sụt; tăng sáng mạnh thì khoảng 69 phần trăm điểm ảnh bão hòa, cạnh mất đi, nên HOG vẫn sụt.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Chuẩn hóa khối giúp tới đâu?* Trả lời: C2, LogReg: làm tối (V×0.6) thì HOG có chuẩn hóa sụt 0.0041, bỏ chuẩn hóa sụt 0.0793. Tăng sáng (V×1.4) thì bản có chuẩn hóa sụt 0.2155: khoảng 69% điểm ảnh bão hòa, cạnh biến mất. Bảng: PL 36.
- *Nếu thầy hỏi: HOG có bền khi quả bị che không?* Trả lời: C4 (che 25% diện tích, LogReg): HOG sụt 0.1917, vector cạnh Sobel sụt 0.6169: histogram theo từng ô bền hơn tổng theo hàng, cột. Bảng: PL 43.

<a id="trang-20"></a>
### Trang 20. HOG: cách nhóm áp dụng

*Người nói: Hoàng Quốc Duy (phần riêng). 27 giây; lời nói 94 tiếng (giới hạn 108).*

Nhóm em giữ đúng tham số HOG của bài giảng: ảnh resize về 64 nhân 128, ô 8 nhân 8, 9 bin hướng không dấu, khối 2 nhân 2 ô, chuẩn hóa L2; vector có 3780 chiều. Nhóm em tự cài HOG để tắt được bước chuẩn hóa khối khi làm thí nghiệm; bản chia phiếu cứng trùng với scikit-image. Thí nghiệm C3 quét 12 bộ tham số: ô 16 kém ô 8 rõ, số bin và cỡ ảnh chỉ chênh rất nhỏ.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao 64 × 128, cell 8, 9 bin?* Trả lời: Tham số của bài giảng và bài báo gốc. C3 (LogReg C = 1): cell 16 kém cell 8 (0.9594 so với 0.9853); 6, 9, 12 bin đạt 0.9820, 0.9853, 0.9852; ảnh 128 × 128 đạt 0.9861 nhưng vector dài gấp 2.1 lần. L4c (tham số HOG × bộ phân lớp): tốt nhất là HOG 128×128, cell 8, 12 bin + LogReg C=0.01, CV 0.9871 ± 0.0045, chênh +0.0009: chưa quá một độ lệch chuẩn nên giữ. Bảng: PL 92.
- *Nếu thầy hỏi: Vì sao tự cài HOG?* Trả lời: Để thí nghiệm C2 bỏ được bước chuẩn hóa block. C3: phiếu cứng như skimage cho LogReg 0.9855, chia phiếu cho hai bin 0.9853: gần như nhau. Kiểm khớp skimage bằng python -m src.features.hog. Bảng: PL 40.

<a id="trang-21"></a>
### Trang 21. Logistic Regression: ý tưởng

*Người nói: Hoàng Quốc Duy (phần riêng). 18 giây; lời nói 62 tiếng (giới hạn 72).*

Logistic Regression đã học: biên tuyến tính, softmax ra xác suất; C lớn thì điều chuẩn yếu. Hình dùng hai đặc trưng thật của ảnh Bangla và Champa. Thí nghiệm P6: với moment màu chín chiều thì KNN tốt hơn, với histogram và HOG hàng nghìn chiều thì Logistic Regression tốt hơn, nên cả hai đều vào lưới chọn cấu hình.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: LogReg hay KNN, đo ở đâu?* Trả lời: P6 (KNN k = 5, LogReg C = 1): moment màu KNN 0.9716, LogReg 0.9079; HOG KNN 0.9462, LogReg 0.9853. P5 (HOG): LogReg dự đoán 0.0151 ms/ảnh, KNN 0.2764 ms/ảnh, nhưng huấn luyện lâu hơn (523.9 so với 82.4 ms). Vì vậy cả hai bộ phân lớp đều vào lưới L1 cho mọi đặc trưng. Bảng: PL 61.

<a id="trang-22"></a>
### Trang 22. Logistic Regression: cách nhóm áp dụng

*Người nói: Hoàng Quốc Duy (phần riêng). 26 giây; lời nói 91 tiếng (giới hạn 104).*

Logistic Regression của nhóm em chỉ dò một siêu tham số là C, 5 mức trong lưới L1. Đặc trưng được z-score trước, trên phần huấn luyện của mỗi fold. Nhóm em không cân bằng lại lớp; thí nghiệm I1 ở phần sau giải thích vì sao. Khi C tốt nhất nằm ở biên trên của lưới, lưới L4a mở rộng C để kiểm tra. Logistic Regression cho ra xác suất, nên xếp được ảnh sai theo độ tự tin; KNN k bằng 1 thì không.

<a id="trang-23"></a>
### Trang 23. Ghép đặc trưng: ý tưởng

*Người nói: Hoàng Quốc Duy (phần riêng). 24 giây; lời nói 84 tiếng (giới hạn 96).*

Mảng thứ ba là ghép đặc trưng. Histogram màu không biết vị trí, HOG không biết màu, nên nối hai vector lại thì chúng bù cho nhau. Điều cần chú ý là chuẩn hóa trước khi nối. Sau z-score, mỗi chiều đóng góp như nhau, nên HOG 3780 chiều lấn át histogram H-S 64 chiều: nối thẳng thì phần màu chỉ góp khoảng hai phần trăm khoảng cách. Chuẩn hóa từng phần thì mỗi phần góp một nửa.

<a id="trang-24"></a>
### Trang 24. Ghép đặc trưng: cách nhóm áp dụng

*Người nói: Hoàng Quốc Duy (phần riêng). 20 giây; lời nói 69 tiếng (giới hạn 80).*

Cách ghép nhóm em đề xuất là chuẩn hóa từng phần: z-score rồi chia mỗi phần cho căn bậc hai số chiều của nó, so với cách thường dùng là nối rồi z-score chung cả vector. Mỗi đặc trưng màu ghép với mỗi đặc trưng hình dạng, và cả hai cách ghép đều nằm trong lưới 1925 cấu hình, để số liệu quyết định.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao chuẩn hóa từng phần mà không z-score chung?* Trả lời: L1, mỗi cách dùng C tốt nhất của chính nó: từng phần tốt hơn ở 26/30 (KNN), 26/30 (LogReg) cặp. So ở cùng C thì đảo ngược (LogReg -0.0554) vì chia cho √d tương đương chia C cho d. Bảng: PL 4.
- *Nếu thầy hỏi: Ở bộ phân lớp cố định thì sao?* Trả lời: C5 (KNN k = 5, LogReg C = 1), Hist H-S + HOG: KNN 0.9772 so với 0.9476 của z-score chung; LogReg 0.9921 so với 0.9890. Bảng: PL 46.

<a id="trang-25"></a>
### Trang 25. Đánh giá và chọn mô hình: cách nhóm áp dụng

*Người nói: Hoàng Quốc Duy (phần riêng). 33 giây; lời nói 114 tiếng (giới hạn 132).*

Mảng cuối của em là cách nhóm đánh giá và chọn mô hình truyền thống. Mọi lựa chọn dùng 5-fold cross-validation trên train cộng val, chỉ số là macro-F1 kèm độ lệch chuẩn qua các fold. Trong lưới L1, mỗi họ đặc trưng lấy cấu hình có CV cao nhất. Với các lưới bổ sung, nhóm em ghi quy tắc trước khi chạy: chỉ thay khi hơn quá một độ lệch chuẩn. Tập test không dùng để chọn; thí nghiệm L3 và test ba seed của CNN chỉ để báo cáo.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao phải ghi quy tắc trước khi chạy?* Trả lời: Nếu đặt quy tắc sau khi thấy số thì việc chọn phụ thuộc vào chính kết quả; ghi trước thì mọi lưới bổ sung đều theo cùng một ngưỡng, kể cả khi kết quả sát ngưỡng như L10. Bảng: PL 101.

**Chuyển người:** Phần phương pháp cuối là LeNet và VGG16, do bạn Nguyễn Anh Khoa trình bày.

<a id="trang-26"></a>
### Trang 26. LeNet: ý tưởng

*Người nói: Nguyễn Anh Khoa (phần riêng). 13 giây; lời nói 46 tiếng (giới hạn 52).*

LeNet là mạng tích chập nhỏ đã học trên lớp: các lớp tích chập và gộp xen kẽ để rút đặc trưng, cuối cùng là các lớp kết nối đầy đủ để phân lớp. Nhóm em huấn luyện từ đầu, trọng số khởi tạo ngẫu nhiên.

<a id="trang-27"></a>
### Trang 27. LeNet: cách nhóm áp dụng

*Người nói: Nguyễn Anh Khoa (phần riêng). 16 giây; lời nói 55 tiếng (giới hạn 64).*

a_lenet theo LeNet-5 của bài giảng, dùng ReLU và max pooling, đổi đầu vào thành ảnh màu và lớp ra thành bốn lớp. Biến thể chốt nhận ảnh 128, huấn luyện bằng SGD (momentum 0.9), learning rate 1e-3, lô 16, dừng sớm theo macro-F1 val.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: LeNet bài giảng nhận ảnh xám 32 × 32, sao nhóm dùng ảnh màu?* Trả lời: Màu là đặc trưng mạnh của bài toán. Chưa có thực nghiệm huấn luyện trên ảnh xám.

<a id="trang-28"></a>
### Trang 28. Transfer learning với VGG16: ý tưởng

*Người nói: Nguyễn Anh Khoa (phần riêng). 21 giây; lời nói 72 tiếng (giới hạn 84).*

Transfer learning đã học trên lớp. Thay vì học từ đầu, nhóm em lấy phần thân của VGG16 đã học trên ImageNet, dùng nó làm bộ rút đặc trưng và đóng băng, tức không cập nhật trọng số. Chỉ phần đầu mới cho bốn giống chuối được học. Nhờ vậy mô hình cần ít dữ liệu hơn nhiều, điều quan trọng với bộ dữ liệu nhỏ như của nhóm em.

<a id="trang-29"></a>
### Trang 29. VGG16: cách nhóm áp dụng

*Người nói: Nguyễn Anh Khoa (phần riêng). 37 giây; lời nói 129 tiếng (giới hạn 148).*

VGG16 nhận ảnh 224 nhân 224, thang 0 đến 255. Nhóm em trừ trung bình ImageNet của từng kênh và không chia 255, vì trọng số gốc được học với ảnh xử lý đúng như vậy; đưa ảnh khác thang vào thì thân mạng nhận phân bố khác lúc học. Trọng số gốc học trên ảnh BGR nên nhóm em đảo trục kênh của lớp tích chập đầu. Phần đầu mới giống ví dụ bài giảng: Flatten, hai lớp Dense rồi Softmax bốn lớp, khoảng 26 triệu tham số được học. Thân đóng băng nên đặc trưng chỉ cần tính một lần rồi lưu lại.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao trừ trung bình mà không chia 255?* Trả lời: Trọng số ImageNet của VGG16 được học với ảnh đã trừ trung bình kiểu caffe; đưa ảnh khác thang thì thân mạng nhận phân bố khác lúc học.
- *Nếu thầy hỏi: Vì sao tính đặc trưng thân một lần?* Trả lời: Thân đóng băng nên đặc trưng không đổi giữa các epoch, chạy lại thân mỗi epoch là thừa.

**Chuyển người:** Bạn Hoàng Quốc Duy tóm tắt điểm khác biệt giữa các phương pháp.

<a id="trang-30"></a>
### Trang 30. Điểm khác biệt giữa các phương pháp

*Người nói: Hoàng Quốc Duy (phần chung). 26 giây; lời nói 91 tiếng (giới hạn 104).*

Em tóm tắt chỗ khác nhau giữa các phương pháp theo ba câu hỏi. Một, đặc trưng do người thiết kế hay do mạng tự học. Hai, đặc trưng bỏ vị trí như histogram màu, hay giữ vị trí như HOG và CNN. Ba, phải học bao nhiêu từ ảnh chuối: hướng truyền thống và VGG16 đóng băng chỉ học phần cuối, còn LeNet học mọi trọng số nên cần nhiều dữ liệu nhất.

**Chuyển người:** Mời bạn Nguyễn Thái Duy trình bày dataset, độ đo và phần thực nghiệm đầu.

<a id="trang-31"></a>
### Trang 31. Tiêu đề phần: Thực nghiệm

*Người nói: Nguyễn Thái Duy. Lướt qua, 0 giây.*

<a id="trang-32"></a>
### Trang 32. 4.1 Dataset: nguồn ảnh, phiên bản, rò rỉ

*Người nói: Nguyễn Thái Duy (phần chung). 33 giây; lời nói 116 tiếng (giới hạn 132).*

Nhóm em dùng bộ dữ liệu có sẵn BananaImageBD, phiên bản 2 trên Mendeley Data, không tự thu thập ảnh. Tổng cộng 2471 ảnh gốc của bốn giống, lệch lớp: Champa Kola nhiều nhất, gấp 2.2 lần Bangla Kola; vì vậy nhóm em dùng macro-F1. Hai thí nghiệm về dữ liệu: D2 thêm các ảnh chỉ có ở phiên bản 1 vào phần huấn luyện, không thấy cải thiện, nên dùng phiên bản 2. D1 cho thấy nếu tăng cường ảnh rồi mới chia, bản sao của ảnh test nằm trong train và độ chính xác bị thổi phồng, nên nhóm em không dùng bản Augmented có sẵn.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao dùng Version 2 mà không Version 1?* Trả lời: D2: thêm 41 ảnh chỉ có ở Version 1 (đều là Champa Kola) vào phần huấn luyện của 4 cấu hình truyền thống đã chốt, macro-F1 5-fold CV đổi từ -0.0019 đến 0.0000, trong khi độ lệch chuẩn giữa các fold từ 0.0020 đến 0.0147; Version 2 là bản tác giả cập nhật sau. Bảng: PL 2.
- *Nếu thầy hỏi: Vì sao không dùng bản Augmented có sẵn?* Trả lời: D1: tăng cường rồi mới chia thì bản sao của ảnh test nằm trong train; Hist HSV + KNN đạt accuracy 0.9992 thay vì 0.9776 khi chia trước (thổi phồng 0.0216, hiệu của hai số đã làm tròn). Bảng: PL 18.

<a id="trang-33"></a>
### Trang 33. 4.1 Dataset: chia train / val / test

*Người nói: Nguyễn Thái Duy (phần chung). 22 giây; lời nói 77 tiếng (giới hạn 88).*

Nhóm em chia dữ liệu đúng một lần rồi giữ cố định: 70 phần trăm train, 15 phần trăm val, 15 phần trăm test, phân tầng theo lớp. Hướng truyền thống chọn cấu hình bằng cross-validation năm fold trên train cộng val. CNN học trên train và chọn trên val, vì huấn luyện mỗi cấu hình CNN năm lần quá tốn thời gian. Tập test chỉ dùng để chấm cấu hình đã chọn.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao chọn theo CV mà không theo điểm test?* Trả lời: L3 chấm thêm cả 1925 cấu hình trên test chỉ để kiểm chứng: trong từng họ đặc trưng đơn, chọn theo test lạc quan hơn chọn theo CV (màu +0.0035, cạnh +0.0090, HOG +0.0035), còn cấu hình ghép chọn theo CV đạt 1.0000 trên test. Bảng: PL 12.
- *Nếu thầy hỏi: Vì sao 70/15/15 và 5 fold?* Trả lời: Tỉ lệ và seed đặt ở src/params.py (SPLIT, SEED, N_FOLDS). Val 371 ảnh đủ để chọn cấu hình CNN; 5 fold cho độ lệch chuẩn giữa các fold làm thước đo "chưa đủ cơ sở phân biệt".

<a id="trang-34"></a>
### Trang 34. 4.2 Độ đo đánh giá

*Người nói: Nguyễn Thái Duy (phần chung). 25 giây; lời nói 88 tiếng (giới hạn 100).*

Các độ đo này đã học nên em không nhắc lại. Nhóm em lấy macro-F1 làm chỉ số chính vì dữ liệu lệch lớp: bộ phân lớp chỉ đoán lớp đông nhất có accuracy 0.4024, nhưng macro-F1 chỉ 0.1435. Nhóm em thêm khoảng tin cậy 95 phần trăm bằng bootstrap: lấy mẫu lại ảnh test hai nghìn lần, để biết chênh lệch có vượt sai số lấy mẫu không; đây là phần ngoài bài giảng.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Macro-F1 khác accuracy ở đâu?* Trả lời: I1: bộ phân lớp luôn đoán lớp đông nhất có accuracy 0.4024 nhưng macro-F1 chỉ 0.1435. Ví dụ đọc ma trận nhầm lẫn: PL 1. Bảng: PL 1.

<a id="trang-35"></a>
### Trang 35. 4.3 Màu và cạnh: chọn cấu hình trên dev (L1)

*Người nói: Nguyễn Thái Duy (phần riêng). 32 giây; lời nói 113 tiếng (giới hạn 128).*

Sang phần thực nghiệm của em. Bảng là lưới L1 cho họ màu và họ cạnh: mỗi ô là cấu hình tốt nhất của một cặp đặc trưng và bộ phân lớp, lấy trong 380 cấu hình, chấm bằng cross-validation trên train cộng val. Với màu, KNN thắng ở đặc trưng ít chiều, còn tốt nhất là histogram HSV với Logistic Regression, đạt 0.9913. Với cạnh, KNN thắng rõ, Roberts đứng đầu với 0.9550; nhưng Roberts, Prewitt, Sobel chênh nhỏ hơn độ lệch chuẩn, nên em không nói Roberts tốt hơn, nó chỉ có điểm CV cao nhất. Laplacian thấp nhất.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao KNN dùng k = 1?* Trả lời: L1, so từng cặp cấu hình chỉ khác k: k = 3, 5, 7, 9 kém k = 1 ở 89.8% đến 97.5% số cặp. Điều kiện: mỗi quả chụp nhiều mặt nên láng giềng gần nhất thường là ảnh khác của chính quả đó. Bảng: PL 3.
- *Nếu thầy hỏi: Vì sao Manhattan trên z-score?* Trả lời: Manhattan hơn Euclidean (cùng z-score) ở 92.1% số cặp, trung bình +0.0230; riêng Cạnh Roberts với KNN: 0.9116 lên 0.9550; z-score hơn vector đơn vị ở 85.5% số cặp. Bảng: PL 3.
- *Nếu thầy hỏi: Vì sao ưu tiên điểm gần?* Trả lời: Hơn bình chọn số đông ở 78.1% số cặp, kém ở 1.5% (k = 1 thì hai cách trùng nhau). Bảng: PL 3.

<a id="trang-36"></a>
### Trang 36. 4.3 Đặc trưng màu: lưới bổ sung L6, L10 và quyết định thay

*Người nói: Nguyễn Thái Duy (phần riêng). 34 giây; lời nói 120 tiếng (giới hạn 136).*

L1 chỉ thử một bộ tham số mỗi đặc trưng màu, nên em chạy thêm L6 dò số bin, và L10 dò màu chủ đạo và CCV. Quy tắc ghi trước khi chạy: chỉ thay khi hơn quá một độ lệch chuẩn CV. L6 hơn chưa tới một độ lệch chuẩn, nên giữ tám bin. L10 cho CCV tám mức hơn +0.0054, trong khi độ lệch chuẩn là 0.0051: chỉ vượt ngưỡng 0.0003. Đây là quyết định sát ngưỡng; hai cấu hình này tính trên WSL và trên Windows cho cùng số. Nhóm em theo quy tắc và thay sang CCV.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: M5 nói CCV không tốt hơn histogram, sao giờ lại chọn CCV?* Trả lời: M5 chỉ thử CCV 64 màu với bộ phân lớp cố định; L10 dò mức lượng tử và ngưỡng, CCV 512 màu mới vượt Hist HSV. Kết luận của M5 đúng ở mức 64 màu. Bảng: PL 101.
- *Nếu thầy hỏi: Sao không bỏ quy tắc khi thấy sát ngưỡng?* Trả lời: Quy tắc ghi trước khi chạy; đổi quy tắc sau khi thấy số là chọn theo kết quả. Nhóm em giữ quy tắc và nói rõ quyết định này mong manh. Bảng: PL 101.
- *Nếu thầy hỏi: Chạy trên máy khác thì số có đổi không?* Trả lời: Hai cấu hình của L10 tính trên WSL và trên Windows cho cùng số. Riêng vector cạnh + LogReg (C1, L1 họ cạnh) lệch giữa các lần chạy tới chữ số thập phân thứ ba; số của C1 và L1 họ cạnh tính trên WSL, bảng chốt cấu hình truyền thống tính trên Windows.

<a id="trang-37"></a>
### Trang 37. 4.3 Đặc trưng màu: đánh giá trên test và phân tích lỗi

*Người nói: Nguyễn Thái Duy (phần riêng). 28 giây; lời nói 97 tiếng (giới hạn 112).*

Học lại cấu hình CCV trên train cộng val rồi chấm test: đúng 370 trên 371 ảnh, macro-F1 0.9965. Ảnh sai duy nhất là một ảnh Sagor bị đoán thành Bangla, xác suất 0.8840: vỏ vàng ngả xanh, nhiều đốm nâu nhỏ, một vết thâm ở đầu quả, nền xám sáng. Mô hình khá chắc mà vẫn sai, vì CCV không biết dáng quả. Năm mô hình còn lại đều đoán đúng ảnh này: thông tin hình dạng bù được chỗ màu thiếu.

<a id="trang-38"></a>
### Trang 38. 4.3 Đặc trưng cạnh: đánh giá trên test và phân tích lỗi

*Người nói: Nguyễn Thái Duy (phần riêng). 36 giây; lời nói 126 tiếng (giới hạn 144).*

Vector cạnh đúng 359 trên 371 ảnh test, macro-F1 0.9641, cùng thứ tự với CV. Nó sai 12 ảnh, nhiều nhất trong bốn mô hình truyền thống, và 9 ảnh trong đó là Sagor Kola bị đoán thành Bangla hoặc Champa. Vector cạnh chỉ có dáng quả; khi quả Sagor có dáng gần quả Bangla hay Champa thì nó không còn gì để phân biệt. KNN k bằng 1 không có xác suất để xếp lỗi; đủ mọi ảnh sai có ở phụ lục. Vì vậy vector cạnh không nên dùng một mình; ở phần ghép đặc trưng, bạn Quốc Duy sẽ cho thấy ghép màu với HOG tốt hơn ghép màu với vector cạnh.

<a id="trang-39"></a>
### Trang 39. 4.3 Phân đoạn: so các cách tách nền (S1)

*Người nói: Nguyễn Thái Duy (phần riêng). 25 giây; lời nói 89 tiếng (giới hạn 100).*

Thí nghiệm S1 so các cách tách nền trên bốn trăm ảnh. Không có nhãn mask, nên em đo số mảnh rời và tỉ lệ lỗ thủng. Ngưỡng cố định và ngưỡng thích nghi cho mask vụn, mười mấy mảnh mỗi ảnh. Otsu trên khoảng cách màu tới nền ít mảnh và ít lỗ thủng nhất trong năm cách, ngang k-means về số mảnh. Thêm hậu xử lý thì mask còn đúng một mảnh, không lỗ thủng; đây là mask dùng cho S2 và L5.

<a id="trang-40"></a>
### Trang 40. 4.3 Phân đoạn: mô hình nhìn quả hay nhìn nền? (S2, L5)

*Người nói: Nguyễn Thái Duy (phần riêng). 43 giây; lời nói 152 tiếng (giới hạn 173).*

Em tự thiết kế thí nghiệm S2 để xem mô hình nhìn quả hay nhìn nền: giữ cấu hình, chỉ đổi vùng ảnh, dùng mask vừa nói. Ảnh chỉ nền xóa quả bằng inpainting Telea, ngoài bài giảng. S2 chạy trước L10, nên dòng màu là histogram HSV. Dòng này chỉ nhìn quả đạt 0.9639, chỉ nhìn nền vẫn đạt 0.9335. Với HOG và mô hình ghép, chỉ nhìn nền còn cao hơn chỉ nhìn quả: mỗi giống được chụp với nền và cỡ quả riêng, và mô hình học cả điều đó. Lưới L5 chọn lại cấu hình trên ảnh đã tách nền: CV không hơn, nhưng khi nền bị hoán đổi thì bền hơn nhiều.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Sao S2 dùng Hist HSV mà không dùng CCV đã chốt?* Trả lời: S2 chạy trước lưới L10, khi cấu hình màu còn là Hist HSV + LogReg; kết luận về thiên lệch nền không phụ thuộc đặc trưng màu cụ thể, vì HOG và mô hình ghép còn dựa vào nền nhiều hơn. Bảng: PL 67.
- *Nếu thầy hỏi: Tách nền rồi kết quả tăng hay giảm?* Trả lời: S2: chỉ vùng chuối thấp hơn toàn ảnh, vì mô hình đang dùng cả thông tin nền. L5 chọn lại đặc trưng và bộ phân lớp trên ảnh đã tách nền: tốt nhất CV 0.9945 ± 0.0016, vẫn thấp hơn 0.9964 ± 0.0031; cắt khung bao mà giữ nền chỉ đạt 0.1757 trên test nền hoán đổi. Bảng: PL 94.

**Chuyển người:** Phần thực nghiệm tiếp theo là HOG, ghép đặc trưng và cách chọn mô hình, do bạn Hoàng Quốc Duy trình bày.

<a id="trang-41"></a>
### Trang 41. 4.4 HOG: chọn cấu hình trên dev (L1)

*Người nói: Hoàng Quốc Duy (phần riêng). 31 giây; lời nói 109 tiếng (giới hạn 124).*

Sang phần thực nghiệm của em, bắt đầu với HOG. Lưới L1 cho HOG có 45 cấu hình. Với Logistic Regression, C bằng 0.1 cao nhất, đạt 0.9861, nhưng mọi mức C khác đều nằm trong một độ lệch chuẩn. KNN tốt nhất đạt 0.9831, kém chưa tới một độ lệch chuẩn. Nên em chỉ nói cấu hình này có CV cao nhất, chứ không nói nó tốt hơn hẳn. HOG cao hơn hẳn vector cạnh của bạn Thái Duy, vì nó giữ hướng của cạnh theo từng ô, còn vector cạnh chỉ cộng theo hàng và cột.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Có thử tham số HOG khác không?* Trả lời: L4c: tốt nhất HOG 128×128, cell 8, 12 bin + LogReg C=0.01, CV 0.9871 ± 0.0045, chênh +0.0009: trong một độ lệch chuẩn nên giữ tham số bài giảng. Bảng: PL 92.

<a id="trang-42"></a>
### Trang 42. 4.4 Ghép đặc trưng: chọn cấu hình trên dev

*Người nói: Hoàng Quốc Duy (phần riêng). 31 giây; lời nói 109 tiếng (giới hạn 124).*

Hình là điểm tốt nhất của từng cặp màu và hình dạng. Cột HOG đậm nhất: ghép với HOG tăng điểm ở cả 6 đặc trưng màu, còn ghép với vector cạnh chỉ giúp vài đặc trưng màu yếu. Cách ghép nhóm em đề xuất hơn z-score chung ở 26 trên 30 cặp với Logistic Regression. Phương án chọn là histogram H-S ghép HOG, Logistic Regression, đạt 0.9964, đứng đầu 1925 cấu hình. Có 8 cấu hình khác nằm trong một độ lệch chuẩn của nó, nên nhóm em không nói nó hơn hẳn các cấu hình đó.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao C = 100?* Trả lời: C hay gặp nhất của chuẩn hóa từng phần là C=100 (23/30) cặp, nằm ở biên trên của lưới, nên L4a mở rộng C tới 10000. Với cấu hình đã chốt: C = 100 đạt 0.9964 ± 0.0031, C = 1000 đạt 0.9940 ± 0.0045, C = 10000 đạt 0.9951 ± 0.0028; C lớn hơn không hơn, giữ C = 100. Bảng: PL 87.
- *Nếu thầy hỏi: Vì sao ghép với HOG mà không với vector cạnh?* Trả lời: Ghép với HOG tăng điểm ở 6/6 đặc trưng màu và luôn cao hơn ghép với vector cạnh (hình ma trận). Bảng: PL 6.

<a id="trang-43"></a>
### Trang 43. 4.4 Quy tắc 1 ĐLC: lưới bổ sung L4a, L4b, L4c

*Người nói: Hoàng Quốc Duy (phần riêng). 33 giây; lời nói 114 tiếng (giới hạn 132).*

Thực nghiệm tiếp theo là quy tắc chọn. Sau L1, em chạy thêm ba lưới: L4a mở rộng C, L4b ghép cả ba phần màu, cạnh và HOG, L4c dò lại tham số HOG. Quy tắc ghi trước khi chạy: chỉ thay khi hơn quá một độ lệch chuẩn. Chỉ L4c có cấu hình mới cao hơn, thêm 0.0009, nhỏ hơn nhiều so với độ lệch chuẩn, nên giữ tham số bài giảng. Tính trên mọi lưới bổ sung, quy tắc được áp 13 lần và chỉ thay đúng một lần, ở lưới L10 của bạn Thái Duy.

<a id="trang-44"></a>
### Trang 44. 4.4 I1: chọn cấu hình theo accuracy hay macro-F1

*Người nói: Hoàng Quốc Duy (phần riêng). 31 giây; lời nói 108 tiếng (giới hạn 124).*

Thí nghiệm I1 kiểm chỉ số dùng để chọn. Lớp đông nhất gấp khoảng 2.2 lần lớp ít nhất. Ở các mô hình thật, accuracy và macro-F1 gần bằng nhau, chấm xanh nằm sát đường chéo. Nhưng recall của lớp kém nhất, dấu x đỏ, có thể thấp hơn nhiều: HOG với KNN k bằng 31 có accuracy 0.8843 mà recall lớp Sagor chỉ 0.5516. Vì vậy nhóm em chọn bằng macro-F1, báo thêm recall thấp nhất; mức lệch này không làm hai chỉ số tách xa nên không cân bằng lại lớp.

<a id="trang-45"></a>
### Trang 45. 4.4 L3: chọn cấu hình theo CV hay theo test

*Người nói: Hoàng Quốc Duy (phần riêng). 29 giây; lời nói 103 tiếng (giới hạn 116).*

Thí nghiệm L3 hỏi: nếu chọn cấu hình theo chính tập test thì sao. Chọn theo test luôn cho điểm cao hơn hoặc bằng, nhưng phần cao hơn đó là lạc quan, không phải mô hình tốt hơn. Ở họ cạnh, mức lạc quan là 0.0090; ở nhóm ghép thì cấu hình chọn theo CV đã đạt test cao nhất. Tương quan hạng Spearman giữa CV và test thấp nhất ở họ màu, 0.7580. Vì vậy nhóm em chọn mọi thứ trên CV; test không dùng để chọn, L3 chỉ để báo cáo.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Sao không chọn luôn theo test cho cao?* Trả lời: Khi đó điểm test không còn là ước lượng cho ảnh mới: nó đã được dùng để chọn. Ở họ cạnh, 7 cấu hình có test cao hơn cấu hình chọn theo CV. Bảng: PL 12.

<a id="trang-46"></a>
### Trang 46. 4.4 HOG: đánh giá trên test và phân tích lỗi

*Người nói: Hoàng Quốc Duy (phần riêng). 27 giây; lời nói 93 tiếng (giới hạn 108).*

Trên test, HOG đúng 368 trên 371 ảnh, macro-F1 0.9899. Ảnh Sabri_Kola_5 bị đoán thành Sagor với xác suất 0.8957; đây là ảnh bị 4 trên 6 mô hình đoán sai, quả to và nhiều vết đen, không giống quả Sabri thường gặp. Hai lỗi còn lại là nhầm qua lại giữa Sagor và Bangla, cũng là cặp hay bị nhầm khi cộng lỗi của cả sáu mô hình, và cả hai đều có xác suất thấp.

<a id="trang-47"></a>
### Trang 47. 4.4 Ghép đặc trưng: đánh giá trên test và phân tích lỗi

*Người nói: Hoàng Quốc Duy (phần riêng). 38 giây; lời nói 132 tiếng (giới hạn 152).*

Cấu hình ghép đúng cả 371 ảnh test. Khoảng tin cậy bootstrap suy biến, vì mọi lần lấy mẫu lại đều cho 1, nên không đo được sai số. Vì không sai ảnh test nào, em xem ảnh sai out-of-fold của cross-validation: mỗi ảnh train cộng val được đoán bởi mô hình chưa từng thấy nó, và có 7 trên 2100 ảnh bị sai. Nhiều ảnh sai khác ảnh điển hình của lớp: một ảnh Champa có nền trắng gần như không bóng, hai ảnh có quả gần như đen toàn bộ. Nhầm nhiều nhất là Champa thành Sagor, 3 ảnh; lớp Sabri không bị sai ảnh nào.

**Chuyển người:** Bạn Nguyễn Anh Khoa trình bày thực nghiệm của CNN và câu hỏi quả hay nền.

<a id="trang-48"></a>
### Trang 48. 4.5 CNN: số tham số và lượng dữ liệu (N1, N2)

*Người nói: Nguyễn Anh Khoa (phần riêng). 31 giây; lời nói 110 tiếng (giới hạn 124).*

Số tham số của a_lenet em tính tay theo công thức từng lớp, khớp với Keras; gần hết nằm ở lớp kết nối đầy đủ đầu tiên. VGG16 có khoảng 41 triệu tham số nhưng chỉ khoảng 26 triệu được học. Bảng N2 dùng run cơ sở, một seed. Từ một phần tư lên toàn bộ tập train, a_lenet tăng từ 0.9230 lên 0.9678, a_vgg16 chỉ từ 0.9704 lên 0.9879: thân đã học trên ImageNet giúp VGG16 cần ít dữ liệu hơn.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao N2 không dùng biến thể chốt?* Trả lời: N2 dùng cấu hình cơ sở, một seed; mục đích là xem xu hướng theo lượng dữ liệu, không dùng để chọn cấu hình.

<a id="trang-49"></a>
### Trang 49. 4.5 CNN: chọn ảnh vào và learning rate (L11, L12)

*Người nói: Nguyễn Anh Khoa (phần riêng). 33 giây; lời nói 116 tiếng (giới hạn 132).*

Em chọn cấu hình CNN trên val, mỗi ô chạy ba seed, lấy ô có trung bình cao nhất. Em nói rõ: quy tắc này đặt sau khi đã xem kết quả lưới, nên lựa chọn CNN có thể lạc quan hơn một quy tắc ghi trước; đây là hạn chế. Với a_lenet, ảnh 128, learning rate 1e-3 cao nhất, nhưng ảnh 32 và 64 chỉ kém trong một độ lệch chuẩn, thực chất là ngang. Learning rate 1e-2 không ổn định. Với a_vgg16, learning rate 1e-3 ngang 1e-4. Hai ô chọn là điểm xuất phát cho lưới tiếp theo.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Quy tắc chọn CNN có ghi trước khi chạy không?* Trả lời: Không. Quy tắc chọn CNN (trung bình 3 seed cao nhất trên val) được đặt sau khi đã xem kết quả lưới, nên lựa chọn CNN có thể lạc quan hơn một quy tắc ghi trước; đây là hạn chế, báo cáo ghi rõ. Test không dùng để chọn.
- *Nếu thầy hỏi: Vì sao chạy 3 seed?* Trả lời: Một seed dao động mạnh: ảnh 128, lr 1e-2, seed 42 đạt 0.8839 nhưng seed 43, 44 chỉ đoán một lớp. Bảng: PL 103.

<a id="trang-50"></a>
### Trang 50. 4.5 LeNet: chọn bộ tối ưu và kích thước lô (L13)

*Người nói: Nguyễn Anh Khoa (phần riêng). 39 giây; lời nói 138 tiếng (giới hạn 156).*

Lưới thứ hai dò bộ tối ưu và kích thước lô. SGD dùng momentum 0.9, nằm ngoài bài giảng; đây là giá trị mặc định, nhóm em không dò. Mức learning rate 1e-1 không đưa vào lưới vì ở thử nghiệm sơ bộ với LeNet, nó không học được: đa số run chỉ đoán một lớp. Theo quy tắc, ô thắng là SGD learning rate 1e-3, lô 16, cao hơn ô L11 trên val. Nhưng trên test, trung bình ba seed của nó chỉ 0.9583, thấp hơn ô L11 với 0.9712. Đây là ví dụ thật: chọn theo val không bảo đảm tốt hơn trên test. Nhóm em vẫn giữ ô theo quy tắc, vì test không dùng để chọn.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Test kém hơn sao vẫn chọn ô này?* Trả lời: Test không được dùng để chọn. Nhóm giữ ô theo quy tắc và báo cáo thẳng rằng ô thắng trên val kém ô L11 trên test. Bảng: PL 105.

<a id="trang-51"></a>
### Trang 51. 4.5 VGG16: chọn bộ tối ưu và kích thước lô (L14)

*Người nói: Nguyễn Anh Khoa (phần riêng). 28 giây; lời nói 98 tiếng (giới hạn 112).*

Với VGG16, ô thắng là Adam, learning rate 1e-3, lô 16. Trung bình ba seed 0.9910 so với 0.9899 của ô gốc lô 32: hơn chỉ 0.0011, nhỏ hơn độ lệch chuẩn, nên em coi là ngang. SGD với learning rate 1e-2 không học được, và loss val thành NaN, nhưng chỉ ở lô 16. Nhóm em đoán do đặc trưng của VGG chưa được chuẩn hóa; đây chỉ là giả thuyết, chưa có thí nghiệm kiểm.

<a id="trang-52"></a>
### Trang 52. 4.5 CNN: đánh giá trên test

*Người nói: Nguyễn Anh Khoa (phần riêng). 31 giây; lời nói 110 tiếng (giới hạn 124).*

Trên test, a_vgg16 đúng 369 ảnh, a_lenet đúng 357 ảnh, trên 371 ảnh. Hai CNN chỉ học trên train; val chỉ để chọn cấu hình và dừng sớm, còn mô hình truyền thống học lại trên train và val. Dừng sớm nằm ngoài bài giảng: ngừng khi macro-F1 val không tăng sau một số epoch. Bảng là seed 42. Với a_vgg16, trung bình ba seed là 0.9879; seed 42 là seed cao nhất, nên số trên bảng hơi lạc quan. Với a_lenet, ba seed gần như bằng nhau.

<a id="trang-53"></a>
### Trang 53. 4.5 LeNet: phân tích lỗi

*Người nói: Nguyễn Anh Khoa (phần riêng). 24 giây; lời nói 84 tiếng (giới hạn 96).*

a_lenet sai 14 ảnh, nhiều nhất là cặp Sagor bị đoán thành Champa, và lỗi dồn vào lớp Sagor Kola. Có 9 ảnh sai với xác suất trên 0.8, tức mô hình sai mà vẫn tự tin. Trong sáu ảnh của hình, nhiều quả đã chín, vỏ đầy vết thâm đen, nên màu vỏ không còn đặc trưng cho giống; có ảnh Champa vỏ còn xanh, và một quả Bangla nhỏ, vàng tươi. Đủ mọi ảnh sai có ở phụ lục.

<a id="trang-54"></a>
### Trang 54. 4.5 VGG16: phân tích lỗi

*Người nói: Nguyễn Anh Khoa (phần riêng). 23 giây; lời nói 82 tiếng (giới hạn 92).*

VGG16 sai 2 ảnh, thuộc lớp Bangla, Sabri. Xác suất của lớp đoán sai từ 0.9988 đến 1.0000. Cả 2 ảnh cũng bị mô hình khác đoán sai, tức đây là ảnh khó với nhiều cách tiếp cận, không riêng CNN. Ảnh Sabri có quả to, vỏ nhiều mảng đen, không giống quả Sabri thường gặp; ảnh Bangla là quả nhỏ, vàng tươi, ít đốm, và LeNet cũng đoán nó thành Sabri.

<a id="trang-55"></a>
### Trang 55. 4.5 Đặc trưng thủ công so với embedding của CNN (N7, L9)

*Người nói: Nguyễn Anh Khoa (phần riêng). 26 giây; lời nói 92 tiếng (giới hạn 104).*

Em so feature vector thủ công với embedding của CNN, dùng KNN và Logistic Regression. Embedding VGG16 ImageNet, chưa học trên chuối, kém Hist H-S ghép HOG. Embedding của a_vgg16 sau khi học trên chuối cũng không hơn đặc trưng ghép. Lưới L9 thử embedding VGG16 với cả lưới bộ phân lớp, chấm bằng cross-validation: tốt nhất 0.9928, thấp hơn cấu hình đã chốt, nên giữ nguyên. Trên bộ dữ liệu này, đặc trưng thủ công đủ tốt.

<a id="trang-56"></a>
### Trang 56. 4.5 Độ bền khi ảnh bị biến đổi (N8)

*Người nói: Nguyễn Anh Khoa (phần riêng). 26 giây; lời nói 91 tiếng (giới hạn 104).*

Em biến đổi ảnh val rồi cho các mô hình đã học trên ảnh sạch chấm lại. Mỗi loại mô hình hỏng ở chỗ khác nhau. Thêm nhiễu mạnh, CNN gần như không đổi, còn mô hình ghép tụt rất sâu. Ảnh tối đi hoặc thành ảnh xám, đặc trưng màu sụp. Ngược lại, xáo trộn các mảnh 4 nhân 4 làm CNN sụp, trong khi CCV gần như không đổi vì histogram màu không giữ vị trí. Che một phần tư ảnh, a_lenet còn 0.4075.

<a id="trang-57"></a>
### Trang 57. 4.5 CNN dựa vào quả hay vào nền (S2CNN, Grad-CAM)

*Người nói: Nguyễn Anh Khoa (phần riêng). 39 giây; lời nói 136 tiếng (giới hạn 156).*

Câu hỏi cuối: CNN dựa vào quả hay vào nền. Em bỏ nền, hoặc xóa quả bằng inpainting Telea, một kỹ thuật ngoài bài giảng, trên mọi ảnh val rồi cho mô hình chấm lại. a_vgg16 chỉ nhìn nền vẫn đạt 0.8681, tức dựa nhiều vào nền; a_lenet chỉ đạt 0.2043. Grad-CAM nằm ngoài bài giảng: từ gradient ở lớp tích chập cuối, nó cho bản đồ nhiệt vùng ảnh ảnh hưởng lớn tới điểm của lớp dự đoán. Trên ảnh Sabri này, vùng đó của a_lenet nằm ở nền, quả gần như không sáng, và lấp quả vẫn đoán Sabri. Điều này chưa khớp với bảng; nhóm em chưa giải thích được, và một ảnh không đại diện cho cả tập.

<a id="trang-58"></a>
### Trang 58. 4.6 So sánh 6 mô hình trên test (371 ảnh)

*Người nói: Nguyễn Anh Khoa (phần chung). 33 giây; lời nói 114 tiếng (giới hạn 132).*

Bảng tổng hợp sáu mô hình trên cùng tập test. Mô hình truyền thống học lại trên train cộng val, còn CNN học trên train. Cấu hình histogram H-S ghép HOG với Logistic Regression đúng toàn bộ; khoảng tin cậy của nó suy biến vì không có ảnh sai. Khoảng tin cậy của đặc trưng màu, HOG, VGG16 đều chạm tới một, chồng lên cấu hình này, nên nhóm em không xếp hạng trong nhóm dẫn đầu; của vector cạnh, LeNet thì nằm hẳn dưới một. Dòng VGG16 là seed bốn mươi hai, cũng là seed cao nhất trong ba seed; trung bình ba seed thấp hơn một chút.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao macro-F1 là chỉ số chính?* Trả lời: Dữ liệu lệch lớp 2.2 lần; macro-F1 cho mỗi lớp trọng số như nhau (I1).
- *Nếu thầy hỏi: Cấu hình ghép đạt 1.0000 có phải hoàn hảo không?* Trả lời: Không: chỉ một mô hình (trad_fusion) đạt mức này, và chỉ đúng trên bộ dữ liệu này. Với 0/371 ảnh sai, KTC bootstrap suy biến; quy tắc 3/n cho cận trên 95% của tỉ lệ lỗi thật khoảng 0.8%. Trên bộ kiểm tra khó (trang sau) cấu hình này tụt mạnh khi hoán đổi nền.

<a id="trang-59"></a>
### Trang 59. 4.7 Bộ kiểm tra khó (nhánh G)

*Người nói: Nguyễn Anh Khoa (phần chung). 34 giây; lời nói 119 tiếng (giới hạn 136).*

Để kiểm tra mô hình có bền không, nhóm em chấm sáu mô hình đã chốt trên sáu phiên bản biến đổi của tập test: hoán đổi nền, làm tối, làm sáng, thêm nhiễu, xoay và che một phần. Điểm bền là độ đo nhóm em tự đặt: trung bình cộng macro-F1 trên sáu bộ đó. Không mô hình nào thấy ảnh biến đổi khi học. Nền hoán đổi tạo bằng inpainting Telea, ngoài bài giảng. Kết quả: cấu hình ghép đúng hết test nhưng tụt mạnh khi hoán đổi nền và khi thêm nhiễu; VGG16 có điểm bền cao nhất. Độ chính xác trên test sạch chưa nói được mô hình bền đến đâu.

<a id="trang-60"></a>
### Trang 60. 4.8 Thực nghiệm khác với tài liệu tham khảo

*Người nói: Nguyễn Anh Khoa (phần chung). 26 giây; lời nói 90 tiếng (giới hạn 104).*

Bài báo trên cùng bộ dữ liệu chia fold trên bản đã tăng cường, nên ảnh gốc và bản tăng cường của nó có thể nằm ở hai phía. Nhóm em chia trên ảnh gốc trước, và đo được mức thổi phồng nếu làm ngược lại. Nhóm em cũng kiểm tra mô hình nhìn quả hay nhìn nền, chấm trên bộ kiểm tra khó, và chọn cấu hình bằng lưới đầy đủ, với quy tắc chọn truyền thống ghi trước khi chạy và ba seed cho mỗi ô của CNN.

<a id="trang-61"></a>
### Trang 61. 4.9 Chương trình demo

*Người nói: Nguyễn Anh Khoa (phần chung). 80 giây; lời nói 228 tiếng (giới hạn 322).*

Nhóm em xin chạy chương trình demo, viết bằng Gradio; mô hình CNN là a_lenet, VGG16 không đưa vào vì tệp mô hình quá nặng. [Tab 1. Dự đoán: bấm ảnh ví dụ Sabri Kola, bấm Dự đoán.] Đây là một ảnh trong tập test. Chương trình trả về giống, kèm xác suất của bốn lớp và thời gian dự đoán trên máy này. [Tab 2. So sánh mô hình: bấm ảnh ví dụ Champa Kola, bấm Chạy tất cả mô hình.] Cùng một ảnh chạy qua a_lenet và mô hình truyền thống. [Tab 3. Giải thích (Grad-CAM): bấm ảnh ví dụ Sabri Kola, bấm Tạo bản đồ nhiệt.] Grad-CAM tô màu vùng ảnh ảnh hưởng lớn tới điểm của lớp dự đoán. Với a_lenet, vùng sáng nằm chủ yếu ở nền, quả gần như không sáng, như em đã nói ở phần CNN; nhóm em chưa giải thích được điều này. [Tab 6. Đánh giá theo metric: chọn LeNet, bấm Tính metric.] Tab này tính lại các độ đo trên toàn bộ tập test ngay trên máy. LeNet trong demo là biến thể đã chốt, ảnh 128: accuracy 0.9623, macro-F1 0.9583, sai 14 trên 371 ảnh, khớp bảng kết quả trên test. [Nếu còn thời gian: tab 4. Thử độ bền, mô hình mặc định a_lenet, ảnh Sabri Kola, chọn mẫu Nhiễu σ=10.] Với a_lenet, ảnh thêm nhiễu thì dự đoán vẫn không đổi. Trên bộ kiểm tra khó, nhiễu này chỉ làm macro-F1 của a_lenet giảm từ 0.9583 xuống 0.9546, còn cấu hình ghép tụt còn 0.1716.

**Chuyển người:** Bạn Hoàng Quốc Duy trình bày nhận xét và kết luận.

<a id="trang-62"></a>
### Trang 62. Tiêu đề phần: Nhận xét và kết luận

*Người nói: Hoàng Quốc Duy. Lướt qua, 0 giây.*

<a id="trang-63"></a>
### Trang 63. Nhận xét: ưu điểm và hạn chế

*Người nói: Hoàng Quốc Duy (phần chung). 31 giây; lời nói 108 tiếng (giới hạn 124).*

Về ưu điểm: cấu hình ghép truyền thống đúng toàn bộ tập test; mọi lựa chọn đều có thực nghiệm; và nhóm em đo được thiên lệch theo nền, độ bền và rò rỉ dữ liệu, những điều chỉ nhìn accuracy sẽ không thấy. Về hạn chế, lớn nhất là thiên lệch theo nền: chỉ nhìn vùng nền, cả mô hình truyền thống lẫn VGG16 vẫn đoán đúng phần lớn, nên kết quả tuyệt đối chỉ đúng trong bộ dữ liệu này. Thứ hai, ảnh cùng một quả có thể ở cả train và test. Thứ ba, tập test nhỏ và CNN chỉ có ba seed.

<a id="trang-64"></a>
### Trang 64. Kết luận

*Người nói: Hoàng Quốc Duy (phần chung). 24 giây; lời nói 83 tiếng (giới hạn 96).*

Nhóm em đã xây dựng được chương trình nhận diện bốn giống chuối, cấu hình truyền thống tốt nhất đúng toàn bộ tập test. Bài học thứ nhất: phương pháp tốt khi tính chất của nó khớp với dữ liệu; histogram không biết vị trí, HOG không biết màu, ghép hai thứ thì tốt nhất. Bài học thứ hai: cách đánh giá quan trọng không kém mô hình. Hướng tiếp theo là ảnh ở bối cảnh khác và chia dữ liệu theo quả.

<a id="trang-65"></a>
### Trang 65. Tài liệu tham khảo

*Người nói: Hoàng Quốc Duy (phần chung). 6 giây; lời nói 20 tiếng (giới hạn 24).*

Đây là tài liệu tham khảo, kèm khai báo dùng công cụ AI; chi tiết ở mục 7 báo cáo.

<a id="trang-66"></a>
### Trang 66. Cảm ơn thầy và các bạn đã lắng nghe

*Người nói: Hoàng Quốc Duy (phần chung). 5 giây; lời nói 19 tiếng (giới hạn 20).*

Nhóm em xin hết. Cảm ơn thầy và các bạn đã lắng nghe; nhóm em xin nhận câu hỏi.

## 3. Kịch bản demo (80 giây, trang 61)

Lời nói của demo nằm ở trang 61 phía trên (các chỉ dẫn thao tác trong ngoặc vuông). Mục này là phần chuẩn bị và cách xử lý khi bị yêu cầu chạy ảnh khác.

Demo có hai mô hình. `a_lenet` là biến thể đã chốt `a_lenet_s128_sgd1e-3_b16` (ảnh 128, xem `models/models.json`). `trad_best` chính là `trad_fusion`. `a_vgg16` không có trong demo vì quá nặng.

Chuẩn bị trước buổi báo cáo:

- Mở sẵn chương trình bằng `python app/app.py`, mở trình duyệt ở http://127.0.0.1:7860. Lần dự đoán đầu của mỗi mô hình mất vài giây để nạp, nên bấm thử một lần trước khi lên trình bày.
- Ở tab 6, bấm sẵn **Tính metric** một lần cho tập test để lần bấm trên lớp ra kết quả ngay.
- Chỉ dùng các ảnh ví dụ có sẵn trong demo, là những ảnh nhóm đã chạy thử và biết chắc kết quả.
- Ảnh ví dụ Sagor Kola (`Sagor_Kola_110`, ảnh test) bị `a_lenet` đoán thành Bangla Kola (một trong các ảnh sai ở trang 53). Kịch bản không dùng ảnh này; nếu bị yêu cầu chạy thì nói trước là mô hình sai ảnh này.
- Grad-CAM của `a_lenet` ở tab 3: ảnh Bangla, Sabri, Sagor sáng ở nền; ảnh Champa sáng ở quả. Demo Grad-CAM dùng ảnh Sabri (như ảnh chụp trong báo cáo).
- Ngưỡng nhắc "không chắc chắn" của demo: `app/core.py:38` (`LOW_CONF`). Đây là quy ước của demo, không rút ra từ thí nghiệm.

| Bước | Thao tác | Ý chính khi nói |
|---|---|---|
| 1 | Tab **1. Dự đoán**: ảnh ví dụ Sabri Kola, bấm **Dự đoán** | tên giống, xác suất bốn lớp, thời gian; mô hình `a_lenet` |
| 2 | Tab **2. So sánh mô hình**: ảnh ví dụ Champa Kola, bấm **Chạy tất cả mô hình** | hai mô hình (`a_lenet`, `trad_best`) cùng trả về Champa Kola |
| 3 | Tab **3. Giải thích (Grad-CAM)**: ảnh ví dụ Sabri Kola, bấm **Tạo bản đồ nhiệt** | vùng sáng là vùng ảnh ảnh hưởng lớn tới điểm của lớp dự đoán; với `a_lenet` vùng sáng nằm chủ yếu ở nền, quả gần như không sáng; nhóm chưa giải thích được. Không nói "mạng nhìn vào đâu" |
| 4 | Tab **6. Đánh giá theo metric**: chọn LeNet, bấm **Tính metric** | độ đo tính lại trên test, khớp bảng kết quả (macro-F1 0.9583); LeNet của demo là biến thể đã chốt, ảnh 128 |
| thêm | Tab **4. Thử độ bền**, mẫu "Nhiễu σ=10" (chỉ khi còn thời gian) | dùng `a_lenet`, là mô hình mặc định của tab 4; macro-F1 trên bộ kiểm tra khó 0.9546, so với 0.9583 trên test sạch |

Bước "thêm" chỉ nói về `a_lenet`. Không nói `trad_fusion` bền với nhiễu: trên bộ kiểm tra khó, nhiễu σ=10 làm `trad_fusion` còn 0.1716. Mẫu nhiễu của demo nằm ở `app/app.py:145` (`"Nhiễu σ=10"`).

**Khi thầy hoặc các bạn yêu cầu chạy một ảnh khác:**

1. Nói trước dự đoán của mình. Ảnh chuối thuộc 4 giống, một quả trên nền trơn: "Em dự đoán chương trình sẽ nhận đúng." Ảnh ngoài phạm vi (giống khác, quả khác, con vật, nải chuối, nền phức tạp): "Ảnh này nằm ngoài phạm vi bài toán. Chương trình vẫn chạy và sẽ trả về một trong bốn giống, vì đầu ra của bài toán chỉ có bốn lớp."
2. Chạy ảnh. Chương trình không báo lỗi với bất kỳ ảnh nào.
3. Khi được hỏi kết quả đúng hay sai với ảnh ngoài phạm vi: "Chương trình chạy đúng theo phát biểu bài toán: output là một trong bốn giống. Ảnh này không thuộc tập nhãn nên không có nhãn đúng để so. Muốn chương trình trả lời 'không phải bốn giống này' thì phải phát biểu lại bài toán với lớp thứ năm; phần đó nhóm em chưa làm và đã ghi trong hạn chế."
4. Không nói rằng ảnh ngoài phạm vi sẽ có xác suất thấp: mô hình chỉ chia xác suất cho 4 lớp, nên ảnh ngoài phạm vi vẫn có thể ra xác suất rất cao. Dòng nhắc "mô hình không chắc chắn" chỉ hiện khi xác suất cao nhất dưới ngưỡng `app/core.py:38` (`LOW_CONF`); ngưỡng này là quy ước của demo.
5. Không tự chọn ảnh khó để chạy. Chỉ chạy ảnh ngoài kịch bản khi được yêu cầu.

## 4. Nếu thiếu thời gian (bản rút)

Các trang dưới đây vẫn để trên màn hình, chỉ nói đúng câu ở cột cuối rồi chuyển trang; các trang khác nói như mục 2. Số giây còn lại theo phần và độ lệch giữa ba phần riêng tính ở dòng dưới bảng. Trang tài liệu tham khảo không rút (câu khai báo AI phải nói đủ).

| Trang | Nội dung | Người nói | Bình thường | Bản rút | Câu nói trong bản rút (số tiếng) |
|---|---|---|---|---|---|
| 2 | Nội dung báo cáo | Hoàng Quốc Duy | 7 s | 3 s | "Bài trình bày gồm năm phần như trên slide." (9 tiếng) |
| 7 | Phạm vi và giả định | Hoàng Quốc Duy | 16 s | 8 s | "Phạm vi theo đúng bộ dữ liệu: bốn giống, ảnh tĩnh, mỗi ảnh một quả trên nền trơn; không định vị quả, không phân loại độ chín." (27 tiếng) |
| 8 | Minh họa bài toán | Hoàng Quốc Duy | 10 s | 3 s | "Hình này minh họa phát biểu vừa nêu." (8 tiếng) |
| 10 | Tổng quan phương pháp | Hoàng Quốc Duy | 30 s | 18 s | "Nhóm em giải bài toán theo hai hướng. Hướng truyền thống: rút feature vector do mình thiết kế, như màu, cạnh hay HOG, rồi đưa vào KNN hoặc Logistic Regression. Hướng học sâu: CNN học từ đầu, hoặc dùng lại mạng đã học trên ImageNet. Mỗi phương pháp có một trang ý tưởng ngắn và một trang cấu hình nhóm em dùng." (62 tiếng) |
| 11 | Đặc trưng màu: ý tưởng | Nguyễn Thái Duy | 22 s | 6 s | "Đặc trưng màu đếm tỉ lệ điểm ảnh theo từng khoảng màu, bỏ vị trí và gồm cả màu nền." (20 tiếng) |
| 13 | Đặc trưng cạnh: ý tưởng | Nguyễn Thái Duy | 17 s | 5 s | "Toán tử cạnh cho độ lớn gradient trên ảnh xám: chỉ có hình dạng, không có màu." (17 tiếng) |
| 15 | KNN: ý tưởng | Nguyễn Thái Duy | 16 s | 4 s | "KNN không học tham số: ảnh mới lấy nhãn của các ảnh train gần nhất." (15 tiếng) |
| 17 | Phân đoạn (tách nền): ý tưởng | Nguyễn Thái Duy | 18 s | 6 s | "Phân đoạn bằng ngưỡng; trên ảnh xám, ngưỡng cắt mất một phần quả vì vỏ vàng sáng gần bằng nền." (20 tiếng) |
| 19 | HOG: ý tưởng | Hoàng Quốc Duy | 23 s | 6 s | "Phần của em gồm HOG, Logistic Regression, ghép đặc trưng và cách chọn mô hình; HOG đếm hướng gradient theo từng ô." (22 tiếng) |
| 21 | Logistic Regression: ý tưởng | Hoàng Quốc Duy | 18 s | 5 s | "Logistic Regression đã học: biên tuyến tính, softmax ra xác suất; C lớn thì điều chuẩn yếu." (17 tiếng) |
| 23 | Ghép đặc trưng: ý tưởng | Hoàng Quốc Duy | 24 s | 5 s | "Ghép đặc trưng thì phải chuẩn hóa trước khi nối, nếu không HOG nhiều chiều lấn át phần màu." (19 tiếng) |
| 26 | LeNet: ý tưởng | Nguyễn Anh Khoa | 13 s | 10 s | "LeNet là mạng tích chập nhỏ đã học trên lớp: các lớp tích chập và gộp xen kẽ để rút đặc trưng, cuối cùng là các lớp kết nối đầy đủ để phân lớp." (34 tiếng) |
| 28 | Transfer learning với VGG16: ý tưởng | Nguyễn Anh Khoa | 21 s | 5 s | "Transfer learning: dùng thân VGG16 đã học trên ImageNet, đóng băng, chỉ học phần đầu mới." (18 tiếng) |
| 48 | 4.5 CNN: số tham số và lượng dữ liệu (N1, N2) | Nguyễn Anh Khoa | 31 s | 8 s | "Số tham số của a_lenet em tính tay theo công thức từng lớp, khớp với Keras; gần hết nằm ở lớp kết nối đầy đủ đầu tiên." (28 tiếng) |
| 61 | 4.9 Chương trình demo | Nguyễn Anh Khoa | 80 s | 45 s | demo chỉ làm bước 1 (dự đoán) và bước 3 (Grad-CAM): "Nhóm em xin chạy chương trình demo, viết bằng Gradio; mô hình CNN là a_lenet, VGG16 không đưa vào vì tệp mô hình quá nặng. [Tab 1. Dự đoán: bấm ảnh ví dụ Sabri Kola, bấm Dự đoán.] Đây là một ảnh trong tập test. Chương trình trả về giống, kèm xác suất của bốn lớp và thời gian dự đoán trên máy này. [Tab 3. Giải thích (Grad-CAM): bấm ảnh ví dụ Sabri Kola, bấm Tạo bản đồ nhiệt.] Grad-CAM tô màu vùng ảnh ảnh hưởng lớn tới điểm của lớp dự đoán. Với a_lenet, vùng sáng nằm chủ yếu ở nền, quả gần như không sáng, như em đã nói ở phần CNN; nhóm em chưa giải thích được điều này." (99 tiếng) |

Còn lại theo phần: phần chung 404 s; Nguyễn Thái Duy 330 s; Hoàng Quốc Duy 342 s; Nguyễn Anh Khoa 345 s. Tổng 1421 s (khoảng 23.7 phút) so với 1630 s; ba phần riêng lệch 4.4%.

Không rút các trang sau, vì chúng ứng với mục chấm trong phiếu đánh giá hoặc là chỗ cho thấy mỗi lựa chọn đều có thực nghiệm: lý do (4), phát biểu bài toán (6), dataset (32), độ đo (34), các trang "chọn cấu hình" (35, 39, 41, 42, 49), thực nghiệm nhóm tự thiết kế về tách nền (40), lưới bộ tối ưu của CNN (50, 51), so sánh trên test (58), khác tài liệu tham khảo (60), kết luận (64).

Nếu còn trễ hơn nữa: ở các trang "ý tưởng" còn lại chỉ nói câu đầu; mục "Nếu thầy hỏi" để dành cho phần hỏi đáp.

## 5. Câu hỏi dự trù

Mỗi câu trả lời có con số (đọc từ `results/` lúc dựng file này) và **chỗ trong code** dạng `file:dòng`. Khi thầy bảo mở code, mở đúng dòng đó; tham số nằm ở `src/params.py`. Bảng số liệu ở các trang phụ lục ghi trong câu trả lời. Danh sách dài hơn: `docs/hoi-dap-bao-ve.md`.

Nguyên tắc khi trả lời: trả lời bằng số và chỉ vào bảng hoặc dòng code; câu nào chưa có thực nghiệm thì nói thật là chưa có và không đoán thêm; đã trả lời đúng thì giữ câu trả lời khi bị hỏi vặn lại, chỉ đổi khi người hỏi đưa ra số liệu hay lập luận mới.

### 5.1 Chung cho cả ba người (ai cũng phải trả lời được)

**C1. Bài toán này là phân loại hay phát hiện đối tượng? Ảnh có hai quả thì sao?**
Phân loại ảnh tĩnh: input là một ảnh chụp một quả chuối, output là một trong bốn giống kèm xác suất bốn lớp. Nhóm em không định vị quả, không có khung bao. Ảnh hai quả nằm ngoài giả định, chương trình vẫn trả về đúng một nhãn. Bốn nhãn: `src/config.py:15` (`CLASS_NAMES`).

**C2. Ảnh đưa vào mô hình đang ở thang 0-255 hay 0-1?**
Tùy thành phần; bảng dưới lấy từ dòng code làm việc đó (bảng gốc: `src/params.py:96` (`INPUT_SCALE`)). Trong hai CNN: chỉ LeNet chia 255, và việc chia nằm trong mô hình (`src/models/cnn/models.py:25` (`layers.Rescaling(1 / 255.0, name="rescale")(inp)`)). VGG16 nhận 0-255 rồi trừ trung bình ImageNet, không chia 255 (`src/models/cnn/models.py:47` (`layers.Normalization(mean=IMAGENET_MEAN_RGB`)).

| Thành phần | Thang giá trị | Nơi trong code |
|---|---|---|
| Ảnh đọc vào, mọi mô hình | RGB uint8 0-255, resize 256×256 (cv2.INTER_AREA) | `src/core/data.py:33` (`cv2.COLOR_BGR2RGB`); `src/core/data.py:35` (`interpolation=cv2.INTER_AREA`) |
| Histogram RGB/HSV/H-S | đếm trên 0-255 (H của OpenCV: 0-179), chia tổng = 1; trước bộ phân lớp: z-score | `src/features/color.py:24` (`[0, 180, 0, 256, 0, 256]`); `src/features/color.py:17` (`h / max(h.sum(), 1e-9)`); `src/models/traditional.py:30` (`[StandardScaler()]`) |
| Moment màu | H/179, S/255, V/255 → 0-1 | `src/features/color.py:42` (`1 / 179.0, 1 / 255.0, 1 / 255.0`) |
| Màu chủ đạo | RGB/255 → 0-1 | `src/features/color.py:54` (`astype(np.float32) / 255.0`) |
| Vector cạnh | ảnh xám 0-255, không chia; z-score trước bộ phân lớp | `src/features/edge.py:21` (`g = gray.astype(np.float32)`) |
| HOG | ảnh xám 0-255; chuẩn hóa L2 theo block nên không phụ thuộc thang | `src/features/hog.py:67` (`v = v / np.sqrt((v ** 2).sum(-1, keepdims=True)`) |
| a_lenet | 0-255 vào, lớp Rescaling(1/255) trong mô hình → 0-1 | `src/models/cnn/models.py:25` (`layers.Rescaling(1 / 255.0`) |
| a_vgg16 | 0-255, trừ trung bình ImageNet từng kênh, không chia 255 | `src/models/cnn/models.py:47` (`layers.Normalization(mean=IMAGENET_MEAN_RGB`); `src/params.py:58` (`IMAGENET_MEAN_RGB`) |

**C3. Tham số này đặt ở đâu? Seed bao nhiêu, chia tập thế nào, vì sao 70/15/15, vì sao 5 fold?**
Tham số chính ở `src/params.py`. Seed 42 (`src/params.py:13` (`SEED`)), tỉ lệ (0.7, 0.15, 0.15) (`src/params.py:15` (`SPLIT`)), phân tầng theo lớp; lệnh chia thật ở `src/experiments/chung/split_data.py:27` (`train_test_split(df, test_size=0.30`) (giá trị trong params là bản ghi lại, `test_params` kiểm hai chỗ trùng nhau). Kết quả: train 1729 ảnh, val và test mỗi tập 371 ảnh. Val đủ lớn để chọn cấu hình CNN mà test vẫn đủ để chấm. 5 fold (`src/params.py:17` (`N_FOLDS`)) cho độ lệch chuẩn giữa các fold, dùng làm thước đo "chưa đủ cơ sở phân biệt"; mỗi fold vẫn đủ ảnh của cả bốn lớp.

**C4. Cross-validation làm thế nào?**
Hướng truyền thống: 5-fold phân tầng, xáo trộn với seed cố định, trên train + val (`src/core/cv.py:19` (`StratifiedKFold(n_splits, shuffle=True, random_state=seed)`)). Mỗi fold học lại cả bước chuẩn hóa lẫn bộ phân lớp, vì z-score nằm trong pipeline (`src/models/traditional.py:69` (`return make_pipeline(*steps)`)), nên trung bình và độ lệch chuẩn chỉ tính trên phần huấn luyện của fold đó. Điểm báo cáo là trung bình ± độ lệch chuẩn macro-F1 qua các fold (`src/core/cv.py:47` (`"macro_f1_std": float(np.std(f1["clean"]))`)). CNN không chạy CV (huấn luyện 5 lần mỗi cấu hình quá tốn thời gian): học trên train, chọn theo val, mỗi ô chạy 3 seed (`src/params.py:87` (`CNN_SEEDS`)).

**C5. Có rò rỉ tập test không?**
Test không dùng để chọn; L3 và test 3 seed chỉ để báo cáo. Truyền thống chọn bằng CV trên train + val. CNN chọn theo trung bình macro-F1 val của 3 seed (`src/experiments/chung/grid.py:425` (`def pick_cell`)); dừng sớm cũng theo val (`src/models/cnn/train.py:89` (`class F1Checkpoint`)). Test chấm cấu hình đã chọn (`src/experiments/chung/final_eval.py:121` (`bootstrap_ci`) tính khoảng tin cậy trên đó). Hai điều nhóm em tự khai. Một: L3 chấm cả 1925 cấu hình trên test, chỉ để đo mức lạc quan của cách chọn theo test (PL 12). Hai: các bảng L11-L14 có cột test của 3 seed, chỉ để báo cáo. Ngoài ra mỗi quả chụp nhiều mặt, nên ảnh cùng một quả có thể ở cả train lẫn test. Rò rỉ kiểu bản Augmented (tăng cường trước khi chia) thì nhóm em đã đo và tránh (PL 18).

**C6. Vì sao dùng macro-F1 làm chỉ số chính?**
Dữ liệu lệch lớp (Champa Kola 994 ảnh, Bangla Kola 444 ảnh). Bộ phân lớp luôn đoán lớp đông nhất có accuracy 0.4024 nhưng macro-F1 chỉ 0.1435. Macro-F1 là trung bình F1 của bốn lớp, mỗi lớp trọng số như nhau (`src/core/metrics.py:24` (`"macro_f1": float(f1_score(y_true, y_pred, average="macro"`)), nên lớp ít ảnh bị nhận kém sẽ lộ ra. Ví dụ đọc ma trận nhầm lẫn: PL 1.

**C7. Khoảng tin cậy bootstrap tính thế nào? Vì sao cần? (ngoài bài giảng, Efron)**
Lấy mẫu lại có hoàn lại 371 ảnh test 2000 lần (`src/params.py:74` (`BOOTSTRAP_N`)), mỗi lần tính macro-F1, lấy phân vị 2.5% và 97.5% làm khoảng tin cậy 95% (`src/experiments/chung/final_eval.py:121` (`def bootstrap_ci`); seed 42). Cần vì tập test nhỏ: hai mô hình chênh một hai ảnh có thể chỉ do ảnh nào rơi vào test. Hai quy ước nhóm tự đặt. Một: trên CV, chênh nhỏ hơn độ lệch chuẩn giữa các fold thì nói "chưa đủ cơ sở phân biệt". Hai: chỉ thay cấu hình đã chốt khi cấu hình mới hơn quá một độ lệch chuẩn, ghi trước khi chạy (`src/experiments/chung/grid.py:418` (`def keep_or_replace`)).

**Nếu thầy hỏi "điểm bền tính thế nào?"** (độ đo nhóm tự định nghĩa cho bộ kiểm tra khó, nhánh G): điểm bền là trung bình macro-F1 trên 6 phiên bản biến đổi của tập test. Sáu phép: nền hoán đổi (quả ghép lên nền của ảnh lớp khác), V × 0.6, V × 1.4, nhiễu Gauss σ=10, xoay +30°, che 25% (danh sách phép: `src/core/stress.py:12` (`STRESS = `); công thức: `src/experiments/chung/pipeline.py:108` (`"robust_score": float(np.mean(`)). Mỗi phép có trọng số như nhau. Đây là biến đổi tổng hợp, không thay được ảnh chụp thật ở bối cảnh khác. Điểm bền của `trad_fusion` là 0.7276, của `a_vgg16` là 0.8971.

**C8. Kết quả 1.0000 có đáng tin không? Có quá khớp không?**
Chỉ một mô hình đúng hết test: `trad_fusion` (0 ảnh sai trên 371). Khoảng tin cậy của nó là [1.0000; 1.0000], suy biến vì không có ảnh sai nên mọi mẫu bootstrap đều ra 1.0000. Khi đó dùng quy tắc 3/n: với 0 lỗi trên n ảnh, cận trên 95% của tỉ lệ lỗi thật khoảng 3/n, với n = 371. Mỗi ảnh sai ứng với một bước nhỏ của accuracy, nên 0 sai so với 1 sai của `trad_color` chỉ là chênh một ảnh. Không có nghĩa mô hình nhận giống chuối hoàn hảo. Chỉ nhìn vùng nền, `trad_fusion` vẫn đạt 0.9862 (S2). Khi quả bị ghép lên nền của lớp khác, nó tụt còn 0.4099 (PL 86).

**C9. Phần của nhóm khác tài liệu tham khảo ở đâu?**
Trang 60. Nhóm làm thêm năm việc. D1 và D2: đo rò rỉ khi tăng cường trước khi chia, và đối chiếu hai phiên bản dataset (PL 18, PL 2). S2 và S2CNN: kiểm tra thiên lệch nền bằng cách chỉ đưa vùng nền hoặc vùng quả vào mô hình. Nhánh G: bộ kiểm tra khó 6 phép biến đổi. L3: đo mức lạc quan khi chọn theo test (PL 12). Quy tắc chọn truyền thống ghi trước khi chạy, và mọi mô hình CNN chạy 3 seed. Số của bài báo chỉ được trích kèm nguồn [n] ở trang 60; nhóm không có số tái hiện của bài báo.

**C10. Em dùng AI vào việc gì? Dòng code này làm gì?**
Nói đúng như mục 7.3 của báo cáo (tóm tắt ở trang 65): Claude Code (các mô hình Claude Opus và Fable) và Codex CLI. AI đề xuất kế hoạch thí nghiệm, thiết kế các lưới bổ sung và quy tắc chọn, dàn ý slide, câu hỏi dự trù. AI hỗ trợ viết và tổ chức lại code, chạy thí nghiệm, soạn nháp báo cáo và slide, rà soát chéo kết quả. Nhóm xem xét mọi đề xuất rồi mới dùng. Số liệu do code của nhóm sinh ra, lưu trong `results/`; cấu hình máy ghi trong `results/environment*.txt`. Mỗi người phải tự đọc hết các file trong thư mục của mình (`src/experiments/<tên>/`, các file đặc trưng hoặc mô hình mình trình bày) để giải thích được từng dòng khi được chỉ vào.

**C11. Dataset nhóm tự thu thập hay có sẵn?**
Có sẵn: BananaImageBD Version 2 của Ferdaus và cộng sự, Mendeley Data, giấy phép CC BY 4.0. Version 2 có 2471 ảnh gốc. Nhóm em chỉ chia lại thành train, val, test; danh sách ảnh từng tập ở `data/splits/`.

**C12. CNN chạy trên máy nào? Chạy lại trên máy khác có ra cùng số không?**
Huấn luyện CNN trên WSL2 với GPU RTX 4060. Bước đánh giá cuối chạy trên Windows CPU, cùng phiên bản thư viện. Dự đoán CNN trên CPU trùng số ghi lúc huấn luyện trên GPU. Phần vượt ngưỡng của L10 chỉ 0.0003 (0.0054 so với 0.0051) nên là quyết định sát ngưỡng. Hai cấu hình này tính trên WSL và trên Windows cho cùng số. Riêng vector cạnh + LogReg (C1, L1 họ cạnh) lệch giữa các lần chạy tới chữ số thập phân thứ ba; số của C1 và L1 họ cạnh tính trên WSL, bảng chốt cấu hình truyền thống tính trên Windows. Không có số CPU so với GPU trong `results/`, nên không đưa số.

**C13. Vì sao chỉ dùng các phương pháp này, không dùng mô hình mạnh hơn hay kỹ thuật khác ngoài bài giảng? (câu "vì sao không dùng")**
Đồ án giữ trong phạm vi bài giảng CS231: KNN, Logistic Regression, LeNet, VGG16 đóng băng. Lý do là phạm vi môn học, không phải vì đã so và thấy phương pháp khác kém. Nhóm không có số của phương pháp nào khác trong `results/`, nên không kết luận chúng tốt hay kém trên bộ dữ liệu này. Phương pháp ngoài bài giảng chỉ dùng ở chỗ cần cho đánh giá hoặc kiểm thử (bootstrap, Grad-CAM, inpainting, Hellinger, dừng sớm, momentum), mỗi cái nói một câu kèm nguồn. Lưới truyền thống có 1925 cấu hình (PL 4).

### 5.2 Nguyễn Thái Duy

**T1. Vì sao histogram HSV dùng 8 bin mỗi kênh? 16 bin thì sao?**
(8, 8, 8) bin (`src/params.py:22` (`HSV_BINS`)). Thí nghiệm M3 (bộ phân lớp cố định): 4 bin mỗi kênh kém rõ; 16 bin mỗi kênh là 4096 chiều, phần lớn phần tử bằng 0 nên KNN giảm (PL 25). Lưới đầy đủ số bin × bộ phân lớp là L6 (`src/params.py:84` (`COLOR_BINS_GRID`)). Tốt nhất là Hist HSV (16×16×16 bin) + LogReg C=0.1, CV 0.9927 ± 0.0034 so với 0.9913 ± 0.0051. Chênh chưa quá một độ lệch chuẩn nên giữ 8 bin (PL 97).

**T2. Kênh H của OpenCV chạy từ đâu tới đâu? Vì sao bỏ kênh V?**
H của OpenCV với ảnh 8 bit là 0-179 (chia đôi độ), S và V 0-255; khoảng histogram khai báo ở `src/features/color.py:24` (`[0, 180, 0, 256, 0, 256]`). Bỏ V vì V là độ sáng. M2 nhân V với 0.6: Hist HSV LogReg sụt +0.673 ± 0.035, Hist H-S LogReg chỉ sụt +0.027 ± 0.011 (PL 23). Hist H-S: `src/features/color.py:28` (`def hs_hist`). Hist H-S là phần màu của `trad_fusion`.

**T3. Histogram có chuẩn hóa không? Moment màu và màu chủ đạo là gì, vì sao k = 3?**
Mỗi histogram chia cho tổng nên tổng bằng 1 (`src/features/color.py:17` (`h / max(h.sum(), 1e-9)`)); trước bộ phân lớp còn z-score trong pipeline (`src/models/traditional.py:30` (`[StandardScaler()]`)). Moment màu: trung bình, độ lệch chuẩn và moment bậc ba của từng kênh, 9 chiều (`src/features/color.py:35` (`def color_moments`)). Màu chủ đạo: k-means với k = 3 (`src/params.py:25` (`DOMINANT_K`)) trên ảnh thu nhỏ 64 × 64, khởi tạo k-means++ và seed cố định (`src/features/color.py:57` (`cv2.KMEANS_PP_CENTERS`)). L10 dò k trong (2, 3, 4, 5, 8); nó không thành đặc trưng cuối (PL 101).

**T4. CCV khác histogram ở đâu? Vì sao `trad_color` đổi từ Hist HSV sang CCV, quyết định này đáng tin không?**
CCV tách mỗi màu thành phần "liên kết" (nằm trong vùng liên thông đủ lớn) và "không liên kết", nên nhạy với bố cục; histogram thì không (`src/features/color.py:85` (`coherent = sizes[lab] >= tau`), M5, PL 29). L10 dò mức lượng tử và ngưỡng liên kết (`src/params.py:89` (`CCV_GRID`)). Cấu hình tốt nhất của L10 CCV (8 mức, ngưỡng 0.5%) + LogReg C=10 đạt CV 0.9967 ± 0.0020, cấu hình chọn ở L1 0.9913 ± 0.0051; chênh +0.0054, quyết định "thay". Nói thẳng đây là quyết định sát ngưỡng: +0.0054 so với ĐLC 0.0051. Phần vượt ngưỡng chỉ 0.0003; hai cấu hình này tính trên WSL và trên Windows cho cùng số (PL 101).

**T5. Mặt nạ Sobel, Prewitt, Roberts khác nhau ở đâu? Laplacian là đạo hàm bậc mấy?**
Roberts 2 × 2 (đường chéo), Prewitt và Sobel 3 × 3 (Sobel có trọng số 2 ở giữa nên làm trơn hơn), Laplacian là đạo hàm bậc hai, một mặt nạ. Mặt nạ ở `src/features/edge.py:10` (`KERNELS`); độ lớn gradient `src/features/edge.py:27` (`return np.sqrt(gx * gx + gy * gy)`); danh sách toán tử `src/params.py:32` (`EDGE_OPS`).

**T6. Vector cạnh 512 chiều gồm những gì? Vì sao chọn Roberts trong khi C1 cho thấy Roberts nhạy nhiễu?**
Tổng độ lớn gradient theo 256 hàng và 256 cột của ảnh xám (`src/features/edge.py:35` (`return np.concatenate([mag.sum(1), mag.sum(0)])`)). Roberts được chọn theo điểm CV trên ảnh sạch: Roberts 0.9550 ± 0.0147, Prewitt 0.9527 ± 0.0125, Sobel 0.9524 ± 0.0138, Laplacian 0.9406 ± 0.0135. Chênh với Prewitt và Sobel nhỏ hơn độ lệch chuẩn. C1 đo khi thêm nhiễu Gauss: ở σ=5 vector Roberts đổi 1.00, Prewitt 0.43 (PL 33). Nhiễu σ=10 làm `trad_edge` còn 0.0850 trên bộ kiểm tra khó, khớp C1. Ảnh gốc không có nhiễu đó. Nếu ảnh thật có nhiễu thì nên dùng Prewitt hoặc Sobel.

**T7. Vì sao không dùng Canny?**
Canny cho bản đồ cạnh nhị phân sau lọc cực đại và ngưỡng kép, thêm hai ngưỡng phải chọn. Vector cạnh của nhóm cộng độ lớn gradient theo hàng và cột, nên dùng thẳng gradient của 4 toán tử (`src/features/edge.py:19` (`def gradient_magnitude`)). Canny không nằm trong 4 toán tử nhóm dùng. Nói thật: chưa có thực nghiệm với Canny.

**T8. Vì sao KNN dùng k = 1? Bài giảng nói k nhỏ nhạy nhiễu?**
k không đặt trước mà chọn bằng CV trong lưới (`src/params.py:37` (`KNN_K`)). P1: quy tắc k = số lớp + 1 = 5 kém k chọn bằng CV; k = 1 tốt nhất ở cả ba đặc trưng, ví dụ HOG 0.9462 ± 0.0074 so với 0.9665 ± 0.0110 (PL 48). So từng cặp cấu hình chỉ khác k: k = 3 kém k = 1 ở 89.8% số cặp, k = 9 ở 97.5% (PL 3). Điều kiện: mỗi quả chụp nhiều mặt, nên láng giềng gần nhất thường là ảnh khác của chính quả đó; với quả chưa từng thấy, k tốt nhất có thể khác. `trad_edge` dùng Roberts + KNN k=1, Manhattan, ưu tiên điểm gần.

**T9. Vì sao Manhattan? Hellinger là gì (ngoài bài giảng)? KNN có cần chuẩn hóa không?**
Có, vì các chiều khác thang. Lưới thử 4 cách chuẩn hóa và độ đo (`src/params.py:48` (`KNN_SCALINGS`)). Manhattan hơn Euclidean (cùng z-score) ở 92.1% số cặp; với vector cạnh Roberts, z-score + Euclidean 0.9116 lên 0.9550 khi dùng Manhattan. Hellinger: căn bậc hai của histogram đã chia tổng rồi tính Euclidean (`src/models/traditional.py:22` (`def _sqrt_l1`)), chỉ cho đặc trưng histogram vì cần giá trị không âm. Hellinger là phần nhóm thêm ngoài bài giảng, dùng để so sánh. Euclidean và cosine: trên vector đơn vị cho cùng láng giềng (PL 51).

**T10. KNN có "huấn luyện" không? K-D Tree hay Ball Tree có cho kết quả khác không? (ngoài bài giảng)**
Không học tham số: chỉ lưu đặc trưng ảnh train, tính khoảng cách lúc dự đoán. Nhóm tìm láng giềng trực tiếp (`src/params.py:41` (`KNN_DEFAULT`)). Dòng này là mặc định của `make_clf`, nên ghi `n_neighbors=5`; k thật được chọn trong lưới. P4: K-D Tree và Ball Tree cho kết quả trùng Brute Force, chỉ đổi tốc độ. Với HOG 3780 chiều, K-D Tree dự đoán 420 ảnh mất 2318.0 ms so với 76.2 ms của Brute Force (PL 56; code `src/experiments/thaiduy/knn.py:175` (`KNeighborsClassifier(5, algorithm=alg, n_jobs=1).fit(X[tr], y[tr])`)).

**T11. Otsu chọn ngưỡng thế nào? Vì sao không dùng ngưỡng cố định 127? Đánh giá mask bằng gì?**
Otsu (bài giảng) chọn ngưỡng làm cực đại phương sai giữa hai lớp điểm ảnh. Nhóm áp Otsu lên khoảng cách màu Lab tới màu nền, lấy từ viền 8 px (`src/core/segmentation.py:54` (`def otsu_color_distance`)). Ngưỡng cố định `src/params.py:66` (`SEGMENT`) dựa trên ảnh xám, mà vỏ vàng sáng gần bằng nền nên bị cắt nhầm. S1 (chưa có mask thật nên không tính IoU với nhãn): số mảnh rời trung bình, ngưỡng toàn cục 11.6, Otsu xám 2.9, Otsu khoảng cách màu 2.5, thêm hậu xử lý 1.0 (PL 65). Ngưỡng thích nghi và k-means: `src/core/segmentation.py:36` (`def adaptive`), `src/core/segmentation.py:42` (`def kmeans_color`).

**T12. Hậu xử lý mask là gì? Mask có sai không?**
Hậu xử lý do nhóm thêm sau Otsu (ngoài bài giảng): đóng rồi mở hình thái, giữ thành phần liên thông lớn nhất, lấp lỗ (`src/core/segmentation.py:110` (`def clean`)). Lý do: mask thô còn vài mảnh và lỗ. Mask vẫn có thể sai ở bóng đổ hoặc viền quả; nhóm không có mask thật để đo. Mask theo mô hình nền bậc hai (`src/core/segmentation.py:105` (`def banana_mask_v2`)) chỉ để tạo ảnh "nền hoán đổi" cho bộ kiểm tra khó và demo. Nó không phải mô hình nhận dạng.

**T13. Tách nền rồi kết quả tăng hay giảm? Ảnh "chỉ vùng nền" tạo thế nào?**
S2 trên 5-fold. Hist HSV + LogReg: toàn ảnh 0.9913, chỉ vùng chuối 0.9639, chỉ vùng nền 0.9335. HOG + LogReg: chỉ vùng chuối 0.8844, chỉ vùng nền 0.9797. Vùng nền cho điểm cao: dữ liệu thiên lệch nền (PL 67). Ảnh chỉ nền: nới mask rồi xóa quả bằng inpainting Telea [11] (ngoài bài giảng; `src/experiments/thaiduy/segment.py:112` (`return cv2.inpaint(im, m, 7, cv2.INPAINT_TELEA)`)). Kiểm vết còn lại và phép thử không cần mask (ghép 4 góc ảnh 64 × 64, chỉ 2.5% điểm ảnh thuộc quả): HOG vẫn đạt 0.9679 (PL 67).

**T14. L5 làm gì? Đưa nền phẳng hay cắt quả vào có giúp không?**
L5 đổi vùng ảnh đưa vào rút đặc trưng: nền phẳng, cắt theo khung bao lấy từ mask (lề `src/params.py:83` (`L5_CROP_MARGIN`)), hoặc cả hai (`src/params.py:82` (`L5_LEVELS`)). Không mức nào hơn cấu hình đã chốt quá một độ lệch chuẩn. Ví dụ cấu hình tốt nhất mới Hist HSV [bg] + KNN k=1, Hellinger, bình chọn số đông đạt 0.9928 ± 0.0029, so với 0.9964 ± 0.0031 (PL 94). Nhóm không có phát biểu nào về định vị quả: mask chỉ cho khung bao thô.

### 5.3 Hoàng Quốc Duy

**Q1. HOG: vì sao 64 × 128, cell 8, 9 bin? 3780 tính thế nào?**
Tham số của bài giảng và bài báo gốc (`src/params.py:34` (`HOG`)). 64 × 128 với cell 8 cho 8 × 16 cell; block 2 × 2 trượt 1 cell cho 7 × 15 block; mỗi block 4 cell × 9 bin = 36 số; 7 × 15 × 36 = 3780 (`src/features/hog.py:82` (`def hog_dim`)). C3 (bộ phân lớp cố định): số bin gần như không tạo khác biệt với LogReg (PL 40). Lưới tham số HOG × bộ phân lớp là L4c (`src/params.py:80` (`HOG_GRID`)): tốt nhất HOG 128×128, cell 8, 12 bin + LogReg C=0.01, CV 0.9871 ± 0.0045 so với 0.9861 ± 0.0069; chênh chưa quá một độ lệch chuẩn nên giữ (PL 92).

**Q2. Hướng gradient có dấu hay không dấu? "Chia phiếu cho hai bin" là gì? HOG tự cài có khớp thư viện không?**
Không dấu, 0-180° (`src/features/hog.py:38` (`% 180.0`)). Mỗi điểm ảnh góp độ lớn gradient cho hai bin gần nhất, tỉ lệ theo khoảng cách tới tâm bin, như bài giảng (`src/features/hog.py:47` (`if soft:`)). Tự cài khớp thư viện: chạy `python -m src.features.hog` thì so với `skimage.feature.hog` trên 20 ảnh, lệch cỡ 10⁻⁷ (`src/features/hog.py:91` (`from skimage.feature import hog as sk_hog`)). Khi đối chiếu, bản tự cài tắt chia phiếu.

**Q3. Chuẩn hóa block của HOG để làm gì?**
Chuẩn hóa L2 theo block (`src/features/hog.py:67` (`v = v / np.sqrt((v ** 2).sum(-1, keepdims=True) + eps ** 2)`)) khử thay đổi độ sáng dạng nhân. C2: nhân V với 0.6, HOG có chuẩn hóa sụt +0.004 ± 0.004 (LogReg), không chuẩn hóa sụt +0.079 ± 0.009 (PL 36). Với V × 1.4 thì không còn là phép nhân thuần túy vì ảnh bão hòa ở 255; đừng kết luận gì ở chiều đó.

**Q4. C trong Logistic Regression là gì? Vì sao HOG dùng C = 0.1 còn cấu hình ghép dùng C = 100?**
C là nghịch đảo độ mạnh điều chuẩn L2: C lớn thì điều chuẩn yếu. Lưới C: (0.01, 0.1, 1.0, 10.0, 100.0) (`src/params.py:39` (`LOGREG_C`)); mỗi bộ đặc trưng chọn C riêng bằng CV. Cấu hình ghép cần C lớn vì chuẩn hóa từng phần chia mỗi phần cho √d, tương đương làm nhỏ C đi d lần (PL 5): ở C = 0.01 chuẩn hóa từng phần chỉ đạt 0.7034 (trung bình 30 cặp), ở C = 100 đạt 0.9769. Code: `src/models/traditional.py:56` (`def make_clf`).

**Q5. C = 100 là mức lớn nhất của lưới, sao biết không có C tốt hơn?**
Nhóm đã thử: L4a mở rộng C ((1000.0, 10000.0), `src/params.py:78` (`LOGREG_C_EXT`)). Với cấu hình đã chốt, C = 100 đạt 0.9964 ± 0.0031, C = 1000 đạt 0.9940 ± 0.0045, C = 10000 đạt 0.9951 ± 0.0028. C lớn hơn không hơn nên giữ C = 100 (PL 87).

**Q6. "Chuẩn hóa từng phần" là công thức gì? Vì sao chia cho căn số chiều?**
z-score từng chiều, rồi nhân mỗi phần với 1/√d, d là số chiều của phần đó (`src/models/traditional.py:49` (`np.full(d, 1.0 / np.sqrt(d))`), lớp `src/models/traditional.py:40` (`class BlockScaler`)). Sau z-score mỗi chiều có phương sai 1, nên một phần d chiều góp khoảng d vào bình phương khoảng cách. Chia √d thì mỗi phần góp khoảng 1: HOG 3780 chiều không còn lấn át Hist H-S 64 chiều. So với z-score chung khi mỗi cách dùng C hoặc k tốt nhất: LogReg: chuẩn hóa từng phần 0.9776 so với z-score chung 0.9713 (PL 4). Phải so ở C tốt nhất của từng cách, không so ở cùng C.

**Q7. Vì sao ghép màu với HOG mà không ghép với vector cạnh? Ghép cả ba thì sao?**
Ghép với HOG tăng điểm ở mọi đặc trưng màu: ví dụ Hist H-S LogReg riêng 0.9854, ghép từng phần 0.9964 (PL 6). Ghép cả ba là L4b: tốt nhất Hist HSV + Cạnh Laplacian + HOG + LogReg C=100, chuẩn hóa từng phần đạt 0.9963 ± 0.0023 so với 0.9964 ± 0.0031, nên không thêm cạnh (PL 90).

**Q8. Vì sao cấu hình ghép là Hist H-S + HOG, không phải Hist HSV hay CCV + HOG?**
Chọn theo CV trên lưới ghép (PL 4). L10 thử thay Hist H-S bằng CCV: 0.9938 ± 0.0028 so với 0.9964 ± 0.0031, quyết định "giữ (chưa đủ cơ sở phân biệt)". Đồng thời Hist H-S bỏ kênh V nên không phụ thuộc độ sáng (M2). Lựa chọn cuối do hàm chọn cấu hình (`src/experiments/quocduy/select.py:74` (`def main`)), đọc từ `results/select_traditional/selected.json`.

**Q9. Vì sao đo accuracy lại chưa đủ? I1 cho thấy gì?**
Dữ liệu mất cân bằng. Bộ phân lớp luôn đoán lớp đông nhất có accuracy 0.4024 nhưng macro-F1 0.1435. HOG + KNN k=31 có accuracy 0.884 mà recall thấp nhất chỉ 0.552 (Sagor) (PL 63; code `src/experiments/quocduy/imbalance.py:26` (`@experiment("I1", "Accuracy và macro-F1")`)). Dòng `a_lenet_frac25` của I1 dùng run cơ sở (`a_lenet` 64×64 Adam), không phải biến thể chốt. Với 6 mô hình cuối, macro-F1 và accuracy chênh rất ít, nên chênh đáng kể chỉ xảy ra ở bộ phân lớp yếu.

**Q10. Chọn cấu hình theo CV, sao không lấy cấu hình có điểm test cao nhất? (L3)**
Chọn theo test cho con số lạc quan. L3 chấm 1925 cấu hình: chọn theo test cao hơn chọn theo CV +0.0035 (màu), +0.0090 (cạnh), +0.0035 (HOG) (PL 12). Tương quan hạng giữa CV và test dùng hệ số Spearman [40] (ngoài bài giảng): nó đo hai thứ tự có cùng chiều không, từ 0 đến 1 là cùng chiều. L3 chỉ để báo cáo, không dùng chọn mô hình (`src/experiments/quocduy/grid.py:25` (`def l3`)).

**Q11. Quy tắc "hơn quá 1 độ lệch chuẩn" ghi lúc nào? Có đổi sau khi thấy số không?**
Quy tắc truyền thống ghi trước khi chạy L4-L10 (`docs/ke-hoach-thuc-nghiem.md` mục 14): chỉ thay cấu hình đã chốt khi cấu hình mới hơn nó quá một ĐLC CV của cấu hình đã chốt (`src/experiments/chung/grid.py:418` (`def keep_or_replace`)). Dung sai số thực: đúng bằng một ĐLC là giữ. Riêng quy tắc chọn CNN đặt sau khi đã xem kết quả lưới (câu K8), của phần Khoa.

**Q12. `trad_fusion` đúng hết test, KTC [1; 1]: nói gì? Slide lỗi dùng ảnh nào?**
Không có ảnh test sai nên mọi mẫu bootstrap đều ra 1.0000: khoảng suy biến, không có nghĩa chắc chắn. Dùng quy tắc 3/n để nói cận trên của tỉ lệ lỗi. Slide lỗi của `trad_fusion` vì thế dùng ảnh sai out-of-fold 5-fold (`errors_trad_fusion.png`), tạo bởi `src/experiments/chung/error_figs.py:111` (`def fusion_oof`), không phải ảnh test. Nhóm ghi rõ điều này trên slide (47). Điểm yếu thật của nó lộ ở nhánh G: nền hoán đổi còn 0.4099, nhiễu σ=10 còn 0.1716.

**Q13. Khi nào LogReg thua KNN? Có luôn hơn không?**
Khi đặc trưng ít chiều. P6: moment màu 9 chiều, LogReg kém KNN -0.064; với HOG 3780 chiều LogReg hơn +0.039 (k = 5; PL 61). Khi KNN dùng cấu hình tốt nhất của nó (k = 1, Manhattan), LogReg chỉ hơn ít: HOG 0.9861 ± 0.0069 so với 0.9831 ± 0.0040, chênh nhỏ hơn độ lệch chuẩn. Vector cạnh 512 chiều thì hợp KNN hơn LogReg.

### 5.4 Nguyễn Anh Khoa

**K1. LeNet của bài giảng nhận ảnh xám 32 × 32, sao nhóm dùng ảnh màu? Vì sao ảnh 128?**
Màu là đặc trưng mạnh của bài toán. LeNet của nhóm nhận ảnh màu, lớp ra 4 lớp (`src/models/cnn/models.py:21` (`def a_lenet`)). Kích thước ảnh dò ở L11 trong 32, 64, 128 (`src/params.py:51` (`CNN_INPUT_SIZE`)). Biến thể chốt `a_lenet_s128_sgd1e-3_b16` có ảnh 128, chọn qua L11 và L13 (`src/params.py:63` (`CNN_FINAL`)). Nói thật: chưa có thực nghiệm huấn luyện trên ảnh xám.

**K2. Lớp tích chập thứ hai có bao nhiêu tham số? (N1)**
Công thức (F × F × C + 1) × K: (5×5×6+1)×16 = 2416, khớp `model.summary()` (PL 76). Lớp ở `src/models/cnn/models.py:28` (`layers.Conv2D(16, 5, activation="relu", name="conv2")`). Số này không đổi theo cỡ ảnh. Tổng ở ảnh vào 128: `a_lenet` 1628216 tham số.

**K3. Learning rate, lô và bộ tối ưu chọn thế nào? Có bao nhiêu seed?**
Lưới L11 (lr, cỡ ảnh) và L13 (bộ tối ưu, lô) cho `a_lenet`; L12 và L14 cho `a_vgg16` (`src/params.py:91` (`OPT_GRID`), `src/params.py:92` (`BATCH_GRID`), `src/params.py:86` (`SCRATCH_LRS`)). Mỗi ô chạy 3 seed ((42, 43, 44)), chọn ô có trung bình macro-F1 val cao nhất (`src/experiments/chung/grid.py:425` (`def pick_cell`)). Code lưới: `src/experiments/khoa/grid_cnn.py:106` (`def l13`). Bộ tối ưu: Adam và SGD, lô 16, 32, 64.

**K4. Momentum 0.9 của SGD là gì? Có dò không? (ngoài bài giảng)**
Momentum là phép cộng dồn gradient của các bước trước để vượt các bước nhiễu; nguồn Polyak (1964). 0.9 là giá trị mặc định phổ biến, nhóm đặt cố định cho SGD, không dò (`src/models/cnn/train.py:143` (`return keras.optimizers.SGD(lr, momentum=0.9)`)). Adam thuộc bài giảng. SGD được dò ba mức lr ở L13 (PL 105), như Adam đã dò lr ở L11.

**K5. Vì sao lưới SGD không có lr 1e-1?**
Lưới bộ tối ưu L13, L14 đặt sau khi xem thử nghiệm sơ bộ. SGD lr 1e-1 không đưa vào lưới vì ở thử nghiệm sơ bộ (LeNet) đa số run đoán một lớp. Số này nằm ngoài `results/`, nên nhóm chỉ nói định tính và không dẫn số. Loss không thành NaN; mô hình chỉ không học được. Lưới dò SGD ba mức lr như Adam (`src/params.py:91` (`OPT_GRID`) nhân lr của ô chốt với 10, 1, 0.1).

**K6. L13 chọn SGD lô 16 theo val, nhưng test thấp hơn Adam lô 32. Vậy chọn có đúng không?**
Theo quy tắc thì đúng; theo test thì không "cải thiện". Ô chọn `a_lenet_s128_sgd1e-3_b16`: val 0.9689 ± 0.0027, test 3 seed 0.9583 ± 0.0005. Ô Adam lô 32 (`a_lenet_s128`, L11): val 0.9633 ± 0.0035, test 3 seed 0.9712 ± 0.0064. Val hơn một chút, test lại thấp hơn. Đây là ví dụ thật của "chọn theo val không bảo đảm test": val chỉ 371 ảnh, chênh nằm trong cỡ độ lệch chuẩn. Nhóm giữ ô chọn theo quy tắc trung bình 3 seed trên val, vì test không dùng để chọn, và nói thẳng điều này (PL 105, PL 103).

**K7. SGD lr 1e-2 trên VGG16 thì sao? Ô chọn ở L14 có hơn ô gốc không?**
SGD lr 1e-2 ở L14 không học được: val trung bình 0.0983 ± 0.0323 (lô 16), 0.1465 ± 0.0030 (lô 32), gần đoán một lớp. Loss NaN chỉ xuất hiện ở lô 16. "Đặc trưng VGG chưa chuẩn hóa nên bước lớn" chỉ là giả thuyết, chưa thí nghiệm. Ô chọn `a_vgg16_lr1e-3_adam1e-3_b16` có val 0.9910 ± 0.0016 so với ô gốc `a_vgg16_lr1e-3` 0.9899 ± 0.0024: hơn nhỏ hơn độ lệch chuẩn, coi như ngang (PL 106).

**K8. Quy tắc chọn CNN có ghi trước khi chạy không?**
Không. Quy tắc chọn CNN (trung bình macro-F1 val 3 seed cao nhất, `src/experiments/chung/grid.py:425` (`def pick_cell`)) được đặt sau khi đã xem kết quả lưới, nên lựa chọn CNN có thể lạc quan hơn một quy tắc ghi trước; đây là hạn chế, báo cáo ghi rõ. Lưới bộ tối ưu L13 và L14 đặt sau khi xem thử nghiệm sơ bộ. Quy tắc này đơn giản nhưng không bảo đảm test tốt hơn (câu K6). Test không dùng để chọn.

**K9. VGG16 cần ảnh ở thang nào? Đóng băng nghĩa là gì trong code? Đầu phân lớp gồm gì?**
Ảnh 0-255, trừ trung bình ImageNet từng kênh (`src/params.py:58` (`IMAGENET_MEAN_RGB`)), không chia 255. Trọng số gốc học trên ảnh BGR nên nhóm đảo trục kênh của kernel đầu (`src/models/cnn/models.py:44` (`w[0] = w[0][:, :, ::-1, :]`)) để đưa thẳng ảnh RGB vào. Đóng băng là `trainable = False`: trọng số thân không cập nhật (`src/models/cnn/models.py:49` (`m.trainable = False`)). Đầu phân lớp: Flatten → Dense(1024) → Dense(256) → Softmax(4) (`src/models/cnn/models.py:53` (`def a_vgg16_head`)): 25954564 tham số được học trên tổng 40669252 (PL 76).

**K10. `a_vgg16` 0.9933 trên test có lạc quan không?**
Có hơi. Bảng final dùng seed 42, là seed cao nhất. Qua 3 seed, test của `a_vgg16` là 0.9879 ± 0.0038; seed 42 cho 0.9933. Báo cáo nên nói cả hai. Cột "lúc chọn" trong bảng final lấy trung bình 3 seed của val (PL 106). Code chọn run: `src/models/cnn/runs.py:36` (`def final_run`).

**K11. Hai CNN dựa vào quả chuối hay nền? (S2CNN)**
Chấm trên tập val 371 ảnh (không phải test); mô hình học trên ảnh đầy đủ, đoán trên ảnh chỉ còn vùng chuối hoặc chỉ còn vùng nền. `a_vgg16` chỉ nhìn nền vẫn đạt 0.8681 (chỉ vùng chuối 0.9254): dựa nhiều vào nền. `a_lenet` chỉ nền chỉ đạt 0.2043. Ảnh chỉ nền xóa quả bằng inpainting Telea [11] (`src/experiments/khoa/segment_cnn.py:43` (`bg.append(cv2.inpaint(im, md, 7, cv2.INPAINT_TELEA))`)), nên điểm thấp của `a_lenet` có thể do ảnh lệch phân bố. Giả thuyết đó chưa kiểm; nhóm chưa giải thích được (trang 57). Đừng so điểm val với điểm test như cùng một tập.

**K12. Grad-CAM tính thế nào? Grad-CAM của `a_lenet` sáng ở nền, vậy mạng nhìn vào nền à? (ngoài bài giảng)**
Grad-CAM (Selvaraju et al., 2017): lấy bản đồ đặc trưng A của lớp tích chập cuối, gradient của điểm lớp (trước softmax) theo A, trung bình gradient theo không gian làm trọng số mỗi kênh, cộng có trọng số rồi lấy phần dương (`app/core.py:85` (`gradcam`), trọng số ở `app/core.py:111` (`w = tf.reduce_mean(g, axis=(1, 2))`)). Nó cho biết vùng ảnh ảnh hưởng lớn tới điểm của lớp dự đoán. Nó không nói "mạng nhìn vào đâu để quyết định". Với `a_lenet`, ở 3 trong 4 ảnh ví dụ của demo (Bangla, Sabri, Sagor) vùng sáng nằm chủ yếu ở nền, quả gần như không sáng; ảnh Champa thì sáng ở quả. Điều này mâu thuẫn bề ngoài với S2CNN; nhóm chưa giải thích được. Grad-CAM dùng ở demo và 1 slide.

**K13. Embedding của CNN có tốt hơn đặc trưng thủ công không? (N7, L9)**
Không hơn rõ. Embedding chưa học trên chuối kém đặc trưng thủ công; sau khi học trên chuối thì ngang đặc trưng ghép tốt nhất với KNN, vẫn kém với LogReg. N7 (chấm val, Hist HSV chứ không phải CCV): embedding `a_vgg16` lớp Dense(256) + KNN 0.990; embedding VGG16 ImageNet chưa học trên chuối + KNN 0.932, kém Hist HSV 0.982 (PL 81). L9 (`src/params.py:93` (`EMBEDDINGS`)): embedding VGG16 + LogReg C=1 đạt CV 0.9928 ± 0.0012, thấp hơn `trad_fusion` 0.9964 ± 0.0031, nên giữ (PL 99).

**K14. CNN có bền hơn đặc trưng thủ công không? (N8)**
Chỉ một phần (N8, chấm val). Nhiễu σ=10: `a_lenet` 0.967, `a_vgg16` 0.975, HOG 0.461. Che 25%: `a_vgg16` 0.862, `a_lenet` 0.407. Xáo trộn 4×4: `a_vgg16` 0.128, vì lớp Flatten giữ vị trí (PL 83). Trên bộ kiểm tra khó của nhánh G (chấm test): điểm bền `a_vgg16` 0.8971, `a_lenet` 0.7961.

**K15. Dừng sớm làm thế nào? (ngoài bài giảng)**
Sau mỗi epoch tính macro-F1 trên val, lưu trọng số tốt nhất. Dừng khi macro-F1 không tăng sau `patience` epoch, rồi nạp lại trọng số tốt nhất (`src/models/cnn/train.py:89` (`class F1Checkpoint`); mặc định `src/params.py:54` (`CNN_TRAIN`)). Cột "Epoch chọn / tổng" trong bảng L11-L14 cho thấy epoch được chọn. Vòng huấn luyện: `src/models/cnn/train.py:149` (`def fit_loop`).

**K16. Transfer learning giúp được bao nhiêu khi ít dữ liệu? (N2)**
Với 25% train: `a_vgg16` 0.970, `a_lenet` 0.923. Từ 25% lên 100%, `a_lenet` tăng +0.045, `a_vgg16` tăng +0.017 (PL 79). N2 dùng cấu hình cơ sở (`a_lenet` 64×64 Adam; `a_vgg16` lr 1e-4), không phải cấu hình chốt.

### 5.5 Về cách làm việc của nhóm

Các câu này nhóm tự chuẩn bị theo đúng thực tế, vì có thể bị yêu cầu mở lên cho xem:

- Nhóm trao đổi qua kênh nào, họp ở đâu, bao lâu một lần?
- Ai làm phần nào? Ai ghép code? (bảng chủ sở hữu ở `results/OWNERS.md`, lệnh chạy từng phần ở README; phân công: Thái Duy màu, cạnh, KNN, phân đoạn; Quốc Duy HOG, LogReg, ghép, đánh giá và chọn mô hình; Khoa CNN)
- Phần nào nhóm tự viết, phần nào tham khảo, tham khảo từ đâu? (mục 7 của báo cáo)
- Mã nguồn tổ chức thế nào? (README: `src/core`, `src/features`, `src/models`, `src/experiments/<người>`, `src/reporting`; tham số ở `src/params.py`)
- Không nói "mỗi người chạy một máy": CNN huấn luyện trên WSL2 với GPU, đánh giá cuối trên Windows CPU (câu C12).

## 6. Những điểm cần nhớ khi báo cáo

- Thứ tự: lý do, phát biểu bài toán, phương pháp, rồi mới tới dataset, độ đo, kết quả. Không nói dataset ngay sau phát biểu bài toán.
- Phương pháp đã học: chỉ nói ngắn nó là gì và nhóm dùng thế nào, khác bài giảng ở đâu (nói lại bài giảng bị trừ điểm). Phương pháp ngoài bài giảng (Grad-CAM, bootstrap KTC, Hellinger, K-D Tree và Ball Tree, dừng sớm, momentum 0.9 của SGD, hậu xử lý mask, mask theo mô hình nền bậc hai chỉ để tạo ảnh kiểm thử, inpainting Telea, điểm bền): nói nó là gì, vì sao dùng, chỉ vào tài liệu gốc trên slide. Otsu thuộc bài giảng.
- Độ đo đã học không giải thích lại; thứ nhóm tự thêm (khoảng tin cậy bootstrap, quy ước "chưa đủ cơ sở phân biệt", điểm bền của bộ kiểm tra khó) thì phải nói được cách tính (câu C7 và đoạn "điểm bền" ngay sau nó).
- Mỗi lựa chọn đều chỉ được vào bảng thực nghiệm trên slide hoặc phụ lục. Khi so sánh, đọc số 4 chữ số thập phân.
- Thầy hỏi tham số ở đâu thì mở `src/params.py` hoặc đúng dòng code ghi trong mục 5; mỗi người tự mở thử trước buổi báo cáo.
- Đã trả lời đúng thì không rút lại khi bị hỏi vặn; chỉ đổi khi có số liệu mới. Chưa có thực nghiệm thì nói thật là chưa có.
- Câu hỏi có thể đến từ cả thầy lẫn sinh viên khác; trả lời các bạn cũng bằng số như với thầy. Khi nhóm khác báo cáo thì nên đặt câu hỏi.
- Khai báo dùng AI đúng như mục 7 của báo cáo; không nói khác báo cáo.
- Nộp bài: `report/report.pdf` và link GitHub của mã nguồn.

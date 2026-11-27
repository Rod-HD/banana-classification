# Kịch bản thuyết trình đồ án CS231.R12: Nhận diện giống chuối từ ảnh

File này do `python -m src.reporting.slides.build` sinh ra, cùng danh sách slide với `slides/bao-cao-do-an.pdf` (không sửa tay). Lời nói ở trường `notes`, lý giải ở `why`, câu chuyển người ở `handoff` trong `src/reporting/slides/`; demo, cắt giờ, hỏi đáp ở `docs/kich-ban-phan-co-dinh.md`. Mọi số trong lời nói đọc từ `results/` và `src/params.py` lúc dựng.

Phần chính có 65 trang, tổng 1629 giây (khoảng 27.1 phút). Lời nói mỗi trang khoảng 3.5 tiếng mỗi giây, không quá số giây × 3.5 × 1.15 tiếng.

## 1. Phân công và thời lượng

| Phần | Người nói | Trang | Số trang | Giây | Phút |
|---|---|---|---|---|---|
| Phần chung | Hoàng Quốc Duy | 1, 2, 4, 6, 7, 8, 10, 30, 32, 33, 34, 58, 59, 60, 62, 63, 64, 65 | 18 | 491 | 8.2 |
| Phần riêng | Hoàng Quốc Duy | 11, 12, 13, 14, 15, 16, 17, 35, 36, 37, 38, 39, 40, 41, 42 | 15 | 384 | 6.4 |
| Phần riêng | Nguyễn Thái Duy | 18, 19, 20, 21, 22, 23, 43, 44, 45, 46, 47, 48, 49 | 13 | 378 | 6.3 |
| Phần riêng | Nguyễn Anh Khoa | 24, 25, 26, 27, 28, 29, 50, 51, 52, 53, 54, 55, 56, 57 | 14 | 376 | 6.3 |

Lệch giữa ba phần riêng: 2.1% theo giây, 1.4% theo số tiếng (1338, 1328, 1319 tiếng; giới hạn 5%).
Tổng thời gian mỗi người nói: Hoàng Quốc Duy 875 s; Nguyễn Thái Duy 378 s; Nguyễn Anh Khoa 376 s.

## Mục lục theo người (mỗi người đọc riêng phần của mình)

- **Hoàng Quốc Duy:** [1](#trang-1), [2](#trang-2), [3](#trang-3), [4](#trang-4), [5](#trang-5), [6](#trang-6), [7](#trang-7), [8](#trang-8), [9](#trang-9), [10](#trang-10), [11](#trang-11), [12](#trang-12), [13](#trang-13), [14](#trang-14), [15](#trang-15), [16](#trang-16), [17](#trang-17), [30](#trang-30), [31](#trang-31), [32](#trang-32), [33](#trang-33), [34](#trang-34), [35](#trang-35), [36](#trang-36), [37](#trang-37), [38](#trang-38), [39](#trang-39), [40](#trang-40), [41](#trang-41), [42](#trang-42), [58](#trang-58), [59](#trang-59), [60](#trang-60), [61](#trang-61), [62](#trang-62), [63](#trang-63), [64](#trang-64), [65](#trang-65)
- **Nguyễn Thái Duy:** [18](#trang-18), [19](#trang-19), [20](#trang-20), [21](#trang-21), [22](#trang-22), [23](#trang-23), [43](#trang-43), [44](#trang-44), [45](#trang-45), [46](#trang-46), [47](#trang-47), [48](#trang-48), [49](#trang-49)
- **Nguyễn Anh Khoa:** [24](#trang-24), [25](#trang-25), [26](#trang-26), [27](#trang-27), [28](#trang-28), [29](#trang-29), [50](#trang-50), [51](#trang-51), [52](#trang-52), [53](#trang-53), [54](#trang-54), [55](#trang-55), [56](#trang-56), [57](#trang-57)

## 2. Lời thuyết trình theo từng trang

<a id="trang-1"></a>
### Trang 1. Nhận diện giống chuối từ ảnh

*Người nói: Hoàng Quốc Duy (phần chung). 10 giây; lời nói 35 tiếng (giới hạn 40).*

Kính chào thầy và các bạn. Nhóm em gồm ba thành viên: Hoàng Quốc Duy, Nguyễn Thái Duy, Nguyễn Anh Khoa. Hôm nay nhóm em trình bày đồ án nhận diện giống chuối từ ảnh.

<a id="trang-2"></a>
### Trang 2. Nội dung báo cáo

*Người nói: Hoàng Quốc Duy (phần chung). 10 giây; lời nói 34 tiếng (giới hạn 40).*

Bài trình bày gồm năm phần: lý do chọn đề tài, bài toán cần giải, các phương pháp, thực nghiệm để chọn và đánh giá từng phương pháp, rồi nhận xét và kết luận.

<a id="trang-3"></a>
### Trang 3. Tiêu đề phần: Lý do, cơ sở thực hiện đề tài

*Người nói: Hoàng Quốc Duy. Lướt qua, 0 giây.*

<a id="trang-4"></a>
### Trang 4. Lý do chọn đề tài

*Người nói: Hoàng Quốc Duy (phần chung). 28 giây; lời nói 99 tiếng (giới hạn 112).*

Nhóm em chọn đề tài vì hai lý do. Thứ nhất là nhu cầu thực tế: các giống chuối khác nhau về giá và cách dùng, nhưng người mua thường chỉ nhận ra bằng kinh nghiệm, nên chương trình nhận diện từ ảnh là có ích. Thứ hai là có cơ sở để làm: bộ dữ liệu BananaImageBD công khai, kèm bài báo để đối chiếu. Bài toán cũng vừa với môn học: bốn giống khác nhau cả về màu lẫn hình dạng, nên so được đặc trưng màu, đặc trưng hình dạng và CNN trên cùng một bài.

<a id="trang-5"></a>
### Trang 5. Tiêu đề phần: Phát biểu và minh họa bài toán

*Người nói: Hoàng Quốc Duy. Lướt qua, 0 giây.*

<a id="trang-6"></a>
### Trang 6. Phát biểu bài toán

*Người nói: Hoàng Quốc Duy (phần chung). 38 giây; lời nói 133 tiếng (giới hạn 152).*

Nhóm em phát biểu đây là bài toán phân loại ảnh tĩnh, không phải phát hiện đối tượng hay xử lý video. Đầu vào khi học là tập D gồm N cặp ảnh và nhãn: mỗi ảnh x là ảnh màu, giá trị điểm ảnh từ 0 đến 255, chụp đúng một quả chuối; nhãn y là một trong bốn giống của tập L. Đầu ra là một mô hình f. Điểm nhóm em muốn nhấn mạnh là f không chỉ trả về tên giống, mà trả về một vector xác suất gồm bốn số không âm, cộng lại bằng một; nhãn dự đoán là lớp có xác suất lớn nhất. Khi dùng thật, người dùng đưa vào một ảnh, nhận lại tên giống và độ tin cậy của từng giống.

<a id="trang-7"></a>
### Trang 7. Phạm vi và giả định

*Người nói: Hoàng Quốc Duy (phần chung). 22 giây; lời nói 78 tiếng (giới hạn 88).*

Phạm vi giới hạn theo đúng bộ dữ liệu: bốn giống chuối, ảnh tĩnh, mỗi ảnh một quả trên nền trơn. Nhóm em không định vị quả trong ảnh và không phân loại độ chín. Giả định quan trọng nhất là đầu ra chỉ có bốn lớp, không có lớp khác. Vì vậy đưa vào ảnh không phải chuối thì chương trình vẫn trả về một trong bốn giống; đó là đúng theo phát biểu, không phải lỗi.

<a id="trang-8"></a>
### Trang 8. Minh họa bài toán

*Người nói: Hoàng Quốc Duy (phần chung). 11 giây; lời nói 37 tiếng (giới hạn 44).*

Hình này minh họa phát biểu vừa nêu: ảnh đi vào mô hình, đi ra bốn xác suất, cột cao nhất là nhãn dự đoán. Số trong hình là đầu ra thật của mô hình MobileNetV3.

<a id="trang-9"></a>
### Trang 9. Tiêu đề phần: Phương pháp giải quyết

*Người nói: Hoàng Quốc Duy. Lướt qua, 0 giây.*

<a id="trang-10"></a>
### Trang 10. Tổng quan phương pháp

*Người nói: Hoàng Quốc Duy (phần chung). 36 giây; lời nói 126 tiếng (giới hạn 144).*

Nhóm em giải bài toán theo hai hướng. Hướng truyền thống: rút một feature vector do mình thiết kế, như màu, cạnh hay HOG, rồi đưa vào bộ phân lớp KNN hoặc tuyến tính. Hướng học sâu: dùng CNN, hoặc tự huấn luyện từ đầu, hoặc dùng lại mạng đã học trên ImageNet. Mỗi bạn trình bày các phương pháp mình phụ trách, theo đúng thứ tự trên slide; mỗi phương pháp có một trang ý tưởng ngắn và một trang cấu hình nhóm em dùng. Các lựa chọn chính đều có thực nghiệm so sánh: lưới 2280 cấu hình cho hướng truyền thống và 24 lần huấn luyện CNN; chỗ nào chưa có lưới, nhóm em nói rõ ở trang đó.

<a id="trang-11"></a>
### Trang 11. Đặc trưng màu: ý tưởng

*Người nói: Hoàng Quốc Duy (phần riêng). 16 giây; lời nói 55 tiếng (giới hạn 64).*

Đặc trưng màu là đếm: chia không gian màu thành các khoảng gọi là bin, rồi đếm tỉ lệ điểm ảnh rơi vào mỗi bin. Xáo trộn các ô của ảnh thì histogram không đổi, tức đặc trưng màu bỏ hẳn vị trí. Và vì tính trên toàn ảnh, nó chứa cả màu của nền.

<a id="trang-12"></a>
### Trang 12. Đặc trưng màu: cách nhóm áp dụng

*Người nói: Hoàng Quốc Duy (phần riêng). 30 giây; lời nói 104 tiếng (giới hạn 120).*

Bảng là sáu đặc trưng màu nhóm em cài đặt. Ảnh đọc vào là ảnh RGB tám bit, thang 0 đến 255, resize về 256. Một chi tiết cần nhớ khi đổi sang HSV bằng OpenCV: kênh H chỉ chạy từ 0 đến 179, nên moment màu chia H cho 179, còn S và V chia cho 255. Mỗi histogram chia cho tổng để thành tỉ lệ, rồi z-score từng chiều trước khi vào bộ phân lớp. Điểm khác bài giảng là nhóm em thêm histogram H-S, bỏ kênh độ sáng V.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao Hist HSV dùng (8, 8, 8) bin?* Trả lời: M3 (bộ phân lớp cố định): 4 bin mỗi kênh kém rõ; 16 bin mỗi kênh làm KNN giảm vì 87% phần tử bằng 0. Lưới số bin × bộ phân lớp là L6 (đang bổ sung). Bảng: PL 24.
- *Nếu thầy hỏi: Vì sao thêm Hist H-S, bỏ kênh V?* Trả lời: M2: nhân kênh V với 0.6 thì Hist HSV + LogReg sụt 0.673, Hist H-S + LogReg chỉ sụt 0.027 (bảng M2, 3 chữ số): bỏ V để bền khi ảnh đổi độ sáng. Bảng: PL 23.

<a id="trang-13"></a>
### Trang 13. KNN: ý tưởng

*Người nói: Hoàng Quốc Duy (phần riêng). 12 giây; lời nói 41 tiếng (giới hạn 48).*

KNN không học tham số nào: nó lưu toàn bộ ảnh train, gặp ảnh mới thì tìm các ảnh train gần nhất và lấy nhãn theo bỏ phiếu. Hình vẽ với k bằng 1 và khoảng cách Manhattan như nhóm chốt.

<a id="trang-14"></a>
### Trang 14. KNN: cách nhóm áp dụng

*Người nói: Hoàng Quốc Duy (phần riêng). 22 giây; lời nói 77 tiếng (giới hạn 88).*

Nhóm em không chọn sẵn k hay độ đo theo kinh nghiệm, mà đưa cả ba yếu tố vào lưới: 5 giá trị k, 4 cách chuẩn hóa kèm độ đo, và 2 cách bình chọn. Thứ nằm ngoài bài giảng là khoảng cách Hellinger: lấy căn bậc hai từng bin của histogram rồi tính Euclidean. Mỗi đặc trưng có từ 30 đến 40 cấu hình KNN, tất cả chấm bằng 5-fold cross-validation.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao không dùng quy tắc k bằng số lớp cộng một, hay chọn k theo kinh nghiệm?* Trả lời: Nhóm em chọn k bằng CV trong lưới L1 chứ không đặt trước; P1 (bộ phân lớp cố định) cho thấy k = 1 tốt nhất với cả ba đặc trưng thử, hơn k = 5 (bảng P1). Kết quả chọn k ở trang chọn cấu hình 4.3. Bảng: PL 27.

<a id="trang-15"></a>
### Trang 15. Tách nền (phân đoạn): ý tưởng và cách nhóm áp dụng

*Người nói: Hoàng Quốc Duy (phần riêng). 24 giây; lời nói 85 tiếng (giới hạn 96).*

Đặc trưng màu chứa cả màu nền, nên nhóm em cần tách quả khỏi nền; đây là phân đoạn ảnh đã học ở bài 12. Nhóm em so ba cách đã học với Otsu, cách nằm ngoài bài giảng. Ngưỡng cố định và ngưỡng thích nghi trên ảnh xám hay cắt nhầm phần vỏ sáng màu thành nền, nên nhóm em dựa vào màu: lấy màu nền từ viền ảnh, tính khoảng cách màu Lab tới màu nền, rồi dùng Otsu để chọn ngưỡng.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao Otsu trên khoảng cách màu?* Trả lời: S1 (400 ảnh, không có nhãn mask): số mảnh rời ngang k-means (trung bình 2.5) và ít lỗ thủng nhất; ngưỡng cố định 127 và ngưỡng thích nghi cắt nhầm phần vỏ sáng màu thành nền, vì trên ảnh xám vỏ vàng sáng gần bằng nền. Bảng: PL 36.
- *Nếu thầy hỏi: Vì sao không tách nền trong pipeline chính?* Trả lời: Tách nền làm mô hình bớt dựa vào nền nhưng giảm điểm trên ảnh gốc (nhánh X-a); lưới đầy đủ là L5 (đang bổ sung).

<a id="trang-16"></a>
### Trang 16. LeNet: ý tưởng

*Người nói: Hoàng Quốc Duy (phần riêng). 13 giây; lời nói 46 tiếng (giới hạn 52).*

LeNet là mạng tích chập nhỏ đã học trên lớp: các lớp tích chập và gộp xen kẽ để rút đặc trưng, cuối cùng là các lớp kết nối đầy đủ để phân lớp. Nhóm em huấn luyện từ đầu, trọng số khởi tạo ngẫu nhiên.

<a id="trang-17"></a>
### Trang 17. LeNet và LeNet-Dropout: cách nhóm áp dụng

*Người nói: Hoàng Quốc Duy (phần riêng). 39 giây; lời nói 138 tiếng (giới hạn 156).*

Nhóm em có hai mô hình học từ đầu. a_lenet theo LeNet-5 của bài giảng, dùng ReLU và max pooling, đổi đầu vào thành ảnh màu và lớp ra thành bốn lớp; a_dropout có thêm Dropout sau lớp Dense 128. Cả hai huấn luyện bằng Adam, learning rate 1e-3, lô 32, dừng sớm khi macro-F1 val không tăng sau 10 epoch. Ngoài bài giảng là Dropout và tăng cường ảnh, chỉ áp lên ảnh train. Kích thước ảnh, Dropout và tăng cường được chọn bằng lưới đầy đủ: biến thể chốt là a_lenet ảnh 128 có tăng cường, và a_dropout bỏ Dropout, có tăng cường.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao ảnh 64 rồi chốt 128?* Trả lời: Lưới L2: không tăng cường thì 64 × 64 tốt nhất; có tăng cường thì 128 × 128 tốt nhất trên val (bảng ở trang chọn cấu hình).
- *Nếu thầy hỏi: Vì sao lr 1e-3, batch 32?* Trả lời: Nói thật: đó là mặc định của Adam và ví dụ bài giảng, chưa có lưới. Lưới lr là L7 (đang bổ sung).
- *Nếu thầy hỏi: LeNet bài giảng nhận ảnh xám 32 × 32, sao nhóm dùng ảnh màu?* Trả lời: Màu là đặc trưng mạnh của bài toán (Hist HSV đứng đầu đặc trưng đơn). Chưa có thực nghiệm huấn luyện trên ảnh xám (L7 tùy chọn, cờ --gray).

**Chuyển người:** Tiếp theo, bạn Nguyễn Thái Duy trình bày đặc trưng hình dạng và bộ phân lớp tuyến tính.

<a id="trang-18"></a>
### Trang 18. Đặc trưng cạnh: ý tưởng

*Người nói: Nguyễn Thái Duy (phần riêng). 20 giây; lời nói 71 tiếng (giới hạn 80).*

Đặc trưng cạnh dựa trên đạo hàm của ảnh xám. Các mặt nạ Roberts, Prewitt, Sobel xấp xỉ đạo hàm bậc một, còn Laplacian là đạo hàm bậc hai; độ lớn gradient sáng lên ở biên quả và ở các vết thâm, như bốn ảnh trong hình. Đặc trưng này chỉ mô tả hình dạng và vị trí biên, hoàn toàn không có màu, nên bổ sung cho đặc trưng màu.

<a id="trang-19"></a>
### Trang 19. Đặc trưng cạnh: cách nhóm áp dụng

*Người nói: Nguyễn Thái Duy (phần riêng). 32 giây; lời nói 113 tiếng (giới hạn 128).*

Cách nhóm em biến bản đồ cạnh thành vector: ảnh xám 256 nhân 256, giữ thang 0 đến 255, không chia; lọc bằng toán tử, rồi cộng độ lớn gradient theo từng hàng và từng cột, được 512 số. Mỗi số cho biết hàng hoặc cột đó có bao nhiêu cạnh, tức là dáng quả. Vì thang giá trị lớn và khác nhau giữa các chiều, nhóm em z-score từng chiều trước bộ phân lớp. Toán tử không chọn trước: cả bốn toán tử đều vào lưới. Thí nghiệm C1 cho thấy mặt nạ nhỏ như Roberts nhạy nhiễu hơn Prewitt và Sobel.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao chọn Roberts dù Roberts nhạy nhiễu (C1)?* Trả lời: Lưới L1 (KNN): Roberts 0.9550 ± 0.0147, Prewitt 0.9527 ± 0.0125, Sobel 0.9524 ± 0.0138: chênh nhỏ hơn độ lệch chuẩn, chưa đủ cơ sở phân biệt; chọn theo điểm CV cao nhất. C1 đo độ nhạy nhiễu khi thêm nhiễu Gauss vào ảnh chấm, ảnh gốc không có nhiễu đó. Bảng: PL 25.

<a id="trang-20"></a>
### Trang 20. HOG: ý tưởng

*Người nói: Nguyễn Thái Duy (phần riêng). 20 giây; lời nói 69 tiếng (giới hạn 80).*

HOG mô tả hình dạng bằng hướng của cạnh chứ không chỉ độ lớn. Ảnh được chia thành các ô nhỏ, mỗi ô đếm hướng gradient thành một histogram có trọng số là độ lớn; sau đó các ô được gom thành khối và chuẩn hóa, nên đặc trưng ít bị ảnh hưởng khi ảnh sáng hay tối hơn. Hình là HOG của chính ảnh chuối ở trang trước.

<a id="trang-21"></a>
### Trang 21. HOG: cách nhóm áp dụng

*Người nói: Nguyễn Thái Duy (phần riêng). 39 giây; lời nói 138 tiếng (giới hạn 156).*

Nhóm em giữ đúng tham số HOG của bài giảng: ảnh resize về 64 nhân 128, ô 8 nhân 8, 9 bin hướng không dấu, khối 2 nhân 2 ô, chuẩn hóa L2. Số chiều: 7 nhân 15 khối, mỗi khối 4 ô nhân 9 bin, ra 3780. Điểm khác là nhóm em tự cài HOG thay vì gọi thư viện, để bật tắt được bước chuẩn hóa khối khi làm thí nghiệm; bản tự cài đã được đối chiếu với scikit-image và lệch không đáng kể. Vì có chuẩn hóa theo khối, thang 0 đến 255 của ảnh xám không ảnh hưởng. Thí nghiệm C3 quét 12 bộ tham số: kích thước ô và kích thước ảnh tạo khác biệt, số bin thì không.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao 64 × 128, cell 8, 9 bin?* Trả lời: Tham số của bài giảng và bài báo gốc. C3 (bộ phân lớp cố định): chỉ cell và kích thước ảnh tạo khác biệt, số bin thì không. Lưới tham số HOG × bộ phân lớp là L4c (đang bổ sung). Bảng: PL 26.
- *Nếu thầy hỏi: Vì sao tự cài HOG?* Trả lời: Để thí nghiệm C2 bỏ được bước chuẩn hóa block; kết quả khớp skimage tới 2.2·10⁻⁷. Bảng: PL 25.

<a id="trang-22"></a>
### Trang 22. Logistic Regression và Linear SVM: ý tưởng

*Người nói: Nguyễn Thái Duy (phần riêng). 27 giây; lời nói 93 tiếng (giới hạn 108).*

Hai bộ phân lớp tuyến tính. Logistic Regression đã học: tìm các biên tuyến tính, đầu ra qua softmax thành xác suất của từng lớp. Linear SVM nằm ngoài bài giảng, nhưng bài giảng có nhắc cặp HOG cộng SVM: nó cũng tìm biên tuyến tính, nhưng chọn biên cách xa nhất các điểm gần biên của hai lớp, tức lề rộng nhất. Cả hai có tham số C; C lớn thì điều chuẩn yếu, mô hình bám dữ liệu train hơn. Hình dùng hai đặc trưng thật của ảnh Bangla và Champa.

<a id="trang-23"></a>
### Trang 23. Bộ phân lớp tuyến tính và ghép đặc trưng: cách nhóm áp dụng

*Người nói: Nguyễn Thái Duy (phần riêng). 46 giây; lời nói 160 tiếng (giới hạn 185).*

Hai bộ phân lớp này đều quét 5 giá trị C và z-score đặc trưng trước. Phần nhóm em tự đề xuất là cách ghép đặc trưng. HOG có 3780 chiều, histogram H-S chỉ 64 chiều. Sau z-score, mỗi chiều đóng góp như nhau vào khoảng cách, nên nếu nối thẳng thì HOG chiếm gần hết, phần màu gần như không có tiếng nói. Vì vậy nhóm em z-score từng phần, rồi chia mỗi phần cho căn bậc hai số chiều của nó; khi đó bình phương độ dài của mỗi phần đều xấp xỉ 1, nên mỗi phần đóng góp ngang nhau dù số chiều khác nhau. Cả cách này lẫn cách z-score chung đều nằm trong lưới 2280 cấu hình, để số liệu quyết định cách nào tốt hơn.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao chuẩn hóa từng phần mà không z-score chung?* Trả lời: Mỗi cách dùng C tốt nhất của chính nó: từng phần tốt hơn ở 26/30 (KNN), 26/30 (LogReg), 28/30 (Linear SVM) cặp. So ở cùng C thì đảo ngược (-0.0554, -0.0640) vì chia cho √d tương đương chia C cho d. Bảng: PL 4.
- *Nếu thầy hỏi: Vì sao LogReg mà không Linear SVM dù ngang điểm?* Trả lời: Cần xác suất cho demo và cho phân tích lỗi; hai bộ phân lớp chênh nhau nhỏ hơn độ lệch chuẩn.

**Chuyển người:** Phần phương pháp cuối là các CNN huấn luyện sẵn, do bạn Nguyễn Anh Khoa trình bày.

<a id="trang-24"></a>
### Trang 24. Transfer learning với VGG16: ý tưởng

*Người nói: Nguyễn Anh Khoa (phần riêng). 21 giây; lời nói 72 tiếng (giới hạn 84).*

Transfer learning đã học trên lớp. Thay vì học từ đầu, nhóm em lấy phần thân của VGG16 đã học trên ImageNet, dùng nó làm bộ rút đặc trưng và đóng băng, tức không cập nhật trọng số. Chỉ phần đầu mới cho bốn giống chuối được học. Nhờ vậy mô hình cần ít dữ liệu hơn nhiều, điều quan trọng với bộ dữ liệu nhỏ như của nhóm em.

<a id="trang-25"></a>
### Trang 25. VGG16: cách nhóm áp dụng

*Người nói: Nguyễn Anh Khoa (phần riêng). 33 giây; lời nói 116 tiếng (giới hạn 132).*

VGG16 nhận ảnh 224 nhân 224, thang 0 đến 255. Nhóm em trừ trung bình ImageNet của từng kênh và không chia 255, vì trọng số gốc được học với ảnh xử lý đúng như vậy; đưa ảnh khác thang vào thì thân mạng nhận phân bố khác lúc học. Trọng số gốc học trên ảnh BGR nên nhóm em đảo trục kênh của lớp tích chập đầu. Phần đầu mới giống ví dụ bài giảng: Flatten, hai lớp Dense rồi Softmax bốn lớp, khoảng 26 triệu tham số được học. Thân đóng băng nên đặc trưng chỉ cần tính một lần rồi lưu lại.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao trừ trung bình mà không chia 255?* Trả lời: Trọng số ImageNet của VGG16 được học với ảnh đã trừ trung bình kiểu caffe; đưa ảnh khác thang thì thân mạng nhận phân bố khác lúc học.
- *Nếu thầy hỏi: Vì sao tính đặc trưng thân một lần?* Trả lời: Thân đóng băng nên đặc trưng không đổi giữa các epoch; máy chỉ có CPU, chạy thân mỗi epoch mất nhiều phút.

<a id="trang-26"></a>
### Trang 26. MobileNetV3-Small: ý tưởng

*Người nói: Nguyễn Anh Khoa (phần riêng). 23 giây; lời nói 81 tiếng (giới hạn 92).*

MobileNetV3 nằm ngoài bài giảng nên em nói ngắn. Ý tưởng chính là tách một phép tích chập thường thành hai bước nhẹ: tích chập theo từng kênh riêng, rồi tích chập một nhân một để trộn các kênh; hình đếm số trọng số của hai cách. Nhờ vậy bản Small chỉ có khoảng 0.9 triệu tham số. Nhóm em chọn nó vì máy chỉ có CPU: mạng đủ nhẹ để fine-tune toàn bộ và để chạy demo.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao MobileNetV3-Small mà không mạng khác?* Trả lời: Máy chỉ có CPU: bản Small fine-tune được toàn mạng; N6: file 4.3 MB, dự đoán 12.5 ms mỗi ảnh trên CPU. Bảng: PL 33.

<a id="trang-27"></a>
### Trang 27. ResNet50: ý tưởng

*Người nói: Nguyễn Anh Khoa (phần riêng). 24 giây; lời nói 84 tiếng (giới hạn 96).*

ResNet đã gặp ở bài 10, em chỉ nhắc ý chính. Mỗi khối có một đường tắt cộng thẳng đầu vào vào đầu ra, nên khối chỉ phải học phần chênh so với đầu vào. Nhờ đường tắt, gradient truyền ngược được qua nhiều lớp, nên mạng rất sâu vẫn huấn luyện được. Nhóm em dùng ResNet50, khoảng 23.6 triệu tham số, làm đại diện cho mạng lớn, để so với MobileNetV3 nhẹ hơn khoảng 25 lần.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao ResNet50 mà không mạng lớn khác?* Trả lời: ResNet có trong bài giảng T10 và có sẵn trọng số ImageNet trong Keras; ResNet50 là bản nhỏ nhất của họ vẫn gọi là mạng sâu. Máy chỉ có CPU nên nhóm em chỉ mở băng khối conv5 khi fine-tune. Thời gian và kích thước file: bảng N6. Bảng: PL 33.

<a id="trang-28"></a>
### Trang 28. MobileNetV3 và ResNet50: cách nhóm áp dụng

*Người nói: Nguyễn Anh Khoa (phần riêng). 37 giây; lời nói 129 tiếng (giới hạn 148).*

Hai mạng này dùng trọng số ImageNet có sẵn trong Keras, và cách đưa ảnh vào khác nhau, đây là chỗ hay bị hỏi. MobileNetV3 nhận ảnh 0 đến 255 và tự đưa về khoảng âm một đến một bên trong mô hình; ResNet50 thì trừ trung bình ImageNet như VGG16, không chia 255. Nhóm em bỏ lớp phân loại một nghìn lớp, thay bằng Dropout và Softmax bốn lớp. Huấn luyện chia hai giai đoạn: giai đoạn một đóng băng thân, chỉ học phần đầu; giai đoạn hai mở băng với learning rate nhỏ, toàn mạng với MobileNetV3, chỉ khối conv5 với ResNet50. Trong cả hai giai đoạn, các lớp BatchNorm luôn giữ đóng băng.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao fine-tune sau khi đóng băng?* Trả lời: Giai đoạn 1 cho đầu mới học xong trên thân cố định; mở băng ngay từ đầu thì gradient lớn của đầu ngẫu nhiên phá trọng số ImageNet. N4: MobileNetV3 giai đoạn 1 đạt 0.987 trên val, giai đoạn 2 lr 1e-4 đạt 1.000 (bảng N4, 3 chữ số). Bảng: PL 32.
- *Nếu thầy hỏi: Vì sao giữ BatchNorm đóng băng?* Trả lời: N4 (phụ): để BN mở thì embedding đổi 82% đến 84%, đầu phân lớp của giai đoạn 1 chỉ còn đúng 4.7% đến 12.5% số ảnh. Bảng: PL 32.
- *Nếu thầy hỏi: Vì sao ResNet50 chỉ mở conv5?* Trả lời: CPU: ResNet50 mở conv5 đã mất khoảng 91 giây mỗi epoch (N4); mở toàn mạng chậm hơn nhiều. Bảng: PL 32.

<a id="trang-29"></a>
### Trang 29. Grad-CAM: ý tưởng

*Người nói: Nguyễn Anh Khoa (phần riêng). 21 giây; lời nói 74 tiếng (giới hạn 84).*

Grad-CAM nằm ngoài bài giảng. Nó lấy gradient của điểm một lớp theo các bản đồ đặc trưng của lớp tích chập cuối, lấy trung bình làm trọng số cho từng bản đồ, cộng lại rồi giữ phần dương, được bản đồ nhiệt như hình. Nhóm em dùng nó để trả lời câu hỏi: CNN nhìn quả hay nhìn nền.

**Chuyển người:** Bạn Hoàng Quốc Duy tóm tắt điểm khác biệt giữa các phương pháp.

<a id="trang-30"></a>
### Trang 30. Điểm khác biệt giữa các phương pháp

*Người nói: Hoàng Quốc Duy (phần chung). 22 giây; lời nói 76 tiếng (giới hạn 88).*

Em tóm tắt chỗ khác nhau giữa các phương pháp theo ba câu hỏi. Một, đặc trưng do người thiết kế hay do mạng tự học. Hai, đặc trưng bỏ vị trí như histogram màu, hay giữ vị trí như HOG và CNN. Ba, phải học bao nhiêu từ ảnh chuối: hướng truyền thống và VGG16 đóng băng chỉ học phần cuối, còn LeNet học mọi trọng số nên cần nhiều dữ liệu nhất.

<a id="trang-31"></a>
### Trang 31. Tiêu đề phần: Thực nghiệm

*Người nói: Hoàng Quốc Duy. Lướt qua, 0 giây.*

<a id="trang-32"></a>
### Trang 32. 4.1 Dataset: nguồn ảnh

*Người nói: Hoàng Quốc Duy (phần chung). 33 giây; lời nói 115 tiếng (giới hạn 132).*

Nhóm em dùng bộ dữ liệu có sẵn BananaImageBD, phiên bản 2 trên Mendeley Data, giấy phép CC BY; nhóm em không tự thu thập ảnh. Mỗi ảnh là một quả chuối đặt trên giấy trắng, chụp bằng điện thoại. Tổng cộng 2471 ảnh gốc của bốn giống, và dữ liệu lệch lớp: Champa Kola nhiều nhất với 994 ảnh, gấp 2.2 lần Bangla Kola; đây là lý do nhóm em dùng macro-F1 ở trang sau. Bảng trên slide so hai phiên bản: phiên bản 1 có thêm 41 ảnh Champa; nhóm em đã thử thêm chúng vào phần huấn luyện và không thấy cải thiện.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao dùng Version 2 mà không Version 1?* Trả lời: D2: thêm 41 ảnh chỉ có ở Version 1 (đều là Champa Kola) vào phần huấn luyện của 4 cấu hình truyền thống, macro-F1 5-fold CV đổi từ -0.0019 đến +0.0005, nhỏ hơn độ lệch chuẩn giữa các fold; Version 2 là bản tác giả cập nhật sau. Bảng: PL 2.
- *Nếu thầy hỏi: Vì sao không dùng bản Augmented có sẵn?* Trả lời: D1: tăng cường rồi mới chia tập thì bản sao của ảnh test nằm trong train; Hist HSV + KNN bị thổi phồng accuracy khoảng 0.02 (bảng D1, 3 chữ số). Nhánh T dùng bản Augmented chia đúng cách: không cải thiện trên ảnh gốc. Bảng: PL 22.

<a id="trang-33"></a>
### Trang 33. 4.1 Dataset: chia train / val / test

*Người nói: Hoàng Quốc Duy (phần chung). 27 giây; lời nói 96 tiếng (giới hạn 108).*

Nhóm em chia dữ liệu đúng một lần rồi giữ cố định: 70 phần trăm train, 15 phần trăm val, 15 phần trăm test, phân tầng theo lớp để tỉ lệ bốn giống như nhau ở cả ba tập, seed 42. Hai hướng chọn cấu hình khác nhau. Hướng truyền thống dùng 5-fold cross-validation trên train cộng val. CNN học trên train và chọn trên val, vì huấn luyện mỗi cấu hình CNN 5 lần là quá tốn trên CPU. Tập test chỉ dùng để chấm cấu hình đã chọn.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao chọn theo CV mà không theo điểm test?* Trả lời: L3 chấm thêm cả 2280 cấu hình trên test chỉ để kiểm chứng: trong từng họ đặc trưng đơn, chọn theo test lạc quan hơn chọn theo CV (màu +0.0035, cạnh +0.0090, HOG +0.0035), còn cấu hình ghép chọn theo CV đạt 1.0000 trên test. Bảng: PL 12.
- *Nếu thầy hỏi: Vì sao 70/15/15 và 5 fold?* Trả lời: Tỉ lệ và seed đặt ở src/params.py (SPLIT, SEED, N_FOLDS). Val 371 ảnh đủ để chọn cấu hình CNN; 5 fold cho độ lệch chuẩn giữa các fold làm thước đo "chưa đủ cơ sở phân biệt".

<a id="trang-34"></a>
### Trang 34. 4.2 Độ đo đánh giá

*Người nói: Hoàng Quốc Duy (phần chung). 27 giây; lời nói 93 tiếng (giới hạn 108).*

Các độ đo này đã học nên em không nhắc lại. Nhóm em lấy macro-F1 làm chỉ số chính vì dữ liệu lệch lớp: bộ phân lớp chỉ đoán lớp đông nhất có accuracy 0.4024, nhưng macro-F1 chỉ 0.1435. Thứ nhóm em thêm là khoảng tin cậy 95 phần trăm bằng bootstrap: lấy mẫu lại 371 ảnh test 2000 lần, để biết chênh lệch giữa hai mô hình có vượt sai số lấy mẫu không.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Macro-F1 khác accuracy ở đâu?* Trả lời: I1: bộ phân lớp luôn đoán lớp đông nhất có accuracy 0.4024 nhưng macro-F1 chỉ 0.1435. Ví dụ đọc ma trận nhầm lẫn: PL 1. Bảng: PL 1.

<a id="trang-35"></a>
### Trang 35. 4.3 Đặc trưng màu: chọn cấu hình trên dev

*Người nói: Hoàng Quốc Duy (phần riêng). 45 giây; lời nói 157 tiếng (giới hạn 181).*

Sang phần thực nghiệm của em. Mỗi ô trong bảng là cấu hình tốt nhất của một cặp đặc trưng và bộ phân lớp, lấy trong lưới 270 cấu hình, chấm bằng 5-fold cross-validation trên train cộng val. KNN thắng rõ ở đặc trưng ít chiều như moment màu, còn với histogram HSV thì Logistic Regression nhỉnh hơn. Với KNN, cả 6 đặc trưng màu đều tốt nhất ở k bằng 1. Phương án chọn là Hist HSV (8,8,8) + LogReg C=0.1, đạt 0.9913. Ô thứ hai là Linear SVM trên Hist HSV, đạt 0.9903, chênh nhỏ hơn độ lệch chuẩn, nên hai ô này chưa đủ cơ sở phân biệt; nhóm em giữ ô có điểm CV cao nhất.

**Thí nghiệm bổ sung của trang này** (L6: số bin histogram × bộ phân lớp):

- Khi chưa có kết quả, nói thêm: "Thí nghiệm bổ sung L6 nhóm em đã viết code và ghi trước quy tắc chọn, kết quả đang chờ chạy."
- Khi đã có kết quả L6: câu này tự sinh từ `results/L6/table_rule.md` khi dựng lại sau khi chạy L6.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao KNN dùng k = 1?* Trả lời: L1, so từng cặp cấu hình chỉ khác k: k = 3, 5, 7, 9 kém k = 1 ở 89.8% đến 97.5% số cặp. Điều kiện: mỗi quả chụp nhiều mặt nên láng giềng gần nhất thường là ảnh khác của chính quả đó. Bảng: PL 3.
- *Nếu thầy hỏi: Vì sao Manhattan trên z-score?* Trả lời: Manhattan hơn Euclidean (cùng z-score) ở 92.1% số cặp, trung bình +0.0230; z-score hơn vector đơn vị ở 85.5% số cặp. Bảng: PL 3.
- *Nếu thầy hỏi: Vì sao ưu tiên điểm gần?* Trả lời: Hơn bình chọn số đông ở 78.1% số cặp, kém ở 1.5% (k = 1 thì hai cách trùng nhau). Bảng: PL 3.

<a id="trang-36"></a>
### Trang 36. 4.3 Đặc trưng màu: đánh giá trên test

*Người nói: Hoàng Quốc Duy (phần riêng). 11 giây; lời nói 37 tiếng (giới hạn 44).*

Học lại trên train cộng val rồi chấm test: đúng 369 trên 371 ảnh, macro-F1 0.9941; ma trận nhầm lẫn chỉ có hai ô ngoài đường chéo.

<a id="trang-37"></a>
### Trang 37. 4.3 Đặc trưng màu: phân tích lỗi

*Người nói: Hoàng Quốc Duy (phần riêng). 22 giây; lời nói 77 tiếng (giới hạn 88).*

Đặc trưng màu chỉ sai 2 ảnh, và cả hai lỗi giải thích được bằng chính tính chất của histogram. Ảnh Sagor bị đoán thành Champa có quả chiếm gần hết khung và nhiều mảng thâm đen, nên phân bố màu lệch hẳn khỏi ảnh Sagor thường gặp. Ảnh Bangla bị đoán thành Sabri có quả rất nhỏ, phần lớn histogram là màu nền; mô hình cũng không chắc, xác suất chỉ 0.5519.

<a id="trang-38"></a>
### Trang 38. 4.3 Tách nền: mô hình nhìn quả hay nhìn nền?

*Người nói: Hoàng Quốc Duy (phần riêng). 34 giây; lời nói 118 tiếng (giới hạn 136).*

Histogram màu tính trên cả ảnh, nên em tự thiết kế thực nghiệm này để xem mô hình nhìn quả hay nhìn nền: giữ nguyên cấu hình, chỉ đổi vùng ảnh. Với đặc trưng màu vừa chốt, chỉ vùng chuối đạt 0.9639, còn chỉ vùng nền vẫn đạt 0.9335. Với HOG và cấu hình ghép của bạn Nguyễn Thái Duy, chỉ vùng nền còn cao hơn chỉ vùng chuối. Nghĩa là mỗi giống được chụp với nền và cỡ quả riêng, và mô hình học cả điều đó.

**Thí nghiệm bổ sung của trang này** (L5: tách nền, cắt vùng quả × lưới bộ phân lớp):

- Khi chưa có kết quả, nói thêm: "Thí nghiệm bổ sung L5 nhóm em đã viết code và ghi trước quy tắc chọn, kết quả đang chờ chạy."
- Khi đã có kết quả L5: câu này tự sinh từ `results/L5/table_rule.md` khi dựng lại sau khi chạy L5.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Tách nền rồi kết quả tăng hay giảm?* Trả lời: S2: chỉ vùng chuối thấp hơn toàn ảnh, vì mô hình đang dùng cả thông tin nền. L5 đưa tách nền và cắt vùng quả vào lưới (đang bổ sung). Bảng: PL 37.

<a id="trang-39"></a>
### Trang 39. 4.4 LeNet và LeNet-Dropout: chọn cấu hình trên val

*Người nói: Hoàng Quốc Duy (phần riêng). 50 giây; lời nói 174 tiếng (giới hạn 201).*

Với hai CNN học từ đầu, nhóm em chạy đủ mọi tổ hợp, mỗi ô một lần huấn luyện, chấm trên 371 ảnh val. Với a_lenet, hai yếu tố tương tác với nhau: không tăng cường thì ảnh 64 tốt nhất, còn ảnh 128 khớp hết train và tụt điểm; có tăng cường thì ảnh 128 lại tốt nhất, đạt 0.9802. Với a_dropout, kết quả trái với dự đoán của nhóm em: bỏ Dropout lại cao hơn ở cả hai mức tăng cường; ô tốt nhất là không Dropout, có tăng cường, đạt 0.9739. Theo quy tắc ghi trước khi chạy, ô có macro-F1 val cao nhất được chốt, nên cả hai mô hình đều đổi so với cấu hình chốt ban đầu. Cột test chỉ để đối chiếu, không dùng để chọn.

**Thí nghiệm bổ sung của trang này** (L7: lr × ảnh vào × tăng cường, 3 seed):

- Khi chưa có kết quả, nói thêm: "Thí nghiệm bổ sung L7 nhóm em đã viết code và ghi trước quy tắc chọn, kết quả đang chờ chạy."
- Khi đã có kết quả L7: câu này tự sinh từ `results/L7/table_a_lenet.md` khi dựng lại sau khi chạy L7.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao ảnh 128 có tăng cường?* Trả lời: Hai yếu tố tương tác: không tăng cường thì 64 × 64 tốt nhất; có tăng cường thì 128 × 128 tốt nhất. Ảnh 128 làm mô hình có 1628216 tham số; không tăng cường thì khớp hết train (accuracy train 1.0000). Chỉ hơn chốt ban đầu 2 ảnh val, test cùng sai 7 ảnh. Bảng: PL 14.
- *Nếu thầy hỏi: Vì sao bỏ Dropout?* Trả lời: Theo số liệu: bỏ Dropout cao hơn ở cả hai mức tăng cường (Dropout làm macro-F1 val đổi -0.0113 và -0.0259) và qua 3 seed không tăng cường (N3: có Dropout 0.941 ± 0.005, không Dropout 0.953 ± 0.006, bảng 3 chữ số). Nhóm em chưa có thí nghiệm tách nguyên nhân; một khả năng là dừng sớm theo val (cộng tăng cường) đã đủ điều chuẩn nên Dropout 0.5 thành thừa, làm mô hình khớp kém đi. Không dùng lập luận "tham số nằm trước Dropout" (câu Q12 của kịch bản). Bảng: PL 31.
- *Nếu thầy hỏi: Quy tắc đổi biến thể?* Trả lời: Ghi trước khi chạy lưới: chọn theo macro-F1 val, chốt ban đầu bị thay nếu lưới cao hơn. 3/4 lần đổi chỉ chênh 0 đến 2 ảnh val, nằm trong nhiễu giữa các seed (0.005 đến 0.006); chỉ a_dropout (9 ảnh val) vượt nhiễu. L7 thêm lr và 3 seed. Bảng: PL 14.

<a id="trang-40"></a>
### Trang 40. 4.4 LeNet và LeNet-Dropout: đánh giá trên test

*Người nói: Hoàng Quốc Duy (phần riêng). 16 giây; lời nói 56 tiếng (giới hạn 64).*

Trên test, a_lenet đúng 364 ảnh, a_dropout đúng 366 ảnh trên 371. Khoảng tin cậy của hai mô hình chồng lên nhau nên nhóm em không nói mô hình nào hơn. Ma trận của a_lenet cho thấy lỗi dồn vào lớp Bangla Kola, lớp ít ảnh nhất.

<a id="trang-41"></a>
### Trang 41. 4.4 LeNet: phân tích lỗi

*Người nói: Hoàng Quốc Duy (phần riêng). 25 giây; lời nói 86 tiếng (giới hạn 100).*

a_lenet sai 7 ảnh, nhiều nhất là cặp Bangla bị đoán thành Sagor với 3 ảnh, và lỗi dồn vào lớp Bangla Kola. 4 trong 7 ảnh này cũng bị a_dropout đoán sai, tức lỗi đến từ ảnh khó. Ảnh khó nhất là Sabri_Kola_5, bị 6 trên chín mô hình đoán sai: quả to, nhiều vết đen lớn trên nền sáng. Đáng lo hơn là 4 ảnh sai với xác suất trên 0.8, tức mô hình sai mà vẫn tự tin.

<a id="trang-42"></a>
### Trang 42. 4.4 LeNet-Dropout: phân tích lỗi

*Người nói: Hoàng Quốc Duy (phần riêng). 25 giây; lời nói 87 tiếng (giới hạn 100).*

a_dropout sai 5 ảnh, ít hơn a_lenet 2 ảnh; mỗi cặp nhầm chỉ có một ảnh. Nhưng 4 trong 5 ảnh sai trùng với a_lenet: hai mạng học từ đầu cùng vấp ở những ảnh khác ảnh điển hình. Có 3 ảnh sai với xác suất trên 0.8. Bỏ Dropout, thêm tăng cường giúp bớt lỗi, nhưng không sửa được các ảnh khó này.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Biến thể chốt bỏ Dropout, sao vẫn gọi là LeNet-Dropout?* Trả lời: a_dropout là tên mô hình trong lưới L2; ngoài Dropout, nó khác a_lenet ở 32 bộ lọc lớp tích chập đầu (a_lenet: 6) và hai lớp Dense 128, 64 (a_lenet: 120, 84). Lưới chọn bỏ Dropout nên tên chỉ còn là tên mô hình.

**Chuyển người:** Phần thực nghiệm tiếp theo là cạnh, HOG và ghép đặc trưng, do bạn Nguyễn Thái Duy trình bày.

<a id="trang-43"></a>
### Trang 43. 4.5 Cạnh và HOG: chọn cấu hình trên dev

*Người nói: Nguyễn Thái Duy (phần riêng). 43 giây; lời nói 151 tiếng (giới hạn 173).*

Với vector cạnh, KNN thắng rõ bộ phân lớp tuyến tính, và Roberts đứng đầu với 0.9550. Nhưng Roberts, Prewitt, Sobel chỉ nằm trong khoảng 0.9524 đến 0.9550, chênh nhỏ hơn độ lệch chuẩn, nên nhóm em không nói Roberts tốt hơn; nó chỉ có điểm CV cao nhất. Với HOG thì ngược lại, bộ phân lớp tuyến tính nhỉnh hơn; phương án chọn là HOG với Logistic Regression, đạt 0.9861. HOG cao hơn hẳn vector cạnh vì nó giữ hướng của cạnh theo từng ô, còn vector cạnh chỉ cộng theo hàng và cột. Riêng Laplacian, là đạo hàm bậc hai, thấp nhất khi dùng KNN: 0.9406.

**Thí nghiệm bổ sung của trang này** (L4c: tham số HOG × bộ phân lớp):

- Khi chưa có kết quả, nói thêm: "Thí nghiệm bổ sung L4c nhóm em đã viết code và ghi trước quy tắc chọn, kết quả đang chờ chạy."
- Khi đã có kết quả L4c: câu này tự sinh từ `results/L4c/table_rule.md` khi dựng lại sau khi chạy L4c.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao vector cạnh dùng KNN k = 1?* Trả lời: L1, so từng cặp cấu hình chỉ khác k: k = 3, 5, 7, 9 kém k = 1 ở 89.8% đến 97.5% số cặp. Mỗi quả chụp nhiều mặt nên láng giềng gần nhất thường là ảnh khác của chính quả đó; với quả chưa từng thấy, k tốt nhất có thể khác. Bảng: PL 3.
- *Nếu thầy hỏi: Vì sao Manhattan?* Trả lời: Manhattan hơn Euclidean (cùng z-score) ở 92.1% số cặp, trung bình +0.0230; riêng Cạnh Roberts với KNN: 0.9116 lên 0.9550. Euclidean bình phương từng hiệu nên vài chiều lệch lớn chi phối khoảng cách. Bảng: PL 3.
- *Nếu thầy hỏi: Sao chỗ ghi "ưu tiên điểm gần", chỗ ghi "bình chọn số đông"?* Trả lời: k = 1 thì chỉ có một láng giềng nên hai cách bình chọn cho cùng kết quả, cùng điểm. Trên toàn lưới, ưu tiên điểm gần hơn ở 78.1%, bằng ở 20.4% (các cấu hình k = 1), kém ở 1.5% số cặp. Bảng: PL 3.

<a id="trang-44"></a>
### Trang 44. 4.5 Cạnh và HOG: đánh giá trên test

*Người nói: Nguyễn Thái Duy (phần riêng). 11 giây; lời nói 40 tiếng (giới hạn 44).*

Trên test, vector cạnh đúng 359 ảnh, HOG đúng 368 ảnh trên 371, cùng thứ tự với cross-validation. Ma trận bên dưới cho thấy lỗi của vector cạnh dồn vào lớp Sagor Kola.

<a id="trang-45"></a>
### Trang 45. 4.5 Vector cạnh: phân tích lỗi

*Người nói: Nguyễn Thái Duy (phần riêng). 28 giây; lời nói 98 tiếng (giới hạn 112).*

Vector cạnh sai 12 ảnh, nhiều nhất trong chín mô hình, và 9 ảnh trong đó là Sagor Kola bị đoán thành Bangla hoặc Champa. Vector cạnh không có màu, chỉ có dáng quả; khi quả Sagor có dáng gần quả Bangla hay Champa thì nó không còn gì để phân biệt. Vì dùng KNN với k bằng 1 nên mô hình không có xác suất để xếp lỗi theo độ tự tin; đủ mọi ảnh sai có ở phụ lục. Vì vậy nhóm em ghép màu với đặc trưng hình dạng, ở phần ghép đặc trưng.

<a id="trang-46"></a>
### Trang 46. 4.5 HOG: phân tích lỗi

*Người nói: Nguyễn Thái Duy (phần riêng). 22 giây; lời nói 78 tiếng (giới hạn 88).*

HOG chỉ sai 3 ảnh. Ảnh Sabri_Kola_5 bị đoán thành Sagor với xác suất 0.8957; đây là ảnh bị 6 trên chín mô hình đoán sai, quả to và nhiều vết đen, không giống quả Sabri thường gặp. Hai lỗi còn lại là nhầm qua lại giữa Sagor và Bangla, cũng là cặp nhầm nhiều nhất khi cộng lỗi của cả chín mô hình, và cả hai đều có xác suất thấp.

<a id="trang-47"></a>
### Trang 47. 4.5 Ghép đặc trưng: chọn cấu hình trên dev

*Người nói: Nguyễn Thái Duy (phần riêng). 49 giây; lời nói 172 tiếng (giới hạn 197).*

Nhóm em ghép mỗi đặc trưng màu với mỗi đặc trưng hình dạng; hình là điểm tốt nhất của từng cặp. Cột HOG đậm nhất: ghép với HOG tăng điểm ở mọi đặc trưng màu, còn ghép với vector cạnh hầu như không giúp. Về cách ghép nhóm em đề xuất: khi mỗi cách dùng C tốt nhất của nó, chuẩn hóa từng phần hơn z-score chung ở 26 trên 30 cặp với Logistic Regression và 28 trên 30 cặp với Linear SVM. Phương án chọn là histogram H-S ghép HOG, Logistic Regression C=100, chuẩn hóa từng phần, đạt 0.9964, đứng hạng 1 trong 2280 cấu hình. Có 17 cấu hình nằm trong một độ lệch chuẩn, nên nhóm em không nói nó hơn hẳn các cấu hình đó.

**Thí nghiệm bổ sung của trang này** (L4a: C mở rộng của LogReg, Linear SVM; L4b: ghép 3 phần màu + cạnh + HOG):

- Khi chưa có kết quả, nói thêm: "Thí nghiệm bổ sung L4a, L4b nhóm em đã viết code và ghi trước quy tắc chọn, kết quả đang chờ chạy."
- Khi đã có kết quả L4a: câu này tự sinh từ `results/L4a/table_rule.md` khi dựng lại sau khi chạy L4a.
- Khi đã có kết quả L4b: câu này tự sinh từ `results/L4b/table_rule.md` khi dựng lại sau khi chạy L4b.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao C = 100?* Trả lời: C tốt nhất của chuẩn hóa từng phần nằm ở biên trên của lưới (C = 100) ở phần lớn số cặp: đây là hạn chế đã ghi; L4a mở rộng C. Bảng: PL 5.
- *Nếu thầy hỏi: Vì sao ghép với HOG mà không với vector cạnh?* Trả lời: Ghép với HOG tăng điểm ở 6/6 đặc trưng màu; ghép với vector cạnh hầu như không giúp (hình ma trận). Bảng: PL 6.
- *Nếu thầy hỏi: Ghép cả ba (màu + cạnh + HOG) thì sao?* Trả lời: Đang bổ sung: L4b.
- *Nếu thầy hỏi: Vì sao chọn theo CV mà không theo test?* Trả lời: L3: chọn theo test lạc quan hơn; cấu hình chọn theo CV đã đạt 1.0000 trên test. Bảng: PL 12.

<a id="trang-48"></a>
### Trang 48. 4.5 Ghép đặc trưng: đánh giá trên test

*Người nói: Nguyễn Thái Duy (phần riêng). 10 giây; lời nói 36 tiếng (giới hạn 40).*

Trên test, cấu hình ghép đúng cả 371 trên 371 ảnh; ma trận nhầm lẫn chỉ có đường chéo. Vì không có ảnh sai, trang sau em xem lỗi trên cross-validation.

<a id="trang-49"></a>
### Trang 49. 4.5 Ghép đặc trưng: phân tích lỗi

*Người nói: Nguyễn Thái Duy (phần riêng). 31 giây; lời nói 109 tiếng (giới hạn 124).*

Vì không sai ảnh test nào, em xem ảnh sai out-of-fold của cross-validation: mỗi ảnh train cộng val được đoán bởi mô hình chưa từng thấy nó, và có 7 trên 2100 ảnh bị sai. Các ảnh sai đều khác ảnh điển hình của lớp: một ảnh Champa có nền trắng gần như không bóng, hai ảnh có quả gần như đen toàn bộ. Tức lỗi còn lại nằm ở ảnh bất thường, không dồn vào một cặp lớp nào.

**Chuyển người:** Bạn Nguyễn Anh Khoa sẽ trình bày các CNN huấn luyện sẵn và kiểm tra lại câu hỏi quả hay nền trên CNN.

<a id="trang-50"></a>
### Trang 50. 4.6 VGG16: chọn cấu hình trên val

*Người nói: Nguyễn Anh Khoa (phần riêng). 34 giây; lời nói 119 tiếng (giới hạn 136).*

Với VGG16, thứ cần chọn là learning rate của phần đầu mới; nhóm em quét 4 mức, từ 1e-5 đến 1e-2. Mức 1e-5 quá nhỏ, chỉ đạt 0.9413 trên val. Cao nhất trên val là 1e-2 với 0.9907, nhỉnh hơn 1e-3 với 0.9895. Theo quy tắc chọn theo val, nhóm em chốt 1e-2, dù trên test nó sai 5 ảnh, còn 1e-3 sai 4 ảnh.

**Thí nghiệm bổ sung của trang này** (L8a: VGG16 có tăng cường; L8b: VGG16 fine-tune block5):

- Khi chưa có kết quả, nói thêm: "Thí nghiệm bổ sung L8a, L8b nhóm em đã viết code và ghi trước quy tắc chọn, kết quả đang chờ chạy."
- Khi đã có kết quả L8a: câu này tự sinh từ `results/L8a/table_a_vgg16.md` khi dựng lại sau khi chạy L8a.
- Khi đã có kết quả L8b: câu này tự sinh từ `results/L8b/table_a_vgg16.md` khi dựng lại sau khi chạy L8b.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao lr 1e-2 dù trên test kém lr 1e-3 một ảnh?* Trả lời: Quy tắc ghi trước: chọn theo val. lr 1e-2: val 0.9907, test 0.9836 (5 ảnh sai); lr 1e-3: val 0.9895, test 0.9861 (4 ảnh sai). Chọn theo test là cách làm lạc quan; hai ô chênh trong nhiễu. Bảng: PL 14.
- *Nếu thầy hỏi: VGG16 có thử tăng cường ảnh không?* Trả lời: Nói thật: chưa (đặc trưng thân tính sẵn). L8a (tăng cường ngoại tuyến) và L8b (mở băng block5) đang bổ sung.

<a id="trang-51"></a>
### Trang 51. 4.6 MobileNetV3 và ResNet50: chọn cấu hình trên val

*Người nói: Nguyễn Anh Khoa (phần riêng). 38 giây; lời nói 133 tiếng (giới hạn 152).*

Với hai mạng hướng B, lưới là learning rate của giai đoạn fine-tune nhân có hay không tăng cường; dòng dưới bảng là giai đoạn đóng băng, để thấy fine-tune được thêm bao nhiêu. Mọi ô fine-tune đều rất cao, sai từ 0 đến 2 ảnh val. MobileNetV3 chọn learning rate 1e-4, có tăng cường, đạt 1.0000. ResNet50 có 3 ô cùng đạt 1.0000, nên nhóm em phân xử bằng loss val thấp nhất. Mỗi ô mới chạy một seed, nên chênh lệch nhỏ cỡ này nằm trong nhiễu.

**Thí nghiệm bổ sung của trang này** (L8c: hướng B: lr của giai đoạn đóng băng; L8d: 3 seed cho VGG16, MobileNetV3, ResNet50; L9: embedding ImageNet × lưới bộ phân lớp):

- Khi chưa có kết quả, nói thêm: "Thí nghiệm bổ sung L8c, L8d, L9 nhóm em đã viết code và ghi trước quy tắc chọn, kết quả đang chờ chạy."
- Khi đã có kết quả L8c: câu này tự sinh từ `results/L8c/table_b_mobilenetv3.md` khi dựng lại sau khi chạy L8c.
- Khi đã có kết quả L8d: câu này tự sinh từ `results/L8d/table_a_vgg16.md` khi dựng lại sau khi chạy L8d.
- Khi đã có kết quả L9: câu này tự sinh từ `results/L9/table_rule.md` khi dựng lại sau khi chạy L9.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao lr nhỏ khi fine-tune?* Trả lời: N4: MobileNetV3 lr 1e-3 dao động, macro-F1 val tụt tới 0.917 giữa chừng; lr 1e-4 ổn định. Bảng: PL 32.
- *Nếu thầy hỏi: Chênh 0.001 trên val có ý nghĩa không? Mấy seed?* Trả lời: Nói thật: mỗi ô 1 seed; nhiễu giữa các seed khoảng 0.005 đến 0.006 (N3). L8d chạy 3 seed (đang bổ sung).
- *Nếu thầy hỏi: Fine-tune hơn đóng băng bao nhiêu?* Trả lời: Xem dòng giai đoạn 1 dưới bảng: mức tăng nhỏ vì giai đoạn 1 đã cao.

<a id="trang-52"></a>
### Trang 52. 4.6 VGG16, MobileNetV3, ResNet50: đánh giá trên test

*Người nói: Nguyễn Anh Khoa (phần riêng). 23 giây; lời nói 81 tiếng (giới hạn 92).*

Trên test, MobileNetV3 đúng cả 371 ảnh, ResNet50 sai 1 ảnh, VGG16 sai 5 ảnh. Khoảng tin cậy của MobileNetV3 và ResNet50 chồng lên nhau nên nhóm em không nói mạng nào hơn. Riêng VGG16, cận trên khoảng tin cậy chỉ 0.9966, nằm hẳn dưới một; VGG16 đóng băng thân và chỉ học phần đầu, nó sai nhiều hơn hai mạng fine-tune.

<a id="trang-53"></a>
### Trang 53. 4.6 VGG16: phân tích lỗi

*Người nói: Nguyễn Anh Khoa (phần riêng). 22 giây; lời nói 78 tiếng (giới hạn 88).*

VGG16 sai 5 ảnh, đều là ảnh Bangla và Sabri. Điều đáng lo là mô hình sai rất tự tin: xác suất của lớp sai từ 0.9999 trở lên ở cả 5 ảnh, nên dùng ngưỡng xác suất cũng không phát hiện được các lỗi này. Ảnh Sabri_Kola_267 có quả rất nhỏ trong khung, còn Sabri_Kola_5 là ảnh khó đã gặp ở các mô hình khác.

<a id="trang-54"></a>
### Trang 54. 4.6 MobileNetV3: phân tích lỗi

*Người nói: Nguyễn Anh Khoa (phần riêng). 27 giây; lời nói 94 tiếng (giới hạn 108).*

MobileNetV3 không sai ảnh nào, nên em xem sáu ảnh test mô hình kém chắc chắn nhất. Xác suất lớp đúng thấp nhất vẫn là 0.8664, và chỉ 12 trên 371 ảnh dưới 0.99; ảnh Sabri_Kola_5 cũng nằm trong nhóm này. Nhưng đúng hết trên test chưa có nghĩa là mô hình nhìn đúng chỗ: khi ghép quả lên nền của ảnh lớp khác, macro-F1 chỉ còn 0.7939. Em sẽ phân tích ở trang Grad-CAM.

<a id="trang-55"></a>
### Trang 55. 4.6 ResNet50: phân tích lỗi

*Người nói: Nguyễn Anh Khoa (phần riêng). 15 giây; lời nói 52 tiếng (giới hạn 60).*

ResNet50 chỉ sai 1 ảnh, chính là Sabri_Kola_5, ảnh bị 6 trên chín mô hình đoán sai, và lần này xác suất chỉ 0.5597, tức mô hình cũng không chắc. Ảnh này có quả to, nhiều vết đen, khác hẳn quả Sabri thường gặp.

<a id="trang-56"></a>
### Trang 56. 4.6 Lệch lớp: có cần xử lý?

*Người nói: Nguyễn Anh Khoa (phần riêng). 19 giây; lời nói 68 tiếng (giới hạn 76).*

Dữ liệu lệch lớp nên nhóm em thử ba cách xử lý: trọng số lớp, lấy mẫu lại và tăng cường riêng lớp ít, chỉ áp lên phần huấn luyện. Với MobileNetV3, cả bốn cách đều đạt 1.0000; với VGG16, chênh lệch giữa các cách nhỏ và không theo một chiều. Vì vậy mô hình cuối không xử lý lệch lớp.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao mô hình cuối không xử lý lệch lớp?* Trả lời: I2: ở mô hình mạnh, các cách xử lý không tác động; ở mô hình yếu (Cạnh Sobel + LogReg), chúng đổi precision lấy recall. Bảng: PL 35.

<a id="trang-57"></a>
### Trang 57. 4.6 Grad-CAM và thay nền: CNN nhìn vào đâu?

*Người nói: Nguyễn Anh Khoa (phần riêng). 39 giây; lời nói 138 tiếng (giới hạn 156).*

Cùng câu hỏi bạn Hoàng Quốc Duy đặt ra, em kiểm tra trên CNN. Hình là một ảnh test Sabri: ở ảnh gốc, Grad-CAM tập trung vào quả; xóa quả đi, mô hình vẫn đoán Sabri và bản đồ nhiệt chuyển ra nền. Để đo bằng số trên cả tập test, em xóa quả chuối khỏi mọi ảnh: MobileNetV3 vẫn đạt 0.6826, trong khi đoán ngẫu nhiên chỉ khoảng 0.25. Khi ghép quả lên nền của ảnh lớp khác, điểm còn 0.7939. Cách khắc phục nhóm em thử là thêm ảnh train có nền thay ngẫu nhiên: ảnh gốc vẫn đúng hết, và nền hoán đổi lên lại 0.9751.

**Chuyển người:** Bạn Hoàng Quốc Duy tổng hợp kết quả của cả chín mô hình.

<a id="trang-58"></a>
### Trang 58. 4.7 So sánh 9 mô hình trên test (371 ảnh)

*Người nói: Hoàng Quốc Duy (phần chung). 33 giây; lời nói 117 tiếng (giới hạn 132).*

Bảng tổng hợp chín mô hình trên cùng 371 ảnh test. Có hai cấu hình độc lập, một truyền thống và một CNN, cùng đúng toàn bộ: histogram H-S ghép HOG với Logistic Regression, và MobileNetV3-Small fine-tune. Khoảng tin cậy của đặc trưng màu, HOG, ResNet50 đều chạm tới một, chồng lên hai cấu hình này, nên nhóm em không xếp hạng trong nhóm dẫn đầu. Khoảng tin cậy của vector cạnh, LeNet, LeNet-Dropout, VGG16 thì nằm hẳn dưới một. Con số tuyệt đối này chỉ đúng trên bộ dữ liệu này, vì như hai bạn đã trình bày, mô hình dựa một phần vào nền.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Vì sao macro-F1 là chỉ số chính?* Trả lời: Dữ liệu lệch lớp 2.2 lần; macro-F1 cho mỗi lớp trọng số như nhau (I1).
- *Nếu thầy hỏi: Hai mô hình đạt 1.0000 có phải hoàn hảo không?* Trả lời: Không: chỉ đúng trên bộ dữ liệu này. Chỉ nhìn nền vẫn đạt 0.9335 đến 0.9862 (S2, truyền thống); MobileNetV3 trên ảnh nền hoán đổi còn 0.7939 (trang Grad-CAM và thay nền). Với 0/371 ảnh sai, cận trên 95% của tỉ lệ lỗi thật vẫn khoảng 0.8% (quy tắc 3/n).

<a id="trang-59"></a>
### Trang 59. 4.8 Thực nghiệm khác với tài liệu tham khảo

*Người nói: Hoàng Quốc Duy (phần chung). 34 giây; lời nói 120 tiếng (giới hạn 136).*

Bài báo trên cùng bộ dữ liệu chia fold trên bản đã tăng cường, nên ảnh gốc và bản tăng cường của nó có thể nằm ở hai phía. Nhóm em chạy lại cả hai cách chia và đo được cách của bài báo thổi phồng accuracy ở 19 trên 19 tổ hợp. Phương pháp chính của bài báo là ViT cộng SVM; nhóm em tái hiện được 99.49 phần trăm, gần con số công bố 99.70 phần trăm. Ngoài ra nhóm em có các thí nghiệm bài báo không làm: đo rò rỉ dữ liệu, kiểm tra mô hình nhìn quả hay nhìn nền, và lưới chọn cấu hình đầy đủ.

**Nếu thầy hỏi** (không có trên slide; trả lời khi bị hỏi, hoặc nói thêm nếu còn thời gian):

- *Nếu thầy hỏi: Phần của Hoàng Quốc Duy khác tài liệu ở đâu?* Trả lời: D1 và nhánh T: đo rò rỉ khi tăng cường trước khi chia tập; bài báo dùng bản Augmented chia ngẫu nhiên; kiểm tra thiên lệch nền bằng tách nền (S2, L5). Bảng: PL 22.
- *Nếu thầy hỏi: Phần của Nguyễn Thái Duy khác tài liệu ở đâu?* Trả lời: Lưới 2280 cấu hình (L1), cách ghép chuẩn hóa từng phần do nhóm đề xuất, và đo mức lạc quan khi chọn theo test (L3).
- *Nếu thầy hỏi: Phần của Nguyễn Anh Khoa khác tài liệu ở đâu?* Trả lời: Tái hiện đúng giao thức bài báo (nhánh B): ViT + SVM 99.49% (công bố 99.70%); giữ nhóm theo ảnh gốc còn 99.20%. Thêm Grad-CAM và phép thay nền trên CNN. Bảng: PL 47.

<a id="trang-60"></a>
### Trang 60. 4.9 Chương trình demo

*Người nói: Hoàng Quốc Duy (phần chung). 80 giây; lời nói 193 tiếng (giới hạn 322).*

Nhóm em xin chạy chương trình demo, viết bằng Gradio; mô hình mặc định là MobileNetV3-Small. [Tab 1. Dự đoán: bấm ảnh ví dụ Sabri Kola, bấm Dự đoán.] Đây là một ảnh trong tập test. Chương trình trả về giống Sabri Kola, kèm xác suất của bốn lớp và thời gian dự đoán; trên CPU, mỗi ảnh mất khoảng 12.5 mili giây. [Tab 2. So sánh mô hình: bấm ảnh ví dụ Champa Kola, bấm Chạy tất cả mô hình.] Cùng một ảnh chạy qua bốn mô hình: hai CNN, mô hình học thêm ảnh thay nền và mô hình truyền thống; cả bốn cùng trả về Champa Kola. [Tab 3. Giải thích (Grad-CAM): bấm ảnh ví dụ Bangla Kola, bấm Tạo bản đồ nhiệt.] Grad-CAM cho biết mô hình dựa vào vùng nào của ảnh; vùng màu đỏ là vùng ảnh hưởng mạnh nhất tới kết quả. [Tab 6. Đánh giá theo metric: chọn LeNet, bấm Tính metric.] Tab này tính lại các độ đo trên toàn bộ tập test ngay trên máy. LeNet trong demo là biến thể đã chốt, ảnh 128 có tăng cường: accuracy 0.9811, macro-F1 0.9774, sai 7 trên 371 ảnh, khớp bảng kết quả trên test. Bên dưới là precision, recall, F1 từng lớp, ma trận nhầm lẫn và các ảnh bị đoán sai. [Nếu còn thời gian: tab 4. Thử độ bền, chọn mẫu Nhiễu σ=10.] Khi ảnh bị thêm nhiễu, dự đoán vẫn không đổi.

<a id="trang-61"></a>
### Trang 61. Tiêu đề phần: Nhận xét và kết luận

*Người nói: Hoàng Quốc Duy. Lướt qua, 0 giây.*

<a id="trang-62"></a>
### Trang 62. Nhận xét: ưu điểm và hạn chế

*Người nói: Hoàng Quốc Duy (phần chung). 41 giây; lời nói 144 tiếng (giới hạn 165).*

Về ưu điểm: hai mô hình độc lập, một truyền thống và một CNN, cùng đúng toàn bộ tập test; cấu hình chốt đứng đầu lưới 2280 cấu hình; và nhóm em đo được hai vấn đề mà chỉ nhìn accuracy sẽ không thấy, là thiên lệch theo nền và rò rỉ dữ liệu. Về hạn chế, lớn nhất là thiên lệch theo nền: chỉ nhìn vùng nền vẫn đạt từ 0.9335 đến 0.9862, nên kết quả tuyệt đối chỉ đúng trong bộ dữ liệu này. Thứ hai, mỗi quả được chụp nhiều mặt mà nhóm em chia ngẫu nhiên, nên ảnh cùng một quả có thể ở cả train và test. Thứ ba, lưới CNN mới chạy một seed mỗi ô, và vài tham số như kích thước lô chưa có lưới.

<a id="trang-63"></a>
### Trang 63. Kết luận

*Người nói: Hoàng Quốc Duy (phần chung). 28 giây; lời nói 97 tiếng (giới hạn 112).*

Nhóm em đã xây dựng được chương trình nhận diện bốn giống chuối, cấu hình tốt nhất của cả hai hướng đều đúng toàn bộ tập test. Bài học thứ nhất: phương pháp tốt khi tính chất của nó khớp với dữ liệu; histogram không biết vị trí, HOG không biết màu, ghép hai thứ thì tốt nhất. Bài học thứ hai: cách đánh giá quan trọng không kém mô hình. Nhóm em đã cố gắng nhưng vẫn còn phần chưa đạt; hướng tiếp theo là ảnh ở bối cảnh khác và chia dữ liệu theo quả.

<a id="trang-64"></a>
### Trang 64. Tài liệu tham khảo

*Người nói: Hoàng Quốc Duy (phần chung). 6 giây; lời nói 20 tiếng (giới hạn 24).*

Đây là tài liệu tham khảo, kèm khai báo dùng công cụ AI; chi tiết ở mục 7 báo cáo.

<a id="trang-65"></a>
### Trang 65. Cảm ơn thầy và các bạn đã lắng nghe

*Người nói: Hoàng Quốc Duy (phần chung). 5 giây; lời nói 19 tiếng (giới hạn 20).*

Nhóm em xin hết. Cảm ơn thầy và các bạn đã lắng nghe; nhóm em xin nhận câu hỏi.

## 3. Kịch bản demo (80 giây, trang 60)

Lời nói của demo nằm ở trang 60 phía trên (các chỉ dẫn thao tác trong ngoặc vuông). Mục này là phần chuẩn bị và cách xử lý khi bị yêu cầu chạy ảnh khác.

Chuẩn bị trước buổi báo cáo:

- Mở sẵn chương trình bằng `python app/app.py`, mở trình duyệt ở http://127.0.0.1:7860. Lần dự đoán đầu của mỗi mô hình mất vài giây để nạp, nên bấm thử một lần trước khi lên trình bày.
- Ở tab 6, bấm sẵn **Tính metric** một lần cho tập test để lần bấm trên lớp ra kết quả ngay.
- Chỉ dùng các ảnh ví dụ có sẵn trong demo (4 ảnh lấy từ tập test), là những ảnh nhóm đã chạy thử và biết chắc kết quả.

| Bước | Thao tác | Ý chính khi nói |
|---|---|---|
| 1 | Tab **1. Dự đoán**: ảnh ví dụ Sabri Kola, bấm **Dự đoán** | tên giống, xác suất bốn lớp, thời gian; mô hình MobileNetV3-Small |
| 2 | Tab **2. So sánh mô hình**: ảnh ví dụ Champa Kola, bấm **Chạy tất cả mô hình** | bốn mô hình cùng trả về Champa Kola |
| 3 | Tab **3. Giải thích (Grad-CAM)**: ảnh ví dụ Bangla Kola, bấm **Tạo bản đồ nhiệt** | vùng đỏ là vùng ảnh hưởng mạnh nhất |
| 4 | Tab **6. Đánh giá theo metric**: chọn LeNet, bấm **Tính metric** | độ đo tính lại trên test, khớp bảng kết quả trên test (LeNet của demo là biến thể đã chốt: ảnh 128, có tăng cường) |
| thêm | Tab **4. Thử độ bền**, mẫu "Nhiễu σ=10" (chỉ khi còn thời gian) | dự đoán không đổi khi ảnh bị nhiễu |

**Khi thầy hoặc các bạn yêu cầu chạy một ảnh khác:**

1. Nói trước dự đoán của mình. Ảnh chuối thuộc 4 giống, một quả trên nền trơn: "Em dự đoán chương trình sẽ nhận đúng." Ảnh ngoài phạm vi (giống khác, quả khác, con vật, nải chuối, nền phức tạp): "Ảnh này nằm ngoài phạm vi bài toán. Chương trình vẫn chạy và sẽ trả về một trong bốn giống, vì đầu ra của bài toán chỉ có bốn lớp."
2. Chạy ảnh. Chương trình không báo lỗi với bất kỳ ảnh nào.
3. Khi được hỏi kết quả đúng hay sai với ảnh ngoài phạm vi: "Chương trình chạy đúng theo phát biểu bài toán: output là một trong bốn giống. Ảnh này không thuộc tập nhãn nên không có nhãn đúng để so. Muốn chương trình trả lời 'không phải bốn giống này' thì phải phát biểu lại bài toán với lớp thứ năm; phần đó nhóm em chưa làm và đã ghi trong hạn chế."
4. Không nói rằng ảnh ngoài phạm vi sẽ có xác suất thấp: mô hình chỉ chia xác suất cho 4 lớp, nên ảnh ngoài phạm vi vẫn có thể ra xác suất rất cao. Dòng nhắc "mô hình không chắc chắn" trong demo chỉ hiện khi xác suất cao nhất dưới ngưỡng `app/core.py:38` (`LOW_CONF`); ngưỡng này là quy ước của demo, không rút ra từ thí nghiệm.
5. Không tự chọn ảnh khó để chạy. Chỉ chạy ảnh ngoài kịch bản khi được yêu cầu.

## 4. Nếu thiếu thời gian (bản rút, plan_rebalance mục 4)

Các trang dưới đây vẫn để trên màn hình, chỉ nói đúng câu ở cột cuối rồi chuyển trang; các trang khác nói như mục 2. Số giây còn lại theo phần và độ lệch giữa ba phần riêng tính ở dòng dưới bảng. Trang tài liệu tham khảo không rút (câu khai báo AI phải nói đủ).

| Trang | Nội dung | Người nói | Bình thường | Bản rút | Câu nói trong bản rút (số tiếng) |
|---|---|---|---|---|---|
| 2 | Nội dung báo cáo | Hoàng Quốc Duy | 10 s | 3 s | "Bài trình bày gồm năm phần như trên slide." (9 tiếng) |
| 8 | Minh họa bài toán | Hoàng Quốc Duy | 11 s | 3 s | "Hình này minh họa phát biểu vừa nêu." (8 tiếng) |
| 10 | Tổng quan phương pháp | Hoàng Quốc Duy | 36 s | 25 s | "Nhóm em giải bài toán theo hai hướng. Hướng truyền thống: rút một feature vector do mình thiết kế, như màu, cạnh hay HOG, rồi đưa vào bộ phân lớp KNN hoặc tuyến tính. Hướng học sâu: dùng CNN, hoặc tự huấn luyện từ đầu, hoặc dùng lại mạng đã học trên ImageNet. Mỗi bạn trình bày các phương pháp mình phụ trách, theo đúng thứ tự trên slide; mỗi phương pháp có một trang ý tưởng ngắn và một trang cấu hình nhóm em dùng." (86 tiếng) |
| 11 | Đặc trưng màu: ý tưởng | Hoàng Quốc Duy | 16 s | 6 s | "Đặc trưng màu đếm tỉ lệ điểm ảnh theo từng khoảng màu, bỏ vị trí và gồm cả màu nền." (20 tiếng) |
| 13 | KNN: ý tưởng | Hoàng Quốc Duy | 12 s | 8 s | "KNN không học tham số nào: nó lưu toàn bộ ảnh train, gặp ảnh mới thì tìm các ảnh train gần nhất và lấy nhãn theo bỏ phiếu." (28 tiếng) |
| 15 | Tách nền (phân đoạn): ý tưởng và cách nhóm áp dụng | Hoàng Quốc Duy | 24 s | 7 s | "Tách nền là phân đoạn ảnh đã học ở bài 12; nhóm em dùng Otsu trên khoảng cách màu tới màu nền." (23 tiếng) |
| 16 | LeNet: ý tưởng | Hoàng Quốc Duy | 13 s | 10 s | "LeNet là mạng tích chập nhỏ đã học trên lớp: các lớp tích chập và gộp xen kẽ để rút đặc trưng, cuối cùng là các lớp kết nối đầy đủ để phân lớp." (34 tiếng) |
| 18 | Đặc trưng cạnh: ý tưởng | Nguyễn Thái Duy | 20 s | 5 s | "Đặc trưng cạnh dựa trên đạo hàm của ảnh xám; hình là độ lớn gradient của bốn toán tử." (19 tiếng) |
| 20 | HOG: ý tưởng | Nguyễn Thái Duy | 20 s | 4 s | "HOG mô tả hình dạng bằng hướng của cạnh chứ không chỉ độ lớn." (14 tiếng) |
| 22 | Logistic Regression và Linear SVM: ý tưởng | Nguyễn Thái Duy | 27 s | 18 s | "Hai bộ phân lớp tuyến tính. Logistic Regression đã học: tìm các biên tuyến tính, đầu ra qua softmax thành xác suất của từng lớp. Linear SVM nằm ngoài bài giảng, nhưng bài giảng có nhắc cặp HOG cộng SVM: nó cũng tìm biên tuyến tính, nhưng chọn biên cách xa nhất các điểm gần biên của hai lớp, tức lề rộng nhất." (63 tiếng) |
| 27 | ResNet50: ý tưởng | Nguyễn Anh Khoa | 24 s | 6 s | "ResNet50 đã gặp ở bài 10; nhóm em dùng làm đại diện mạng lớn để so với MobileNetV3." (22 tiếng) |
| 36 | 4.3 Đặc trưng màu: đánh giá trên test | Hoàng Quốc Duy | 11 s | 3 s | "Trên test đúng 369 trên 371 ảnh." (11 tiếng) |
| 40 | 4.4 LeNet và LeNet-Dropout: đánh giá trên test | Hoàng Quốc Duy | 16 s | 6 s | "Trên test, a_lenet đúng 364 ảnh, a_dropout đúng 366 ảnh trên 371." (20 tiếng) |
| 44 | 4.5 Cạnh và HOG: đánh giá trên test | Nguyễn Thái Duy | 11 s | 5 s | "Trên test: vector cạnh đúng 359, HOG đúng 368 trên 371 ảnh." (18 tiếng) |
| 48 | 4.5 Ghép đặc trưng: đánh giá trên test | Nguyễn Thái Duy | 10 s | 7 s | "Trên test, cấu hình ghép đúng cả 371 trên 371 ảnh; ma trận nhầm lẫn chỉ có đường chéo." (23 tiếng) |
| 55 | 4.6 ResNet50: phân tích lỗi | Nguyễn Anh Khoa | 15 s | 3 s | "ResNet50 chỉ sai 1 ảnh, chính là Sabri_Kola_5." (12 tiếng) |
| 56 | 4.6 Lệch lớp: có cần xử lý? | Nguyễn Anh Khoa | 19 s | 6 s | "Nhóm em thử ba cách xử lý lệch lớp, không cách nào cải thiện ổn định nên mô hình cuối không dùng." (22 tiếng) |
| 60 | 4.9 Chương trình demo | Hoàng Quốc Duy | 80 s | 45 s | demo chỉ làm bước 1 (dự đoán) và bước 3 (Grad-CAM): "Nhóm em xin chạy chương trình demo, viết bằng Gradio; mô hình mặc định là MobileNetV3-Small. [Tab 1. Dự đoán: bấm ảnh ví dụ Sabri Kola, bấm Dự đoán.] Đây là một ảnh trong tập test. Chương trình trả về giống Sabri Kola, kèm xác suất của bốn lớp và thời gian dự đoán; trên CPU, mỗi ảnh mất khoảng 12.5 mili giây. [Tab 3. Giải thích (Grad-CAM): bấm ảnh ví dụ Bangla Kola, bấm Tạo bản đồ nhiệt.] Grad-CAM cho biết mô hình dựa vào vùng nào của ảnh; vùng màu đỏ là vùng ảnh hưởng mạnh nhất tới kết quả." (78 tiếng) |

Còn lại theo phần: phần chung 430 s; Hoàng Quốc Duy 332 s; Nguyễn Thái Duy 329 s; Nguyễn Anh Khoa 333 s. Tổng 1424 s (khoảng 23.7 phút) so với 1629 s; ba phần riêng lệch 1.2%.

Không rút các trang sau, vì chúng ứng với mục chấm trong phiếu đánh giá hoặc là chỗ cho thấy mỗi lựa chọn đều có thực nghiệm: lý do (4), phát biểu bài toán (6), dataset (32), độ đo (34), các trang "chọn cấu hình" (35, 39, 43, 47, 50, 51), thực nghiệm nhóm tự thiết kế về tách nền (38), so sánh trên test (58), khác tài liệu tham khảo (59), kết luận (63).

Nếu còn trễ hơn nữa: ở các trang "ý tưởng" còn lại chỉ nói câu đầu; mục "Nếu thầy hỏi" để dành cho phần hỏi đáp.

## 5. Câu hỏi dự trù

Mỗi câu trả lời có con số (đọc từ `results/` lúc dựng file này) và **chỗ trong code** dạng `file:dòng`. Khi thầy bảo mở code, mở đúng dòng đó; tham số nằm ở `src/params.py`. Bảng số liệu ở các trang phụ lục ghi trong câu trả lời. Danh sách dài hơn: `docs/hoi-dap-bao-ve.md`.

Nguyên tắc khi trả lời: trả lời bằng số và chỉ vào bảng hoặc dòng code; câu nào chưa có thực nghiệm thì nói thật là chưa có và chỉ thí nghiệm bổ sung tương ứng; đã trả lời đúng thì giữ câu trả lời khi bị hỏi vặn lại, chỉ đổi khi người hỏi đưa ra số liệu hay lập luận mới.

### 5.1 Chung cho cả ba người (ai cũng phải trả lời được)

**C1. Bài toán này là phân loại hay phát hiện đối tượng? Ảnh có hai quả thì sao?**
Phân loại ảnh tĩnh: input là một ảnh chụp một quả chuối, output là một trong bốn giống kèm xác suất bốn lớp. Nhóm em không định vị quả, không có khung bao. Ảnh hai quả nằm ngoài giả định, chương trình vẫn trả về đúng một nhãn. Bốn nhãn: `src/config.py:15` (`CLASS_NAMES`).

**C2. Ảnh đưa vào mô hình đang ở thang 0-255 hay 0-1?**
Tùy thành phần; bảng dưới lấy từ dòng code làm việc đó (bảng gốc: `src/params.py:102` (`INPUT_SCALE`)). Nhớ ba trường hợp CNN: LeNet chia 255 trong mô hình; VGG16 và ResNet50 trừ trung bình ImageNet, không chia 255; MobileNetV3 nhận 0-255 và tự đưa về -1…1.

| Thành phần | Thang giá trị | Nơi trong code |
|---|---|---|
| Ảnh đọc vào, mọi mô hình | RGB uint8 0-255, resize 256×256 (cv2.INTER_AREA) | `src/core/data.py:35` (`cv2.COLOR_BGR2RGB`); `src/core/data.py:37` (`interpolation=cv2.INTER_AREA`) |
| Histogram RGB/HSV/H-S | đếm trên 0-255 (H của OpenCV: 0-179), chia tổng = 1; trước bộ phân lớp: z-score | `src/features/color.py:24` (`[0, 180, 0, 256, 0, 256]`); `src/features/color.py:17` (`h / max(h.sum(), 1e-9)`); `src/models/traditional.py:32` (`[StandardScaler()]`) |
| Moment màu | H/179, S/255, V/255 → 0-1 | `src/features/color.py:42` (`1 / 179.0, 1 / 255.0, 1 / 255.0`) |
| Màu chủ đạo | RGB/255 → 0-1 | `src/features/color.py:54` (`astype(np.float32) / 255.0`) |
| Vector cạnh | ảnh xám 0-255, không chia; z-score trước bộ phân lớp | `src/features/edge.py:21` (`g = gray.astype(np.float32)`) |
| HOG | ảnh xám 0-255; chuẩn hóa L2 theo block nên không phụ thuộc thang | `src/features/hog.py:67` (`v = v / np.sqrt((v ** 2).sum(-1, keepdims=True)`) |
| a_lenet, a_dropout | 0-255 vào, lớp Rescaling(1/255) trong mô hình → 0-1 | `src/models/cnn/models.py:37` (`layers.Rescaling(1 / 255.0`) |
| a_vgg16, b_resnet50 | 0-255, trừ trung bình ImageNet từng kênh, không chia 255 | `src/models/cnn/models.py:80` (`layers.Normalization(mean=IMAGENET_MEAN_RGB`); `src/params.py:57` (`IMAGENET_MEAN_RGB`) |
| b_mobilenetv3 | 0-255 vào, mô hình tự đưa về -1…1 (include_preprocessing=True) | `src/models/cnn/models.py:115` (`include_preprocessing=True`) |

**C3. Tham số này đặt ở đâu? Seed bao nhiêu, chia tập thế nào, vì sao 70/15/15, vì sao 5 fold?**
Mọi tham số ở `src/params.py`. Seed 42 (`src/params.py:13` (`SEED`)), tỉ lệ (0.7, 0.15, 0.15) (`src/params.py:14` (`SPLIT`)), phân tầng theo lớp; lệnh chia thật ở `src/experiments/chung/split_data.py:27` (`train_test_split(df, test_size=0.30`) (giá trị trong params là bản ghi lại, test_params kiểm hai chỗ trùng nhau). Val đủ lớn để chọn cấu hình CNN mà test vẫn đủ để chấm; 5 fold (`src/params.py:15` (`N_FOLDS`)) cho độ lệch chuẩn giữa các fold để làm thước đo "chưa đủ cơ sở phân biệt", mà mỗi fold vẫn đủ ảnh của cả bốn lớp.

**C4. Cross-validation làm thế nào?**
Hướng truyền thống: 5-fold phân tầng, xáo trộn với seed cố định, trên train + val (`src/core/cv.py:19` (`StratifiedKFold(n_splits, shuffle=True, random_state=seed)`)). Mỗi fold học lại cả bước chuẩn hóa lẫn bộ phân lớp, vì z-score nằm trong pipeline (`src/models/traditional.py:75` (`return make_pipeline(*steps)`)), nên trung bình và độ lệch chuẩn của z-score chỉ tính trên phần huấn luyện của fold đó. Điểm báo cáo là trung bình ± độ lệch chuẩn macro-F1 qua các fold (`src/core/cv.py:47` (`"macro_f1_std": float(np.std(f1["clean"]))`)). CNN không chạy CV (quá tốn trên CPU): học trên train, chọn trên val.

**C5. Có rò rỉ tập test không?**
Không có cấu hình nào được chọn theo test. Truyền thống chọn bằng CV trên train + val, CNN chọn theo val (dừng sớm cũng theo val: `src/models/cnn/train.py:139` (`class F1Checkpoint`)); test chỉ chấm cấu hình đã chọn (`src/experiments/chung/final_eval.py:112` (`def main`)). Chuẩn hóa học trong từng fold (câu C4); tăng cường chỉ áp lên ảnh train. Hai điều nhóm em tự khai: thí nghiệm L3 có chấm cả lưới trên test nhưng chỉ để kiểm chứng cách chọn, làm sau khi đã chốt (PL 12); và mỗi quả chụp nhiều mặt nên ảnh cùng một quả có thể ở cả train lẫn test (PL 42). Rò rỉ kiểu bản Augmented (tăng cường trước khi chia) thì nhóm em đã đo và tránh (PL 22).

**C6. Vì sao dùng macro-F1 làm chỉ số chính?**
Dữ liệu lệch lớp (Champa Kola 994 ảnh, Bangla Kola 444 ảnh). Bộ phân lớp luôn đoán lớp đông nhất có accuracy 0.4024 nhưng macro-F1 chỉ 0.1435. Macro-F1 là trung bình F1 của bốn lớp, mỗi lớp trọng số như nhau (`src/core/metrics.py:24` (`"macro_f1": float(f1_score(y_true, y_pred, average="macro"`)), nên lớp ít ảnh bị nhận kém sẽ lộ ra. Ví dụ đọc ma trận nhầm lẫn: PL 1.

**C7. Khoảng tin cậy bootstrap tính thế nào? Vì sao cần? (độ đo nhóm thêm, phải giải thích được)**
Lấy mẫu lại có hoàn lại 371 ảnh test 2000 lần (`src/params.py:82` (`BOOTSTRAP_N`)), mỗi lần tính macro-F1, lấy phân vị 2.5% và 97.5% làm khoảng tin cậy 95% (`src/experiments/chung/final_eval.py:102` (`def bootstrap_ci`); seed 42). Cần vì tập test nhỏ: hai mô hình chênh một hai ảnh có thể chỉ do ảnh nào rơi vào test. Hai quy ước nhóm tự đặt: (1) trên CV, chênh lệch nhỏ hơn độ lệch chuẩn giữa các fold thì nói "chưa đủ cơ sở phân biệt"; (2) với thí nghiệm bổ sung, chỉ thay cấu hình đã chốt khi cấu hình mới hơn quá một độ lệch chuẩn (`src/experiments/chung/grid.py:416` (`def keep_or_replace`)). Khi mô hình đúng hết test thì khoảng bootstrap suy biến thành [1; 1]; lúc đó nói theo quy tắc 3/n: với 0 lỗi trên n ảnh, cận trên 95% của tỉ lệ lỗi thật là khoảng 3/n.

**Nếu thầy hỏi "điểm bền tính thế nào?"** (độ đo nhóm tự định nghĩa cho phần mở rộng, PL 40 trở đi): điểm bền là trung bình macro-F1 trên 6 phiên bản biến đổi của tập test: nền hoán đổi (quả ghép lên nền của ảnh lớp khác), V × 0.6, V × 1.4, nhiễu Gauss σ = 10, xoay +30°, che 25% (danh sách phép: `src/core/stress.py:12` (`STRESS = `); công thức: `src/experiments/chung/pipeline.py:152` (`"robust_score": float(np.mean(`)). Mỗi phép có trọng số như nhau; đây là biến đổi tổng hợp, không thay được ảnh chụp thật ở bối cảnh khác (báo cáo mục 5.13).

**C8. Kết quả 1.0000 có đáng tin không? Có quá khớp không?**
Đáng tin trên bộ dữ liệu này: hai mô hình độc lập (truyền thống và CNN) cùng đúng hết, và test không dùng để chọn. Nhưng không có nghĩa là mô hình nhận giống chuối hoàn hảo: chỉ nhìn vùng nền, cấu hình ghép vẫn đạt 0.9862 (S2), và MobileNetV3 trên ảnh nền hoán đổi còn 0.7939.

**C9. Phần của em khác tài liệu tham khảo ở đâu?**
Mỗi người một ý (trang 59). Quốc Duy: đo rò rỉ khi tăng cường trước khi chia (D1, nhánh T) và kiểm tra thiên lệch nền bằng tách nền (S2). Thái Duy: lưới 2280 cấu hình và cách ghép chuẩn hóa từng phần do nhóm đề xuất. Khoa: tái hiện đúng giao thức bài báo, ViT + SVM đạt 99.49% (bài báo công bố 99.70%); giữ nhóm theo ảnh gốc thì còn 99.20%; cùng Grad-CAM và phép thay nền trên CNN.

**C10. Em dùng AI vào việc gì? Dòng code này làm gì?**
Nói đúng như mục 7.3 của báo cáo (tóm tắt ở trang 64): Claude Code và Codex CLI. AI đề xuất kế hoạch đợt sửa, thiết kế thí nghiệm bổ sung L4-L9 và quy tắc chọn, dàn ý slide, câu hỏi dự trù; hỗ trợ viết và tổ chức lại code, chạy thí nghiệm, soạn nháp báo cáo, slide; rà soát chéo kết quả. Nhóm xem xét mọi đề xuất rồi mới dùng; số liệu do code của nhóm chạy trên máy của các thành viên sinh ra, cấu hình máy ghi trong `results/environment*.txt`. Mỗi người phải tự đọc hết các file trong thư mục của mình (`src/experiments/<tên>/`, các file đặc trưng hoặc mô hình mình trình bày) để giải thích được từng dòng khi được chỉ vào.

**C11. Dataset nhóm tự thu thập hay có sẵn?**
Có sẵn: BananaImageBD Version 2 của Ferdaus và cộng sự, Mendeley Data, giấy phép CC BY 4.0. Nhóm em chỉ chia lại thành train, val, test; danh sách ảnh từng tập ở `data/splits/`.

### 5.2 Hoàng Quốc Duy

**Q1. Vì sao histogram HSV dùng 8 bin mỗi kênh? 16 bin thì sao?**
(8, 8, 8) bin (`src/params.py:20` (`HSV_BINS`)). Thí nghiệm M3 (bộ phân lớp cố định): 4 bin mỗi kênh kém rõ; 16 bin mỗi kênh là 4096 chiều, phần lớn phần tử bằng 0 nên KNN giảm (PL 24). Lưới đầy đủ số bin × bộ phân lớp là thí nghiệm bổ sung L6 (((4, 4, 4), (8, 8, 8), (16, 16, 16)), `src/params.py:91` (`COLOR_BINS_GRID`)).

**Q2. Kênh H của OpenCV chạy từ đâu tới đâu? Vì sao bỏ kênh V?**
H của OpenCV với ảnh 8 bit là 0-179 (chia đôi độ), S và V 0-255; khoảng histogram khai báo ở `src/features/color.py:24` (`[0, 180, 0, 256, 0, 256]`). Bỏ V vì V là độ sáng: M2 nhân V với 0.6 thì Hist HSV sụt mạnh, Hist H-S gần như không đổi (PL 23). Hist H-S: `src/features/color.py:28` (`def hs_hist`).

**Q3. Histogram có chuẩn hóa không? Chuẩn hóa trước hay sau khi ghép?**
Hai bước. Mỗi histogram chia cho tổng nên tổng bằng 1 (`src/features/color.py:17` (`h / max(h.sum(), 1e-9)`)). Trước bộ phân lớp, z-score từng chiều trong pipeline (`src/models/traditional.py:32` (`[StandardScaler()]`)). Khi ghép với HOG thì dùng chuẩn hóa từng phần của bạn Thái Duy (`src/models/traditional.py:42` (`class BlockScaler`)).

**Q4. Màu chủ đạo: vì sao k = 3? k-means có ngẫu nhiên không?**
k = 3 (`src/params.py:22` (`DOMINANT_K`)) trên ảnh thu nhỏ 64 × 64: đủ cho màu quả, màu nền và vùng thâm. Khởi tạo k-means++ và cố định seed của OpenCV nên lặp lại được (`src/features/color.py:55` (`cv2.setRNGSeed(42)`), `src/features/color.py:57` (`cv2.KMEANS_PP_CENTERS`)). k chưa có lưới riêng; nói thật đây là lựa chọn theo ý nghĩa, đặc trưng này cũng không được chọn.

**Q5. CCV khác histogram ở đâu? Ngưỡng τ bao nhiêu?**
CCV tách mỗi màu thành phần "liên kết" (nằm trong vùng liên thông lớn) và "không liên kết", nên nhạy với bố cục, histogram thì không. τ = 0.01 diện tích ảnh (`src/params.py:25` (`CCV_TAU`), dùng ở `src/features/color.py:85` (`coherent = sizes[lab] >= tau`)), 4 mức mỗi kênh.

**Q6. Vì sao KNN dùng k = 1? Bài giảng nói k nhỏ nhạy nhiễu?**
k không đặt trước mà chọn bằng CV trong lưới (`src/params.py:33` (`KNN_K`), lưới ở `src/experiments/chung/grid.py:57` (`def clf_grid`)). So từng cặp cấu hình chỉ khác k: k = 3 kém k = 1 ở 89.8% số cặp, k = 9 ở 97.5% (PL 3). Điều kiện: dữ liệu ít nhiễu nhãn và mỗi quả chụp nhiều mặt, nên láng giềng gần nhất thường là ảnh khác của chính quả đó; với quả chưa từng thấy, k tốt nhất có thể khác.

**Q7. Vì sao Manhattan? Hellinger là gì? KNN có cần chuẩn hóa không?**
Có, vì các chiều khác thang. Lưới thử 4 cách chuẩn hóa + độ đo (`src/params.py:42` (`KNN_SCALINGS`)). Manhattan hơn Euclidean (cùng z-score) ở 92.1% số cặp. Hellinger: căn bậc hai của histogram rồi tính Euclidean (`src/models/traditional.py:24` (`def _sqrt_l1`)), chỉ dùng cho đặc trưng histogram vì cần giá trị không âm.

**Q8. KNN có "huấn luyện" không? Có dùng K-D Tree không?**
Không học tham số: chỉ lưu đặc trưng ảnh train, tính khoảng cách lúc dự đoán. Nhóm em tìm láng giềng trực tiếp (brute force, `src/params.py:37` (`KNN_DEFAULT`)). Dòng này là mặc định của `make_clf`, nên ghi `n_neighbors=5`; k thật được chọn trong lưới (`src/params.py:33` (`KNN_K`)), cấu hình chốt dùng k = 1. K-D Tree cho cùng kết quả, chỉ đổi tốc độ, và với vector nhiều chiều thì chậm hơn brute force (PL 28).

**Q9. LeNet của bài giảng nhận ảnh xám 32 × 32, sao nhóm dùng ảnh màu?**
Màu là đặc trưng mạnh của bài toán (Hist HSV đứng đầu đặc trưng đơn). Kích thước ảnh có lưới 32, 64, 128 (`src/experiments/chung/grid.py:304` (`CNN_RUNS`)), chốt 128 có tăng cường (`src/params.py:65` (`"a_lenet": ("a_lenet_s128_aug"`)); mô hình `src/models/cnn/models.py:33` (`def a_lenet`). Giá trị 64 ở `CNN_INPUT_SIZE` chỉ là mặc định của lệnh huấn luyện (run gốc của lưới). Nói thật: chưa có thực nghiệm huấn luyện trên ảnh xám; L7 có cờ `--gray` để làm việc này.

**Q10. Lớp tích chập thứ hai của a_lenet có bao nhiêu tham số?**
Công thức (F × F × C + 1) × K: (5×5×6+1)×16 = 2416, khớp `model.summary()` (PL 30). Lớp ở `src/models/cnn/models.py:40` (`layers.Conv2D(16, 5, activation="relu", name="conv2")`).

**Q11. Vì sao learning rate 1e-3, lô 32? Bao nhiêu epoch, dừng theo gì?**
lr 1e-3, tối đa 60 epoch, dừng sớm sau 10 epoch không tăng macro-F1 val (`src/params.py:51` (`"a_lenet": (1e-3, 60, 10)`)); lô 32 (`src/params.py:54` (`BATCH`)). Nói thật: lr và lô là mặc định thường dùng của Adam, chưa có lưới; lưới lr là L7 ((0.01, 0.001, 0.0001), `src/params.py:92` (`SCRATCH_LRS`)). Dừng sớm: `src/models/cnn/train.py:139` (`class F1Checkpoint`).

**Q12. Dropout 0.5 đặt ở đâu? Vì sao có Dropout lại kém hơn?**
Sau lớp Dense 128 (`src/models/cnn/models.py:61` (`layers.Dropout(0.5, seed=SEED, name="dropout")`); ghi lại ở `src/params.py:56` (`DROPOUT`)). Qua 3 seed (N3): có Dropout 0.941 ± 0.005, không Dropout 0.953 ± 0.006 (bảng gốc 3 chữ số, PL 31). Số liệu cho thấy bỏ Dropout cao hơn ở cả hai mức tăng cường (lưới L2, trang 39) và qua 3 seed (N3). Nhóm em chưa có thí nghiệm tách nguyên nhân; một khả năng là dừng sớm theo val (cộng tăng cường ở các ô có tăng cường) đã đủ điều chuẩn, nên Dropout 0.5 là điều chuẩn thừa. Nếu bị vặn "phần lớn tham số nằm ở Dense trước Dropout": Dropout đặt sau Dense 128 tắt ngẫu nhiên đầu ra của chính lớp đó, nên vẫn tác động lên trọng số của lớp đó; nhóm em không dùng lập luận này để giải thích.

**Q13. Tăng cường ảnh gồm những phép nào, áp lúc nào?**
Lật ngang và dọc, xoay ±30°, phóng to thu nhỏ ±10% (`src/models/cnn/models.py:24` (`def augmentation`), ghi lại ở `src/params.py:55` (`AUGMENT`)). Đây là lớp Keras nằm trong mô hình, chỉ hoạt động khi huấn luyện; lúc chấm val và test thì không biến đổi ảnh.

**Q14. Vì sao không dùng bản Augmented có sẵn của tác giả? Rò rỉ dữ liệu là gì?**
Bản Augmented sinh từ cùng ảnh gốc; chia ngẫu nhiên thì bản sao của ảnh test nằm trong train, điểm bị thổi phồng (D1, PL 22). Nhóm em chia trên ảnh gốc trước rồi mới tăng cường phần train. Nhánh T dùng bản Augmented theo cách không rò rỉ: không tốt hơn trên ảnh gốc (PL 46). Code: `src/experiments/quocduy/data_d1.py`, `src/experiments/quocduy/arm_t.py`.

**Q15. Otsu chọn ngưỡng thế nào (ngoài bài giảng)? Vì sao không dùng ngưỡng cố định 127? Đánh giá mask bằng gì?**
Otsu chọn ngưỡng làm cực đại phương sai giữa hai lớp điểm ảnh. Nhóm em áp Otsu lên khoảng cách màu Lab tới màu nền lấy từ viền 8 px (`src/core/segmentation.py:53` (`def otsu_color_distance`)). Dùng màu Lab vì khoảng cách Euclid trong Lab gần với khác biệt màu mắt thấy; màu nền là trung vị của viền 8 px. Ngưỡng cố định (`src/params.py:75` (`SEGMENT`)) lấy phía tối hơn ngưỡng làm quả (`src/core/segmentation.py:24` (`cv2.THRESH_BINARY_INV)`)), nên cắt nhầm phần vỏ sáng màu thành nền, vì trên ảnh xám vỏ vàng sáng gần bằng nền. Chưa có nhãn mask nên chưa tính được IoU; S1 so bằng số mảnh rời và số lỗ thủng (PL 36).

**Q16. Tách nền rồi kết quả tăng hay giảm? Vì sao?**
S2, với mô hình màu (Hist HSV + LogReg): chỉ vùng chuối 0.9639 so với toàn ảnh 0.9913. Với cấu hình ghép, chỉ vùng chuối cũng thấp hơn toàn ảnh (0.9584 so với 0.9964), vì mô hình đang dùng cả thông tin nền (PL 37). L5 đưa nền phẳng và cắt theo quả vào lưới (`src/params.py:89` (`L5_LEVELS`)).

**Q17. Có định vị quả chuối không? Sao không dùng sliding window hay hồi quy khung bao?**
Không: phát biểu bài toán là phân loại một ảnh một quả, dữ liệu không có nhãn khung bao. Mặt nạ tách nền cho khung bao thô, chỉ dùng ở mức "cắt theo quả" của L5 (`src/params.py:90` (`L5_CROP_MARGIN`)).

**Q18. K-means trong tách nền chạy thế nào? Cụm nào là quả? Ngưỡng thích nghi đặt tham số gì?**
k = 2 trên màu Lab của từng điểm ảnh, sau khi làm mờ Gauss 5 × 5; khởi tạo k-means++, 3 lần thử, seed cố định 42; cụm chiếm đa số trên viền ảnh là nền (`src/core/segmentation.py:41` (`def kmeans_color`)). Ngưỡng thích nghi: lân cận 51 × 51, trừ 5 (`src/core/segmentation.py:35` (`def adaptive`); hai số ở `src/params.py:76` (`adaptive_block=`)). S1: k-means và Otsu trên khoảng cách màu cùng số mảnh rời, Otsu ít lỗ thủng hơn (tỉ lệ lỗ thủng trung bình: Otsu 0.0105 so với k-means 0.0265; PL 36). Khác với k-means của "màu chủ đạo" (câu Q4): ở đó k = 3 trên màu RGB để lấy đặc trưng, ở đây k = 2 để chia quả và nền.

**Q19. Mask nhóm dùng được hậu xử lý thế nào? Mask có sai không, sai thì kết luận còn đúng không?**
Hậu xử lý: đóng rồi mở hình thái (phần tử ellipse 5 × 5), giữ thành phần liên thông lớn nhất, lấp lỗ (`src/core/segmentation.py:107` (`def clean`)). Có sai: mask này tràn ra nền ở 129 / 2471 (5.2%) ảnh (bảng làm sạch của nhánh X), còn giữ bóng đổ. Vì vậy S2 được chạy lại bằng mask mô hình nền bậc hai (S2V2, `src/experiments/quocduy/segment.py:208` (`def s2_recheck`)): chỉ vùng nền còn 0.9333 (màu), 0.9760 (HOG), 0.9832 (ghép), gần như cũ; kết luận không đổi. Nói thật: không có nhãn mask nên chưa tính được IoU.

**Q20. Ảnh "chỉ vùng nền" tạo ra thế nào? Hình bóng quả có lọt vào không?**
Nới mask 12 px (ellipse 25 × 25, `src/experiments/quocduy/segment.py:84` (`cv2.MORPH_ELLIPSE, (25, 25)`)) rồi lấp vùng quả bằng inpainting Telea (`src/experiments/quocduy/segment.py:100` (`cv2.inpaint`)). Kiểm rò rỉ bằng hai cách: tỉ số gradient dọc viền vùng đã lấp so với nền xa quả, trung vị 1.18 (`results/S2/table_leak.md`; 1 là không còn vết), tức còn vết nhẹ; và phép thử không cần mask: ghép 4 góc ảnh 64 × 64, chỉ 2.5% điểm ảnh ở góc thuộc vùng quả, HOG vẫn đạt 0.9679, Hist HSV đạt 0.9389.

**Q21. Sao không dùng GrabCut hay một mạng phân đoạn (U-Net)?**
Nói thật: chưa thử. Lý do không đưa vào: không có nhãn mask nên không so được cách nào tốt hơn bằng IoU, và mạng phân đoạn cần nhãn mask để huấn luyện; ảnh là một quả trên nền trơn nên Otsu trên khoảng cách màu sau hậu xử lý đã cho 1 mảnh, không lỗ thủng (PL 36); GrabCut cần khung khởi tạo và chạy lặp cho từng ảnh. Tách nền ở đồ án chỉ là công cụ kiểm tra (S2) và một yếu tố của lưới (L5), không nằm trong pipeline chính.

### 5.3 Nguyễn Thái Duy

**T1. Mặt nạ Sobel, Prewitt, Roberts khác nhau ở đâu? Laplacian là đạo hàm bậc mấy?**
Roberts 2 × 2 (đường chéo), Prewitt và Sobel 3 × 3 (Sobel có trọng số 2 ở giữa nên làm trơn hơn), Laplacian là đạo hàm bậc hai, một mặt nạ. Mặt nạ ở `src/features/edge.py:10` (`KERNELS`); độ lớn gradient `src/features/edge.py:27` (`return np.sqrt(gx * gx + gy * gy)`).

**T2. Vector cạnh 512 chiều gồm những gì?**
Tổng độ lớn gradient theo 256 hàng và 256 cột của ảnh xám (`src/features/edge.py:35` (`return np.concatenate([mag.sum(1), mag.sum(0)])`)). Ảnh xám giữ thang 0-255, z-score trước bộ phân lớp.

**T3. Vì sao chọn Roberts trong khi C1 cho thấy Roberts nhạy nhiễu?**
Chọn theo điểm CV trên ảnh sạch: Roberts 0.9550 ± 0.0147, Prewitt 0.9527 ± 0.0125, Sobel 0.9524 ± 0.0138: chênh nhỏ hơn độ lệch chuẩn, chưa phân biệt được. C1 đo khi thêm nhiễu Gauss, ảnh gốc không có nhiễu đó; nếu ảnh thật có nhiễu thì nên dùng Prewitt hoặc Sobel (PL 25). Danh sách toán tử: `src/params.py:28` (`EDGE_OPS`).

**T4. HOG: vì sao 64 × 128, cell 8, 9 bin? 3780 tính thế nào?**
Tham số của bài giảng và bài báo gốc (`src/params.py:30` (`HOG`)). 64 × 128 với cell 8 cho 8 × 16 cell; block 2 × 2 trượt 1 cell cho 7 × 15 block; mỗi block 4 cell × 9 bin = 36 số; 7 × 15 × 36 = 3780 (`src/features/hog.py:82` (`def hog_dim`)). C3 (bộ phân lớp cố định): số bin không tạo khác biệt (PL 26); lưới tham số HOG × bộ phân lớp là L4c (`src/params.py:88` (`HOG_GRID`)).

**T5. Hướng gradient có dấu hay không dấu? "Chia phiếu cho hai bin" là gì?**
Không dấu, 0-180° (`src/features/hog.py:38` (`% 180.0`)). Mỗi điểm ảnh góp độ lớn gradient cho hai bin gần nhất, tỉ lệ theo khoảng cách tới tâm bin, như bài giảng (`src/features/hog.py:47` (`if soft:`)).

**T6. HOG tự cài có khớp thư viện không? Chuẩn hóa block để làm gì?**
Có: chạy `python -m src.features.hog` thì so với `skimage.feature.hog` trên 20 ảnh, lệch nhỏ cỡ 10⁻⁷ (`src/features/hog.py:91` (`from skimage.feature import hog as sk_hog`)). Chuẩn hóa L2 theo block (`src/features/hog.py:67` (`v = v / np.sqrt((v ** 2).sum(-1, keepdims=True)`)) khử thay đổi độ sáng dạng nhân; C2 bỏ bước này thì khi ảnh tối đi điểm sụt mạnh (PL 25).

**T7. C trong Logistic Regression là gì? Vì sao Hist HSV dùng C = 0.1 còn cấu hình ghép dùng C = 100?**
C là nghịch đảo độ mạnh điều chuẩn L2: C lớn thì điều chuẩn yếu. Lưới C: (0.01, 0.1, 1.0, 10.0, 100.0) (`src/params.py:35` (`LOGREG_C`)); mỗi bộ đặc trưng chọn C riêng bằng CV. Cấu hình ghép cần C lớn vì chuẩn hóa từng phần chia mỗi phần cho √d, tương đương làm nhỏ C đi d lần (PL 5).

**T8. C = 100 là mức lớn nhất của lưới, sao biết không có C tốt hơn?**
Nói thật: chưa biết, đây là hạn chế đã ghi. Thí nghiệm bổ sung L4a mở rộng C tới (1000.0, 10000.0) (`src/params.py:86` (`LOGREG_C_EXT`)), quy tắc thay cấu hình ghi trước (`src/experiments/chung/grid.py:416` (`def keep_or_replace`)).

**T9. Linear SVM khác Logistic Regression ở đâu? Vì sao chọn LogReg?**
Cùng biên tuyến tính; Linear SVM tối đa lề với hinge loss bình phương (mặc định của `LinearSVC`), LogReg tối ưu log-loss và cho xác suất. Trên Hist H-S + HOG hai bộ chênh nhỏ hơn độ lệch chuẩn; nhóm em chọn LogReg vì demo và phân tích lỗi cần xác suất. Code: `src/models/traditional.py:72` (`steps.append(LinearSVC(**p))`), lưới C của SVM `src/params.py:36` (`SVM_C`).

**T10. "Chuẩn hóa từng phần" là công thức gì? Vì sao chia cho căn số chiều?**
z-score từng chiều, rồi nhân mỗi phần với 1/√d, d là số chiều của phần đó (`src/models/traditional.py:51` (`np.full(d, 1.0 / np.sqrt(d))`)). Sau z-score mỗi chiều có phương sai 1, nên một phần d chiều góp khoảng d vào bình phương khoảng cách; chia √d thì mỗi phần góp khoảng 1, HOG 3780 chiều không còn lấn át Hist H-S 64 chiều. So với z-score chung khi mỗi cách dùng C tốt nhất của nó: PL 4.

**T11. Vì sao ghép màu với HOG mà không với vector cạnh? Ghép cả ba thì sao?**
Ghép với HOG tăng điểm ở mọi đặc trưng màu, ghép với vector cạnh hầu như không giúp (PL 6). Ghép cả ba là L4b (đang bổ sung).

**T12. Chọn cấu hình theo CV, sao không lấy cấu hình có điểm test cao nhất?**
Chọn theo test cho con số lạc quan. L3 đo được: trong từng họ đặc trưng đơn, chọn theo test cao hơn chọn theo CV +0.0035 (màu), +0.0090 (cạnh), +0.0035 (HOG) (PL 12).

**T13. Vì sao không dùng Canny?**
Canny cho bản đồ cạnh nhị phân sau bước lọc cực đại và ngưỡng kép, thêm hai ngưỡng phải chọn. Vector cạnh của nhóm em cộng độ lớn gradient theo hàng và cột (`src/features/edge.py:35` (`return np.concatenate([mag.sum(1), mag.sum(0)])`)), nên dùng thẳng 4 toán tử gradient (`src/params.py:28` (`EDGE_OPS`)) thay vì cạnh nhị phân. Nói thật: chưa có thực nghiệm với Canny.

**T14. Mỗi quả chụp nhiều mặt, ảnh của cùng một quả có thể nằm ở cả train và test. Nhóm đo ảnh hưởng thế nào? (X1)**
Dữ liệu không có nhãn quả, nên nhóm em dùng số thứ tự trong tên file thay thế (`src/experiments/thaiduy/arm_x.py:65` (`def file_number`)): 20.0% ảnh có láng giềng gần nhất cùng lớp (embedding MobileNetV3) mang số thứ tự cách ≤ 3, nếu ngẫu nhiên chỉ 1.0%. Rồi so 5-fold ngẫu nhiên với 5-fold theo khối ảnh có số thứ tự liên tiếp trong mỗi lớp (`src/experiments/thaiduy/arm_x.py:131` (`block[order] = `)): Hist HSV + LogReg 0.991 ± 0.005 so với 0.922 ± 0.042, cấu hình ghép 0.996 ± 0.003 so với 0.973 ± 0.017 (PL 42). Nói thật: chia ngẫu nhiên lạc quan, và test cũng chia ngẫu nhiên nên điểm test có thể lạc quan tương tự. Bước làm sạch chỉ loại 15 ảnh train gần trùng với val, test và 20 bản lặp trong train (`src/experiments/thaiduy/arm_x.py:43` (`def near_dup_drop_list`)).

**T15. Tiền xử lý và tăng cường có làm 9 mô hình bền hơn không? (X2, XRUN)**
X2 chọn tổ hợp trên val: điểm chọn là trung bình macro-F1 của ảnh gốc và 6 phép thử khó, với hai mô hình đại diện (`src/experiments/thaiduy/arm_x.py:174` (`def x2`)). Không xử lý được 0.804 ± 0.006; cao nhất là nền phẳng + tăng cường hình học, quang học: 0.889 ± 0.006 (PL 43). XRUN chạy lại 9 cấu hình với tổ hợp đó (`src/experiments/thaiduy/arm_x.py:288` (`def arm_x`)). Bền hơn với nền: Hist HSV + LogReg khi nền bị hoán đổi từ 0.726 lên 0.966. Đổi lại, trên ảnh gốc HOG giảm từ 0.990 xuống 0.828, và phép che 25% làm hỏng bước tách nền (PL 44). Biến thể X-b chỉ tăng cường bằng cách ghép quả lên nền khác, không đổi ảnh lúc dự đoán: b_mobilenetv3 giữ 1.0000 trên ảnh gốc, nền hoán đổi 0.9751 so với 0.7939 của pipeline gốc (PL 45).

**T16. Cân bằng trắng theo nền để làm gì? Có giúp không? (X3)**
Để khử sắc màu và độ sáng không đều của nguồn sáng: chia ảnh cho mô hình nền bậc hai (màu giấy trắng ước lượng tại từng vị trí) rồi đưa nền về mức trắng chung (`src/core/preprocess.py:24` (`def white_balance`)). Gần như không giúp. X3 với Hist HSV + LogReg trên val: khi nền bị hoán đổi, không xử lý còn 0.718, cân bằng trắng chỉ lên 0.750 và làm ảnh val gốc giảm từ 0.997 xuống 0.977, còn nền phẳng 0.973 (`src/experiments/thaiduy/arm_x.py:247` (`def x3`)). Lý do: hệ số tính từ màu nền rồi nhân vào cả quả, nên khi nền đổi thì màu quả lệch 12.9 đơn vị Lab; thông tin của nền đi vào chính màu quả (PL 43).

**T17. Vector cạnh dùng KNN k = 1, Manhattan, ưu tiên điểm gần: vì sao? Sao chỗ ghi "bình chọn số đông", chỗ ghi "ưu tiên điểm gần"?**
k chọn bằng CV trong lưới (`src/params.py:33` (`KNN_K`)): k = 3, 5, 7, 9 kém k = 1 ở 89.8% đến 97.5% số cặp cấu hình; mỗi quả chụp nhiều mặt nên láng giềng gần nhất thường là ảnh khác của chính quả đó. Manhattan hơn Euclidean (cùng z-score) ở 92.1% số cặp; riêng Cạnh Roberts: 0.9116 lên 0.9550, vì Euclidean bình phương từng hiệu nên vài chiều lệch lớn chi phối khoảng cách (`src/params.py:42` (`KNN_SCALINGS`)). Với k = 1 chỉ có một láng giềng nên hai cách bình chọn cho cùng kết quả: bảng lưới ghi "bình chọn số đông", cấu hình đã chốt ghi "ưu tiên điểm gần", điểm như nhau. Trên toàn lưới, ưu tiên điểm gần hơn ở 78.1%, bằng ở 20.4% (các cấu hình k = 1), kém ở 1.5% số cặp (PL 3, PL 27).

### 5.4 Nguyễn Anh Khoa

**K1. Learning rate của VGG16 là bao nhiêu? Đặt ở đâu?**
Có ba con số ở ba chỗ, phải nói rõ chỗ nào. (1) Mặc định của lệnh huấn luyện khi không truyền `--lr`: 1e-4 (`src/params.py:51` (`"a_vgg16": (1e-4, 40, 8)`), đọc ở `src/models/cnn/train.py:285` (`DEFAULTS[key][0]`)); đó là lr của run gốc `a_vgg16` trong lưới L2, không phải biến thể chốt. (2) `CNN_CFG`: 1e-3 (`src/params.py:71` (`"a_vgg16": (224, 1e-3, 40, 8)`)), lr của các nhánh mở rộng T, X, G, giữ đúng công thức chốt ở bước 4-5. (3) Biến thể dùng trong bảng kết quả cuối và trên slide: run `a_vgg16_lr1e-2`, lr 0.01 (`src/params.py:65` (`"a_vgg16": ("a_vgg16_lr1e-2"`)), cao nhất trên val trong lưới L2; lr thật của run ghi trong `results/cnn/a_vgg16_lr1e-2/metrics.json` là 0.01. Câu trả lời ngắn khi bị hỏi dồn: "mô hình VGG16 trong bảng kết quả dùng lr 0.01".

**K2. Transfer learning là gì? Đóng băng nghĩa là gì trong code?**
Dùng lại thân mạng đã học trên ImageNet làm bộ rút đặc trưng, chỉ học phần đầu mới. Đóng băng là `trainable = False`: trọng số thân không cập nhật (`src/models/cnn/models.py:87` (`m.trainable = False`)).

**K3. VGG16 cần ảnh ở thang nào? Vì sao trừ trung bình mà không chia 255? RGB hay BGR?**
Ảnh 0-255, trừ trung bình ImageNet từng kênh [123.68, 116.779, 103.939] (`src/params.py:57` (`IMAGENET_MEAN_RGB`), lớp `src/models/cnn/models.py:80` (`layers.Normalization(mean=IMAGENET_MEAN_RGB`)), không chia 255, vì trọng số gốc học với ảnh xử lý kiểu "caffe". Trọng số gốc học trên ảnh BGR nên nhóm em đảo trục kênh của kernel tích chập đầu (`src/models/cnn/models.py:75` (`w[0] = w[0][:, :, ::-1, :]`)) để đưa thẳng ảnh RGB vào.

**K4. Đầu phân lớp gồm những lớp nào, bao nhiêu tham số được học?**
Flatten → Dense(1024) → Dense(256) → Softmax(4), như ví dụ bài giảng (`src/models/cnn/models.py:91` (`def a_vgg16_head`)): 25954564 tham số được học trên tổng 40669252 (PL 30).

**K5. Vì sao lr 1e-2 cho VGG16 nhưng 1e-4 khi fine-tune MobileNetV3? lr 1e-3 khi fine-tune thì sao?**
Hai việc khác nhau: VGG16 chỉ học phần đầu mới (khởi tạo ngẫu nhiên) nên chịu được lr lớn; fine-tune sửa trọng số ImageNet đã tốt nên cần lr nhỏ. N4: fine-tune MobileNetV3 với lr 1e-3 dao động mạnh trên val, lr 1e-4 ổn định (PL 32). lr chốt: 1e-4 (`src/params.py:66` (`"b_mobilenetv3": ("b_mobilenetv3_lr1e-4"`)).

**K6. Vì sao MobileNetV3-Small? Kích thước file, thời gian dự đoán?**
Máy chỉ có CPU: bản Small fine-tune được toàn mạng và đủ nhẹ cho demo. N6: 941428 tham số, file 4.3 MB, dự đoán 12.5 ms một ảnh; VGG16 162.8 MB, 130.4 ms (PL 33). Thân mạng: `src/models/cnn/models.py:111` (`def b_backbone`).

**K7. ResNet50: đường tắt để làm gì? Vì sao chỉ mở băng conv5?**
Đường tắt cộng đầu vào vào đầu ra, khối chỉ học phần chênh nên gradient đi qua được nhiều lớp. Chỉ mở conv5 vì CPU: fine-tune toàn mạng ResNet50 quá chậm, và khối cuối là phần đặc trưng gần với bài toán nhất (`src/models/cnn/models.py:151` (`l.trainable = l.name.startswith("conv5")`)).

**K8. Vì sao phải đóng băng BatchNorm khi fine-tune?**
Ở chế độ huấn luyện, BatchNorm dùng thống kê của từng lô nhỏ thay cho thống kê ImageNet, embedding đổi hẳn và đầu phân lớp của giai đoạn 1 không dùng được nữa (N4, PL 32). Code: `src/models/cnn/models.py:148` (`if isinstance(l, layers.BatchNormalization):`).

**K9. Fine-tune hơn đóng băng bao nhiêu? Có đáng không?**
Trên val: MobileNetV3 đóng băng đạt 0.9870, fine-tune (lr 1e-4) đạt 1.0000; ResNet50 đóng băng 0.9965. Mức tăng nhỏ vì giai đoạn 1 đã cao, mỗi ô một seed nên chênh vài ảnh nằm trong nhiễu; nhóm em vẫn dùng fine-tune vì lưới chọn nó trên val (trang 51).

**K10. VGG16 có thử tăng cường ảnh không?**
Nói thật: chưa, vì đặc trưng thân được tính sẵn một lần nên không áp tăng cường trực tiếp được. Thí nghiệm bổ sung L8a tăng cường ngoại tuyến 2 bản mỗi ảnh (`src/params.py:93` (`OFFLINE_AUG`)), L8b mở băng block5 (`src/params.py:94` (`FT5_LRS`)).

**K11. Mỗi cấu hình chạy mấy seed? Chênh 0.001 trên val có ý nghĩa không?**
Nói thật: lưới L2 mỗi ô một seed (42). Nhiễu giữa các seed đo ở N3 khoảng 0.006, nên chênh 0.001 chưa có ý nghĩa. L8d chạy thêm seed (42, 43, 44) cho các ô gần ô cao nhất (`src/params.py:96` (`CNN_SEEDS`), `src/params.py:97` (`SEED_TOL`)), chọn theo trung bình (`src/experiments/chung/grid.py:428` (`def pick_cell`)).

**K12. Dữ liệu lệch lớp thì xử lý thế nào? Vì sao cuối cùng không dùng?**
Thử trọng số lớp, lấy mẫu lại và tăng cường riêng lớp ít, chỉ trên phần huấn luyện (`src/models/cnn/train.py:289` (`if a.class_weight:`)). I2: với MobileNetV3 cả bốn cách đều 1.0000 trên val, nên không có lý do thêm vào mô hình cuối; ở mô hình yếu chúng chỉ đổi precision lấy recall (PL 35).

**K13. Grad-CAM tính thế nào?**
Lấy bản đồ đặc trưng A của lớp tích chập cuối, gradient của điểm lớp (trước softmax) theo A, trung bình gradient theo không gian làm trọng số mỗi kênh, cộng có trọng số rồi lấy phần dương (`app/core.py:83` (`def gradcam`), trọng số ở `app/core.py:107` (`w = tf.reduce_mean(g, axis=(1, 2))`)).

**K14. Mô hình đúng 371/371 thì có chắc tốt không? Đổi nền thì sao?**
Chưa chắc: xóa quả, MobileNetV3 vẫn đạt 0.6826; ghép quả lên nền ảnh lớp khác còn 0.7939. Thêm ảnh train có nền thay ngẫu nhiên (nhánh X-b) thì nền hoán đổi lên 0.9751 (PL 45).

**K15. Nhóm tái hiện bài báo thế nào, ra bao nhiêu?**
Rút đặc trưng ViT-B/16 ImageNet rồi SVM, chấm 5-fold theo đúng giao thức bài báo: 99.49% so với 99.70% công bố. Khi giữ nhóm theo ảnh gốc thì còn 99.20% (PL 47; code `src/experiments/khoa/papers.py:43` (`"vit_b16": ("B2"`)).

**K16. Lấy embedding CNN đưa vào KNN hay SVM thì sao?**
N7: embedding MobileNetV3 đã fine-tune cộng KNN rất cao; embedding VGG16 ImageNet chưa học trên chuối thì kém đặc trưng màu (PL 34). Lưới đầy đủ embedding ImageNet × bộ phân lớp là L9 (`src/params.py:98` (`EMBEDDINGS`)).

### 5.5 Về cách làm việc của nhóm

Các câu này nhóm tự chuẩn bị theo đúng thực tế, vì có thể bị yêu cầu mở lên cho xem:

- Nhóm trao đổi qua kênh nào, họp ở đâu, bao lâu một lần?
- Ai làm phần nào? Ai ghép code? (bảng chủ sở hữu ở `results/OWNERS.md`, lệnh chạy từng phần ở README)
- Phần nào nhóm tự viết, phần nào tham khảo, tham khảo từ đâu? (mục 7 của báo cáo)
- Mã nguồn tổ chức thế nào? (README: `src/core`, `src/features`, `src/models`, `src/experiments/<người>`, `src/reporting`; tham số ở `src/params.py`)

## 6. Những điểm cần nhớ khi báo cáo

- Thứ tự: lý do, phát biểu bài toán, phương pháp, rồi mới tới dataset, độ đo, kết quả. Không nói dataset ngay sau phát biểu bài toán.
- Phương pháp đã học: chỉ nói ngắn nó là gì và nhóm dùng thế nào, khác bài giảng ở đâu (nói lại bài giảng bị trừ điểm). Phương pháp ngoài bài giảng (Linear SVM, Otsu, Dropout, tăng cường, MobileNetV3, fine-tune, BatchNorm, Grad-CAM, bootstrap): nói nó là gì, vì sao dùng, chỉ vào link tài liệu gốc trên slide.
- Độ đo đã học không giải thích lại; thứ nhóm tự thêm (khoảng tin cậy bootstrap, quy ước "chưa đủ cơ sở phân biệt", điểm bền của bộ kiểm tra khó) thì phải nói được cách tính (câu C7 và đoạn "điểm bền" ngay sau nó).
- Mỗi lựa chọn đều chỉ được vào bảng thực nghiệm trên slide hoặc phụ lục. Khi so sánh, đọc số 4 chữ số thập phân.
- Thầy hỏi tham số ở đâu thì mở `src/params.py` hoặc đúng dòng code ghi trong mục 5; mỗi người tự mở thử trước buổi báo cáo.
- Đã trả lời đúng thì không rút lại khi bị hỏi vặn; chỉ đổi khi có số liệu mới. Chưa có thực nghiệm thì nói thật là chưa có và chỉ thí nghiệm bổ sung.
- Câu hỏi có thể đến từ cả thầy lẫn sinh viên khác; trả lời các bạn cũng bằng số như với thầy. Khi nhóm khác báo cáo thì nên đặt câu hỏi.
- Khai báo dùng AI đúng như mục 7 của báo cáo; không nói khác báo cáo.
- Trước buổi báo cáo: chạy L4-L9 rồi dựng lại slide; dòng "đang bổ sung" tự mất và các trang chờ có câu "khi đã có kết quả". Nếu không kịp chạy, đặt `SHOW_PENDING = False` trong `src/reporting/slides/helpers.py` rồi dựng lại.
- Nộp bài: `report/report.pdf` và link GitHub của mã nguồn.

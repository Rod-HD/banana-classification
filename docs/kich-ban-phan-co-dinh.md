## 3. Kịch bản demo (80 giây, trang {{trang:chung-demo}})

Lời nói của demo nằm ở trang {{trang:chung-demo}} phía trên (các chỉ dẫn thao tác trong ngoặc vuông). Mục này là phần chuẩn bị và cách xử lý khi bị yêu cầu chạy ảnh khác.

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
4. Không nói rằng ảnh ngoài phạm vi sẽ có xác suất thấp: mô hình chỉ chia xác suất cho 4 lớp, nên ảnh ngoài phạm vi vẫn có thể ra xác suất rất cao. Dòng nhắc "mô hình không chắc chắn" trong demo chỉ hiện khi xác suất cao nhất dưới ngưỡng {{code:app/core.py#LOW_CONF}}; ngưỡng này là quy ước của demo, không rút ra từ thí nghiệm.
5. Không tự chọn ảnh khó để chạy. Chỉ chạy ảnh ngoài kịch bản khi được yêu cầu.

## 4. Nếu thiếu thời gian (bản rút, plan_rebalance mục 4)

Các trang dưới đây vẫn để trên màn hình, chỉ nói đúng câu ở cột cuối rồi chuyển trang; các trang khác nói như mục 2. Số giây còn lại theo phần và độ lệch giữa ba phần riêng tính ở dòng dưới bảng. Trang tài liệu tham khảo không rút (câu khai báo AI phải nói đủ).

{{BANG_CAT_GIO}}

Không rút các trang sau, vì chúng ứng với mục chấm trong phiếu đánh giá hoặc là chỗ cho thấy mỗi lựa chọn đều có thực nghiệm: lý do ({{trang:chung-reason}}), phát biểu bài toán ({{trang:chung-problem}}), dataset ({{trang:chung-data}}), độ đo ({{trang:chung-metric}}), các trang "chọn cấu hình" ({{trang:qd-color-dev}}, {{trang:qd-lenet-dev}}, {{trang:td-shape-dev}}, {{trang:td-fusion-dev}}, {{trang:k-vgg16-dev}}, {{trang:k-b-dev}}), thực nghiệm nhóm tự thiết kế về tách nền ({{trang:qd-background}}), so sánh trên test ({{trang:chung-compare}}), khác tài liệu tham khảo ({{trang:chung-vs-paper}}), kết luận ({{trang:chung-conclusion}}).

Nếu còn trễ hơn nữa: ở các trang "ý tưởng" còn lại chỉ nói câu đầu; mục "Nếu thầy hỏi" để dành cho phần hỏi đáp.

## 5. Câu hỏi dự trù

Mỗi câu trả lời có con số (đọc từ `results/` lúc dựng file này) và **chỗ trong code** dạng `file:dòng`. Khi thầy bảo mở code, mở đúng dòng đó; tham số nằm ở `src/params.py`. Bảng số liệu ở các trang phụ lục ghi trong câu trả lời. Danh sách dài hơn: `docs/hoi-dap-bao-ve.md`.

Nguyên tắc khi trả lời: trả lời bằng số và chỉ vào bảng hoặc dòng code; câu nào chưa có thực nghiệm thì nói thật là chưa có và chỉ thí nghiệm bổ sung tương ứng; đã trả lời đúng thì giữ câu trả lời khi bị hỏi vặn lại, chỉ đổi khi người hỏi đưa ra số liệu hay lập luận mới.

### 5.1 Chung cho cả ba người (ai cũng phải trả lời được)

**C1. Bài toán này là phân loại hay phát hiện đối tượng? Ảnh có hai quả thì sao?**
Phân loại ảnh tĩnh: input là một ảnh chụp một quả chuối, output là một trong bốn giống kèm xác suất bốn lớp. Nhóm em không định vị quả, không có khung bao. Ảnh hai quả nằm ngoài giả định, chương trình vẫn trả về đúng một nhãn. Bốn nhãn: {{code:src/config.py#CLASS_NAMES}}.

**C2. Ảnh đưa vào mô hình đang ở thang 0-255 hay 0-1?**
Tùy thành phần; bảng dưới lấy từ dòng code làm việc đó (bảng gốc: {{code:src/params.py#INPUT_SCALE}}). Nhớ ba trường hợp CNN: LeNet chia 255 trong mô hình; VGG16 và ResNet50 trừ trung bình ImageNet, không chia 255; MobileNetV3 nhận 0-255 và tự đưa về -1…1.

{{BANG_THANG_GIA_TRI}}

**C3. Tham số này đặt ở đâu? Seed bao nhiêu, chia tập thế nào, vì sao 70/15/15, vì sao 5 fold?**
Mọi tham số ở `src/params.py`. Seed {{p:SEED}} ({{code:src/params.py#SEED}}), tỉ lệ {{p:SPLIT}} ({{code:src/params.py#SPLIT}}), phân tầng theo lớp; lệnh chia thật ở {{code:src/experiments/chung/split_data.py#train_test_split(df, test_size=0.30}} (giá trị trong params là bản ghi lại, test_params kiểm hai chỗ trùng nhau). Val đủ lớn để chọn cấu hình CNN mà test vẫn đủ để chấm; {{p:N_FOLDS}} fold ({{code:src/params.py#N_FOLDS}}) cho độ lệch chuẩn giữa các fold để làm thước đo "chưa đủ cơ sở phân biệt", mà mỗi fold vẫn đủ ảnh của cả bốn lớp.

**C4. Cross-validation làm thế nào?**
Hướng truyền thống: {{p:N_FOLDS}}-fold phân tầng, xáo trộn với seed cố định, trên train + val ({{code:src/core/cv.py#StratifiedKFold(n_splits, shuffle=True, random_state=seed)}}). Mỗi fold học lại cả bước chuẩn hóa lẫn bộ phân lớp, vì z-score nằm trong pipeline ({{code:src/models/traditional.py#return make_pipeline(*steps)}}), nên trung bình và độ lệch chuẩn của z-score chỉ tính trên phần huấn luyện của fold đó. Điểm báo cáo là trung bình ± độ lệch chuẩn macro-F1 qua các fold ({{code:src/core/cv.py#"macro_f1_std": float(np.std(f1["clean"]))}}). CNN không chạy CV (quá tốn trên CPU): học trên train, chọn trên val.

**C5. Có rò rỉ tập test không?**
Không có cấu hình nào được chọn theo test. Truyền thống chọn bằng CV trên train + val, CNN chọn theo val (dừng sớm cũng theo val: {{code:src/models/cnn/train.py#class F1Checkpoint}}); test chỉ chấm cấu hình đã chọn ({{code:src/experiments/chung/final_eval.py#def main}}). Chuẩn hóa học trong từng fold (câu C4); tăng cường chỉ áp lên ảnh train. Hai điều nhóm em tự khai: thí nghiệm L3 có chấm cả lưới trên test nhưng chỉ để kiểm chứng cách chọn, làm sau khi đã chốt ({{PL:L3}}); và mỗi quả chụp nhiều mặt nên ảnh cùng một quả có thể ở cả train lẫn test ({{PL:X1}}). Rò rỉ kiểu bản Augmented (tăng cường trước khi chia) thì nhóm em đã đo và tránh ({{PL:D1}}).

**C6. Vì sao dùng macro-F1 làm chỉ số chính?**
Dữ liệu lệch lớp (Champa Kola {{v:D2/table_versions.md#Lớp=Champa Kola#Version 2}} ảnh, Bangla Kola {{v:D2/table_versions.md#Lớp=Bangla Kola#Version 2}} ảnh). Bộ phân lớp luôn đoán lớp đông nhất có accuracy {{v:I1/metrics.json#Luôn đoán lớp đông nhất (Champa Kola)#accuracy}} nhưng macro-F1 chỉ {{v:I1/metrics.json#Luôn đoán lớp đông nhất (Champa Kola)#macro_f1}}. Macro-F1 là trung bình F1 của bốn lớp, mỗi lớp trọng số như nhau ({{code:src/core/metrics.py#"macro_f1": float(f1_score(y_true, y_pred, average="macro"}}), nên lớp ít ảnh bị nhận kém sẽ lộ ra. Ví dụ đọc ma trận nhầm lẫn: {{PL:metric-example}}.

**C7. Khoảng tin cậy bootstrap tính thế nào? Vì sao cần? (độ đo nhóm thêm, phải giải thích được)**
Lấy mẫu lại có hoàn lại {{v:so_sanh_nhanh/G/a_lenet/metrics.json#n_test}} ảnh test {{p:BOOTSTRAP_N}} lần ({{code:src/params.py#BOOTSTRAP_N}}), mỗi lần tính macro-F1, lấy phân vị 2.5% và 97.5% làm khoảng tin cậy 95% ({{code:src/experiments/chung/final_eval.py#def bootstrap_ci}}; seed {{p:SEED}}). Cần vì tập test nhỏ: hai mô hình chênh một hai ảnh có thể chỉ do ảnh nào rơi vào test. Hai quy ước nhóm tự đặt: (1) trên CV, chênh lệch nhỏ hơn độ lệch chuẩn giữa các fold thì nói "chưa đủ cơ sở phân biệt"; (2) với thí nghiệm bổ sung, chỉ thay cấu hình đã chốt khi cấu hình mới hơn quá một độ lệch chuẩn ({{code:src/experiments/chung/grid.py#def keep_or_replace}}). Khi mô hình đúng hết test thì khoảng bootstrap suy biến thành [1; 1]; lúc đó nói theo quy tắc 3/n: với 0 lỗi trên n ảnh, cận trên 95% của tỉ lệ lỗi thật là khoảng 3/n.

**Nếu thầy hỏi "điểm bền tính thế nào?"** (độ đo nhóm tự định nghĩa cho phần mở rộng, {{PL:ext}} trở đi): điểm bền là trung bình macro-F1 trên 6 phiên bản biến đổi của tập test: nền hoán đổi (quả ghép lên nền của ảnh lớp khác), V × 0.6, V × 1.4, nhiễu Gauss σ = 10, xoay +30°, che 25% (danh sách phép: {{code:src/core/stress.py#STRESS = }}; công thức: {{code:src/experiments/chung/pipeline.py#"robust_score": float(np.mean(}}). Mỗi phép có trọng số như nhau; đây là biến đổi tổng hợp, không thay được ảnh chụp thật ở bối cảnh khác (báo cáo mục 5.13).

**C8. Kết quả 1.0000 có đáng tin không? Có quá khớp không?**
Đáng tin trên bộ dữ liệu này: hai mô hình độc lập (truyền thống và CNN) cùng đúng hết, và test không dùng để chọn. Nhưng không có nghĩa là mô hình nhận giống chuối hoàn hảo: chỉ nhìn vùng nền, cấu hình ghép vẫn đạt {{v:S2/metrics.json#Hist H-S + HOG + LogReg C=100 [truyền thống tốt nhất]|Chỉ vùng nền#macro_f1}} (S2), và MobileNetV3 trên ảnh nền hoán đổi còn {{v:so_sanh_nhanh/G/b_mobilenetv3/metrics.json#stress#swapbg#macro_f1}}.

**C9. Phần của em khác tài liệu tham khảo ở đâu?**
Mỗi người một ý (trang {{trang:chung-vs-paper}}). Quốc Duy: đo rò rỉ khi tăng cường trước khi chia (D1, nhánh T) và kiểm tra thiên lệch nền bằng tách nền (S2). Thái Duy: lưới {{v:L1/summary.json#n_configs}} cấu hình và cách ghép chuẩn hóa từng phần do nhóm đề xuất. Khoa: tái hiện đúng giao thức bài báo, ViT + SVM đạt {{v:E3_bai_bao/metrics.json#vit_b16|svm_rbf#paper_protocol#accuracy|%.2f}}% (bài báo công bố {{v:E3_bai_bao/table_protocols.md#Bộ rút đặc trưng=ViT#Bộ phân lớp=SVM (RBF#Bài báo công bố: accuracy (%)}}%); giữ nhóm theo ảnh gốc thì còn {{v:E3_bai_bao/metrics.json#vit_b16|svm_rbf#group_protocol#accuracy|%.2f}}%; cùng Grad-CAM và phép thay nền trên CNN.

**C10. Em dùng AI vào việc gì? Dòng code này làm gì?**
Nói đúng như mục 7.3 của báo cáo (tóm tắt ở trang {{trang:chung-refs}}): Claude Code và Codex CLI. AI đề xuất kế hoạch đợt sửa, thiết kế thí nghiệm bổ sung L4-L9 và quy tắc chọn, dàn ý slide, câu hỏi dự trù; hỗ trợ viết và tổ chức lại code, chạy thí nghiệm, soạn nháp báo cáo, slide; rà soát chéo kết quả. Nhóm xem xét mọi đề xuất rồi mới dùng; số liệu do code của nhóm chạy trên máy của các thành viên sinh ra, cấu hình máy ghi trong `results/environment*.txt`. Mỗi người phải tự đọc hết các file trong thư mục của mình (`src/experiments/<tên>/`, các file đặc trưng hoặc mô hình mình trình bày) để giải thích được từng dòng khi được chỉ vào.

**C11. Dataset nhóm tự thu thập hay có sẵn?**
Có sẵn: BananaImageBD Version 2 của Ferdaus và cộng sự, Mendeley Data, giấy phép CC BY 4.0. Nhóm em chỉ chia lại thành train, val, test; danh sách ảnh từng tập ở `data/splits/`.

### 5.2 Hoàng Quốc Duy

**Q1. Vì sao histogram HSV dùng 8 bin mỗi kênh? 16 bin thì sao?**
{{p:HSV_BINS}} bin ({{code:src/params.py#HSV_BINS}}). Thí nghiệm M3 (bộ phân lớp cố định): 4 bin mỗi kênh kém rõ; 16 bin mỗi kênh là 4096 chiều, phần lớn phần tử bằng 0 nên KNN giảm ({{PL:M3}}). Lưới đầy đủ số bin × bộ phân lớp là thí nghiệm bổ sung L6 ({{p:COLOR_BINS_GRID#hsv_hist}}, {{code:src/params.py#COLOR_BINS_GRID}}).

**Q2. Kênh H của OpenCV chạy từ đâu tới đâu? Vì sao bỏ kênh V?**
H của OpenCV với ảnh 8 bit là 0-179 (chia đôi độ), S và V 0-255; khoảng histogram khai báo ở {{code:src/features/color.py#[0, 180, 0, 256, 0, 256]}}. Bỏ V vì V là độ sáng: M2 nhân V với 0.6 thì Hist HSV sụt mạnh, Hist H-S gần như không đổi ({{PL:M1-M2}}). Hist H-S: {{code:src/features/color.py#def hs_hist}}.

**Q3. Histogram có chuẩn hóa không? Chuẩn hóa trước hay sau khi ghép?**
Hai bước. Mỗi histogram chia cho tổng nên tổng bằng 1 ({{code:src/features/color.py#h / max(h.sum(), 1e-9)}}). Trước bộ phân lớp, z-score từng chiều trong pipeline ({{code:src/models/traditional.py#[StandardScaler()]}}). Khi ghép với HOG thì dùng chuẩn hóa từng phần của bạn Thái Duy ({{code:src/models/traditional.py#class BlockScaler}}).

**Q4. Màu chủ đạo: vì sao k = 3? k-means có ngẫu nhiên không?**
k = {{p:DOMINANT_K}} ({{code:src/params.py#DOMINANT_K}}) trên ảnh thu nhỏ {{p:DOMINANT_SIZE}} × {{p:DOMINANT_SIZE}}: đủ cho màu quả, màu nền và vùng thâm. Khởi tạo k-means++ và cố định seed của OpenCV nên lặp lại được ({{code:src/features/color.py#cv2.setRNGSeed(42)}}, {{code:src/features/color.py#cv2.KMEANS_PP_CENTERS}}). k chưa có lưới riêng; nói thật đây là lựa chọn theo ý nghĩa, đặc trưng này cũng không được chọn.

**Q5. CCV khác histogram ở đâu? Ngưỡng τ bao nhiêu?**
CCV tách mỗi màu thành phần "liên kết" (nằm trong vùng liên thông lớn) và "không liên kết", nên nhạy với bố cục, histogram thì không. τ = {{p:CCV_TAU|num}} diện tích ảnh ({{code:src/params.py#CCV_TAU}}, dùng ở {{code:src/features/color.py#coherent = sizes[lab] >= tau}}), {{p:CCV_LEVELS}} mức mỗi kênh.

**Q6. Vì sao KNN dùng k = 1? Bài giảng nói k nhỏ nhạy nhiễu?**
k không đặt trước mà chọn bằng CV trong lưới ({{code:src/params.py#KNN_K}}, lưới ở {{code:src/experiments/chung/grid.py#def clf_grid}}). So từng cặp cấu hình chỉ khác k: k = 3 kém k = 1 ở {{v:L1/table_factors.md#Yếu tố=Số láng giềng k=3 so với k=1#B tốt hơn}} số cặp, k = 9 ở {{v:L1/table_factors.md#Yếu tố=Số láng giềng k=9 so với k=1#B tốt hơn}} ({{PL:L1-factors}}). Điều kiện: dữ liệu ít nhiễu nhãn và mỗi quả chụp nhiều mặt, nên láng giềng gần nhất thường là ảnh khác của chính quả đó; với quả chưa từng thấy, k tốt nhất có thể khác.

**Q7. Vì sao Manhattan? Hellinger là gì? KNN có cần chuẩn hóa không?**
Có, vì các chiều khác thang. Lưới thử 4 cách chuẩn hóa + độ đo ({{code:src/params.py#KNN_SCALINGS}}). Manhattan hơn Euclidean (cùng z-score) ở {{v:L1/table_factors.md#Yếu tố=Độ đo KNN (z-score)#A tốt hơn}} số cặp. Hellinger: căn bậc hai của histogram rồi tính Euclidean ({{code:src/models/traditional.py#def _sqrt_l1}}), chỉ dùng cho đặc trưng histogram vì cần giá trị không âm.

**Q8. KNN có "huấn luyện" không? Có dùng K-D Tree không?**
Không học tham số: chỉ lưu đặc trưng ảnh train, tính khoảng cách lúc dự đoán. Nhóm em tìm láng giềng trực tiếp (brute force, {{code:src/params.py#KNN_DEFAULT}}). Dòng này là mặc định của `make_clf`, nên ghi `n_neighbors=5`; k thật được chọn trong lưới ({{code:src/params.py#KNN_K}}), cấu hình chốt dùng k = 1. K-D Tree cho cùng kết quả, chỉ đổi tốc độ, và với vector nhiều chiều thì chậm hơn brute force ({{PL:P4-P6}}).

**Q9. LeNet của bài giảng nhận ảnh xám 32 × 32, sao nhóm dùng ảnh màu?**
Màu là đặc trưng mạnh của bài toán (Hist HSV đứng đầu đặc trưng đơn). Kích thước ảnh có lưới 32, 64, 128 ({{code:src/experiments/chung/grid.py#CNN_RUNS}}), chốt 128 có tăng cường ({{code:src/params.py#"a_lenet": ("a_lenet_s128_aug"}}); mô hình {{code:src/models/cnn/models.py#def a_lenet}}. Giá trị 64 ở `CNN_INPUT_SIZE` chỉ là mặc định của lệnh huấn luyện (run gốc của lưới). Nói thật: chưa có thực nghiệm huấn luyện trên ảnh xám; L7 có cờ `--gray` để làm việc này.

**Q10. Lớp tích chập thứ hai của a_lenet có bao nhiêu tham số?**
Công thức (F × F × C + 1) × K: {{v:N1/table.md#Công thức=(5×5×6+1)×16#Công thức}} = {{v:N1/table.md#Công thức=(5×5×6+1)×16#Tính tay}}, khớp `model.summary()` ({{PL:N1-N2}}). Lớp ở {{code:src/models/cnn/models.py#layers.Conv2D(16, 5, activation="relu", name="conv2")}}.

**Q11. Vì sao learning rate 1e-3, lô 32? Bao nhiêu epoch, dừng theo gì?**
lr {{p:CNN_TRAIN#a_lenet#0|num}}, tối đa {{p:CNN_TRAIN#a_lenet#1}} epoch, dừng sớm sau {{p:CNN_TRAIN#a_lenet#2}} epoch không tăng macro-F1 val ({{code:src/params.py#"a_lenet": (1e-3, 60, 10)}}); lô {{p:BATCH}} ({{code:src/params.py#BATCH}}). Nói thật: lr và lô là mặc định thường dùng của Adam, chưa có lưới; lưới lr là L7 ({{p:SCRATCH_LRS}}, {{code:src/params.py#SCRATCH_LRS}}). Dừng sớm: {{code:src/models/cnn/train.py#class F1Checkpoint}}.

**Q12. Dropout 0.5 đặt ở đâu? Vì sao có Dropout lại kém hơn?**
Sau lớp Dense 128 ({{code:src/models/cnn/models.py#layers.Dropout(0.5, seed=SEED, name="dropout")}}; ghi lại ở {{code:src/params.py#DROPOUT}}). Qua 3 seed (N3): có Dropout {{v:N3/table_seeds.md#Cấu hình=Có Dropout(0.5)#Macro-F1 val (TB ± ĐLC)}}, không Dropout {{v:N3/table_seeds.md#Cấu hình=Không Dropout#Macro-F1 val (TB ± ĐLC)}} (bảng gốc 3 chữ số, {{PL:N3-N5}}). Số liệu cho thấy bỏ Dropout cao hơn ở cả hai mức tăng cường (lưới L2, trang {{trang:qd-lenet-dev}}) và qua 3 seed (N3). Nhóm em chưa có thí nghiệm tách nguyên nhân; một khả năng là dừng sớm theo val (cộng tăng cường ở các ô có tăng cường) đã đủ điều chuẩn, nên Dropout 0.5 là điều chuẩn thừa. Nếu bị vặn "phần lớn tham số nằm ở Dense trước Dropout": Dropout đặt sau Dense 128 tắt ngẫu nhiên đầu ra của chính lớp đó, nên vẫn tác động lên trọng số của lớp đó; nhóm em không dùng lập luận này để giải thích.

**Q13. Tăng cường ảnh gồm những phép nào, áp lúc nào?**
Lật ngang và dọc, xoay ±{{p:AUGMENT#rotation_deg}}°, phóng to thu nhỏ ±{{p:AUGMENT#zoom|%.0f}}% ({{code:src/models/cnn/models.py#def augmentation}}, ghi lại ở {{code:src/params.py#AUGMENT}}). Đây là lớp Keras nằm trong mô hình, chỉ hoạt động khi huấn luyện; lúc chấm val và test thì không biến đổi ảnh.

**Q14. Vì sao không dùng bản Augmented có sẵn của tác giả? Rò rỉ dữ liệu là gì?**
Bản Augmented sinh từ cùng ảnh gốc; chia ngẫu nhiên thì bản sao của ảnh test nằm trong train, điểm bị thổi phồng (D1, {{PL:D1}}). Nhóm em chia trên ảnh gốc trước rồi mới tăng cường phần train. Nhánh T dùng bản Augmented theo cách không rò rỉ: không tốt hơn trên ảnh gốc ({{PL:T}}). Code: `src/experiments/quocduy/data_d1.py`, `src/experiments/quocduy/arm_t.py`.

**Q15. Otsu chọn ngưỡng thế nào (ngoài bài giảng)? Vì sao không dùng ngưỡng cố định 127? Đánh giá mask bằng gì?**
Otsu chọn ngưỡng làm cực đại phương sai giữa hai lớp điểm ảnh. Nhóm em áp Otsu lên khoảng cách màu Lab tới màu nền lấy từ viền {{p:SEGMENT#border_ring}} px ({{code:src/core/segmentation.py#def otsu_color_distance}}). Dùng màu Lab vì khoảng cách Euclid trong Lab gần với khác biệt màu mắt thấy; màu nền là trung vị của viền {{p:SEGMENT#border_ring}} px. Ngưỡng cố định ({{code:src/params.py#SEGMENT}}) lấy phía tối hơn ngưỡng làm quả ({{code:src/core/segmentation.py#cv2.THRESH_BINARY_INV)}}), nên cắt nhầm phần vỏ sáng màu thành nền, vì trên ảnh xám vỏ vàng sáng gần bằng nền. Chưa có nhãn mask nên chưa tính được IoU; S1 so bằng số mảnh rời và số lỗ thủng ({{PL:S1}}).

**Q16. Tách nền rồi kết quả tăng hay giảm? Vì sao?**
S2, với mô hình màu (Hist HSV + LogReg): chỉ vùng chuối {{v:S2/metrics.json#Hist HSV (8,8,8) + LogReg C=0.1 [màu tốt nhất]|Chỉ vùng chuối#macro_f1}} so với toàn ảnh {{v:S2/metrics.json#Hist HSV (8,8,8) + LogReg C=0.1 [màu tốt nhất]|Toàn ảnh#macro_f1}}. Với cấu hình ghép, chỉ vùng chuối cũng thấp hơn toàn ảnh ({{v:S2/metrics.json#Hist H-S + HOG + LogReg C=100 [truyền thống tốt nhất]|Chỉ vùng chuối#macro_f1}} so với {{v:S2/metrics.json#Hist H-S + HOG + LogReg C=100 [truyền thống tốt nhất]|Toàn ảnh#macro_f1}}), vì mô hình đang dùng cả thông tin nền ({{PL:S2}}). L5 đưa nền phẳng và cắt theo quả vào lưới ({{code:src/params.py#L5_LEVELS}}).

**Q17. Có định vị quả chuối không? Sao không dùng sliding window hay hồi quy khung bao?**
Không: phát biểu bài toán là phân loại một ảnh một quả, dữ liệu không có nhãn khung bao. Mặt nạ tách nền cho khung bao thô, chỉ dùng ở mức "cắt theo quả" của L5 ({{code:src/params.py#L5_CROP_MARGIN}}).

**Q18. K-means trong tách nền chạy thế nào? Cụm nào là quả? Ngưỡng thích nghi đặt tham số gì?**
k = {{p:SEGMENT#kmeans_k}} trên màu Lab của từng điểm ảnh, sau khi làm mờ Gauss 5 × 5; khởi tạo k-means++, 3 lần thử, seed cố định 42; cụm chiếm đa số trên viền ảnh là nền ({{code:src/core/segmentation.py#def kmeans_color}}). Ngưỡng thích nghi: lân cận {{p:SEGMENT#adaptive_block}} × {{p:SEGMENT#adaptive_block}}, trừ {{p:SEGMENT#adaptive_c}} ({{code:src/core/segmentation.py#def adaptive}}; hai số ở {{code:src/params.py#adaptive_block=}}). S1: k-means và Otsu trên khoảng cách màu cùng số mảnh rời, Otsu ít lỗ thủng hơn (tỉ lệ lỗ thủng trung bình: Otsu {{v:S1/metrics.json#Otsu trên khoảng cách màu tới nền#mean_hole_fraction}} so với k-means {{v:S1/metrics.json#K-means màu (k=2)#mean_hole_fraction}}; {{PL:S1}}). Khác với k-means của "màu chủ đạo" (câu Q4): ở đó k = {{p:DOMINANT_K}} trên màu RGB để lấy đặc trưng, ở đây k = {{p:SEGMENT#kmeans_k}} để chia quả và nền.

**Q19. Mask nhóm dùng được hậu xử lý thế nào? Mask có sai không, sai thì kết luận còn đúng không?**
Hậu xử lý: đóng rồi mở hình thái (phần tử ellipse 5 × 5), giữ thành phần liên thông lớn nhất, lấp lỗ ({{code:src/core/segmentation.py#def clean}}). Có sai: mask này tràn ra nền ở {{v:E1_xu_ly/table_cleaning.md#Kiểm tra=Mask của bước S1#Kết quả}} ảnh (bảng làm sạch của nhánh X), còn giữ bóng đổ. Vì vậy S2 được chạy lại bằng mask mô hình nền bậc hai (S2V2, {{code:src/experiments/quocduy/segment.py#def s2_recheck}}): chỉ vùng nền còn {{v:S2/metrics_mask_v2.json#Hist HSV (8,8,8) + LogReg C=0.1 [màu tốt nhất]|Chỉ vùng nền#macro_f1}} (màu), {{v:S2/metrics_mask_v2.json#HOG 64×128 + LogReg C=0.1|Chỉ vùng nền#macro_f1}} (HOG), {{v:S2/metrics_mask_v2.json#Hist H-S + HOG + LogReg C=100 [truyền thống tốt nhất]|Chỉ vùng nền#macro_f1}} (ghép), gần như cũ; kết luận không đổi. Nói thật: không có nhãn mask nên chưa tính được IoU.

**Q20. Ảnh "chỉ vùng nền" tạo ra thế nào? Hình bóng quả có lọt vào không?**
Nới mask 12 px (ellipse 25 × 25, {{code:src/experiments/quocduy/segment.py#cv2.MORPH_ELLIPSE, (25, 25)}}) rồi lấp vùng quả bằng inpainting Telea ({{code:src/experiments/quocduy/segment.py#cv2.inpaint}}). Kiểm rò rỉ bằng hai cách: tỉ số gradient dọc viền vùng đã lấp so với nền xa quả, trung vị {{v:S2/table_leak.md#Chỉ số=Gradient trung bình#Trung vị}} (`results/S2/table_leak.md`; 1 là không còn vết), tức còn vết nhẹ; và phép thử không cần mask: ghép 4 góc ảnh 64 × 64, chỉ {{v:S2/metrics.json#_corner_foreground_fraction|%.1f}}% điểm ảnh ở góc thuộc vùng quả, HOG vẫn đạt {{v:S2/metrics.json#HOG của 4 góc ảnh (128×128) + LogReg C=0.1#macro_f1}}, Hist HSV đạt {{v:S2/metrics.json#Hist HSV (8,8,8) của 4 góc ảnh + LogReg C=0.1#macro_f1}}.

**Q21. Sao không dùng GrabCut hay một mạng phân đoạn (U-Net)?**
Nói thật: chưa thử. Lý do không đưa vào: không có nhãn mask nên không so được cách nào tốt hơn bằng IoU, và mạng phân đoạn cần nhãn mask để huấn luyện; ảnh là một quả trên nền trơn nên Otsu trên khoảng cách màu sau hậu xử lý đã cho 1 mảnh, không lỗ thủng ({{PL:S1}}); GrabCut cần khung khởi tạo và chạy lặp cho từng ảnh. Tách nền ở đồ án chỉ là công cụ kiểm tra (S2) và một yếu tố của lưới (L5), không nằm trong pipeline chính.

### 5.3 Nguyễn Thái Duy

**T1. Mặt nạ Sobel, Prewitt, Roberts khác nhau ở đâu? Laplacian là đạo hàm bậc mấy?**
Roberts 2 × 2 (đường chéo), Prewitt và Sobel 3 × 3 (Sobel có trọng số 2 ở giữa nên làm trơn hơn), Laplacian là đạo hàm bậc hai, một mặt nạ. Mặt nạ ở {{code:src/features/edge.py#KERNELS}}; độ lớn gradient {{code:src/features/edge.py#return np.sqrt(gx * gx + gy * gy)}}.

**T2. Vector cạnh 512 chiều gồm những gì?**
Tổng độ lớn gradient theo {{p:IMG_SIZE}} hàng và {{p:IMG_SIZE}} cột của ảnh xám ({{code:src/features/edge.py#return np.concatenate([mag.sum(1), mag.sum(0)])}}). Ảnh xám giữ thang 0-255, z-score trước bộ phân lớp.

**T3. Vì sao chọn Roberts trong khi C1 cho thấy Roberts nhạy nhiễu?**
Chọn theo điểm CV trên ảnh sạch: Roberts {{v:L1/table_single.md#Đặc trưng=Cạnh Roberts#KNN}}, Prewitt {{v:L1/table_single.md#Đặc trưng=Cạnh Prewitt#KNN}}, Sobel {{v:L1/table_single.md#Đặc trưng=Cạnh Sobel#KNN}}: chênh nhỏ hơn độ lệch chuẩn, chưa phân biệt được. C1 đo khi thêm nhiễu Gauss, ảnh gốc không có nhiễu đó; nếu ảnh thật có nhiễu thì nên dùng Prewitt hoặc Sobel ({{PL:C1-C2}}). Danh sách toán tử: {{code:src/params.py#EDGE_OPS}}.

**T4. HOG: vì sao 64 × 128, cell 8, 9 bin? 3780 tính thế nào?**
Tham số của bài giảng và bài báo gốc ({{code:src/params.py#HOG}}). 64 × 128 với cell 8 cho 8 × 16 cell; block 2 × 2 trượt 1 cell cho 7 × 15 block; mỗi block 4 cell × 9 bin = 36 số; 7 × 15 × 36 = 3780 ({{code:src/features/hog.py#def hog_dim}}). C3 (bộ phân lớp cố định): số bin không tạo khác biệt ({{PL:C3-C5}}); lưới tham số HOG × bộ phân lớp là L4c ({{code:src/params.py#HOG_GRID}}).

**T5. Hướng gradient có dấu hay không dấu? "Chia phiếu cho hai bin" là gì?**
Không dấu, 0-180° ({{code:src/features/hog.py#% 180.0}}). Mỗi điểm ảnh góp độ lớn gradient cho hai bin gần nhất, tỉ lệ theo khoảng cách tới tâm bin, như bài giảng ({{code:src/features/hog.py#if soft:}}).

**T6. HOG tự cài có khớp thư viện không? Chuẩn hóa block để làm gì?**
Có: chạy `python -m src.features.hog` thì so với `skimage.feature.hog` trên 20 ảnh, lệch nhỏ cỡ 10⁻⁷ ({{code:src/features/hog.py#from skimage.feature import hog as sk_hog}}). Chuẩn hóa L2 theo block ({{code:src/features/hog.py#v = v / np.sqrt((v ** 2).sum(-1, keepdims=True)}}) khử thay đổi độ sáng dạng nhân; C2 bỏ bước này thì khi ảnh tối đi điểm sụt mạnh ({{PL:C1-C2}}).

**T7. C trong Logistic Regression là gì? Vì sao Hist HSV dùng C = 0.1 còn cấu hình ghép dùng C = 100?**
C là nghịch đảo độ mạnh điều chuẩn L2: C lớn thì điều chuẩn yếu. Lưới C: {{p:LOGREG_C}} ({{code:src/params.py#LOGREG_C}}); mỗi bộ đặc trưng chọn C riêng bằng CV. Cấu hình ghép cần C lớn vì chuẩn hóa từng phần chia mỗi phần cho √d, tương đương làm nhỏ C đi d lần ({{PL:L1-fusion-by-c}}).

**T8. C = 100 là mức lớn nhất của lưới, sao biết không có C tốt hơn?**
Nói thật: chưa biết, đây là hạn chế đã ghi. Thí nghiệm bổ sung L4a mở rộng C tới {{p:LOGREG_C_EXT}} ({{code:src/params.py#LOGREG_C_EXT}}), quy tắc thay cấu hình ghi trước ({{code:src/experiments/chung/grid.py#def keep_or_replace}}).

**T9. Linear SVM khác Logistic Regression ở đâu? Vì sao chọn LogReg?**
Cùng biên tuyến tính; Linear SVM tối đa lề với hinge loss bình phương (mặc định của `LinearSVC`), LogReg tối ưu log-loss và cho xác suất. Trên Hist H-S + HOG hai bộ chênh nhỏ hơn độ lệch chuẩn; nhóm em chọn LogReg vì demo và phân tích lỗi cần xác suất. Code: {{code:src/models/traditional.py#steps.append(LinearSVC(**p))}}, lưới C của SVM {{code:src/params.py#SVM_C}}.

**T10. "Chuẩn hóa từng phần" là công thức gì? Vì sao chia cho căn số chiều?**
z-score từng chiều, rồi nhân mỗi phần với 1/√d, d là số chiều của phần đó ({{code:src/models/traditional.py#np.full(d, 1.0 / np.sqrt(d))}}). Sau z-score mỗi chiều có phương sai 1, nên một phần d chiều góp khoảng d vào bình phương khoảng cách; chia √d thì mỗi phần góp khoảng 1, HOG {{v:L1/table_single.md#Đặc trưng=HOG#Số chiều}} chiều không còn lấn át Hist H-S {{v:L1/table_single.md#Đặc trưng=Hist H-S#Số chiều}} chiều. So với z-score chung khi mỗi cách dùng C tốt nhất của nó: {{PL:L1-fusion-best}}.

**T11. Vì sao ghép màu với HOG mà không với vector cạnh? Ghép cả ba thì sao?**
Ghép với HOG tăng điểm ở mọi đặc trưng màu, ghép với vector cạnh hầu như không giúp ({{PL:L1-fusion-hog}}). Ghép cả ba là L4b (đang bổ sung).

**T12. Chọn cấu hình theo CV, sao không lấy cấu hình có điểm test cao nhất?**
Chọn theo test cho con số lạc quan. L3 đo được: trong từng họ đặc trưng đơn, chọn theo test cao hơn chọn theo CV {{v:L3/metrics.json#rows#0#Mức lạc quan (test chọn theo test - test chọn theo CV)}} (màu), {{v:L3/metrics.json#rows#1#Mức lạc quan (test chọn theo test - test chọn theo CV)}} (cạnh), {{v:L3/metrics.json#rows#2#Mức lạc quan (test chọn theo test - test chọn theo CV)}} (HOG) ({{PL:L3}}).

**T13. Vì sao không dùng Canny?**
Canny cho bản đồ cạnh nhị phân sau bước lọc cực đại và ngưỡng kép, thêm hai ngưỡng phải chọn. Vector cạnh của nhóm em cộng độ lớn gradient theo hàng và cột ({{code:src/features/edge.py#return np.concatenate([mag.sum(1), mag.sum(0)])}}), nên dùng thẳng 4 toán tử gradient ({{code:src/params.py#EDGE_OPS}}) thay vì cạnh nhị phân. Nói thật: chưa có thực nghiệm với Canny.

**T14. Mỗi quả chụp nhiều mặt, ảnh của cùng một quả có thể nằm ở cả train và test. Nhóm đo ảnh hưởng thế nào? (X1)**
Dữ liệu không có nhãn quả, nên nhóm em dùng số thứ tự trong tên file thay thế ({{code:src/experiments/thaiduy/arm_x.py#def file_number}}): {{v:E1_xu_ly/table_adjacent.md#Chỉ số=Ảnh có láng giềng#Đo được}} ảnh có láng giềng gần nhất cùng lớp (embedding MobileNetV3) mang số thứ tự cách ≤ 3, nếu ngẫu nhiên chỉ {{v:E1_xu_ly/table_adjacent.md#Chỉ số=Ảnh có láng giềng#Nếu ngẫu nhiên}}. Rồi so 5-fold ngẫu nhiên với 5-fold theo khối ảnh có số thứ tự liên tiếp trong mỗi lớp ({{code:src/experiments/thaiduy/arm_x.py#block[order] = }}): Hist HSV + LogReg {{v:E1_xu_ly/table_blocked_cv.md#Mô hình=Hist HSV#5-fold ngẫu nhiên phân tầng}} so với {{v:E1_xu_ly/table_blocked_cv.md#Mô hình=Hist HSV#5-fold theo khối ảnh liên tiếp}}, cấu hình ghép {{v:E1_xu_ly/table_blocked_cv.md#Mô hình=Hist H-S + HOG#5-fold ngẫu nhiên phân tầng}} so với {{v:E1_xu_ly/table_blocked_cv.md#Mô hình=Hist H-S + HOG#5-fold theo khối ảnh liên tiếp}} ({{PL:X1}}). Nói thật: chia ngẫu nhiên lạc quan, và test cũng chia ngẫu nhiên nên điểm test có thể lạc quan tương tự. Bước làm sạch chỉ loại {{v:E1_xu_ly/table_cleaning.md#Kiểm tra=Ảnh train gần trùng#Kết quả}} ảnh train gần trùng với val, test và {{v:E1_xu_ly/table_cleaning.md#Kiểm tra=Bản lặp gần trùng#Kết quả}} bản lặp trong train ({{code:src/experiments/thaiduy/arm_x.py#def near_dup_drop_list}}).

**T15. Tiền xử lý và tăng cường có làm 9 mô hình bền hơn không? (X2, XRUN)**
X2 chọn tổ hợp trên val: điểm chọn là trung bình macro-F1 của ảnh gốc và 6 phép thử khó, với hai mô hình đại diện ({{code:src/experiments/thaiduy/arm_x.py#def x2}}). Không xử lý được {{v:E1_xu_ly/table_selection.md#Tiền xử lý=Không xử lý#Tăng cường (train)=Không tăng cường#Điểm chọn}}; cao nhất là nền phẳng + tăng cường hình học, quang học: {{v:E1_xu_ly/table_selection.md#Tiền xử lý=Nền phẳng#Tăng cường (train)=Hình học#Điểm chọn}} ({{PL:X2-X3}}). XRUN chạy lại 9 cấu hình với tổ hợp đó ({{code:src/experiments/thaiduy/arm_x.py#def arm_x}}). Bền hơn với nền: Hist HSV + LogReg khi nền bị hoán đổi từ {{v:so_sanh_nhanh/G/table.md#Mô hình=Hist HSV#Nền hoán đổi|.3f}} lên {{v:E1_xu_ly/pipeline/table.md#Mô hình=Hist HSV#Nền hoán đổi}}. Đổi lại, trên ảnh gốc HOG giảm từ {{v:so_sanh_nhanh/G/table.md#Mô hình=HOG#Macro-F1 test|.3f}} xuống {{v:E1_xu_ly/pipeline/table.md#Mô hình=HOG#Macro-F1 test}}, và phép che 25% làm hỏng bước tách nền ({{PL:X-a}}). Biến thể X-b chỉ tăng cường bằng cách ghép quả lên nền khác, không đổi ảnh lúc dự đoán: b_mobilenetv3 giữ {{v:so_sanh_nhanh/table_stress.md#Nhánh=X-b#Ảnh gốc}} trên ảnh gốc, nền hoán đổi {{v:so_sanh_nhanh/table_stress.md#Nhánh=X-b#Nền hoán đổi}} so với {{v:so_sanh_nhanh/table_stress.md#Nhánh=G#Nền hoán đổi}} của pipeline gốc ({{PL:X-b}}).

**T16. Cân bằng trắng theo nền để làm gì? Có giúp không? (X3)**
Để khử sắc màu và độ sáng không đều của nguồn sáng: chia ảnh cho mô hình nền bậc hai (màu giấy trắng ước lượng tại từng vị trí) rồi đưa nền về mức trắng chung ({{code:src/core/preprocess.py#def white_balance}}). Gần như không giúp. X3 với Hist HSV + LogReg trên val: khi nền bị hoán đổi, không xử lý còn {{v:E1_xu_ly/table_wb_leak.md#Tiền xử lý=Không xử lý#Hist HSV + LogReg: val nền hoán đổi}}, cân bằng trắng chỉ lên {{v:E1_xu_ly/table_wb_leak.md#Tiền xử lý=Cân bằng trắng theo nền#Hist HSV + LogReg: val nền hoán đổi}} và làm ảnh val gốc giảm từ {{v:E1_xu_ly/table_wb_leak.md#Tiền xử lý=Không xử lý#Hist HSV + LogReg: val gốc}} xuống {{v:E1_xu_ly/table_wb_leak.md#Tiền xử lý=Cân bằng trắng theo nền#Hist HSV + LogReg: val gốc}}, còn nền phẳng {{v:E1_xu_ly/table_wb_leak.md#Tiền xử lý=Nền phẳng#Hist HSV + LogReg: val nền hoán đổi}} ({{code:src/experiments/thaiduy/arm_x.py#def x3}}). Lý do: hệ số tính từ màu nền rồi nhân vào cả quả, nên khi nền đổi thì màu quả lệch {{v:E1_xu_ly/x3_wb_leak.json#wb#banana_color_shift_lab|.1f}} đơn vị Lab; thông tin của nền đi vào chính màu quả ({{PL:X2-X3}}).

**T17. Vector cạnh dùng KNN k = 1, Manhattan, ưu tiên điểm gần: vì sao? Sao chỗ ghi "bình chọn số đông", chỗ ghi "ưu tiên điểm gần"?**
k chọn bằng CV trong lưới ({{code:src/params.py#KNN_K}}): k = 3, 5, 7, 9 kém k = 1 ở {{v:L1/table_factors.md#Yếu tố=Số láng giềng k=3 so với k=1#B tốt hơn}} đến {{v:L1/table_factors.md#Yếu tố=Số láng giềng k=9 so với k=1#B tốt hơn}} số cặp cấu hình; mỗi quả chụp nhiều mặt nên láng giềng gần nhất thường là ảnh khác của chính quả đó. Manhattan hơn Euclidean (cùng z-score) ở {{v:L1/table_factors.md#Yếu tố=Độ đo KNN (z-score)#A tốt hơn}} số cặp; riêng Cạnh Roberts: {{v:L1/table_knn_scale.md#Đặc trưng=Cạnh Roberts#z-score, Euclidean}} lên {{v:L1/table_knn_scale.md#Đặc trưng=Cạnh Roberts#z-score, Manhattan}}, vì Euclidean bình phương từng hiệu nên vài chiều lệch lớn chi phối khoảng cách ({{code:src/params.py#KNN_SCALINGS}}). Với k = 1 chỉ có một láng giềng nên hai cách bình chọn cho cùng kết quả: bảng lưới ghi "bình chọn số đông", cấu hình đã chốt ghi "ưu tiên điểm gần", điểm như nhau. Trên toàn lưới, ưu tiên điểm gần hơn ở {{v:L1/table_factors.md#Yếu tố=Cách bình chọn KNN#A tốt hơn}}, bằng ở {{v:L1/table_factors.md#Yếu tố=Cách bình chọn KNN#Bằng nhau}} (các cấu hình k = 1), kém ở {{v:L1/table_factors.md#Yếu tố=Cách bình chọn KNN#B tốt hơn}} số cặp ({{PL:L1-factors}}, {{PL:P1-P3}}).

### 5.4 Nguyễn Anh Khoa

**K1. Learning rate của VGG16 là bao nhiêu? Đặt ở đâu?**
Có ba con số ở ba chỗ, phải nói rõ chỗ nào. (1) Mặc định của lệnh huấn luyện khi không truyền `--lr`: {{p:CNN_TRAIN#a_vgg16#0|num}} ({{code:src/params.py#"a_vgg16": (1e-4, 40, 8)}}, đọc ở {{code:src/models/cnn/train.py#DEFAULTS[key][0]}}); đó là lr của run gốc `a_vgg16` trong lưới L2, không phải biến thể chốt. (2) `CNN_CFG`: {{p:CNN_CFG#a_vgg16#1|num}} ({{code:src/params.py#"a_vgg16": (224, 1e-3, 40, 8)}}), lr của các nhánh mở rộng T, X, G, giữ đúng công thức chốt ở bước 4-5. (3) Biến thể dùng trong bảng kết quả cuối và trên slide: run `{{p:CNN_FINAL#a_vgg16#0}}`, lr {{p:CNN_FINAL#a_vgg16#1|num}} ({{code:src/params.py#"a_vgg16": ("a_vgg16_lr1e-2"}}), cao nhất trên val trong lưới L2; lr thật của run ghi trong `results/cnn/a_vgg16_lr1e-2/metrics.json` là {{v:cnn/a_vgg16_lr1e-2/metrics.json#lr|num}}. Câu trả lời ngắn khi bị hỏi dồn: "mô hình VGG16 trong bảng kết quả dùng lr {{p:CNN_FINAL#a_vgg16#1|num}}".

**K2. Transfer learning là gì? Đóng băng nghĩa là gì trong code?**
Dùng lại thân mạng đã học trên ImageNet làm bộ rút đặc trưng, chỉ học phần đầu mới. Đóng băng là `trainable = False`: trọng số thân không cập nhật ({{code:src/models/cnn/models.py#m.trainable = False}}).

**K3. VGG16 cần ảnh ở thang nào? Vì sao trừ trung bình mà không chia 255? RGB hay BGR?**
Ảnh 0-255, trừ trung bình ImageNet từng kênh {{p:IMAGENET_MEAN_RGB}} ({{code:src/params.py#IMAGENET_MEAN_RGB}}, lớp {{code:src/models/cnn/models.py#layers.Normalization(mean=IMAGENET_MEAN_RGB}}), không chia 255, vì trọng số gốc học với ảnh xử lý kiểu "caffe". Trọng số gốc học trên ảnh BGR nên nhóm em đảo trục kênh của kernel tích chập đầu ({{code:src/models/cnn/models.py#w[0] = w[0][:, :, ::-1, :]}}) để đưa thẳng ảnh RGB vào.

**K4. Đầu phân lớp gồm những lớp nào, bao nhiêu tham số được học?**
Flatten → Dense(1024) → Dense(256) → Softmax(4), như ví dụ bài giảng ({{code:src/models/cnn/models.py#def a_vgg16_head}}): {{v:N1/table_totals.md#Mô hình=a_vgg16#Tham số được huấn luyện}} tham số được học trên tổng {{v:N1/table_totals.md#Mô hình=a_vgg16#Tổng số tham số}} ({{PL:N1-N2}}).

**K5. Vì sao lr 1e-2 cho VGG16 nhưng 1e-4 khi fine-tune MobileNetV3? lr 1e-3 khi fine-tune thì sao?**
Hai việc khác nhau: VGG16 chỉ học phần đầu mới (khởi tạo ngẫu nhiên) nên chịu được lr lớn; fine-tune sửa trọng số ImageNet đã tốt nên cần lr nhỏ. N4: fine-tune MobileNetV3 với lr 1e-3 dao động mạnh trên val, lr 1e-4 ổn định ({{PL:N4}}). lr chốt: {{p:CNN_FINAL#b_mobilenetv3#1|num}} ({{code:src/params.py#"b_mobilenetv3": ("b_mobilenetv3_lr1e-4"}}).

**K6. Vì sao MobileNetV3-Small? Kích thước file, thời gian dự đoán?**
Máy chỉ có CPU: bản Small fine-tune được toàn mạng và đủ nhẹ cho demo. N6: {{v:N6/metrics.json#b_mobilenetv3#params_total}} tham số, file {{v:N6/metrics.json#b_mobilenetv3#file_mb|.1f}} MB, dự đoán {{v:N6/metrics.json#b_mobilenetv3#predict_ms_single_image|.1f}} ms một ảnh; VGG16 {{v:N6/metrics.json#a_vgg16#file_mb|.1f}} MB, {{v:N6/metrics.json#a_vgg16#predict_ms_single_image|.1f}} ms ({{PL:N6}}). Thân mạng: {{code:src/models/cnn/models.py#def b_backbone}}.

**K7. ResNet50: đường tắt để làm gì? Vì sao chỉ mở băng conv5?**
Đường tắt cộng đầu vào vào đầu ra, khối chỉ học phần chênh nên gradient đi qua được nhiều lớp. Chỉ mở conv5 vì CPU: fine-tune toàn mạng ResNet50 quá chậm, và khối cuối là phần đặc trưng gần với bài toán nhất ({{code:src/models/cnn/models.py#l.trainable = l.name.startswith("conv5")}}).

**K8. Vì sao phải đóng băng BatchNorm khi fine-tune?**
Ở chế độ huấn luyện, BatchNorm dùng thống kê của từng lô nhỏ thay cho thống kê ImageNet, embedding đổi hẳn và đầu phân lớp của giai đoạn 1 không dùng được nữa (N4, {{PL:N4}}). Code: {{code:src/models/cnn/models.py#if isinstance(l, layers.BatchNormalization):}}.

**K9. Fine-tune hơn đóng băng bao nhiêu? Có đáng không?**
Trên val: MobileNetV3 đóng băng đạt {{v:N4/metrics.json#b_mobilenetv3_s1#metrics#macro_f1}}, fine-tune (lr 1e-4) đạt {{v:N4/metrics.json#b_mobilenetv3_lr1e-4#metrics#macro_f1}}; ResNet50 đóng băng {{v:N4/metrics.json#b_resnet50_s1#metrics#macro_f1}}. Mức tăng nhỏ vì giai đoạn 1 đã cao, mỗi ô một seed nên chênh vài ảnh nằm trong nhiễu; nhóm em vẫn dùng fine-tune vì lưới chọn nó trên val (trang {{trang:k-b-dev}}).

**K10. VGG16 có thử tăng cường ảnh không?**
Nói thật: chưa, vì đặc trưng thân được tính sẵn một lần nên không áp tăng cường trực tiếp được. Thí nghiệm bổ sung L8a tăng cường ngoại tuyến {{p:OFFLINE_AUG}} bản mỗi ảnh ({{code:src/params.py#OFFLINE_AUG}}), L8b mở băng block5 ({{code:src/params.py#FT5_LRS}}).

**K11. Mỗi cấu hình chạy mấy seed? Chênh 0.001 trên val có ý nghĩa không?**
Nói thật: lưới L2 mỗi ô một seed ({{p:SEED}}). Nhiễu giữa các seed đo ở N3 khoảng {{p:SEED_TOL|num}}, nên chênh 0.001 chưa có ý nghĩa. L8d chạy thêm seed {{p:CNN_SEEDS}} cho các ô gần ô cao nhất ({{code:src/params.py#CNN_SEEDS}}, {{code:src/params.py#SEED_TOL}}), chọn theo trung bình ({{code:src/experiments/chung/grid.py#def pick_cell}}).

**K12. Dữ liệu lệch lớp thì xử lý thế nào? Vì sao cuối cùng không dùng?**
Thử trọng số lớp, lấy mẫu lại và tăng cường riêng lớp ít, chỉ trên phần huấn luyện ({{code:src/models/cnn/train.py#if a.class_weight:}}). I2: với MobileNetV3 cả bốn cách đều 1.0000 trên val, nên không có lý do thêm vào mô hình cuối; ở mô hình yếu chúng chỉ đổi precision lấy recall ({{PL:I1-I2}}).

**K13. Grad-CAM tính thế nào?**
Lấy bản đồ đặc trưng A của lớp tích chập cuối, gradient của điểm lớp (trước softmax) theo A, trung bình gradient theo không gian làm trọng số mỗi kênh, cộng có trọng số rồi lấy phần dương ({{code:app/core.py#def gradcam}}, trọng số ở {{code:app/core.py#w = tf.reduce_mean(g, axis=(1, 2))}}).

**K14. Mô hình đúng 371/371 thì có chắc tốt không? Đổi nền thì sao?**
Chưa chắc: xóa quả, MobileNetV3 vẫn đạt {{v:S2/cnn_metrics.json#b_mobilenetv3_lr1e-4|Chỉ vùng nền#macro_f1}}; ghép quả lên nền ảnh lớp khác còn {{v:so_sanh_nhanh/G/b_mobilenetv3/metrics.json#stress#swapbg#macro_f1}}. Thêm ảnh train có nền thay ngẫu nhiên (nhánh X-b) thì nền hoán đổi lên {{v:E1_xu_ly/pipeline_b/b_mobilenetv3/metrics.json#stress#swapbg#macro_f1}} ({{PL:X-b}}).

**K15. Nhóm tái hiện bài báo thế nào, ra bao nhiêu?**
Rút đặc trưng ViT-B/16 ImageNet rồi SVM, chấm 5-fold theo đúng giao thức bài báo: {{v:E3_bai_bao/metrics.json#vit_b16|svm_rbf#paper_protocol#accuracy|%.2f}}% so với {{v:E3_bai_bao/table_protocols.md#Bộ rút đặc trưng=ViT#Bộ phân lớp=SVM (RBF#Bài báo công bố: accuracy (%)}}% công bố. Khi giữ nhóm theo ảnh gốc thì còn {{v:E3_bai_bao/metrics.json#vit_b16|svm_rbf#group_protocol#accuracy|%.2f}}% ({{PL:B}}; code {{code:src/experiments/khoa/papers.py#"vit_b16": ("B2"}}).

**K16. Lấy embedding CNN đưa vào KNN hay SVM thì sao?**
N7: embedding MobileNetV3 đã fine-tune cộng KNN rất cao; embedding VGG16 ImageNet chưa học trên chuối thì kém đặc trưng màu ({{PL:N7-N8}}). Lưới đầy đủ embedding ImageNet × bộ phân lớp là L9 ({{code:src/params.py#EMBEDDINGS}}).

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

## 3. Kịch bản demo (80 giây, trang {{trang:chung-demo}})

Lời nói của demo nằm ở trang {{trang:chung-demo}} phía trên (các chỉ dẫn thao tác trong ngoặc vuông). Mục này là phần chuẩn bị và cách xử lý khi bị yêu cầu chạy ảnh khác.

Demo có hai mô hình. `a_lenet` là biến thể đã chốt `a_lenet_s128_sgd1e-3_b16` (ảnh 128, xem `models/models.json`). `trad_best` chính là `trad_fusion`. `a_vgg16` không có trong demo vì quá nặng.

Chuẩn bị trước buổi báo cáo:

- Mở sẵn chương trình bằng `python app/app.py`, mở trình duyệt ở http://127.0.0.1:7860. Lần dự đoán đầu của mỗi mô hình mất vài giây để nạp, nên bấm thử một lần trước khi lên trình bày.
- Ở tab 6, bấm sẵn **Tính metric** một lần cho tập test để lần bấm trên lớp ra kết quả ngay.
- Chỉ dùng các ảnh ví dụ có sẵn trong demo, là những ảnh nhóm đã chạy thử và biết chắc kết quả.
- Ảnh ví dụ Sagor Kola (`Sagor_Kola_110`, ảnh test) bị `a_lenet` đoán thành Bangla Kola (một trong các ảnh sai ở trang {{trang:k-lenet-errors}}). Kịch bản không dùng ảnh này; nếu bị yêu cầu chạy thì nói trước là mô hình sai ảnh này.
- Grad-CAM của `a_lenet` ở tab 3: ảnh Bangla, Sabri, Sagor sáng ở nền; ảnh Champa sáng ở quả. Demo Grad-CAM dùng ảnh Sabri (như ảnh chụp trong báo cáo).
- Ngưỡng nhắc "không chắc chắn" của demo: {{code:app/core.py#LOW_CONF}}. Đây là quy ước của demo, không rút ra từ thí nghiệm.

| Bước | Thao tác | Ý chính khi nói |
|---|---|---|
| 1 | Tab **1. Dự đoán**: ảnh ví dụ Sabri Kola, bấm **Dự đoán** | tên giống, xác suất bốn lớp, thời gian; mô hình `a_lenet` |
| 2 | Tab **2. So sánh mô hình**: ảnh ví dụ Champa Kola, bấm **Chạy tất cả mô hình** | hai mô hình (`a_lenet`, `trad_best`) cùng trả về Champa Kola |
| 3 | Tab **3. Giải thích (Grad-CAM)**: ảnh ví dụ Sabri Kola, bấm **Tạo bản đồ nhiệt** | vùng sáng là vùng ảnh ảnh hưởng lớn tới điểm của lớp dự đoán; với `a_lenet` vùng sáng nằm chủ yếu ở nền, quả gần như không sáng; nhóm chưa giải thích được. Không nói "mạng nhìn vào đâu" |
| 4 | Tab **6. Đánh giá theo metric**: chọn LeNet, bấm **Tính metric** | độ đo tính lại trên test, khớp bảng kết quả (macro-F1 {{v:G/a_lenet/metrics.json#macro_f1}}); LeNet của demo là biến thể đã chốt, ảnh 128 |
| thêm | Tab **4. Thử độ bền**, mẫu "Nhiễu σ=10" (chỉ khi còn thời gian) | dùng `a_lenet`, là mô hình mặc định của tab 4; macro-F1 trên bộ kiểm tra khó {{v:G/a_lenet/metrics.json#stress#noise10#macro_f1}}, so với {{v:G/a_lenet/metrics.json#macro_f1}} trên test sạch |

Bước "thêm" chỉ nói về `a_lenet`. Không nói `trad_fusion` bền với nhiễu: trên bộ kiểm tra khó, nhiễu σ=10 làm `trad_fusion` còn {{v:G/trad_fusion/metrics.json#stress#noise10#macro_f1}}. Mẫu nhiễu của demo nằm ở {{code:app/app.py#"Nhiễu σ=10"}}.

**Khi thầy hoặc các bạn yêu cầu chạy một ảnh khác:**

1. Nói trước dự đoán của mình. Ảnh chuối thuộc 4 giống, một quả trên nền trơn: "Em dự đoán chương trình sẽ nhận đúng." Ảnh ngoài phạm vi (giống khác, quả khác, con vật, nải chuối, nền phức tạp): "Ảnh này nằm ngoài phạm vi bài toán. Chương trình vẫn chạy và sẽ trả về một trong bốn giống, vì đầu ra của bài toán chỉ có bốn lớp."
2. Chạy ảnh. Chương trình không báo lỗi với bất kỳ ảnh nào.
3. Khi được hỏi kết quả đúng hay sai với ảnh ngoài phạm vi: "Chương trình chạy đúng theo phát biểu bài toán: output là một trong bốn giống. Ảnh này không thuộc tập nhãn nên không có nhãn đúng để so. Muốn chương trình trả lời 'không phải bốn giống này' thì phải phát biểu lại bài toán với lớp thứ năm; phần đó nhóm em chưa làm và đã ghi trong hạn chế."
4. Không nói rằng ảnh ngoài phạm vi sẽ có xác suất thấp: mô hình chỉ chia xác suất cho 4 lớp, nên ảnh ngoài phạm vi vẫn có thể ra xác suất rất cao. Dòng nhắc "mô hình không chắc chắn" chỉ hiện khi xác suất cao nhất dưới ngưỡng {{code:app/core.py#LOW_CONF}}; ngưỡng này là quy ước của demo.
5. Không tự chọn ảnh khó để chạy. Chỉ chạy ảnh ngoài kịch bản khi được yêu cầu.

## 4. Nếu thiếu thời gian (bản rút)

Các trang dưới đây vẫn để trên màn hình, chỉ nói đúng câu ở cột cuối rồi chuyển trang; các trang khác nói như mục 2. Số giây còn lại theo phần và độ lệch giữa ba phần riêng tính ở dòng dưới bảng. Trang tài liệu tham khảo không rút (câu khai báo AI phải nói đủ).

{{BANG_CAT_GIO}}

Không rút các trang sau, vì chúng ứng với mục chấm trong phiếu đánh giá hoặc là chỗ cho thấy mỗi lựa chọn đều có thực nghiệm: lý do ({{trang:chung-reason}}), phát biểu bài toán ({{trang:chung-problem}}), dataset ({{trang:chung-data}}), độ đo ({{trang:chung-metric}}), các trang "chọn cấu hình" ({{trang:td-color-dev}}, {{trang:td-segment-dev}}, {{trang:qd-hog-dev}}, {{trang:qd-fusion-dev}}, {{trang:k-cnn-dev}}), thực nghiệm nhóm tự thiết kế về tách nền ({{trang:td-background}}), lưới bộ tối ưu của CNN ({{trang:k-lenet-opt}}, {{trang:k-vgg16-opt}}), so sánh trên test ({{trang:chung-compare}}), khác tài liệu tham khảo ({{trang:chung-vs-paper}}), kết luận ({{trang:chung-conclusion}}).

Nếu còn trễ hơn nữa: ở các trang "ý tưởng" còn lại chỉ nói câu đầu; mục "Nếu thầy hỏi" để dành cho phần hỏi đáp.

## 5. Câu hỏi dự trù

Mỗi câu trả lời có con số (đọc từ `results/` lúc dựng file này) và **chỗ trong code** dạng `file:dòng`. Khi thầy bảo mở code, mở đúng dòng đó; tham số nằm ở `src/params.py`. Bảng số liệu ở các trang phụ lục ghi trong câu trả lời. Danh sách dài hơn: `docs/hoi-dap-bao-ve.md`.

Nguyên tắc khi trả lời: trả lời bằng số và chỉ vào bảng hoặc dòng code; câu nào chưa có thực nghiệm thì nói thật là chưa có và không đoán thêm; đã trả lời đúng thì giữ câu trả lời khi bị hỏi vặn lại, chỉ đổi khi người hỏi đưa ra số liệu hay lập luận mới.

### 5.1 Chung cho cả ba người (ai cũng phải trả lời được)

**C1. Bài toán này là phân loại hay phát hiện đối tượng? Ảnh có hai quả thì sao?**
Phân loại ảnh tĩnh: input là một ảnh chụp một quả chuối, output là một trong bốn giống kèm xác suất bốn lớp. Nhóm em không định vị quả, không có khung bao. Ảnh hai quả nằm ngoài giả định, chương trình vẫn trả về đúng một nhãn. Bốn nhãn: {{code:src/config.py#CLASS_NAMES}}.

**C2. Ảnh đưa vào mô hình đang ở thang 0-255 hay 0-1?**
Tùy thành phần; bảng dưới lấy từ dòng code làm việc đó (bảng gốc: {{code:src/params.py#INPUT_SCALE}}). Trong hai CNN: chỉ LeNet chia 255, và việc chia nằm trong mô hình ({{code:src/models/cnn/models.py#layers.Rescaling(1 / 255.0, name="rescale")(inp)}}). VGG16 nhận 0-255 rồi trừ trung bình ImageNet, không chia 255 ({{code:src/models/cnn/models.py#layers.Normalization(mean=IMAGENET_MEAN_RGB}}).

{{BANG_THANG_GIA_TRI}}

**C3. Tham số này đặt ở đâu? Seed bao nhiêu, chia tập thế nào, vì sao 70/15/15, vì sao 5 fold?**
Tham số chính ở `src/params.py`. Seed {{p:SEED}} ({{code:src/params.py#SEED}}), tỉ lệ {{p:SPLIT}} ({{code:src/params.py#SPLIT}}), phân tầng theo lớp; lệnh chia thật ở {{code:src/experiments/chung/split_data.py#train_test_split(df, test_size=0.30}} (giá trị trong params là bản ghi lại, `test_params` kiểm hai chỗ trùng nhau). Kết quả: train {{v:G/a_lenet/metrics.json#n_train}} ảnh, val và test mỗi tập {{v:G/a_lenet/metrics.json#n_test}} ảnh. Val đủ lớn để chọn cấu hình CNN mà test vẫn đủ để chấm. {{p:N_FOLDS}} fold ({{code:src/params.py#N_FOLDS}}) cho độ lệch chuẩn giữa các fold, dùng làm thước đo "chưa đủ cơ sở phân biệt"; mỗi fold vẫn đủ ảnh của cả bốn lớp.

**C4. Cross-validation làm thế nào?**
Hướng truyền thống: {{p:N_FOLDS}}-fold phân tầng, xáo trộn với seed cố định, trên train + val ({{code:src/core/cv.py#StratifiedKFold(n_splits, shuffle=True, random_state=seed)}}). Mỗi fold học lại cả bước chuẩn hóa lẫn bộ phân lớp, vì z-score nằm trong pipeline ({{code:src/models/traditional.py#return make_pipeline(*steps)}}), nên trung bình và độ lệch chuẩn chỉ tính trên phần huấn luyện của fold đó. Điểm báo cáo là trung bình ± độ lệch chuẩn macro-F1 qua các fold ({{code:src/core/cv.py#"macro_f1_std": float(np.std(f1["clean"]))}}). CNN không chạy CV (huấn luyện 5 lần mỗi cấu hình quá tốn thời gian): học trên train, chọn theo val, mỗi ô chạy 3 seed ({{code:src/params.py#CNN_SEEDS}}).

**C5. Có rò rỉ tập test không?**
Test không dùng để chọn; L3 và test 3 seed chỉ để báo cáo. Truyền thống chọn bằng CV trên train + val. CNN chọn theo trung bình macro-F1 val của 3 seed ({{code:src/experiments/chung/grid.py#def pick_cell}}); dừng sớm cũng theo val ({{code:src/models/cnn/train.py#class F1Checkpoint}}). Test chấm cấu hình đã chọn ({{code:src/experiments/chung/final_eval.py#bootstrap_ci}} tính khoảng tin cậy trên đó). Hai điều nhóm em tự khai. Một: L3 chấm cả {{v:L3/metrics.json#n_configs}} cấu hình trên test, chỉ để đo mức lạc quan của cách chọn theo test ({{PL:L3}}). Hai: các bảng L11-L14 có cột test của 3 seed, chỉ để báo cáo. Ngoài ra mỗi quả chụp nhiều mặt, nên ảnh cùng một quả có thể ở cả train lẫn test. Rò rỉ kiểu bản Augmented (tăng cường trước khi chia) thì nhóm em đã đo và tránh ({{PL:D1}}).

**C6. Vì sao dùng macro-F1 làm chỉ số chính?**
Dữ liệu lệch lớp (Champa Kola {{v:D2/table_versions.md#Lớp=Champa Kola#Version 2}} ảnh, Bangla Kola {{v:D2/table_versions.md#Lớp=Bangla Kola#Version 2}} ảnh). Bộ phân lớp luôn đoán lớp đông nhất có accuracy {{v:I1/metrics.json#Luôn đoán lớp đông nhất (Champa Kola)#accuracy}} nhưng macro-F1 chỉ {{v:I1/metrics.json#Luôn đoán lớp đông nhất (Champa Kola)#macro_f1}}. Macro-F1 là trung bình F1 của bốn lớp, mỗi lớp trọng số như nhau ({{code:src/core/metrics.py#"macro_f1": float(f1_score(y_true, y_pred, average="macro"}}), nên lớp ít ảnh bị nhận kém sẽ lộ ra. Ví dụ đọc ma trận nhầm lẫn: {{PL:metric-example}}.

**C7. Khoảng tin cậy bootstrap tính thế nào? Vì sao cần? (ngoài bài giảng, Efron)**
Lấy mẫu lại có hoàn lại {{v:G/a_lenet/metrics.json#n_test}} ảnh test {{p:BOOTSTRAP_N}} lần ({{code:src/params.py#BOOTSTRAP_N}}), mỗi lần tính macro-F1, lấy phân vị 2.5% và 97.5% làm khoảng tin cậy 95% ({{code:src/experiments/chung/final_eval.py#def bootstrap_ci}}; seed {{p:SEED}}). Cần vì tập test nhỏ: hai mô hình chênh một hai ảnh có thể chỉ do ảnh nào rơi vào test. Hai quy ước nhóm tự đặt. Một: trên CV, chênh nhỏ hơn độ lệch chuẩn giữa các fold thì nói "chưa đủ cơ sở phân biệt". Hai: chỉ thay cấu hình đã chốt khi cấu hình mới hơn quá một độ lệch chuẩn, ghi trước khi chạy ({{code:src/experiments/chung/grid.py#def keep_or_replace}}).

**Nếu thầy hỏi "điểm bền tính thế nào?"** (độ đo nhóm tự định nghĩa cho bộ kiểm tra khó, nhánh G): điểm bền là trung bình macro-F1 trên 6 phiên bản biến đổi của tập test. Sáu phép: nền hoán đổi (quả ghép lên nền của ảnh lớp khác), V × 0.6, V × 1.4, nhiễu Gauss σ=10, xoay +30°, che 25% (danh sách phép: {{code:src/core/stress.py#STRESS = }}; công thức: {{code:src/experiments/chung/pipeline.py#"robust_score": float(np.mean(}}). Mỗi phép có trọng số như nhau. Đây là biến đổi tổng hợp, không thay được ảnh chụp thật ở bối cảnh khác. Điểm bền của `trad_fusion` là {{v:G/trad_fusion/metrics.json#robust_score}}, của `a_vgg16` là {{v:G/a_vgg16/metrics.json#robust_score}}.

**C8. Kết quả 1.0000 có đáng tin không? Có quá khớp không?**
Chỉ một mô hình đúng hết test: `trad_fusion` (0 ảnh sai trên {{v:G/trad_fusion/metrics.json#n_test}}). Khoảng tin cậy của nó là [1.0000; 1.0000], suy biến vì không có ảnh sai nên mọi mẫu bootstrap đều ra 1.0000. Khi đó dùng quy tắc 3/n: với 0 lỗi trên n ảnh, cận trên 95% của tỉ lệ lỗi thật khoảng 3/n, với n = {{v:G/trad_fusion/metrics.json#n_test}}. Mỗi ảnh sai ứng với một bước nhỏ của accuracy, nên 0 sai so với 1 sai của `trad_color` chỉ là chênh một ảnh. Không có nghĩa mô hình nhận giống chuối hoàn hảo. Chỉ nhìn vùng nền, `trad_fusion` vẫn đạt {{v:S2/metrics.json#Hist H-S + HOG + LogReg C=100 [truyền thống tốt nhất]|Chỉ vùng nền#macro_f1}} (S2). Khi quả bị ghép lên nền của lớp khác, nó tụt còn {{v:G/trad_fusion/metrics.json#stress#swapbg#macro_f1}} ({{PL:G-examples}}).

**C9. Phần của nhóm khác tài liệu tham khảo ở đâu?**
Trang {{trang:chung-vs-paper}}. Nhóm làm thêm năm việc. D1 và D2: đo rò rỉ khi tăng cường trước khi chia, và đối chiếu hai phiên bản dataset ({{PL:D1}}, {{PL:D2}}). S2 và S2CNN: kiểm tra thiên lệch nền bằng cách chỉ đưa vùng nền hoặc vùng quả vào mô hình. Nhánh G: bộ kiểm tra khó 6 phép biến đổi. L3: đo mức lạc quan khi chọn theo test ({{PL:L3}}). Quy tắc chọn truyền thống ghi trước khi chạy, và mọi mô hình CNN chạy 3 seed. Số của bài báo chỉ được trích kèm nguồn [n] ở trang {{trang:chung-vs-paper}}; nhóm không có số tái hiện của bài báo.

**C10. Em dùng AI vào việc gì? Dòng code này làm gì?**
Nói đúng như mục 7.3 của báo cáo (tóm tắt ở trang {{trang:chung-refs}}): Claude Code (các mô hình Claude Opus và Fable) và Codex CLI. AI đề xuất kế hoạch thí nghiệm, thiết kế các lưới bổ sung và quy tắc chọn, dàn ý slide, câu hỏi dự trù. AI hỗ trợ viết và tổ chức lại code, chạy thí nghiệm, soạn nháp báo cáo và slide, rà soát chéo kết quả. Nhóm xem xét mọi đề xuất rồi mới dùng. Số liệu do code của nhóm sinh ra, lưu trong `results/`; cấu hình máy ghi trong `results/environment*.txt`. Mỗi người phải tự đọc hết các file trong thư mục của mình (`src/experiments/<tên>/`, các file đặc trưng hoặc mô hình mình trình bày) để giải thích được từng dòng khi được chỉ vào.

**C11. Dataset nhóm tự thu thập hay có sẵn?**
Có sẵn: BananaImageBD Version 2 của Ferdaus và cộng sự, Mendeley Data, giấy phép CC BY 4.0. Version 2 có {{v:D2/table_versions.md#Lớp=Tổng#Version 2}} ảnh gốc. Nhóm em chỉ chia lại thành train, val, test; danh sách ảnh từng tập ở `data/splits/`.

**C12. CNN chạy trên máy nào? Chạy lại trên máy khác có ra cùng số không?**
Huấn luyện CNN trên WSL2 với GPU RTX 4060. Bước đánh giá cuối chạy trên Windows CPU, cùng phiên bản thư viện. Dự đoán CNN trên CPU trùng số ghi lúc huấn luyện trên GPU. Phần vượt ngưỡng của L10 chỉ 0.0003 (0.0054 so với 0.0051) nên là quyết định sát ngưỡng. Hai cấu hình này tính trên WSL và trên Windows cho cùng số. Riêng vector cạnh + LogReg (C1, L1 họ cạnh) lệch giữa các lần chạy tới chữ số thập phân thứ ba; số của C1 và L1 họ cạnh tính trên WSL, bảng chốt cấu hình truyền thống tính trên Windows. Không có số CPU so với GPU trong `results/`, nên không đưa số.

**C13. Vì sao chỉ dùng các phương pháp này, không dùng mô hình mạnh hơn hay kỹ thuật khác ngoài bài giảng? (câu "vì sao không dùng")**
Đồ án giữ trong phạm vi bài giảng CS231: KNN, Logistic Regression, LeNet, VGG16 đóng băng. Lý do là phạm vi môn học, không phải vì đã so và thấy phương pháp khác kém. Nhóm không có số của phương pháp nào khác trong `results/`, nên không kết luận chúng tốt hay kém trên bộ dữ liệu này. Phương pháp ngoài bài giảng chỉ dùng ở chỗ cần cho đánh giá hoặc kiểm thử (bootstrap, Grad-CAM, inpainting, Hellinger, dừng sớm, momentum), mỗi cái nói một câu kèm nguồn. Lưới truyền thống có {{v:L1/summary.json#n_configs}} cấu hình ({{PL:L1-fusion-best}}).

### 5.2 Nguyễn Thái Duy

**T1. Vì sao histogram HSV dùng 8 bin mỗi kênh? 16 bin thì sao?**
{{p:HSV_BINS}} bin ({{code:src/params.py#HSV_BINS}}). Thí nghiệm M3 (bộ phân lớp cố định): 4 bin mỗi kênh kém rõ; 16 bin mỗi kênh là 4096 chiều, phần lớn phần tử bằng 0 nên KNN giảm ({{PL:M3}}). Lưới đầy đủ số bin × bộ phân lớp là L6 ({{code:src/params.py#COLOR_BINS_GRID}}). Tốt nhất là {{v:L6/table_rule.md#Mô hình=trad_color#Cấu hình mới tốt nhất}}, CV {{v:L6/table_rule.md#Mô hình=trad_color#CV mới}} so với {{v:L6/table_rule.md#Mô hình=trad_color#CV đã chốt}}. Chênh chưa quá một độ lệch chuẩn nên giữ 8 bin ({{PL:L6}}).

**T2. Kênh H của OpenCV chạy từ đâu tới đâu? Vì sao bỏ kênh V?**
H của OpenCV với ảnh 8 bit là 0-179 (chia đôi độ), S và V 0-255; khoảng histogram khai báo ở {{code:src/features/color.py#[0, 180, 0, 256, 0, 256]}}. Bỏ V vì V là độ sáng. M2 nhân V với 0.6: Hist HSV LogReg sụt {{v:M2/table.md#Đặc trưng=Hist HSV (8,8,8)#Bộ phân lớp=LogReg#Sụt (V×0.6)}}, Hist H-S LogReg chỉ sụt {{v:M2/table.md#Đặc trưng=Hist H-S (8,8)#Bộ phân lớp=LogReg#Sụt (V×0.6)}} ({{PL:M2}}). Hist H-S: {{code:src/features/color.py#def hs_hist}}. Hist H-S là phần màu của `trad_fusion`.

**T3. Histogram có chuẩn hóa không? Moment màu và màu chủ đạo là gì, vì sao k = 3?**
Mỗi histogram chia cho tổng nên tổng bằng 1 ({{code:src/features/color.py#h / max(h.sum(), 1e-9)}}); trước bộ phân lớp còn z-score trong pipeline ({{code:src/models/traditional.py#[StandardScaler()]}}). Moment màu: trung bình, độ lệch chuẩn và moment bậc ba của từng kênh, 9 chiều ({{code:src/features/color.py#def color_moments}}). Màu chủ đạo: k-means với k = {{p:DOMINANT_K}} ({{code:src/params.py#DOMINANT_K}}) trên ảnh thu nhỏ {{p:DOMINANT_SIZE}} × {{p:DOMINANT_SIZE}}, khởi tạo k-means++ và seed cố định ({{code:src/features/color.py#cv2.KMEANS_PP_CENTERS}}). L10 dò k trong {{p:DOMINANT_GRID}}; nó không thành đặc trưng cuối ({{PL:L10}}).

**T4. CCV khác histogram ở đâu? Vì sao `trad_color` đổi từ Hist HSV sang CCV, quyết định này đáng tin không?**
CCV tách mỗi màu thành phần "liên kết" (nằm trong vùng liên thông đủ lớn) và "không liên kết", nên nhạy với bố cục; histogram thì không ({{code:src/features/color.py#coherent = sizes[lab] >= tau}}, M5, {{PL:M5}}). L10 dò mức lượng tử và ngưỡng liên kết ({{code:src/params.py#CCV_GRID}}). Cấu hình tốt nhất của L10 {{v:L10/table_rule.md#Mô hình=trad_color#Cấu hình mới tốt nhất}} đạt CV {{v:L10/table_rule.md#Mô hình=trad_color#CV mới}}, cấu hình chọn ở L1 {{v:L10/table_rule.md#Mô hình=trad_color#CV đã chốt}}; chênh {{v:L10/table_rule.md#Mô hình=trad_color#Chênh (mới - đã chốt)}}, quyết định "{{v:L10/table_rule.md#Mô hình=trad_color#Quyết định}}". Nói thẳng đây là quyết định sát ngưỡng: +0.0054 so với ĐLC 0.0051. Phần vượt ngưỡng chỉ 0.0003; hai cấu hình này tính trên WSL và trên Windows cho cùng số ({{PL:L10}}).

**T5. Mặt nạ Sobel, Prewitt, Roberts khác nhau ở đâu? Laplacian là đạo hàm bậc mấy?**
Roberts 2 × 2 (đường chéo), Prewitt và Sobel 3 × 3 (Sobel có trọng số 2 ở giữa nên làm trơn hơn), Laplacian là đạo hàm bậc hai, một mặt nạ. Mặt nạ ở {{code:src/features/edge.py#KERNELS}}; độ lớn gradient {{code:src/features/edge.py#return np.sqrt(gx * gx + gy * gy)}}; danh sách toán tử {{code:src/params.py#EDGE_OPS}}.

**T6. Vector cạnh 512 chiều gồm những gì? Vì sao chọn Roberts trong khi C1 cho thấy Roberts nhạy nhiễu?**
Tổng độ lớn gradient theo {{p:IMG_SIZE}} hàng và {{p:IMG_SIZE}} cột của ảnh xám ({{code:src/features/edge.py#return np.concatenate([mag.sum(1), mag.sum(0)])}}). Roberts được chọn theo điểm CV trên ảnh sạch: Roberts {{v:L1/table_single.md#Đặc trưng=Cạnh Roberts#KNN}}, Prewitt {{v:L1/table_single.md#Đặc trưng=Cạnh Prewitt#KNN}}, Sobel {{v:L1/table_single.md#Đặc trưng=Cạnh Sobel#KNN}}, Laplacian {{v:L1/table_single.md#Đặc trưng=Cạnh Laplacian#KNN}}. Chênh với Prewitt và Sobel nhỏ hơn độ lệch chuẩn. C1 đo khi thêm nhiễu Gauss: ở σ=5 vector Roberts đổi {{v:C1/table_feature_change.md#Toán tử=Roberts#σ=5}}, Prewitt {{v:C1/table_feature_change.md#Toán tử=Prewitt#σ=5}} ({{PL:C1-C2}}). Nhiễu σ=10 làm `trad_edge` còn {{v:G/trad_edge/metrics.json#stress#noise10#macro_f1}} trên bộ kiểm tra khó, khớp C1. Ảnh gốc không có nhiễu đó. Nếu ảnh thật có nhiễu thì nên dùng Prewitt hoặc Sobel.

**T7. Vì sao không dùng Canny?**
Canny cho bản đồ cạnh nhị phân sau lọc cực đại và ngưỡng kép, thêm hai ngưỡng phải chọn. Vector cạnh của nhóm cộng độ lớn gradient theo hàng và cột, nên dùng thẳng gradient của 4 toán tử ({{code:src/features/edge.py#def gradient_magnitude}}). Canny không nằm trong 4 toán tử nhóm dùng. Nói thật: chưa có thực nghiệm với Canny.

**T8. Vì sao KNN dùng k = 1? Bài giảng nói k nhỏ nhạy nhiễu?**
k không đặt trước mà chọn bằng CV trong lưới ({{code:src/params.py#KNN_K}}). P1: quy tắc k = số lớp + 1 = 5 kém k chọn bằng CV; k = 1 tốt nhất ở cả ba đặc trưng, ví dụ HOG {{v:P1/table.md#Đặc trưng=HOG 64×128 (3780 chiều)#k = số lớp + 1 = 5}} so với {{v:P1/table.md#Đặc trưng=HOG 64×128 (3780 chiều)#k=1}} ({{PL:P1-P3}}). So từng cặp cấu hình chỉ khác k: k = 3 kém k = 1 ở {{v:L1/table_factors.md#Yếu tố=Số láng giềng k=3 so với k=1#B tốt hơn}} số cặp, k = 9 ở {{v:L1/table_factors.md#Yếu tố=Số láng giềng k=9 so với k=1#B tốt hơn}} ({{PL:L1-factors}}). Điều kiện: mỗi quả chụp nhiều mặt, nên láng giềng gần nhất thường là ảnh khác của chính quả đó; với quả chưa từng thấy, k tốt nhất có thể khác. `trad_edge` dùng Roberts + KNN k=1, Manhattan, ưu tiên điểm gần.

**T9. Vì sao Manhattan? Hellinger là gì (ngoài bài giảng)? KNN có cần chuẩn hóa không?**
Có, vì các chiều khác thang. Lưới thử 4 cách chuẩn hóa và độ đo ({{code:src/params.py#KNN_SCALINGS}}). Manhattan hơn Euclidean (cùng z-score) ở {{v:L1/table_factors.md#Yếu tố=Độ đo KNN (z-score)#A tốt hơn}} số cặp; với vector cạnh Roberts, z-score + Euclidean {{v:L1/table_knn_scale.md#Đặc trưng=Cạnh Roberts#z-score, Euclidean}} lên {{v:L1/table_knn_scale.md#Đặc trưng=Cạnh Roberts#z-score, Manhattan}} khi dùng Manhattan. Hellinger: căn bậc hai của histogram đã chia tổng rồi tính Euclidean ({{code:src/models/traditional.py#def _sqrt_l1}}), chỉ cho đặc trưng histogram vì cần giá trị không âm. Hellinger là phần nhóm thêm ngoài bài giảng, dùng để so sánh. Euclidean và cosine: trên vector đơn vị cho cùng láng giềng ({{PL:P2}}).

**T10. KNN có "huấn luyện" không? K-D Tree hay Ball Tree có cho kết quả khác không? (ngoài bài giảng)**
Không học tham số: chỉ lưu đặc trưng ảnh train, tính khoảng cách lúc dự đoán. Nhóm tìm láng giềng trực tiếp ({{code:src/params.py#KNN_DEFAULT}}). Dòng này là mặc định của `make_clf`, nên ghi `n_neighbors=5`; k thật được chọn trong lưới. P4: K-D Tree và Ball Tree cho kết quả trùng Brute Force, chỉ đổi tốc độ. Với HOG 3780 chiều, K-D Tree dự đoán 420 ảnh mất {{v:P4/table.md#Đặc trưng=HOG 64×128 (3780 chiều)#kd_tree: dự đoán 420 ảnh (ms)}} ms so với {{v:P4/table.md#Đặc trưng=HOG 64×128 (3780 chiều)#brute: dự đoán 420 ảnh (ms)}} ms của Brute Force ({{PL:P4-P6}}; code {{code:src/experiments/thaiduy/knn.py#KNeighborsClassifier(5, algorithm=alg, n_jobs=1).fit(X[tr], y[tr])}}).

**T11. Otsu chọn ngưỡng thế nào? Vì sao không dùng ngưỡng cố định 127? Đánh giá mask bằng gì?**
Otsu (bài giảng) chọn ngưỡng làm cực đại phương sai giữa hai lớp điểm ảnh. Nhóm áp Otsu lên khoảng cách màu Lab tới màu nền, lấy từ viền {{p:SEGMENT#border_ring}} px ({{code:src/core/segmentation.py#def otsu_color_distance}}). Ngưỡng cố định {{code:src/params.py#SEGMENT}} dựa trên ảnh xám, mà vỏ vàng sáng gần bằng nền nên bị cắt nhầm. S1 (chưa có mask thật nên không tính IoU với nhãn): số mảnh rời trung bình, ngưỡng toàn cục {{v:S1/table.md#Phương pháp=Ngưỡng toàn cục (T=127)#Số mảnh rời (trung bình)}}, Otsu xám {{v:S1/table.md#Phương pháp=Otsu (ảnh xám)#Số mảnh rời (trung bình)}}, Otsu khoảng cách màu {{v:S1/table.md#Phương pháp=Otsu trên khoảng cách màu tới nền#Số mảnh rời (trung bình)}}, thêm hậu xử lý {{v:S1/table.md#Phương pháp=Otsu khoảng cách màu + hậu xử lý (dùng cho S2)#Số mảnh rời (trung bình)}} ({{PL:S1}}). Ngưỡng thích nghi và k-means: {{code:src/core/segmentation.py#def adaptive}}, {{code:src/core/segmentation.py#def kmeans_color}}.

**T12. Hậu xử lý mask là gì? Mask có sai không?**
Hậu xử lý do nhóm thêm sau Otsu (ngoài bài giảng): đóng rồi mở hình thái, giữ thành phần liên thông lớn nhất, lấp lỗ ({{code:src/core/segmentation.py#def clean}}). Lý do: mask thô còn vài mảnh và lỗ. Mask vẫn có thể sai ở bóng đổ hoặc viền quả; nhóm không có mask thật để đo. Mask theo mô hình nền bậc hai ({{code:src/core/segmentation.py#def banana_mask_v2}}) chỉ để tạo ảnh "nền hoán đổi" cho bộ kiểm tra khó và demo. Nó không phải mô hình nhận dạng.

**T13. Tách nền rồi kết quả tăng hay giảm? Ảnh "chỉ vùng nền" tạo thế nào?**
S2 trên 5-fold. Hist HSV + LogReg: toàn ảnh {{v:S2/metrics.json#Hist HSV (8,8,8) + LogReg C=0.1 [màu]|Toàn ảnh#macro_f1}}, chỉ vùng chuối {{v:S2/metrics.json#Hist HSV (8,8,8) + LogReg C=0.1 [màu]|Chỉ vùng chuối#macro_f1}}, chỉ vùng nền {{v:S2/metrics.json#Hist HSV (8,8,8) + LogReg C=0.1 [màu]|Chỉ vùng nền#macro_f1}}. HOG + LogReg: chỉ vùng chuối {{v:S2/metrics.json#HOG 64×128 + LogReg C=0.1|Chỉ vùng chuối#macro_f1}}, chỉ vùng nền {{v:S2/metrics.json#HOG 64×128 + LogReg C=0.1|Chỉ vùng nền#macro_f1}}. Vùng nền cho điểm cao: dữ liệu thiên lệch nền ({{PL:S2}}). Ảnh chỉ nền: nới mask rồi xóa quả bằng inpainting Telea [11] (ngoài bài giảng; {{code:src/experiments/thaiduy/segment.py#return cv2.inpaint(im, m, 7, cv2.INPAINT_TELEA)}}). Kiểm vết còn lại và phép thử không cần mask (ghép 4 góc ảnh 64 × 64, chỉ {{v:S2/metrics.json#_corner_foreground_fraction|%.1f}}% điểm ảnh thuộc quả): HOG vẫn đạt {{v:S2/metrics.json#HOG của 4 góc ảnh (128×128) + LogReg C=0.1#macro_f1}} ({{PL:S2}}).

**T14. L5 làm gì? Đưa nền phẳng hay cắt quả vào có giúp không?**
L5 đổi vùng ảnh đưa vào rút đặc trưng: nền phẳng, cắt theo khung bao lấy từ mask (lề {{code:src/params.py#L5_CROP_MARGIN}}), hoặc cả hai ({{code:src/params.py#L5_LEVELS}}). Không mức nào hơn cấu hình đã chốt quá một độ lệch chuẩn. Ví dụ cấu hình tốt nhất mới {{v:L5/table_rule.md#Mô hình=trad_fusion#Cấu hình mới tốt nhất}} đạt {{v:L5/table_rule.md#Mô hình=trad_fusion#CV mới}}, so với {{v:L5/table_rule.md#Mô hình=trad_fusion#CV đã chốt}} ({{PL:L5}}). Nhóm không có phát biểu nào về định vị quả: mask chỉ cho khung bao thô.

### 5.3 Hoàng Quốc Duy

**Q1. HOG: vì sao 64 × 128, cell 8, 9 bin? 3780 tính thế nào?**
Tham số của bài giảng và bài báo gốc ({{code:src/params.py#HOG}}). 64 × 128 với cell 8 cho 8 × 16 cell; block 2 × 2 trượt 1 cell cho 7 × 15 block; mỗi block 4 cell × 9 bin = 36 số; 7 × 15 × 36 = 3780 ({{code:src/features/hog.py#def hog_dim}}). C3 (bộ phân lớp cố định): số bin gần như không tạo khác biệt với LogReg ({{PL:C3-C5}}). Lưới tham số HOG × bộ phân lớp là L4c ({{code:src/params.py#HOG_GRID}}): tốt nhất {{v:L4c/table_rule.md#Mô hình=trad_hog#Cấu hình mới tốt nhất}}, CV {{v:L4c/table_rule.md#Mô hình=trad_hog#CV mới}} so với {{v:L4c/table_rule.md#Mô hình=trad_hog#CV đã chốt}}; chênh chưa quá một độ lệch chuẩn nên giữ ({{PL:L4c}}).

**Q2. Hướng gradient có dấu hay không dấu? "Chia phiếu cho hai bin" là gì? HOG tự cài có khớp thư viện không?**
Không dấu, 0-180° ({{code:src/features/hog.py#% 180.0}}). Mỗi điểm ảnh góp độ lớn gradient cho hai bin gần nhất, tỉ lệ theo khoảng cách tới tâm bin, như bài giảng ({{code:src/features/hog.py#if soft:}}). Tự cài khớp thư viện: chạy `python -m src.features.hog` thì so với `skimage.feature.hog` trên 20 ảnh, lệch cỡ 10⁻⁷ ({{code:src/features/hog.py#from skimage.feature import hog as sk_hog}}). Khi đối chiếu, bản tự cài tắt chia phiếu.

**Q3. Chuẩn hóa block của HOG để làm gì?**
Chuẩn hóa L2 theo block ({{code:src/features/hog.py#v = v / np.sqrt((v ** 2).sum(-1, keepdims=True) + eps ** 2)}}) khử thay đổi độ sáng dạng nhân. C2: nhân V với 0.6, HOG có chuẩn hóa sụt {{v:C2/table.md#Đặc trưng=HOG, chuẩn hóa block L2#Bộ phân lớp=LogReg#Sụt (V×0.6)}} (LogReg), không chuẩn hóa sụt {{v:C2/table.md#Đặc trưng=HOG, không chuẩn hóa block#Bộ phân lớp=LogReg#Sụt (V×0.6)}} ({{PL:C2}}). Với V × 1.4 thì không còn là phép nhân thuần túy vì ảnh bão hòa ở 255; đừng kết luận gì ở chiều đó.

**Q4. C trong Logistic Regression là gì? Vì sao HOG dùng C = 0.1 còn cấu hình ghép dùng C = 100?**
C là nghịch đảo độ mạnh điều chuẩn L2: C lớn thì điều chuẩn yếu. Lưới C: {{p:LOGREG_C}} ({{code:src/params.py#LOGREG_C}}); mỗi bộ đặc trưng chọn C riêng bằng CV. Cấu hình ghép cần C lớn vì chuẩn hóa từng phần chia mỗi phần cho √d, tương đương làm nhỏ C đi d lần ({{PL:L1-fusion-by-c}}): ở C = 0.01 chuẩn hóa từng phần chỉ đạt {{v:L1/table_fusion_by_c.md#Bộ phân lớp=LogReg#C=0.01#Chuẩn hóa từng phần}} (trung bình 30 cặp), ở C = 100 đạt {{v:L1/table_fusion_by_c.md#Bộ phân lớp=LogReg#C=100#Chuẩn hóa từng phần}}. Code: {{code:src/models/traditional.py#def make_clf}}.

**Q5. C = 100 là mức lớn nhất của lưới, sao biết không có C tốt hơn?**
Nhóm đã thử: L4a mở rộng C ({{p:LOGREG_C_EXT}}, {{code:src/params.py#LOGREG_C_EXT}}). Với cấu hình đã chốt, C = 100 đạt {{v:L4a/table_selected.md#C=100#Macro-F1 (5-fold CV)}}, C = 1000 đạt {{v:L4a/table_selected.md#C=1000#Macro-F1 (5-fold CV)}}, C = 10000 đạt {{v:L4a/table_selected.md#C=10000#Macro-F1 (5-fold CV)}}. C lớn hơn không hơn nên giữ C = 100 ({{PL:L4a}}).

**Q6. "Chuẩn hóa từng phần" là công thức gì? Vì sao chia cho căn số chiều?**
z-score từng chiều, rồi nhân mỗi phần với 1/√d, d là số chiều của phần đó ({{code:src/models/traditional.py#np.full(d, 1.0 / np.sqrt(d))}}, lớp {{code:src/models/traditional.py#class BlockScaler}}). Sau z-score mỗi chiều có phương sai 1, nên một phần d chiều góp khoảng d vào bình phương khoảng cách. Chia √d thì mỗi phần góp khoảng 1: HOG {{v:L1/table_single.md#Đặc trưng=HOG#Số chiều}} chiều không còn lấn át Hist H-S {{v:L1/table_single.md#Đặc trưng=Hist H-S#Số chiều}} chiều. So với z-score chung khi mỗi cách dùng C hoặc k tốt nhất: LogReg: chuẩn hóa từng phần {{v:L1/table_fusion_best.md#Bộ phân lớp=LogReg#Chuẩn hóa từng phần}} so với z-score chung {{v:L1/table_fusion_best.md#Bộ phân lớp=LogReg#z-score chung}} ({{PL:L1-fusion-best}}). Phải so ở C tốt nhất của từng cách, không so ở cùng C.

**Q7. Vì sao ghép màu với HOG mà không ghép với vector cạnh? Ghép cả ba thì sao?**
Ghép với HOG tăng điểm ở mọi đặc trưng màu: ví dụ Hist H-S LogReg riêng {{v:L1/table_fusion_hog.md#Đặc trưng màu=Hist H-S#LogReg: màu riêng}}, ghép từng phần {{v:L1/table_fusion_hog.md#Đặc trưng màu=Hist H-S#LogReg: ghép, chuẩn hóa từng phần}} ({{PL:L1-fusion-hog}}). Ghép cả ba là L4b: tốt nhất {{v:L4b/table_rule.md#Mô hình=trad_fusion#Cấu hình mới tốt nhất}} đạt {{v:L4b/table_rule.md#Mô hình=trad_fusion#CV mới}} so với {{v:L4b/table_rule.md#Mô hình=trad_fusion#CV đã chốt}}, nên không thêm cạnh ({{PL:L4b}}).

**Q8. Vì sao cấu hình ghép là Hist H-S + HOG, không phải Hist HSV hay CCV + HOG?**
Chọn theo CV trên lưới ghép ({{PL:L1-fusion-best}}). L10 thử thay Hist H-S bằng CCV: {{v:L10/table_rule.md#Mô hình=trad_fusion#CV mới}} so với {{v:L10/table_rule.md#Mô hình=trad_fusion#CV đã chốt}}, quyết định "{{v:L10/table_rule.md#Mô hình=trad_fusion#Quyết định}}". Đồng thời Hist H-S bỏ kênh V nên không phụ thuộc độ sáng (M2). Lựa chọn cuối do hàm chọn cấu hình ({{code:src/experiments/quocduy/select.py#def main}}), đọc từ `results/select_traditional/selected.json`.

**Q9. Vì sao đo accuracy lại chưa đủ? I1 cho thấy gì?**
Dữ liệu mất cân bằng. Bộ phân lớp luôn đoán lớp đông nhất có accuracy {{v:I1/metrics.json#Luôn đoán lớp đông nhất (Champa Kola)#accuracy}} nhưng macro-F1 {{v:I1/metrics.json#Luôn đoán lớp đông nhất (Champa Kola)#macro_f1}}. HOG + KNN k=31 có accuracy {{v:I1/table.md#Mô hình=HOG 64×128 + KNN k=31#Accuracy}} mà recall thấp nhất chỉ {{v:I1/table.md#Mô hình=HOG 64×128 + KNN k=31#Recall thấp nhất}} ({{PL:I1}}; code {{code:src/experiments/quocduy/imbalance.py#@experiment("I1", "Accuracy và macro-F1")}}). Dòng `a_lenet_frac25` của I1 dùng run cơ sở (`a_lenet` 64×64 Adam), không phải biến thể chốt. Với 6 mô hình cuối, macro-F1 và accuracy chênh rất ít, nên chênh đáng kể chỉ xảy ra ở bộ phân lớp yếu.

**Q10. Chọn cấu hình theo CV, sao không lấy cấu hình có điểm test cao nhất? (L3)**
Chọn theo test cho con số lạc quan. L3 chấm {{v:L3/metrics.json#n_configs}} cấu hình: chọn theo test cao hơn chọn theo CV {{v:L3/metrics.json#rows#0#Mức lạc quan (test chọn theo test - test chọn theo CV)}} (màu), {{v:L3/metrics.json#rows#1#Mức lạc quan (test chọn theo test - test chọn theo CV)}} (cạnh), {{v:L3/metrics.json#rows#2#Mức lạc quan (test chọn theo test - test chọn theo CV)}} (HOG) ({{PL:L3}}). Tương quan hạng giữa CV và test dùng hệ số Spearman [40] (ngoài bài giảng): nó đo hai thứ tự có cùng chiều không, từ 0 đến 1 là cùng chiều. L3 chỉ để báo cáo, không dùng chọn mô hình ({{code:src/experiments/quocduy/grid.py#def l3}}).

**Q11. Quy tắc "hơn quá 1 độ lệch chuẩn" ghi lúc nào? Có đổi sau khi thấy số không?**
Quy tắc truyền thống ghi trước khi chạy L4-L10 (`docs/ke-hoach-thuc-nghiem.md` mục 14): chỉ thay cấu hình đã chốt khi cấu hình mới hơn nó quá một ĐLC CV của cấu hình đã chốt ({{code:src/experiments/chung/grid.py#def keep_or_replace}}). Dung sai số thực: đúng bằng một ĐLC là giữ. Riêng quy tắc chọn CNN đặt sau khi đã xem kết quả lưới (câu K8), của phần Khoa.

**Q12. `trad_fusion` đúng hết test, KTC [1; 1]: nói gì? Slide lỗi dùng ảnh nào?**
Không có ảnh test sai nên mọi mẫu bootstrap đều ra 1.0000: khoảng suy biến, không có nghĩa chắc chắn. Dùng quy tắc 3/n để nói cận trên của tỉ lệ lỗi. Slide lỗi của `trad_fusion` vì thế dùng ảnh sai out-of-fold 5-fold (`errors_trad_fusion.png`), tạo bởi {{code:src/experiments/chung/error_figs.py#def fusion_oof}}, không phải ảnh test. Nhóm ghi rõ điều này trên slide ({{trang:qd-fusion-errors}}). Điểm yếu thật của nó lộ ở nhánh G: nền hoán đổi còn {{v:G/trad_fusion/metrics.json#stress#swapbg#macro_f1}}, nhiễu σ=10 còn {{v:G/trad_fusion/metrics.json#stress#noise10#macro_f1}}.

**Q13. Khi nào LogReg thua KNN? Có luôn hơn không?**
Khi đặc trưng ít chiều. P6: moment màu 9 chiều, LogReg kém KNN {{v:P6/table.md#Đặc trưng=Moment màu (9 chiều)#LogReg − KNN}}; với HOG 3780 chiều LogReg hơn {{v:P6/table.md#Đặc trưng=HOG 64×128 (3780 chiều)#LogReg − KNN}} (k = 5; {{PL:P6}}). Khi KNN dùng cấu hình tốt nhất của nó (k = 1, Manhattan), LogReg chỉ hơn ít: HOG {{v:L1/table_single.md#Đặc trưng=HOG#LogReg}} so với {{v:L1/table_single.md#Đặc trưng=HOG#KNN}}, chênh nhỏ hơn độ lệch chuẩn. Vector cạnh 512 chiều thì hợp KNN hơn LogReg.

### 5.4 Nguyễn Anh Khoa

**K1. LeNet của bài giảng nhận ảnh xám 32 × 32, sao nhóm dùng ảnh màu? Vì sao ảnh 128?**
Màu là đặc trưng mạnh của bài toán. LeNet của nhóm nhận ảnh màu, lớp ra 4 lớp ({{code:src/models/cnn/models.py#def a_lenet}}). Kích thước ảnh dò ở L11 trong 32, 64, 128 ({{code:src/params.py#CNN_INPUT_SIZE}}). Biến thể chốt `a_lenet_s128_sgd1e-3_b16` có ảnh 128, chọn qua L11 và L13 ({{code:src/params.py#CNN_FINAL}}). Nói thật: chưa có thực nghiệm huấn luyện trên ảnh xám.

**K2. Lớp tích chập thứ hai có bao nhiêu tham số? (N1)**
Công thức (F × F × C + 1) × K: {{v:N1/table.md#Công thức=(5×5×6+1)×16#Công thức}} = {{v:N1/table.md#Công thức=(5×5×6+1)×16#Tính tay}}, khớp `model.summary()` ({{PL:N1-N2}}). Lớp ở {{code:src/models/cnn/models.py#layers.Conv2D(16, 5, activation="relu", name="conv2")}}. Số này không đổi theo cỡ ảnh. Tổng ở ảnh vào 128: `a_lenet` {{v:N1/table_totals.md#Mô hình=a_lenet#Tổng số tham số}} tham số.

**K3. Learning rate, lô và bộ tối ưu chọn thế nào? Có bao nhiêu seed?**
Lưới L11 (lr, cỡ ảnh) và L13 (bộ tối ưu, lô) cho `a_lenet`; L12 và L14 cho `a_vgg16` ({{code:src/params.py#OPT_GRID}}, {{code:src/params.py#BATCH_GRID}}, {{code:src/params.py#SCRATCH_LRS}}). Mỗi ô chạy 3 seed ({{p:CNN_SEEDS}}), chọn ô có trung bình macro-F1 val cao nhất ({{code:src/experiments/chung/grid.py#def pick_cell}}). Code lưới: {{code:src/experiments/khoa/grid_cnn.py#def l13}}. Bộ tối ưu: Adam và SGD, lô 16, 32, 64.

**K4. Momentum 0.9 của SGD là gì? Có dò không? (ngoài bài giảng)**
Momentum là phép cộng dồn gradient của các bước trước để vượt các bước nhiễu; nguồn Polyak (1964). 0.9 là giá trị mặc định phổ biến, nhóm đặt cố định cho SGD, không dò ({{code:src/models/cnn/train.py#return keras.optimizers.SGD(lr, momentum=0.9)}}). Adam thuộc bài giảng. SGD được dò ba mức lr ở L13 ({{PL:L13}}), như Adam đã dò lr ở L11.

**K5. Vì sao lưới SGD không có lr 1e-1?**
Lưới bộ tối ưu L13, L14 đặt sau khi xem thử nghiệm sơ bộ. SGD lr 1e-1 không đưa vào lưới vì ở thử nghiệm sơ bộ (LeNet) đa số run đoán một lớp. Số này nằm ngoài `results/`, nên nhóm chỉ nói định tính và không dẫn số. Loss không thành NaN; mô hình chỉ không học được. Lưới dò SGD ba mức lr như Adam ({{code:src/params.py#OPT_GRID}} nhân lr của ô chốt với 10, 1, 0.1).

**K6. L13 chọn SGD lô 16 theo val, nhưng test thấp hơn Adam lô 32. Vậy chọn có đúng không?**
Theo quy tắc thì đúng; theo test thì không "cải thiện". Ô chọn `a_lenet_s128_sgd1e-3_b16`: val {{v:L13/table_a_lenet.md#Run=a_lenet_s128_sgd1e-3_b16#Macro-F1 val TB ± ĐLC (3 seed)}}, test 3 seed {{v:L13/table_a_lenet.md#Run=a_lenet_s128_sgd1e-3_b16#Macro-F1 test TB ± ĐLC (3 seed, chỉ báo cáo)}}. Ô Adam lô 32 (`a_lenet_s128`, L11): val {{v:L11/table_a_lenet.md#Run=a_lenet_s128#Macro-F1 val TB ± ĐLC (3 seed)}}, test 3 seed {{v:L11/table_a_lenet.md#Run=a_lenet_s128#Macro-F1 test TB ± ĐLC (3 seed, chỉ báo cáo)}}. Val hơn một chút, test lại thấp hơn. Đây là ví dụ thật của "chọn theo val không bảo đảm test": val chỉ 371 ảnh, chênh nằm trong cỡ độ lệch chuẩn. Nhóm giữ ô chọn theo quy tắc trung bình 3 seed trên val, vì test không dùng để chọn, và nói thẳng điều này ({{PL:L13}}, {{PL:L11}}).

**K7. SGD lr 1e-2 trên VGG16 thì sao? Ô chọn ở L14 có hơn ô gốc không?**
SGD lr 1e-2 ở L14 không học được: val trung bình {{v:L14/table_a_vgg16.md#Run=a_vgg16_lr1e-3_sgd1e-2_b16#Macro-F1 val TB ± ĐLC (3 seed)}} (lô 16), {{v:L14/table_a_vgg16.md#Run=a_vgg16_lr1e-3_sgd1e-2_b32#Macro-F1 val TB ± ĐLC (3 seed)}} (lô 32), gần đoán một lớp. Loss NaN chỉ xuất hiện ở lô 16. "Đặc trưng VGG chưa chuẩn hóa nên bước lớn" chỉ là giả thuyết, chưa thí nghiệm. Ô chọn `a_vgg16_lr1e-3_adam1e-3_b16` có val {{v:L14/table_a_vgg16.md#Run=a_vgg16_lr1e-3_adam1e-3_b16#Macro-F1 val TB ± ĐLC (3 seed)}} so với ô gốc `a_vgg16_lr1e-3` {{v:L14/table_a_vgg16.md#Run=a_vgg16_lr1e-3#Macro-F1 val TB ± ĐLC (3 seed)}}: hơn nhỏ hơn độ lệch chuẩn, coi như ngang ({{PL:L14}}).

**K8. Quy tắc chọn CNN có ghi trước khi chạy không?**
Không. Quy tắc chọn CNN (trung bình macro-F1 val 3 seed cao nhất, {{code:src/experiments/chung/grid.py#def pick_cell}}) được đặt sau khi đã xem kết quả lưới, nên lựa chọn CNN có thể lạc quan hơn một quy tắc ghi trước; đây là hạn chế, báo cáo ghi rõ. Lưới bộ tối ưu L13 và L14 đặt sau khi xem thử nghiệm sơ bộ. Quy tắc này đơn giản nhưng không bảo đảm test tốt hơn (câu K6). Test không dùng để chọn.

**K9. VGG16 cần ảnh ở thang nào? Đóng băng nghĩa là gì trong code? Đầu phân lớp gồm gì?**
Ảnh 0-255, trừ trung bình ImageNet từng kênh ({{code:src/params.py#IMAGENET_MEAN_RGB}}), không chia 255. Trọng số gốc học trên ảnh BGR nên nhóm đảo trục kênh của kernel đầu ({{code:src/models/cnn/models.py#w[0] = w[0][:, :, ::-1, :]}}) để đưa thẳng ảnh RGB vào. Đóng băng là `trainable = False`: trọng số thân không cập nhật ({{code:src/models/cnn/models.py#m.trainable = False}}). Đầu phân lớp: Flatten → Dense(1024) → Dense(256) → Softmax(4) ({{code:src/models/cnn/models.py#def a_vgg16_head}}): {{v:N1/table_totals.md#Mô hình=a_vgg16#Tham số được huấn luyện}} tham số được học trên tổng {{v:N1/table_totals.md#Mô hình=a_vgg16#Tổng số tham số}} ({{PL:N1-N2}}).

**K10. `a_vgg16` 0.9933 trên test có lạc quan không?**
Có hơi. Bảng final dùng seed 42, là seed cao nhất. Qua 3 seed, test của `a_vgg16` là {{v:L14/table_a_vgg16.md#Run=a_vgg16_lr1e-3_adam1e-3_b16#Macro-F1 test TB ± ĐLC (3 seed, chỉ báo cáo)}}; seed 42 cho {{v:L14/table_a_vgg16.md#Run=a_vgg16_lr1e-3_adam1e-3_b16#Macro-F1 test (seed 42)}}. Báo cáo nên nói cả hai. Cột "lúc chọn" trong bảng final lấy trung bình 3 seed của val ({{PL:L14}}). Code chọn run: {{code:src/models/cnn/runs.py#def final_run}}.

**K11. Hai CNN dựa vào quả chuối hay nền? (S2CNN)**
Chấm trên tập val 371 ảnh (không phải test); mô hình học trên ảnh đầy đủ, đoán trên ảnh chỉ còn vùng chuối hoặc chỉ còn vùng nền. `a_vgg16` chỉ nhìn nền vẫn đạt {{v:S2/cnn_metrics.json#a_vgg16_lr1e-3_adam1e-3_b16|Chỉ vùng nền#macro_f1}} (chỉ vùng chuối {{v:S2/cnn_metrics.json#a_vgg16_lr1e-3_adam1e-3_b16|Chỉ vùng chuối#macro_f1}}): dựa nhiều vào nền. `a_lenet` chỉ nền chỉ đạt {{v:S2/cnn_metrics.json#a_lenet_s128_sgd1e-3_b16|Chỉ vùng nền#macro_f1}}. Ảnh chỉ nền xóa quả bằng inpainting Telea [11] ({{code:src/experiments/khoa/segment_cnn.py#bg.append(cv2.inpaint(im, md, 7, cv2.INPAINT_TELEA))}}), nên điểm thấp của `a_lenet` có thể do ảnh lệch phân bố. Giả thuyết đó chưa kiểm; nhóm chưa giải thích được (trang {{trang:k-gradcam-bg}}). Đừng so điểm val với điểm test như cùng một tập.

**K12. Grad-CAM tính thế nào? Grad-CAM của `a_lenet` sáng ở nền, vậy mạng nhìn vào nền à? (ngoài bài giảng)**
Grad-CAM (Selvaraju et al., 2017): lấy bản đồ đặc trưng A của lớp tích chập cuối, gradient của điểm lớp (trước softmax) theo A, trung bình gradient theo không gian làm trọng số mỗi kênh, cộng có trọng số rồi lấy phần dương ({{code:app/core.py#gradcam}}, trọng số ở {{code:app/core.py#w = tf.reduce_mean(g, axis=(1, 2))}}). Nó cho biết vùng ảnh ảnh hưởng lớn tới điểm của lớp dự đoán. Nó không nói "mạng nhìn vào đâu để quyết định". Với `a_lenet`, ở 3 trong 4 ảnh ví dụ của demo (Bangla, Sabri, Sagor) vùng sáng nằm chủ yếu ở nền, quả gần như không sáng; ảnh Champa thì sáng ở quả. Điều này mâu thuẫn bề ngoài với S2CNN; nhóm chưa giải thích được. Grad-CAM dùng ở demo và 1 slide.

**K13. Embedding của CNN có tốt hơn đặc trưng thủ công không? (N7, L9)**
Không hơn rõ. Embedding chưa học trên chuối kém đặc trưng thủ công; sau khi học trên chuối thì ngang đặc trưng ghép tốt nhất với KNN, vẫn kém với LogReg. N7 (chấm val, Hist HSV chứ không phải CCV): embedding `a_vgg16` lớp Dense(256) + KNN {{v:N7/table.md#Đặc trưng=a_vgg16, lớp Dense(256) áp chót#KNN (k=5)}}; embedding VGG16 ImageNet chưa học trên chuối + KNN {{v:N7/table.md#Đặc trưng=VGG16 ImageNet, trung bình 7×7 (chưa học trên chuối)#KNN (k=5)}}, kém Hist HSV {{v:N7/table.md#Đặc trưng=Hist HSV (8,8,8)#KNN (k=5)}} ({{PL:N7-N8}}). L9 ({{code:src/params.py#EMBEDDINGS}}): embedding VGG16 + LogReg C=1 đạt CV {{v:L9/table_rule.md#Mô hình=trad_fusion#CV mới}}, thấp hơn `trad_fusion` {{v:L9/table_rule.md#Mô hình=trad_fusion#CV đã chốt}}, nên giữ ({{PL:L9}}).

**K14. CNN có bền hơn đặc trưng thủ công không? (N8)**
Chỉ một phần (N8, chấm val). Nhiễu σ=10: `a_lenet` {{v:N8/table.md#Mô hình=CNN: a_lenet_s128_sgd1e-3_b16#Nhiễu σ=10}}, `a_vgg16` {{v:N8/table.md#Mô hình=CNN: a_vgg16_lr1e-3_adam1e-3_b16#Nhiễu σ=10}}, HOG {{v:N8/table.md#Mô hình=Truyền thống: HOG 64×128#Nhiễu σ=10}}. Che 25%: `a_vgg16` {{v:N8/table.md#Mô hình=CNN: a_vgg16_lr1e-3_adam1e-3_b16#Che 25%}}, `a_lenet` {{v:N8/table.md#Mô hình=CNN: a_lenet_s128_sgd1e-3_b16#Che 25%}}. Xáo trộn 4×4: `a_vgg16` {{v:N8/table.md#Mô hình=CNN: a_vgg16_lr1e-3_adam1e-3_b16#Xáo trộn 4×4}}, vì lớp Flatten giữ vị trí ({{PL:N8}}). Trên bộ kiểm tra khó của nhánh G (chấm test): điểm bền `a_vgg16` {{v:G/a_vgg16/metrics.json#robust_score}}, `a_lenet` {{v:G/a_lenet/metrics.json#robust_score}}.

**K15. Dừng sớm làm thế nào? (ngoài bài giảng)**
Sau mỗi epoch tính macro-F1 trên val, lưu trọng số tốt nhất. Dừng khi macro-F1 không tăng sau `patience` epoch, rồi nạp lại trọng số tốt nhất ({{code:src/models/cnn/train.py#class F1Checkpoint}}; mặc định {{code:src/params.py#CNN_TRAIN}}). Cột "Epoch chọn / tổng" trong bảng L11-L14 cho thấy epoch được chọn. Vòng huấn luyện: {{code:src/models/cnn/train.py#def fit_loop}}.

**K16. Transfer learning giúp được bao nhiêu khi ít dữ liệu? (N2)**
Với 25% train: `a_vgg16` {{v:N2/table.md#Mô hình=a_vgg16 (VGG16 đóng băng)#25% train (432 ảnh)}}, `a_lenet` {{v:N2/table.md#Mô hình=a_lenet (LeNet, từ đầu)#25% train (432 ảnh)}}. Từ 25% lên 100%, `a_lenet` tăng {{v:N2/table.md#Mô hình=a_lenet (LeNet, từ đầu)#Tăng từ 25% lên 100%}}, `a_vgg16` tăng {{v:N2/table.md#Mô hình=a_vgg16 (VGG16 đóng băng)#Tăng từ 25% lên 100%}} ({{PL:N2}}). N2 dùng cấu hình cơ sở (`a_lenet` 64×64 Adam; `a_vgg16` lr 1e-4), không phải cấu hình chốt.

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

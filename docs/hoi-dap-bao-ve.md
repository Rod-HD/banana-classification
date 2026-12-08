# Hỏi đáp khi bảo vệ đồ án

Các câu hỏi có thể gặp khi trình bày, kèm câu trả lời ngắn và bảng hoặc hình làm bằng chứng. Mọi số liệu lấy từ `results/` (file nguồn ghi sau dấu →). Chỗ nào số nằm ngoài `results/` (thử nghiệm sơ bộ) thì nói rõ ngay trong câu.

Đồ án chỉ dùng phương pháp có trong bài giảng CS231 (T1–T13), cộng vài mục ngoài bài giảng đã giới thiệu kèm lý do: Grad-CAM, hậu xử lý mask, mask v2 (chỉ tạo ảnh kiểm thử), momentum 0.9 của SGD, dừng sớm, chuẩn hóa Hellinger, K-D Tree và Ball Tree, inpainting Telea, bootstrap KTC 95%, "điểm bền". Sáu mô hình cuối: `trad_color` (CCV + LogReg), `trad_edge` (Roberts + KNN), `trad_hog` (HOG + LogReg), `trad_fusion` (Hist H-S + HOG + LogReg), `a_lenet`, `a_vgg16`.

Phân người trả lời (theo phân công): Thái Duy (màu, toán tử cạnh, KNN, phân đoạn), Quốc Duy (HOG, LogReg, ghép, đánh giá và chọn mô hình: I1, L3, quy tắc 1 ĐLC), Khoa (CNN). Mục A và F là câu chung, ai nắm số thì trả lời.

## A. Dữ liệu và cách đánh giá (chung)

**1. Vì sao không dùng bản "Augmented" (7413 ảnh) có sẵn?**
Bản đó sinh ra từ cùng ảnh gốc; khi chia ngẫu nhiên, bản sao của ảnh test nằm trong train. D1 đo được mức thổi phồng +0.021 accuracy với Hist HSV + KNN k=1 và +0.009 với Hist HSV + LogReg (cách (a) so với cách (c)). → `results/D1/table.md`, `results/figures/D1_leakage.png`.

**2. Vì sao với HOG rò rỉ gần như không ảnh hưởng?**
HOG mã hóa hướng cạnh theo vị trí, nên bản lật hoặc xoay của một ảnh có vector khác hẳn ảnh gốc. Mức thổi phồng đo được +0.005 ± 0.004 (KNN) và +0.000 ± 0.004 (LogReg). Rò rỉ chỉ hại khi đặc trưng bất biến với phép tăng cường. → `results/D1/table.md`.

**3. Trong dữ liệu có ảnh trùng hoặc gần trùng không?**
Theo pHash 64 bit có 42 cặp gần như y hệt (Hamming ≤ 2), 7 ảnh test có bản gần trùng trong train. Chia lại sao cho ảnh gần trùng cùng một fold thì macro-F1 đổi không quá 0.007 (lệch lớn nhất, cạnh + KNN ở ngưỡng ≤ 4), nhỏ hơn hoặc ngang độ lệch chuẩn. Trên test, `trad_fusion` đúng 1.0000 cả ở nhóm có và không có ảnh gần trùng; `a_vgg16` đúng 0.8889 trên 9 ảnh có gần trùng (≤ 2) và 0.9972 trên 362 ảnh còn lại. → `results/data/near_duplicates.json`, `results/D1/table_near_duplicates.md`, `results/final/table_near_duplicates.md`.

**4. Kết quả 100% của `trad_fusion` trên test có đáng tin không? Vì sao KTC là [1.0000; 1.0000]?**
Không có ảnh test nào sai nên mọi mẫu bootstrap đều ra 1.0000: khoảng tin cậy suy biến, không có nghĩa là chắc chắn. Mỗi ảnh sai tương ứng 0.27% accuracy, nên 0 sai so với 1 sai (`trad_color`) chỉ là chênh 1 ảnh. Slide lỗi của `trad_fusion` vì thế dùng ảnh sai out-of-fold 5-fold, không phải ảnh test. Thêm nữa S2 cho thấy dữ liệu thiên lệch nền (câu 15), nên 100% chỉ đúng trên bộ dữ liệu này. → `results/final/table.md`, `results/figures/errors_trad_fusion.png`.

**5. Final của CNN và truyền thống có cùng điều kiện huấn luyện không?**
Không hoàn toàn, và slide ghi rõ: CNN học trên train (1729 ảnh) và dừng sớm theo val; bốn mô hình truyền thống học lại trên train+val (2100 ảnh) vì không cần val. CNN trong bảng final là seed 42. → `results/final/table.md`, `results/final/summary.json`.

## B. Phần 1: màu, toán tử cạnh, KNN, phân đoạn (Thái Duy)

**6. Giống chuối khác nhau ở màu hay hình dạng?**
Cả hai đều đủ: Hist HSV + LogReg 0.9913, HOG + LogReg 0.9861 (5-fold). Khi bỏ màu (học và chấm trên ảnh xám), đặc trưng màu sụt từ 0.038 đến 0.232, còn HOG và cạnh gần như không đổi. → `results/M6/table.md`. Lưu ý: một phần cả hai con số đến từ nền ảnh (câu 15).

**7. HSV có bền với độ sáng không?**
Chỉ khi bỏ kênh V. Nhân V với 0.6 thì Hist HSV đủ 3 kênh sụt 0.663 (KNN) và 0.673 (LogReg), Hist RGB sụt 0.764 đến 0.873; Hist H-S chỉ sụt 0.000 và 0.027. → `results/M2/table.md`.

**8. Nhiều bin hơn có tốt hơn không?**
Đến một mức. Hist HSV 4 bin mỗi kênh: 0.9628 (KNN), 0.9655 (LogReg); 8 bin: 0.9645 và 0.9913; 16 bin (4096 chiều, 87% phần tử bằng 0): KNN giảm còn 0.9166, LogReg vẫn 0.9916. Thêm L6 xét 16×16×16 so với 8×8×8 theo quy tắc ghi trước: +0.0013, nhỏ hơn ĐLC, nên giữ. → `results/M3/table.md`, `results/L6/table_rule.md`.

**9. CCV có tốt hơn histogram không? Vì sao `trad_color` đổi từ Hist HSV sang CCV?**
Ở M5, CCV 64 màu + LogReg 0.9752 so với Hist 64 màu 0.9683 (chênh nhỏ hơn ĐLC); CCV nhạy hơn với bố cục: xáo trộn 4×4 làm CCV sụt 0.052 đến 0.082, histogram sụt 0.002 đến 0.003. Việc đổi `trad_color` đến từ L10 (mở rộng tham số CCV), xem câu 36. → `results/M5/table.md`, `results/L10/table_rule.md`.

**10. Toán tử cạnh nào bền với nhiễu nhất? Vì sao?**
Prewitt và Sobel, vì có làm trơn. Ở σ = 5, vector đặc trưng đổi 0.43 (Prewitt) và 0.46 (Sobel), so với 1.00 (Roberts, mặt nạ 2×2) và 2.16 (Laplacian, đạo hàm bậc hai). Nhưng cấu hình cạnh cuối là Roberts + KNN: trên dữ liệu sạch Roberts có CV cao nhất (0.9550 so với 0.9527, 0.9524, 0.9406), chênh với Prewitt và Sobel nhỏ hơn ĐLC. → `results/C1/table_feature_change.md`, `results/L1/table_single.md`.

**11. Với KNN, quy tắc k = số lớp + 1 có tốt không?**
Không bằng k chọn bằng CV: k = 1 tốt nhất với cả ba đặc trưng, hơn k = 5 từ 0.006 đến 0.020. → `results/P1/table.md`.

**12. Euclidean và cosine khác nhau thế nào?**
Trên vector đơn vị, ‖x − y‖² = 2 − 2·cos(x, y), nên hai độ đo cho cùng 10 láng giềng với 100% ảnh truy vấn (Hist HSV, HOG; moment màu 100% về tập, 99.3% kể cả thứ tự). Trước khi chuẩn hóa chỉ còn 11.2% (moment màu), 18.1% (Hist HSV), 99.3% (HOG). → `results/P2/table_rank_agreement.md`, `results/hand_calc/metrics.json`.

**13. K-D Tree có làm KNN chính xác hơn không?**
Không, kết quả luôn trùng Brute Force; cây chỉ đổi tốc độ. Với 3780 chiều, K-D Tree dự đoán 420 ảnh mất 2318.0 ms so với 76.2 ms của Brute Force (chậm khoảng 30 lần); với 9 chiều cây cũng chưa nhanh hơn (3.4 so với 2.3 ms). → `results/P4/table.md`. Chuẩn hóa Hellinger và K-D/Ball Tree nằm ngoài bài giảng; nhóm chỉ dùng để so sánh.

**14. Phân đoạn nào tốt nhất? Phần phân đoạn dùng vào đâu?**
Otsu (bài giảng) trên ảnh khoảng cách màu tới nền, cộng bước hậu xử lý do nhóm thêm (`src/core/segmentation.py`, hàm `clean`): 1.0 mảnh rời, tỉ lệ lỗ thủng 0.000; thuần Otsu khoảng cách màu 2.5 mảnh, 0.010; Otsu xám 2.9 mảnh, 0.052; ngưỡng toàn cục 11.6 mảnh; ngưỡng thích nghi 16.9 mảnh, lỗ thủng 0.282. Chưa có mask thật nên không tính IoU với nhãn, chỉ có chỉ số không cần nhãn và IoU với phương pháp được chọn. → `results/S1/table.md`. Hậu xử lý do nhóm thêm, ngoài bài giảng; lý do: mask thô còn vài mảnh và lỗ.

**15. Kết quả đáng tin không, dữ liệu có thiên lệch nền không (S2)?**
Có thiên lệch. Mask S2/L5 dùng Hist HSV (chưa phải CCV đã chốt). Chỉ dùng 4 góc ảnh 64×64 (2.5% điểm ảnh thuộc quả): HOG + LogReg 0.9679, Hist HSV 0.9395. Chỉ 3 số màu nền Lab + KNN 0.9375; chỉ tỉ lệ diện tích quả 0.6189. Trên 5-fold: Hist HSV + LogReg chỉ vùng chuối 0.9639, chỉ vùng nền 0.9335; HOG chỉ vùng chuối 0.8844, chỉ vùng nền 0.9797. Nền Sabri xanh hơn (kênh b của Lab 119.9 so với 123.6 đến 128.3), quả Sabri chiếm 0.054 diện tích so với 0.220 ở Sagor. → `results/S2/table_corners.md`, `table_extreme.md`, `table.md`, `table_background_stats.md`.

**16. Mô hình màu sai ở đâu?**
`trad_color` sai đúng 1 ảnh test (`Sagor_Kola_413.jpg`, đoán Bangla với xác suất 0.884). → `results/final/errors.csv`, `results/figures/errors_trad_color.png`.

**17. Mô hình cạnh sai ở đâu?**
Trên test `trad_edge` sai 12 ảnh, recall thấp nhất 0.8846 ở lớp Sagor; nó cùng `trad_hog` đoán sai `Sabri_Kola_5.jpg` thành Sagor. Vector cạnh chỉ giữ tổng cạnh theo hàng và cột, mất hướng và vị trí hai chiều, nên là cấu hình truyền thống yếu nhất cả trên CV lẫn test. Trên nhánh G, nhiễu σ = 10 làm nó còn 0.0850, khớp C1 (Roberts không làm trơn). → `results/final/table.md`, `results/final/table_hard_images.md`, `results/G/table.md`, `results/figures/errors_trad_edge.png`.

## C. Phần 2: HOG, LogReg, ghép, đánh giá và chọn mô hình (Quốc Duy)

**18. Chuẩn hóa block của HOG có tác dụng gì?**
Khử thay đổi độ sáng dạng nhân: nhân V với 0.6 thì bản có chuẩn hóa sụt 0.009 (KNN), 0.004 (LogReg); không chuẩn hóa sụt 0.394 và 0.079. Với V×1.4 thì ngược lại vì 68.7% điểm ảnh bão hòa ở 255, không còn là phép nhân tuyến tính. → `results/C2/table.md`, `results/C2/table_saturation.md`.

**19. Tính tay HOG ra 3780 chiều thế nào?**
Ảnh 64×128, cell 8×8 → lưới 8×16 cell; block 2×2 cell trượt 1 cell → 7×15 block; mỗi block 4 cell × 9 bin = 36 số; 7 × 15 × 36 = 3780. → `python -m src.features.hog`, `results/C3/table.md`.

**20. Vì sao histogram sụt mạnh khi che 25% còn HOG thì không?**
Phần lớn do z-score: ô đen dồn 25% khối lượng vào một bin gần như luôn bằng 0 ở ảnh huấn luyện, chia cho ĐLC rất nhỏ nên một chiều chi phối khoảng cách. Hist HSV + KNN z-score sụt 0.887; dùng Hellinger chỉ sụt 0.012, không chuẩn hóa 0.032. (Hist H-S lại không theo quy luật này: Hellinger sụt 0.374.) → `results/C4/table.md`, `results/C4/table_hist_scaling.md`. Thí nghiệm C4 thuộc Quốc Duy, nhưng câu hỏi về histogram thì Thái Duy trả lời.

**21. Khi nào LogReg thua KNN? Có luôn hơn không?**
Khi đặc trưng ít chiều: moment màu 9 chiều, LogReg kém KNN 0.064; với 512 và 3780 chiều, LogReg hơn 0.027 và 0.039 (KNN k = 5). Khi KNN dùng cấu hình tốt nhất của nó (k = 1, Manhattan, ưu tiên điểm gần), LogReg chỉ hơn 0.004 (Hist HSV) và 0.003 (HOG), nhỏ hơn ĐLC; vector cạnh 512 chiều thì hợp KNN hơn (hơn LogReg 0.024 đến 0.060). → `results/P6/table.md`, `results/L1/table_single.md`.

**22. Vì sao ghép Hist H-S + HOG mà không ghép với vector cạnh? Chuẩn hóa từng phần là gì?**
L4b thử 28 bộ ghép: không bộ nào hơn cấu hình đã chốt quá 1 ĐLC; bộ tốt nhất mới (Hist HSV + Laplacian + HOG) kém 0.0002. Mỗi phần được chuẩn hóa riêng rồi mới nối, nên cần C lớn hơn (C = 100); so hai cách ghép phải so ở C tốt nhất của từng cách. → `results/L4b/table_rule.md`, `results/L1/table_fusion_by_c.md`.

**23. Vì sao đo accuracy lại chưa đủ, I1 cho thấy gì?**
Dữ liệu mất cân bằng (Champa 994 ảnh, Bangla 444). Bộ phân lớp luôn đoán Champa có accuracy 0.402 nhưng macro-F1 0.143. HOG + KNN k=31 có accuracy 0.884 mà recall Sagor chỉ 0.552. Với 6 mô hình cuối, macro-F1 và accuracy chênh không quá 0.004 (CCV, HOG, ghép, edge) nên chênh đáng kể chỉ ở bộ phân lớp yếu. Dòng `a_lenet_frac25` của I1 dùng run cơ sở (`a_lenet` 64×64 Adam), không phải biến thể chốt. → `results/I1/table.md`, `results/figures/I1_accuracy_vs_macro_f1.png`.

**24. Tập test có bị dùng để chọn mô hình không?**
Không. Truyền thống chọn bằng 5-fold CV trên train+val; CNN chọn theo trung bình macro-F1 val của 3 seed. Test chỉ chấm để kiểm chứng (L3, cột test của L11–L14, bảng final). Các thí nghiệm biến đổi ảnh (M1, M2, C4, N8…) chấm trên fold giữ lại hoặc val. Điểm yếu cần nói thẳng: ở L13 ô chọn theo val lại kém ô Adam lô 32 của L11 trên test (câu 37), và quy tắc chọn CNN được đặt sau khi đã xem kết quả lưới (câu 35). → `src/experiments/chung/final_eval.py`, `docs/nhat-ky-thuc-nghiem.md`.

**25. Nếu chọn theo test thì sai lệch bao nhiêu?**
L3 đo trên 1925 cấu hình: chọn theo test lạc quan hơn chọn theo CV +0.0035 (màu), +0.0090 (cạnh), +0.0035 (HOG), +0.0000 (ghép); tương quan hạng CV và test (Spearman) 0.758 đến 0.951. Vì vậy nhóm không dùng test để chọn. → `results/L3/table_short.md`.

**26. "± 0.005" tính thế nào, khi nào nói A hơn B?**
Là độ lệch chuẩn (ĐLC) của macro-F1 qua 5 fold (truyền thống) hoặc 3 seed (CNN). Chênh nhỏ hơn ĐLC thì ghi "chưa đủ cơ sở phân biệt". Quy tắc truyền thống ghi trước khi chạy: chỉ thay cấu hình đã chốt khi hơn quá 1 ĐLC CV của cấu hình đã chốt. Trên test dùng khoảng tin cậy bootstrap 95% (`BOOTSTRAP_N = 2000`, lấy mẫu lại ảnh test; ngoài bài giảng, dùng để biết sai số của một tập test 371 ảnh). → `results/select_traditional/table.md`, `results/final/table.md`.

**27. Mô hình HOG và ghép sai ở đâu?**
Trên test: `trad_hog` sai 3 ảnh, `trad_fusion` sai 0 (`trad_edge` ở câu 17). Cộng 6 mô hình có 26 ảnh test bị sai ít nhất một lần; nhầm nhiều nhất Sagor → Bangla (10 lượt) và Sagor → Champa (8 lượt). Ảnh `Sabri_Kola_5.jpg` bị 4/6 mô hình đoán sai. `trad_fusion` không sai ảnh test nào nên slide lỗi dùng ảnh sai out-of-fold. → `results/final/table_error_pairs.md`, `table_hard_images.md`, `results/figures/errors_trad_edge.png`, `errors_trad_hog.png`, `errors_trad_fusion.png`.

## D. Phần 3: CNN (Khoa)

**28. Tính số tham số lớp tích chập thế nào?**
(F×F×C + 1) × K. Ví dụ `conv2` của `a_lenet` (ảnh 64×64): (5×5×6 + 1) × 16 = 2416; lớp đầy đủ (N_in + 1) × N_out. Tổng ở ảnh vào 128×128: `a_lenet` 1628216 tham số, `a_vgg16` 40669252 (huấn luyện được 25954564). → `results/N1/table.md`, `results/N1/table_totals.md`.

**29. Transfer learning giúp được bao nhiêu khi ít dữ liệu?**
Với 25% train (432 ảnh): `a_vgg16` 0.970, `a_lenet` 0.923; `a_lenet` dùng đủ 1729 ảnh đạt 0.968. Từ 25% lên 100%, `a_lenet` tăng 0.045, `a_vgg16` tăng 0.017. Lưu ý: N2 dùng run cơ sở (`a_lenet` 64×64 Adam; `a_vgg16` lr 1e-4), không phải biến thể chốt. → `results/N2/table.md`.

**30. Embedding của CNN có tốt hơn đặc trưng thủ công không?**
Chỉ sau khi được học trên dữ liệu chuối. N7 (chấm val, Hist HSV chứ không phải CCV): `a_vgg16` lớp Dense(256) + KNN 0.990; embedding VGG16 ImageNet chưa học trên chuối + KNN 0.932, kém Hist HSV (0.982). Với LogReg, Hist H-S + HOG 0.998 ngang hoặc hơn embedding. → `results/N7/table.md`, `results/L9/table_rule.md` (L9: embedding VGG16 + LogReg C=1 đạt CV 0.9928, thấp hơn `trad_fusion` 0.9964, giữ).

**31. CNN có bền hơn đặc trưng thủ công không?**
Chỉ một phần (N8, chấm val). Với nhiễu σ=10: `a_lenet` 0.967, `a_vgg16` 0.975, HOG 0.461. Với che 25%: `a_vgg16` 0.862, HOG 0.801, `a_lenet` 0.407, CCV 0.289. Với xáo trộn 4×4 cả hai CNN đều sập (`a_lenet` 0.257, `a_vgg16` 0.128) vì lớp Flatten giữ vị trí. → `results/N8/table.md`.

**32. Hai CNN dựa vào quả chuối hay nền? (S2CNN)**
Chấm trên tập val 371 ảnh (không phải test), mô hình học trên ảnh đầy đủ, đoán trên ảnh chỉ còn vùng chuối hoặc chỉ còn vùng nền. `a_vgg16` chỉ nhìn nền vẫn đạt 0.8681 (chỉ vùng chuối 0.9254, toàn ảnh 0.9933): dựa nhiều vào nền. `a_lenet` chỉ nền chỉ đạt 0.2043 (chỉ vùng chuối 0.9340, toàn ảnh 0.9695). Đừng so 0.9695 (val) với 0.9583 test của `a_lenet` như cùng một tập. → `results/S2/cnn_metrics.json`, `results/S2/table_cnn.md`.

**33. Grad-CAM của `a_lenet` sáng ở nền, vậy mạng nhìn vào nền à?**
Grad-CAM (Selvaraju et al., 2017) cho biết vùng ảnh ảnh hưởng lớn tới điểm của lớp dự đoán; nó không nói "mạng nhìn vào đâu để quyết định". Ở hai hình `gradcam_bangla.png` và `gradcam_sabri_xoa_qua.png` dựng bằng `a_lenet`, bản đồ nhiệt nằm chủ yếu ở nền, quả gần như không sáng. Điều này mâu thuẫn bề ngoài với S2CNN (a_lenet chỉ nền 0.2043, rất thấp): nhóm chưa giải thích được; có hai giả thuyết, chưa kiểm: (1) ảnh "chỉ nền" có quả bị xóa bằng inpainting Telea [11], để lại vết khác mọi ảnh huấn luyện, nên 0.2043 đo cả việc ảnh lệch phân bố; (2) Grad-CAM trên lớp tích chập cuối của mạng nhỏ có độ phân giải thấp, nên vùng sáng chưa chắc trùng vùng mô hình thật sự dùng. Grad-CAM chỉ có ở demo (`app/core.py`) và 1 slide. → `slides/figures/gradcam_bangla.png`, `results/S2/cnn_metrics.json`.

**34. Mô hình hay sai ở đâu?**
`a_lenet` sai 14 ảnh test (recall thấp nhất 0.9103, lớp Sagor), `a_vgg16` sai 2 (recall thấp nhất 0.9851, Bangla). `Sabri_Kola_5.jpg` (quả to, nền trắng) bị cả `a_lenet` và `a_vgg16` đoán Sagor. → `results/final/table.md`, `results/final/table_hard_images.md`, `results/figures/errors_a_lenet.png`, `errors_a_vgg16.png`.

## E. Các lựa chọn và điểm yếu (câu khó)

**35. Quy tắc chọn CNN và lưới bộ tối ưu được đặt khi nào?**
Quy tắc chọn CNN (trung bình 3 seed cao nhất trên val) được đặt sau khi đã xem kết quả lưới, nên lựa chọn CNN có thể lạc quan hơn một quy tắc ghi trước; đây là hạn chế, báo cáo ghi ở mục 6.3. Quy tắc này đơn giản và chỉ phụ thuộc thứ tự liệt kê ô khi hai ô bằng nhau tuyệt đối, nhưng không bảo đảm test tốt hơn (câu 37). Lưới bộ tối ưu L13, L14 đặt sau khi xem thử nghiệm sơ bộ; lưới được đề xuất và duyệt ngày 07/12, chạy xong 04:35 ngày 08/12. Quy tắc của hướng truyền thống thì ghi trước khi chạy. → báo cáo mục 4.6 và 5.7.4.

**36. L10 "thay" `trad_color` sang CCV có đáng tin không?**
Sát ngưỡng. Hist HSV + LogReg C=0.1: CV 0.9913 ± 0.0051; CCV (8 mức, ngưỡng 0.5%) + LogReg C=10: 0.9967 ± 0.0020. Chênh +0.0054 so với ĐLC 0.0051, tức vượt đúng một chút. Phần vượt ngưỡng chỉ 0.0003 (0.0054 so với 0.0051) nên là quyết định sát ngưỡng. Hai cấu hình này tính trên WSL và trên Windows cho cùng số. Riêng vector cạnh + LogReg (C1, L1 họ cạnh) lệch giữa các lần chạy tới chữ số thập phân thứ ba; số của C1 và L1 họ cạnh tính trên WSL, bảng chốt cấu hình truyền thống tính trên Windows. Nhóm không đổi quy tắc, chấp nhận quyết định theo quy tắc ghi trước. Test không làm rõ thêm: CCV sai 1 ảnh (0.9965); Hist HSV + LogReg (cấu hình chọn ở L1, trước L10) sai 2 ảnh (`results/L1/metrics.json`: test_errors = 2, test 0.9941). → `results/L10/table_rule.md`, `results/final/table.md`.

**37. L13 chọn SGD lô 16 theo val, nhưng test thấp hơn Adam lô 32. Vậy chọn đúng không?**
Theo quy tắc thì đúng, theo kết quả test thì không "cải thiện". Ô chọn `a_lenet_s128_sgd1e-3_b16`: val 0.9689 ± 0.0027, test 0.9583 ± 0.0005 (seed 42 cũng 0.9583). Ô Adam lô 32 (`a_lenet_s128`, L11): val 0.9633 ± 0.0035, test 0.9712 ± 0.0064 (seed 42: 0.9802). Chênh val +0.0056 nhưng test −0.0129. Đây là ví dụ thật của "chọn theo val không bảo đảm test": val chỉ 371 ảnh, chênh nằm trong cỡ ĐLC. Nhóm giữ ô chọn theo quy tắc trung bình 3 seed trên val, vì test không dùng để chọn, và nói thẳng điều này. → `results/L13/table_a_lenet.md`, `results/L11/table_a_lenet.md`.

**38. L14: ô chọn có hơn ô Adam lô 32 của L12 không?**
Ô chọn `a_vgg16_lr1e-3_adam1e-3_b16` có val 0.9910 ± 0.0016 so với ô `a_vgg16_lr1e-3` (Adam lô 32, chọn ở L12) 0.9899 ± 0.0024: hơn 0.0011, nhỏ hơn ĐLC, coi như ngang. Test 3 seed của ô chọn 0.9879 ± 0.0038; seed 42 (0.9933) là seed cao nhất, và bảng final dùng seed 42, nên con số 0.9933 hơi lạc quan so với 0.9879. → `results/L14/table_a_vgg16.md`, `results/final/table.md`.

**39. SGD lr 1e-2 trên VGG16 thì sao? Vì sao không có lr 1e-1?**
SGD lr 1e-2 ở L14 cho val trung bình 0.0983 đến 0.1465 (gần đoán một lớp); loss NaN chỉ ở lô 16. Nguyên nhân là giả thuyết (đặc trưng VGG chưa chuẩn hóa nên bước lớn), chưa thí nghiệm. SGD lr 1e-1 không đưa vào lưới vì ở thử nghiệm sơ bộ (LeNet) đa số run đoán một lớp. Số đó nằm ngoài repo, nên chỉ nói định tính. → `results/L14/table_a_vgg16.md`.

**40. Momentum 0.9 và dừng sớm có trong bài giảng không?**
Không. Bài giảng dạy SGD và Adam; momentum 0.9 là giá trị phổ biến, nhóm đặt cố định cho SGD, không dò. Dừng sớm: theo macro-F1 trên val, dừng khi không tăng sau số epoch `patience` và lấy trọng số tốt nhất theo val (cột "Epoch chọn / tổng" của L11–L14). Cả hai nằm trong `src/params.py` (`CNN_TRAIN`) và `src/models/cnn/train.py`.

**41. Chạy CPU và GPU có cho kết quả giống nhau không?**
Huấn luyện CNN chạy trên WSL2 + GPU RTX 4060. Bước đánh giá cuối chạy trên Windows CPU, cùng phiên bản thư viện. Dự đoán CNN trên CPU trùng số ghi lúc huấn luyện trên GPU; hai cấu hình của L10 cho cùng số trên Windows. Riêng vector cạnh + LogReg (C1, L1 họ cạnh) lệch giữa các lần chạy tới chữ số thập phân thứ ba; số của C1 và L1 họ cạnh tính trên WSL, bảng chốt cấu hình truyền thống tính trên Windows. L10 sát ngưỡng (câu 36) được nói rõ. → báo cáo mục 4.3.3 và 5.3.

**42. Vì sao demo dùng `a_lenet` mà không dùng `a_vgg16`?**
`a_vgg16` có 40.7 triệu tham số, quá nặng cho demo. `models/a_lenet.keras` là run `a_lenet_s128_sgd1e-3_b16` (ảnh 128) cộng `trad_best`. Mask v2 (mô hình nền bậc hai) chỉ dùng để tạo ảnh "nền hoán đổi" cho bộ kiểm tra khó và demo, không phải mô hình nhận dạng. → `src/core/stress.py`, `app/core.py`.

## F. Nhánh G (chung)

**43. "Bộ kiểm tra khó" và "điểm bền" là gì?**
Trên ảnh test gốc, nhiều mô hình đã đạt 0.96–1.00 nên khó so. Bộ kiểm tra khó gồm 6 bản biến đổi của test: nền hoán đổi, V×0.6, V×1.4, nhiễu σ = 10, xoay +30°, che 25%. "Điểm bền" là điểm nhóm tự định nghĩa: trung bình macro-F1 trên 6 bản đó (không có trong bài giảng). Với 6 mô hình cuối, điểm bền: `trad_color` 0.5504, `trad_edge` 0.6535, `trad_hog` 0.6169, `trad_fusion` 0.7276, `a_lenet` 0.7961, `a_vgg16` 0.8971. → `results/G/table.md`, `results/figures/E_stress_examples.png`.

**44. "Nền hoán đổi" đo điều gì?**
Quả chuối của mỗi ảnh test ghép lên nền lấy từ ảnh lớp khác (mask v2, chỉ để tạo dữ liệu kiểm thử). Nếu mô hình nhìn quả thì kết quả không đổi, nếu nhìn nền thì tụt. Nền hoán đổi: `trad_hog` 0.1449, `trad_fusion` 0.4099, `trad_color` 0.6356, `a_vgg16` 0.6875, `trad_edge` 0.7594, `a_lenet` 0.7713. Đây là xác nhận thứ hai cho S2, nhưng chỉ cho thấy mô hình phụ thuộc nền ở mức nào, chưa chứng minh nguyên nhân. → `results/G/table.md`.

**45. Muốn cải thiện thì làm gì tiếp?**
Thu ảnh của cả 4 giống trong cùng một bối cảnh chụp, hoặc một tập test ở bối cảnh khác; huấn luyện trên ảnh đã tách nền hoặc thay nền; gán nhãn mask để đo phân đoạn bằng IoU/Dice; dò thêm lưới L13/L14 với nhiều seed hơn vì val chỉ 371 ảnh. → Báo cáo mục 6.3.

# Tổng hợp kết quả

File này do `python -m src.experiments.chung.summarize` sinh ra từ các file trong `results/`. Bảng đầy đủ mọi cấu hình: [`summary.csv`](summary.csv) (979 dòng). Số trong bảng dùng dấu chấm thập phân.

## 1. Kết quả chính: đánh giá cuối trên tập test

| Nhóm | Mô hình | Macro-F1 test | KTC 95% (bootstrap) | Accuracy test | Số ảnh sai / 371 | Recall thấp nhất | Macro-F1 lúc chọn (5-fold CV hoặc val) |
|---|---|---|---|---|---|---|---|
| Truyền thống (màu) | Hist HSV (8,8,8) + LogReg C=0.1 | 0.9941 | [0.9844; 1.0000] | 0.9946 | 2 | 0.9851 (Bangla) | 0.9913 ± 0.0051 |
| Truyền thống (cạnh) | Cạnh Roberts + KNN k=1, Manhattan, ưu tiên điểm gần | 0.9641 | [0.9437; 0.9824] | 0.9677 | 12 | 0.8846 (Sagor) | 0.9550 ± 0.0147 |
| Truyền thống (HOG) | HOG 64×128 + LogReg C=0.1 | 0.9899 | [0.9765; 1.0000] | 0.9919 | 3 | 0.9851 (Bangla) | 0.9861 ± 0.0069 |
| Truyền thống (ghép) | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 1.0000 | [1.0000; 1.0000] | 1.0000 | 0 | 1.0000 (Bangla) | 0.9964 ± 0.0031 |
| CNN hướng A | a_lenet (biến thể: a_lenet_s128_aug) | 0.9774 | [0.9588; 0.9927] | 0.9811 | 7 | 0.9403 (Bangla) | 0.9802 |
| CNN hướng A | a_dropout (biến thể: a_dropout_nodrop_aug) | 0.9843 | [0.9690; 0.9966] | 0.9865 | 5 | 0.9552 (Bangla) | 0.9739 |
| CNN hướng A | a_vgg16 (biến thể: a_vgg16_lr1e-2) | 0.9836 | [0.9676; 0.9966] | 0.9865 | 5 | 0.9552 (Bangla) | 0.9907 |
| CNN hướng B | b_mobilenetv3 (biến thể: b_mobilenetv3_lr1e-4) | 1.0000 | [1.0000; 1.0000] | 1.0000 | 0 | 1.0000 (Bangla) | 1.0000 |
| CNN hướng B | b_resnet50 (biến thể: b_resnet50_lr1e-4_noaug) | 0.9968 | [0.9892; 1.0000] | 0.9973 | 1 | 0.9870 (Sabri) | 1.0000 |

Chi tiết từng mô hình (classification report, confusion matrix): `results/final/<tên>/`. So sánh từng cặp: [`final/table_pairs.md`](final/table_pairs.md). Ảnh sai: [`final/errors.csv`](final/errors.csv).

## 2. Cấu hình truyền thống đã chốt (5-fold CV trên train+val)

| Vai trò | Cấu hình | Macro-F1 (5-fold) | Accuracy |
|---|---|---|---|
| trad_color | Hist HSV (8,8,8) + LogReg C=0.1 | 0.9913 ± 0.0051 | 0.9924 |
| trad_edge | Cạnh Roberts + KNN k=1, Manhattan, ưu tiên điểm gần | 0.9550 ± 0.0147 | 0.9590 |
| trad_hog | HOG 64×128 + LogReg C=0.1 | 0.9861 ± 0.0069 | 0.9886 |
| trad_fusion | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 0.9964 ± 0.0031 | 0.9967 |

## 3. Các lần huấn luyện CNN (chấm trên val)

| Run | Mô hình | Ảnh vào | Số ảnh train | lr | Tăng cường | Tham số huấn luyện | Epoch chọn / tổng | Macro-F1 val | Accuracy val | Accuracy train | Giây / epoch | Thời gian huấn luyện (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| a_dropout | a_dropout | 128×128 | 1729 | 0.001 | không | 1746260 | 25 / 40 | 0.9399 | 0.9461 | 0.9994 | 4.2 | 168 |
| a_dropout_aug | a_dropout | 128×128 | 1729 | 0.001 | có | 1746260 | 25 / 40 | 0.9480 | 0.9542 | 0.9670 | 4.8 | 194 |
| a_dropout_nodrop | a_dropout | 128×128 | 1729 | 0.001 | không | 1746260 | 33 / 40 | 0.9512 | 0.9569 | 1.0000 | 3.8 | 150 |
| a_dropout_nodrop_aug | a_dropout | 128×128 | 1729 | 0.001 | có | 1746260 | 18 / 40 | 0.9739 | 0.9784 | 0.9867 | 4.3 | 171 |
| a_dropout_nodrop_seed43 | a_dropout | 128×128 | 1729 | 0.001 | không | 1746260 | 18 / 40 | 0.9601 | 0.9677 | 1.0000 | 5.8 | 234 |
| a_dropout_nodrop_seed44 | a_dropout | 128×128 | 1729 | 0.001 | không | 1746260 | 37 / 40 | 0.9465 | 0.9515 | 1.0000 | 6.0 | 242 |
| a_dropout_seed43 | a_dropout | 128×128 | 1729 | 0.001 | không | 1746260 | 22 / 40 | 0.9468 | 0.9542 | 0.9971 | 6.3 | 253 |
| a_dropout_seed44 | a_dropout | 128×128 | 1729 | 0.001 | không | 1746260 | 39 / 40 | 0.9353 | 0.9434 | 0.9994 | 5.8 | 233 |
| a_lenet | a_lenet | 64×64 | 1729 | 0.001 | không | 337976 | 40 / 50 | 0.9735 | 0.9784 | 1.0000 | 0.6 | 31 |
| a_lenet_aug | a_lenet | 64×64 | 1729 | 0.001 | có | 337976 | 9 / 19 | 0.9653 | 0.9730 | 0.9803 | 0.6 | 12 |
| a_lenet_frac25 | a_lenet | 64×64 | 432 | 0.001 | không | 337976 | 22 / 32 | 0.9235 | 0.9299 | 1.0000 | 0.2 | 7 |
| a_lenet_frac50 | a_lenet | 64×64 | 864 | 0.001 | không | 337976 | 13 / 23 | 0.9500 | 0.9569 | 0.9954 | 0.4 | 8 |
| a_lenet_s128 | a_lenet | 128×128 | 1729 | 0.001 | không | 1628216 | 13 / 23 | 0.9562 | 0.9623 | 1.0000 | 1.7 | 40 |
| a_lenet_s128_aug | a_lenet | 128×128 | 1729 | 0.001 | có | 1628216 | 25 / 35 | 0.9802 | 0.9838 | 0.9867 | 1.6 | 55 |
| a_lenet_s32 | a_lenet | 32×32 | 1729 | 0.001 | không | 61496 | 20 / 30 | 0.9543 | 0.9596 | 0.9838 | 0.3 | 9 |
| a_lenet_s32_aug | a_lenet | 32×32 | 1729 | 0.001 | có | 61496 | 23 / 33 | 0.9600 | 0.9650 | 0.9618 | 0.4 | 14 |
| a_vgg16 | a_vgg16 | 224×224 | 1729 | 0.0001 | không | 25954564 | 7 / 15 | 0.9835 | 0.9865 | 1.0000 | 3.9 | 59 |
| a_vgg16_frac25 | a_vgg16 | 224×224 | 432 | 0.0001 | không | 25954564 | 3 / 11 | 0.9673 | 0.9730 | 0.9954 | 1.2 | 13 |
| a_vgg16_frac50 | a_vgg16 | 224×224 | 864 | 0.0001 | không | 25954564 | 3 / 11 | 0.9628 | 0.9677 | 1.0000 | 2.1 | 23 |
| a_vgg16_lr1e-2 | a_vgg16 | 224×224 | 1729 | 0.01 | không | 25954564 | 6 / 14 | 0.9907 | 0.9919 | 0.9977 | 5.8 | 81 |
| a_vgg16_lr1e-3 | a_vgg16 | 224×224 | 1729 | 0.001 | không | 25954564 | 16 / 24 | 0.9895 | 0.9919 | 0.9994 | 3.9 | 94 |
| a_vgg16_lr1e-3_cw | a_vgg16 | 224×224 | 1729 | 0.001 | không | 25954564 | 8 / 16 | 0.9871 | 0.9892 | 0.9988 | 4.1 | 66 |
| a_vgg16_lr1e-3_minaug | a_vgg16 | 224×224 | 2780 | 0.001 | không | 25954564 | 9 / 17 | 0.9943 | 0.9946 | 0.9989 | 6.1 | 104 |
| a_vgg16_lr1e-3_os | a_vgg16 | 224×224 | 2780 | 0.001 | không | 25954564 | 4 / 12 | 0.9869 | 0.9892 | 0.9968 | 6.1 | 74 |
| a_vgg16_lr1e-5 | a_vgg16 | 224×224 | 1729 | 1e-05 | không | 25954564 | 11 / 19 | 0.9413 | 0.9488 | 1.0000 | 5.1 | 97 |
| b_mobilenetv3 | b_mobilenetv3 | 224×224 | 1729 | 1e-05 | có | 917204 | 12 / 17 | 0.9930 | 0.9946 | 0.9965 | 20.1 | 341 |
| b_mobilenetv3_frac25 | b_mobilenetv3 | 224×224 | 432 | 1e-05 | có | 917204 | 12 / 17 | 0.9745 | 0.9784 | 0.9977 | 7.3 | 124 |
| b_mobilenetv3_frac50 | b_mobilenetv3 | 224×224 | 864 | 1e-05 | có | 917204 | 2 / 7 | 0.9743 | 0.9784 | 0.9942 | 16.2 | 114 |
| b_mobilenetv3_lr1e-3 | b_mobilenetv3 | 224×224 | 1729 | 0.001 | có | 917204 | 4 / 9 | 0.9933 | 0.9946 | 0.9983 | 26.3 | 236 |
| b_mobilenetv3_lr1e-3_noaug | b_mobilenetv3 | 224×224 | 1729 | 0.001 | không | 917204 | 2 / 7 | 0.9930 | 0.9946 | 0.9983 | 9.2 | 64 |
| b_mobilenetv3_lr1e-4 | b_mobilenetv3 | 224×224 | 1729 | 0.0001 | có | 917204 | 7 / 12 | 1.0000 | 1.0000 | 1.0000 | 26.9 | 323 |
| b_mobilenetv3_lr1e-4_cw | b_mobilenetv3 | 224×224 | 1729 | 0.0001 | có | 917204 | 8 / 13 | 1.0000 | 1.0000 | 1.0000 | 16.3 | 212 |
| b_mobilenetv3_lr1e-4_minaug | b_mobilenetv3 | 224×224 | 2780 | 0.0001 | có | 917204 | 5 / 10 | 1.0000 | 1.0000 | 0.9993 | 25.0 | 250 |
| b_mobilenetv3_lr1e-4_noaug | b_mobilenetv3 | 224×224 | 1729 | 0.0001 | không | 917204 | 1 / 6 | 1.0000 | 1.0000 | 0.9977 | 11.9 | 71 |
| b_mobilenetv3_lr1e-4_os | b_mobilenetv3 | 224×224 | 2780 | 0.0001 | có | 917204 | 3 / 8 | 1.0000 | 1.0000 | 0.9982 | 28.6 | 229 |
| b_mobilenetv3_noaug | b_mobilenetv3 | 224×224 | 1729 | 1e-05 | không | 917204 | 4 / 9 | 0.9965 | 0.9973 | 0.9988 | 23.1 | 208 |
| b_mobilenetv3_s1 | b_mobilenetv3 | 224×224 | 1729 | 0.001 | không | 2308 | 21 / 31 | 0.9870 | 0.9892 | 0.9965 | 0.1 | 4 |
| b_mobilenetv3_s1_frac25 | b_mobilenetv3 | 224×224 | 432 | 0.001 | không | 2308 | 41 / 51 | 0.9740 | 0.9784 | 1.0000 | 0.1 | 3 |
| b_mobilenetv3_s1_frac50 | b_mobilenetv3 | 224×224 | 864 | 0.001 | không | 2308 | 17 / 27 | 0.9800 | 0.9838 | 0.9931 | 0.1 | 2 |
| b_resnet50 | b_resnet50 | 224×224 | 1729 | 1e-05 | có | 14961668 | 3 / 8 | 0.9976 | 0.9973 | 1.0000 | 91.2 | 730 |
| b_resnet50_lr1e-4 | b_resnet50 | 224×224 | 1729 | 0.0001 | có | 14961668 | 4 / 9 | 1.0000 | 1.0000 | 0.9988 | 67.7 | 609 |
| b_resnet50_lr1e-4_noaug | b_resnet50 | 224×224 | 1729 | 0.0001 | không | 14961668 | 5 / 10 | 1.0000 | 1.0000 | 1.0000 | 48.0 | 480 |
| b_resnet50_noaug | b_resnet50 | 224×224 | 1729 | 1e-05 | không | 14961668 | 1 / 6 | 1.0000 | 1.0000 | 1.0000 | 54.0 | 324 |
| b_resnet50_s1 | b_resnet50 | 224×224 | 1729 | 0.001 | không | 8196 | 10 / 20 | 0.9965 | 0.9973 | 1.0000 | 0.2 | 4 |

## 4. Danh mục 30 thí nghiệm kiểm chứng

| Mã | Nội dung | Bảng số liệu | Hình |
|---|---|---|---|
| D1 | Rò rỉ do tăng cường trước khi chia | [`D1/table.md`](D1/table.md), [`D1/table_near_duplicates.md`](D1/table_near_duplicates.md) | [`D1_leakage.png`](figures/D1_leakage.png) |
| M1 | Xáo trộn lưới 4×4 | [`M1/table.md`](M1/table.md) | [`M1_shuffle.png`](figures/M1_shuffle.png) |
| M2 | Đổi độ sáng (kênh V) | [`M2/table.md`](M2/table.md) | [`M2_brightness.png`](figures/M2_brightness.png) |
| M3 | Số bin histogram | [`M3/table.md`](M3/table.md) | [`M3_bins.png`](figures/M3_bins.png) |
| M4 | So sánh đặc trưng màu | [`M4/table.md`](M4/table.md) | [`M4_color_features.png`](figures/M4_color_features.png) |
| M5 | CCV | [`M5/table.md`](M5/table.md) | [`M5_ccv.png`](figures/M5_ccv.png) |
| M6 | Ảnh xám | [`M6/table.md`](M6/table.md) | [`M6_grayscale.png`](figures/M6_grayscale.png) |
| C1 | Toán tử cạnh và nhiễu | [`C1/table.md`](C1/table.md), [`C1/table_feature_change.md`](C1/table_feature_change.md) | [`C1_edge_noise.png`](figures/C1_edge_noise.png) |
| C2 | HOG và độ sáng | [`C2/table.md`](C2/table.md), [`C2/table_feature_change.md`](C2/table_feature_change.md), [`C2/table_saturation.md`](C2/table_saturation.md) | [`C2_hog_brightness.png`](figures/C2_hog_brightness.png) |
| C3 | Tham số HOG | [`C3/table.md`](C3/table.md), [`C3/table_variants.md`](C3/table_variants.md) | [`C3_hog_params.png`](figures/C3_hog_params.png) |
| C4 | Che 25% | [`C4/table.md`](C4/table.md), [`C4/table_hist_scaling.md`](C4/table_hist_scaling.md) | [`C4_occlusion.png`](figures/C4_occlusion.png) |
| C5 | Ghép màu + HOG | [`C5/table.md`](C5/table.md) | [`C5_fusion.png`](figures/C5_fusion.png) |
| P1 | KNN theo k | [`P1/table.md`](P1/table.md), [`P1/table_all_k.md`](P1/table_all_k.md) | [`P1_knn_k.png`](figures/P1_knn_k.png) |
| P2 | Độ đo và chuẩn hóa | [`P2/table.md`](P2/table.md), [`P2/table_rank_agreement.md`](P2/table_rank_agreement.md) | [`P2_metrics.png`](figures/P2_metrics.png) |
| P3 | Bình chọn uniform/distance | [`P3/table.md`](P3/table.md) | [`P3_weights.png`](figures/P3_weights.png) |
| P4 | Brute, K-D Tree, Ball Tree | [`P4/table.md`](P4/table.md), [`P4/table_scaling.md`](P4/table_scaling.md) | [`P4_knn_algorithms.png`](figures/P4_knn_algorithms.png) |
| P5 | Thời gian huấn luyện/dự đoán | [`P5/table.md`](P5/table.md) | [`P5_time.png`](figures/P5_time.png) |
| P6 | Tuyến tính so với KNN | [`P6/table.md`](P6/table.md) | [`P6_linear_vs_knn.png`](figures/P6_linear_vs_knn.png) |
| N1 | Số tham số | [`N1/table.md`](N1/table.md), [`N1/table_totals.md`](N1/table_totals.md) | [`N1_params.png`](figures/N1_params.png) |
| N2 | Lượng dữ liệu | [`N2/table.md`](N2/table.md) | [`N2_learning_curve.png`](figures/N2_learning_curve.png) |
| N3 | Dropout | [`N3/table.md`](N3/table.md), [`N3/table_seeds.md`](N3/table_seeds.md) | [`N3_dropout.png`](figures/N3_dropout.png) |
| N4 | Đóng băng và fine-tune | [`N4/table.md`](N4/table.md), [`N4/table_batchnorm.md`](N4/table_batchnorm.md) | [`N4_finetune_lr.png`](figures/N4_finetune_lr.png) |
| N5 | Tăng cường ảnh | [`N5/table.md`](N5/table.md) | [`N5_augment_a_dropout.png`](figures/N5_augment_a_dropout.png), [`N5_augment_b_mobilenetv3.png`](figures/N5_augment_b_mobilenetv3.png) |
| N6 | Hướng A so với hướng B | [`N6/table.md`](N6/table.md) | [`N6_a_vs_b.png`](figures/N6_a_vs_b.png) |
| N7 | Embedding | [`N7/table.md`](N7/table.md) | [`N7_embedding.png`](figures/N7_embedding.png) |
| N8 | Độ bền của CNN | [`N8/table.md`](N8/table.md) | [`N8_robustness.png`](figures/N8_robustness.png) |
| I1 | Accuracy và macro-F1 | [`I1/table.md`](I1/table.md) | [`I1_accuracy_vs_macro_f1.png`](figures/I1_accuracy_vs_macro_f1.png) |
| I2 | Xử lý mất cân bằng | [`I2/table.md`](I2/table.md), [`I2/table_per_class.md`](I2/table_per_class.md) | [`I2_imbalance.png`](figures/I2_imbalance.png) |
| S1 | Phương pháp phân đoạn | [`S1/table.md`](S1/table.md) | [`S1_segmentation.png`](figures/S1_segmentation.png) |
| S2 | Thiên lệch nền | [`S2/table.md`](S2/table.md), [`S2/table_background_stats.md`](S2/table_background_stats.md), [`S2/table_background_stats_mask_v2.md`](S2/table_background_stats_mask_v2.md), [`S2/table_cnn.md`](S2/table_cnn.md), [`S2/table_cnn_mask_v2.md`](S2/table_cnn_mask_v2.md), [`S2/table_corners.md`](S2/table_corners.md), [`S2/table_corners_mask_v2.md`](S2/table_corners_mask_v2.md), [`S2/table_extreme.md`](S2/table_extreme.md), [`S2/table_extreme_mask_v2.md`](S2/table_extreme_mask_v2.md), [`S2/table_leak.md`](S2/table_leak.md), [`S2/table_leak_mask_v2.md`](S2/table_leak_mask_v2.md), [`S2/table_mask_v2.md`](S2/table_mask_v2.md) | [`S2_background_bias.png`](figures/S2_background_bias.png), [`S2_background_bias_mask_v2.png`](figures/S2_background_bias_mask_v2.png), [`S2_corners.png`](figures/S2_corners.png), [`S2_corners_mask_v2.png`](figures/S2_corners_mask_v2.png), [`S2_versions.png`](figures/S2_versions.png), [`S2_versions_mask_v2.png`](figures/S2_versions_mask_v2.png) |

## 5. Phần mở rộng: ba nhánh so sánh độc lập với pipeline gốc (mục 12 của kế hoạch)

Chi tiết: `results/so_sanh_nhanh/`, `results/E1_xu_ly/`, `results/E2_aug_tac_gia/`, `results/E3_bai_bao/`.

**Cấu hình đại diện của mỗi nhánh (cùng 371 ảnh test gốc; điểm bền = trung bình macro-F1 trên 6 phép thử khó)** ([`so_sanh_nhanh/table_arms.md`](so_sanh_nhanh/table_arms.md)):

| Nhánh | Cấu hình đại diện | Điểm lúc chọn | Macro-F1 test | KTC 95% | Số ảnh sai / 371 | Điểm bền |
|---|---|---|---|---|---|---|
| G: pipeline gốc | b_mobilenetv3 | 1.0000 (macro-F1 trên val) | 1.0000 | [1.0000; 1.0000] | 0 | 0.8753 |
| X-a: xử lý dữ liệu, tiền xử lý lúc suy luận | b_mobilenetv3 | 1.0000 (macro-F1 trên val) | 0.9951 | [0.9875; 1.0000] | 2 | 0.8814 |
| X-b: xử lý dữ liệu, tăng cường có thay nền | b_mobilenetv3 | 1.0000 (macro-F1 trên val) | 1.0000 | [1.0000; 1.0000] | 0 | 0.8833 |
| T: Augmented của tác giả (không rò rỉ) | b_mobilenetv3 | 1.0000 (macro-F1 trên val) | 0.9976 | [0.9909; 1.0000] | 1 | 0.9091 |
| B1: bài báo, trong phạm vi môn học (CNN + bộ phân lớp) | MobileNetV3-Small + SVM tuyến tính | 0.9959 (5-fold trên train+val) | 0.9930 | [0.9815; 1.0000] | 2 | 0.8360 |
| B2: bài báo, đúng phương pháp (ViT + SVM) | ViT-B/16 + SVM | 0.9936 (5-fold trên train+val) | 0.9968 | [0.9892; 1.0000] | 1 | 0.9195 |

**Từng cấu hình qua các nhánh G (gốc), X (xử lý dữ liệu), T (bản Augmented của tác giả, không rò rỉ)** ([`so_sanh_nhanh/table_models.md`](so_sanh_nhanh/table_models.md)):

| Cấu hình | G: macro-F1 test | G: số ảnh sai | G: điểm bền | X-a: macro-F1 test | X-a: số ảnh sai | X-a: điểm bền | X-b: macro-F1 test | X-b: số ảnh sai | X-b: điểm bền | T: macro-F1 test | T: số ảnh sai | T: điểm bền |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hist HSV + LogReg | 0.9941 | 2 | 0.4870 | 0.9930 | 2 | 0.6835 | 0.9881 | 4 | 0.5741 | 0.9965 | 1 | 0.5554 |
| Cạnh Roberts + KNN | 0.9641 | 12 | 0.6535 | 0.8415 | 56 | 0.7193 | 0.9598 | 14 | 0.6479 | 0.9480 | 18 | 0.6888 |
| HOG + LogReg | 0.9899 | 3 | 0.6169 | 0.8279 | 63 | 0.7037 | 0.9534 | 16 | 0.6641 | 0.9724 | 8 | 0.6202 |
| Hist H-S + HOG + LogReg | 1.0000 | 0 | 0.7276 | 0.9824 | 5 | 0.8896 | 0.9839 | 6 | 0.7729 | 0.9889 | 4 | 0.7452 |
| a_lenet | 0.9777 | 7 | 0.8367 | 0.9224 | 26 | 0.7782 | - | - | - | 0.9663 | 10 | 0.7797 |
| a_dropout | 0.9419 | 21 | 0.7693 | 0.9586 | 15 | 0.8160 | - | - | - | 0.9628 | 13 | 0.7960 |
| a_vgg16 | 0.9861 | 4 | 0.8855 | 0.9578 | 16 | 0.8568 | 0.9766 | 8 | 0.8742 | 0.9848 | 5 | 0.9052 |
| b_mobilenetv3 | 1.0000 | 0 | 0.8753 | 0.9951 | 2 | 0.8814 | 1.0000 | 0 | 0.8833 | 0.9976 | 1 | 0.9091 |
| b_resnet50 | 0.9965 | 1 | 0.8953 | 0.9968 | 1 | 0.8848 | - | - | - | 0.9968 | 1 | 0.9240 |
| **Trung bình 9 cấu hình** | **0.9834** | **5.6** | **0.7497** | **0.9417** | **20.7** | **0.8015** | - | - | - | **0.9793** | **6.8** | **0.7693** |
| **Trung bình 6 cấu hình có ở mọi nhánh** | **0.9890** | **3.5** | **0.7076** | **0.9330** | **24.0** | **0.7890** | **0.9770** | **8.0** | **0.7361** | **0.9814** | **6.2** | **0.7373** |

**Nhánh B: phương pháp của bài báo trên bản Augmented, 5-fold như bài báo so với 5-fold giữ nhóm theo ảnh gốc** ([`E3_bai_bao/table_protocols.md`](E3_bai_bao/table_protocols.md)):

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


## 6. Số dòng trong summary.csv theo thí nghiệm

| Thí nghiệm | Số cấu hình | Macro-F1 cao nhất (ảnh gốc) | Cấu hình đạt cao nhất |
|---|---|---|---|
| M1 | 24 | 0.9913 | hsv_hist + logreg (5-fold CV (train+val)) |
| M2 | 18 | 0.9913 | hsv_hist + logreg (5-fold CV (train+val)) |
| M3 | 20 | 0.9916 | hsv_hist bins=(16,16,16) + logreg (5-fold CV (train+val)) |
| M4 | 21 | 0.9913 | hsv_hist + logreg (5-fold CV (train+val)) |
| M5 | 8 | 0.9752 | ccv + logreg (5-fold CV (train+val)) |
| M6 | 42 | 0.9913 | hsv_hist+logreg (5-fold CV (train+val)) |
| C1 | 40 | 0.9316 | edge[roberts] + logreg (5-fold CV (train+val)) |
| C2 | 12 | 0.9853 | HOG, chuẩn hóa block L2 + logreg (5-fold CV (train+val)) |
| C3 | 42 | 0.9861 | hog 128x128_c8_b9 + logreg (5-fold CV (train+val)) |
| C4 | 24 | 0.9913 | hsv_hist + logreg (5-fold CV (train+val)) |
| C5 | 27 | 0.9933 | Hist HSV + HOG (chuẩn hóa từng phần rồi ghép) + logreg (5-fold CV (train+val)) |
| P1 | 48 | 0.9772 | moments + knn k=1 (5-fold CV (train+val)) |
| P2 | 26 | 0.9782 | hog + knn k=5 Manhattan / chuẩn hóa none (5-fold CV (train+val)) |
| P3 | 12 | 0.9721 | moments + knn k=5 weights=distance (5-fold CV (train+val)) |
| P5 | 9 | 0.9913 | hsv_hist + logreg (5-fold CV (train+val)) |
| select_traditional | 141 | 0.9964 | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần (5-fold CV (train+val)) |
| CNN | 44 | 1.0000 | b_mobilenetv3_lr1e-4 (val) |
| N2 | 9 | 0.9930 | b_mobilenetv3 (val) |
| N3 | 2 | 0.9512 | a_dropout_nodrop (val) |
| N4 | 6 | 1.0000 | b_mobilenetv3_lr1e-4 (val) |
| N5 | 4 | 0.9965 | b_mobilenetv3_noaug (val) |
| N6 | 5 | 1.0000 | b_mobilenetv3_lr1e-4 (val) |
| N7 | 14 | 1.0000 | b_mobilenetv3_lr1e-4, sau GAP (đã fine-tune) + knn (val (học trên train)) |
| N8 | 91 | 1.0000 | Hướng B tốt nhất: b_mobilenetv3_lr1e-4 (val (học trên train)) |
| I2 | 16 | 1.0000 | Hướng B tốt nhất: b_mobilenetv3_lr1e-4 | Không xử lý (val) |
| S2 | 15 | 0.9964 | Hist H-S + HOG + LogReg C=100 [truyền thống tốt nhất] | Toàn ảnh (5-fold CV (train+val)) |
| final | 9 | 1.0000 | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần (test) |
| so_sanh_nhanh | 231 | 1.0000 | Hist H-S + HOG + LogReg (test) |
| E3 | 19 | 1.0000 | vit_b16 + svm_linear (test) |

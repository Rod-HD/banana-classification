### Đánh giá cuối trên tập test (371 ảnh; mỗi ảnh sai tương ứng 0.27% accuracy)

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

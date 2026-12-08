### Đánh giá cuối trên tập test (371 ảnh; mỗi ảnh sai tương ứng 0.27% accuracy)

| Nhóm | Mô hình | Macro-F1 test | KTC 95% (bootstrap) | Accuracy test | Số ảnh sai / 371 | Recall thấp nhất | Macro-F1 lúc chọn (5-fold CV hoặc val) |
|---|---|---|---|---|---|---|---|
| Truyền thống (màu) | CCV (8 mức, ngưỡng 0.5%) + LogReg C=10 | 0.9965 | [0.9884; 1.0000] | 0.9973 | 1 | 0.9872 (Sagor) | 0.9967 ± 0.0020 |
| Truyền thống (cạnh) | Cạnh Roberts + KNN k=1, Manhattan, ưu tiên điểm gần | 0.9641 | [0.9437; 0.9824] | 0.9677 | 12 | 0.8846 (Sagor) | 0.9550 ± 0.0147 |
| Truyền thống (HOG) | HOG 64×128 + LogReg C=0.1 | 0.9899 | [0.9765; 1.0000] | 0.9919 | 3 | 0.9851 (Bangla) | 0.9861 ± 0.0069 |
| Truyền thống (ghép) | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 1.0000 | [1.0000; 1.0000] | 1.0000 | 0 | 1.0000 (Bangla) | 0.9964 ± 0.0031 |
| CNN | a_lenet (biến thể: a_lenet_s128_sgd1e-3_b16) | 0.9583 | [0.9357; 0.9780] | 0.9623 | 14 | 0.9103 (Sagor) | 0.9689 ± 0.0027 (TB 3 seed val) |
| CNN | a_vgg16 (biến thể: a_vgg16_lr1e-3_adam1e-3_b16) | 0.9933 | [0.9826; 1.0000] | 0.9946 | 2 | 0.9851 (Bangla) | 0.9910 ± 0.0016 (TB 3 seed val) |

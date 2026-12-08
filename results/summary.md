# Tổng hợp kết quả

File này do `python -m src.experiments.chung.summarize` sinh ra từ các file trong `results/`. Bảng đầy đủ mọi cấu hình: [`summary.csv`](summary.csv) (656 dòng). Số trong bảng dùng dấu chấm thập phân.

## 1. Kết quả chính: đánh giá cuối trên tập test

| Nhóm | Mô hình | Macro-F1 test | KTC 95% (bootstrap) | Accuracy test | Số ảnh sai / 371 | Recall thấp nhất | Macro-F1 lúc chọn (5-fold CV hoặc val) |
|---|---|---|---|---|---|---|---|
| Truyền thống (màu) | CCV (8 mức, ngưỡng 0.5%) + LogReg C=10 | 0.9965 | [0.9884; 1.0000] | 0.9973 | 1 | 0.9872 (Sagor) | 0.9967 ± 0.0020 |
| Truyền thống (cạnh) | Cạnh Roberts + KNN k=1, Manhattan, ưu tiên điểm gần | 0.9641 | [0.9437; 0.9824] | 0.9677 | 12 | 0.8846 (Sagor) | 0.9550 ± 0.0147 |
| Truyền thống (HOG) | HOG 64×128 + LogReg C=0.1 | 0.9899 | [0.9765; 1.0000] | 0.9919 | 3 | 0.9851 (Bangla) | 0.9861 ± 0.0069 |
| Truyền thống (ghép) | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 1.0000 | [1.0000; 1.0000] | 1.0000 | 0 | 1.0000 (Bangla) | 0.9964 ± 0.0031 |
| CNN | a_lenet (biến thể: a_lenet_s128_sgd1e-3_b16) | 0.9583 | [0.9357; 0.9780] | 0.9623 | 14 | 0.9103 (Sagor) | 0.9689 ± 0.0027 (TB 3 seed val) |
| CNN | a_vgg16 (biến thể: a_vgg16_lr1e-3_adam1e-3_b16) | 0.9933 | [0.9826; 1.0000] | 0.9946 | 2 | 0.9851 (Bangla) | 0.9910 ± 0.0016 (TB 3 seed val) |

Chi tiết từng mô hình (classification report, confusion matrix): `results/final/<tên>/`. So sánh từng cặp: [`final/table_pairs.md`](final/table_pairs.md). Ảnh sai: [`final/errors.csv`](final/errors.csv).

## 2. Cấu hình truyền thống đã chốt (5-fold CV trên train+val)

| Vai trò | Cấu hình | Macro-F1 (5-fold) | Accuracy |
|---|---|---|---|
| trad_color | CCV (8 mức, ngưỡng 0.5%) + LogReg C=10 | 0.9967 ± 0.0020 | 0.9967 |
| trad_edge | Cạnh Roberts + KNN k=1, Manhattan, ưu tiên điểm gần | 0.9550 ± 0.0147 | 0.9590 |
| trad_hog | HOG 64×128 + LogReg C=0.1 | 0.9861 ± 0.0069 | 0.9886 |
| trad_fusion | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 0.9964 ± 0.0031 | 0.9967 |

## 3. Các lần huấn luyện CNN (chấm trên val)

| Run | Mô hình | Ảnh vào | Số ảnh train | lr | Bộ tối ưu | Lô | Tham số huấn luyện | Epoch chọn / tổng | Macro-F1 val | Accuracy val | Accuracy train | Giây / epoch | Thời gian huấn luyện (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| a_lenet | a_lenet | 64×64 | 1729 | 0.001 | adam | 32 | 337976 | 16 / 26 | 0.9678 | 0.9730 | 0.9983 | 0.6 | 16 |
| a_lenet_frac25 | a_lenet | 64×64 | 432 | 0.001 | adam | 32 | 337976 | 28 / 38 | 0.9230 | 0.9299 | 1.0000 | 0.2 | 8 |
| a_lenet_frac50 | a_lenet | 64×64 | 864 | 0.001 | adam | 32 | 337976 | 42 / 52 | 0.9547 | 0.9596 | 1.0000 | 0.3 | 16 |
| a_lenet_lr1e-2 | a_lenet | 64×64 | 1729 | 0.01 | adam | 32 | 337976 | 1 / 11 | 0.2289 | 0.4447 | 0.4540 | 0.6 | 6 |
| a_lenet_lr1e-2_seed43 | a_lenet | 64×64 | 1729 | 0.01 | adam | 32 | 337976 | 1 / 11 | 0.1440 | 0.4043 | 0.4020 | 0.7 | 8 |
| a_lenet_lr1e-2_seed44 | a_lenet | 64×64 | 1729 | 0.01 | adam | 32 | 337976 | 1 / 11 | 0.1440 | 0.4043 | 0.4020 | 0.6 | 7 |
| a_lenet_lr1e-4 | a_lenet | 64×64 | 1729 | 0.0001 | adam | 32 | 337976 | 22 / 32 | 0.9469 | 0.9542 | 0.9838 | 0.5 | 17 |
| a_lenet_lr1e-4_seed43 | a_lenet | 64×64 | 1729 | 0.0001 | adam | 32 | 337976 | 57 / 60 | 0.9643 | 0.9704 | 0.9954 | 0.5 | 31 |
| a_lenet_lr1e-4_seed44 | a_lenet | 64×64 | 1729 | 0.0001 | adam | 32 | 337976 | 26 / 36 | 0.9587 | 0.9650 | 0.9809 | 0.6 | 20 |
| a_lenet_s128 | a_lenet | 128×128 | 1729 | 0.001 | adam | 32 | 1628216 | 17 / 27 | 0.9625 | 0.9704 | 1.0000 | 0.7 | 20 |
| a_lenet_s128_adam1e-3_b16 | a_lenet | 128×128 | 1729 | 0.001 | adam | 16 | 1628216 | 12 / 22 | 0.9583 | 0.9650 | 1.0000 | 1.5 | 33 |
| a_lenet_s128_adam1e-3_b16_seed43 | a_lenet | 128×128 | 1729 | 0.001 | adam | 16 | 1628216 | 5 / 15 | 0.9576 | 0.9650 | 0.9936 | 1.4 | 21 |
| a_lenet_s128_adam1e-3_b16_seed44 | a_lenet | 128×128 | 1729 | 0.001 | adam | 16 | 1628216 | 15 / 25 | 0.9445 | 0.9488 | 1.0000 | 1.3 | 33 |
| a_lenet_s128_adam1e-3_b64 | a_lenet | 128×128 | 1729 | 0.001 | adam | 64 | 1628216 | 10 / 20 | 0.9550 | 0.9623 | 0.9960 | 0.5 | 11 |
| a_lenet_s128_adam1e-3_b64_seed43 | a_lenet | 128×128 | 1729 | 0.001 | adam | 64 | 1628216 | 7 / 17 | 0.9385 | 0.9461 | 0.9855 | 0.6 | 10 |
| a_lenet_s128_adam1e-3_b64_seed44 | a_lenet | 128×128 | 1729 | 0.001 | adam | 64 | 1628216 | 45 / 55 | 0.9595 | 0.9650 | 1.0000 | 0.8 | 45 |
| a_lenet_s128_lr1e-2 | a_lenet | 128×128 | 1729 | 0.01 | adam | 32 | 1628216 | 18 / 28 | 0.8839 | 0.8841 | 1.0000 | 0.6 | 18 |
| a_lenet_s128_lr1e-2_seed43 | a_lenet | 128×128 | 1729 | 0.01 | adam | 32 | 1628216 | 1 / 11 | 0.1440 | 0.4043 | 0.4020 | 0.8 | 8 |
| a_lenet_s128_lr1e-2_seed44 | a_lenet | 128×128 | 1729 | 0.01 | adam | 32 | 1628216 | 1 / 11 | 0.1440 | 0.4043 | 0.4020 | 0.7 | 8 |
| a_lenet_s128_lr1e-4 | a_lenet | 128×128 | 1729 | 0.0001 | adam | 32 | 1628216 | 14 / 24 | 0.9549 | 0.9623 | 0.9867 | 3.7 | 90 |
| a_lenet_s128_lr1e-4_seed43 | a_lenet | 128×128 | 1729 | 0.0001 | adam | 32 | 1628216 | 11 / 21 | 0.9509 | 0.9596 | 0.9803 | 0.6 | 13 |
| a_lenet_s128_lr1e-4_seed44 | a_lenet | 128×128 | 1729 | 0.0001 | adam | 32 | 1628216 | 22 / 32 | 0.9677 | 0.9730 | 0.9948 | 2.9 | 94 |
| a_lenet_s128_seed43 | a_lenet | 128×128 | 1729 | 0.001 | adam | 32 | 1628216 | 20 / 30 | 0.9595 | 0.9650 | 1.0000 | 3.1 | 92 |
| a_lenet_s128_seed44 | a_lenet | 128×128 | 1729 | 0.001 | adam | 32 | 1628216 | 14 / 24 | 0.9679 | 0.9730 | 1.0000 | 0.6 | 15 |
| a_lenet_s128_sgd1e-2_b16 | a_lenet | 128×128 | 1729 | 0.01 | sgd | 16 | 1628216 | 16 / 26 | 0.8872 | 0.8949 | 1.0000 | 0.8 | 22 |
| a_lenet_s128_sgd1e-2_b16_seed43 | a_lenet | 128×128 | 1729 | 0.01 | sgd | 16 | 1628216 | 12 / 22 | 0.8942 | 0.9030 | 0.9699 | 2.3 | 50 |
| a_lenet_s128_sgd1e-2_b16_seed44 | a_lenet | 128×128 | 1729 | 0.01 | sgd | 16 | 1628216 | 18 / 28 | 0.9277 | 0.9326 | 1.0000 | 1.0 | 28 |
| a_lenet_s128_sgd1e-2_b32 | a_lenet | 128×128 | 1729 | 0.01 | sgd | 32 | 1628216 | 24 / 34 | 0.9311 | 0.9407 | 1.0000 | 0.5 | 18 |
| a_lenet_s128_sgd1e-2_b32_seed43 | a_lenet | 128×128 | 1729 | 0.01 | sgd | 32 | 1628216 | 22 / 32 | 0.8986 | 0.9057 | 0.9780 | 0.5 | 17 |
| a_lenet_s128_sgd1e-2_b32_seed44 | a_lenet | 128×128 | 1729 | 0.01 | sgd | 32 | 1628216 | 29 / 39 | 0.9168 | 0.9218 | 1.0000 | 0.5 | 21 |
| a_lenet_s128_sgd1e-2_b64 | a_lenet | 128×128 | 1729 | 0.01 | sgd | 64 | 1628216 | 19 / 29 | 0.9295 | 0.9353 | 1.0000 | 0.4 | 12 |
| a_lenet_s128_sgd1e-2_b64_seed43 | a_lenet | 128×128 | 1729 | 0.01 | sgd | 64 | 1628216 | 11 / 21 | 0.8771 | 0.8814 | 0.9850 | 0.4 | 9 |
| a_lenet_s128_sgd1e-2_b64_seed44 | a_lenet | 128×128 | 1729 | 0.01 | sgd | 64 | 1628216 | 30 / 40 | 0.9349 | 0.9407 | 1.0000 | 0.4 | 17 |
| a_lenet_s128_sgd1e-3_b16 | a_lenet | 128×128 | 1729 | 0.001 | sgd | 16 | 1628216 | 30 / 40 | 0.9695 | 0.9730 | 1.0000 | 0.9 | 37 |
| a_lenet_s128_sgd1e-3_b16_seed43 | a_lenet | 128×128 | 1729 | 0.001 | sgd | 16 | 1628216 | 31 / 41 | 0.9654 | 0.9704 | 1.0000 | 1.0 | 41 |
| a_lenet_s128_sgd1e-3_b16_seed44 | a_lenet | 128×128 | 1729 | 0.001 | sgd | 16 | 1628216 | 21 / 31 | 0.9718 | 0.9757 | 0.9988 | 4.1 | 127 |
| a_lenet_s128_sgd1e-3_b32 | a_lenet | 128×128 | 1729 | 0.001 | sgd | 32 | 1628216 | 19 / 29 | 0.9466 | 0.9515 | 0.9682 | 0.5 | 16 |
| a_lenet_s128_sgd1e-3_b32_seed43 | a_lenet | 128×128 | 1729 | 0.001 | sgd | 32 | 1628216 | 51 / 60 | 0.9564 | 0.9569 | 0.9977 | 0.5 | 32 |
| a_lenet_s128_sgd1e-3_b32_seed44 | a_lenet | 128×128 | 1729 | 0.001 | sgd | 32 | 1628216 | 21 / 31 | 0.9456 | 0.9488 | 0.9826 | 0.6 | 17 |
| a_lenet_s128_sgd1e-3_b64 | a_lenet | 128×128 | 1729 | 0.001 | sgd | 64 | 1628216 | 25 / 35 | 0.9299 | 0.9353 | 0.9497 | 0.4 | 15 |
| a_lenet_s128_sgd1e-3_b64_seed43 | a_lenet | 128×128 | 1729 | 0.001 | sgd | 64 | 1628216 | 56 / 60 | 0.9595 | 0.9650 | 0.9919 | 2.0 | 117 |
| a_lenet_s128_sgd1e-3_b64_seed44 | a_lenet | 128×128 | 1729 | 0.001 | sgd | 64 | 1628216 | 24 / 34 | 0.9519 | 0.9596 | 0.9792 | 0.4 | 15 |
| a_lenet_s128_sgd1e-4_b16 | a_lenet | 128×128 | 1729 | 0.0001 | sgd | 16 | 1628216 | 40 / 50 | 0.9493 | 0.9569 | 0.9734 | 3.0 | 149 |
| a_lenet_s128_sgd1e-4_b16_seed43 | a_lenet | 128×128 | 1729 | 0.0001 | sgd | 16 | 1628216 | 53 / 60 | 0.9603 | 0.9650 | 0.9815 | 1.0 | 59 |
| a_lenet_s128_sgd1e-4_b16_seed44 | a_lenet | 128×128 | 1729 | 0.0001 | sgd | 16 | 1628216 | 37 / 47 | 0.9511 | 0.9596 | 0.9711 | 0.9 | 41 |
| a_lenet_s128_sgd1e-4_b32 | a_lenet | 128×128 | 1729 | 0.0001 | sgd | 32 | 1628216 | 38 / 48 | 0.9331 | 0.9407 | 0.9532 | 0.6 | 30 |
| a_lenet_s128_sgd1e-4_b32_seed43 | a_lenet | 128×128 | 1729 | 0.0001 | sgd | 32 | 1628216 | 54 / 60 | 0.9452 | 0.9515 | 0.9555 | 0.6 | 33 |
| a_lenet_s128_sgd1e-4_b32_seed44 | a_lenet | 128×128 | 1729 | 0.0001 | sgd | 32 | 1628216 | 19 / 29 | 0.8909 | 0.8976 | 0.8965 | 0.6 | 16 |
| a_lenet_s128_sgd1e-4_b64 | a_lenet | 128×128 | 1729 | 0.0001 | sgd | 64 | 1628216 | 60 / 60 | 0.9254 | 0.9326 | 0.9387 | 0.4 | 25 |
| a_lenet_s128_sgd1e-4_b64_seed43 | a_lenet | 128×128 | 1729 | 0.0001 | sgd | 64 | 1628216 | 1 / 11 | 0.1440 | 0.4043 | 0.4020 | 0.5 | 6 |
| a_lenet_s128_sgd1e-4_b64_seed44 | a_lenet | 128×128 | 1729 | 0.0001 | sgd | 64 | 1628216 | 1 / 11 | 0.1848 | 0.3612 | 0.3800 | 0.5 | 6 |
| a_lenet_s32 | a_lenet | 32×32 | 1729 | 0.001 | adam | 32 | 61496 | 29 / 39 | 0.9723 | 0.9784 | 0.9931 | 0.9 | 36 |
| a_lenet_s32_lr1e-2 | a_lenet | 32×32 | 1729 | 0.01 | adam | 32 | 61496 | 16 / 26 | 0.9033 | 0.9137 | 0.9728 | 1.1 | 30 |
| a_lenet_s32_lr1e-2_seed43 | a_lenet | 32×32 | 1729 | 0.01 | adam | 32 | 61496 | 2 / 12 | 0.8033 | 0.8113 | 0.8404 | 8.1 | 98 |
| a_lenet_s32_lr1e-2_seed44 | a_lenet | 32×32 | 1729 | 0.01 | adam | 32 | 61496 | 1 / 11 | 0.1440 | 0.4043 | 0.4020 | 3.7 | 41 |
| a_lenet_s32_lr1e-4 | a_lenet | 32×32 | 1729 | 0.0001 | adam | 32 | 61496 | 34 / 44 | 0.9281 | 0.9353 | 0.9560 | 0.9 | 40 |
| a_lenet_s32_lr1e-4_seed43 | a_lenet | 32×32 | 1729 | 0.0001 | adam | 32 | 61496 | 33 / 43 | 0.9331 | 0.9434 | 0.9427 | 3.7 | 159 |
| a_lenet_s32_lr1e-4_seed44 | a_lenet | 32×32 | 1729 | 0.0001 | adam | 32 | 61496 | 49 / 59 | 0.9512 | 0.9569 | 0.9647 | 2.1 | 121 |
| a_lenet_s32_seed43 | a_lenet | 32×32 | 1729 | 0.001 | adam | 32 | 61496 | 24 / 34 | 0.9614 | 0.9677 | 0.9948 | 0.9 | 30 |
| a_lenet_s32_seed44 | a_lenet | 32×32 | 1729 | 0.001 | adam | 32 | 61496 | 9 / 19 | 0.9544 | 0.9596 | 0.9624 | 1.0 | 19 |
| a_lenet_seed43 | a_lenet | 64×64 | 1729 | 0.001 | adam | 32 | 337976 | 21 / 31 | 0.9591 | 0.9650 | 0.9983 | 0.6 | 18 |
| a_lenet_seed44 | a_lenet | 64×64 | 1729 | 0.001 | adam | 32 | 337976 | 15 / 25 | 0.9607 | 0.9650 | 0.9983 | 0.6 | 14 |
| a_vgg16 | a_vgg16 | 224×224 | 1729 | 0.0001 | adam | 32 | 25954564 | 5 / 13 | 0.9879 | 0.9892 | 1.0000 | 1.4 | 18 |
| a_vgg16_frac25 | a_vgg16 | 224×224 | 432 | 0.0001 | adam | 32 | 25954564 | 3 / 11 | 0.9704 | 0.9757 | 0.9954 | 0.5 | 5 |
| a_vgg16_frac50 | a_vgg16 | 224×224 | 864 | 0.0001 | adam | 32 | 25954564 | 3 / 11 | 0.9665 | 0.9704 | 1.0000 | 0.8 | 9 |
| a_vgg16_lr1e-2 | a_vgg16 | 224×224 | 1729 | 0.01 | adam | 32 | 25954564 | 3 / 11 | 0.9738 | 0.9784 | 0.9971 | 1.4 | 15 |
| a_vgg16_lr1e-2_seed43 | a_vgg16 | 224×224 | 1729 | 0.01 | adam | 32 | 25954564 | 2 / 10 | 0.9815 | 0.9838 | 0.9931 | 1.4 | 14 |
| a_vgg16_lr1e-2_seed44 | a_vgg16 | 224×224 | 1729 | 0.01 | adam | 32 | 25954564 | 8 / 16 | 0.9831 | 0.9865 | 0.9971 | 1.3 | 21 |
| a_vgg16_lr1e-3 | a_vgg16 | 224×224 | 1729 | 0.001 | adam | 32 | 25954564 | 8 / 16 | 0.9895 | 0.9919 | 1.0000 | 6.0 | 96 |
| a_vgg16_lr1e-3_adam1e-3_b16 | a_vgg16 | 224×224 | 1729 | 0.001 | adam | 16 | 25954564 | 6 / 14 | 0.9933 | 0.9946 | 1.0000 | 2.6 | 36 |
| a_vgg16_lr1e-3_adam1e-3_b16_seed43 | a_vgg16 | 224×224 | 1729 | 0.001 | adam | 16 | 25954564 | 6 / 14 | 0.9901 | 0.9919 | 0.9994 | 2.5 | 35 |
| a_vgg16_lr1e-3_adam1e-3_b16_seed44 | a_vgg16 | 224×224 | 1729 | 0.001 | adam | 16 | 25954564 | 12 / 20 | 0.9898 | 0.9919 | 0.9994 | 2.8 | 56 |
| a_vgg16_lr1e-3_adam1e-3_b64 | a_vgg16 | 224×224 | 1729 | 0.001 | adam | 64 | 25954564 | 3 / 11 | 0.9862 | 0.9892 | 0.9994 | 0.9 | 10 |
| a_vgg16_lr1e-3_adam1e-3_b64_seed43 | a_vgg16 | 224×224 | 1729 | 0.001 | adam | 64 | 25954564 | 3 / 11 | 0.9863 | 0.9892 | 0.9965 | 0.9 | 10 |
| a_vgg16_lr1e-3_adam1e-3_b64_seed44 | a_vgg16 | 224×224 | 1729 | 0.001 | adam | 64 | 25954564 | 4 / 12 | 0.9783 | 0.9811 | 1.0000 | 0.8 | 10 |
| a_vgg16_lr1e-3_seed43 | a_vgg16 | 224×224 | 1729 | 0.001 | adam | 32 | 25954564 | 5 / 13 | 0.9871 | 0.9892 | 0.9994 | 1.4 | 18 |
| a_vgg16_lr1e-3_seed44 | a_vgg16 | 224×224 | 1729 | 0.001 | adam | 32 | 25954564 | 13 / 21 | 0.9930 | 0.9946 | 0.9988 | 1.3 | 27 |
| a_vgg16_lr1e-3_sgd1e-2_b16 | a_vgg16 | 224×224 | 1729 | 0.01 | sgd | 16 | 25954564 | 1 / 9 | 0.0755 | 0.1779 | 0.1799 | 1.3 | 11 |
| a_vgg16_lr1e-3_sgd1e-2_b16_seed43 | a_vgg16 | 224×224 | 1729 | 0.01 | sgd | 16 | 25954564 | 1 / 9 | 0.0755 | 0.1779 | 0.1799 | 1.3 | 12 |
| a_vgg16_lr1e-3_sgd1e-2_b16_seed44 | a_vgg16 | 224×224 | 1729 | 0.01 | sgd | 16 | 25954564 | 1 / 9 | 0.1440 | 0.4043 | 0.4025 | 1.8 | 16 |
| a_vgg16_lr1e-3_sgd1e-2_b32 | a_vgg16 | 224×224 | 1729 | 0.01 | sgd | 32 | 25954564 | 2 / 10 | 0.1442 | 0.4043 | 0.4020 | 0.8 | 8 |
| a_vgg16_lr1e-3_sgd1e-2_b32_seed43 | a_vgg16 | 224×224 | 1729 | 0.01 | sgd | 32 | 25954564 | 1 / 9 | 0.1445 | 0.4043 | 0.4025 | 0.8 | 7 |
| a_vgg16_lr1e-3_sgd1e-2_b32_seed44 | a_vgg16 | 224×224 | 1729 | 0.01 | sgd | 32 | 25954564 | 1 / 9 | 0.1508 | 0.4070 | 0.4141 | 0.8 | 8 |
| a_vgg16_lr1e-3_sgd1e-2_b64 | a_vgg16 | 224×224 | 1729 | 0.01 | sgd | 64 | 25954564 | 2 / 10 | 0.1440 | 0.4043 | 0.4020 | 0.5 | 5 |
| a_vgg16_lr1e-3_sgd1e-2_b64_seed43 | a_vgg16 | 224×224 | 1729 | 0.01 | sgd | 64 | 25954564 | 3 / 11 | 0.1440 | 0.4043 | 0.4020 | 0.8 | 9 |
| a_vgg16_lr1e-3_sgd1e-2_b64_seed44 | a_vgg16 | 224×224 | 1729 | 0.01 | sgd | 64 | 25954564 | 1 / 9 | 0.1440 | 0.4043 | 0.4020 | 0.5 | 4 |
| a_vgg16_lr1e-3_sgd1e-3_b16 | a_vgg16 | 224×224 | 1729 | 0.001 | sgd | 16 | 25954564 | 10 / 18 | 0.9834 | 0.9865 | 0.9994 | 1.2 | 22 |
| a_vgg16_lr1e-3_sgd1e-3_b16_seed43 | a_vgg16 | 224×224 | 1729 | 0.001 | sgd | 16 | 25954564 | 15 / 23 | 0.9827 | 0.9865 | 1.0000 | 1.4 | 31 |
| a_vgg16_lr1e-3_sgd1e-3_b16_seed44 | a_vgg16 | 224×224 | 1729 | 0.001 | sgd | 16 | 25954564 | 5 / 13 | 0.9835 | 0.9865 | 1.0000 | 1.5 | 20 |
| a_vgg16_lr1e-3_sgd1e-3_b32 | a_vgg16 | 224×224 | 1729 | 0.001 | sgd | 32 | 25954564 | 5 / 13 | 0.9792 | 0.9838 | 1.0000 | 0.7 | 9 |
| a_vgg16_lr1e-3_sgd1e-3_b32_seed43 | a_vgg16 | 224×224 | 1729 | 0.001 | sgd | 32 | 25954564 | 6 / 14 | 0.9840 | 0.9865 | 0.9919 | 0.8 | 11 |
| a_vgg16_lr1e-3_sgd1e-3_b32_seed44 | a_vgg16 | 224×224 | 1729 | 0.001 | sgd | 32 | 25954564 | 10 / 18 | 0.9843 | 0.9865 | 0.9954 | 0.8 | 15 |
| a_vgg16_lr1e-3_sgd1e-3_b64 | a_vgg16 | 224×224 | 1729 | 0.001 | sgd | 64 | 25954564 | 13 / 21 | 0.9845 | 0.9865 | 1.0000 | 0.5 | 10 |
| a_vgg16_lr1e-3_sgd1e-3_b64_seed43 | a_vgg16 | 224×224 | 1729 | 0.001 | sgd | 64 | 25954564 | 11 / 19 | 0.9897 | 0.9919 | 0.9988 | 0.5 | 9 |
| a_vgg16_lr1e-3_sgd1e-3_b64_seed44 | a_vgg16 | 224×224 | 1729 | 0.001 | sgd | 64 | 25954564 | 5 / 13 | 0.9836 | 0.9865 | 0.9948 | 0.5 | 6 |
| a_vgg16_lr1e-3_sgd1e-4_b16 | a_vgg16 | 224×224 | 1729 | 0.0001 | sgd | 16 | 25954564 | 3 / 11 | 0.9794 | 0.9838 | 1.0000 | 1.5 | 17 |
| a_vgg16_lr1e-3_sgd1e-4_b16_seed43 | a_vgg16 | 224×224 | 1729 | 0.0001 | sgd | 16 | 25954564 | 4 / 12 | 0.9770 | 0.9811 | 0.9994 | 1.6 | 19 |
| a_vgg16_lr1e-3_sgd1e-4_b16_seed44 | a_vgg16 | 224×224 | 1729 | 0.0001 | sgd | 16 | 25954564 | 7 / 15 | 0.9860 | 0.9865 | 1.0000 | 1.3 | 19 |
| a_vgg16_lr1e-3_sgd1e-4_b32 | a_vgg16 | 224×224 | 1729 | 0.0001 | sgd | 32 | 25954564 | 2 / 10 | 0.9797 | 0.9838 | 0.9983 | 0.9 | 9 |
| a_vgg16_lr1e-3_sgd1e-4_b32_seed43 | a_vgg16 | 224×224 | 1729 | 0.0001 | sgd | 32 | 25954564 | 10 / 18 | 0.9810 | 0.9838 | 1.0000 | 0.7 | 12 |
| a_vgg16_lr1e-3_sgd1e-4_b32_seed44 | a_vgg16 | 224×224 | 1729 | 0.0001 | sgd | 32 | 25954564 | 5 / 13 | 0.9863 | 0.9892 | 1.0000 | 0.7 | 9 |
| a_vgg16_lr1e-3_sgd1e-4_b64 | a_vgg16 | 224×224 | 1729 | 0.0001 | sgd | 64 | 25954564 | 4 / 12 | 0.9653 | 0.9704 | 1.0000 | 0.5 | 6 |
| a_vgg16_lr1e-3_sgd1e-4_b64_seed43 | a_vgg16 | 224×224 | 1729 | 0.0001 | sgd | 64 | 25954564 | 4 / 12 | 0.9702 | 0.9757 | 1.0000 | 0.5 | 5 |
| a_vgg16_lr1e-3_sgd1e-4_b64_seed44 | a_vgg16 | 224×224 | 1729 | 0.0001 | sgd | 64 | 25954564 | 6 / 14 | 0.9835 | 0.9865 | 1.0000 | 0.4 | 6 |
| a_vgg16_lr1e-5 | a_vgg16 | 224×224 | 1729 | 1e-05 | adam | 32 | 25954564 | 11 / 19 | 0.9413 | 0.9488 | 1.0000 | 1.3 | 25 |
| a_vgg16_lr1e-5_seed43 | a_vgg16 | 224×224 | 1729 | 1e-05 | adam | 32 | 25954564 | 13 / 21 | 0.9576 | 0.9623 | 1.0000 | 1.4 | 28 |
| a_vgg16_lr1e-5_seed44 | a_vgg16 | 224×224 | 1729 | 1e-05 | adam | 32 | 25954564 | 6 / 14 | 0.9579 | 0.9650 | 1.0000 | 1.3 | 18 |
| a_vgg16_seed43 | a_vgg16 | 224×224 | 1729 | 0.0001 | adam | 32 | 25954564 | 5 / 13 | 0.9930 | 0.9946 | 1.0000 | 1.3 | 17 |
| a_vgg16_seed44 | a_vgg16 | 224×224 | 1729 | 0.0001 | adam | 32 | 25954564 | 3 / 11 | 0.9839 | 0.9865 | 1.0000 | 1.3 | 15 |

## 4. Danh mục 26 thí nghiệm kiểm chứng

| Mã | Nội dung | Bảng số liệu | Hình |
|---|---|---|---|
| D1 | Rò rỉ do tăng cường trước khi chia | [`D1/table.md`](D1/table.md), [`D1/table_near_duplicates.md`](D1/table_near_duplicates.md) | [`D1_leakage.png`](figures/D1_leakage.png) |
| D2 | Version 1 hay Version 2 của bộ dữ liệu | [`D2/table.md`](D2/table.md), [`D2/table_versions.md`](D2/table_versions.md) | chưa có |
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
| N7 | Embedding | [`N7/table.md`](N7/table.md) | [`N7_embedding.png`](figures/N7_embedding.png) |
| N8 | Độ bền của CNN | [`N8/table.md`](N8/table.md) | [`N8_robustness.png`](figures/N8_robustness.png) |
| I1 | Accuracy và macro-F1 | [`I1/table.md`](I1/table.md) | [`I1_accuracy_vs_macro_f1.png`](figures/I1_accuracy_vs_macro_f1.png) |
| S1 | Phương pháp phân đoạn | [`S1/table.md`](S1/table.md) | [`S1_segmentation.png`](figures/S1_segmentation.png) |
| S2 | Thiên lệch nền | [`S2/table.md`](S2/table.md), [`S2/table_background_stats.md`](S2/table_background_stats.md), [`S2/table_cnn.md`](S2/table_cnn.md), [`S2/table_corners.md`](S2/table_corners.md), [`S2/table_extreme.md`](S2/table_extreme.md), [`S2/table_leak.md`](S2/table_leak.md) | [`S2_background_bias.png`](figures/S2_background_bias.png), [`S2_corners.png`](figures/S2_corners.png), [`S2_versions.png`](figures/S2_versions.png) |

## 5. Nhánh G: mô hình đã chốt trên test và bộ kiểm tra khó

| Nhóm | Mô hình | Macro-F1 val | Macro-F1 test | KTC 95% | Accuracy test | Số ảnh sai / 371 | Nền hoán đổi | V×0.6 | V×1.4 | Nhiễu σ=10 | Xoay +30° | Che 25% | Điểm bền |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Truyền thống (màu) | CCV (8 mức, ngưỡng 0.5%) + LogReg C=10 | 1.0000 | 0.9965 | [0.9884; 1.0000] | 0.9973 | 1 | 0.6356 | 0.1413 | 0.4690 | 0.7642 | 0.9930 | 0.2994 | 0.5504 |
| Truyền thống (cạnh) | Cạnh Roberts + KNN k=1, Manhattan, ưu tiên điểm gần | 0.9570 | 0.9641 | [0.9437; 0.9824] | 0.9677 | 12 | 0.7594 | 0.6907 | 0.9012 | 0.0850 | 0.7301 | 0.7548 | 0.6535 |
| Truyền thống (HOG) | HOG 64×128 + LogReg C=0.1 | 0.9834 | 0.9899 | [0.9765; 1.0000] | 0.9919 | 3 | 0.1449 | 0.9867 | 0.7755 | 0.4842 | 0.5051 | 0.8047 | 0.6169 |
| Truyền thống (ghép) | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 0.9976 | 1.0000 | [1.0000; 1.0000] | 1.0000 | 0 | 0.4099 | 0.9973 | 0.8562 | 0.1716 | 0.9716 | 0.9587 | 0.7276 |
| CNN | a_lenet | 0.9695 | 0.9583 | [0.9357; 0.9780] | 0.9623 | 14 | 0.7713 | 0.8834 | 0.9298 | 0.9546 | 0.8487 | 0.3890 | 0.7961 |
| CNN | a_vgg16 | 0.9933 | 0.9933 | [0.9826; 1.0000] | 0.9946 | 2 | 0.6875 | 0.9846 | 0.9753 | 0.9815 | 0.8986 | 0.8550 | 0.8971 |


## 6. Số dòng trong summary.csv theo thí nghiệm

| Thí nghiệm | Số cấu hình | Macro-F1 cao nhất (ảnh gốc) | Cấu hình đạt cao nhất |
|---|---|---|---|
| M1 | 24 | 0.9913 | hsv_hist + logreg (5-fold CV (train+val)) |
| M2 | 18 | 0.9913 | hsv_hist + logreg (5-fold CV (train+val)) |
| M3 | 20 | 0.9916 | hsv_hist bins=(16,16,16) + logreg (5-fold CV (train+val)) |
| M4 | 14 | 0.9913 | hsv_hist + logreg (5-fold CV (train+val)) |
| M5 | 8 | 0.9752 | ccv + logreg (5-fold CV (train+val)) |
| M6 | 42 | 0.9913 | hsv_hist+logreg (5-fold CV (train+val)) |
| C1 | 40 | 0.9311 | edge[roberts] + logreg (5-fold CV (train+val)) |
| C2 | 12 | 0.9853 | HOG, chuẩn hóa block L2 + logreg (5-fold CV (train+val)) |
| C3 | 28 | 0.9861 | hog 128x128_c8_b9 + logreg (5-fold CV (train+val)) |
| C4 | 24 | 0.9913 | hsv_hist + logreg (5-fold CV (train+val)) |
| C5 | 18 | 0.9933 | Hist HSV + HOG (chuẩn hóa từng phần rồi ghép) + logreg (5-fold CV (train+val)) |
| P1 | 48 | 0.9772 | moments + knn k=1 (5-fold CV (train+val)) |
| P2 | 26 | 0.9782 | hog + knn k=5 Manhattan / chuẩn hóa none (5-fold CV (train+val)) |
| P3 | 12 | 0.9721 | moments + knn k=5 weights=distance (5-fold CV (train+val)) |
| P5 | 6 | 0.9913 | hsv_hist + logreg (5-fold CV (train+val)) |
| select_traditional | 105 | 0.9964 | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần (5-fold CV (train+val)) |
| CNN | 109 | 0.9933 | a_vgg16_lr1e-3_adam1e-3_b16 (val) |
| N2 | 6 | 0.9879 | a_vgg16 (val) |
| N7 | 10 | 0.9976 | Hist H-S + HOG (ghép, chuẩn hóa từng phần) + logreg (val (học trên train)) |
| N8 | 65 | 1.0000 | Truyền thống: CCV (8 mức, ngưỡng 0.5%) (val (học trên train)) |
| S2 | 15 | 0.9964 | Hist H-S + HOG + LogReg C=100 [truyền thống tốt nhất] | Toàn ảnh (5-fold CV (train+val)) |
| final | 6 | 1.0000 | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần (test) |

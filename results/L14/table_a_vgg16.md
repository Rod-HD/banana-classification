### L14: a_vgg16, seed 42, 43, 44; chọn theo trung bình macro-F1 val 3 seed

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

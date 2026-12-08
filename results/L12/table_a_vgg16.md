### L12: a_vgg16, seed 42, 43, 44; chọn theo trung bình macro-F1 val 3 seed

| Cấu hình | Run | Macro-F1 val | Loss val | Accuracy train | Epoch chọn / tổng | Ghi chú | Seed 43 | Seed 44 | Macro-F1 val TB ± ĐLC (3 seed) | Loss val TB | Macro-F1 test (seed 42) | Macro-F1 test TB ± ĐLC (3 seed, chỉ báo cáo) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Learning rate: 1e-2 | a_vgg16_lr1e-2 | 0.9738 | 0.2307 | 0.9971 | 3 / 11 |  | 0.9815 | 0.9831 | 0.9794 ± 0.0041 | 0.2134 |  |  |
| Learning rate: 1e-3 | a_vgg16_lr1e-3 | 0.9895 | 0.0650 | 1.0000 | 8 / 16 | ĐƯỢC CHỌN | 0.9871 | 0.9930 | 0.9899 ± 0.0024 | 0.1097 | 0.9868 | 0.9867 ± 0.0024 |
| Learning rate: 1e-4 | a_vgg16 | 0.9879 | 0.1016 | 1.0000 | 5 / 13 |  | 0.9930 | 0.9839 | 0.9883 ± 0.0037 | 0.1078 |  |  |
| Learning rate: 1e-5 | a_vgg16_lr1e-5 | 0.9413 | 0.3369 | 1.0000 | 11 / 19 |  | 0.9576 | 0.9579 | 0.9523 ± 0.0078 | 0.2423 |  |  |

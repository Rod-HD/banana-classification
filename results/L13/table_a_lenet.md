### L13: a_lenet, seed 42, 43, 44; chọn theo trung bình macro-F1 val 3 seed

| Cấu hình | Run | Macro-F1 val | Loss val | Accuracy train | Epoch chọn / tổng | Ghi chú | Seed 43 | Seed 44 | Macro-F1 val TB ± ĐLC (3 seed) | Loss val TB | Macro-F1 test (seed 42) | Macro-F1 test TB ± ĐLC (3 seed, chỉ báo cáo) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bộ tối ưu: adam, Learning rate: 1e-3, Lô: 16 | a_lenet_s128_adam1e-3_b16 | 0.9583 | 0.2069 | 1.0000 | 12 / 22 |  | 0.9576 | 0.9445 | 0.9535 ± 0.0063 | 0.2316 |  |  |
| Bộ tối ưu: adam, Learning rate: 1e-3, Lô: 32 | a_lenet_s128 | 0.9625 | 0.1856 | 1.0000 | 17 / 27 |  | 0.9595 | 0.9679 | 0.9633 ± 0.0035 | 0.1700 |  |  |
| Bộ tối ưu: adam, Learning rate: 1e-3, Lô: 64 | a_lenet_s128_adam1e-3_b64 | 0.9550 | 0.1489 | 0.9960 | 10 / 20 |  | 0.9385 | 0.9595 | 0.9510 ± 0.0090 | 0.2036 |  |  |
| Bộ tối ưu: sgd, Learning rate: 1e-2, Lô: 16 | a_lenet_s128_sgd1e-2_b16 | 0.8872 | 0.6748 | 1.0000 | 16 / 26 |  | 0.8942 | 0.9277 | 0.9030 ± 0.0177 | 0.4750 |  |  |
| Bộ tối ưu: sgd, Learning rate: 1e-2, Lô: 32 | a_lenet_s128_sgd1e-2_b32 | 0.9311 | 0.3660 | 1.0000 | 24 / 34 |  | 0.8986 | 0.9168 | 0.9155 ± 0.0133 | 0.4049 |  |  |
| Bộ tối ưu: sgd, Learning rate: 1e-2, Lô: 64 | a_lenet_s128_sgd1e-2_b64 | 0.9295 | 0.4349 | 1.0000 | 19 / 29 |  | 0.8771 | 0.9349 | 0.9138 ± 0.0261 | 0.4376 |  |  |
| Bộ tối ưu: sgd, Learning rate: 1e-3, Lô: 16 | a_lenet_s128_sgd1e-3_b16 | 0.9695 | 0.1168 | 1.0000 | 30 / 40 | ĐƯỢC CHỌN | 0.9654 | 0.9718 | 0.9689 ± 0.0027 | 0.1219 | 0.9583 | 0.9583 ± 0.0005 |
| Bộ tối ưu: sgd, Learning rate: 1e-3, Lô: 32 | a_lenet_s128_sgd1e-3_b32 | 0.9466 | 0.1739 | 0.9682 | 19 / 29 |  | 0.9564 | 0.9456 | 0.9495 ± 0.0049 | 0.1652 |  |  |
| Bộ tối ưu: sgd, Learning rate: 1e-3, Lô: 64 | a_lenet_s128_sgd1e-3_b64 | 0.9299 | 0.2005 | 0.9497 | 25 / 35 |  | 0.9595 | 0.9519 | 0.9471 ± 0.0126 | 0.1569 |  |  |
| Bộ tối ưu: sgd, Learning rate: 1e-4, Lô: 16 | a_lenet_s128_sgd1e-4_b16 | 0.9493 | 0.1401 | 0.9734 | 40 / 50 |  | 0.9603 | 0.9511 | 0.9536 ± 0.0049 | 0.1429 |  |  |
| Bộ tối ưu: sgd, Learning rate: 1e-4, Lô: 32 | a_lenet_s128_sgd1e-4_b32 | 0.9331 | 0.2017 | 0.9532 | 38 / 48 |  | 0.9452 | 0.8909 | 0.9230 ± 0.0233 | 0.2680 |  |  |
| Bộ tối ưu: sgd, Learning rate: 1e-4, Lô: 64 | a_lenet_s128_sgd1e-4_b64 | 0.9254 | 0.2350 | 0.9387 | 60 / 60 |  | 0.1440 | 0.1848 | 0.4180 ± 0.3591 | 0.9882 |  |  |

### L6: số bin histogram × bộ phân lớp, macro-F1 5-fold CV của cấu hình tốt nhất mỗi bộ phân lớp

| Đặc trưng | Số chiều | KNN | LogReg | Tốt nhất | Nguồn |
|---|---|---|---|---|---|
| Hist RGB (16 bin) | 48 | 0.9848 ± 0.0064 (k=1, Manhattan, bình chọn số đông) | 0.9787 ± 0.0121 (C=1) | 0.9848 | L6 |
| Hist RGB (32 bin) | 96 | 0.9854 ± 0.0063 (k=1, Manhattan, bình chọn số đông) | 0.9759 ± 0.0137 (C=1) | 0.9854 | L1 |
| Hist RGB (64 bin) | 192 | 0.9843 ± 0.0048 (k=1, Manhattan, bình chọn số đông) | 0.9765 ± 0.0120 (C=1) | 0.9843 | L6 |
| Hist HSV (4×4×4 bin) | 64 | 0.9838 ± 0.0032 (k=1, Hellinger, bình chọn số đông) | 0.9670 ± 0.0106 (C=10) | 0.9838 | L6 |
| Hist HSV (8×8×8 bin) | 512 | 0.9875 ± 0.0062 (k=1, Hellinger, bình chọn số đông) | 0.9913 ± 0.0051 (C=0.1) | 0.9913 | L1 |
| Hist HSV (16×16×16 bin) | 4096 | 0.9919 ± 0.0046 (k=1, Hellinger, bình chọn số đông) | 0.9927 ± 0.0034 (C=0.1) | 0.9927 | L6 |
| Hist H-S (4×4 bin) | 16 | 0.9662 ± 0.0066 (k=1, Hellinger, bình chọn số đông) | 0.9382 ± 0.0097 (C=100) | 0.9662 | L6 |
| Hist H-S (8×8 bin) | 64 | 0.9861 ± 0.0038 (k=1, Manhattan, bình chọn số đông) | 0.9854 ± 0.0078 (C=1) | 0.9861 | L1 |
| Hist H-S (16×16 bin) | 256 | 0.9896 ± 0.0056 (k=1, Hellinger, bình chọn số đông) | 0.9870 ± 0.0044 (C=0.1) | 0.9896 | L6 |

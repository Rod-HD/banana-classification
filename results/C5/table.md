### C5: Ghép đặc trưng màu và HOG; macro-F1 5-fold

| Đặc trưng | Cách ghép | Số chiều | KNN (k=5) | LogReg |
|---|---|---|---|---|
| Hist HSV (8,8,8) | - | 512 | 0.9645 ± 0.0139 | 0.9913 ± 0.0051 |
| Hist H-S (8,8) | - | 64 | 0.9756 ± 0.0064 | 0.9854 ± 0.0078 |
| HOG 64×128 | - | 3780 | 0.9462 ± 0.0074 | 0.9853 ± 0.0042 |
| Hist HSV + HOG | ghép thẳng, z-score chung | 4292 | 0.9428 ± 0.0078 | 0.9932 ± 0.0033 |
| Hist HSV + HOG | chuẩn hóa từng phần rồi ghép | 4292 | 0.9559 ± 0.0117 | 0.9933 ± 0.0041 |
| Hist H-S + HOG | ghép thẳng, z-score chung | 3844 | 0.9476 ± 0.0093 | 0.9890 ± 0.0029 |
| Hist H-S + HOG | chuẩn hóa từng phần rồi ghép | 3844 | 0.9772 ± 0.0050 | 0.9921 ± 0.0031 |
| Hist HSV + moment + HOG | ghép thẳng, z-score chung | 4301 | 0.9452 ± 0.0079 | 0.9925 ± 0.0031 |
| Hist HSV + moment + HOG | chuẩn hóa từng phần rồi ghép | 4301 | 0.9854 ± 0.0090 | 0.9914 ± 0.0040 |

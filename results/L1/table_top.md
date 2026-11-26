### L1: 15 cấu hình có macro-F1 5-fold CV cao nhất trong 2280 cấu hình (17 cấu hình nằm trong một độ lệch chuẩn của cấu hình đứng đầu)

| Hạng (CV) | Đặc trưng | Bộ phân lớp | Cấu hình | Số chiều | Macro-F1 (5-fold CV) | Accuracy (CV) | Ghi chú |
|---|---|---|---|---|---|---|---|
| 1 | Hist H-S + HOG | LogReg | C=100, chuẩn hóa từng phần | 3844 | 0.9964 ± 0.0031 | 0.9967 | cấu hình đã chốt ở bước 3 |
| 2 | Hist H-S + HOG | Linear SVM | C=1, chuẩn hóa từng phần | 3844 | 0.9964 ± 0.0032 | 0.9967 |  |
| 3 | Hist HSV + HOG | LogReg | C=10, chuẩn hóa từng phần | 4292 | 0.9962 ± 0.0030 | 0.9967 |  |
| 4 | Hist HSV + HOG | LogReg | C=100, chuẩn hóa từng phần | 4292 | 0.9961 ± 0.0029 | 0.9967 |  |
| 5 | Hist H-S + HOG | Linear SVM | C=10, chuẩn hóa từng phần | 3844 | 0.9957 ± 0.0028 | 0.9962 |  |
| 6 | Hist HSV + HOG | Linear SVM | C=1, chuẩn hóa từng phần | 4292 | 0.9956 ± 0.0036 | 0.9962 |  |
| 7 | Hist HSV + HOG | Linear SVM | C=10, chuẩn hóa từng phần | 4292 | 0.9952 ± 0.0032 | 0.9957 |  |
| 8 | Hist H-S + HOG | LogReg | C=10, chuẩn hóa từng phần | 3844 | 0.9950 ± 0.0035 | 0.9957 |  |
| 9 | CCV + HOG | Linear SVM | C=10, chuẩn hóa từng phần | 3908 | 0.9948 ± 0.0022 | 0.9957 |  |
| 10 | CCV + HOG | LogReg | C=100, chuẩn hóa từng phần | 3908 | 0.9944 ± 0.0032 | 0.9952 |  |
| 11 | Hist RGB + HOG | Linear SVM | C=10, chuẩn hóa từng phần | 3876 | 0.9944 ± 0.0023 | 0.9952 |  |
| 12 | Hist HSV + HOG | LogReg | C=0.1, z-score chung | 4292 | 0.9940 ± 0.0031 | 0.9948 |  |
| 13 | Hist RGB + HOG | LogReg | C=100, chuẩn hóa từng phần | 3876 | 0.9935 ± 0.0048 | 0.9943 |  |
| 14 | Hist RGB + HOG | LogReg | C=10, chuẩn hóa từng phần | 3876 | 0.9935 ± 0.0034 | 0.9943 |  |
| 15 | Hist HSV + HOG | Linear SVM | C=0.1, chuẩn hóa từng phần | 4292 | 0.9933 ± 0.0040 | 0.9943 |  |

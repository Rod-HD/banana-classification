### L1: 15 cấu hình có macro-F1 5-fold CV cao nhất trong 1925 cấu hình (9 cấu hình nằm trong một độ lệch chuẩn của cấu hình đứng đầu)

| Hạng (CV) | Đặc trưng | Bộ phân lớp | Cấu hình | Số chiều | Macro-F1 (5-fold CV) | Accuracy (CV) | Ghi chú |
|---|---|---|---|---|---|---|---|
| 1 | Hist H-S + HOG | LogReg | C=100, chuẩn hóa từng phần | 3844 | 0.9964 ± 0.0031 | 0.9967 | cấu hình đã chốt (select_traditional) |
| 2 | Hist HSV + HOG | LogReg | C=10, chuẩn hóa từng phần | 4292 | 0.9962 ± 0.0030 | 0.9967 |  |
| 3 | Hist HSV + HOG | LogReg | C=100, chuẩn hóa từng phần | 4292 | 0.9961 ± 0.0029 | 0.9967 |  |
| 4 | Hist H-S + HOG | LogReg | C=10, chuẩn hóa từng phần | 3844 | 0.9950 ± 0.0035 | 0.9957 |  |
| 5 | CCV + HOG | LogReg | C=100, chuẩn hóa từng phần | 3908 | 0.9944 ± 0.0032 | 0.9952 |  |
| 6 | Hist HSV + HOG | LogReg | C=0.1, z-score chung | 4292 | 0.9940 ± 0.0031 | 0.9948 |  |
| 7 | Hist RGB + HOG | LogReg | C=100, chuẩn hóa từng phần | 3876 | 0.9935 ± 0.0048 | 0.9943 |  |
| 8 | Hist RGB + HOG | LogReg | C=10, chuẩn hóa từng phần | 3876 | 0.9935 ± 0.0034 | 0.9943 |  |
| 9 | Hist HSV + HOG | LogReg | C=1, chuẩn hóa từng phần | 4292 | 0.9933 ± 0.0041 | 0.9943 |  |
| 10 | Hist HSV + HOG | LogReg | C=1, z-score chung | 4292 | 0.9932 ± 0.0033 | 0.9938 |  |
| 11 | Hist HSV + HOG | LogReg | C=10, z-score chung | 4292 | 0.9927 ± 0.0029 | 0.9933 |  |
| 12 | Hist HSV + HOG | LogReg | C=100, z-score chung | 4292 | 0.9927 ± 0.0029 | 0.9933 |  |
| 13 | CCV + HOG | LogReg | C=10, chuẩn hóa từng phần | 3908 | 0.9926 ± 0.0051 | 0.9938 |  |
| 14 | Hist RGB + HOG | KNN | k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần | 3876 | 0.9922 ± 0.0052 | 0.9933 |  |
| 15 | Hist RGB + HOG | KNN | k=1, Manhattan, ưu tiên điểm gần, chuẩn hóa từng phần | 3876 | 0.9922 ± 0.0052 | 0.9933 |  |

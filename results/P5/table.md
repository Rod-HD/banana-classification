### P5: Thời gian huấn luyện và dự đoán (trung bình mỗi fold, đặc trưng đã rút sẵn)

| Đặc trưng | Bộ phân lớp | Huấn luyện 1680 ảnh (ms) | Dự đoán 420 ảnh (ms) | Dự đoán (ms/ảnh) | Macro-F1 |
|---|---|---|---|---|---|
| Moment màu (9 chiều) | KNN (k=5) | 2.2 | 21.2 | 0.0505 | 0.9716 ± 0.0084 |
| Moment màu (9 chiều) | Logistic Regression | 29.9 | 0.6 | 0.0013 | 0.9079 ± 0.0093 |
| Hist HSV (512 chiều) | KNN (k=5) | 12.5 | 30.1 | 0.0716 | 0.9645 ± 0.0139 |
| Hist HSV (512 chiều) | Logistic Regression | 198.0 | 1.7 | 0.0041 | 0.9913 ± 0.0051 |
| HOG 64×128 (3780 chiều) | KNN (k=5) | 82.4 | 116.1 | 0.2764 | 0.9462 ± 0.0074 |
| HOG 64×128 (3780 chiều) | Logistic Regression | 523.9 | 6.3 | 0.0151 | 0.9853 ± 0.0042 |

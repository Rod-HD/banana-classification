### Chốt cấu hình truyền thống: cấu hình tốt nhất của mỗi bộ phân lớp trên từng đặc trưng (5-fold CV)

| Họ | Đặc trưng | Cấu hình tốt nhất của bộ phân lớp | Số chiều | Macro-F1 | Accuracy | Huấn luyện (s) | Dự đoán (ms/ảnh) |
|---|---|---|---|---|---|---|---|
| màu | Hist HSV (8,8,8) | KNN k=1, Hellinger, ưu tiên điểm gần | 512 | 0.9875 ± 0.0062 | 0.9890 ± 0.0058 | 0.00 | 0.070 |
| màu | Hist HSV (8,8,8) | LogReg C=0.1 | 512 | 0.9913 ± 0.0051 | 0.9924 ± 0.0046 | 0.10 | 0.004 |
| màu | Hist H-S (8,8) | KNN k=1, Manhattan, ưu tiên điểm gần | 64 | 0.9861 ± 0.0038 | 0.9862 ± 0.0038 | 0.00 | 0.044 |
| màu | Hist H-S (8,8) | LogReg C=1 | 64 | 0.9854 ± 0.0078 | 0.9857 ± 0.0072 | 0.06 | 0.002 |
| màu | Moment màu | KNN k=1, Manhattan, ưu tiên điểm gần | 9 | 0.9785 ± 0.0036 | 0.9814 ± 0.0028 | 0.00 | 0.040 |
| màu | Moment màu | LogReg C=10 | 9 | 0.9100 ± 0.0107 | 0.9257 ± 0.0084 | 0.08 | 0.001 |
| cạnh | Cạnh Roberts | KNN k=1, Manhattan, ưu tiên điểm gần | 512 | 0.9550 ± 0.0147 | 0.9590 ± 0.0129 | 0.01 | 0.160 |
| cạnh | Cạnh Roberts | LogReg C=1 | 512 | 0.9315 ± 0.0084 | 0.9400 ± 0.0073 | 0.49 | 0.005 |
| cạnh | Cạnh Sobel | KNN k=1, Manhattan, ưu tiên điểm gần | 512 | 0.9524 ± 0.0138 | 0.9562 ± 0.0121 | 0.01 | 0.153 |
| cạnh | Cạnh Sobel | LogReg C=0.1 | 512 | 0.8925 ± 0.0137 | 0.8995 ± 0.0111 | 0.50 | 0.004 |
| HOG | HOG 64×128 | KNN k=1, Manhattan, ưu tiên điểm gần | 3780 | 0.9831 ± 0.0040 | 0.9838 ± 0.0028 | 0.07 | 1.025 |
| HOG | HOG 64×128 | LogReg C=0.1 | 3780 | 0.9861 ± 0.0069 | 0.9886 ± 0.0055 | 0.81 | 0.016 |
| ghép | Hist HSV + HOG | KNN k=1, Manhattan, ưu tiên điểm gần, chuẩn hóa từng phần | 4292 | 0.9890 ± 0.0027 | 0.9890 ± 0.0024 | 0.09 | 1.079 |
| ghép | Hist HSV + HOG | LogReg C=10, chuẩn hóa từng phần | 4292 | 0.9962 ± 0.0030 | 0.9967 ± 0.0024 | 1.67 | 0.023 |
| ghép | Hist H-S + HOG | KNN k=1, Manhattan, ưu tiên điểm gần, chuẩn hóa từng phần | 3844 | 0.9898 ± 0.0032 | 0.9900 ± 0.0028 | 0.08 | 0.973 |
| ghép | Hist H-S + HOG | LogReg C=100, chuẩn hóa từng phần | 3844 | 0.9964 ± 0.0031 | 0.9967 ± 0.0029 | 0.43 | 0.021 |

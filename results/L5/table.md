### L5: vùng ảnh đưa vào rút đặc trưng; chọn theo 5-fold CV, test gốc và test nền hoán đổi chỉ chấm cho cấu hình được chọn

| Vùng ảnh | Cấu hình tốt nhất (theo CV) | Macro-F1 5-fold CV | Macro-F1 test gốc | Macro-F1 test nền hoán đổi |
|---|---|---|---|---|
| Toàn ảnh | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 0.9964 ± 0.0031 | 1.0000 | 0.4099 |
| Nền phẳng | Hist HSV + KNN k=1, Hellinger, bình chọn số đông | 0.9928 ± 0.0029 | 0.9906 | 0.9217 |
| Cắt theo khung bao, giữ nền | Hist HSV + KNN k=1, Hellinger, bình chọn số đông | 0.9904 ± 0.0052 | 0.9864 | 0.1757 |
| Nền phẳng + cắt | Hist HSV + KNN k=1, Hellinger, bình chọn số đông | 0.9945 ± 0.0016 | 0.9931 | 0.9208 |

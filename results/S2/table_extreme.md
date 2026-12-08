### S2: Hai phép thử cực đoan: chỉ màu nền, chỉ kích thước/hình bóng

| Đặc trưng + bộ phân lớp | Số chiều | Macro-F1 | Accuracy |
|---|---|---|---|
| Màu Lab trung bình của nền (3 số) + KNN k=5 | 3 | 0.9375 ± 0.0112 | 0.9476 ± 0.0110 |
| Màu Lab trung bình của nền (3 số) + LogReg | 3 | 0.6180 ± 0.0271 | 0.6933 ± 0.0181 |
| Tỉ lệ diện tích quả chuối trong ảnh (1 số) + KNN k=5 | 1 | 0.6189 ± 0.0220 | 0.6419 ± 0.0162 |
| HOG của mask nhị phân (chỉ hình bóng) + LogReg C=0.1 | 3780 | 0.8577 ± 0.0170 | 0.8619 ± 0.0144 |

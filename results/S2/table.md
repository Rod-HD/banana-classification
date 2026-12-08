### S2: Đặc trưng rút trên toàn ảnh, chỉ vùng chuối, chỉ vùng nền; macro-F1 5-fold (train+val)

| Đặc trưng + bộ phân lớp | Phiên bản ảnh | Macro-F1 | Accuracy |
|---|---|---|---|
| Hist HSV (8,8,8) + LogReg C=0.1 [màu] | Toàn ảnh | 0.9913 ± 0.0051 | 0.9924 ± 0.0046 |
| HOG 64×128 + LogReg C=0.1 | Toàn ảnh | 0.9861 ± 0.0069 | 0.9886 ± 0.0055 |
| Hist H-S + HOG + LogReg C=100 [truyền thống tốt nhất] | Toàn ảnh | 0.9964 ± 0.0031 | 0.9967 ± 0.0029 |
| Hist HSV (8,8,8) + LogReg C=0.1 [màu] | Chỉ vùng chuối | 0.9639 ± 0.0102 | 0.9671 ± 0.0084 |
| HOG 64×128 + LogReg C=0.1 | Chỉ vùng chuối | 0.8844 ± 0.0090 | 0.8881 ± 0.0087 |
| Hist H-S + HOG + LogReg C=100 [truyền thống tốt nhất] | Chỉ vùng chuối | 0.9584 ± 0.0054 | 0.9610 ± 0.0049 |
| Hist HSV (8,8,8) + LogReg C=0.1 [màu] | Chỉ vùng nền | 0.9335 ± 0.0077 | 0.9433 ± 0.0076 |
| HOG 64×128 + LogReg C=0.1 | Chỉ vùng nền | 0.9797 ± 0.0086 | 0.9829 ± 0.0076 |
| Hist H-S + HOG + LogReg C=100 [truyền thống tốt nhất] | Chỉ vùng nền | 0.9862 ± 0.0050 | 0.9881 ± 0.0050 |

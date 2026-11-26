### Cấu hình truyền thống đã chốt

| Vai trò | Cấu hình | Macro-F1 (5-fold) | Accuracy |
|---|---|---|---|
| trad_color | Hist HSV (8,8,8) + LogReg C=0.1 | 0.9913 ± 0.0051 | 0.9924 |
| trad_edge | Cạnh Roberts + KNN k=1, Manhattan, ưu tiên điểm gần | 0.9550 ± 0.0147 | 0.9590 |
| trad_hog | HOG 64×128 + LogReg C=0.1 | 0.9861 ± 0.0069 | 0.9886 |
| trad_fusion | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 0.9964 ± 0.0031 | 0.9967 |

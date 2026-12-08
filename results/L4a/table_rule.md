### L4a: quy tắc ghi trước khi chạy: chỉ thay cấu hình đã chốt khi cấu hình mới hơn nó quá một độ lệch chuẩn CV

| Mô hình | Cấu hình đã chốt | CV đã chốt | Cấu hình mới tốt nhất | CV mới | Chênh (mới - đã chốt) | Quyết định |
|---|---|---|---|---|---|---|
| trad_color | Hist HSV (8,8,8) + LogReg C=0.1 | 0.9913 ± 0.0051 | Hist HSV + LogReg C=1000 | 0.9886 ± 0.0050 | -0.0027 | giữ (chưa đủ cơ sở phân biệt) |
| trad_edge | Cạnh Roberts + KNN k=1, Manhattan, ưu tiên điểm gần | 0.9550 ± 0.0147 | Cạnh Roberts + LogReg C=1000 | 0.9216 ± 0.0059 | -0.0335 | giữ (kém hơn quá 1 ĐLC) |
| trad_hog | HOG 64×128 + LogReg C=0.1 | 0.9861 ± 0.0069 | HOG + LogReg C=1000 | 0.9857 ± 0.0041 | -0.0004 | giữ (chưa đủ cơ sở phân biệt) |
| trad_fusion | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 0.9964 ± 0.0031 | Hist H-S + HOG + LogReg C=10000, chuẩn hóa từng phần | 0.9951 ± 0.0028 | -0.0013 | giữ (chưa đủ cơ sở phân biệt) |

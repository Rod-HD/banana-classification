### L5: quy tắc ghi trước khi chạy: chỉ thay cấu hình đã chốt khi cấu hình mới hơn nó quá một độ lệch chuẩn CV

| Mô hình | Cấu hình đã chốt | CV đã chốt | Cấu hình mới tốt nhất | CV mới | Chênh (mới - đã chốt) | Quyết định |
|---|---|---|---|---|---|---|
| trad_fusion | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 0.9964 ± 0.0031 | Hist HSV [bg] + KNN k=1, Hellinger, bình chọn số đông | 0.9928 ± 0.0029 | -0.0036 | giữ (kém hơn quá 1 ĐLC) |
| trad_fusion | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 0.9964 ± 0.0031 | Hist HSV [crop] + KNN k=1, Hellinger, bình chọn số đông | 0.9904 ± 0.0052 | -0.0060 | giữ (kém hơn quá 1 ĐLC) |
| trad_fusion | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 0.9964 ± 0.0031 | Hist HSV [bg+crop] + KNN k=1, Hellinger, bình chọn số đông | 0.9945 ± 0.0016 | -0.0019 | giữ (chưa đủ cơ sở phân biệt) |

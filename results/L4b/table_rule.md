### L4b: quy tắc ghi trước khi chạy: chỉ thay cấu hình đã chốt khi cấu hình mới hơn nó quá một độ lệch chuẩn CV

| Mô hình | Cấu hình đã chốt | CV đã chốt | Cấu hình mới tốt nhất | CV mới | Chênh (mới - đã chốt) | Quyết định |
|---|---|---|---|---|---|---|
| trad_fusion | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 0.9964 ± 0.0031 | Hist HSV + Cạnh Laplacian + HOG + LogReg C=100, chuẩn hóa từng phần | 0.9963 ± 0.0023 | -0.0002 | giữ (chưa đủ cơ sở phân biệt) |

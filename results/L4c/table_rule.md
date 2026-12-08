### L4c: quy tắc ghi trước khi chạy: chỉ thay cấu hình đã chốt khi cấu hình mới hơn nó quá một độ lệch chuẩn CV

| Mô hình | Cấu hình đã chốt | CV đã chốt | Cấu hình mới tốt nhất | CV mới | Chênh (mới - đã chốt) | Quyết định |
|---|---|---|---|---|---|---|
| trad_hog | HOG 64×128 + LogReg C=0.1 | 0.9861 ± 0.0069 | HOG 128×128, cell 8, 12 bin + LogReg C=0.01 | 0.9871 ± 0.0045 | +0.0009 | giữ (chưa đủ cơ sở phân biệt) |

### L10: quy tắc ghi trước khi chạy: chỉ thay cấu hình đã chốt khi cấu hình mới hơn nó quá một độ lệch chuẩn CV

| Mô hình | Cấu hình đã chốt | CV đã chốt | Cấu hình mới tốt nhất | CV mới | Chênh (mới - đã chốt) | Quyết định |
|---|---|---|---|---|---|---|
| trad_color | Hist HSV (8,8,8) + LogReg C=0.1 | 0.9913 ± 0.0051 | CCV (8 mức, ngưỡng 0.5%) + LogReg C=10 | 0.9967 ± 0.0020 | +0.0054 | thay |
| trad_fusion | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 0.9964 ± 0.0031 | CCV (8 mức, ngưỡng 0.5%) + HOG + LogReg C=100, chuẩn hóa từng phần | 0.9938 ± 0.0028 | -0.0026 | giữ (chưa đủ cơ sở phân biệt) |

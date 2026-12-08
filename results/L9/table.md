### L9: embedding ImageNet đóng băng × lưới bộ phân lớp của L1, macro-F1 5-fold CV (train+val); test chỉ chấm cho cấu hình chọn theo CV

| Embedding | Số chiều | KNN | LogReg | Tốt nhất | Chọn theo CV | Macro-F1 test (cấu hình chọn theo CV) |
|---|---|---|---|---|---|---|
| VGG16 ImageNet, trung bình 7×7 (512 chiều) | 512 | 0.9840 ± 0.0088 (k=1, Euclidean trên vector đơn vị, bình chọn số đông) | 0.9928 ± 0.0012 (C=1) | 0.9928 | LogReg C=1 | 0.9965 |

### D2: thêm các ảnh chỉ có ở Version 1 vào phần huấn luyện (macro-F1; đánh giá trên cùng fold giữ lại và cùng tập test của Version 2)

| Cấu hình | CV, Version 2 | CV, thêm 41 ảnh của Version 1 vào phần huấn luyện | Chênh CV | Test, Version 2 | Test, thêm ảnh Version 1 |
|---|---|---|---|---|---|
| Hist HSV (8,8,8) + LogReg C=0.1 | 0.9913 ± 0.0051 | 0.9918 ± 0.0067 | +0.0005 | 0.9941 (2 ảnh sai) | 0.9941 (2 ảnh sai) |
| Cạnh Roberts + KNN k=1, Manhattan, ưu tiên điểm gần | 0.9550 ± 0.0147 | 0.9547 ± 0.0157 | -0.0003 | 0.9641 (12 ảnh sai) | 0.9641 (12 ảnh sai) |
| HOG 64×128 + LogReg C=0.1 | 0.9861 ± 0.0069 | 0.9842 ± 0.0063 | -0.0019 | 0.9899 (3 ảnh sai) | 0.9899 (3 ảnh sai) |
| Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 0.9964 ± 0.0031 | 0.9964 ± 0.0036 | -0.0000 | 1.0000 (0 ảnh sai) | 0.9976 (1 ảnh sai) |

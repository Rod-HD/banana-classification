### S2: Chỉ dùng 4 góc ảnh 64×64 (không cần mask; trung bình 2.5% điểm ảnh ở góc thuộc vùng chuối đã nới rộng)

| Đặc trưng + bộ phân lớp | Số chiều | Macro-F1 | Accuracy |
|---|---|---|---|
| HOG của 4 góc ảnh (128×128) + LogReg C=0.1 | 8100 | 0.9679 ± 0.0084 | 0.9733 ± 0.0070 |
| Hist HSV (8,8,8) của 4 góc ảnh + LogReg C=0.1 | 512 | 0.9395 ± 0.0086 | 0.9481 ± 0.0079 |

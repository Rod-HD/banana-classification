### P4: Brute Force, K-D Tree, Ball Tree (k=5, 1680 ảnh tham chiếu, 420 ảnh truy vấn, 1 luồng, trung vị 3 lần)

| Đặc trưng | brute: dựng (ms) | brute: dự đoán 420 ảnh (ms) | kd_tree: dựng (ms) | kd_tree: dự đoán 420 ảnh (ms) | kd_tree: kết quả trùng brute | ball_tree: dựng (ms) | ball_tree: dự đoán 420 ảnh (ms) | ball_tree: kết quả trùng brute |
|---|---|---|---|---|---|---|---|---|
| Moment màu (9 chiều) | 0.8 | 2.3 | 1.6 | 3.4 | có | 1.0 | 3.8 | có |
| Hist HSV (512 chiều) | 3.1 | 17.1 | 22.0 | 224.5 | có | 17.5 | 177.8 | có |
| HOG 64×128 (3780 chiều) | 6.1 | 76.2 | 198.2 | 2318.0 | có | 161.6 | 1922.9 | có |

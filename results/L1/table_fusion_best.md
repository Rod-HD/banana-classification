### L1: hai cách ghép, mỗi cách lấy cấu hình tốt nhất của nó trên từng cặp đặc trưng (macro-F1 5-fold CV trung bình trên 30 cặp; các cột sau đếm số cặp)

| Bộ phân lớp | z-score chung | Chuẩn hóa từng phần | Chênh trung bình | Từng phần tốt hơn / bằng / kém hơn | Hơn quá một độ lệch chuẩn | Kém quá một độ lệch chuẩn | C hoặc k hay gặp nhất, z-score chung | C hoặc k hay gặp nhất, từng phần |
|---|---|---|---|---|---|---|---|---|
| KNN | 0.9672 | 0.9767 | +0.0095 | 26 / 4 / 0 | 17 | 0 | k=1 (27/30) | k=1 (26/30) |
| LogReg | 0.9714 | 0.9776 | +0.0062 | 26 / 0 / 4 | 10 | 0 | C=0.1 (16/30) | C=100 (23/30) |
| Linear SVM | 0.9680 | 0.9762 | +0.0081 | 28 / 0 / 2 | 14 | 0 | C=0.01 (16/30) | C=10 (19/30) |

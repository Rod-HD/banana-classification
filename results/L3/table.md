### L3: chọn cấu hình theo 5-fold CV hay theo tập test (macro-F1)

| Nhóm | Số cấu hình | Chọn theo CV | CV của nó | Test của nó | Chọn theo test | CV | Test | Mức lạc quan (test chọn theo test - test chọn theo CV) | Số cấu hình có test cao hơn cấu hình chọn theo CV | Tương quan hạng CV và test (Spearman) |
|---|---|---|---|---|---|---|---|---|---|---|
| màu | 240 | Hist HSV + LogReg C=0.1 | 0.9913 | 0.9941 | Hist H-S + KNN k=1, Euclidean, bình chọn số đông | 0.9835 | 0.9976 | +0.0035 | 6 | 0.7580 |
| cạnh | 140 | Cạnh Roberts + KNN k=1, Manhattan, bình chọn số đông | 0.9550 | 0.9641 | Cạnh Laplacian + KNN k=1, Manhattan, bình chọn số đông | 0.9406 | 0.9731 | +0.0090 | 7 | 0.9511 |
| HOG | 45 | HOG + LogReg C=0.1 | 0.9861 | 0.9899 | HOG + LogReg C=0.01 | 0.9841 | 0.9933 | +0.0035 | 1 | 0.8639 |
| ghép | 1500 | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 0.9964 | 1.0000 | Hist RGB + HOG + LogReg C=10, chuẩn hóa từng phần | 0.9935 | 1.0000 | +0.0000 | 0 | 0.9260 |
| tất cả | 1925 | Hist H-S + HOG + LogReg C=100, chuẩn hóa từng phần | 0.9964 | 1.0000 | Hist RGB + HOG + LogReg C=10, chuẩn hóa từng phần | 0.9935 | 1.0000 | +0.0000 | 0 | 0.9205 |

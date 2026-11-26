### L1: KNN theo cách chuẩn hóa và độ đo trên từng đặc trưng đơn, macro-F1 5-fold CV tốt nhất trên mọi k và cách bình chọn

| Đặc trưng | z-score, Euclidean | z-score, Manhattan | Vector đơn vị, Euclidean | Hellinger |
|---|---|---|---|---|
| Hist RGB | 0.9806 | 0.9854 | 0.9636 | 0.9813 |
| Hist HSV | 0.9753 | 0.9822 | 0.9501 | 0.9875 |
| Hist H-S | 0.9835 | 0.9861 | 0.9567 | 0.9847 |
| Moment màu | 0.9772 | 0.9785 | 0.9757 | - |
| Màu chủ đạo | 0.9601 | 0.9599 | 0.9601 | - |
| CCV | 0.9579 | 0.9674 | 0.9539 | - |
| Cạnh Roberts | 0.9116 | 0.9550 | 0.8498 | - |
| Cạnh Prewitt | 0.9026 | 0.9527 | 0.8438 | - |
| Cạnh Sobel | 0.9023 | 0.9524 | 0.8439 | - |
| Cạnh Laplacian | 0.8904 | 0.9406 | 0.8764 | - |
| HOG | 0.9665 | 0.9831 | 0.9731 | 0.9711 |

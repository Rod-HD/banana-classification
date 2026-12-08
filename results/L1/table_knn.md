### L1: KNN trên từng đặc trưng đơn, macro-F1 5-fold CV tốt nhất theo k (mỗi đặc trưng 30 hoặc 40 cấu hình KNN)

| Đặc trưng | k=1 | k=3 | k=5 | k=7 | k=9 | Cấu hình tốt nhất | Accuracy | Macro-F1 |
|---|---|---|---|---|---|---|---|---|
| Hist RGB | 0.9854 | 0.9811 | 0.9763 | 0.9748 | 0.9690 | k=1, Manhattan, bình chọn số đông | 0.9867 | 0.9854 ± 0.0063 |
| Hist HSV | 0.9875 | 0.9803 | 0.9765 | 0.9719 | 0.9703 | k=1, Hellinger, bình chọn số đông | 0.9890 | 0.9875 ± 0.0062 |
| Hist H-S | 0.9861 | 0.9813 | 0.9803 | 0.9784 | 0.9745 | k=1, Manhattan, bình chọn số đông | 0.9862 | 0.9861 ± 0.0038 |
| Moment màu | 0.9785 | 0.9775 | 0.9755 | 0.9726 | 0.9714 | k=1, Manhattan, bình chọn số đông | 0.9814 | 0.9785 ± 0.0036 |
| Màu chủ đạo | 0.9601 | 0.9576 | 0.9538 | 0.9491 | 0.9486 | k=1, Euclidean, bình chọn số đông | 0.9624 | 0.9601 ± 0.0076 |
| CCV | 0.9674 | 0.9609 | 0.9552 | 0.9553 | 0.9442 | k=1, Manhattan, bình chọn số đông | 0.9714 | 0.9674 ± 0.0145 |
| Cạnh Roberts | 0.9550 | 0.9499 | 0.9464 | 0.9398 | 0.9340 | k=1, Manhattan, bình chọn số đông | 0.9590 | 0.9550 ± 0.0147 |
| Cạnh Prewitt | 0.9527 | 0.9448 | 0.9389 | 0.9331 | 0.9292 | k=1, Manhattan, bình chọn số đông | 0.9562 | 0.9527 ± 0.0125 |
| Cạnh Sobel | 0.9524 | 0.9446 | 0.9403 | 0.9343 | 0.9299 | k=1, Manhattan, bình chọn số đông | 0.9562 | 0.9524 ± 0.0138 |
| Cạnh Laplacian | 0.9406 | 0.9373 | 0.9355 | 0.9328 | 0.9248 | k=1, Manhattan, bình chọn số đông | 0.9462 | 0.9406 ± 0.0135 |
| HOG | 0.9831 | 0.9818 | 0.9770 | 0.9714 | 0.9671 | k=1, Manhattan, bình chọn số đông | 0.9838 | 0.9831 ± 0.0040 |

### L1: mọi bộ đặc trưng × mọi bộ phân lớp, macro-F1 5-fold CV của cấu hình tốt nhất (2280 cấu hình, 41 bộ đặc trưng)

| Họ | Đặc trưng | Số chiều | Số cấu hình | KNN | Cấu hình KNN tốt nhất | LogReg | Cấu hình LogReg tốt nhất | Linear SVM | Cấu hình Linear SVM tốt nhất | Tốt nhất |
|---|---|---|---|---|---|---|---|---|---|---|
| ghép | Hist H-S + HOG | 3844 | 60 | 0.9898 ± 0.0032 | k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần | 0.9964 ± 0.0031 | C=100, chuẩn hóa từng phần | 0.9964 ± 0.0032 | C=1, chuẩn hóa từng phần | 0.9964 |
| ghép | Hist HSV + HOG | 4292 | 60 | 0.9890 ± 0.0027 | k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần | 0.9962 ± 0.0030 | C=10, chuẩn hóa từng phần | 0.9956 ± 0.0036 | C=1, chuẩn hóa từng phần | 0.9962 |
| ghép | CCV + HOG | 3908 | 60 | 0.9844 ± 0.0030 | k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần | 0.9944 ± 0.0032 | C=100, chuẩn hóa từng phần | 0.9948 ± 0.0022 | C=10, chuẩn hóa từng phần | 0.9948 |
| ghép | Hist RGB + HOG | 3876 | 60 | 0.9922 ± 0.0052 | k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần | 0.9935 ± 0.0048 | C=100, chuẩn hóa từng phần | 0.9944 ± 0.0023 | C=10, chuẩn hóa từng phần | 0.9944 |
| màu | Hist HSV | 512 | 50 | 0.9875 ± 0.0062 | k=1, Hellinger, bình chọn số đông | 0.9913 ± 0.0051 | C=0.1 | 0.9903 ± 0.0043 | C=0.1 | 0.9913 |
| ghép | Hist HSV + Cạnh Roberts | 1024 | 60 | 0.9753 ± 0.0075 | k=1, Manhattan, bình chọn số đông, z-score chung | 0.9899 ± 0.0042 | C=10, z-score chung | 0.9907 ± 0.0027 | C=10, chuẩn hóa từng phần | 0.9907 |
| ghép | Hist HSV + Cạnh Sobel | 1024 | 60 | 0.9724 ± 0.0077 | k=1, Manhattan, bình chọn số đông, z-score chung | 0.9883 ± 0.0046 | C=1, z-score chung | 0.9904 ± 0.0028 | C=10, chuẩn hóa từng phần | 0.9904 |
| ghép | Moment màu + HOG | 3789 | 60 | 0.9879 ± 0.0060 | k=1, Euclidean, bình chọn số đông, chuẩn hóa từng phần | 0.9874 ± 0.0048 | C=100, chuẩn hóa từng phần | 0.9903 ± 0.0058 | C=10, chuẩn hóa từng phần | 0.9903 |
| ghép | Hist HSV + Cạnh Laplacian | 1024 | 60 | 0.9700 ± 0.0086 | k=1, Manhattan, bình chọn số đông, z-score chung | 0.9891 ± 0.0065 | C=1, z-score chung | 0.9901 ± 0.0058 | C=10, chuẩn hóa từng phần | 0.9901 |
| ghép | Hist HSV + Cạnh Prewitt | 1024 | 60 | 0.9719 ± 0.0071 | k=1, Manhattan, bình chọn số đông, z-score chung | 0.9888 ± 0.0041 | C=10, z-score chung | 0.9897 ± 0.0019 | C=0.1, z-score chung | 0.9897 |
| ghép | Màu chủ đạo + HOG | 3792 | 60 | 0.9853 ± 0.0054 | k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần | 0.9884 ± 0.0050 | C=100, chuẩn hóa từng phần | 0.9892 ± 0.0078 | C=10, chuẩn hóa từng phần | 0.9892 |
| ghép | Hist H-S + Cạnh Roberts | 576 | 60 | 0.9795 ± 0.0037 | k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần | 0.9878 ± 0.0033 | C=100, chuẩn hóa từng phần | 0.9846 ± 0.0030 | C=1, chuẩn hóa từng phần | 0.9878 |
| ghép | Hist H-S + Cạnh Sobel | 576 | 60 | 0.9791 ± 0.0027 | k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần | 0.9878 ± 0.0035 | C=100, chuẩn hóa từng phần | 0.9835 ± 0.0050 | C=1, chuẩn hóa từng phần | 0.9878 |
| ghép | Hist H-S + Cạnh Prewitt | 576 | 60 | 0.9791 ± 0.0016 | k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần | 0.9876 ± 0.0035 | C=100, chuẩn hóa từng phần | 0.9835 ± 0.0050 | C=1, chuẩn hóa từng phần | 0.9876 |
| ghép | Hist H-S + Cạnh Laplacian | 576 | 60 | 0.9711 ± 0.0040 | k=1, Euclidean, bình chọn số đông, chuẩn hóa từng phần | 0.9869 ± 0.0062 | C=100, chuẩn hóa từng phần | 0.9820 ± 0.0055 | C=10, chuẩn hóa từng phần | 0.9869 |
| màu | Hist H-S | 64 | 50 | 0.9861 ± 0.0038 | k=1, Manhattan, bình chọn số đông | 0.9854 ± 0.0078 | C=1 | 0.9733 ± 0.0039 | C=0.1 | 0.9861 |
| HOG | HOG | 3780 | 50 | 0.9831 ± 0.0040 | k=1, Manhattan, bình chọn số đông | 0.9861 ± 0.0069 | C=0.1 | 0.9827 ± 0.0027 | C=0.001 | 0.9861 |
| màu | Hist RGB | 96 | 50 | 0.9854 ± 0.0063 | k=1, Manhattan, bình chọn số đông | 0.9759 ± 0.0137 | C=1 | 0.9739 ± 0.0130 | C=0.1 | 0.9854 |
| ghép | Hist RGB + Cạnh Roberts | 608 | 60 | 0.9830 ± 0.0099 | k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần | 0.9803 ± 0.0098 | C=100, chuẩn hóa từng phần | 0.9792 ± 0.0064 | C=10, chuẩn hóa từng phần | 0.9830 |
| ghép | Hist RGB + Cạnh Sobel | 608 | 60 | 0.9823 ± 0.0094 | k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần | 0.9768 ± 0.0115 | C=100, chuẩn hóa từng phần | 0.9757 ± 0.0066 | C=10, chuẩn hóa từng phần | 0.9823 |
| ghép | Hist RGB + Cạnh Prewitt | 608 | 60 | 0.9809 ± 0.0103 | k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần | 0.9757 ± 0.0102 | C=100, chuẩn hóa từng phần | 0.9749 ± 0.0075 | C=10, chuẩn hóa từng phần | 0.9809 |
| ghép | CCV + Cạnh Roberts | 640 | 60 | 0.9698 ± 0.0107 | k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần | 0.9773 ± 0.0079 | C=100, chuẩn hóa từng phần | 0.9793 ± 0.0075 | C=0.01, z-score chung | 0.9793 |
| ghép | Hist RGB + Cạnh Laplacian | 608 | 60 | 0.9789 ± 0.0092 | k=3, Manhattan, ưu tiên điểm gần, chuẩn hóa từng phần | 0.9791 ± 0.0126 | C=100, chuẩn hóa từng phần | 0.9782 ± 0.0072 | C=10, chuẩn hóa từng phần | 0.9791 |
| màu | Moment màu | 9 | 40 | 0.9785 ± 0.0036 | k=1, Manhattan, bình chọn số đông | 0.9108 ± 0.0102 | C=100 | 0.8765 ± 0.0095 | C=10 | 0.9785 |
| ghép | Moment màu + Cạnh Roberts | 521 | 60 | 0.9774 ± 0.0039 | k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần | 0.9667 ± 0.0101 | C=10, chuẩn hóa từng phần | 0.9648 ± 0.0073 | C=1, chuẩn hóa từng phần | 0.9774 |
| ghép | CCV + Cạnh Laplacian | 640 | 60 | 0.9631 ± 0.0095 | k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần | 0.9772 ± 0.0102 | C=100, chuẩn hóa từng phần | 0.9728 ± 0.0088 | C=10, chuẩn hóa từng phần | 0.9772 |
| ghép | Moment màu + Cạnh Laplacian | 521 | 60 | 0.9763 ± 0.0065 | k=1, Euclidean, bình chọn số đông, chuẩn hóa từng phần | 0.9571 ± 0.0074 | C=10, chuẩn hóa từng phần | 0.9610 ± 0.0084 | C=10, chuẩn hóa từng phần | 0.9763 |
| ghép | Moment màu + Cạnh Prewitt | 521 | 60 | 0.9761 ± 0.0034 | k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần | 0.9598 ± 0.0110 | C=1, chuẩn hóa từng phần | 0.9565 ± 0.0097 | C=1, chuẩn hóa từng phần | 0.9761 |
| ghép | Moment màu + Cạnh Sobel | 521 | 60 | 0.9761 ± 0.0034 | k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần | 0.9604 ± 0.0111 | C=1, chuẩn hóa từng phần | 0.9565 ± 0.0097 | C=1, chuẩn hóa từng phần | 0.9761 |
| màu | CCV | 128 | 40 | 0.9674 ± 0.0145 | k=1, Manhattan, bình chọn số đông | 0.9752 ± 0.0058 | C=1 | 0.9667 ± 0.0100 | C=0.1 | 0.9752 |
| ghép | CCV + Cạnh Sobel | 640 | 60 | 0.9652 ± 0.0093 | k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần | 0.9752 ± 0.0073 | C=100, chuẩn hóa từng phần | 0.9703 ± 0.0084 | C=10, chuẩn hóa từng phần | 0.9752 |
| ghép | Màu chủ đạo + Cạnh Roberts | 524 | 60 | 0.9744 ± 0.0089 | k=3, Manhattan, ưu tiên điểm gần, chuẩn hóa từng phần | 0.9592 ± 0.0080 | C=100, chuẩn hóa từng phần | 0.9562 ± 0.0073 | C=10, chuẩn hóa từng phần | 0.9744 |
| ghép | CCV + Cạnh Prewitt | 640 | 60 | 0.9645 ± 0.0084 | k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần | 0.9737 ± 0.0071 | C=100, chuẩn hóa từng phần | 0.9699 ± 0.0082 | C=10, chuẩn hóa từng phần | 0.9737 |
| ghép | Màu chủ đạo + Cạnh Prewitt | 524 | 60 | 0.9712 ± 0.0093 | k=3, Manhattan, ưu tiên điểm gần, chuẩn hóa từng phần | 0.9499 ± 0.0111 | C=100, chuẩn hóa từng phần | 0.9415 ± 0.0116 | C=1, chuẩn hóa từng phần | 0.9712 |
| ghép | Màu chủ đạo + Cạnh Sobel | 524 | 60 | 0.9711 ± 0.0082 | k=3, Manhattan, ưu tiên điểm gần, chuẩn hóa từng phần | 0.9493 ± 0.0115 | C=100, chuẩn hóa từng phần | 0.9415 ± 0.0116 | C=1, chuẩn hóa từng phần | 0.9711 |
| ghép | Màu chủ đạo + Cạnh Laplacian | 524 | 60 | 0.9647 ± 0.0113 | k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần | 0.9562 ± 0.0064 | C=100, chuẩn hóa từng phần | 0.9548 ± 0.0105 | C=10, chuẩn hóa từng phần | 0.9647 |
| màu | Màu chủ đạo | 12 | 40 | 0.9601 ± 0.0076 | k=1, Euclidean, bình chọn số đông | 0.9090 ± 0.0061 | C=100 | 0.8689 ± 0.0166 | C=10 | 0.9601 |
| cạnh | Cạnh Roberts | 512 | 40 | 0.9550 ± 0.0147 | k=1, Manhattan, bình chọn số đông | 0.9310 ± 0.0084 | C=0.1 | 0.9249 ± 0.0141 | C=0.01 | 0.9550 |
| cạnh | Cạnh Prewitt | 512 | 40 | 0.9527 ± 0.0125 | k=1, Manhattan, bình chọn số đông | 0.8922 ± 0.0083 | C=1 | 0.8840 ± 0.0145 | C=0.01 | 0.9527 |
| cạnh | Cạnh Sobel | 512 | 40 | 0.9524 ± 0.0138 | k=1, Manhattan, bình chọn số đông | 0.8938 ± 0.0080 | C=1 | 0.8833 ± 0.0141 | C=0.1 | 0.9524 |
| cạnh | Cạnh Laplacian | 512 | 40 | 0.9406 ± 0.0135 | k=1, Manhattan, bình chọn số đông | 0.9162 ± 0.0164 | C=0.1 | 0.9088 ± 0.0128 | C=0.1 | 0.9406 |

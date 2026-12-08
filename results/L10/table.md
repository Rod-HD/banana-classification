### L10: tham số màu chủ đạo và CCV, riêng và ghép HOG, macro-F1 5-fold CV của cấu hình tốt nhất mỗi bộ phân lớp

| Đặc trưng | Số chiều | KNN | LogReg | Tốt nhất | Nguồn |
|---|---|---|---|---|---|
| Màu chủ đạo (k=2) | 8 | 0.9646 ± 0.0113 (k=1, Euclidean, bình chọn số đông) | 0.9277 ± 0.0144 (C=100) | 0.9646 | L10 |
| Màu chủ đạo (k=2) + HOG | 3788 | 0.9878 ± 0.0055 (k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9897 ± 0.0048 (C=100, chuẩn hóa từng phần) | 0.9897 | L10 |
| Màu chủ đạo (k=3) | 12 | 0.9601 ± 0.0076 (k=1, Euclidean, bình chọn số đông) | 0.9089 ± 0.0064 (C=100) | 0.9601 | L1 |
| Màu chủ đạo (k=3) + HOG | 3792 | 0.9853 ± 0.0054 (k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9884 ± 0.0050 (C=100, chuẩn hóa từng phần) | 0.9884 | L1 |
| Màu chủ đạo (k=4) | 16 | 0.9543 ± 0.0131 (k=1, Manhattan, bình chọn số đông) | 0.9115 ± 0.0089 (C=10) | 0.9543 | L10 |
| Màu chủ đạo (k=4) + HOG | 3796 | 0.9898 ± 0.0023 (k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9891 ± 0.0030 (C=100, chuẩn hóa từng phần) | 0.9898 | L10 |
| Màu chủ đạo (k=5) | 20 | 0.9499 ± 0.0089 (k=1, Manhattan, bình chọn số đông) | 0.9165 ± 0.0083 (C=10) | 0.9499 | L10 |
| Màu chủ đạo (k=5) + HOG | 3800 | 0.9877 ± 0.0030 (k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9886 ± 0.0050 (C=100, chuẩn hóa từng phần) | 0.9886 | L10 |
| Màu chủ đạo (k=8) | 32 | 0.9383 ± 0.0238 (k=3, Manhattan, ưu tiên điểm gần) | 0.9207 ± 0.0173 (C=100) | 0.9383 | L10 |
| Màu chủ đạo (k=8) + HOG | 3812 | 0.9866 ± 0.0040 (k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9903 ± 0.0029 (C=100, chuẩn hóa từng phần) | 0.9903 | L10 |
| CCV (2 mức, ngưỡng 0.5%) | 16 | 0.8419 ± 0.0184 (k=9, Manhattan, ưu tiên điểm gần) | 0.7932 ± 0.0311 (C=100) | 0.8419 | L10 |
| CCV (2 mức, ngưỡng 0.5%) + HOG | 3796 | 0.9858 ± 0.0048 (k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9883 ± 0.0031 (C=10, chuẩn hóa từng phần) | 0.9883 | L10 |
| CCV (2 mức, ngưỡng 1%) | 16 | 0.8361 ± 0.0121 (k=5, Manhattan, ưu tiên điểm gần) | 0.7820 ± 0.0176 (C=100) | 0.8361 | L10 |
| CCV (2 mức, ngưỡng 1%) + HOG | 3796 | 0.9835 ± 0.0058 (k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9872 ± 0.0042 (C=100, chuẩn hóa từng phần) | 0.9872 | L10 |
| CCV (2 mức, ngưỡng 2%) | 16 | 0.8194 ± 0.0195 (k=9, Manhattan, ưu tiên điểm gần) | 0.7703 ± 0.0191 (C=100) | 0.8194 | L10 |
| CCV (2 mức, ngưỡng 2%) + HOG | 3796 | 0.9836 ± 0.0064 (k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9889 ± 0.0029 (C=10, chuẩn hóa từng phần) | 0.9889 | L10 |
| CCV (4 mức, ngưỡng 0.5%) | 128 | 0.9717 ± 0.0097 (k=1, Manhattan, bình chọn số đông) | 0.9746 ± 0.0115 (C=0.1) | 0.9746 | L10 |
| CCV (4 mức, ngưỡng 0.5%) + HOG | 3908 | 0.9867 ± 0.0025 (k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9938 ± 0.0055 (C=100, chuẩn hóa từng phần) | 0.9938 | L10 |
| CCV (4 mức, ngưỡng 1%) | 128 | 0.9674 ± 0.0145 (k=1, Manhattan, bình chọn số đông) | 0.9752 ± 0.0058 (C=1) | 0.9752 | L1 |
| CCV (4 mức, ngưỡng 1%) + HOG | 3908 | 0.9844 ± 0.0030 (k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9944 ± 0.0032 (C=100, chuẩn hóa từng phần) | 0.9944 | L1 |
| CCV (4 mức, ngưỡng 2%) | 128 | 0.9725 ± 0.0096 (k=1, Manhattan, bình chọn số đông) | 0.9687 ± 0.0050 (C=1) | 0.9725 | L10 |
| CCV (4 mức, ngưỡng 2%) + HOG | 3908 | 0.9855 ± 0.0039 (k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9926 ± 0.0017 (C=100, chuẩn hóa từng phần) | 0.9926 | L10 |
| CCV (8 mức, ngưỡng 0.5%) | 1024 | 0.9894 ± 0.0034 (k=1, Manhattan, bình chọn số đông) | 0.9967 ± 0.0020 (C=10) | 0.9967 | L10 |
| CCV (8 mức, ngưỡng 0.5%) + HOG | 4804 | 0.9871 ± 0.0035 (k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9938 ± 0.0028 (C=100, chuẩn hóa từng phần) | 0.9938 | L10 |
| CCV (8 mức, ngưỡng 1%) | 1024 | 0.9884 ± 0.0049 (k=1, Manhattan, bình chọn số đông) | 0.9927 ± 0.0029 (C=0.1) | 0.9927 | L10 |
| CCV (8 mức, ngưỡng 1%) + HOG | 4804 | 0.9866 ± 0.0031 (k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9937 ± 0.0034 (C=100, chuẩn hóa từng phần) | 0.9937 | L10 |
| CCV (8 mức, ngưỡng 2%) | 1024 | 0.9910 ± 0.0057 (k=1, Manhattan, bình chọn số đông) | 0.9896 ± 0.0013 (C=0.1) | 0.9910 | L10 |
| CCV (8 mức, ngưỡng 2%) + HOG | 4804 | 0.9862 ± 0.0034 (k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9938 ± 0.0023 (C=100, chuẩn hóa từng phần) | 0.9938 | L10 |

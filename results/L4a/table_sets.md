### L4a: từng bộ đặc trưng, LogReg: tốt nhất trong lưới C của L1 so với khi thêm C mở rộng (macro-F1 5-fold CV)

| Bộ đặc trưng | Họ | Bộ phân lớp | Cách ghép | Tốt nhất, lưới L1 | Tốt nhất, có C mở rộng | Chênh |
|---|---|---|---|---|---|---|
| Hist RGB | màu | LogReg | - | 0.9759 ± 0.0137 (C=1) | 0.9759 ± 0.0137 (C=1) | +0.0000 |
| Hist HSV | màu | LogReg | - | 0.9913 ± 0.0051 (C=0.1) | 0.9913 ± 0.0051 (C=0.1) | +0.0000 |
| Hist H-S | màu | LogReg | - | 0.9854 ± 0.0078 (C=1) | 0.9854 ± 0.0078 (C=1) | +0.0000 |
| Moment màu | màu | LogReg | - | 0.9103 ± 0.0103 (C=100) | 0.9115 ± 0.0085 (C=1000) | +0.0011 |
| Màu chủ đạo | màu | LogReg | - | 0.9089 ± 0.0064 (C=100) | 0.9093 ± 0.0084 (C=1000) | +0.0004 |
| CCV | màu | LogReg | - | 0.9752 ± 0.0058 (C=1) | 0.9752 ± 0.0058 (C=1) | +0.0000 |
| Cạnh Roberts | cạnh | LogReg | - | 0.9309 ± 0.0086 (C=0.1) | 0.9309 ± 0.0086 (C=0.1) | +0.0000 |
| Cạnh Prewitt | cạnh | LogReg | - | 0.8926 ± 0.0088 (C=1) | 0.8926 ± 0.0088 (C=1) | +0.0000 |
| Cạnh Sobel | cạnh | LogReg | - | 0.8930 ± 0.0137 (C=0.1) | 0.8930 ± 0.0137 (C=0.1) | +0.0000 |
| Cạnh Laplacian | cạnh | LogReg | - | 0.9157 ± 0.0168 (C=0.1) | 0.9157 ± 0.0168 (C=0.1) | +0.0000 |
| HOG | HOG | LogReg | - | 0.9861 ± 0.0069 (C=0.1) | 0.9861 ± 0.0069 (C=0.1) | +0.0000 |
| Hist RGB + Cạnh Roberts | ghép | LogReg | z-score chung | 0.9774 ± 0.0094 (C=0.1) | 0.9774 ± 0.0094 (C=0.1) | +0.0000 |
| Hist RGB + Cạnh Roberts | ghép | LogReg | chuẩn hóa từng phần | 0.9803 ± 0.0098 (C=100) | 0.9803 ± 0.0098 (C=100) | +0.0000 |
| Hist RGB + Cạnh Prewitt | ghép | LogReg | z-score chung | 0.9676 ± 0.0072 (C=0.1) | 0.9676 ± 0.0072 (C=0.1) | +0.0000 |
| Hist RGB + Cạnh Prewitt | ghép | LogReg | chuẩn hóa từng phần | 0.9757 ± 0.0102 (C=100) | 0.9765 ± 0.0103 (C=1000) | +0.0008 |
| Hist RGB + Cạnh Sobel | ghép | LogReg | z-score chung | 0.9682 ± 0.0080 (C=0.1) | 0.9682 ± 0.0080 (C=0.1) | +0.0000 |
| Hist RGB + Cạnh Sobel | ghép | LogReg | chuẩn hóa từng phần | 0.9768 ± 0.0115 (C=100) | 0.9768 ± 0.0115 (C=100) | +0.0000 |
| Hist RGB + Cạnh Laplacian | ghép | LogReg | z-score chung | 0.9771 ± 0.0092 (C=0.1) | 0.9771 ± 0.0092 (C=0.1) | +0.0000 |
| Hist RGB + Cạnh Laplacian | ghép | LogReg | chuẩn hóa từng phần | 0.9791 ± 0.0126 (C=100) | 0.9791 ± 0.0126 (C=100) | +0.0000 |
| Hist RGB + HOG | ghép | LogReg | z-score chung | 0.9895 ± 0.0044 (C=1) | 0.9895 ± 0.0044 (C=1) | +0.0000 |
| Hist RGB + HOG | ghép | LogReg | chuẩn hóa từng phần | 0.9935 ± 0.0048 (C=100) | 0.9935 ± 0.0048 (C=100) | +0.0000 |
| Hist HSV + Cạnh Roberts | ghép | LogReg | z-score chung | 0.9899 ± 0.0042 (C=10) | 0.9899 ± 0.0042 (C=10) | +0.0000 |
| Hist HSV + Cạnh Roberts | ghép | LogReg | chuẩn hóa từng phần | 0.9882 ± 0.0060 (C=10) | 0.9882 ± 0.0060 (C=10) | +0.0000 |
| Hist HSV + Cạnh Prewitt | ghép | LogReg | z-score chung | 0.9888 ± 0.0041 (C=10) | 0.9888 ± 0.0041 (C=10) | +0.0000 |
| Hist HSV + Cạnh Prewitt | ghép | LogReg | chuẩn hóa từng phần | 0.9876 ± 0.0031 (C=100) | 0.9876 ± 0.0031 (C=100) | +0.0000 |
| Hist HSV + Cạnh Sobel | ghép | LogReg | z-score chung | 0.9883 ± 0.0046 (C=1) | 0.9883 ± 0.0046 (C=1) | +0.0000 |
| Hist HSV + Cạnh Sobel | ghép | LogReg | chuẩn hóa từng phần | 0.9851 ± 0.0057 (C=100) | 0.9851 ± 0.0057 (C=100) | +0.0000 |
| Hist HSV + Cạnh Laplacian | ghép | LogReg | z-score chung | 0.9891 ± 0.0065 (C=1) | 0.9891 ± 0.0065 (C=1) | +0.0000 |
| Hist HSV + Cạnh Laplacian | ghép | LogReg | chuẩn hóa từng phần | 0.9871 ± 0.0080 (C=10) | 0.9875 ± 0.0048 (C=1000) | +0.0004 |
| Hist HSV + HOG | ghép | LogReg | z-score chung | 0.9940 ± 0.0031 (C=0.1) | 0.9940 ± 0.0031 (C=0.1) | +0.0000 |
| Hist HSV + HOG | ghép | LogReg | chuẩn hóa từng phần | 0.9962 ± 0.0030 (C=10) | 0.9962 ± 0.0030 (C=10) | +0.0000 |
| Hist H-S + Cạnh Roberts | ghép | LogReg | z-score chung | 0.9842 ± 0.0053 (C=0.1) | 0.9842 ± 0.0053 (C=0.1) | +0.0000 |
| Hist H-S + Cạnh Roberts | ghép | LogReg | chuẩn hóa từng phần | 0.9878 ± 0.0033 (C=100) | 0.9895 ± 0.0032 (C=10000) | +0.0017 |
| Hist H-S + Cạnh Prewitt | ghép | LogReg | z-score chung | 0.9799 ± 0.0047 (C=1) | 0.9799 ± 0.0047 (C=1) | +0.0000 |
| Hist H-S + Cạnh Prewitt | ghép | LogReg | chuẩn hóa từng phần | 0.9876 ± 0.0035 (C=100) | 0.9903 ± 0.0054 (C=10000) | +0.0026 |
| Hist H-S + Cạnh Sobel | ghép | LogReg | z-score chung | 0.9799 ± 0.0047 (C=1) | 0.9799 ± 0.0047 (C=1) | +0.0000 |
| Hist H-S + Cạnh Sobel | ghép | LogReg | chuẩn hóa từng phần | 0.9878 ± 0.0035 (C=100) | 0.9903 ± 0.0054 (C=10000) | +0.0024 |
| Hist H-S + Cạnh Laplacian | ghép | LogReg | z-score chung | 0.9835 ± 0.0053 (C=1) | 0.9835 ± 0.0053 (C=1) | +0.0000 |
| Hist H-S + Cạnh Laplacian | ghép | LogReg | chuẩn hóa từng phần | 0.9869 ± 0.0062 (C=100) | 0.9871 ± 0.0043 (C=10000) | +0.0002 |
| Hist H-S + HOG | ghép | LogReg | z-score chung | 0.9892 ± 0.0043 (C=0.1) | 0.9894 ± 0.0035 (C=1000) | +0.0002 |
| Hist H-S + HOG | ghép | LogReg | chuẩn hóa từng phần | 0.9964 ± 0.0031 (C=100) | 0.9964 ± 0.0031 (C=100) | +0.0000 |
| Moment màu + Cạnh Roberts | ghép | LogReg | z-score chung | 0.9574 ± 0.0085 (C=0.1) | 0.9574 ± 0.0085 (C=0.1) | +0.0000 |
| Moment màu + Cạnh Roberts | ghép | LogReg | chuẩn hóa từng phần | 0.9667 ± 0.0101 (C=10) | 0.9667 ± 0.0101 (C=10) | +0.0000 |
| Moment màu + Cạnh Prewitt | ghép | LogReg | z-score chung | 0.9460 ± 0.0074 (C=1) | 0.9460 ± 0.0074 (C=1) | +0.0000 |
| Moment màu + Cạnh Prewitt | ghép | LogReg | chuẩn hóa từng phần | 0.9598 ± 0.0110 (C=1) | 0.9598 ± 0.0110 (C=1) | +0.0000 |
| Moment màu + Cạnh Sobel | ghép | LogReg | z-score chung | 0.9455 ± 0.0052 (C=1) | 0.9455 ± 0.0052 (C=1) | +0.0000 |
| Moment màu + Cạnh Sobel | ghép | LogReg | chuẩn hóa từng phần | 0.9604 ± 0.0111 (C=1) | 0.9604 ± 0.0111 (C=1) | +0.0000 |
| Moment màu + Cạnh Laplacian | ghép | LogReg | z-score chung | 0.9523 ± 0.0101 (C=0.1) | 0.9523 ± 0.0101 (C=0.1) | +0.0000 |
| Moment màu + Cạnh Laplacian | ghép | LogReg | chuẩn hóa từng phần | 0.9571 ± 0.0074 (C=10) | 0.9571 ± 0.0074 (C=10) | +0.0000 |
| Moment màu + HOG | ghép | LogReg | z-score chung | 0.9868 ± 0.0071 (C=0.1) | 0.9868 ± 0.0071 (C=0.1) | +0.0000 |
| Moment màu + HOG | ghép | LogReg | chuẩn hóa từng phần | 0.9874 ± 0.0048 (C=100) | 0.9874 ± 0.0048 (C=100) | +0.0000 |
| Màu chủ đạo + Cạnh Roberts | ghép | LogReg | z-score chung | 0.9487 ± 0.0077 (C=0.1) | 0.9487 ± 0.0077 (C=0.1) | +0.0000 |
| Màu chủ đạo + Cạnh Roberts | ghép | LogReg | chuẩn hóa từng phần | 0.9592 ± 0.0080 (C=100) | 0.9592 ± 0.0080 (C=100) | +0.0000 |
| Màu chủ đạo + Cạnh Prewitt | ghép | LogReg | z-score chung | 0.9254 ± 0.0070 (C=1) | 0.9254 ± 0.0070 (C=1) | +0.0000 |
| Màu chủ đạo + Cạnh Prewitt | ghép | LogReg | chuẩn hóa từng phần | 0.9499 ± 0.0111 (C=100) | 0.9499 ± 0.0111 (C=100) | +0.0000 |
| Màu chủ đạo + Cạnh Sobel | ghép | LogReg | z-score chung | 0.9242 ± 0.0090 (C=1) | 0.9242 ± 0.0090 (C=1) | +0.0000 |
| Màu chủ đạo + Cạnh Sobel | ghép | LogReg | chuẩn hóa từng phần | 0.9493 ± 0.0115 (C=100) | 0.9493 ± 0.0115 (C=100) | +0.0000 |
| Màu chủ đạo + Cạnh Laplacian | ghép | LogReg | z-score chung | 0.9471 ± 0.0101 (C=0.1) | 0.9471 ± 0.0101 (C=0.1) | +0.0000 |
| Màu chủ đạo + Cạnh Laplacian | ghép | LogReg | chuẩn hóa từng phần | 0.9562 ± 0.0064 (C=100) | 0.9562 ± 0.0064 (C=100) | +0.0000 |
| Màu chủ đạo + HOG | ghép | LogReg | z-score chung | 0.9861 ± 0.0069 (C=0.1) | 0.9861 ± 0.0069 (C=0.1) | +0.0000 |
| Màu chủ đạo + HOG | ghép | LogReg | chuẩn hóa từng phần | 0.9884 ± 0.0050 (C=100) | 0.9884 ± 0.0050 (C=100) | +0.0000 |
| CCV + Cạnh Roberts | ghép | LogReg | z-score chung | 0.9761 ± 0.0053 (C=0.1) | 0.9761 ± 0.0053 (C=0.1) | +0.0000 |
| CCV + Cạnh Roberts | ghép | LogReg | chuẩn hóa từng phần | 0.9773 ± 0.0079 (C=100) | 0.9773 ± 0.0079 (C=100) | +0.0000 |
| CCV + Cạnh Prewitt | ghép | LogReg | z-score chung | 0.9687 ± 0.0077 (C=0.1) | 0.9687 ± 0.0077 (C=0.1) | +0.0000 |
| CCV + Cạnh Prewitt | ghép | LogReg | chuẩn hóa từng phần | 0.9737 ± 0.0071 (C=100) | 0.9737 ± 0.0071 (C=100) | +0.0000 |
| CCV + Cạnh Sobel | ghép | LogReg | z-score chung | 0.9681 ± 0.0085 (C=0.1) | 0.9681 ± 0.0085 (C=0.1) | +0.0000 |
| CCV + Cạnh Sobel | ghép | LogReg | chuẩn hóa từng phần | 0.9752 ± 0.0073 (C=100) | 0.9752 ± 0.0073 (C=100) | +0.0000 |
| CCV + Cạnh Laplacian | ghép | LogReg | z-score chung | 0.9734 ± 0.0083 (C=0.1) | 0.9734 ± 0.0083 (C=0.1) | +0.0000 |
| CCV + Cạnh Laplacian | ghép | LogReg | chuẩn hóa từng phần | 0.9772 ± 0.0102 (C=100) | 0.9772 ± 0.0102 (C=100) | +0.0000 |
| CCV + HOG | ghép | LogReg | z-score chung | 0.9879 ± 0.0055 (C=1) | 0.9879 ± 0.0055 (C=1) | +0.0000 |
| CCV + HOG | ghép | LogReg | chuẩn hóa từng phần | 0.9944 ± 0.0032 (C=100) | 0.9944 ± 0.0032 (C=100) | +0.0000 |

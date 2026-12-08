### L4b: ghép thêm vector cạnh, macro-F1 5-fold CV của cấu hình tốt nhất (lưới ghép của L1 + C mở rộng)

| Bộ đặc trưng | Loại | Số chiều | Tốt nhất | Bỏ phần cạnh (L1) | Chênh (thêm cạnh) |
|---|---|---|---|---|---|
| Hist RGB + Cạnh Roberts + HOG | ghép 3 phần | 4388 | 0.9911 ± 0.0054 (KNN k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9935 ± 0.0048 (Hist RGB + HOG) | -0.0025 |
| Hist RGB + Cạnh Prewitt + HOG | ghép 3 phần | 4388 | 0.9912 ± 0.0053 (KNN k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9935 ± 0.0048 (Hist RGB + HOG) | -0.0023 |
| Hist RGB + Cạnh Sobel + HOG | ghép 3 phần | 4388 | 0.9912 ± 0.0053 (KNN k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9935 ± 0.0048 (Hist RGB + HOG) | -0.0023 |
| Hist RGB + Cạnh Laplacian + HOG | ghép 3 phần | 4388 | 0.9910 ± 0.0065 (LogReg C=1, chuẩn hóa từng phần) | 0.9935 ± 0.0048 (Hist RGB + HOG) | -0.0026 |
| Hist HSV + Cạnh Roberts + HOG | ghép 3 phần | 4804 | 0.9956 ± 0.0039 (LogReg C=100, chuẩn hóa từng phần) | 0.9962 ± 0.0030 (Hist HSV + HOG) | -0.0006 |
| Hist HSV + Cạnh Prewitt + HOG | ghép 3 phần | 4804 | 0.9956 ± 0.0039 (LogReg C=100, chuẩn hóa từng phần) | 0.9962 ± 0.0030 (Hist HSV + HOG) | -0.0006 |
| Hist HSV + Cạnh Sobel + HOG | ghép 3 phần | 4804 | 0.9956 ± 0.0039 (LogReg C=100, chuẩn hóa từng phần) | 0.9962 ± 0.0030 (Hist HSV + HOG) | -0.0006 |
| Hist HSV + Cạnh Laplacian + HOG | ghép 3 phần | 4804 | 0.9963 ± 0.0023 (LogReg C=100, chuẩn hóa từng phần) | 0.9962 ± 0.0030 (Hist HSV + HOG) | +0.0001 |
| Hist H-S + Cạnh Roberts + HOG | ghép 3 phần | 4356 | 0.9954 ± 0.0022 (LogReg C=10, chuẩn hóa từng phần) | 0.9964 ± 0.0031 (Hist H-S + HOG) | -0.0010 |
| Hist H-S + Cạnh Prewitt + HOG | ghép 3 phần | 4356 | 0.9954 ± 0.0025 (LogReg C=10, chuẩn hóa từng phần) | 0.9964 ± 0.0031 (Hist H-S + HOG) | -0.0010 |
| Hist H-S + Cạnh Sobel + HOG | ghép 3 phần | 4356 | 0.9954 ± 0.0025 (LogReg C=10, chuẩn hóa từng phần) | 0.9964 ± 0.0031 (Hist H-S + HOG) | -0.0010 |
| Hist H-S + Cạnh Laplacian + HOG | ghép 3 phần | 4356 | 0.9940 ± 0.0018 (LogReg C=10, chuẩn hóa từng phần) | 0.9964 ± 0.0031 (Hist H-S + HOG) | -0.0025 |
| Moment màu + Cạnh Roberts + HOG | ghép 3 phần | 4301 | 0.9909 ± 0.0048 (KNN k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9879 ± 0.0060 (Moment màu + HOG) | +0.0030 |
| Moment màu + Cạnh Prewitt + HOG | ghép 3 phần | 4301 | 0.9901 ± 0.0053 (KNN k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9879 ± 0.0060 (Moment màu + HOG) | +0.0022 |
| Moment màu + Cạnh Sobel + HOG | ghép 3 phần | 4301 | 0.9901 ± 0.0053 (KNN k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9879 ± 0.0060 (Moment màu + HOG) | +0.0022 |
| Moment màu + Cạnh Laplacian + HOG | ghép 3 phần | 4301 | 0.9889 ± 0.0040 (LogReg C=10, chuẩn hóa từng phần) | 0.9879 ± 0.0060 (Moment màu + HOG) | +0.0010 |
| Màu chủ đạo + Cạnh Roberts + HOG | ghép 3 phần | 4304 | 0.9879 ± 0.0063 (KNN k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9884 ± 0.0050 (Màu chủ đạo + HOG) | -0.0005 |
| Màu chủ đạo + Cạnh Prewitt + HOG | ghép 3 phần | 4304 | 0.9883 ± 0.0051 (KNN k=1, Manhattan, bình chọn số đông, z-score chung) | 0.9884 ± 0.0050 (Màu chủ đạo + HOG) | -0.0001 |
| Màu chủ đạo + Cạnh Sobel + HOG | ghép 3 phần | 4304 | 0.9880 ± 0.0053 (KNN k=3, Manhattan, ưu tiên điểm gần, chuẩn hóa từng phần) | 0.9884 ± 0.0050 (Màu chủ đạo + HOG) | -0.0004 |
| Màu chủ đạo + Cạnh Laplacian + HOG | ghép 3 phần | 4304 | 0.9866 ± 0.0086 (KNN k=3, Manhattan, ưu tiên điểm gần, chuẩn hóa từng phần) | 0.9884 ± 0.0050 (Màu chủ đạo + HOG) | -0.0018 |
| CCV + Cạnh Roberts + HOG | ghép 3 phần | 4420 | 0.9890 ± 0.0049 (LogReg C=10, chuẩn hóa từng phần) | 0.9944 ± 0.0032 (CCV + HOG) | -0.0054 |
| CCV + Cạnh Prewitt + HOG | ghép 3 phần | 4420 | 0.9889 ± 0.0059 (LogReg C=10, chuẩn hóa từng phần) | 0.9944 ± 0.0032 (CCV + HOG) | -0.0055 |
| CCV + Cạnh Sobel + HOG | ghép 3 phần | 4420 | 0.9884 ± 0.0041 (KNN k=1, Manhattan, bình chọn số đông, chuẩn hóa từng phần) | 0.9944 ± 0.0032 (CCV + HOG) | -0.0060 |
| CCV + Cạnh Laplacian + HOG | ghép 3 phần | 4420 | 0.9885 ± 0.0037 (LogReg C=10, chuẩn hóa từng phần) | 0.9944 ± 0.0032 (CCV + HOG) | -0.0059 |
| Cạnh Roberts + HOG | cạnh + HOG | 4292 | 0.9877 ± 0.0046 (KNN k=1, Manhattan, bình chọn số đông, z-score chung) | 0.9861 ± 0.0069 (HOG) | +0.0015 |
| Cạnh Prewitt + HOG | cạnh + HOG | 4292 | 0.9878 ± 0.0051 (KNN k=1, Manhattan, bình chọn số đông, z-score chung) | 0.9861 ± 0.0069 (HOG) | +0.0017 |
| Cạnh Sobel + HOG | cạnh + HOG | 4292 | 0.9883 ± 0.0051 (KNN k=1, Manhattan, bình chọn số đông, z-score chung) | 0.9861 ± 0.0069 (HOG) | +0.0021 |
| Cạnh Laplacian + HOG | cạnh + HOG | 4292 | 0.9864 ± 0.0046 (LogReg C=0.1, z-score chung) | 0.9861 ± 0.0069 (HOG) | +0.0003 |

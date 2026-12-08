### L1: ghép từng đặc trưng màu với HOG so với dùng riêng từng phần, macro-F1 5-fold CV của cấu hình tốt nhất

| Đặc trưng màu | KNN: màu riêng | KNN: HOG riêng | KNN: ghép, z-score chung | KNN: ghép, chuẩn hóa từng phần | LogReg: màu riêng | LogReg: HOG riêng | LogReg: ghép, z-score chung | LogReg: ghép, chuẩn hóa từng phần |
|---|---|---|---|---|---|---|---|---|
| Hist RGB | 0.9854 | 0.9831 | 0.9850 | 0.9922 | 0.9759 | 0.9861 | 0.9895 | 0.9935 |
| Hist HSV | 0.9875 | 0.9831 | 0.9850 | 0.9890 | 0.9913 | 0.9861 | 0.9940 | 0.9962 |
| Hist H-S | 0.9861 | 0.9831 | 0.9841 | 0.9898 | 0.9854 | 0.9861 | 0.9892 | 0.9964 |
| Moment màu | 0.9785 | 0.9831 | 0.9829 | 0.9879 | 0.9103 | 0.9861 | 0.9868 | 0.9874 |
| Màu chủ đạo | 0.9601 | 0.9831 | 0.9829 | 0.9853 | 0.9089 | 0.9861 | 0.9861 | 0.9884 |
| CCV | 0.9674 | 0.9831 | 0.9834 | 0.9844 | 0.9752 | 0.9861 | 0.9879 | 0.9944 |

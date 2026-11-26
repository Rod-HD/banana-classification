### Cấu hình đại diện của mỗi nhánh trên từng phép thử của bộ kiểm tra khó (macro-F1, 371 ảnh test)

| Nhánh | Cấu hình đại diện | Ảnh gốc | Nền hoán đổi | V×0.6 | V×1.4 | Nhiễu σ=10 | Xoay +30° | Che 25% | Điểm bền |
|---|---|---|---|---|---|---|---|---|---|
| G: pipeline gốc | b_mobilenetv3 | 1.0000 | 0.7939 | 0.9194 | 0.8904 | 0.9890 | 1.0000 | 0.6588 | 0.8753 |
| X-a: xử lý dữ liệu, tiền xử lý lúc suy luận | b_mobilenetv3 | 0.9951 | 0.9951 | 0.9426 | 0.9154 | 0.9879 | 0.9976 | 0.4497 | 0.8814 |
| X-b: xử lý dữ liệu, tăng cường có thay nền | b_mobilenetv3 | 1.0000 | 0.9751 | 0.9537 | 0.9349 | 0.9949 | 1.0000 | 0.4411 | 0.8833 |
| T: Augmented của tác giả (không rò rỉ) | b_mobilenetv3 | 0.9976 | 0.8673 | 0.9543 | 0.9042 | 0.9931 | 1.0000 | 0.7359 | 0.9091 |
| B1: bài báo, trong phạm vi môn học (CNN + bộ phân lớp) | MobileNetV3-Small + SVM tuyến tính | 0.9930 | 0.7421 | 0.9653 | 0.8563 | 0.8966 | 0.9813 | 0.5745 | 0.8360 |
| B2: bài báo, đúng phương pháp (ViT + SVM) | ViT-B/16 + SVM | 0.9968 | 0.8571 | 0.9896 | 0.9776 | 0.9861 | 0.9784 | 0.7281 | 0.9195 |

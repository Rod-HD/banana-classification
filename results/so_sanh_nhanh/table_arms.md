### So sánh các nhánh qua cấu hình đại diện (chọn theo điểm lúc phát triển, không theo test)

| Nhánh | Cấu hình đại diện | Điểm lúc chọn | Macro-F1 test | KTC 95% | Số ảnh sai / 371 | Điểm bền |
|---|---|---|---|---|---|---|
| G: pipeline gốc | b_mobilenetv3 | 1.0000 (macro-F1 trên val) | 1.0000 | [1.0000; 1.0000] | 0 | 0.8753 |
| X-a: xử lý dữ liệu, tiền xử lý lúc suy luận | b_mobilenetv3 | 1.0000 (macro-F1 trên val) | 0.9951 | [0.9875; 1.0000] | 2 | 0.8814 |
| X-b: xử lý dữ liệu, tăng cường có thay nền | b_mobilenetv3 | 1.0000 (macro-F1 trên val) | 1.0000 | [1.0000; 1.0000] | 0 | 0.8833 |
| T: Augmented của tác giả (không rò rỉ) | b_mobilenetv3 | 1.0000 (macro-F1 trên val) | 0.9976 | [0.9909; 1.0000] | 1 | 0.9091 |
| B1: bài báo, trong phạm vi môn học (CNN + bộ phân lớp) | MobileNetV3-Small + SVM tuyến tính | 0.9959 (5-fold trên train+val) | 0.9930 | [0.9815; 1.0000] | 2 | 0.8360 |
| B2: bài báo, đúng phương pháp (ViT + SVM) | ViT-B/16 + SVM | 0.9936 (5-fold trên train+val) | 0.9968 | [0.9892; 1.0000] | 1 | 0.9195 |

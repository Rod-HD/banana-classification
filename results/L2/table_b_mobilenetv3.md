### L2: lưới đầy đủ của b_mobilenetv3 (Learning rate (giai đoạn 2) × Tăng cường), chấm trên val

| Cấu hình | Run | Macro-F1 val | Accuracy val | Accuracy train | Loss val | Epoch chọn / tổng | Macro-F1 test | Ghi chú |
|---|---|---|---|---|---|---|---|---|
| Learning rate (giai đoạn 2): 1e-3, Tăng cường: có | b_mobilenetv3_lr1e-3 | 0.9933 | 0.9946 | 0.9983 | 0.0184 | 4 / 9 |  |  |
| Learning rate (giai đoạn 2): 1e-3, Tăng cường: không | b_mobilenetv3_lr1e-3_noaug | 0.9930 | 0.9946 | 0.9983 | 0.0191 | 2 / 7 |  |  |
| Learning rate (giai đoạn 2): 1e-4, Tăng cường: có | b_mobilenetv3_lr1e-4 | 1.0000 | 1.0000 | 1.0000 | 0.0045 | 7 / 12 | 1.0000 (0 ảnh sai) | cao nhất trên val; đã chốt ở bước 4-5 |
| Learning rate (giai đoạn 2): 1e-4, Tăng cường: không | b_mobilenetv3_lr1e-4_noaug | 1.0000 | 1.0000 | 0.9977 | 0.0140 | 1 / 6 |  |  |
| Learning rate (giai đoạn 2): 1e-5, Tăng cường: có | b_mobilenetv3 | 0.9930 | 0.9946 | 0.9965 | 0.0203 | 12 / 17 |  |  |
| Learning rate (giai đoạn 2): 1e-5, Tăng cường: không | b_mobilenetv3_noaug | 0.9965 | 0.9973 | 0.9988 | 0.0218 | 4 / 9 |  |  |

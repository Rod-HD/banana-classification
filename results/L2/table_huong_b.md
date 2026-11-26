### L2: lưới đầy đủ của CNN hướng B, chấm trên val

| Mô hình | Cấu hình | Run | Macro-F1 val | Accuracy val | Accuracy train | Loss val | Epoch chọn / tổng | Macro-F1 test | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|
| b_mobilenetv3 | Learning rate (giai đoạn 2): 1e-3, Tăng cường: có | b_mobilenetv3_lr1e-3 | 0.9933 | 0.9946 | 0.9983 | 0.0184 | 4 / 9 |  |  |
| b_mobilenetv3 | Learning rate (giai đoạn 2): 1e-3, Tăng cường: không | b_mobilenetv3_lr1e-3_noaug | 0.9930 | 0.9946 | 0.9983 | 0.0191 | 2 / 7 |  |  |
| b_mobilenetv3 | Learning rate (giai đoạn 2): 1e-4, Tăng cường: có | b_mobilenetv3_lr1e-4 | 1.0000 | 1.0000 | 1.0000 | 0.0045 | 7 / 12 | 1.0000 (0 ảnh sai) | cao nhất trên val; đã chốt ở bước 4-5 |
| b_mobilenetv3 | Learning rate (giai đoạn 2): 1e-4, Tăng cường: không | b_mobilenetv3_lr1e-4_noaug | 1.0000 | 1.0000 | 0.9977 | 0.0140 | 1 / 6 |  |  |
| b_mobilenetv3 | Learning rate (giai đoạn 2): 1e-5, Tăng cường: có | b_mobilenetv3 | 0.9930 | 0.9946 | 0.9965 | 0.0203 | 12 / 17 |  |  |
| b_mobilenetv3 | Learning rate (giai đoạn 2): 1e-5, Tăng cường: không | b_mobilenetv3_noaug | 0.9965 | 0.9973 | 0.9988 | 0.0218 | 4 / 9 |  |  |
| b_resnet50 | Learning rate (giai đoạn 2): 1e-4, Tăng cường: có | b_resnet50_lr1e-4 | 1.0000 | 1.0000 | 0.9988 | 0.0047 | 4 / 9 |  |  |
| b_resnet50 | Learning rate (giai đoạn 2): 1e-4, Tăng cường: không | b_resnet50_lr1e-4_noaug | 1.0000 | 1.0000 | 1.0000 | 0.0002 | 5 / 10 | 0.9968 (1 ảnh sai) | cao nhất trên val |
| b_resnet50 | Learning rate (giai đoạn 2): 1e-5, Tăng cường: có | b_resnet50 | 0.9976 | 0.9973 | 1.0000 | 0.0140 | 3 / 8 | 0.9965 (1 ảnh sai) | đã chốt ở bước 4-5 |
| b_resnet50 | Learning rate (giai đoạn 2): 1e-5, Tăng cường: không | b_resnet50_noaug | 1.0000 | 1.0000 | 1.0000 | 0.0073 | 1 / 6 |  |  |

### L2: lưới đầy đủ của a_dropout (Dropout(0.5) × Tăng cường), chấm trên val

| Cấu hình | Run | Macro-F1 val | Accuracy val | Accuracy train | Loss val | Epoch chọn / tổng | Macro-F1 test | Ghi chú |
|---|---|---|---|---|---|---|---|---|
| Dropout(0.5): có, Tăng cường: không | a_dropout | 0.9399 | 0.9461 | 0.9994 | 0.3532 | 25 / 40 |  |  |
| Dropout(0.5): có, Tăng cường: có | a_dropout_aug | 0.9480 | 0.9542 | 0.9670 | 0.1286 | 25 / 40 | 0.9419 (21 ảnh sai) | đã chốt ở bước 4-5 |
| Dropout(0.5): không, Tăng cường: không | a_dropout_nodrop | 0.9512 | 0.9569 | 1.0000 | 0.3368 | 33 / 40 |  |  |
| Dropout(0.5): không, Tăng cường: có | a_dropout_nodrop_aug | 0.9739 | 0.9784 | 0.9867 | 0.0941 | 18 / 40 | 0.9843 (5 ảnh sai) | cao nhất trên val |

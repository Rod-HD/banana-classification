### L2: lưới đầy đủ của a_lenet (Ảnh vào × Tăng cường), chấm trên val

| Cấu hình | Run | Macro-F1 val | Accuracy val | Accuracy train | Loss val | Epoch chọn / tổng | Macro-F1 test | Ghi chú |
|---|---|---|---|---|---|---|---|---|
| Ảnh vào: 32×32, Tăng cường: không | a_lenet_s32 | 0.9543 | 0.9596 | 0.9838 | 0.1371 | 20 / 30 |  |  |
| Ảnh vào: 32×32, Tăng cường: có | a_lenet_s32_aug | 0.9600 | 0.9650 | 0.9618 | 0.1409 | 23 / 33 |  |  |
| Ảnh vào: 64×64, Tăng cường: không | a_lenet | 0.9735 | 0.9784 | 1.0000 | 0.1572 | 40 / 50 | 0.9777 (7 ảnh sai) | đã chốt ở bước 4-5 |
| Ảnh vào: 64×64, Tăng cường: có | a_lenet_aug | 0.9653 | 0.9730 | 0.9803 | 0.1011 | 9 / 19 |  |  |
| Ảnh vào: 128×128, Tăng cường: không | a_lenet_s128 | 0.9562 | 0.9623 | 1.0000 | 0.1840 | 13 / 23 |  |  |
| Ảnh vào: 128×128, Tăng cường: có | a_lenet_s128_aug | 0.9802 | 0.9838 | 0.9867 | 0.0484 | 25 / 35 | 0.9774 (7 ảnh sai) | cao nhất trên val |

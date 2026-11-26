### L2: lưới đầy đủ của a_vgg16 (Learning rate), chấm trên val

| Cấu hình | Run | Macro-F1 val | Accuracy val | Accuracy train | Loss val | Epoch chọn / tổng | Macro-F1 test | Ghi chú |
|---|---|---|---|---|---|---|---|---|
| Learning rate: 1e-2 | a_vgg16_lr1e-2 | 0.9907 | 0.9919 | 0.9977 | 0.1030 | 6 / 14 | 0.9836 (5 ảnh sai) | cao nhất trên val |
| Learning rate: 1e-3 | a_vgg16_lr1e-3 | 0.9895 | 0.9919 | 0.9994 | 0.1303 | 16 / 24 | 0.9861 (4 ảnh sai) | đã chốt ở bước 4-5 |
| Learning rate: 1e-4 | a_vgg16 | 0.9835 | 0.9865 | 1.0000 | 0.1181 | 7 / 15 |  |  |
| Learning rate: 1e-5 | a_vgg16_lr1e-5 | 0.9413 | 0.9488 | 1.0000 | 0.3386 | 11 / 19 |  |  |

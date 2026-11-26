### L2: lưới đầy đủ các cấu hình huấn luyện của từng CNN (chọn theo macro-F1 trên val; test chỉ chấm cho cấu hình được chọn)

| Mô hình | Cấu hình | Run | Macro-F1 val | Accuracy val | Accuracy train | Loss val | Epoch chọn / tổng | Macro-F1 test | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|
| a_lenet | Ảnh vào: 32×32, Tăng cường: không | a_lenet_s32 | 0.9543 | 0.9596 | 0.9838 | 0.1371 | 20 / 30 |  |  |
| a_lenet | Ảnh vào: 32×32, Tăng cường: có | a_lenet_s32_aug | 0.9600 | 0.9650 | 0.9618 | 0.1409 | 23 / 33 |  |  |
| a_lenet | Ảnh vào: 64×64, Tăng cường: không | a_lenet | 0.9735 | 0.9784 | 1.0000 | 0.1572 | 40 / 50 | 0.9777 (7 ảnh sai) | đã chốt ở bước 4-5 |
| a_lenet | Ảnh vào: 64×64, Tăng cường: có | a_lenet_aug | 0.9653 | 0.9730 | 0.9803 | 0.1011 | 9 / 19 |  |  |
| a_lenet | Ảnh vào: 128×128, Tăng cường: không | a_lenet_s128 | 0.9562 | 0.9623 | 1.0000 | 0.1840 | 13 / 23 |  |  |
| a_lenet | Ảnh vào: 128×128, Tăng cường: có | a_lenet_s128_aug | 0.9802 | 0.9838 | 0.9867 | 0.0484 | 25 / 35 | 0.9774 (7 ảnh sai) | cao nhất trên val |
| a_dropout | Dropout(0.5): có, Tăng cường: không | a_dropout | 0.9399 | 0.9461 | 0.9994 | 0.3532 | 25 / 40 |  |  |
| a_dropout | Dropout(0.5): có, Tăng cường: có | a_dropout_aug | 0.9480 | 0.9542 | 0.9670 | 0.1286 | 25 / 40 | 0.9419 (21 ảnh sai) | đã chốt ở bước 4-5 |
| a_dropout | Dropout(0.5): không, Tăng cường: không | a_dropout_nodrop | 0.9512 | 0.9569 | 1.0000 | 0.3368 | 33 / 40 |  |  |
| a_dropout | Dropout(0.5): không, Tăng cường: có | a_dropout_nodrop_aug | 0.9739 | 0.9784 | 0.9867 | 0.0941 | 18 / 40 | 0.9843 (5 ảnh sai) | cao nhất trên val |
| a_vgg16 | Learning rate: 1e-2 | a_vgg16_lr1e-2 | 0.9907 | 0.9919 | 0.9977 | 0.1030 | 6 / 14 | 0.9836 (5 ảnh sai) | cao nhất trên val |
| a_vgg16 | Learning rate: 1e-3 | a_vgg16_lr1e-3 | 0.9895 | 0.9919 | 0.9994 | 0.1303 | 16 / 24 | 0.9861 (4 ảnh sai) | đã chốt ở bước 4-5 |
| a_vgg16 | Learning rate: 1e-4 | a_vgg16 | 0.9835 | 0.9865 | 1.0000 | 0.1181 | 7 / 15 |  |  |
| a_vgg16 | Learning rate: 1e-5 | a_vgg16_lr1e-5 | 0.9413 | 0.9488 | 1.0000 | 0.3386 | 11 / 19 |  |  |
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

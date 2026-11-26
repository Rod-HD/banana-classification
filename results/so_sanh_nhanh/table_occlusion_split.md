### Phép che 25%: accuracy trên test theo tỉ lệ diện tích quả chuối bị ô đen che (nhóm bị che ≥ 90% gồm 5 ảnh Bangla Kola, 35 ảnh Sabri Kola)

| Nhánh | Cấu hình | Quả bị che ≥ 90% (40 ảnh) | Quả bị che 30-90% (286 ảnh) | Quả bị che < 30% (45 ảnh) |
|---|---|---|---|---|
| G | b_mobilenetv3 | 0.1750 | 0.6993 | 0.9111 |
| G | Hist H-S + HOG + LogReg | 0.9500 | 0.9650 | 0.9778 |
| X-a | b_mobilenetv3 | 0.1250 | 0.4510 | 0.6667 |
| X-a | Hist H-S + HOG + LogReg | 0.7500 | 0.8497 | 0.8444 |
| X-b | b_mobilenetv3 | 0.1250 | 0.4476 | 0.8222 |
| X-b | Hist H-S + HOG + LogReg | 0.9750 | 0.8147 | 0.9333 |
| T | b_mobilenetv3 | 0.5500 | 0.7168 | 1.0000 |
| T | Hist H-S + HOG + LogReg | 0.9750 | 0.9615 | 1.0000 |

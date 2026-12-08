### Ảnh test bị từ 2 mô hình trở lên đoán sai

| Ảnh | Lớp đúng | Số mô hình sai / 6 | Các mô hình sai → lớp đoán |
|---|---|---|---|
| data/raw/sabri_kola/Sabri_Kola_5.jpg | Sabri Kola | 4 | trad_edge→Sagor; trad_hog→Sagor; a_lenet→Sagor; a_vgg16→Sagor |
| data/raw/sagor_kola/Sagor_Kola_151.jpg | Sagor Kola | 2 | trad_hog→Bangla; a_lenet→Champa |
| data/raw/bangla_kola/Bangla_Kola_422.jpg | Bangla Kola | 2 | trad_hog→Sagor; a_lenet→Champa |
| data/raw/bangla_kola/Bangla_Kola_348.JPG | Bangla Kola | 2 | a_lenet→Sabri; a_vgg16→Sabri |

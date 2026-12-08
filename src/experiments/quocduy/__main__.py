"""Các bước của Hoàng Quốc Duy (phần 2: HOG, Logistic Regression, ghép, độ đo), theo thứ tự chạy:
python -m src.run --who quocduy  (hoặc python -m src.experiments.quocduy).

STEPS: mã thí nghiệm (xem python -m src.run --list). Người này không huấn luyện CNN.
L3 đọc results/L1/records/*.json (họ màu, họ cạnh từ L1-mau, L1-canh của Thái Duy; HOG, ghép từ L1-hinh ngay trước
nó); cần chạy (hoặc pull) L1-mau, L1-canh trước. I1 đọc run CNN của Khoa.
STEPS_NEW: lưới bổ sung, chỉ chạy với --new (python -m src.run --who quocduy --new).
OUTPUTS: những gì người này ghi ngoài thư mục của các mã thí nghiệm.
"""
import sys

STEPS = ["C2", "C3", "C4", "C5", "P5", "select_traditional",   # HOG, ghép, LogReg (P5 ghi cả P6), chốt cấu hình
         "L1-hinh", "L3",                                      # lưới L1 họ HOG/ghép, phân tích nhân tố
         "I1"]                                                 # accuracy so với macro-F1
STEPS_NEW = ["L4a", "L4b", "L4c"]
OUTPUTS = ["results/environment_quocduy.txt"]

if __name__ == "__main__":
    from ...run import main
    main(["--who", "quocduy", *sys.argv[1:]])

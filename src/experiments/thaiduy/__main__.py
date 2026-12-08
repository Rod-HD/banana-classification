"""Các bước của Nguyễn Thái Duy (phần 1: màu, toán tử cạnh, KNN, phân đoạn), theo thứ tự chạy:
python -m src.run --who thaiduy  (hoặc python -m src.experiments.thaiduy).

STEPS: mã thí nghiệm (xem python -m src.run --list). Người này không huấn luyện CNN.
STEPS_NEW: lưới bổ sung, chỉ chạy với --new (python -m src.run --who thaiduy --new).
OUTPUTS: những gì người này ghi ngoài thư mục của các mã thí nghiệm.
"""
import sys

STEPS = ["M1", "M2", "M3", "M4", "M5", "M6", "C1", "P1", "P2", "P3", "P4",   # đặc trưng màu, toán tử cạnh, KNN
         "S1", "S2",                                                         # phân đoạn, thiên lệch nền
         "L1-mau", "L1-canh"]                                                # lưới L1 họ màu, họ cạnh
STEPS_NEW = ["L5", "L6", "L10"]
OUTPUTS = ["results/environment_thaiduy.txt"]

if __name__ == "__main__":
    from ...run import main
    main(["--who", "thaiduy", *sys.argv[1:]])

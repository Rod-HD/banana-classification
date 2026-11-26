"""Các bước của Nguyễn Thái Duy, theo thứ tự chạy: python -m src.run --who thaiduy  (hoặc python -m src.experiments.thaiduy).

STEPS: mã thí nghiệm (xem python -m src.run --list). Người này không huấn luyện CNN.
L3 đọc results/L1/records/*.json (họ màu từ L1-QD của Quốc Duy, các họ khác từ L1-TD ngay trước nó), không đợi bước gộp
của chung-sau; cần chạy (hoặc pull) L1-QD trước. Chỉ khi thiếu một file records/ mới đọc results/L1/metrics.json.
STEPS_NEW: mã bổ sung L4-L9 (python -m src.run --who thaiduy --new).
"""
import sys

STEPS = ["C1", "C2", "C3", "C4", "C5", "P5", "select_traditional",   # bước 3: cạnh, HOG, bộ phân lớp tuyến tính (P5 ghi cả P6), chốt cấu hình
         "S1", "S2",                                                 # bước 7: phân đoạn tách nền
         "X1", "X2", "X3", "XRUN", "S2V2",                           # bước 13: nhánh X, kiểm tra lại S2 bằng mask mới
         "L1-TD", "L3"]                                              # bước 15: lưới đầy đủ
STEPS_NEW = ["L4a", "L4b", "L4c", "L5"]                              # thí nghiệm bổ sung (A.3), chỉ chạy với --new
OUTPUTS = []

if __name__ == "__main__":
    from ...run import main
    main(["--who", "thaiduy", *sys.argv[1:]])

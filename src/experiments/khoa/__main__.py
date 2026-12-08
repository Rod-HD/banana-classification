"""Các bước của Nguyễn Anh Khoa (phần 3: CNN), theo thứ tự chạy: python -m src.run --who khoa
(hoặc python -m src.experiments.khoa).

STEPS: mã thí nghiệm (xem python -m src.run --list) hoặc ("train", tên run, tham số của src.models.cnn.train).
Lệnh train luôn kèm --resume: run đã có trong checkpoints/ thì dùng lại trọng số, không huấn luyện lại.
STEPS_NEW: lưới bổ sung, chỉ chạy với --new (python -m src.run --who khoa --new).
OUTPUTS: những gì người này ghi ngoài thư mục của các mã thí nghiệm (run CNN).
"""
import sys

from ..chung.grid import CNN_RUNS

BASE = [("train", run, " ".join(["--model", m, *args])) for m in ("a_lenet", "a_vgg16")
        for run, args in CNN_RUNS[m]["cells"].values()]      # lưới cơ sở: a_lenet 32/64/128, a_vgg16 4 mức lr
FRAC = [("train", f"{m}_frac{p}", f"--model {m} --frac {f}") for m in ("a_lenet", "a_vgg16")
        for p, f in ((25, "0.25"), (50, "0.5"))]            # N2: lượng dữ liệu

STEPS = [*BASE, *FRAC,
         "N1", "N2", "N7", "N8",   # số tham số, lượng dữ liệu, embedding, độ bền
         "S2CNN"]                  # thiên lệch nền với CNN
STEPS_NEW = ["L9", "L11", "L12", "L13", "L14"]   # L13 cần L11, L14 cần L12
OUTPUTS = ["results/environment_khoa.txt", "results/cnn/a_lenet*/", "results/cnn/a_vgg16*/",
           "checkpoints/a_lenet*/", "checkpoints/a_vgg16*/"]

if __name__ == "__main__":
    from ...run import main
    main(["--who", "khoa", *sys.argv[1:]])

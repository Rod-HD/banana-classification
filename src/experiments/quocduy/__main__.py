"""Các bước của Hoàng Quốc Duy, theo thứ tự chạy: python -m src.run --who quocduy  (hoặc python -m src.experiments.quocduy).

STEPS: mã thí nghiệm (xem python -m src.run --list) hoặc ("train", tên run, tham số của src.models.cnn.train).
Lệnh train luôn kèm --resume: run đã có trong checkpoints/ thì dùng lại trọng số, không huấn luyện lại.
STEPS_NEW: mã bổ sung L4-L9 (python -m src.run --who quocduy --new).
OUTPUTS: những gì người này ghi ngoài thư mục của các mã thí nghiệm (run CNN của mình).
"""
import sys

from ..chung.grid import CNN_RUNS

E40 = "--epochs 40 --patience 40 --train-eval"
TRAIN = [   # bước 4-5 của scripts/run_all.sh cũ
    ("train", "a_lenet", "--model a_lenet"),
    ("train", "a_lenet_s32", "--model a_lenet --size 32 --tag s32"),
    ("train", "a_lenet_s128", "--model a_lenet --size 128 --tag s128"),
    ("train", "a_lenet_frac25", "--model a_lenet --frac 0.25"),
    ("train", "a_lenet_frac50", "--model a_lenet --frac 0.5"),
    ("train", "a_dropout", f"--model a_dropout {E40}"),
    ("train", "a_dropout_nodrop", f"--model a_dropout --no-dropout --tag nodrop {E40}"),
    ("train", "a_dropout_aug", f"--model a_dropout --augment --tag aug {E40}"),
    # N3: lặp lại với 2 seed khởi tạo khác
    *[x for sd in (43, 44) for x in (("train", f"a_dropout_seed{sd}", f"--model a_dropout {E40} --seed {sd} --tag seed{sd}"),
                                     ("train", f"a_dropout_nodrop_seed{sd}", f"--model a_dropout --no-dropout {E40} --seed {sd} --tag nodrop_seed{sd}"))],
]
_done = {name for _, name, _ in TRAIN}
L2_TRAIN = [("train", run, " ".join(["--model", m, *args])) for m in ("a_lenet", "a_dropout")
            for run, args in CNN_RUNS[m]["cells"].values() if run not in _done]      # các ô còn lại của lưới L2

STEPS = ["D1",                                                   # bước 1: rò rỉ do tăng cường trước khi chia
         "M1", "M2", "M3", "M4", "M5", "M6", "P1", "P2", "P3", "P4",   # bước 2: đặc trưng màu, KNN
         "S1", "S2", "S2V2",                                     # bước 7 và 13 cũ: phân đoạn tách nền; S2V2 dùng mask mô hình nền bậc hai (core.segmentation tự tính và cache)
         *TRAIN, "N1", "N3",                                     # bước 4-5: CNN học từ đầu
         "E2_aug_tac_gia",                                       # bước 11: nhánh T (cần data/aug_author/, xem scripts/download_data.sh)
         "D2", "L1-QD", *L2_TRAIN, "L2-QD"]                      # bước 15: D2, lưới đầy đủ
STEPS_NEW = ["L5", "L6", "L7"]                                   # thí nghiệm bổ sung (A.3), chỉ chạy với --new
OUTPUTS = ["results/environment_quocduy.txt", "results/cnn/a_lenet*/", "results/cnn/a_dropout*/", "checkpoints/a_lenet*/", "checkpoints/a_dropout*/"]

if __name__ == "__main__":
    from ...run import main
    main(["--who", "quocduy", *sys.argv[1:]])

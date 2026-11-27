"""Các bước của Nguyễn Anh Khoa, theo thứ tự chạy: python -m src.run --who khoa  (hoặc python -m src.experiments.khoa).

STEPS: mã thí nghiệm (xem python -m src.run --list) hoặc ("train", tên run, tham số của src.models.cnn.train).
Lệnh train luôn kèm --resume: run đã có trong checkpoints/ thì dùng lại trọng số, không huấn luyện lại.
STEPS_NEW: mã bổ sung L4-L9 (python -m src.run --who khoa --new).
OUTPUTS: những gì người này ghi ngoài thư mục của các mã thí nghiệm (run CNN của mình).
"""
import sys

from ..chung.grid import CNN_RUNS

TRAIN = [   # bước 4-5 của scripts/run_all.sh cũ
    ("train", "a_vgg16", "--model a_vgg16"),
    ("train", "a_vgg16_lr1e-3", "--model a_vgg16 --lr 1e-3 --tag lr1e-3"),
    ("train", "a_vgg16_frac25", "--model a_vgg16 --frac 0.25"),
    ("train", "a_vgg16_frac50", "--model a_vgg16 --frac 0.5"),
    ("train", "b_mobilenetv3_s1", "--model b_mobilenetv3 --stage 1"),
    ("train", "b_mobilenetv3", "--model b_mobilenetv3 --stage 2 --lr 1e-5 --augment --train-eval"),
    ("train", "b_mobilenetv3_lr1e-4", "--model b_mobilenetv3 --stage 2 --lr 1e-4 --augment --tag lr1e-4"),
    ("train", "b_mobilenetv3_lr1e-3", "--model b_mobilenetv3 --stage 2 --lr 1e-3 --augment --tag lr1e-3"),
    ("train", "b_mobilenetv3_noaug", "--model b_mobilenetv3 --stage 2 --lr 1e-5 --tag noaug --train-eval"),
    ("train", "b_mobilenetv3_s1_frac25", "--model b_mobilenetv3 --stage 1 --frac 0.25"),
    ("train", "b_mobilenetv3_frac25", "--model b_mobilenetv3 --stage 2 --lr 1e-5 --augment --frac 0.25"),
    ("train", "b_mobilenetv3_s1_frac50", "--model b_mobilenetv3 --stage 1 --frac 0.5"),
    ("train", "b_mobilenetv3_frac50", "--model b_mobilenetv3 --stage 2 --lr 1e-5 --augment --frac 0.5"),
    ("train", "b_resnet50_s1", "--model b_resnet50 --stage 1"),
    ("train", "b_resnet50", "--model b_resnet50 --stage 2 --lr 1e-5 --augment"),
]
FLAG = {"cw": "--class-weight", "os": "--oversample", "minaug": "--minority-aug"}
IMBALANCE = [x for m, f in FLAG.items() for x in (     # bước 6: run gốc của I2 là biến thể chốt ở bước 5
    ("train", f"a_vgg16_lr1e-3_{m}", f"--model a_vgg16 --lr 1e-3 {f} --tag lr1e-3_{m}"),
    ("train", f"b_mobilenetv3_lr1e-4_{m}", f"--model b_mobilenetv3 --stage 2 --lr 1e-4 --augment {f} --tag lr1e-4_{m}"))]
_done = {name for _, name, _ in TRAIN}
L2_TRAIN = [("train", run, " ".join(["--model", m, *args])) for m in ("a_vgg16", "b_mobilenetv3", "b_resnet50")
            for run, args in CNN_RUNS[m]["cells"].values() if run not in _done]      # các ô còn lại của lưới L2

STEPS = [*TRAIN, "N4BN", "N2", "N4", "N5", "N6", "N7", "N8",   # bước 4-5: transfer learning, hướng B, các phép đo
         *IMBALANCE, "I1", "I2",                               # bước 6: mất cân bằng
         "S2CNN",                                              # bước 7: S2 với CNN
         "E3_bai_bao",                                         # bước 12: nhánh B (cần PyTorch, data/aug_author/)
         "S2V2CNN",                                            # bước 13: kiểm tra lại S2 (CNN) bằng mask mới
         *L2_TRAIN, "L2-K"]                                    # bước 15: lưới đầy đủ
STEPS_NEW = ["L8a", "L8c", "L9", "L8b", "L8d"]                # thí nghiệm bổ sung (A.3), chỉ chạy với --new; L8b cần L8a, L8d cần L8a-c
OUTPUTS = ["results/environment_khoa.txt", "results/cnn/a_vgg16*/", "results/cnn/b_*/", "checkpoints/a_vgg16*/", "checkpoints/b_*/"]

if __name__ == "__main__":
    from ...run import main
    main(["--who", "khoa", *sys.argv[1:]])

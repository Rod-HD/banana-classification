"""Chạy thí nghiệm theo người phụ trách hoặc theo mã.

    python -m src.run --list                    # mọi mã thí nghiệm: chủ, tên, module
    python -m src.run --who quocduy             # các bước của một người (quocduy | thaiduy | khoa | chung)
    python -m src.run --who chung-truoc         # nửa đầu phần chung (môi trường, chia dữ liệu); chung-sau: tổng hợp, báo cáo, slide
    python -m src.run M1 M2 S2                  # một vài mã
    python -m src.run --who khoa --dry-run      # chỉ in danh sách bước, không chạy
    python -m src.run --who thaiduy --new       # thí nghiệm bổ sung L4-L9 của một người (STEPS_NEW); thêm --dry-run: in số cấu hình/ô
    python -m src.run L4a --dry-run             # mã mới (L4a ... L9): --dry-run chạy module ở chế độ chỉ in cấu hình/ô sẽ chạy
    python -m src.run --owners                  # ghi results/OWNERS.md (mã → chủ → nơi ghi; ai đọc kết quả của ai)

Mỗi bước chạy trong một tiến trình riêng (như scripts/run_all.sh cũ), log nối vào logs/<bước>.log (mỗi lần chạy một dòng mốc thời gian).
Danh sách bước của mỗi người: STEPS trong src/experiments/<người>/__main__.py (STEPS_NEW: mã bổ sung, chỉ chạy với --new).
--who quocduy|thaiduy|khoa (kể cả --new) chạy trước một bước ghi cấu hình máy vào results/environment_<người>.txt.
Mã bổ sung chạy lại là chạy tiếp: cấu hình/run đã có trong results/ được bỏ qua.
Lệnh huấn luyện CNN dùng --resume: run đã xong thì dùng lại trọng số trong checkpoints/, không huấn luyện lại.
"""
from __future__ import annotations

import argparse
import importlib
import os
import re
import subprocess
import sys
from datetime import datetime

from .config import LOG_DIR, ROOT
from .core.experiment import REGISTRY, load_all

WHO = ("quocduy", "thaiduy", "khoa", "chung")
NOISE = re.compile(r"^(WARNING|I0000|W0000|E0000)|oneDNN|cpu_feature|To enable")     # dòng log của TensorFlow, không in ra màn hình
SEL, LENET, DROP = "results/select_traditional/selected.json", "results/cnn/a_lenet*/", "results/cnn/a_dropout*/"
# Mã nào đọc kết quả của NGƯỜI KHÁC (ghi tay: registry chỉ khai báo nơi ghi; soát bằng grep RESULTS_DIR/meta/step45_run trong
# src/experiments/<người>/). Chủ của file đọc suy bằng owners_of. Bước chung-sau đọc kết quả của mọi người nên không liệt kê.
READS = {
    "D2": [SEL], "E2_aug_tac_gia": [SEL],                    # quocduy đọc cấu hình truyền thống đã chốt của thaiduy
    "L3": ["results/L1/records/mau.json"],                   # thaiduy đọc họ màu của L1-QD
    "N2": [LENET], "N5": [DROP], "N6": [LENET, DROP, "checkpoints/a_lenet*/", "checkpoints/a_dropout*/"],
    "N7": [SEL], "N8": [SEL, LENET, DROP], "I1": [SEL, LENET, DROP], "I2": [SEL],   # khoa đọc run CNN của quocduy, cấu hình của thaiduy
    "L4a": ["results/L1/records/mau.json"],                  # thaiduy: L1 họ màu để so (L4a)
    "L5": ["results/L1/records/canh.json", "results/L1/records/hog.json", "results/L1/records/ghep.json", SEL],   # quocduy: L1 các họ khác làm mức "toàn ảnh" và cấu hình đã chốt cho quy tắc chọn (L5)
    "L6": [SEL], "L9": [SEL],                                # cấu hình đã chốt của thaiduy cho quy tắc chọn
}


def steps_of(who: str, new: bool = False) -> list:
    if who == "chung":
        return steps_of("chung-truoc", new) + steps_of("chung-sau", new)
    m = importlib.import_module(f"src.experiments.{who.split('-')[0]}.__main__")
    if new:
        return [] if who == "chung-sau" else list(getattr(m, "STEPS_NEW", []))
    return m.STEPS_SAU if who == "chung-sau" else m.STEPS


def command(step, dry: bool = False) -> tuple[list[str], str]:
    """(argv sau `python`, tên file log) của một bước: mã thí nghiệm, ("train", run, tham số) hoặc ("python", module, tham số).
    dry với mã mới: thêm --dry-run (module chỉ in cấu hình/ô sẽ chạy)."""
    if isinstance(step, str):
        e = REGISTRY[step]
        return ["-m", e.module, *e.argv, *(["--dry-run"] if dry and e.new else [])], f"{e.module.split('.')[-1]}_{step}"
    kind, name, *args = step
    if kind == "train":
        return ["-m", "src.models.cnn.train", *args[0].split(), "--resume"], f"cnn_{name}"
    return ["-m", name, *(args[0].split() if args else [])], name.split(".")[-1]


def run_step(step, dry: bool):
    argv, log = command(step, dry)
    print(">>> python " + " ".join(argv), flush=True)
    if dry and isinstance(step, str) and REGISTRY[step].new:    # chỉ in, không ghi log, không ghi results/
        env = dict(os.environ, PYTHONUTF8="1", TF_CPP_MIN_LOG_LEVEL="2")
        if subprocess.run([sys.executable, *argv], cwd=ROOT, env=env).returncode != 0:
            raise SystemExit(f"--dry-run lỗi: python {' '.join(argv)}")
        return
    if dry:
        return
    LOG_DIR.mkdir(exist_ok=True)
    env = dict(os.environ, PYTHONHASHSEED="42", TF_CPP_MIN_LOG_LEVEL="2", PYTHONUTF8="1")
    with open(LOG_DIR / f"{log}.log", "a", encoding="utf-8") as f:        # nối: chạy tiếp sau khi ngắt không mất log lần trước
        f.write(f"\n===== {datetime.now():%Y-%m-%d %H:%M:%S} python {' '.join(argv)}\n")
        p = subprocess.Popen([sys.executable, *argv], cwd=ROOT, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                             text=True, encoding="utf-8", errors="replace")
        for line in p.stdout:
            f.write(line)
            if not NOISE.search(line):
                print(line, end="", flush=True)
    if p.wait() != 0:
        raise SystemExit(f"bước lỗi (mã {p.returncode}): python {' '.join(argv)}; xem logs/{log}.log")


def write_owners():
    """results/OWNERS.md: mỗi mã thí nghiệm một chủ, kèm các mẫu đường dẫn nó ghi; file nằm dưới nhiều mẫu thuộc về mẫu cụ thể nhất."""
    from .config import RESULTS_DIR
    from .core.experiment import extra_outputs
    L = ["# Chủ của từng mã thí nghiệm", "",
         "File này do `python -m src.run --owners` sinh từ registry (`@experiment` trong `src/experiments/<người>/`). "
         "Một file nằm dưới nhiều mẫu thì thuộc về mẫu cụ thể nhất (ví dụ `results/L1/records/mau.json` thuộc L1-QD dù nằm trong `results/L1/` của bước chung). "
         "Kiểm tra: `python -m tests.test_registry`.", "",
         "| Mã | Chủ | Module | Nội dung | Ghi vào |", "|---|---|---|---|---|"]
    for e in sorted(REGISTRY.values(), key=lambda e: (WHO.index(e.owner), e.module)):
        L.append(f"| {e.code} | {e.owner} | `{e.module}` | {e.title} | {', '.join(f'`{p}`' for p in e.outputs)} |")
    L += ["", "Ghi thêm ngoài các mã thí nghiệm (khai báo `OUTPUTS` trong `src/experiments/<người>/__main__.py`):", "",
          "| Chủ | Ghi vào |", "|---|---|"]
    L += [f"| {w} | {', '.join(f'`{p}`' for p in ps)} |" for w, ps in extra_outputs().items() if ps]
    from .core.experiment import owners_of
    L += ["", "## Ai đọc kết quả của ai", "",
          "Các mã dưới đây đọc file do người khác ghi (bảng `READS` trong `src/run.py`). Chạy riêng phần của một người được vì các file này "
          "đã commit; khi chạy lại toàn bộ, người ghi phải chạy trước (hoặc pull) rồi mới chạy mã đọc.", "",
          "| Mã đọc | Chủ mã | Đọc file (chủ file) |", "|---|---|---|"]
    of = lambda p: ", ".join(sorted(owners_of(p.replace("*", "") + ("x" if p.endswith("/") else ""))[0]))   # mẫu thư mục: thử một file bên trong
    L += [f"| {c} | {REGISTRY[c].owner} | {', '.join(f'`{p}` ({of(p)})' for p in ps)} |" for c, ps in READS.items()]
    out = RESULTS_DIR / "OWNERS.md"
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    print("đã ghi", out)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("codes", nargs="*", help="mã thí nghiệm (xem --list)")
    ap.add_argument("--who", choices=[*WHO, "chung-truoc", "chung-sau"])
    ap.add_argument("--list", action="store_true", help="in danh sách mã thí nghiệm")
    ap.add_argument("--dry-run", action="store_true", help="chỉ in các bước sẽ chạy (mã mới: in cả cấu hình/ô)")
    ap.add_argument("--new", action="store_true", help="với --who: chạy các mã bổ sung L4-L9 của người đó (STEPS_NEW) thay cho STEPS")
    ap.add_argument("--owners", action="store_true", help="ghi results/OWNERS.md (mã → chủ → nơi ghi) từ registry")
    a = ap.parse_args(argv)
    load_all()
    if a.owners:
        return write_owners()
    if a.list:
        print(f"{'Mã':18s} {'Chủ':8s} {'Module':42s} Nội dung")
        for e in sorted(REGISTRY.values(), key=lambda e: (WHO.index(e.owner), e.module)):
            print(f"{e.code:18s} {e.owner:8s} {e.module:42s} {e.title}{'  [mới, --new]' if e.new else ''}")
        return
    bad = [c for c in a.codes if c not in REGISTRY]
    if bad:
        ap.error(f"mã không có: {bad}; xem --list")
    if a.new and not a.who:
        ap.error("--new đi cùng --who")
    steps = (steps_of(a.who, a.new) if a.who else []) + a.codes
    if a.who in WHO[:3]:            # mỗi người chạy trên máy riêng: ghi cấu hình máy vào results/environment_<người>.txt
        steps = [("python", "src.experiments.chung.env_info", f"--who {a.who}")] + steps
    if not steps:
        ap.error(f"{a.who} không có mã bổ sung (STEPS_NEW)" if a.new else "cần --who, --list hoặc ít nhất một mã")
    for s in steps:
        run_step(s, a.dry_run)


if __name__ == "__main__":
    main()

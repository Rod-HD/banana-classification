"""T11: kiểm tra registry thí nghiệm (assert thuần): python -m tests.test_registry

1. Mọi mã trong summarize.ORDER có trong registry; mỗi mã đúng một chủ
   (decorator báo lỗi nếu một mã đăng ký ở hai module).
2. Chủ suy từ thư mục: mã trong src/experiments/<người>/ thuộc người đó; STEPS của mỗi người chỉ gồm mã của chính
   người đó, lệnh train của mỗi người chỉ ghi vào results/cnn/ và checkpoints/ của run người đó sở hữu;
   mã mới (lưới bổ sung) chỉ nằm trong STEPS_NEW.
3. Mọi file đang có trong results/ đều có chủ theo mẫu khớp cụ thể nhất, và ở mức đó chỉ có một chủ:
   tập file ghi của ba người đôi một rời nhau, không ai ghi đè file tổng hợp của bước chung.
4. results/L1/records/<họ>.json nối theo thứ tự cho lại đúng nội dung results/L1/metrics.json (dùng đúng hàm merge_l1).
"""
import importlib
import json
import shutil
import tempfile
from pathlib import Path

from src.config import RESULTS_DIR, ROOT
from src.core import experiment as X
from src.experiments.chung.summarize import ORDER

R = X.load_all()

# 1
missing = [c for c in ORDER if c not in R]
assert not missing, f"mã trong summarize.ORDER chưa đăng ký: {missing}"
assert all(e.owner in (*X.OWNERS, "chung") for e in R.values())

# 2
steps = {}
for w in (*X.OWNERS, "chung"):
    m = importlib.import_module(f"src.experiments.{w}.__main__")
    steps[w] = list(m.STEPS) + list(getattr(m, "STEPS_SAU", [])) + list(getattr(m, "STEPS_NEW", []))
    assert all(R[s].new for s in getattr(m, "STEPS_NEW", [])), f"{w}: STEPS_NEW chỉ gồm mã mới"
    assert not any(isinstance(s, str) and R[s].new for s in m.STEPS), f"{w}: mã mới phải nằm trong STEPS_NEW"
    for s in steps[w]:
        if isinstance(s, str):
            assert s in R, f"{w}: bước {s} không có trong registry"
            assert R[s].owner == w, f"{w}: bước {s} thuộc {R[s].owner}"
            assert R[s].module.startswith(f"src.experiments.{w}."), (s, R[s].module)
        elif s[0] == "train":
            for p in (f"results/cnn/{s[1]}/metrics.json", f"checkpoints/{s[1]}/best.keras"):
                o, _ = X.owners_of(p)
                assert o == {w}, f"{w}: run {s[1]} ghi {p}, chủ theo mẫu là {o}"
codes = [s for ss in steps.values() for s in ss if isinstance(s, str)]
assert len(codes) == len(set(codes)), "một mã nằm trong STEPS của hai người"
alias = {"P6"}                                               # P6 do bước P5 ghi ra
not_run = sorted(set(R) - set(codes) - alias)
assert not not_run, f"mã không nằm trong STEPS của ai: {not_run}"

# 3
files = sorted(p.relative_to(ROOT).as_posix() for p in RESULTS_DIR.rglob("*") if p.is_file())
by_owner, orphan, clash = {}, [], []
for f in files:
    o, src = X.owners_of(f)
    if not o:
        orphan.append(f)
    elif len(o) > 1:
        clash.append((f, sorted(o), src))
    else:
        by_owner.setdefault(next(iter(o)), set()).add(f)
assert not orphan, f"{len(orphan)} file trong results/ không có chủ: {orphan[:10]}"
assert not clash, f"{len(clash)} file có hai chủ ở cùng mức: {clash[:5]}"
people = [by_owner.get(w, set()) for w in X.OWNERS]
assert all(not (a & b) for i, a in enumerate(people) for b in people[i + 1:])

# 4
from src.experiments.chung import grid as G
tmp = Path(tempfile.mkdtemp(prefix="banana_reg_"))
try:
    shutil.copytree(RESULTS_DIR / "L1" / "records", tmp / "L1" / "records")
    import src.core.report_utils as RU
    G.RESULTS_DIR, RU.RESULTS_DIR = tmp, tmp
    G.merge_l1()
    def txt(d):
        # read_text: bỏ khác biệt CRLF/LF giữa Windows và Linux
        return (d / "L1" / "metrics.json").read_text(encoding="utf-8")
    assert txt(tmp) == txt(RESULTS_DIR), "gộp records/ khác metrics.json"
    n = len(json.loads((tmp / "L1" / "metrics.json").read_text(encoding="utf-8")))
finally:
    G.RESULTS_DIR = RU.RESULTS_DIR = RESULTS_DIR
    shutil.rmtree(tmp, ignore_errors=True)

# mọi cờ src.run truyền cho module (vd. --only) phải có trong module đó
for e in R.values():
    src = (ROOT / (e.module.replace(".", "/") + ".py")).read_text(encoding="utf-8")
    missing = [a for a in e.argv if a.startswith("--") and f'"{a}"' not in src]
    assert not missing, (e.code, e.module, missing)

print(f"test_registry: ok ({len(R)} mã; {len(files)} file trong results/: "
      + ", ".join(f"{w} {len(by_owner.get(w, ()))}" for w in (*X.OWNERS, "chung"))
      + f"; L1 gộp {n} bản ghi giống từng ký tự)")

"""T9: import mọi module của src/ và app/core.py, chạy `--help` cho mọi module có argparse (assert thuần):
python -m tests.test_smoke

Module có khối `if __name__ == "__main__"` nhưng không có argparse (core/stress, chung/env_info, features/hog,
reporting/build_latex) bị bỏ qua ở phần `--help`, vì với chúng `--help` sẽ chạy thật và ghi file.
"""
import importlib
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from src.config import ROOT

t0 = time.time()
files = {".".join(p.relative_to(ROOT).with_suffix("").parts).removesuffix(".__init__"): p
         for p in sorted((ROOT / "src").rglob("*.py"))}
for m in [*files, "app.core"]:
    importlib.import_module(m)

text = {m: p.read_text(encoding="utf-8") for m, p in files.items()}
cli = [m for m, s in text.items()
       if not m.endswith("__main__") and "ArgumentParser" in s and '__name__ == "__main__"' in s]
env = dict(os.environ, PYTHONUTF8="1", TF_CPP_MIN_LOG_LEVEL="2")


def help_(m):
    return subprocess.run([sys.executable, "-m", m, "--help"], cwd=ROOT, env=env, capture_output=True, text=True,
                          encoding="utf-8", errors="replace")


with ThreadPoolExecutor(8) as ex:
    res = dict(zip(cli, ex.map(help_, cli)))
bad = {m: r.stderr[-500:] for m, r in res.items() if r.returncode != 0 or "usage" not in r.stdout}
assert not bad, bad
print(f"T9 qua ({time.time() - t0:.0f} s): import {len(files) + 1} module, --help {len(cli)} module có argparse")

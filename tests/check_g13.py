"""Tiêu chí G13 của kế hoạch v2: results/ chỉ khác bản đối chứng v1 ở các file được phép: python -m tests.check_g13

Danh sách được phép đọc từ _v2_work/G13_allowed.md (các dòng "- `đường dẫn`", tính từ results/, kết thúc bằng "/" là cả thư mục,
có "*" là mẫu fnmatch, ví dụ environment_*.txt).
Lỗi khi: file khác bản đối chứng (so từng byte) hoặc file mới mà không có trong danh sách; file của bản đối chứng bị mất;
mục trong danh sách không có trong results/. Số trong các bảng được đổi do tests/check_g6.py kiểm.
"""
from __future__ import annotations

import filecmp
from fnmatch import fnmatchcase
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# bản đối chứng nằm ngoài repo; máy không có thì các bài cần nó in "bỏ qua". V1_SNAPSHOT: đặt chỗ khác (hoặc giả lập máy không có)
SNAPSHOT = Path(os.environ.get("V1_SNAPSHOT", ROOT.parent / "_v1_snapshot_2026-11-26" / "results"))
ALLOWED_MD = ROOT.parent / "_v2_work" / "G13_allowed.md"


def allowed(md: Path = ALLOWED_MD) -> list[str]:
    return re.findall(r"^- `([^`]+)`\s*$", md.read_text(encoding="utf-8"), re.M)


def check(results: Path, snapshot: Path = SNAPSHOT, allow: list[str] | None = None) -> tuple[list[str], list[str]]:
    """(các file khác/mới, danh sách lỗi)."""
    allow = allowed() if allow is None else allow
    ok = lambda rel: any(fnmatchcase(rel, a) or (a.endswith("/") and rel.startswith(a)) for a in allow)
    rel = lambda f, base: f.relative_to(base).as_posix()
    new = {rel(f, results) for f in results.rglob("*") if f.is_file()}
    old = {rel(f, snapshot) for f in snapshot.rglob("*") if f.is_file()}
    changed = sorted(r for r in new if r not in old or not filecmp.cmp(results / r, snapshot / r, shallow=False))
    bad = [f"khác bản đối chứng, không có trong danh sách: {r}" for r in changed if not ok(r)]
    bad += [f"mất file của bản đối chứng: {r}" for r in sorted(old - new)]
    bad += [f"mục trong danh sách không có trong results/: {a}" for a in allow if "*" not in a and not (results / a).exists()]  # mẫu: file chỉ có khi thành viên chạy trên máy riêng
    return changed, bad


if __name__ == "__main__":
    sys.path.insert(0, str(ROOT))
    from src.config import RESULTS_DIR
    lack = [str(x) for x in (SNAPSHOT, ALLOWED_MD) if not x.exists()]
    if lack:
        print(f"check_g13: bỏ qua: thiếu {', '.join(lack)} (nằm ngoài repo, chỉ có trên máy đã làm đợt v2)")
        sys.exit(0)
    changed, bad = check(RESULTS_DIR, SNAPSHOT)
    for b in bad:
        print("LỖI", b)
    print(f"check_g13: {'ok' if not bad else 'KHÔNG QUA'} ({len(allowed())} mục được phép; {len(changed)} file khác hoặc mới so với bản đối chứng)")
    sys.exit(1 if bad else 0)

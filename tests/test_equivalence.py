"""Kiểm tra tương đương: code sau tái cấu trúc phải cho đúng kết quả của code cũ (mục E.5 của kế hoạch v2).
Không huấn luyện: chỉ tính đặc trưng, học lại LogReg/KNN vài giây, suy luận bằng trọng số đã lưu; mọi file ghi ra nằm ở thư mục tạm.

    python -m tests.test_equivalence                  # T1-T8, T10
    python -m tests.test_equivalence T1 T2 T8         # chỉ vài kiểm tra
    python -m tests.test_equivalence --make-golden    # sinh tests/golden/ (chỉ chạy trên code cũ, bước G0)

T1 đặc trưng trên 8 ảnh | T2 tên file cache | T3 4 cấu hình truyền thống | T4 5 CNN | T5 L1 trên 2 bộ đặc trưng
T6 bảng dựng lại không tính toán | T7 bảng L2 | T8 bỏ qua từ G10 (xem dưới) | T10 demo
T6, T7 so với bản đối chứng _v1_snapshot_2026-11-26/results (chép trước khi sửa code). Bản đối chứng nằm ngoài repo: máy không có thì
T6, T7 in "bỏ qua" (thoát 0), còn T3, T4 so dự đoán với results/final/test_predictions.npz của repo thay cho bản đối chứng.

Từ G8 (dựng lại slide theo dàn ý mục C.2 của kế hoạch v2), golden/slides.tex không còn dùng được: nội dung slide đổi có chủ ý.
T8 chỉ còn kiểm report.md. Phần slide thay bằng tests/test_slides.py (số trên slide khớp JSON nguồn, 64 trang chính, mỗi phương pháp
có slide ý tưởng và slide cách áp dụng, mỗi mô hình một slide phân tích lỗi, khóa slide trong params tồn tại). Không sinh lại golden.

Từ G10 (viết lại báo cáo theo mục D của kế hoạch v2: mục 4 tách "ý tưởng" và "cách nhóm áp dụng", mục 5.3, 5.11, 5.14, 5.16 mới,
tài liệu tham khảo, khai báo dùng AI), golden/report.md cũng không còn so được từng byte: T8 không còn so gì và chỉ in lý do.
report.md thay bằng tests/test_report.py (report.md đúng là bản dựng từ template hiện tại; mọi số 4 chữ số gõ trong bài có trong
file kết quả mà mục đó dẫn tới; trích dẫn [n] khớp danh mục 7.1; không còn tên module cũ; mục 5.16 in "(chưa chạy)" đúng chỗ).

Từ G6 (định dạng 4 chữ số thập phân) trở đi, T6 và T8 so theo cách mới (không sinh lại golden, không nới chung chung):
- T6: các file G6 được phép đổi (tests/check_g6.G6_FILES, liệt kê đích danh: final/table.md, select_traditional/table_selected.md,
  5 bảng L1, 3 file L3; từ G12 thêm summary.md và các bảng chung cnn/table_runs.md, final/table_error_context.md,
  final/table_near_duplicates.md, so_sanh_nhanh/table_*.md, so_sanh_nhanh/G/table.md; cùng EXTRA_FILES cnn/summary_rows.json,
  summary.csv có thêm dòng của 11 run L2 mà bảng cũ thiếu) được kiểm bằng tests/check_g6.check (phần chữ giống bản đối chứng; mỗi số đổi là bản 4 chữ số của số cũ và
  trùng JSON nguồn của đúng ô). Mọi file .md/.json/.csv khác vẫn phải giống bản đối chứng từng byte.
- T8 (từ G6 tới trước G10; nay bỏ, xem trên): slide .tex và report.md dựng từ các bảng đó nên đổi số chữ số. Cách "làm tròn mọi số về 3 chữ số ở hai bên rồi so từng byte"
  không dùng được: golden làm tròn thẳng từ số gốc, bản mới làm tròn hai lần (4 rồi 3) nên lệch 0.001 ở các số có chữ số thứ tư là 5
  (ví dụ 0.98745: golden 0.987, 4 chữ số 0.9875, làm tròn lại 0.988; 26 dòng slide và 22 dòng report gặp ca này). Thay bằng: bỏ số thập
  phân đi thì hai bên giống từng byte; từng số giống hệt, hoặc golden 3 chữ số, bản mới 4 chữ số và lệch không quá 0.0005 (đúng sai số
  của hai lần làm tròn).
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
GOLDEN = ROOT / "tests" / "golden"
# bản đối chứng nằm ngoài repo; máy không có thì các bài cần nó in "bỏ qua". V1_SNAPSHOT: đặt chỗ khác (hoặc giả lập máy không có)
SNAPSHOT = Path(os.environ.get("V1_SNAPSHOT", ROOT.parent / "_v1_snapshot_2026-11-26" / "results"))
# T6: các lệnh dựng lại bảng từ kết quả đã lưu (module, tham số)
# Thứ tự theo STEPS_SAU của src/experiments/chung/__main__.py; summarize chép nguyên văn các bảng khác nên phải đứng cuối (review G6/G7, lỗi 2).
# Từ G6: final_eval --tables, select --tables; từ G12: grid --only RUNS, pipeline --tables, compare_arms --tables (bảng chung sang 4 chữ số).
REBUILD = [("src.experiments.thaiduy.select", ["--tables"]), ("src.experiments.chung.grid", ["--only", "RUNS"]),
           ("src.experiments.chung.grid", ["--only", "L1", "--tables"]), ("src.experiments.thaiduy.grid", ["--only", "L3"]),
           ("src.experiments.chung.final_eval", ["--tables"]), ("src.experiments.chung.error_analysis", []),
           ("src.experiments.chung.pipeline", ["--tables"]), ("src.experiments.chung.compare_arms", ["--tables"]),
           ("src.experiments.chung.hand_calc", []), ("src.experiments.chung.summarize", [])]
# T7: bảng L2 của từng mô hình (hai người) rồi bảng tổng (chung); results/L2 bị xóa trước để mọi file đều phải được sinh lại
L2_CMDS = [("src.experiments.quocduy.cnn_scratch", ["--only", "L2-QD"]), ("src.experiments.khoa.cnn_pretrained", ["--only", "L2-K"]),
           ("src.experiments.chung.grid", ["--only", "L2"])]

# đặc trưng của T1: (tên khóa, tên đặc trưng, tham số). Tham số rỗng = giá trị mặc định của hàm (bắt được khi mặc định bị đổi)
FEATS = [("rgb_hist", "rgb_hist", {}), ("hsv_hist", "hsv_hist", {}), ("hs_hist", "hs_hist", {}), ("moments", "moments", {}),
         ("dominant", "dominant", {}), ("ccv", "ccv", {}), ("quant_hist", "quant_hist", {}), ("edge_default", "edge", {}),
         *[(f"edge_{op}", "edge", {"op": op}) for op in ("roberts", "prewitt", "sobel", "laplacian")],
         ("hog", "hog", {"size": (64, 128), "cell": 8, "bins": 9}), ("hog_default", "hog", {}),
         ("hog_nonorm", "hog", {"size": (64, 128), "norm": "none"}), ("hog_128", "hog", {"size": (128, 128)})]


def eight_images():
    from src.core.data import list_images, load_all_images
    df = list_images()
    idx = df.groupby("label_id").head(2)["idx"].values
    return np.stack([load_all_images(256)[i] for i in idx])


def t1_features():
    from src.features import compute
    imgs = eight_images()
    return {k: compute(n, imgs, n_jobs=1, **p) for k, n, p in FEATS}


def t2_cache_names():
    """Tên file cache mà các bộ đặc trưng đơn của L1 đọc (qua đúng đường gọi của lưới); trượt cache là lỗi, không tính lại."""
    import src.features.base as F          # extract() gọi compute() trong base.py: phải vá đúng module này
    from src.experiments.chung.grid import COLOR, SHAPE
    from src.models.traditional import features_all
    seen, load, comp = [], np.load, F.compute

    def rec(f, *a, **k):
        seen.append(Path(f).name)
        return load(f, *a, **k)

    def miss(*a, **k):
        raise AssertionError("cache trượt: extract() định tính lại đặc trưng")
    np.load, F.compute = rec, miss
    try:
        out = {}
        for name, part in {**COLOR, **SHAPE}.items():
            seen.clear()
            features_all({"parts": [part]})
            out[name] = [s for s in seen if s.startswith("feat_")]
    finally:
        np.load, F.compute = load, comp
    return out


def check(cond, msg):
    if not cond:
        raise AssertionError(msg)


class Skip(Exception):
    """Bài không chạy được trên máy này (thiếu bản đối chứng) hoặc đã bỏ có lý do: in "bỏ qua", không tính là lỗi."""


def need_snapshot():
    if not SNAPSHOT.exists():
        raise Skip(f"thiếu bản đối chứng {SNAPSHOT} (nằm ngoài repo, chỉ có trên máy đã làm đợt v2)")


def test_predictions() -> tuple:
    """Dự đoán test đã ghi: của bản đối chứng nếu có, không thì của repo (results/final/test_predictions.npz)."""
    from src.config import RESULTS_DIR
    f = SNAPSHOT / "final" / "test_predictions.npz"
    return (np.load(f), "bản đối chứng") if f.exists() else (np.load(RESULTS_DIR / "final" / "test_predictions.npz"), "results/final của repo")


def T1():
    g = np.load(GOLDEN / "features.npz")
    now = t1_features()
    check(set(g.files) == set(now), f"khác tập đặc trưng: {set(g.files) ^ set(now)}")
    bad = [k for k in now if not (now[k].dtype == g[k].dtype and np.array_equal(now[k], g[k]))]
    check(not bad, f"đặc trưng khác golden: {bad}")
    return f"{len(now)} đặc trưng × 8 ảnh trùng từng bit"


def T2():
    g = json.loads((GOLDEN / "cache_names.json").read_text(encoding="utf-8"))
    now = t2_cache_names()
    check(now == g, f"tên cache khác golden: {now} | {g}")
    from src.config import CACHE_DIR
    missing = [n for v in now.values() for n in v if not (CACHE_DIR / n).exists()]
    check(not missing, f"không có trong data/cache: {missing}")
    return f"{len(now)} tên file cache trùng golden và có trong data/cache/"


def T3():
    from src.config import RESULTS_DIR
    from src.core.data import dev_and_test
    from src.models.traditional import TraditionalModel
    dev, te = dev_and_test()
    idev, ydev, ite = dev["idx"].values, dev["label_id"].values, te["idx"].values
    sel = json.loads((RESULTS_DIR / "select_traditional" / "selected.json").read_text())
    npz, src = test_predictions()
    out = []
    for key in ("trad_color", "trad_edge", "trad_hog", "trad_fusion"):
        cfg = sel[key]
        m = TraditionalModel(cfg)
        X = m.features()
        p = m.fit(X[idev], ydev).predict(X[ite])
        check(np.array_equal(p, npz[key]), f"{key}: dự đoán test khác test_predictions.npz")
        r = m.cross_validate(X[idev], ydev)
        check(abs(r["macro_f1"] - cfg["cv_macro_f1"]) <= 1e-12 and abs(r["macro_f1_std"] - cfg["cv_macro_f1_std"]) <= 1e-12,
              f"{key}: CV {r['macro_f1']!r} khác selected.json {cfg['cv_macro_f1']!r}")
        out.append(f"{key} {r['macro_f1']:.4f}")
    return "; ".join(out) + f" (dự đoán so với {src})"


def T4():
    from src.models.cnn.predict import CNNModel
    from src.core.data import dev_and_test, load_all_images
    from src.models.cnn.runs import final_run
    te = dev_and_test()[1]
    imgs = np.stack([load_all_images(256)[i] for i in te["idx"].values])
    npz, src = test_predictions()
    out = []
    for m in ("a_lenet", "a_dropout", "a_vgg16", "b_mobilenetv3", "b_resnet50"):
        run = final_run(m)
        p = CNNModel(run)(imgs).argmax(1)
        check(np.array_equal(p, npz[m]), f"{m} ({run}): argmax khác test_predictions.npz ({int((p != npz[m]).sum())} ảnh)")
        out.append(f"{m}={run} sai {int((p != te['label_id'].values).sum())}")
    return "; ".join(out) + f" (dự đoán so với {src})"


def T5():
    from src.config import RESULTS_DIR
    from src.core.data import dev_and_test
    from src.experiments.chung.grid import COLOR, SHAPE, eval_set
    dev, te = dev_and_test()
    args = dev["idx"].values, dev["label_id"].values, te["idx"].values, te["label_id"].values
    old = json.loads((RESULTS_DIR / "L1" / "metrics.json").read_text(encoding="utf-8"))
    skip = {"fit_time_s", "predict_ms_per_image"}
    n = 0
    for name, fam, parts in [("Moment màu", "màu", [COLOR["Moment màu"]]), ("Hist H-S + HOG", "ghép", [COLOR["Hist H-S"], SHAPE["HOG"]])]:
        new = json.loads(json.dumps(eval_set(name, fam, parts, *args)))
        ref = [r for r in old if r["feature"] == name]
        check(len(new) == len(ref), f"{name}: {len(new)} cấu hình, L1 có {len(ref)}")
        for a, b in zip(new, ref):
            for k in set(a) | set(b):
                if k in skip:
                    continue
                va, vb = a.get(k), b.get(k)
                ok = abs(va - vb) <= 1e-12 if isinstance(va, float) and isinstance(vb, (int, float)) else va == vb
                check(ok, f"{name} {a['config']}: trường {k} {va!r} khác {vb!r}")
        n += len(new)
    return f"{n} cấu hình trùng results/L1/metrics.json tới 1e-12"


def _run_in(tmp: Path, module: str, args: list[str]):
    """Chạy `python -m module args` với results/ trỏ sang thư mục tạm (đổi src.config trước khi nạp mọi module khác)."""
    code = ("import sys, runpy; from pathlib import Path; import src.config as c; R = Path(sys.argv[1]); "
            "c.RESULTS_DIR = R; c.FIG_DIR = R / 'figures'; sys.argv = [sys.argv[2]] + sys.argv[3:]; "
            "runpy.run_module(sys.argv[0], run_name='__main__', alter_sys=True)")
    env = dict(os.environ, PYTHONUTF8="1", TF_CPP_MIN_LOG_LEVEL="2", PYTHONHASHSEED="42")
    r = subprocess.run([sys.executable, "-c", code, str(tmp), module, *args], cwd=ROOT, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
    check(r.returncode == 0, f"{module} {' '.join(args)} lỗi:\n{r.stdout[-1500:]}\n{r.stderr[-2500:]}")


# G4 đổi tên module: file kết quả có ghi lệnh sinh ra nó (summary.md) được so với bản đối chứng sau khi đổi đúng tên module đó
RENAMED = {b"python -m src.summarize`": b"python -m src.experiments.chung.summarize`"}


def _renamed(data: bytes) -> bytes:
    for old, new in RENAMED.items():
        data = data.replace(old, new)
    return data


def _diff_text(a: Path, b: Path, sub: str = "") -> list[str]:
    """Các file .md/.json/.csv trong a/sub khác (hoặc thiếu) so với b/sub."""
    out = []
    for f in sorted((a / sub).rglob("*")):
        if f.suffix in (".md", ".json", ".csv") and f.is_file():
            g = b / f.relative_to(a)
            if not g.exists() or _renamed(g.read_bytes()) != f.read_bytes():
                out.append(str(f.relative_to(a)))
    return out


def _with_results_copy(cmds, sub="", fresh=False, g6=False):
    """fresh: xóa results/<sub> của bản chép trước khi chạy, rồi đòi đủ mọi file .md/.json/.csv của bản đối chứng.
    g6: các file trong check_g6.G6_FILES kiểm bằng check_g6.check thay vì so từng byte; trả về thêm (số giá trị đổi, số giá trị giữ)."""
    need_snapshot()
    tmp = Path(tempfile.mkdtemp(prefix="banana_eq_"))
    try:
        shutil.copytree(SNAPSHOT, tmp / "results")
        if fresh:
            shutil.rmtree(tmp / "results" / sub)
        for m, a in cmds:
            _run_in(tmp / "results", m, a)
        bad = _diff_text(tmp / "results", SNAPSHOT, sub)
        if fresh:
            bad += [str(g.relative_to(SNAPSHOT)) + " (thiếu)" for g in sorted((SNAPSHOT / sub).rglob("*"))
                    if g.suffix in (".md", ".json", ".csv") and not (tmp / "results" / g.relative_to(SNAPSHOT)).exists()]
        n = sum(1 for f in (tmp / "results" / sub).rglob("*") if f.suffix in (".md", ".json", ".csv"))
        if g6:
            from tests.check_g6 import EXTRA_FILES, G6_FILES, check as check_g6
            bad = [b for b in bad if b.replace(os.sep, "/") not in G6_FILES + EXTRA_FILES]
            n_ch, n_same, prob = check_g6(tmp / "results", SNAPSHOT)
            check(not prob, f"file G6 không khớp JSON nguồn: {prob[:10]}")
        check(not bad, f"{len(bad)} file khác bản đối chứng: {bad[:20]}")
        return (n, n_ch, n_same) if g6 else n
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def T6():
    from tests.check_g6 import EXTRA_FILES, G6_FILES
    n, n_ch, n_same = _with_results_copy(REBUILD, g6=True)
    return (f"{len(REBUILD)} lệnh; {n - len(G6_FILES) - len(EXTRA_FILES)} file .md/.json/.csv giống bản đối chứng từng byte; "
            f"{len(G6_FILES)} file G6 + {len(EXTRA_FILES)} file thêm dòng run CNN: "
            f"{n_ch} giá trị đổi sang 4 chữ số đều trùng JSON nguồn, {n_same} giá trị giữ nguyên")


def T7():
    n = _with_results_copy(L2_CMDS, "L2", fresh=True)
    return f"{n} file của results/L2 giống bản đối chứng từng byte"


def t8_outputs() -> dict:
    """(slide .tex, report.md) do code hiện tại sinh, không ghi đè file thật."""
    import re
    from src.reporting.beamer_builder import build_tex
    from src.reporting.build_report import render
    from src.reporting.slides.build import COURSE, MEMBERS, TEACHER, TITLE, all_slides
    main_s, extra = all_slides()
    tmp = ROOT / "slides" / "_t8.tex"                    # cùng thư mục với bản thật để đường dẫn hình tương đối giống hệt
    try:
        tex = build_tex(main_s + extra, tmp, title=TITLE, subtitle=f"Đồ án môn {COURSE}",
                        author_tex=r" \\ ".join(f"{n} \\quad {m}" for n, m in MEMBERS), institute=f"Giảng viên hướng dẫn: {TEACHER}", date="")
    finally:
        tmp.unlink(missing_ok=True)
    tpl = (ROOT / "report" / "report_template.md").read_text(encoding="utf-8")
    md = render(re.sub(r"^<!--.*?-->\s*", "", tpl, flags=re.S))
    return {"slides.tex": tex.replace("_t8.tex", "bao-cao-do-an.tex"), "report.md": md}


def T8():
    """Từ G8 (slide) và G10 (báo cáo), cả hai bản golden đều không còn so được: nội dung đổi có chủ ý. Không sinh lại golden."""
    raise Skip("slide kiểm bằng tests/test_slides.py (từ G8), report.md kiểm bằng tests/test_report.py (từ G10); "
               "golden/slides.tex, golden/report.md giữ làm bản đối chứng của code cũ")


def T10():
    sys.path.insert(0, str(ROOT / "app"))
    import core
    from sklearn.metrics import accuracy_score, f1_score
    r = core.evaluate("trad_best", "test", "clean")
    got = f"macro-F1 {f1_score(r['y'], r['pred'], average='macro'):.4f}, accuracy {accuracy_score(r['y'], r['pred']):.4f}"
    rec = core.recorded_score("trad_best", "test", "clean")
    check(rec.startswith(got), f"demo cho {got}, đã ghi {rec}")
    return got


TESTS = {"T1": T1, "T2": T2, "T3": T3, "T4": T4, "T5": T5, "T6": T6, "T7": T7, "T8": T8, "T10": T10}


def _savez_fixed(path, arrays: dict):
    """Như np.savez nhưng ngày giờ trong zip cố định, để sinh lại golden cho file giống hệt từng byte."""
    import io
    import zipfile
    with zipfile.ZipFile(path, "w") as z:
        for k in sorted(arrays):
            buf = io.BytesIO()
            np.lib.format.write_array(buf, np.asarray(arrays[k]), allow_pickle=False)
            z.writestr(zipfile.ZipInfo(k + ".npy", date_time=(1980, 1, 1, 0, 0, 0)), buf.getvalue())


def make_golden():
    GOLDEN.mkdir(parents=True, exist_ok=True)
    _savez_fixed(GOLDEN / "features.npz", t1_features())
    (GOLDEN / "cache_names.json").write_text(json.dumps(t2_cache_names(), indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    for name, txt in t8_outputs().items():
        (GOLDEN / name).write_text(txt, encoding="utf-8", newline="\n")
    print("đã ghi", ", ".join(sorted(p.name for p in GOLDEN.iterdir())))


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if "--make-golden" in argv:
        return make_golden()
    import time
    todo = [t for t in argv if t in TESTS] or list(TESTS)
    failed = []
    for t in todo:
        t0 = time.perf_counter()
        try:
            msg = TESTS[t]()
            print(f"{t} qua ({time.perf_counter() - t0:.0f} s): {msg}", flush=True)
        except Skip as e:
            print(f"{t} bỏ qua: {e}", flush=True)
        except AssertionError as e:
            failed.append(t)
            print(f"{t} KHÔNG QUA ({time.perf_counter() - t0:.0f} s): {e}", flush=True)
    print("ok" if not failed else f"không qua: {failed}")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()

"""Đối chiếu số của các bảng đổi sang 4 chữ số thập phân (G6, bảng chung ở G12 của kế hoạch v2) với JSON nguồn: python -m tests.check_g6

So từng file trong G6_FILES (results/ hiện tại) với bản đối chứng v1 (_v1_snapshot_2026-11-26/results):
1. Bỏ hết số thập phân đi thì phần chữ còn lại giống từng byte (cùng dòng, cột, nhãn, thứ tự). Ngoại lệ: cnn/table_runs.md so theo
   cột "Run" (bản đối chứng thiếu 11 run của lưới L2 vì bảng không được dựng lại sau L2; dựng lại thì có đủ), summary.md (luật 4).
2. Mỗi ô có nguồn JSON (bảng cột -> khóa trong _expect) phải trùng ĐÚNG giá trị JSON của đúng dòng, đúng cột, làm tròn 4 chữ số
   (ô "a ± b": trung bình rồi ĐLC của cùng một bản ghi; ô KTC: hai đầu mút theo thứ tự). Ô không có nguồn thì số phải giữ nguyên
   như bản đối chứng. Số đổi nào cũng phải là bản 4 chữ số của số 3 chữ số cũ (lệch không quá 0.0005).
   Hai bảng accuracy không có JSON (table_near_duplicates, table_occlusion_split): ô phải đúng bằng k/n làm tròn 4 chữ số, n là số ảnh
   ghi trong dòng hoặc tên cột. Bảng không có JSON còn lại (TOL_ONLY: diện tích quả theo mask) chỉ kiểm luật 1 và "3 → 4, lệch ≤ 0.0005".
3. Không còn số nào đúng 3 chữ số thập phân, trừ siêu tham số viết sau dấu "=" (C=0.001) và cột "lr" của table_runs.
4. summary.md: mỗi dòng bảng có số thập phân phải có nguyên văn trong file bảng nguồn hiện tại (mọi dòng của các bảng nguồn đều phải có
   mặt), hoặc là dòng mục 6 khớp summary.csv; dòng bảng khác và dòng chữ giữ như bản đối chứng (trừ tên module, số dòng summary.csv).
5. cnn/summary_rows.json và summary.csv: giữ mọi dòng cũ theo đúng thứ tự, chỉ thêm dòng của các run mới trong table_runs.md.
T6 (tests/test_equivalence.py) gọi check() cho các file này (và EXTRA_FILES) thay vì so từng byte.
"""
from __future__ import annotations

import csv
import io
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# bản đối chứng nằm ngoài repo; máy không có thì các bài cần nó in "bỏ qua". V1_SNAPSHOT: đặt chỗ khác (hoặc giả lập máy không có)
SNAPSHOT = Path(os.environ.get("V1_SNAPSHOT", ROOT.parent / "_v1_snapshot_2026-11-26" / "results"))
NUM = re.compile(r"\d+\.\d+")
G6_FILES = ["final/table.md", "select_traditional/table_selected.md",
            *(f"L1/{n}.md" for n in ("table_knn", "table_matrix", "table_single", "table_top", "table_top_features")),
            "L3/table.md", "L3/table_short.md", "L3/metrics.json",
            # bảng chung dựng lại ở G12 (review G6/G7, quyết định 2)
            "cnn/table_runs.md", "final/table_error_context.md", "final/table_near_duplicates.md",
            *(f"so_sanh_nhanh/table_{n}.md" for n in ("arms", "models", "stress", "occlusion_split")), "so_sanh_nhanh/G/table.md",
            "summary.md"]
EXTRA_FILES = ["cnn/summary_rows.json", "summary.csv"]          # đổi vì table_runs.md có thêm run (luật 5)
TOL_ONLY = {"final/table_error_context.md"}
SUMMARY_SOURCES = ["final/table.md", "select_traditional/table_selected.md", "cnn/table_runs.md", "so_sanh_nhanh/table_arms.md",
                   "so_sanh_nhanh/table_models.md", "E3_bai_bao/table_protocols.md"]
SUMMARY_RENAME = ("python -m src.summarize`", "python -m src.experiments.chung.summarize`")
ARM_DIRS = {"G": "so_sanh_nhanh/G", "X-a": "E1_xu_ly/pipeline", "X-b": "E1_xu_ly/pipeline_b", "T": "E2_aug_tac_gia/khong_ro_ri"}
SHORT = {"trad_color": "Hist HSV + LogReg", "trad_edge": "Cạnh Roberts + KNN", "trad_hog": "HOG + LogReg", "trad_fusion": "Hist H-S + HOG + LogReg",
         **{k: k for k in ("a_lenet", "a_dropout", "a_vgg16", "b_mobilenetv3", "b_resnet50")}}
r4 = lambda x: round(float(x), 4)
nd = lambda s: len(s.split(".")[1])


def _load(f: Path):
    return json.loads(f.read_text(encoding="utf-8"))


def _expect(results: Path, rel: str):
    """Hàm (dòng: dict cột -> ô, số thứ tự dòng) -> dict cột -> list số kỳ vọng (theo thứ tự trong ô), đọc thẳng từ JSON nguồn."""
    if rel.startswith("L1/"):
        recs = _load(results / "L1" / "metrics.json")
        clf = {"KNN": "knn", "LogReg": "logreg", "Linear SVM": "svm"}
        pm = lambda r: [r["macro_f1"], r["macro_f1_std"]]
        top = lambda rs: max(rs, key=lambda r: r["macro_f1"])          # hòa: bản ghi đứng trước, như grid.best
        feat = lambda row: [r for r in recs if r["feature"] == row["Đặc trưng"]]
        one = lambda row, c, cfg: next(r for r in feat(row) if r["clf"] == c and r["config"] == cfg)
        if rel == "L1/table_knn.md":
            return lambda row, i: dict({f"k={k}": [top([r for r in feat(row) if r["clf"] == "knn" and r["cfg"]["cparams"]["n_neighbors"] == k])["macro_f1"]]
                                        for k in (1, 3, 5, 7, 9)},
                                       **{"Accuracy": [one(row, "knn", row["Cấu hình tốt nhất"])["accuracy"]], "Macro-F1": pm(one(row, "knn", row["Cấu hình tốt nhất"]))})
        if rel == "L1/table_matrix.md":
            return lambda row, i: dict({cn: pm(one(row, c, row[f"Cấu hình {cn} tốt nhất"])) for cn, c in clf.items()}, **{"Tốt nhất": [top(feat(row))["macro_f1"]]})
        if rel == "L1/table_top.md":
            return lambda row, i: {"Macro-F1 (5-fold CV)": pm(one(row, clf[row["Bộ phân lớp"]], row["Cấu hình"])),
                                   "Accuracy (CV)": [one(row, clf[row["Bộ phân lớp"]], row["Cấu hình"])["accuracy"]]}
        return lambda row, i: {cn: pm(top([r for r in feat(row) if r["clf"] == c])) for cn, c in clf.items()}     # table_single, table_top_features
    if rel.startswith("L3/"):
        from scipy.stats import spearmanr
        recs = _load(results / "L1" / "metrics.json")
        rho = {}
        for g in ("màu", "cạnh", "HOG", "ghép", "tất cả"):
            rs = [r for r in recs if g == "tất cả" or r["family"] == g]
            rho[g] = float(spearmanr([r["macro_f1"] for r in rs], [r["test_macro_f1"] for r in rs]).statistic)
        return lambda row, i: {"Tương quan hạng CV và test (Spearman)": [rho[row["Nhóm"]]]}
    if rel == "select_traditional/table_selected.md":
        sel = _load(results / "select_traditional" / "selected.json")
        return lambda row, i: {"Macro-F1 (5-fold)": [sel[row["Vai trò"]]["cv_macro_f1"], sel[row["Vai trò"]]["cv_macro_f1_std"]],
                               "Accuracy": [sel[row["Vai trò"]]["cv_accuracy"]]}
    if rel == "final/table.md":
        sel = _load(results / "select_traditional" / "selected.json")
        models = _load(results / "final" / "summary.json")["models"]

        def final(row, i):
            k = models[i]; m = _load(results / "final" / k / "metrics.json")
            dev = [sel[k]["cv_macro_f1"], sel[k]["cv_macro_f1_std"]] if k in sel else [_load(results / "cnn" / m["run"] / "metrics.json")["macro_f1"]]
            assert m["config"] == row["Mô hình"], f"final/table.md dòng {i + 1}: {row['Mô hình']} không phải {m['config']}"
            return {"Macro-F1 test": [m["macro_f1"]], "KTC 95% (bootstrap)": m["macro_f1_ci95"], "Accuracy test": [m["accuracy"]],
                    "Recall thấp nhất": [min(v["recall"] for v in m["per_class"].values())], "Macro-F1 lúc chọn (5-fold CV hoặc val)": dev}
        return final
    if rel in ("final/table_near_duplicates.md", "so_sanh_nhanh/table_occlusion_split.md"):
        # không có JSON: accuracy là k/n với n ghi ngay trong dòng hoặc tên cột, nên ô phải đúng bằng round(k/n, 4) với k nguyên
        frac = lambda cell, n: [round(float(cell) * n) / n] if NUM.fullmatch(cell) else []
        if rel.startswith("final/"):
            return lambda row, i: {"Accuracy trên nhóm đó": frac(row["Accuracy trên nhóm đó"], int(row["Ảnh test có ảnh gần trùng trong train+val"])),
                                   "Accuracy trên nhóm không có": frac(row["Accuracy trên nhóm không có"], int(row["Ảnh test không có"]))}
        return lambda row, i: {c: frac(v, int(n.group(1))) for c, v in row.items() if (n := re.search(r"\((\d+) ảnh\)", c))}
    if rel == "cnn/table_runs.md":
        def run(row, i):
            m = _load(results / "cnn" / row["Run"] / "metrics.json")
            return {"Macro-F1 val": [m["macro_f1"]], "Accuracy val": [m["accuracy"]], "Accuracy train": [m["train_accuracy_inference_mode"]]}
        return run
    from src.core.stress import STRESS, STRESS_LABEL
    arm = {a: {k: _load(results / d / k / "metrics.json") for k in SHORT if (results / d / k / "metrics.json").exists()} for a, d in ARM_DIRS.items()}
    arm = {a: v for a, v in arm.items() if v}
    key_of = {v: k for k, v in SHORT.items()}
    if rel == "so_sanh_nhanh/G/table.md":
        rows = list(arm["G"].values())

        def g(row, i):
            m = rows[i]
            assert m["config"] == row["Mô hình"], f"G/table.md dòng {i + 1}: {row['Mô hình']} không phải {m['config']}"
            return dict({"Macro-F1 val": [m["val"]["macro_f1"]], "Macro-F1 test": [m["macro_f1"]], "KTC 95%": m["macro_f1_ci95"],
                         "Accuracy test": [m["accuracy"]], "Điểm bền": [m["robust_score"]]}, **{STRESS_LABEL[s]: [m["stress"][s]["macro_f1"]] for s in STRESS})
        return g
    if rel == "so_sanh_nhanh/table_models.md":
        common = [k for k in SHORT if all(k in v for v in arm.values())]

        def models(row, i):
            keys = [key_of[row["Cấu hình"]]] if row["Cấu hình"] in key_of else list(SHORT) if "9 cấu hình" in row["Cấu hình"] else common
            out = {}
            for a, ms in arm.items():
                if all(k in ms for k in keys):
                    out[f"{a}: macro-F1 test"] = [sum(ms[k]["macro_f1"] for k in keys) / len(keys)]
                    out[f"{a}: điểm bền"] = [sum(ms[k]["robust_score"] for k in keys) / len(keys)]
            return out
        return models
    raw, summ = _load(results / "E3_bai_bao" / "metrics.json"), _load(results / "E3_bai_bao" / "summary.json")
    paper = {"B1": raw[summ["best_by_dev_cv"]["B1"]], "B2": raw[summ["paper_main"]]}

    def rep(row):
        """(điểm lúc chọn, macro-F1 test, KTC, điểm bền, {phép thử: macro-F1}) của cấu hình đại diện ở dòng này."""
        a = row["Nhánh"].split(":")[0]
        if a in paper:
            r = paper[a]
            return r["dev_cv"]["macro_f1"], r["test"]["macro_f1"], r["test"]["macro_f1_ci95"], r["robust_score"], r["stress"]
        m = arm[a][key_of[row["Cấu hình đại diện"]]]
        return m["val"]["macro_f1"], m["macro_f1"], m["macro_f1_ci95"], m["robust_score"], {s: m["stress"][s]["macro_f1"] for s in STRESS}
    if rel == "so_sanh_nhanh/table_arms.md":
        return lambda row, i: dict(zip(("Điểm lúc chọn", "Macro-F1 test", "KTC 95%", "Điểm bền"), ([v] if k != 2 else v for k, v in enumerate(rep(row)[:4]))))
    if rel == "so_sanh_nhanh/table_stress.md":
        return lambda row, i: dict({"Ảnh gốc": [rep(row)[1]], "Điểm bền": [rep(row)[3]]}, **{STRESS_LABEL[s]: [v] for s, v in rep(row)[4].items()})
    raise KeyError(rel)


def _rows(lines: list[str]) -> list:
    """[(dòng văn bản, dict cột -> ô hoặc None)]; dòng không thuộc phần thân bảng có dict None."""
    out, head = [], None
    for ln in lines:
        cells = [c.strip() for c in ln.strip().strip("|").split("|")] if ln.startswith("|") else None
        if cells is None:
            head = None; out.append((ln, None))
        elif set(ln) <= set("|-") or head is None:
            head = head or cells; out.append((ln, None))
        else:
            out.append((ln, dict(zip(head, cells))))
    return out


def _three(text: str, col: str = "") -> list[str]:
    """Số đúng 3 chữ số thập phân trong `text`, trừ siêu tham số sau "=" và cột lr."""
    return [] if col == "lr" else [m.group() for m in NUM.finditer(text) if nd(m.group()) == 3 and text[m.start() - 1:m.start()] != "="]


class _Count:
    def __init__(self):
        self.changed = self.same = 0
        self.bad: list[str] = []

    def row(self, rel: str, i: int, new: dict, old: dict | None, exp: dict | None):
        """Kiểm một dòng bảng: `old` là dòng tương ứng của bản đối chứng (None nếu dòng mới), `exp` các ô kỳ vọng (None: TOL_ONLY)."""
        for col, cell in new.items():
            nums, olds = NUM.findall(cell), NUM.findall(old[col]) if old else None
            if three := _three(cell, col):
                self.bad.append(f"{rel} dòng {i + 1}, cột '{col}': còn số 3 chữ số {three}")
            if olds is not None and nums == olds:
                self.same += len(nums)
            else:
                self.changed += len(nums)
                if olds is not None and not (len(olds) == len(nums) and all(nd(a) == 3 and nd(b) == 4 and abs(float(a) - float(b)) <= 0.0005 + 1e-9
                                                                            for a, b in zip(olds, nums) if a != b)):
                    self.bad.append(f"{rel} dòng {i + 1}, cột '{col}': {olds} -> {nums} không phải làm tròn lại 4 chữ số")
                elif exp is not None and col not in exp and olds is not None:
                    self.bad.append(f"{rel} dòng {i + 1}, cột '{col}': số đổi ({olds} -> {nums}) ở cột không có nguồn JSON")
            if exp is not None and col in exp:
                want = [f"{abs(r4(v)):.4f}" for v in exp[col]]
                if nums != want:
                    self.bad.append(f"{rel} dòng {i + 1}, cột '{col}': {nums} khác JSON nguồn {want}")


def _check_table(results: Path, snapshot: Path, rel: str, c: _Count):
    new, old = (results / rel).read_text(encoding="utf-8"), (snapshot / rel).read_text(encoding="utf-8")
    if rel == "L3/metrics.json":
        nj, oj = json.loads(new), json.loads(old)
        if {k: v for k, v in nj.items() if k != "rows"} != {k: v for k, v in oj.items() if k != "rows"} or NUM.sub("#", new) != NUM.sub("#", old):
            c.bad.append(f"{rel}: khác bản đối chứng ngoài các số của 'rows'")
            return
        exp = _expect(results, rel)
        for i, (rn, ro) in enumerate(zip(nj["rows"], oj["rows"])):
            c.row(rel, i, {k: str(v) for k, v in rn.items()}, {k: str(v) for k, v in ro.items()}, exp(rn, i))
        return
    exp = None if rel in TOL_ONLY else _expect(results, rel)
    if rel == "cnn/table_runs.md":                         # so theo Run: bản đối chứng thiếu các run của L2
        old_by = {r["Run"]: (ln, r) for ln, r in _rows(old.splitlines()) if r}
        runs = [r["Run"] for ln, r in _rows(new.splitlines()) if r]
        if runs != sorted(runs) or not set(old_by) <= set(runs) or sorted(runs) != sorted(p.name for p in (results / "cnn").iterdir() if (p / "metrics.json").exists()):
            c.bad.append(f"{rel}: tập run khác thư mục results/cnn/ hoặc mất run của bản đối chứng")
        for i, (ln, r) in enumerate(x for x in _rows(new.splitlines()) if x[1]):
            o = old_by.get(r["Run"])
            if o and NUM.sub("#", ln) != NUM.sub("#", o[0]):
                c.bad.append(f"{rel} run {r['Run']}: phần chữ khác bản đối chứng")
            if not o:                                      # run mới: các cột không phải độ đo cũng phải khớp metrics.json của run
                m = _load(results / "cnn" / r["Run"] / "metrics.json")
                want = {"Run": m["run"], "Mô hình": m["model"], "Ảnh vào": f"{m['input_size']}×{m['input_size']}", "Số ảnh train": str(m["n_train"]),
                        "lr": f"{m['lr']:g}", "Tăng cường": "có" if m["augment"] else "không", "Tham số huấn luyện": str(m["params"]["trainable"]),
                        "Epoch chọn / tổng": f"{m['best_epoch']} / {m['epochs_run']}", "Giây / epoch": f"{m['time_per_epoch_s']:.1f}",
                        "Thời gian huấn luyện (s)": f"{m['train_time_s']:.0f}"}
                if diff := [k for k, v in want.items() if r[k] != v]:
                    c.bad.append(f"{rel} run mới {r['Run']}: cột {diff} khác metrics.json")
            c.row(rel, i, r, o[1] if o else None, exp(r, i))
        return
    if NUM.sub("#", new) != NUM.sub("#", old):
        c.bad.append(f"{rel}: phần chữ (bỏ số thập phân) khác bản đối chứng")
        return
    i = -1
    for (ln, row), (oln, orow) in zip(_rows(new.splitlines()), _rows(old.splitlines())):
        if row is None:                                    # tiêu đề, dòng đầu bảng: giữ nguyên
            if ln != oln or _three(ln):
                c.bad.append(f"{rel}: dòng ngoài thân bảng đổi số hoặc còn số 3 chữ số: {ln[:80]}")
            c.same += len(NUM.findall(ln))
            continue
        i += 1
        c.row(rel, i, row, orow, exp(row, i) if exp else None)


def _check_summary(results: Path, snapshot: Path, c: _Count):
    rel = "summary.md"
    new, old = (results / rel).read_text(encoding="utf-8").splitlines(), (snapshot / rel).read_text(encoding="utf-8").replace(*SUMMARY_RENAME).splitlines()
    with open(results / "summary.csv", encoding="utf-8", newline="") as f:
        csv_rows = list(csv.DictReader(f))
    old = [re.sub(r"\(\d+ dòng\)", f"({len(csv_rows)} dòng)", ln) for ln in old]
    if [ln for ln in new if not ln.startswith("|")] != [ln for ln in old if not ln.startswith("|")]:
        c.bad.append(f"{rel}: dòng chữ khác bản đối chứng")
    src = {}
    for s in SUMMARY_SOURCES:
        if (results / s).exists():
            src[s] = [ln for ln in (results / s).read_text(encoding="utf-8").splitlines() if ln.startswith("|")]
    have = set(new)
    for s, lines in src.items():
        if not set(lines) <= have:
            c.bad.append(f"{rel}: thiếu {len(set(lines) - have)} dòng của {s} (summary.md cũ hơn bảng nguồn?)")
    from_src = {ln for lines in src.values() for ln in lines}
    best = {}
    for r in csv_rows:
        best.setdefault(r["experiment"], []).append(r)
    for ln in new:
        if not ln.startswith("|") or ln in from_src:
            c.same += len(NUM.findall(ln)) * (ln in old)
            continue
        sec6 = re.fullmatch(r"\| (\S+) \| (\d+) \| (\d+\.\d+) \| (.*) \|", ln)      # mục 6 (cấu hình có thể chứa "|")
        if sec6 and sec6.group(1) in best:                                                    # tính lại từ summary.csv
            cells = sec6.groups()
            g = best[cells[0]]; clean = [r for r in g if r["condition"] == "clean"]
            b = max(clean, key=lambda r: float(r["macro_f1"]))
            ok = cells[1] == str(len(g)) and cells[2] == f"{float(b['macro_f1']):.4f}" and cells[3] == f"{b['config']} ({b['eval_set']})"
            c.changed += 1
            if not ok:
                c.bad.append(f"{rel} mục 6: '{ln[:80]}' khác summary.csv")
        elif NUM.search(ln) or ln not in old:
            c.bad.append(f"{rel}: dòng bảng không có trong bảng nguồn: {ln[:100]}")


def _check_extra(results: Path, snapshot: Path, c: _Count):
    """cnn/summary_rows.json, summary.csv: giữ mọi dòng cũ theo thứ tự, chỉ thêm dòng CNN của run mới trong table_runs.md."""
    new_runs = ({ln.split("|")[1].strip() for ln in (results / "cnn" / "table_runs.md").read_text(encoding="utf-8").splitlines()[4:]}
                - {ln.split("|")[1].strip() for ln in (snapshot / "cnn" / "table_runs.md").read_text(encoding="utf-8").splitlines()[4:]})
    for rel in EXTRA_FILES:
        if rel.endswith(".json"):
            new, old = _load(results / rel), _load(snapshot / rel)
            key = lambda r: r["config"]
        else:
            new, old = (list(csv.reader(io.StringIO((p / rel).read_text(encoding="utf-8")))) for p in (results, snapshot))
            key = lambda r: r[2] if r and r[0] == "CNN" else None
        it = iter(new)
        if not all(any(o == n for n in it) for o in old):
            c.bad.append(f"{rel}: mất hoặc đổi dòng của bản đối chứng")
        added = [r for r in new if r not in old]
        if sorted(key(r) for r in added) != sorted(new_runs):
            c.bad.append(f"{rel}: dòng thêm {sorted(map(str, map(key, added)))} khác các run mới {sorted(new_runs)}")


def check(results: Path, snapshot: Path = SNAPSHOT) -> tuple[int, int, list[str]]:
    """(số giá trị đã đổi và đã đối chiếu, số giá trị giữ nguyên, danh sách lỗi) trên mọi file G6 và EXTRA_FILES trong `results`."""
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    c = _Count()
    for rel in G6_FILES:
        try:
            (_check_summary if rel == "summary.md" else lambda r, s, cc: _check_table(r, s, rel, cc))(results, snapshot, c)
        except (KeyError, StopIteration, RuntimeError, AssertionError, IndexError) as e:
            c.bad.append(f"{rel}: không tìm được nguồn của một dòng ({type(e).__name__}: {e})")
    _check_extra(results, snapshot, c)
    return c.changed, c.same, c.bad


if __name__ == "__main__":
    sys.path.insert(0, str(ROOT))
    from src.config import RESULTS_DIR
    if not SNAPSHOT.exists():
        print(f"check_g6: bỏ qua: thiếu bản đối chứng {SNAPSHOT} (nằm ngoài repo, chỉ có trên máy đã làm đợt v2)")
        sys.exit(0)
    n, k, bad = check(RESULTS_DIR, SNAPSHOT)
    for b in bad:
        print("LỖI", b)
    print(f"check_g6: {'ok' if not bad else 'KHÔNG QUA'} ({len(G6_FILES)} file + {len(EXTRA_FILES)} file thêm dòng; {n} giá trị đổi sang 4 chữ số "
          f"đều trùng JSON nguồn của đúng ô; {k} giá trị giữ nguyên)")
    sys.exit(1 if bad else 0)

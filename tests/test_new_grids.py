"""Kiểm tra code lưới bổ sung không huấn luyện, không đọc kết quả thật để chọn (assert thuần):
python -m tests.test_new_grids

1. Số cấu hình / ô: L4a 142, L4b 1512, L4c 495, L5 2175, L6 270, L10 1020, L9 35, L1 1925; L11 9 ô, L12 4 ô,
   opt_cells 12 ô.
2. Tên run sinh ra khớp run_name của src.models.cnn.train (cả seed 43/44, ô bộ tối ưu); tham số mới tạo khóa cache mới.
3. Quy tắc chọn (keep_or_replace, pick_cell) trên số giả, kể cả ca biên: đúng ngưỡng, sát ngưỡng do sai số số thực,
   thiếu seed.
4. run_sets chạy tiếp từ chỗ dở (dữ liệu giả, thư mục tạm); cnn_grid huấn luyện ô thiếu + 3 seed + chọn ô với meta giả.
5. CNN trên đầu vào giả, không ghi gì: thân VGG16, cờ lạ của train bị argparse từ chối, prepare.
"""
import json
import shutil
import tempfile
from pathlib import Path

import numpy as np
import pandas as pd

import src.core.report_utils as RU
from src.config import RESULTS_DIR
from src.experiments.chung import grid as G
from src.experiments.khoa import grid_cnn as K
from src.experiments.quocduy import grid_l4 as Q
from src.experiments.thaiduy import grid as T


def n(tasks):
    return sum(len(t["cfgs"]) for t in tasks)


# 1. số cấu hình / ô
assert (n(Q.l4a_tasks()), n(Q.l4b_tasks()), n(Q.l4c_tasks())) == (142, 1512, 495)
assert (n(T.l5_tasks()), n(T.l6_tasks()), n(T.l10_tasks()), n(K.l9_tasks())) == (2175, 270, 1020, 35)
assert sum(len(G.clf_grid(p)) for _, _, p in G.feature_sets()) == 1925                   # L1: 1925 cấu hình
l11, l12 = K.l11_grids(), K.l12_grids()
assert list(l11) == ["a_lenet"] and len(l11["a_lenet"]) == 9
assert list(l12) == ["a_vgg16"] and len(l12["a_vgg16"]) == 4
base_runs = {r for m in G.CNN_RUNS for r, _ in G.CNN_RUNS[m]["cells"].values()}
assert sum(r in base_runs for r, _ in l11["a_lenet"].values()) == 3                # ô lr 1e-3 = lưới cơ sở, giữ tên run
assert {r for r, _ in l12["a_vgg16"].values()} == {r for r, _ in G.CNN_RUNS["a_vgg16"]["cells"].values()}
opt = G.opt_cells("a_lenet_s128", ["--size", "128", "--tag", "s128"], 1e-3)
# Adam × 3 lô, SGD × 3 lr × 3 lô
assert len(opt) == 12 and sum(lab.startswith("Bộ tối ưu: adam") for lab in opt) == 3
assert sorted({lab.split(", Lô")[0] for lab in opt if "sgd" in lab}) == [f"Bộ tối ưu: sgd, Learning rate: {v}"
                                                                         for v in ("1e-2", "1e-3", "1e-4")]
assert opt["Bộ tối ưu: adam, Learning rate: 1e-3, Lô: 32"] == ("a_lenet_s128", ["--size", "128", "--tag", "s128"])
ov = G.opt_cells("a_vgg16_lr1e-3", ["--model", "a_vgg16", "--lr", "1e-3", "--tag", "lr1e-3"], 1e-3)
for lab, name, lr in (("adam, Learning rate: 1e-3, Lô: 16", "a_vgg16_lr1e-3_adam1e-3_b16", "1e-3"),
                      ("sgd, Learning rate: 1e-2, Lô: 64", "a_vgg16_lr1e-3_sgd1e-2_b64", "1e-2")):
    run, args = G.seeded(*ov[f"Bộ tối ưu: {lab}"], 43)
    assert run == name + "_seed43" and (RESULTS_DIR / "cnn" / name).is_dir(), run
    assert args[len(args) - 1 - args[::-1].index("--lr") + 1] == lr and args[-2:] == ["--seed", "43"]   # --lr sau cùng thắng


# 2. tên run, khóa cache
def run_name(model, args):
    """Như src.models.cnn.train.run_name trên danh sách tham số."""
    name = model
    if "--frac" in args:
        name += f"_frac{int(round(float(args[args.index('--frac') + 1]) * 100))}"
    return name + (f"_{args[args.index('--tag') + 1]}" if "--tag" in args else "")


all_cells = [(m, r, a) for g in (l11, l12, {"a_lenet": opt}) for m, c in g.items() for r, a in c.values()]
for m, r, a in all_cells:
    assert run_name(m, a) == r, (m, r, a)
    for s in (43, 44):
        rr, aa = G.seeded(r, a, s)
        assert run_name(m, aa) == rr == f"{r}_seed{s}" and aa[aa.index("--seed") + 1] == str(s), (rr, aa)
assert G.seeded("a_lenet", [], 42) == ("a_lenet", []) and G.lr_s(1e-2) == "1e-2" and G.lr_s(1e-5) == "1e-5"
assert G.seeded("a_lenet_s128", ["--size", "128", "--tag", "s128"], 43) == (
    "a_lenet_s128_seed43", ["--size", "128", "--tag", "s128_seed43", "--seed", "43"])
from src.experiments.khoa.__main__ import STEPS as KSTEPS
for kind, r, a in (s for s in KSTEPS if isinstance(s, tuple)):
    assert kind == "train" and run_name(a.split()[1], a.split()[2:]) == r, (r, a)
l1_parts = {json.dumps(p, sort_keys=True) for _, _, ps in G.feature_sets() for p in ps}
new_parts = [p for t in Q.l4c_tasks() + T.l6_tasks() for p in t["parts"]]
# khóa cache mới
assert len(new_parts) == 17 and not any(json.dumps(p, sort_keys=True) in l1_parts for p in new_parts)
assert all(set(p[1]) == {"size", "cell", "bins"} for p in new_parts if p[0] == "hog")
assert {t["variant"] for t in T.l5_tasks()} == {"l5_bg", "l5_crop", "l5_bg+crop"}
from src.features.hog import hog_dim
from src.models.traditional import _params, features_of_images
fake2 = np.random.default_rng(2).integers(0, 256, (2, 256, 256, 3), dtype=np.uint8)
for p in new_parts:                                  # tham số mới chạy được trên 2 ảnh giả (không cache), số chiều đúng
    X2 = features_of_images({"parts": [p]}, fake2)
    if p[0] == "hog":
        want = hog_dim(**_params(p[1]))
    else:
        want = 3 * p[1]["bins"] if p[0] == "rgb_hist" else int(np.prod(p[1]["bins"]))
    assert X2.shape == (2, want), (p, X2.shape, want)

# 3. quy tắc chọn trên số giả
assert not G.keep_or_replace(0.9964, 0.0031, 0.9990) and G.keep_or_replace(0.9964, 0.0031, 1.0)
assert not G.keep_or_replace(0.99, 0.003, 0.98)
assert 0.9995 - 0.9964 > 0.0031 and not G.keep_or_replace(0.9964, 0.0031, 0.9995)   # sát ngưỡng do sai số số thực: giữ
assert G.keep_or_replace(0.9964, 0.0031, 0.9995 + 1e-9) and not G.keep_or_replace(0.5, 0.0, 0.5)
st = {"a": ([0.950, 0.954, 0.946], [0.30, 0.31, 0.29]),     # TB 0.950
      "b": ([0.948, 0.948, 0.948], [0.20, 0.20, 0.20]),     # TB 0.948, loss thấp hơn: không ảnh hưởng
      "c": ([0.940, 0.941, 0.939], [0.10, 0.10, 0.10])}
assert G.pick_cell(st) == "a"                                # trung bình cao nhất
tie = {"x": ([0.95, 0.95, 0.95], [0.3] * 3), "y": ([0.94, 0.95, 0.96], [0.1] * 3)}    # TB bằng nhau: ô đứng trước
assert G.pick_cell(tie) == "x" and G.pick_cell(dict(reversed(list(tie.items())))) == "y"
# thiếu seed: dừng, không chọn
for miss in ({"a": ([0.95, 0.95], [0.3, 0.3])}, {"a": ([0.95] * 3, [0.3] * 2)}):
    try:
        G.pick_cell(miss)
        raise AssertionError(miss)
    except ValueError:
        pass

# 4. run_sets và cnn_grid trên dữ liệu giả, thư mục tạm
tmp = Path(tempfile.mkdtemp(prefix="banana_new_"))
saved = {k: getattr(G, k) for k in ("RESULTS_DIR", "dev_and_test", "eval_set", "meta", "_train", "test_metrics")}
try:
    G.RESULTS_DIR = RU.RESULTS_DIR = tmp
    rng = np.random.default_rng(0)
    y_all = np.repeat(np.arange(4), 25)
    Xf = rng.normal(size=(100, 6)) + y_all[:, None]

    def fake_split():
        return (pd.DataFrame({"idx": np.arange(80), "label_id": y_all[:80]}),
                pd.DataFrame({"idx": np.arange(80, 100), "label_id": y_all[80:]}))

    G.dev_and_test = fake_split
    calls = []
    real_eval = saved["eval_set"]

    def counting_eval(name, *a, **k):
        calls.append(name)
        return real_eval(name, *a, **k)

    G.eval_set = counting_eval
    cfgs = [{"parts": [["fake", {}]], "clf": "logreg", "scale": "standard", "cparams": {"C": 1.0}},
            {"parts": [["fake", {}]], "clf": "knn", "scale": "standard",
             "cparams": {"n_neighbors": 1, "metric": "euclidean", "weights": "uniform"}}]

    def fake_X(i):
        def X():
            return Xf + 0.1 * i, [6]
        return X

    tasks = [G.set_task(f"bộ {i}", "màu", [["fake", {}]], cfgs, X=fake_X(i)) for i in range(3)]
    assert G.run_sets("FAKE", tasks, n_jobs=1, dry=True) is None and not (tmp / "FAKE").exists()
    r1 = G.run_sets("FAKE", [dict(t) for t in tasks], n_jobs=1)
    assert len(r1) == 6 and sorted(calls) == ["bộ 0", "bộ 1", "bộ 2"]
    f = tmp / "FAKE" / "records.jsonl"
    lines = f.read_text(encoding="utf-8").splitlines()
    keep = [line for line in lines if json.loads(line)["key"] == "bộ 1"]
    f.write_text("\n".join(keep) + "\n" + lines[0][:40], encoding="utf-8")        # bị ngắt: còn bộ 1 và một dòng ghi dở
    calls.clear()
    r2 = G.run_sets("FAKE", [dict(t) for t in tasks], n_jobs=1)
    assert sorted(calls) == ["bộ 0", "bộ 2"], calls

    def drop_time(rs):
        return [{k: v for k, v in r.items() if k not in ("fit_time_s", "predict_ms_per_image")} for r in rs]

    assert drop_time(r2) == drop_time(json.loads(json.dumps(r1)))
    assert [r["key"] for r in r2] == ["bộ 0", "bộ 0", "bộ 1", "bộ 1", "bộ 2", "bộ 2"]
    calls.clear()
    G.run_sets("FAKE", [dict(t) for t in tasks], n_jobs=1)
    assert calls == []
    (tmp / "select_traditional").mkdir()
    sf = tmp / "select_traditional" / "selected.json"
    sf.write_text(json.dumps({"trad_color": {"name": "giả", "cv_macro_f1": 0.5, "cv_macro_f1_std": 0.01}}))
    rows = G.rule_table("FAKE", [("trad_color", dict(r1[0], macro_f1=0.505)),
                                 ("trad_color", dict(r1[0], macro_f1=0.52))])
    assert [r["Quyết định"] for r in rows] == ["giữ (chưa đủ cơ sở phân biệt)", "thay"]
    sf.write_text(json.dumps({"trad_color": {"name": "giả", "family": "màu",
                                             "cv_macro_f1": 0.5, "cv_macro_f1_std": 0.01}}))
    # trong một ĐLC: giữ, không ghi
    assert G.adopt("FAKE", [("trad_color", dict(r1[0], macro_f1=0.505))]) == []
    assert G.adopt("FAKE", [("trad_color", dict(r1[0], macro_f1=0.52))]) == ["trad_color"]
    got = json.loads(sf.read_text())["trad_color"]
    assert got["cv_macro_f1"] == 0.52 and got["parts"] == r1[0]["cfg"]["parts"] and got["replaced"] == "giả"
    assert got["family"] == "màu"
    assert G.adopt("FAKE", [("trad_color", dict(r1[0], macro_f1=0.52))]) == []                  # chạy lại: không đổi

    # cnn_grid: meta giả; _train chỉ ghi meta giả (macro-F1 theo bảng, seed 43/44 lệch nhỏ)
    F1 = {"m_a": 0.950, "m_b": 0.952, "m_c": 0.930}
    fake = {"m_a": {"macro_f1": 0.950, "val_loss": 0.3}}            # m_a đã có, m_b và m_c phải huấn luyện (seed 42)

    def meta_of(r):
        return None if r not in fake else dict(fake[r], train_accuracy_inference_mode=1.0, best_epoch=1, epochs_run=2)

    trained = []

    def train_fake(model, args):
        r = run_name(model, args)
        trained.append(r)
        b = next(k for k in F1 if r.startswith(k))
        fake[r] = {"macro_f1": F1[b] + {"seed43": 0.004, "seed44": -0.004}.get(r[len(b) + 1:], 0.0), "val_loss": 0.3}

    def fake_test(r):
        return {"macro_f1": 0.9, "accuracy": 0.9}

    G.meta, G._train, G.test_metrics = meta_of, train_fake, fake_test
    grids = {"m": {"ô a": ("m_a", ["--tag", "a"]), "ô b": ("m_b", ["--tag", "b"]), "ô c": ("m_c", ["--tag", "c"])}}
    G.cnn_grid("FAKECNN", grids, dry=True)
    assert trained == [] and not (tmp / "FAKECNN").exists()
    s = G.cnn_grid("FAKECNN", grids)["m"]
    assert (trained[:2] == ["m_b", "m_c"]
            and sorted(trained[2:]) == sorted(f"m_{c}_seed{x}" for c in "abc" for x in (43, 44)))
    assert s["pick"] == "m_b" and s["n_cells"] == 3 and s["seed_runs"] == ["m_b", "m_b_seed43", "m_b_seed44"]
    assert abs(s["val_macro_f1_mean"] - 0.952) < 1e-12 and s["test_macro_f1_seeds"] == [0.9, 0.9, 0.9]
    assert (tmp / "FAKECNN" / "table_m.md").exists()
    assert json.loads((tmp / "FAKECNN" / "metrics.json").read_text())["m"]["pick"] == "m_b"
    trained.clear()
    G.cnn_grid("FAKECNN", grids)
    assert trained == []                                             # chạy lại: không huấn luyện lại run nào
    # thiếu một seed, không cho huấn luyện: dừng, không ghi
    fake.pop("m_b_seed44")
    before = (tmp / "FAKECNN" / "metrics.json").read_bytes()
    try:
        G.cnn_grid("FAKECNN", grids, train=False)
        raise AssertionError("cnn_grid phải dừng khi thiếu run")
    except SystemExit:
        pass
    assert trained == [] and (tmp / "FAKECNN" / "metrics.json").read_bytes() == before
finally:
    for k, v in saved.items():
        setattr(G, k, v)
    RU.RESULTS_DIR = RESULTS_DIR
    shutil.rmtree(tmp, ignore_errors=True)

# 5. CNN trên đầu vào giả (trọng số ImageNet đã có trong ~/.keras), không ghi gì
from src.models.cnn import models as M, train as TR
assert tuple(M.vgg16_features().output.shape) == (None, 7, 7, 512)
assert M.a_vgg16_head().predict(np.zeros((1, 7, 7, 512), np.float32), verbose=0).shape == (1, 4)
assert [lay.name for lay in M.a_lenet(64).layers] == ["image", "rescale", "conv1", "pool1", "conv2", "pool2", "flatten",
                                                      "fc1", "fc2", "softmax"]   # tên lớp của best.keras đã lưu
for argv in (["--model", "a_lenet", "--optimizer", "rmsprop"], ["--model", "khong_co"]):
    try:
        TR.main(argv)
        raise AssertionError(argv)
    except SystemExit as e:                                          # argparse báo lỗi trước khi đọc dữ liệu
        assert e.code == 2, argv
from src.models.cnn.predict import prepare
rgb = np.random.default_rng(3).integers(0, 256, (2, 64, 64, 3), dtype=np.uint8)
assert np.array_equal(prepare({"input_size": 64}, rgb), rgb.astype(np.float32))                      # chỉ đổi kiểu
print("test_new_grids: OK")

"""Kiểm tra code thí nghiệm bổ sung L4-L9 không huấn luyện, không đọc kết quả thật để chọn (assert thuần): python -m tests.test_new_grids

1. Số cấu hình / ô đúng bảng A.3 của kế hoạch v2: 284, 1904, 550, 2520, 300, 120; L7 18 và 12 ô; L8a 8 ô; ô đã có trùng tên run L2.
2. Tên run sinh ra khớp run_name của src.models.cnn.train; seed 43/44 trùng tên run N3 đã có; tham số mới tạo khóa cache mới.
3. Quy tắc chọn (keep_or_replace, round2_cells, pick_cell) trên số giả, kể cả ca biên: đúng ngưỡng, sát ngưỡng do sai số số thực, thiếu seed.
4. run_sets chạy tiếp từ chỗ dở (dữ liệu giả, thư mục tạm); cnn_grid vòng 1 + vòng 2 + chọn ô với meta giả (không huấn luyện).
5. Phần mới của CNN trên đầu vào giả, không ghi gì: vgg16_block5, cắt VGG16 ở block4, tăng cường ngoại tuyến, kiểm tra cờ của train.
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
from src.experiments.khoa import grid_l8_l9 as K
from src.experiments.quocduy import grid_l6_l7 as Q
from src.experiments.thaiduy import grid_l4_l5 as T

# 1. số cấu hình / ô
n = lambda tasks: sum(len(t["cfgs"]) for t in tasks)
assert (n(T.l4a_tasks()), n(T.l4b_tasks()), n(T.l4c_tasks()), n(T.l5_tasks()), n(Q.l6_tasks()), n(K.l9_tasks())) == (284, 1904, 550, 2520, 300, 120)
assert sum(len(G.clf_grid(p)) for _, _, p in G.feature_sets()) == 2280          # L1 không đổi
l7 = Q.l7_grids()
assert (len(l7["a_lenet"]), len(l7["a_dropout"])) == (18, 12)
l2_runs = {r for m in G.CNN_RUNS for r, _ in G.CNN_RUNS[m]["cells"].values()}
assert sum(r in l2_runs for c in l7.values() for r, _ in c.values()) == 6 + 4      # ô lr 1e-3 = ô L2, giữ tên run
l8a = K.l8a_grid()["a_vgg16"]
assert len(l8a) == 8 and sum(r in l2_runs for r, _ in l8a.values()) == 4
assert len(K.l8b_grid(dry=True)["a_vgg16"]) == 2
l8c = K.l8c_grid()
assert [len(c) for c in l8c.values()] == [3, 3] and {r for c in l8c.values() for r, _ in c.values()} >= {"b_mobilenetv3_s1", "b_resnet50_s1"}
d = K.l8d_grids(dry=True)
assert [len(c) for c in d.values()] == [10, 9, 7]

# 2. tên run, khóa cache
def run_name(model, args):
    """Như src.models.cnn.train.run_name trên danh sách tham số."""
    get = lambda k, v=None: args[args.index(k) + 1] if k in args else v
    name = model + ("_s1" if model.startswith("b_") and get("--stage", "2") == "1" else "")
    return name + (f"_{get('--tag')}" if get("--tag") else "")

all_cells = [(m, r, a) for g in (l7, {"a_vgg16": l8a}, l8c, d) for m, c in g.items() for r, a in c.values()]
args_of = {r: a for m, r, a in all_cells}
for m, r, a in all_cells:
    assert run_name(m, a) == r, (m, r, a)
    if "<" in r or any("<" in x for x in a):                                # đầu "<run tốt nhất của L8a>" của dry-run: kiểm riêng ở dưới
        continue
    for s in (43, 44):
        for rr, aa in G.seeded(m, r, a, s, args_of):
            assert run_name(m, aa) == rr and aa[aa.index("--seed") + 1] == str(s), (rr, aa)
E40 = G.E40
assert G.seeded("a_dropout", "a_dropout", E40, 43)[-1][0] == "a_dropout_seed43"                       # trùng run N3 đã có
assert G.seeded("a_dropout", "a_dropout_nodrop", ["--no-dropout", "--tag", "nodrop", *E40], 44)[-1][0] == "a_dropout_nodrop_seed44"
b = G.seeded("b_mobilenetv3", "b_mobilenetv3_lr1e-4", ["--stage", "2", "--lr", "1e-4", "--augment", "--tag", "lr1e-4"], 43)
assert [r for r, _ in b] == ["b_mobilenetv3_s1_seed43", "b_mobilenetv3_lr1e-4_seed43"] and b[1][1][-2:] == ["--init-from", "b_mobilenetv3_s1_seed43"]
assert len(G.seeded("b_resnet50", "b_resnet50_s1_lr1e-2", ["--stage", "1", "--tag", "lr1e-2", "--lr", "1e-2"], 43)) == 1   # giai đoạn 1: không cần đầu khởi tạo
ft = ["--unfreeze", "block5", "--init-from", "a_vgg16_lr1e-2_oaug2", "--lr", "1e-4", "--tag", "ft5_lr1e-4"]    # ô mở băng block5 (L8b, L8d)
fr = l8a["Learning rate: 1e-2, Tăng cường: ngoại tuyến ×2"][1]
v = G.seeded("a_vgg16", "a_vgg16_ft5_lr1e-4", ft, 43, {"a_vgg16_lr1e-2_oaug2": fr})
assert [r for r, _ in v] == ["a_vgg16_lr1e-2_oaug2_seed43", "a_vgg16_ft5_lr1e-4_seed43"]               # đầu từ run đóng băng CÙNG seed
assert v[0][1] == ["--lr", "1e-2", "--tag", "lr1e-2_oaug2_seed43", "--offline-aug", "2", "--seed", "43"] == G.variant(*l8a["Learning rate: 1e-2, Tăng cường: ngoại tuyến ×2"], "seed43", ["--seed", "43"])[1]
assert v[1][1].count("--init-from") == 1 and v[1][1][v[1][1].index("--init-from") + 1] == "a_vgg16_lr1e-2_oaug2_seed43"
assert run_name("a_vgg16", v[1][1]) == v[1][0] and G.seeded("a_vgg16", "a_vgg16_ft5_lr1e-4", ft, 42) == [("a_vgg16_ft5_lr1e-4", ft)]
try:
    G.seeded("a_vgg16", "a_vgg16_ft5_lr1e-4", ft, 43)                                                  # thiếu args của run khởi tạo
    raise AssertionError("seeded phải dừng khi không biết run khởi tạo")
except SystemExit:
    pass
assert G.seeded("a_lenet", "a_lenet", [], 42) == [("a_lenet", [])] and G.lr_s(1e-2) == "1e-2" and G.lr_s(1e-5) == "1e-5"
l1_parts = {json.dumps(p, sort_keys=True) for _, _, ps in G.feature_sets() for p in ps}
new_parts = [p for t in T.l4c_tasks() + Q.l6_tasks() for p in t["parts"]]
assert len(new_parts) == 17 and not any(json.dumps(p, sort_keys=True) in l1_parts for p in new_parts)     # biến thể mới: khóa cache mới
assert all(set(p[1]) == {"size", "cell", "bins"} for p in new_parts if p[0] == "hog")
assert {t["variant"] for t in T.l5_tasks()} == {"l5_bg", "l5_crop", "l5_bg+crop"}
from src.features.hog import hog_dim
from src.models.traditional import _params, features_of_images
fake2 = np.random.default_rng(2).integers(0, 256, (2, 256, 256, 3), dtype=np.uint8)
for p in new_parts:                                  # tham số mới chạy được trên 2 ảnh giả (không cache), số chiều đúng
    X2 = features_of_images({"parts": [p]}, fake2)
    want = hog_dim(**_params(p[1])) if p[0] == "hog" else 3 * p[1]["bins"] if p[0] == "rgb_hist" else int(np.prod(p[1]["bins"]))
    assert X2.shape == (2, want), (p, X2.shape, want)

# 3. quy tắc chọn trên số giả
assert not G.keep_or_replace(0.9964, 0.0031, 0.9990) and G.keep_or_replace(0.9964, 0.0031, 1.0) and not G.keep_or_replace(0.99, 0.003, 0.98)
assert G.round2_cells({"a": 0.95, "b": 0.944, "c": 0.9439, "d": 0.90}) == ["a", "b"]
assert G.round2_cells({"a": 0.95, "b": 0.97}, tol=0.0) == ["b"]
st = {"a": ([0.950, 0.954, 0.946], [0.30, 0.31, 0.29]),     # TB 0.950, ĐLC 0.0033
      "b": ([0.948, 0.948, 0.948], [0.20, 0.20, 0.20]),     # chênh 0.002 <= 0.0033: hòa với a
      "c": ([0.940, 0.941, 0.939], [0.10, 0.10, 0.10])}     # chênh 0.010 > 0.0033: không hòa dù loss thấp nhất
assert G.pick_cell(st) == ("b", ["a", "b"])                  # không có ô đang chốt trong nhóm hòa: loss val thấp hơn
assert G.pick_cell(st, chosen="a") == ("a", ["a", "b"])      # ô đang chốt nằm trong nhóm hòa: giữ
assert G.pick_cell(st, chosen="c") == ("b", ["a", "b"])
assert G.pick_cell({"x": ([0.9, 0.9, 0.9], [1, 1, 1]), "y": ([0.95, 0.95, 0.95], [2, 2, 2])}, "x") == ("y", ["y"])   # ĐLC 0: phải bằng nhau mới hòa
# ca biên: đúng ngưỡng là "giữ" / "vào vòng 2" / "hòa"; sát ngưỡng do sai số số thực không đổi kết luận
assert 0.9995 - 0.9964 > 0.0031 and not G.keep_or_replace(0.9964, 0.0031, 0.9995)          # 0.00310000000000010 > 0.0031 trong số thực
assert G.keep_or_replace(0.9964, 0.0031, 0.9995 + 1e-9) and not G.keep_or_replace(0.5, 0.0, 0.5)
assert G.round2_cells({"a": 0.9802, "b": 0.9742, "c": 0.9741}) == ["a", "b"] and G.round2_cells({"a": 1.0, "b": 0.994}) == ["a", "b"]
e = {"a": ([0.95, 0.95, 0.95], [0.3] * 3), "b": ([0.94, 0.95, 0.96], [0.1] * 3)}           # TB bằng nhau: luôn hòa
assert G.pick_cell(e, "a") == ("a", ["a", "b"]) and G.pick_cell(e)[1] == ["a", "b"]
sd = float(np.std([0.94, 0.95, 0.96]))
g = {"a": ([0.95 + sd] * 3, [0.3] * 3), "b": ([0.94, 0.95, 0.96], [0.1] * 3)}              # chênh TB đúng bằng ĐLC lớn hơn: hòa
assert G.pick_cell(g) == ("b", ["a", "b"])
g["a"] = ([0.95 + sd + 1e-6] * 3, [0.3] * 3)                                               # vượt ĐLC: không hòa
assert G.pick_cell(g) == ("a", ["a"])
for miss in ({"a": ([0.95, 0.95], [0.3, 0.3])}, {"a": ([0.95] * 3, [0.3] * 2)}):            # thiếu seed: dừng, không chọn
    try:
        G.pick_cell(miss)
        raise AssertionError(miss)
    except ValueError:
        pass

# 4. run_sets và cnn_grid trên dữ liệu giả, thư mục tạm
tmp = Path(tempfile.mkdtemp(prefix="banana_new_"))
saved = {k: getattr(G, k) for k in ("RESULTS_DIR", "dev_and_test", "eval_set", "meta", "_train", "test_metrics")}
import src.models.cnn.runs as RUNS
saved_final = RUNS.final_run
try:
    G.RESULTS_DIR = RU.RESULTS_DIR = tmp
    rng = np.random.default_rng(0)
    y_all = np.repeat(np.arange(4), 25)
    Xf = rng.normal(size=(100, 6)) + y_all[:, None]
    G.dev_and_test = lambda: (pd.DataFrame({"idx": np.arange(80), "label_id": y_all[:80]}), pd.DataFrame({"idx": np.arange(80, 100), "label_id": y_all[80:]}))
    calls = []
    real_eval = saved["eval_set"]
    G.eval_set = lambda name, *a, **k: calls.append(name) or real_eval(name, *a, **k)
    cfgs = [{"parts": [["fake", {}]], "clf": "logreg", "scale": "standard", "cparams": {"C": 1.0}},
            {"parts": [["fake", {}]], "clf": "knn", "scale": "standard", "cparams": {"n_neighbors": 1, "metric": "euclidean", "weights": "uniform"}}]
    tasks = [G.set_task(f"bộ {i}", "màu", [["fake", {}]], cfgs, X=(lambda i=i: (Xf + 0.1 * i, [6]))) for i in range(3)]
    assert G.run_sets("FAKE", tasks, n_jobs=1, dry=True) is None and not (tmp / "FAKE").exists()
    r1 = G.run_sets("FAKE", [dict(t) for t in tasks], n_jobs=1)
    assert len(r1) == 6 and sorted(calls) == ["bộ 0", "bộ 1", "bộ 2"]
    f = tmp / "FAKE" / "records.jsonl"
    lines = f.read_text(encoding="utf-8").splitlines()
    keep = [l for l in lines if json.loads(l)["key"] == "bộ 1"]
    f.write_text("\n".join(keep) + "\n" + lines[0][:40], encoding="utf-8")        # bị ngắt: còn bộ 1 và một dòng ghi dở
    calls.clear()
    r2 = G.run_sets("FAKE", [dict(t) for t in tasks], n_jobs=1)
    assert sorted(calls) == ["bộ 0", "bộ 2"], calls
    drop = lambda rs: [{k: v for k, v in r.items() if k not in ("fit_time_s", "predict_ms_per_image")} for r in rs]
    assert drop(r2) == drop(json.loads(json.dumps(r1))) and [r["key"] for r in r2] == ["bộ 0", "bộ 0", "bộ 1", "bộ 1", "bộ 2", "bộ 2"]
    calls.clear()
    G.run_sets("FAKE", [dict(t) for t in tasks], n_jobs=1)
    assert calls == []
    (tmp / "select_traditional").mkdir()
    (tmp / "select_traditional" / "selected.json").write_text(json.dumps({"trad_color": {"name": "giả", "cv_macro_f1": 0.5, "cv_macro_f1_std": 0.01}}))
    rows = G.rule_table("FAKE", [("trad_color", dict(r1[0], macro_f1=0.505)), ("trad_color", dict(r1[0], macro_f1=0.52))])
    assert [r["Quyết định"] for r in rows] == ["giữ (chưa đủ cơ sở phân biệt)", "thay"]

    # cnn_grid: meta giả; _train chỉ ghi meta giả (macro-F1 theo bảng, seed 43/44 lệch nhỏ)
    F1 = {"m_a": 0.950, "m_b": 0.948, "m_c": 0.930}
    fake = {"m_a": {"macro_f1": 0.950, "val_loss": 0.3}}            # m_a đã có, m_b và m_c phải huấn luyện ở vòng 1
    def meta_of(r):
        return None if r not in fake else dict(fake[r], train_accuracy_inference_mode=1.0, best_epoch=1, epochs_run=2)
    trained = []
    def train_fake(model, args):
        r = run_name(model, args); trained.append(r)
        base = next(k for k in F1 if r.startswith(k))
        fake[r] = {"macro_f1": F1[base] + {"seed43": 0.004, "seed44": -0.004}.get(r[len(base) + 1:], 0.0), "val_loss": 0.2 if base == "m_b" else 0.3}
    G.meta, G._train = meta_of, train_fake
    G.test_metrics = lambda r: {"macro_f1": 0.9, "accuracy": 0.9}
    RUNS.final_run = lambda m: "m_c"
    grids = {"m": {"ô a": ("m_a", ["--tag", "a"]), "ô b": ("m_b", ["--tag", "b"]), "ô c": ("m_c", ["--tag", "c"])}}
    G.cnn_grid("FAKECNN", grids, dry=True, round2=True)
    assert trained == [] and not (tmp / "FAKECNN").exists()
    s = G.cnn_grid("FAKECNN", grids, round2=True)["m"]
    assert trained[:2] == ["m_b", "m_c"] and sorted(trained[2:]) == ["m_a_seed43", "m_a_seed44", "m_b_seed43", "m_b_seed44"]   # c ngoài 0.006
    assert s["round2"] == ["m_a", "m_b"] and s["pick"] == "m_b" and s["tie"] == ["m_a", "m_b"] and not s["same"]   # hòa: loss thấp hơn
    assert (tmp / "FAKECNN" / "table_m.md").exists() and json.loads((tmp / "FAKECNN" / "metrics.json").read_text())["m"]["pick"] == "m_b"
    trained.clear()
    G.cnn_grid("FAKECNN", grids, round2=True)
    assert trained == []                                             # chạy lại: không huấn luyện lại run nào
    fake.pop("m_b_seed44")                                           # thiếu một seed của vòng 2, không cho huấn luyện: dừng, không ghi bảng
    before = (tmp / "FAKECNN" / "metrics.json").read_bytes()
    try:
        G.cnn_grid("FAKECNN", grids, train=False, round2=True)
        raise AssertionError("cnn_grid phải dừng khi thiếu run vòng 2")
    except SystemExit:
        pass
    assert trained == [] and (tmp / "FAKECNN" / "metrics.json").read_bytes() == before
    G._save_summary("FAKECNN", {"z": {"pick": "z1"}}, {"z": {}})          # L8d --skip: mục của mô hình khác được giữ
    assert set(json.loads((tmp / "FAKECNN" / "metrics.json").read_text())) == {"m", "z"}
finally:
    for k, v in saved.items():
        setattr(G, k, v)
    RU.RESULTS_DIR = RESULTS_DIR
    RUNS.final_run = saved_final
    shutil.rmtree(tmp, ignore_errors=True)

# 5. phần mới của CNN trên đầu vào giả (trọng số ImageNet đã có trong ~/.keras), không ghi gì ngoài thư mục tạm
import keras
from src.core.transforms import region
from src.models.cnn import models as M, train as TR
assert M.vgg16_block5(M.a_vgg16_head()).predict(np.zeros((1, 14, 14, 512), np.float32), verbose=0).shape == (1, 4)
assert tuple(M.vgg16_features(upto="block4_pool").output.shape) == (None, 14, 14, 512)
assert tuple(M.vgg16_features().output.shape) == (None, 7, 7, 512)
tmpc = Path(tempfile.mkdtemp(prefix="banana_aug_"))
saved_t = (TR.CACHE_DIR, TR.backbone_net, TR.images_at)
try:
    imgs = np.random.default_rng(1).integers(0, 256, (8, 224, 224, 3), dtype=np.uint8)
    TR.CACHE_DIR, TR.images_at = tmpc, (lambda size: imgs)
    TR.backbone_net = lambda kind: keras.Sequential([keras.Input((224, 224, 3)), keras.layers.GlobalAveragePooling2D()])
    idx = np.array([0, 2, 4, 6, 7])
    a1 = np.array(TR.offline_aug_features(idx, 2, batch=2))
    assert a1.shape == (2, 5, 3) and not np.allclose(a1[0], a1[1]) and not np.allclose(a1[0], imgs[idx].mean((1, 2)))
    (tmpc / "cnnfeat_a_vgg16_oaug2_5.npy").unlink()
    assert np.allclose(np.array(TR.offline_aug_features(idx, 2, batch=2)), a1)         # seed cố định của lớp tăng cường: lặp lại được
finally:
    TR.CACHE_DIR, TR.backbone_net, TR.images_at = saved_t
    shutil.rmtree(tmpc, ignore_errors=True)
for argv in (["--model", "a_lenet", "--offline-aug", "2"], ["--model", "a_vgg16", "--unfreeze", "block5"], ["--model", "a_vgg16", "--gray"]):
    try:
        TR.main(argv)
        raise AssertionError(argv)
    except SystemExit as e:                                          # argparse báo lỗi trước khi đọc dữ liệu
        assert e.code == 2, argv
from src.core.transforms import to_gray
from src.models.cnn.predict import prepare
rgb = np.random.default_rng(3).integers(0, 256, (2, 64, 64, 3), dtype=np.uint8)
assert np.array_equal(prepare({"input_size": 64}, rgb), rgb.astype(np.float32))                      # run thường: chỉ đổi kiểu
gx = prepare({"input_size": 32, "gray": True}, rgb)                                                  # run --gray: resize rồi xám, như train.py
assert gx.shape == (2, 32, 32, 3) and np.array_equal(gx, np.stack([to_gray(im) for im in TR.resize_batch(rgb, 32)]).astype(np.float32))
img = np.full((256, 256, 3), 200, np.uint8)
yy, xx = np.mgrid[:256, :256]
img[((yy - 128) / 40.0) ** 2 + ((xx - 140) / 90.0) ** 2 < 1] = (230, 200, 40)
out = {lv: region(img, None, lv) for lv in ("bg", "crop", "bg+crop")}
assert all(o.shape == img.shape and o.dtype == np.uint8 for o in out.values())
assert (out["bg"][5, 5] == 235).all() and (out["crop"][128, 128] == (230, 200, 40)).all() and not np.array_equal(out["crop"], img)
print("test_new_grids: ok")

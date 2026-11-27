"""Mọi tham số của đồ án ở một chỗ. Khi bị hỏi "tham số này đặt ở đâu", mở file này.

Các hàm lấy giá trị mặc định từ đây (chữ ký hàm), còn lời gọi giữ nguyên, nên khóa cache đặc trưng
(md5 của tham số ĐƯỢC TRUYỀN vào extract) và dạng `cfg` lưu trong results/ không đổi.
Giá trị nằm trong thân hàm (ví dụ mặc định của make_clf, các lớp tăng cường ảnh) được ghi lại ở đây và
tests/test_params.py kiểm tra hai nơi trùng nhau, để không phải sửa thân hàm thuật toán. Các dòng đó ghi
"ghi lại, sửa ở <file>": sửa ở params không đổi hành vi, phải sửa ở file kia (test_params báo lệch).

Chú thích cuối dòng là khóa slide dùng tham số đó (khóa ổn định, số trang do bước dựng slide tính).
"""

# ---- dữ liệu (src/experiments/chung/split_data.py, src/core/data.py)
SEED = 42                                    # chung-split: seed chia tập, khởi tạo trọng số, thứ tự lô
SPLIT = (0.70, 0.15, 0.15)                   # chung-split: train, val, test, phân tầng theo lớp; ghi lại, sửa ở experiments/chung/split_data.py: make_splits
N_FOLDS = 5                                  # chung-split, qd-color-dev, td-fusion-dev: 5-fold CV phân tầng trên train+val
IMG_SIZE = 256                               # qd-color-apply: ảnh RGB uint8 0-255, resize 256×256 bằng cv2.INTER_AREA

# ---- đặc trưng màu (src/features/color.py)
RGB_BINS = 32                                # qd-color-apply: Hist RGB, 32 bin mỗi kênh
HSV_BINS = (8, 8, 8)                         # qd-color-apply: Hist HSV; vì sao 8: M3 (phụ lục), L6
HS_BINS = (8, 8)                             # qd-color-apply: Hist H-S (bỏ kênh V)
DOMINANT_K = 3                               # qd-color-apply: số màu chủ đạo (k-means, khởi tạo k-means++, seed OpenCV 42)
DOMINANT_SIZE = 64                           # qd-color-apply: ảnh thu nhỏ trước khi chạy k-means
CCV_LEVELS = 4                               # qd-color-apply: CCV và Hist lượng tử, 4 mức mỗi kênh = 64 màu
CCV_TAU = 0.01                               # qd-color-apply: ngưỡng liên kết của CCV, 1% diện tích ảnh

# ---- cạnh, HOG (src/features/edge.py, src/features/hog.py)
EDGE_OPS = ("roberts", "prewitt", "sobel", "laplacian")      # td-edge-apply: 4 toán tử; ghi lại, sửa ở features/edge.py: KERNELS
EDGE_OP = "sobel"                            # td-edge-apply: toán tử mặc định của edge_vector
HOG = dict(size=(64, 128), cell=8, bins=9, block=2, norm="L2")   # td-hog-apply: size = (rộng, cao); 3780 chiều

# ---- bộ phân lớp và lưới L1 (src/models/traditional.py, src/experiments/chung/grid.py)
KNN_K = (1, 3, 5, 7, 9)                      # qd-knn-apply, qd-color-dev
KNN_WEIGHTS = ("uniform", "distance")        # qd-knn-apply: bình chọn số đông / ưu tiên điểm gần
LOGREG_C = (0.01, 0.1, 1.0, 10.0, 100.0)     # td-linear-apply
SVM_C = (0.001, 0.01, 0.1, 1.0, 10.0)        # td-linear-apply
KNN_DEFAULT = dict(n_neighbors=5, weights="uniform", metric="euclidean", algorithm="brute")   # mặc định của make_clf("knn"); ghi lại, sửa ở models/traditional.py: make_clf
LOGREG_DEFAULT = dict(C=1.0, max_iter=2000)                  # mặc định của make_clf("logreg"); ghi lại, sửa ở models/traditional.py: make_clf
SVM_DEFAULT = dict(C=0.01, max_iter=5000)                    # mặc định của make_clf("svm"), random_state = SEED; ghi lại, sửa ở models/traditional.py: make_clf
# độ đo × chuẩn hóa của KNN trong lưới L1: "unit" (vector đơn vị) chỉ với đặc trưng đơn, "hellinger" chỉ với đặc trưng histogram
# (NONNEG ở experiments/chung/grid.py); đặc trưng ghép chỉ dùng 2 cặp đầu. Ghi lại, sửa ở experiments/chung/grid.py: clf_grid
KNN_SCALINGS = (("euclidean", "standard"), ("manhattan", "standard"), ("euclidean", "unit"), ("euclidean", "hellinger"))   # qd-knn-apply

# ---- CNN (src/models/cnn/models.py, src/models/cnn/train.py)
# a_lenet 64 là ảnh vào của run gốc; biến thể chốt của a_lenet dùng ảnh 128 (run a_lenet_s128_aug, CNN_FINAL bên dưới)
CNN_INPUT_SIZE = {"a_lenet": 64, "a_dropout": 128, "a_vgg16": 224, "b_mobilenetv3": 224, "b_resnet50": 224}   # qd-lenet-apply, k-vgg16-apply, k-b-apply
# CNN_TRAIN chỉ là MẶC ĐỊNH của models/cnn/train.py khi lệnh không truyền --lr/--epochs/--patience (run gốc của lưới L2,
# ví dụ run a_vgg16 = lr 1e-4), KHÔNG phải biến thể chốt. Biến thể chốt và lr của nó: CNN_FINAL bên dưới.
CNN_TRAIN = {  # lr, số epoch tối đa, patience (dừng sớm theo macro-F1 trên val); qd-lenet-apply, k-vgg16-apply, k-b-apply
    # a_dropout (60, 10) chỉ là mặc định: mọi run a_dropout thật chạy 40 epoch, patience 40 (E40 ở experiments/quocduy/__main__.py)
    "a_lenet": (1e-3, 60, 10), "a_dropout": (1e-3, 60, 10), "a_vgg16": (1e-4, 40, 8),
    "b_s1": (1e-3, 60, 10), "b_s2": (1e-5, 20, 5),
}
BATCH = 32                                   # qd-lenet-apply: kích thước lô, bộ tối ưu Adam
AUGMENT = dict(flip="horizontal_and_vertical", rotation_deg=30, zoom=0.10)   # qd-lenet-apply: chỉ lúc huấn luyện; ghi lại, sửa ở models/cnn/models.py: augmentation
DROPOUT = {"a_dropout": 0.5, "b_head": 0.2}  # qd-lenet-apply (Dropout sau Dense(128)), k-b-apply (trước Softmax); ghi lại, sửa ở models/cnn/models.py
IMAGENET_MEAN_RGB = [123.68, 116.779, 103.939]   # k-vgg16-apply: trừ trung bình ImageNet từng kênh, không chia 255

# ---- lưới L2 và biến thể CNN chốt (src/experiments/chung/grid.py: CNN_RUNS, l2_pick; src/models/cnn/runs.py: final_run)
# Các mức của lưới L2 (mỗi ô kèm lệnh huấn luyện) ở CNN_RUNS: a_lenet ảnh 32/64/128 × tăng cường có/không; a_dropout
# Dropout có/không × tăng cường; a_vgg16 lr 1e-2/1e-3/1e-4/1e-5; b_mobilenetv3 lr giai đoạn 2 1e-3/1e-4/1e-5 × tăng cường;
# b_resnet50 lr giai đoạn 2 1e-4/1e-5 × tăng cường. Biến thể chốt cho đánh giá cuối và slide = run có macro-F1 val cao nhất
# (l2_pick, tính lại mỗi lần chạy), bảng ở results/L2/table.md. Ghi lại kết quả hiện tại: (run, lr); test_params kiểm.
CNN_FINAL = {
    "a_lenet": ("a_lenet_s128_aug", 1e-3), "a_dropout": ("a_dropout_nodrop_aug", 1e-3), "a_vgg16": ("a_vgg16_lr1e-2", 1e-2),
    "b_mobilenetv3": ("b_mobilenetv3_lr1e-4", 1e-4), "b_resnet50": ("b_resnet50_lr1e-4_noaug", 1e-4),
}
# CNN của các nhánh T/X/G (src/experiments/chung/pipeline.py, models/cnn/checkpoints.py): kích thước ảnh, lr, số epoch tối đa,
# patience; giống biến thể "đã chốt ở bước 4-5" (cột Ghi chú của results/L2/table.md), ví dụ a_vgg16 lr 1e-3, không phải CNN_FINAL.
CNN_CFG = {
    "a_lenet": (64, 1e-3, 60, 10), "a_dropout": (128, 1e-3, 40, 40), "a_vgg16": (224, 1e-3, 40, 8),
    "b_mobilenetv3": (224, 1e-4, 20, 5), "b_resnet50": (224, 1e-5, 20, 5)}

# ---- phân đoạn tách nền (src/core/segmentation.py, chữ ký hàm lấy từ đây; mask đã cache: data/cache/masks*_256.npy)
SEGMENT = dict(global_t=127,                         # global_threshold, ngưỡng cố định trên ảnh xám
               adaptive_block=51, adaptive_c=5,      # adaptive: vùng lân cận block×block, trừ c
               kmeans_k=2,                           # kmeans_color: số cụm trên màu Lab
               border_ring=8,                        # otsu_color_distance (mask của S2): bề rộng viền lấy màu nền
               surface_order=2, surface_iters=3, surface_small=128)   # background_surface (mask v2): bậc mặt nền, số vòng lặp, ảnh thu nhỏ

# ---- đánh giá cuối (src/experiments/chung/final_eval.py: bootstrap_ci, cũng dùng ở chung/pipeline.py, khoa/papers.py)
BOOTSTRAP_N = 2000                           # số lần lấy mẫu lại ảnh test cho khoảng tin cậy 95% (seed = SEED)

# ---- thí nghiệm bổ sung L4-L9 (kế hoạch v2 mục A.3; code ở src/experiments/<người>/grid_l*.py, hàm dùng chung và quy tắc chọn
# ở src/experiments/chung/grid.py). Mức đã có trong L1/L2 không chạy lại: đọc từ results/L1/records/ và results/cnn/.
LOGREG_C_EXT = (1000.0, 10000.0)             # L4a, L4b: C mở rộng của LogReg (lưới L1 dừng ở 100 = biên trên)
SVM_C_EXT = (100.0, 1000.0)                  # L4a, L4b: C mở rộng của Linear SVM (lưới L1 dừng ở 10)
HOG_GRID = dict(size=((64, 128), (128, 128)), cell=(8, 16), bins=(6, 9, 12))   # L4c: 12 biến thể HOG (64×128/8/9 đã có ở L1)
L5_LEVELS = {"bg": "Nền phẳng", "crop": "Cắt theo khung bao, giữ nền", "bg+crop": "Nền phẳng + cắt"}   # L5; mức "toàn ảnh" = L1
L5_CROP_MARGIN = 0.12                        # L5: lề của khung bao lấy từ mask S1 (mỗi phía, theo cạnh dài)
COLOR_BINS_GRID = {"rgb_hist": (16, 32, 64), "hsv_hist": ((4, 4, 4), (8, 8, 8), (16, 16, 16)), "hs_hist": ((4, 4), (8, 8), (16, 16))}   # L6
SCRATCH_LRS = (1e-2, 1e-3, 1e-4)             # L7: lr của a_lenet, a_dropout (1e-3 = lưới L2)
OFFLINE_AUG = 2                              # L8a: số bản tăng cường ngoại tuyến của mỗi ảnh train (lớp models/cnn/models.augmentation)
FT5_LRS = (1e-4, 1e-5)                       # L8b: lr khi mở băng block5 của VGG16
B_S1_LRS = (1e-2, 1e-3, 1e-4)                # L8c: lr của hướng B mức đóng băng (giai đoạn 1; 1e-3 = run _s1 đã có)
CNN_SEEDS = (42, 43, 44)                     # L7, L8d: vòng 1 chạy seed 42, vòng 2 thêm 43 và 44
SEED_TOL = 0.006                             # L7, L8d: ô có macro-F1 val >= cao nhất - 0.006 vào vòng 2 (ĐLC giữa seed ở results/N3/table_seeds.md)
EMBEDDINGS = {"vgg16": "VGG16 ImageNet, trung bình 7×7 (512 chiều)", "resnet50": "ResNet50 ImageNet, sau GAP (2048 chiều)",
              "mobilenetv3": "MobileNetV3-Small ImageNet, sau GAP (576 chiều)"}     # L9: thân đóng băng, chưa học trên chuối

# ---- thang giá trị đầu vào của từng thành phần (câu hỏi "ảnh đang ở thang 0-255 hay 0-1?")
INPUT_SCALE = {
    "Ảnh đọc vào, mọi mô hình": ("RGB uint8 0-255, resize 256×256 (cv2.INTER_AREA)", "src/core/data.py: read_rgb"),
    "Histogram RGB/HSV/H-S": ("đếm trên 0-255 (H của OpenCV: 0-179), chia tổng = 1; trước bộ phân lớp: z-score", "src/features/color.py"),
    "Moment màu": ("H/179, S/255, V/255 → 0-1", "src/features/color.py: color_moments"),
    "Màu chủ đạo": ("RGB/255 → 0-1", "src/features/color.py: dominant_colors"),
    "Vector cạnh": ("ảnh xám 0-255, không chia; z-score trước bộ phân lớp", "src/features/edge.py"),
    "HOG": ("ảnh xám 0-255; chuẩn hóa L2 theo block nên không phụ thuộc thang", "src/features/hog.py"),
    "a_lenet, a_dropout": ("0-255 vào, lớp Rescaling(1/255) trong mô hình → 0-1", "src/models/cnn/models.py"),
    "a_vgg16, b_resnet50": ("0-255, trừ trung bình ImageNet từng kênh, không chia 255", "src/models/cnn/models.py: _rgb_backbone"),
    "b_mobilenetv3": ("0-255 vào, mô hình tự đưa về -1…1 (include_preprocessing=True)", "src/models/cnn/models.py: b_backbone"),
}

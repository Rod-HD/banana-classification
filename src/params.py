"""Mọi tham số của đồ án ở một chỗ. Khi bị hỏi "tham số này đặt ở đâu", mở file này.

Các hàm lấy giá trị mặc định từ đây (chữ ký hàm), còn lời gọi giữ nguyên, nên khóa cache đặc trưng
(md5 của tham số ĐƯỢC TRUYỀN vào extract) và dạng `cfg` lưu trong results/ không đổi.
Giá trị nằm trong thân hàm (ví dụ mặc định của make_clf) được ghi lại ở đây và
tests/test_params.py kiểm tra hai nơi trùng nhau, để không phải sửa thân hàm thuật toán. Các dòng đó ghi
"ghi lại, sửa ở <file>": sửa ở params không đổi hành vi, phải sửa ở file kia (test_params báo lệch).

Chú thích cuối dòng là khóa slide dùng tham số đó (khóa ổn định, số trang do bước dựng slide tính).
"""

# ---- dữ liệu (src/experiments/chung/split_data.py, src/core/data.py)
SEED = 42                                    # chung-split: seed chia tập, khởi tạo trọng số, thứ tự lô
# chung-split: train, val, test, phân tầng theo lớp; ghi lại, sửa ở experiments/chung/split_data.py: make_splits
SPLIT = (0.70, 0.15, 0.15)
# chung-split, td-color-dev, qd-fusion-dev: 5-fold CV phân tầng trên train+val
N_FOLDS = 5
IMG_SIZE = 256                               # td-color-apply: ảnh RGB uint8 0-255, resize 256×256 bằng cv2.INTER_AREA

# ---- đặc trưng màu (src/features/color.py)
RGB_BINS = 32                                # td-color-apply: Hist RGB, 32 bin mỗi kênh
HSV_BINS = (8, 8, 8)                         # td-color-apply: Hist HSV; vì sao 8: M3, L6
HS_BINS = (8, 8)                             # td-color-apply: Hist H-S (bỏ kênh V)
# td-color-apply: số màu chủ đạo (k-means, khởi tạo k-means++, seed OpenCV 42)
DOMINANT_K = 3
DOMINANT_SIZE = 64                           # td-color-apply: ảnh thu nhỏ trước khi chạy k-means
CCV_LEVELS = 4                               # td-color-apply: CCV và Hist lượng tử, 4 mức mỗi kênh = 64 màu
CCV_TAU = 0.01                               # td-color-apply: ngưỡng liên kết của CCV, 1% diện tích ảnh

# ---- cạnh, HOG (src/features/edge.py, src/features/hog.py)
# td-edge-apply: 4 toán tử; ghi lại, sửa ở features/edge.py: KERNELS
EDGE_OPS = ("roberts", "prewitt", "sobel", "laplacian")
EDGE_OP = "sobel"                            # td-edge-apply: toán tử mặc định của edge_vector
HOG = dict(size=(64, 128), cell=8, bins=9, block=2, norm="L2")   # qd-hog-apply: size = (rộng, cao); 3780 chiều

# ---- bộ phân lớp và lưới L1 (src/models/traditional.py, src/experiments/chung/grid.py)
KNN_K = (1, 3, 5, 7, 9)                      # td-knn-apply, td-color-dev
KNN_WEIGHTS = ("uniform", "distance")        # td-knn-apply: bình chọn số đông / ưu tiên điểm gần
LOGREG_C = (0.01, 0.1, 1.0, 10.0, 100.0)     # qd-linear-apply
# mặc định của make_clf("knn"); ghi lại, sửa ở models/traditional.py: make_clf
KNN_DEFAULT = dict(n_neighbors=5, weights="uniform", metric="euclidean", algorithm="brute")
# mặc định của make_clf("logreg"); ghi lại, sửa ở models/traditional.py: make_clf
LOGREG_DEFAULT = dict(C=1.0, max_iter=2000)
# độ đo × chuẩn hóa của KNN trong lưới L1: "unit" (vector đơn vị) chỉ với đặc trưng đơn,
# "hellinger" chỉ với đặc trưng histogram (NONNEG ở experiments/chung/grid.py);
# đặc trưng ghép chỉ dùng 2 cặp đầu. Ghi lại, sửa ở experiments/chung/grid.py: clf_grid
# td-knn-apply
KNN_SCALINGS = (("euclidean", "standard"), ("manhattan", "standard"), ("euclidean", "unit"), ("euclidean", "hellinger"))

# ---- CNN (src/models/cnn/models.py, src/models/cnn/train.py)
CNN_INPUT_SIZE = {"a_lenet": 64, "a_vgg16": 224}   # k-lenet-apply, k-vgg16-apply
# CNN_TRAIN chỉ là MẶC ĐỊNH của models/cnn/train.py khi lệnh không truyền --lr/--epochs/--patience (run a_lenet, a_vgg16
# của lưới cơ sở CNN_RUNS), KHÔNG phải biến thể chốt. Biến thể chốt và lr của nó: CNN_FINAL bên dưới.
CNN_TRAIN = {  # lr, số epoch tối đa, patience (dừng sớm theo macro-F1 trên val); k-lenet-apply, k-vgg16-apply
    "a_lenet": (1e-3, 60, 10), "a_vgg16": (1e-4, 40, 8),
}
BATCH = 32                                   # k-lenet-apply: kích thước lô mặc định, bộ tối ưu Adam
IMAGENET_MEAN_RGB = [123.68, 116.779, 103.939]   # k-vgg16-apply: trừ trung bình ImageNet từng kênh, không chia 255

# ---- biến thể CNN chốt (src/experiments/khoa/grid_cnn.py: L11-L14; src/models/cnn/runs.py: final_run)
# Biến thể chốt cho đánh giá cuối = ô được chọn theo trung bình 3 seed (final_run đọc results/L13, L14, rồi L11, L12).
# Ghi lại kết quả mong đợi: (run, lr); test_params kiểm khi results/L11-L14 đã chạy bằng code hiện tại.
CNN_FINAL = {"a_lenet": ("a_lenet_s128_sgd1e-3_b16", 1e-3), "a_vgg16": ("a_vgg16_lr1e-3_adam1e-3_b16", 1e-3)}

# ---- phân đoạn tách nền (src/core/segmentation.py, chữ ký hàm lấy từ đây; mask đã cache: data/cache/masks*_256.npy)
SEGMENT = dict(global_t=127,                         # global_threshold, ngưỡng cố định trên ảnh xám
               adaptive_block=51, adaptive_c=5,      # adaptive: vùng lân cận block×block, trừ c
               kmeans_k=2,                           # kmeans_color: số cụm trên màu Lab
               border_ring=8,                        # otsu_color_distance (mask của S2): bề rộng viền lấy màu nền
               # background_surface (mask v2): bậc mặt nền, số vòng lặp, ảnh thu nhỏ
               surface_order=2, surface_iters=3, surface_small=128)

# ---- đánh giá cuối (src/experiments/chung/final_eval.py: bootstrap_ci, cũng dùng ở chung/pipeline.py)
BOOTSTRAP_N = 2000                           # số lần lấy mẫu lại ảnh test cho khoảng tin cậy 95% (seed = SEED)

# ---- lưới bổ sung (STEPS_NEW của từng người; hàm dùng chung và quy tắc chọn ở src/experiments/chung/grid.py).
# Mức đã có trong L1 không chạy lại: đọc từ results/L1/records/ và results/cnn/.
LOGREG_C_EXT = (1000.0, 10000.0)             # L4a, L4b: C mở rộng của LogReg (lưới L1 dừng ở 100 = biên trên)
# L4c: 12 biến thể HOG (64×128/8/9 đã có ở L1)
HOG_GRID = dict(size=((64, 128), (128, 128)), cell=(8, 16), bins=(6, 9, 12))
# L5; mức "toàn ảnh" = L1
L5_LEVELS = {"bg": "Nền phẳng", "crop": "Cắt theo khung bao, giữ nền", "bg+crop": "Nền phẳng + cắt"}
L5_CROP_MARGIN = 0.12                        # L5: lề của khung bao lấy từ mask S1 (mỗi phía, theo cạnh dài)
COLOR_BINS_GRID = {"rgb_hist": (16, 32, 64), "hsv_hist": ((4, 4, 4), (8, 8, 8), (16, 16, 16)),
                   "hs_hist": ((4, 4), (8, 8), (16, 16))}   # L6
SCRATCH_LRS = (1e-2, 1e-3, 1e-4)             # L11: lr của a_lenet (1e-3 = CNN_TRAIN)
CNN_SEEDS = (42, 43, 44)                     # L11-L14: mỗi ô chạy 3 seed
DOMINANT_GRID = (2, 3, 4, 5, 8)              # L10: số màu chủ đạo (3 = L1)
CCV_GRID = dict(levels=(2, 4, 8), tau=(0.005, 0.01, 0.02))   # L10: mức lượng tử mỗi kênh × ngưỡng liên kết (4, 1% = L1)
# L13, L14: (bộ tối ưu, hệ số nhân lr của ô chốt); SGD (momentum 0.9) dò 3 mức lr như Adam ở L11/L12
OPT_GRID = (("adam", 1), ("sgd", 10), ("sgd", 1), ("sgd", 0.1))
BATCH_GRID = (16, 32, 64)                    # L13, L14
EMBEDDINGS = {"vgg16": "VGG16 ImageNet, trung bình 7×7 (512 chiều)"}   # L9: thân đóng băng, chưa học trên chuối

# ---- thang giá trị đầu vào của từng thành phần (câu hỏi "ảnh đang ở thang 0-255 hay 0-1?")
INPUT_SCALE = {
    "Ảnh đọc vào, mọi mô hình": ("RGB uint8 0-255, resize 256×256 (cv2.INTER_AREA)", "src/core/data.py: read_rgb"),
    "Histogram RGB/HSV/H-S": ("đếm trên 0-255 (H của OpenCV: 0-179), chia tổng = 1; trước bộ phân lớp: z-score",
                              "src/features/color.py"),
    "Moment màu": ("H/179, S/255, V/255 → 0-1", "src/features/color.py: color_moments"),
    "Màu chủ đạo": ("RGB/255 → 0-1", "src/features/color.py: dominant_colors"),
    "Vector cạnh": ("ảnh xám 0-255, không chia; z-score trước bộ phân lớp", "src/features/edge.py"),
    "HOG": ("ảnh xám 0-255; chuẩn hóa L2 theo block nên không phụ thuộc thang", "src/features/hog.py"),
    "a_lenet": ("0-255 vào, lớp Rescaling(1/255) trong mô hình → 0-1", "src/models/cnn/models.py"),
    "a_vgg16": ("0-255, trừ trung bình ImageNet từng kênh, không chia 255", "src/models/cnn/models.py: vgg16_features"),
}

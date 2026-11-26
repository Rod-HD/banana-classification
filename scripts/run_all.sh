#!/usr/bin/env bash
# Chạy lại toàn bộ thí nghiệm của đồ án theo người phụ trách. Mỗi phần là một danh sách bước có thứ tự
# (STEPS trong src/experiments/<người>/__main__.py); mỗi bước chạy trong một tiến trình riêng, log vào logs/.
#
#   bash scripts/run_all.sh                    # chung-truoc, quocduy, thaiduy, khoa, chung-sau
#   bash scripts/run_all.sh khoa chung-sau     # chỉ vài phần
#   python -m src.run --who khoa --dry-run     # xem trước các bước của một phần, không chạy
#   python -m src.run --list                   # mọi mã thí nghiệm, chủ, module
# Các phần: chung-truoc (môi trường, chia dữ liệu) | quocduy | thaiduy | khoa | chung-sau (gộp L1, bảng tổng, đánh giá cuối,
# báo cáo, slide). Mỗi người chỉ ghi vào thư mục kết quả của mình (results/OWNERS.md), nhưng có đọc kết quả của người khác
# (bảng "Ai đọc kết quả của ai" trong OWNERS.md, ví dụ L3 của thaiduy đọc results/L1/records/mau.json của quocduy):
# chạy song song trên ba máy chỉ đúng khi các kết quả đó đã có sẵn (đã commit); chạy lại toàn bộ thì giữ thứ tự mặc định.
#   FRESH=1 bash scripts/run_all.sh    # xóa data/cache/ trước (rút lại toàn bộ đặc trưng)
#   RETRAIN=1 bash scripts/run_all.sh  # xóa checkpoints/ trước (huấn luyện lại mọi CNN từ đầu; thời gian huấn luyện đã ghi là 3,3 giờ)
#   SKIP_DONE=1 bash scripts/run_all.sh quocduy thaiduy   # nhánh T, X: bỏ qua cấu hình đã có kết quả (chạy tiếp sau khi bị ngắt)
#
# Trọng số CNN đã huấn luyện có sẵn trong checkpoints/<run>/best.keras, nên mặc định các bước huấn luyện
# không chạy lại: mỗi lệnh train (luôn kèm --resume) nạp trọng số đã lưu rồi chấm lại.
#
# Yêu cầu: đã cài thư viện (bash scripts/setup_env.sh) và có ảnh trong data/raw/
# (có sẵn trong repo; tải lại từ nguồn bằng bash scripts/download_data.sh).
set -euo pipefail
cd "$(dirname "$0")/.."
export PYTHONHASHSEED=42 TF_CPP_MIN_LOG_LEVEL=2 PYTHONUTF8=1
mkdir -p logs
[ "${FRESH:-0}" = "1" ] && rm -rf data/cache
[ "${RETRAIN:-0}" = "1" ] && rm -rf checkpoints

PARTS=("$@")
[ ${#PARTS[@]} -eq 0 ] && PARTS=(chung-truoc quocduy thaiduy khoa chung-sau)
for w in "${PARTS[@]}"; do
  case "$w" in   # nhánh T (quocduy) và nhánh B (khoa) cần bản Augmented của tác giả
    quocduy|khoa|chung) [ -d data/aug_author/bangla_kola ] || bash scripts/download_data.sh augmented ;;
  esac
  python -m src.run --who "$w"
done

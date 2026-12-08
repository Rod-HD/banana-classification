#!/usr/bin/env bash
# Chạy lại toàn bộ thí nghiệm của đồ án theo người phụ trách. Mỗi phần là một danh sách bước có thứ tự
# (STEPS trong src/experiments/<người>/__main__.py); mỗi bước chạy trong một tiến trình riêng, log vào logs/.
#
#   bash scripts/run_all.sh                    # thứ tự chuẩn (xem phần "Thứ tự chuẩn" cuối file và README)
#   bash scripts/run_all.sh khoa chung-sau     # chỉ vài phần
#   python -m src.run --who khoa --dry-run     # xem trước các bước của một phần, không chạy
#   python -m src.run --list                   # mọi mã thí nghiệm, chủ, module
# Các phần: chung-truoc (môi trường, chia dữ liệu, D1) | thaiduy (phần 1) | quocduy (phần 2) | khoa (phần 3, CNN) |
# chung-sau (gộp L1, đánh giá cuối, nhánh G, báo cáo, slide). Mỗi người chỉ ghi vào thư mục kết quả của mình
# (results/OWNERS.md), nhưng có đọc kết quả của người khác (bảng "Ai đọc kết quả của ai" trong OWNERS.md, ví dụ L3 của
# quocduy đọc results/L1/records/mau.json của thaiduy):
# chạy song song trên ba máy chỉ đúng khi các kết quả đó đã có sẵn (đã commit); chạy lại toàn bộ thì giữ thứ tự mặc định.
#   FRESH=1 bash scripts/run_all.sh    # xóa data/cache/ trước (rút lại toàn bộ đặc trưng)
#   RETRAIN=1 bash scripts/run_all.sh  # xóa checkpoints/ trước (huấn luyện lại mọi CNN từ đầu)
#   SKIP_DONE=1 bash scripts/run_all.sh chung-sau   # nhánh G: bỏ qua cấu hình đã có kết quả (chạy tiếp sau khi bị ngắt)
#
# Trọng số CNN đã huấn luyện có sẵn trong checkpoints/<run>/best.keras (các run LeNet cơ sở và các ô được chọn ở L11-L14, cả 3 seed; VGG16 chỉ run được chọn seed 42,
# vì mỗi file ~99 MiB), nên mặc định các bước huấn luyện không chạy lại: mỗi lệnh train (luôn kèm --resume) nạp
# trọng số đã lưu rồi chấm lại; run VGG16 thiếu best.keras sẽ được huấn luyện lại.
#
# Yêu cầu: đã cài thư viện (bash scripts/setup_env.sh) và có ảnh trong data/raw/
# (có sẵn trong repo; tải lại từ nguồn bằng bash scripts/download_data.sh).
set -euo pipefail
cd "$(dirname "$0")/.."
export PYTHONHASHSEED=42 TF_CPP_MIN_LOG_LEVEL=2 PYTHONUTF8=1
mkdir -p logs
[ "${FRESH:-0}" = "1" ] && rm -rf data/cache
[ "${RETRAIN:-0}" = "1" ] && rm -rf checkpoints

if [ $# -gt 0 ]; then                  # chỉ vài phần, theo thứ tự đã nêu
  for w in "$@"; do
    python -m src.run --who "$w"
  done
  exit 0
fi

# Thứ tự chuẩn khi chạy lại toàn bộ. Không gọi --who quocduy/thaiduy/chung-sau lần lượt được: select_traditional chạy
# lại sau L10 sẽ ghi đè selected.json (trad_color = CCV do L10 chốt) về Hist HSV, và các lưới --new bị bỏ sót.
ph() { python -m src.run "$@"; }
[ "${RETRAIN:-0}" = "1" ] && ph --who khoa      # huấn luyện các run CNN cơ sở trước (mặc định đã có checkpoints/)
ph --who chung-truoc                              # môi trường, chia dữ liệu, D1
ph select_traditional
ph L4a L4b L4c
ph L5 L6
ph L10                                            # L10 thay trad_color trong selected.json
python -m src.experiments.quocduy.select --tables   # dựng lại table_selected.md theo selected.json sau L10
ph M1 M2 M3 M4 M5 M6 P1 P2 P3 P4 S1 S2 L1-mau L1-canh C1 C2 C3 C4 C5 P5 L1-hinh
ph L9
ph L11 L12 L13 L14                                # lưới CNN; ô chọn ở L13/L14 là biến thể chốt (final_run)
ph cnn L1 L3
ph I1 N1 N2 N7 N8 S2CNN
ph final
python -m src.experiments.chung.error_analysis
python -m src.experiments.chung.error_figs
ph G D2
python -m src.experiments.chung.summarize
python -m src.experiments.chung.export_demo
python -m src.experiments.chung.hand_calc
ph --owners

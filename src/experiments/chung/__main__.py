"""Các bước chung, một người chạy: python -m src.run --who chung-truoc (trước ba người) và --who chung-sau (sau khi đã gộp code
và kết quả của ba người). Chỉ bước chung ghi các file tổng hợp (summary, final, L1/metrics.json, L2/table.md, report, slide).

chung-truoc: môi trường, chia dữ liệu. chung-sau: bảng mọi run CNN, gộp L1 từ records/, bảng tổng L2, đánh giá cuối,
tổng hợp, mô hình demo, báo cáo, slide, results/OWNERS.md.
OUTPUTS: những gì bước chung ghi ngoài thư mục của các mã thí nghiệm.
"""
import sys

STEPS = [("python", "src.experiments.chung.env_info"), ("python", "src.experiments.chung.split_data")]
STEPS_SAU = ["cnn", "L1", "L2", "final",                           # đánh giá cuối dùng biến thể chọn theo L2, nên chạy sau L2
             ("python", "src.experiments.chung.error_analysis"), ("python", "src.experiments.chung.error_figs"),   # hình lỗi: cần final
             ("python", "src.core.stress"), "G", "so_sanh_nhanh",    # bộ kiểm tra khó, nhánh G, so sánh bốn nhánh
             ("python", "src.experiments.chung.summarize"),
             ("python", "src.experiments.chung.export_demo"), ("python", "src.experiments.chung.hand_calc"),
             ("python", "src.reporting.fig_overview"), ("python", "src.reporting.fig_ideas"), ("python", "src.reporting.build_report"),
             ("python", "src.reporting.slides.build"), ("python", "src.run", "--owners"),
             ("python", "src.reporting.build_latex")]                # report.pdf: cần pdflatex và pandoc (README, mục Cài đặt), nên để cuối
OUTPUTS = ["results/environment.txt", "results/data/", "results/figures/data_*", "results/figures/near_duplicates_*",
           "results/final/", "results/summary.*", "results/hand_calc/", "results/figures/E_stress_examples.png",
           "results/figures/problem_io.png", "results/figures/method_overview.png", "results/figures/demo_*",
           "results/figures/errors_*", "results/figures/idea_*",
           "results/cnn/table_checkpoints.md", "results/cnn/table_slim.md", "results/OWNERS.md",
           "data/splits/", "models/", "report/", "slides/", "docs/kich-ban-thuyet-trinh.md"]

if __name__ == "__main__":
    from ...run import main
    who = sys.argv[1] if sys.argv[1:2] in (["chung-truoc"], ["chung-sau"]) else "chung"
    main(["--who", who, *sys.argv[1 + (who != "chung"):]])

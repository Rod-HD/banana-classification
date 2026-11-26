"""L1 trên họ màu: mọi đặc trưng màu × mọi cấu hình KNN, LogReg, Linear SVM (5-fold CV). Ghi results/L1/records/mau.json.

    python -m src.experiments.quocduy.color_grid"""
from __future__ import annotations

import argparse

from ...core.experiment import experiment
from ..chung.grid import L1_FAMILIES, l1


@experiment("L1-QD", "L1: lưới đầy đủ trên họ màu", outputs=("results/L1/records/mau.json",))
def l1_qd(n_jobs: int = -2):
    return l1(n_jobs, L1_FAMILIES["L1-QD"])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", nargs="+", default=["L1-QD"], choices=["L1-QD"])
    ap.add_argument("--jobs", type=int, default=-2, help="số tiến trình song song (mặc định: mọi nhân trừ một)")
    a = ap.parse_args()
    if "L1-QD" in a.only:
        l1(a.jobs, L1_FAMILIES["L1-QD"])


if __name__ == "__main__":
    main()

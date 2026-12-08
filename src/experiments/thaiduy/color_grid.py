"""L1 trên họ màu: mọi đặc trưng màu × mọi cấu hình KNN và LogReg (5-fold CV). Ghi results/L1/records/mau.json.

    python -m src.experiments.thaiduy.color_grid"""
from __future__ import annotations

import argparse

from ...core.experiment import experiment
from ..chung.grid import L1_FAMILIES, l1


@experiment("L1-mau", "L1: lưới đầy đủ trên họ màu", outputs=("results/L1/records/mau.json",))
def l1_mau(n_jobs: int = -2):
    return l1(n_jobs, L1_FAMILIES["L1-mau"])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", nargs="+", default=["L1-mau"], choices=["L1-mau"])
    ap.add_argument("--jobs", type=int, default=-2, help="số tiến trình song song (mặc định: mọi nhân trừ một)")
    a = ap.parse_args()
    if "L1-mau" in a.only:
        l1(a.jobs, L1_FAMILIES["L1-mau"])


if __name__ == "__main__":
    main()

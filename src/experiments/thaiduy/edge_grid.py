"""L1 trên họ cạnh: 4 toán tử cạnh × mọi cấu hình KNN và LogReg (5-fold CV). Ghi results/L1/records/canh.json.

    python -m src.experiments.thaiduy.edge_grid"""
from __future__ import annotations

import argparse

from ...core.experiment import experiment
from ..chung.grid import L1_FAMILIES, l1


@experiment("L1-canh", "L1: lưới đầy đủ trên họ cạnh", outputs=("results/L1/records/canh.json",))
def l1_canh(n_jobs: int = -2):
    return l1(n_jobs, L1_FAMILIES["L1-canh"])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", nargs="+", default=["L1-canh"], choices=["L1-canh"])
    ap.add_argument("--jobs", type=int, default=-2, help="số tiến trình song song (mặc định: mọi nhân trừ một)")
    a = ap.parse_args()
    if "L1-canh" in a.only:
        l1(a.jobs, L1_FAMILIES["L1-canh"])


if __name__ == "__main__":
    main()

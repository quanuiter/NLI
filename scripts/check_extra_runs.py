"""Kiểm tra đủ kết quả của các thí nghiệm bổ sung (PoE, thêm seed, PoE kết hợp học chuyển giao).

Chạy bằng lệnh riêng (!python ...) để thấy file vừa ghi vào Drive.

    python scripts/check_extra_runs.py --part poe       # PhoBERT + PoE (M4P) S1 3 seed + PhoBERT S1 seed 123, 2024
    python scripts/check_extra_runs.py --part seeds     # thêm seed M2, M3 (S1), XLM-R (S1, S2, S3)
    python scripts/check_extra_runs.py --part transfer  # PoE kết hợp học chuyển giao ở S3 (M4D, M4P) 3 seed + PhoBERT S1 seed 2024 còn thiếu
"""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.evaluate import RESULTS_DIR  # noqa: E402

S1 = ["xnli_test", "vianli_test", "vinli_test"]
S2 = ["vianli_test", "vinli_test"]
NEED = {
    "poe": [("M4P", "S1", t, s) for t in S1 for s in (42, 123, 2024)] + [("M4", "S1", t, s) for t in S1 for s in (123, 2024)],
    "seeds": [(m, "S1", t, s) for m in ("M2", "M3", "M5") for t in S1 for s in (123, 2024)]
          + [("M5", sc, t, s) for sc in ("S2", "S3") for t in S2 for s in (123, 2024)],
    "transfer": [(m, "S3", t, s) for m in ("M4D", "M4P") for t in S2 for s in (42, 123, 2024)]
          + [("M4", "S1", t, 2024) for t in S1],
}

ap = argparse.ArgumentParser()
ap.add_argument("--part", choices=list(NEED), required=True)
args = ap.parse_args()
need = NEED[args.part]
missing, rows = [], []
for m, sc, t, s in need:
    f = RESULTS_DIR / f"{m}_{sc}_{t}_seed{s}.json"
    if not f.exists():
        missing.append(f.name)
        continue
    r = json.load(open(f))
    rows.append(f"{f.stem}: accuracy {r['accuracy'] * 100:.1f}, macro-F1 {r['macro_f1'] * 100:.1f}")
print("\n".join(rows))
print(f"THIẾU {len(missing)} file:", missing) if missing else print(f"Đủ {len(need)} file kết quả.")

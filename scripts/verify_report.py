"""Đối chiếu số liệu trong các bảng kết quả của báo cáo với results/ (task W6-03).

Chạy: python scripts/verify_report.py [docs/BaoCao_NLI.md]
Hỗ trợ cả định dạng mới (3 bảng tách theo kịch bản S1/S2/S3: Bảng 4.4, 4.5, 4.6 với cột Acc và Macro F1 riêng)
lẫn định dạng cũ (1 bảng gộp "acc / F1"). In mọi ô lệch; mã thoát 1 nếu có ô lệch.
"""

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.evaluate import summarize  # noqa: E402

ROWS = [
    ("M0", ("| Nhãn đa số |", "| M0")),
    ("M1", ("| TF-IDF + LR |", "| M1 ")),
    ("M1h", ("| Chỉ hypothesis", "| M1-h")),
    ("M2", ("| fastText + FFNN |", "| M2")),
    ("M3", ("| BiLSTM |", "| M3")),
    ("M4", ("| PhoBERT-base |", "| M4")),
    ("M5", ("| XLM-R-base |", "| M5")),
    ("M6", ("| mDeBERTa-v3", "| M6")),
    ("M7", ("| Qwen2.5-7B", "| M7")),
    ("M4P", ("| PhoBERT + PoE", "| M4P")),
    ("M4D", ("| PhoBERT (PoE S1", "| M4D")),
    ("E3", ("| Ensemble (PhoBERT + XLM-R + mDeBERTa-v3, S2)", "| E3")),
    ("E4", ("| Ensemble (PhoBERT S3 + XLM-R S3 + mDeBERTa-v3 S2)", "| E4")),
]
SPLIT_TABLES = [
    ("Bảng 4.4.", "S1", ["xnli_test", "vianli_test", "vinli_test"]),
    ("Bảng 4.5.", "S2", ["vianli_test", "vinli_test"]),
    ("Bảng 4.6.", "S3", ["vianli_test", "vinli_test"]),
]
NUM = r"(\d+,\d)(?:\s*±\s*(\d+,\d))?"


def fmt(x):
    return f"{x * 100:.1f}".replace(".", ",")


def match_model(line):
    for model, prefixes in ROWS:
        if line.startswith(prefixes):
            return model
    return None


def extract_table_after(lines, marker):
    idx = next((i for i, l in enumerate(lines) if marker in l and l.startswith("**Bảng ")), None)
    if idx is None:
        return None
    j = idx + 1
    while j < len(lines) and not lines[j].startswith("|"):
        j += 1
    tbl = []
    while j < len(lines) and lines[j].startswith("|"):
        tbl.append(lines[j])
        j += 1
    return tbl


def main():
    path = Path(sys.argv[1] if len(sys.argv) > 1 else "docs/BaoCao_NLI.md")
    lines = path.read_text(encoding="utf-8").splitlines()
    t = summarize().set_index(["model", "scenario", "test_set"])
    checked, bad = 0, []

    for marker, sc, test_sets in SPLIT_TABLES:
        tbl = extract_table_after(lines, marker)
        if not tbl or len(tbl) < 3:
            bad.append(f"{marker}: không tìm thấy bảng kết quả")
            continue
        for line in tbl[2:]:
            model = match_model(line)
            if model is None:
                bad.append(f"{marker}: không nhận diện được dòng '{line[:50]}'")
                continue
            cells = [c.strip() for c in line.strip("|").split("|")[1:]]
            expected_cols = len(test_sets) * 2
            if len(cells) < expected_cols:
                bad.append(f"{marker} {model}: thiếu cột ({len(cells)} < {expected_cols})")
                continue
            eff_sc = "S0" if (model in ("M6", "M7") and sc == "S1") else ("FS" if (model == "M7" and sc == "S2") else sc)
            for idx_ts, ts in enumerate(test_sets):
                acc_cell = cells[2 * idx_ts]
                f1_cell = cells[2 * idx_ts + 1]
                if acc_cell in ("–", "-", "") and f1_cell in ("–", "-", ""):
                    continue
                key = (model, eff_sc, ts)
                if key not in t.index:
                    bad.append(f"{model} {eff_sc} {ts}: không có kết quả trong results/")
                    continue
                r = t.loc[key]
                want = [
                    ("accuracy", acc_cell, fmt(r["accuracy_mean"]), fmt(r["accuracy_std"]) if r["accuracy_count"] > 1 else ""),
                    ("macro F1", f1_cell, fmt(r["macro_f1_mean"]), fmt(r["macro_f1_std"]) if r["macro_f1_count"] > 1 else ""),
                ]
                for metric_name, cell, w_mean, w_std in want:
                    clean = cell.replace("*", "").replace("†", "").strip()
                    m = re.findall(NUM, clean)
                    if len(m) != 1:
                        bad.append(f"{model} {eff_sc} {ts} {metric_name}: ô '{cell}' không đọc được")
                        continue
                    got_mean, got_std = m[0]
                    checked += 1
                    if got_mean != w_mean or got_std != w_std:
                        bad.append(
                            f"{model} {eff_sc} {ts} {metric_name}: báo cáo {got_mean} ± {got_std or '-'}, results {w_mean} ± {w_std or '-'}"
                        )

    print(f"Đã đối chiếu {checked} số trong {path}.")
    for b in bad:
        print("LỆCH:", b)
    print("Khớp hết." if not bad else f"{len(bad)} chỗ lệch.")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()

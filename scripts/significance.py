"""Kiểm định chênh lệch giữa các mô hình trên từng câu của tập test (W7-05, không cần GPU).

Chạy: python scripts/significance.py
Ra:   results/analysis/kiem_dinh.csv

Kiểm định t trên 3 seed (dùng ở mục 4) chỉ có 3 điểm dữ liệu mỗi bên nên rất yếu. Ở đây tận dụng việc hai mô hình được
chấm trên **cùng** các câu test:
  1. Bootstrap ghép cặp (paired bootstrap, 10.000 lần): mỗi lần lấy lại n câu có hoàn lại, tính accuracy và macro-F1 của
     từng seed trên mẫu đó rồi lấy trung bình seed, ghi chênh lệch A − B. Báo khoảng tin cậy 95% (phân vị 2,5 và 97,5)
     và p hai phía = 2 · min(tỉ lệ chênh ≤ 0, tỉ lệ chênh ≥ 0). Mọi so sánh trên cùng tập test dùng chung các mẫu bootstrap.
  2. McNemar chính xác trên accuracy, so lần chạy seed nhỏ nhất của mỗi bên (seed 42; ensemble và M1 chỉ có 1 lần chạy).
     Không dùng "đúng ở đa số seed" vì hai mô hình có số seed khác nhau sẽ bị chấm theo ngưỡng khác nhau.
     b = số câu A đúng B sai, c = số câu A sai B đúng, p = kiểm định nhị thức b so với b + c.
Bootstrap chỉ tính dao động do chọn câu test; dao động do seed đã nằm trong trung bình seed. Hai cách bổ sung cho kiểm định t.

Danh sách so sánh là các so sánh mà báo cáo dùng để kết luận (mục 4.5 và mục 5), không chọn theo kết quả.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import numpy as np
import pandas as pd
from scipy.stats import binomtest

from src.data import LABELS
from src.evaluate import RESULTS_DIR

N_BOOT = 10_000
# (A, B, tập test, câu hỏi trong báo cáo)
COMPARISONS = [
    (("M6", "S2"), ("M4", "S2"), "vianli_test", "M6 hơn PhoBERT trên ViANLI?"),
    (("M6", "S2"), ("M4", "S2"), "vinli_test", "M6 hơn PhoBERT trên ViNLI?"),
    (("M7", "FS"), ("M4", "S2"), "vianli_test", "M7 few-shot so với PhoBERT S2"),
    (("M7", "FS"), ("M6", "S2"), "vianli_test", "M7 few-shot so với M6"),
    (("M7", "FS"), ("M6", "S2"), "vinli_test", "M7 few-shot so với M6 trên ViNLI"),
    (("M4", "S2"), ("M5", "S2"), "vianli_test", "PhoBERT so với XLM-R (S2)"),
    (("M4", "S3"), ("M5", "S3"), "vianli_test", "PhoBERT so với XLM-R (S3)"),
    (("M4", "S1"), ("M5", "S1"), "xnli_test", "PhoBERT so với XLM-R (S1, XNLI)"),
    (("M4", "S3"), ("M4", "S2"), "vianli_test", "S3 so với S2 (PhoBERT, ViANLI)"),
    (("M4", "S3"), ("M4", "S2"), "vinli_test", "S3 so với S2 (PhoBERT, ViNLI)"),
    (("M1", "S2"), ("M4", "S2"), "vianli_test", "M1 ngang PhoBERT trên ViANLI?"),
    (("M3", "S1"), ("M2", "S1"), "xnli_test", "BiLSTM so với vector trung bình (XNLI)"),
    (("M4", "S1"), ("M3", "S1"), "xnli_test", "PhoBERT so với BiLSTM (XNLI)"),
    (("M4P", "S1"), ("M4", "S1"), "vianli_test", "Khử mẹo S1 (ViANLI)"),
    (("M4P", "S1"), ("M4", "S1"), "xnli_test", "Khử mẹo S1 (XNLI)"),
    (("M4P", "S1"), ("M4", "S1"), "vinli_test", "Khử mẹo S1 (ViNLI)"),
    (("M4D", "S3"), ("M4", "S3"), "vianli_test", "Khử mẹo rồi học ViANLI (ViANLI)"),
    (("M4D", "S3"), ("M4", "S3"), "vinli_test", "Khử mẹo rồi học ViANLI (ViNLI)"),
    (("M4P", "S3"), ("M4", "S3"), "vianli_test", "Khử mẹo cả 2 giai đoạn (ViANLI)"),
    (("M4P", "S3"), ("M4", "S3"), "vinli_test", "Khử mẹo cả 2 giai đoạn (ViNLI)"),
    (("E3", "S2"), ("M6", "S2"), "vianli_test", "Ensemble E3 so với M6"),
    (("E4", "S3"), ("M6", "S2"), "vinli_test", "Ensemble E4 so với M6 (ViNLI)"),
]


def load_runs(model: str, scenario: str, test_set: str):
    """Mảng nhãn thật (n,) và dự đoán (số seed, n) theo thứ tự id; None nếu chưa có kết quả."""
    files = sorted((RESULTS_DIR / "preds").glob(f"{model}_{scenario}_{test_set}_seed*.csv"),
                   key=lambda f: int(f.stem.rsplit("seed", 1)[1]))   # seed 42 trước 123, 2024
    if not files:
        return None
    frames = [pd.read_csv(f).sort_values("id").reset_index(drop=True) for f in files]
    idx = {l: i for i, l in enumerate(LABELS)}
    y = frames[0]["label"].map(idx).to_numpy()
    for f in frames[1:]:
        assert (f["id"].to_numpy() == frames[0]["id"].to_numpy()).all()
    preds = np.stack([f["pred"].map(idx).to_numpy() for f in frames])
    return frames[0]["id"].to_numpy(), y, preds


def metrics_from_weights(w: np.ndarray, y: np.ndarray, pred: np.ndarray):
    """Accuracy và macro-F1 cho từng mẫu bootstrap (w: số lần mỗi câu được chọn, kích thước B × n)."""
    onehot = np.zeros((len(y), 9), dtype=np.float32)
    onehot[np.arange(len(y)), y * 3 + pred] = 1
    cm = (w @ onehot).reshape(-1, 3, 3)                       # B × nhãn thật × dự đoán
    tp = np.diagonal(cm, axis1=1, axis2=2)
    acc = tp.sum(1) / cm.sum((1, 2))
    prec_den, rec_den = cm.sum(1), cm.sum(2)
    f1 = np.where(prec_den + rec_den > 0, 2 * tp / np.maximum(prec_den + rec_den, 1e-9), 0.0)
    return acc, f1.mean(1)


def main():
    rng = np.random.default_rng(0)
    weights, rows = {}, []
    for (ma, sa), (mb, sb), ts, question in COMPARISONS:
        a, b = load_runs(ma, sa, ts), load_runs(mb, sb, ts)
        if a is None or b is None:
            print(f"Bỏ qua {ma} {sa} – {mb} {sb} ({ts}): chưa có kết quả")
            continue
        assert (a[0] == b[0]).all() and (a[1] == b[1]).all(), "hai mô hình phải dùng cùng tập test"
        y, n = a[1], len(a[1])
        if ts not in weights:
            weights[ts] = rng.multinomial(n, np.full(n, 1 / n), size=N_BOOT).astype(np.float32)
        w = weights[ts]
        stats = {}
        for name, (_, _, preds) in (("A", a), ("B", b)):
            per_seed = [metrics_from_weights(w, y, p) for p in preds]
            stats[name] = (np.mean([s[0] for s in per_seed], 0), np.mean([s[1] for s in per_seed], 0))
            point = [metrics_from_weights(np.ones((1, n), np.float32), y, p) for p in preds]
            stats[name + "_point"] = (np.mean([p[0][0] for p in point]), np.mean([p[1][0] for p in point]))
        row = {"cau_hoi": question, "A": f"{ma} {sa}", "B": f"{mb} {sb}", "tap_test": ts,
               "so_seed_A": len(a[2]), "so_seed_B": len(b[2])}
        for k, name in ((0, "acc"), (1, "f1")):
            d = stats["A"][k] - stats["B"][k]
            row[f"{name}_A"] = round(float(stats["A_point"][k]) * 100, 1)
            row[f"{name}_B"] = round(float(stats["B_point"][k]) * 100, 1)
            row[f"chenh_{name}"] = round(float(stats["A_point"][k] - stats["B_point"][k]) * 100, 1)
            row[f"ci95_{name}"] = f"[{np.percentile(d, 2.5) * 100:.1f}; {np.percentile(d, 97.5) * 100:.1f}]"
            row[f"p_boot_{name}"] = round(float(min(1.0, 2 * min((d <= 0).mean(), (d >= 0).mean()))), 4)
        ca, cb = a[2][0] == y, b[2][0] == y
        nb, nc = int((ca & ~cb).sum()), int((~ca & cb).sum())
        row.update({"mcnemar_A_dung_B_sai": nb, "mcnemar_A_sai_B_dung": nc,
                    "p_mcnemar": round(binomtest(nb, nb + nc, 0.5).pvalue, 4) if nb + nc else 1.0})
        rows.append(row)
    out = pd.DataFrame(rows)
    (RESULTS_DIR / "analysis").mkdir(parents=True, exist_ok=True)
    out.to_csv(RESULTS_DIR / "analysis" / "kiem_dinh.csv", index=False, encoding="utf-8-sig")
    show = ["cau_hoi", "tap_test", "acc_A", "acc_B", "chenh_acc", "ci95_acc", "p_boot_acc", "chenh_f1", "ci95_f1",
            "p_boot_f1", "mcnemar_A_dung_B_sai", "mcnemar_A_sai_B_dung", "p_mcnemar"]
    with pd.option_context("display.width", 250, "display.max_columns", 20):
        print(out[show].to_string(index=False))
    print(f"\nĐã lưu {RESULTS_DIR / 'analysis' / 'kiem_dinh.csv'}")


if __name__ == "__main__":
    main()

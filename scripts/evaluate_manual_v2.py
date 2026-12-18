"""Tổng hợp và tính độ đồng thuận cho đợt gán nhãn độc lập 50 mẫu Vòng 2 (2 người × 50 mẫu).

Cách chạy sau khi cả Quân và Quang điền đủ 50/50 mẫu trên Google Sheets:
    uv run --with pandas --with scikit-learn python scripts/evaluate_manual_v2.py

Script tự đọc 2 Google Sheet từ data/manual/blind_v2_config.json bằng CLI `gsheets`,
giải mã ngược mã mẫu (Q01..Q50, T01..T50) về `stt` gốc trong data/manual/50_mau.csv và báo cáo:
- Tiến độ & kiểm tra hợp lệ của từng người gán
- Inter-Annotator Agreement (IAA: % đồng thuận & Cohen's kappa giữa Quân và Quang) trên toàn bộ 50 mẫu, XNLI-vi (25) và ViANLI (25)
- Độ đồng thuận với nhãn gốc của từng người gán và của tập các mẫu 2 người đồng thuận
- Ma trận nhầm lẫn và danh sách các mẫu 2 người gán khác nhau để thảo luận chốt nhãn (nếu cần)
- Lưu bảng tổng hợp ra data/manual/gan_nhan_v2_tong_hop.csv
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pandas as pd
from sklearn.metrics import cohen_kappa_score, confusion_matrix

ROOT = Path(__file__).resolve().parents[1]
MANUAL_DIR = ROOT / "data" / "manual"
CONFIG_PATH = MANUAL_DIR / "blind_v2_config.json"
CSV_50 = MANUAL_DIR / "50_mau.csv"
OUT_CSV = MANUAL_DIR / "gan_nhan_v2_tong_hop.csv"
LABELS = ["entailment", "neutral", "contradiction"]


def fetch_sheet_annotations(spreadsheet_id: str, code_to_stt: dict[str, int]) -> pd.DataFrame:
    cmd = ["gsheets", "readonly", "read", spreadsheet_id, "Gan_nhan_50_mau!A4:E53", "--json"]
    res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    raw = json.loads(res.stdout)
    rows = raw.get("values", raw) if isinstance(raw, dict) else raw

    records = []
    for r in rows:
        if not r or not str(r[0]).strip():
            continue
        code = str(r[0]).strip()
        label = str(r[3]).strip().lower() if len(r) > 3 and r[3] is not None else ""
        note = str(r[4]).strip() if len(r) > 4 and r[4] is not None else ""
        if code not in code_to_stt:
            raise ValueError(f"Mã mẫu không khớp config: {code!r}")
        records.append({"stt": code_to_stt[code], "code": code, "label": label, "note": note})
    return pd.DataFrame(records)


def report_pair(title: str, y_true: list[str], y_pred: list[str]) -> None:
    n = len(y_true)
    if n < 2:
        print(f"  {title}: chưa đủ mẫu ({n})")
        return
    agree = sum(a == b for a, b in zip(y_true, y_pred))
    kappa = cohen_kappa_score(y_true, y_pred, labels=LABELS)
    print(f"  {title:<32s}  {agree:2d}/{n:2d} ({agree / n:5.1%})   Cohen's kappa = {kappa:.3f}")


def print_cm(title: str, y_row: list[str], y_col: list[str]) -> None:
    cm = confusion_matrix(y_row, y_col, labels=LABELS)
    df_cm = pd.DataFrame(cm, index=[f"row:{l[:1].upper()}" for l in LABELS], columns=[f"col:{l[:1].upper()}" for l in LABELS])
    print(f"\n  {title}:")
    for line in df_cm.to_string().splitlines():
        print("   ", line)


def main() -> None:
    config = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    gold_df = pd.read_csv(CSV_50, encoding="utf-8-sig")

    merged = gold_df[["stt", "nguon", "premise", "hypothesis", "nhan_goc", "the_hien_tuong", "ghi_chu"]].copy()
    merged["nhan_goc"] = merged["nhan_goc"].str.strip().str.lower()

    for key in ("quan", "quang"):
        meta = config["annotators"][key]
        ann_df = fetch_sheet_annotations(meta["spreadsheet_id"], meta["code_to_stt"])
        valid = ann_df["label"].isin(LABELS)
        invalid = ann_df[~ann_df["label"].isin(LABELS + [""])]
        print(f"[{meta['name']}] Đã điền hợp lệ: {valid.sum()}/50")
        if len(invalid):
            print("  Cảnh báo nhãn không hợp lệ:", invalid[["code", "label"]].to_dict("records"))
        merged = merged.merge(
            ann_df.rename(columns={"code": f"ma_{key}", "label": f"nhan_{key}", "note": f"ghi_chu_{key}"}),
            on="stt",
            how="left",
        )

    both_valid = merged["nhan_quan"].isin(LABELS) & merged["nhan_quang"].isin(LABELS)
    print(f"\nSố mẫu cả hai đã điền hợp lệ: {both_valid.sum()}/50")
    if both_valid.sum() == 0:
        print("Chưa có mẫu nào được cả hai điền xong. Hãy hoàn tất trên Google Sheets rồi chạy lại.")
        return

    sub = merged[both_valid].copy()

    print("\n=== 1. ĐỘ ĐỒNG THUẬN GIỮA 2 NGƯỜI GÁN ĐỘC LẬP (IAA: Quân vs Quang) ===")
    report_pair("Tổng thể (cả 2 bộ)", sub["nhan_quan"].tolist(), sub["nhan_quang"].tolist())
    for ds in ("xnli", "vianli"):
        d = sub[sub["nguon"] == ds]
        report_pair(f"Riêng {ds.upper()}", d["nhan_quan"].tolist(), d["nhan_quang"].tolist())

    print("\n=== 2. ĐỘ ĐỒNG THUẬN VỚI NHÃN GỐC (GOLD) ===")
    for key, label_name in [("quan", "Quân"), ("quang", "Quang")]:
        print(f"\n- {label_name} vs Nhãn gốc:")
        d_all = merged[merged[f"nhan_{key}"].isin(LABELS)]
        report_pair("Tổng thể", d_all["nhan_goc"].tolist(), d_all[f"nhan_{key}"].tolist())
        for ds in ("xnli", "vianli"):
            d = d_all[d_all["nguon"] == ds]
            report_pair(f"Riêng {ds.upper()}", d["nhan_goc"].tolist(), d[f"nhan_{key}"].tolist())
            print_cm(f"Ma trận nhầm lẫn {label_name} trên {ds.upper()} (dòng=gốc, cột={label_name})",
                     d["nhan_goc"].tolist(), d[f"nhan_{key}"].tolist())

    print("\n=== 3. TẬP CÁC MẪU 2 NGƯỜI ĐỒNG THUẬN (QUÂN == QUANG) VS NHÃN GỐC ===")
    agreed = sub[sub["nhan_quan"] == sub["nhan_quang"]]
    report_pair("Đồng thuận (tổng thể)", agreed["nhan_goc"].tolist(), agreed["nhan_quan"].tolist())
    for ds in ("xnli", "vianli"):
        d = agreed[agreed["nguon"] == ds]
        report_pair(f"Đồng thuận trên {ds.upper()}", d["nhan_goc"].tolist(), d["nhan_quan"].tolist())

    disagreed = sub[sub["nhan_quan"] != sub["nhan_quang"]]
    print(f"\n=== 4. CÁC MẪU 2 NGƯỜI BẤT ĐỒNG ({len(disagreed)} mẫu) ===")
    for _, r in disagreed.iterrows():
        print(f"  stt={r['stt']:2d} [{r['nguon']:6s}]  Quân={r['nhan_quan']:13s} | Quang={r['nhan_quang']:13s} | Gốc={r['nhan_goc']:13s} | Thẻ={r['the_hien_tuong']}")

    merged.to_csv(OUT_CSV, index=False, encoding="utf-8-sig")
    print(f"\nĐã lưu bảng tổng hợp vào: {OUT_CSV}")


if __name__ == "__main__":
    main()

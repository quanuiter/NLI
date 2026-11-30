# Kiểm định chênh lệch giữa các mô hình (W7-05)

Lệnh: `python scripts/significance.py` (CPU, khoảng 10 giây). Kết quả đầy đủ: `results/analysis/kiem_dinh.csv`.

**Vì sao cần.** Mục 4 dùng kiểm định t trên 3 seed: mỗi bên chỉ 3 con số nên rất khó thấy chênh lệch, và không tính đến việc
tập test chỉ có 1.000 (ViANLI) hoặc 2.264 (ViNLI) câu. Hai mô hình được chấm trên **cùng** các câu, nên so từng câu mạnh hơn nhiều.

**Cách làm.**
- **Bootstrap ghép cặp** (10.000 lần): mỗi lần lấy lại ngẫu nhiên n câu test (có hoàn lại), tính độ đo của cả hai mô hình trên đúng
  các câu đó (trung bình các seed), ghi chênh lệch. Khoảng tin cậy 95% là phân vị 2,5 và 97,5 của 10.000 chênh lệch; khoảng không chứa 0
  nghĩa là chênh lệch không phải do may rủi chọn câu test.
- **McNemar** (lần chạy seed 42 của mỗi bên): đếm câu A đúng B sai và câu A sai B đúng; nếu hai mô hình ngang nhau thì hai số này xấp xỉ bằng nhau.
- Danh sách so sánh là các so sánh mà báo cáo dùng để kết luận, cố định trong script, không chọn theo kết quả.

## Kết quả (chênh lệch A − B, điểm %)

| So sánh | Tập test | Accuracy A / B | Chênh accuracy [KTC 95%] | Chênh macro-F1 [KTC 95%] | p bootstrap (F1) | McNemar (A đúng B sai / ngược lại, p) |
|---|---|---|---|---|---|---|
| M6 S2 – PhoBERT S2 | ViANLI | 47,7 / 44,4 | +3,3 [0,1; 6,6] | +3,6 [0,5; 6,8] | 0,026 | 205 / 178, p = 0,18 |
| M6 S2 – PhoBERT S2 | ViNLI | 70,9 / 54,4 | +16,5 [14,4; 18,6] | +16,4 [14,4; 18,6] | < 0,001 | 632 / 215, p < 0,001 |
| M7 FS – PhoBERT S2 | ViANLI | 45,9 / 44,4 | +1,5 [−2,3; 5,2] | −0,1 [−3,9; 3,6] | 0,93 | 217 / 217, p = 1,0 |
| M7 FS – M6 S2 | ViANLI | 45,9 / 47,7 | −1,8 [−5,5; 1,8] | −3,8 [−7,4; 0,0] | 0,048 | 189 / 216, p = 0,20 |
| M7 FS – M6 S2 | ViNLI | 72,7 / 70,9 | +1,8 [−0,3; 3,9] | +1,9 [−0,2; 4,0] | 0,070 | 368 / 327, p = 0,13 |
| PhoBERT S2 – XLM-R S2 | ViANLI | 44,4 / 43,1 | +1,3 [−1,9; 4,4] | **+7,1 [4,3; 9,8]** | < 0,001 | 182 / 158, p = 0,21 |
| PhoBERT S3 – XLM-R S3 | ViANLI | 44,6 / 43,3 | +1,3 [−1,5; 4,1] | +1,5 [−1,3; 4,3] | 0,31 | 141 / 132, p = 0,63 |
| PhoBERT S1 – XLM-R S1 | XNLI | 76,6 / 75,6 | +1,0 [0,2; 1,9] | +1,0 [0,2; 1,9] | 0,017 | 429 / 334, p < 0,001 |
| PhoBERT S3 – PhoBERT S2 | ViANLI | 44,6 / 44,4 | +0,2 [−2,4; 3,0] | +0,2 [−2,4; 2,9] | 0,87 | 138 / 154, p = 0,38 |
| PhoBERT S3 – PhoBERT S2 | ViNLI | 69,9 / 54,4 | +15,5 [13,8; 17,2] | +15,2 [13,5; 17,0] | < 0,001 | 549 / 126, p < 0,001 |
| M1 S2 – PhoBERT S2 | ViANLI | 45,1 / 44,4 | +0,7 [−2,7; 4,3] | −3,0 [−6,3; 0,5] | 0,095 | 175 / 184, p = 0,67 |
| M3 S1 – M2 S1 | XNLI | 63,5 / 53,3 | +10,2 [9,0; 11,4] | +10,1 [8,9; 11,3] | < 0,001 | 1.040 / 507, p < 0,001 |
| PhoBERT S1 – M3 S1 | XNLI | 76,6 / 63,5 | +13,2 [11,9; 14,4] | +13,2 [12,0; 14,5] | < 0,001 | 1.050 / 374, p < 0,001 |
| M4P S1 – PhoBERT S1 | ViANLI | 32,8 / 28,0 | **+4,8 [3,3; 6,3]** | **+4,5 [3,1; 6,0]** | < 0,001 | 70 / 28, p < 0,001 |
| M4P S1 – PhoBERT S1 | XNLI | 76,0 / 76,6 | −0,7 [−1,3; −0,0] | −0,7 [−1,3; −0,1] | 0,031 | 206 / 242, p = 0,10 |
| M4P S1 – PhoBERT S1 | ViNLI | 71,0 / 71,2 | −0,2 [−1,0; 0,7] | −0,2 [−1,1; 0,7] | 0,70 | 85 / 91, p = 0,71 |
| M4D S3 – PhoBERT S3 | ViANLI | 44,8 / 44,6 | +0,3 [−1,3; 1,9] | +0,4 [−1,2; 2,0] | 0,63 | 55 / 49, p = 0,62 |
| M4D S3 – PhoBERT S3 | ViNLI | 71,3 / 69,9 | +1,4 [0,5; 2,3] | +1,4 [0,6; 2,3] | 0,001 | 76 / 80, p = 0,81 |
| M4P S3 – PhoBERT S3 | ViANLI | 43,1 / 44,6 | −1,4 [−3,3; 0,4] | −1,3 [−3,2; 0,5] | 0,15 | 60 / 74, p = 0,26 |
| M4P S3 – PhoBERT S3 | ViNLI | 72,3 / 69,9 | **+2,5 [1,5; 3,5]** | **+2,6 [1,6; 3,6]** | < 0,001 | 109 / 84, p = 0,084 |
| E3 – M6 S2 | ViANLI | 48,5 / 47,7 | +0,8 [−1,6; 3,3] | +0,2 [−2,2; 2,6] | 0,87 | 97 / 99, p = 0,94 |
| E4 – M6 S2 | ViNLI | 72,3 / 70,9 | +1,5 [−0,1; 2,9] | +1,4 [−0,2; 2,9] | 0,084 | 194 / 166, p = 0,15 |

M4D S3, M4P S3: W7-04 (`docs/ket_qua_khu_meo.md` mục 3).

## Đọc kết quả

- **Chắc chắn (khoảng tin cậy xa 0, cả hai kiểm định đồng ý):** M3 > M2 và PhoBERT > M3 trên XNLI; PhoBERT > XLM-R ở S1 (XNLI);
  S3 > S2 và M6 > PhoBERT trên ViNLI; khử mẹo tăng ViANLI (+4,8 accuracy, +4,5 macro-F1) và giảm nhẹ XNLI (−0,7); khử mẹo cả hai giai đoạn ở S3 tăng ViNLI (+2,6).
- **M6 hơn PhoBERT trên ViANLI: có, nhưng sát ngưỡng.** Bootstrap cho khoảng [0,1; 6,6] (p = 0,04 accuracy, 0,026 macro-F1), McNemar trên một lần chạy
  không đủ (p = 0,18). Nên viết "M6 hơn PhoBERT khoảng 3 điểm, chênh lệch có ý nghĩa nhưng ở sát ngưỡng", không viết "hơn rõ".
- **Không phân biệt được (khoảng tin cậy chứa 0):** M7 few-shot với PhoBERT S2; PhoBERT S3 với S2 trên ViANLI; PhoBERT với XLM-R ở S3;
  M1 với PhoBERT S2 trên ViANLI (accuracy); E3, E4 với M6. Với 1.000 câu test, chênh lệch dưới khoảng 3 điểm trên ViANLI không kết luận được.
- **PhoBERT với XLM-R ở S2:** accuracy ngang nhau, nhưng macro-F1 PhoBERT hơn 7,1 điểm, có ý nghĩa: XLM-R S2 bỏ gần hết nhãn contradiction
  (xem `docs/ket_qua_m5.md`). Đây là ví dụ cụ thể vì sao dùng macro-F1 làm độ đo chính.
- **M1 "ngang PhoBERT" trên ViANLI** được xác nhận về accuracy; macro-F1 M1 thấp hơn 3,0 điểm nhưng chưa đủ ý nghĩa (p = 0,095).
- Các kết luận của mục 4, 5 giữ nguyên; chỉ cần đổi cách diễn đạt ở M6 so với PhoBERT (sát ngưỡng) và ghi rõ chênh lệch nào không phân biệt được.

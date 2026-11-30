# Khử mẹo trùng từ (W7-01) – kết quả

## 1. Mô hình mẹo một mình (M1s, đã có, chạy trên CPU)

Logistic Regression chỉ dùng 5 đặc trưng bề mặt của M1 (tỉ lệ từ của hypothesis có trong premise, số từ phủ định ở P và ở H,
chênh lệch độ dài / 50, H có số mới), không có TF-IDF. Đây cũng là "mô hình mẹo" dùng trong PoE. Lệnh: `run_bias_only()` trong `src/debias.py`.

| Học trên | XNLI test | ViANLI test | ViNLI test |
|---|---|---|---|
| S1 (XNLI 100k) | 53,5 / 53,2 | **21,4** / 21,7 | 48,0 / 46,8 |
| S2 (ViANLI) | – | **46,4** / 44,5 | 27,7 / 27,5 |

(accuracy / macro-F1, %; mức ngẫu nhiên 33,3%)

- Chỉ 5 con số bề mặt đã đạt 53,5% trên XNLI, ngang M2 (53,0%) và hơn mức ngẫu nhiên 20 điểm: một phần lớn tín hiệu của XNLI nằm ở mẹo bề mặt.
- Học trên XNLI thì mẹo **dưới mức ngẫu nhiên trên ViANLI (21,4%)**, đúng bằng M1 S1 (21,4%) và thấp hơn PhoBERT S1 (27,8%).
- Học trên ViANLI thì mẹo đạt **46,4%, cao hơn PhoBERT S2 (44,4%)**, nhưng sang ViNLI chỉ 27,7%: quy luật trùng từ của hai bộ dữ liệu ngược nhau.
- Hệ số học được trên XNLI (`config.coef` trong `results/M1s_S1_*.json`): trùng từ +2,77 cho entailment, −2,08 cho neutral;
  phủ định trong H +0,73 cho contradiction. Đúng mẹo "trùng nhiều từ → suy ra được, có phủ định → mâu thuẫn".

## 2. PhoBERT khử mẹo (M4P) – Quang chạy `notebooks/09_khu_meo.ipynb` (29/11)

Cùng cấu hình với PhoBERT S1 (cấu hình A: lr 2·10⁻⁵, batch 32, 3 epoch, 100.000 cặp XNLI), chỉ khác hàm loss:
`CE(log_softmax(logits PhoBERT) + log p_mẹo, nhãn)`, với mô hình mẹo là M1s S1 ở trên (accuracy trên train 53,6%). Khi dự đoán chỉ dùng PhoBERT.
Dev XNLI dùng để chọn epoch như mọi lần chạy khác.

**Bảng – PhoBERT thường (M4) và PhoBERT khử mẹo (M4P), học trên XNLI (S1).** Accuracy / macro-F1 (%), trung bình ± độ lệch chuẩn qua seed.

| | XNLI test | ViANLI test | ViNLI test |
|---|---|---|---|
| M4 PhoBERT (3 seed) | 76,6 ± 0,6 / 76,7 ± 0,7 | 28,0 ± 0,6 / 27,6 ± 0,5 | 71,2 ± 0,5 / 70,8 ± 0,5 |
| M4P PhoBERT khử mẹo (3 seed) | 76,0 ± 0,4 / 76,0 ± 0,4 | **32,8 ± 0,9 / 32,1 ± 0,9** | 71,0 ± 0,9 / 70,6 ± 0,9 |
| Chênh lệch macro-F1 (kiểm định t Welch) | −0,7 (p = 0,24) | **+4,5 (p = 0,004)** | −0,2 (p = 0,80) |
| Chênh lệch macro-F1, bootstrap trên câu test [KTC 95%] | −0,7 [−1,3; −0,1] | **+4,5 [3,1; 6,0]** | −0,2 [−1,1; 0,7] |

Kiểm định bootstrap: `docs/kiem_dinh.md`.

**Theo nhóm câu trên ViANLI test** (`results/analysis/loi_nhom_cau.csv`, accuracy %):

| Nhóm câu | Số mẫu | M4 S1 | M4P S1 |
|---|---|---|---|
| Tất cả | 1.000 | 28,0 | 32,8 |
| Trùng từ cao (J ≥ 0,4) | 219 | 21,3 | **27,2** |
| Trùng từ thấp (J < 0,15) | 222 | 22,8 | 26,7 |
| Phủ định trong H | 161 | 32,3 | 34,6 |
| Phủ định chỉ ở P | 91 | 31,5 | 35,2 |
| Có số trong H | 377 | 26,4 | 30,8 |

Ở nhóm trùng từ cao, tỉ lệ câu **không** phải entailment bị đoán là entailment giảm từ 64,0–69,4% (M4, 3 seed) xuống 51,6–58,1% (M4P).
F1 theo nhãn trên ViANLI tăng ở cả ba nhãn (entailment 23,5 → 28,9; neutral 34,2 → 39,2; contradiction 25,0 → 28,2).

**Nhận xét**
- Kết quả đúng hướng kỳ vọng: khử mẹo làm ViANLI tăng rõ (4,5 điểm macro-F1, lớn hơn nhiều so với độ lệch chuẩn giữa các seed) và XNLI chỉ giảm 0,7 điểm
  (t-test 3 seed không thấy, bootstrap trên câu test thấy chênh nhỏ nhưng có thật).
  Mức tăng lớn nhất ở nhóm trùng nhiều từ, đúng nhóm mà mẹo "trùng nhiều từ → entailment" gây sai. Đây là bằng chứng thực nghiệm (không chỉ tương quan)
  cho nhận định ở mục 5: PhoBERT S1 kém trên ViANLI một phần vì học mẹo trùng từ của XNLI.
- ViNLI không đổi: mẹo trùng từ trên ViNLI cùng chiều với XNLI (trùng nhiều từ chủ yếu là entailment) nên bỏ mẹo không làm mất điểm ở đây, nghĩa là
  PhoBERT vẫn học được phần suy luận thật sự từ XNLI.
- Nhưng M4P vẫn **dưới mức ngẫu nhiên** trên ViANLI (32,8%), thấp xa PhoBERT học ViANLI (S2 44,4%). Mô hình mẹo chỉ có 5 đặc trưng nên chỉ khử được
  phần mẹo nó nhìn thấy; ViANLI còn đánh vào các điểm yếu khác (số, kiến thức nền, vai trò). Khử mẹo không thay được dữ liệu đối kháng.
- Chi phí: gần như bằng PhoBERT thường (thêm một Logistic Regression trên CPU vài giây; 25 phút huấn luyện trên T4).

Lệnh chạy lại: `python scripts/run_transformer.py --model M4P --scenario S1 --seed 42` (xem `notebooks/09_khu_meo.ipynb`).

## 3. Khử mẹo kết hợp học chuyển tiếp (W7-04, Quân chạy `notebooks/11_khu_meo_s3.ipynb`, 30/11)

Cả hai biến thể bắt đầu từ checkpoint M4P S1 seed 42, học ViANLI với cấu hình B như PhoBERT S3, 3 seed.
- **M4D S3:** học ViANLI bằng loss thường (chỉ khử mẹo của XNLI).
- **M4P S3:** học ViANLI vẫn dùng PoE, mô hình mẹo học lại trên ViANLI train (accuracy mẹo trên train 44,2%): khử cả mẹo ngược của ViANLI.

Dự đoán ghi trước khi chạy (`docs/huong_dan/W7-04.md`): M4D ≥ M4 trên ViANLI nếu mẹo XNLI còn sót lại sau S3; M4P S3 có thể giảm ViANLI nhưng tăng ViNLI.

**Bảng – Accuracy / macro-F1 (%), trung bình ± độ lệch chuẩn 3 seed.** Chênh lệch so với PhoBERT S3: bootstrap trên câu test, khoảng tin cậy 95% (`docs/kiem_dinh.md`).

| | ViANLI test | ViNLI test | Chênh macro-F1 ViANLI | Chênh macro-F1 ViNLI |
|---|---|---|---|---|
| PhoBERT S3 (M4, mốc) | 44,6 ± 0,5 / 44,3 ± 0,5 | 69,9 ± 1,4 / 69,6 ± 1,5 | – | – |
| M4D S3 (khử mẹo XNLI → học ViANLI) | 44,8 ± 0,2 / 44,7 ± 0,4 | 71,3 ± 0,8 / 71,1 ± 0,8 | +0,4 [−1,2; 2,0] | **+1,4 [0,6; 2,3]** |
| M4P S3 (khử mẹo cả hai giai đoạn) | 43,1 ± 0,1 / 43,0 ± 0,1 | **72,3 ± 0,5 / 72,2 ± 0,5** | −1,3 [−3,2; 0,5] | **+2,6 [1,6; 3,6]** |

**Theo nhóm câu (accuracy %):**

| Nhóm câu | PhoBERT S3 | M4D S3 | M4P S3 |
|---|---|---|---|
| ViANLI – trùng từ cao (219 câu) | 49,9 | 48,4 | 44,3 |
| ViANLI – trùng từ thấp (222 câu) | 47,1 | 48,8 | 43,5 |
| ViNLI – trùng từ cao (325 câu) | 54,7 | 60,0 | **64,0** |
| ViNLI – trùng từ thấp (546 câu) | 74,8 | 74,1 | 74,6 |

**Nhận xét**
- **Trên ViANLI, khử mẹo không giúp khi đã học ViANLI:** M4D ngang PhoBERT S3 (44,8 so với 44,6), M4P S3 thấp hơn 1,5 điểm (chưa đủ ý nghĩa theo bootstrap).
  Sau khi học ViANLI, mẹo trùng từ của XNLI gần như đã bị "ghi đè", nên khử nó trước không còn tác dụng trên ViANLI.
  Dự đoán thứ nhất không đúng; nhóm báo cáo kết quả âm tính này.
- **Trên ViNLI, khử mẹo giúp rõ:** M4P S3 đạt 72,3%, hơn PhoBERT S3 2,5 điểm (có ý nghĩa), ngang M7 few-shot (72,7%) và E4 (72,3%), hơn M6 S2 (70,9%).
  Mức tăng nằm gần hết ở nhóm câu trùng nhiều từ của ViNLI (54,7 → 64,0%): đây đúng là nhóm bị "mẹo ngược" của ViANLI (trùng nhiều từ → không phải entailment)
  làm sai (PhoBERT S2 chỉ 40,1%). Dự đoán thứ hai đúng.
- **Đánh đổi:** khử mẹo của ViANLI làm giảm nhẹ ViANLI (vì test ViANLI cũng mang mẹo đó) nhưng tăng khả năng tổng quát sang văn bản tiếng Việt gốc.
  Đây là bằng chứng rằng một phần điểm ViANLI của các mô hình học ViANLI đến từ mẹo của chính bộ dữ liệu.
- **Lưu ý:** M4P S3 chọn epoch cuối (7/7) ở cả 3 seed, tức dev vẫn đang tăng (PoE làm mô hình học chậm hơn); huấn luyện lâu hơn có thể thay đổi kết quả ViANLI.
  Nhóm giữ cấu hình B để so công bằng với PhoBERT S3 và không chỉnh thêm theo kết quả test.

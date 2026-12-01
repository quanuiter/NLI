# Bản nháp báo cáo mục 4 – Cài đặt và đánh giá (W5-01)

Bản đã điền đủ số liệu M0–M7, ensemble và phiên bản thư viện (22/11). Sau ngày chốt số liệu (W4-09)
chép vào mục 4 của BaoCao_NLI theo [quy ước báo cáo](huong_dan/quy_uoc_bao_cao.md).
Cột "Nguồn" chỉ để đối chiếu, khi chép vào báo cáo thì chuyển thành nhận xét Google Tài liệu.

---

## 4. Cài đặt và đánh giá

### 4.1. Môi trường thực nghiệm

Toàn bộ code viết bằng Python, dùng chung một khung cho mọi mô hình: đọc dữ liệu và tiền xử lý (`src/data.py`),
tính độ đo và lưu kết quả (`src/evaluate.py`). Mỗi lần chạy lưu một file kết quả JSON gồm độ đo, cấu hình, thời gian chạy
và một file dự đoán cho từng mẫu, nên mọi con số trong báo cáo đều truy lại được.

| Thành phần | Dùng cho | Chi tiết |
|---|---|---|
| Google Colab, GPU NVIDIA T4 (16 GB) | M3–M7 | Huấn luyện fp16 cho M4, M5, M6; M7 nạp 4-bit (NF4) |
| CPU 4 nhân | M0, M1, M2 | Mô hình nhỏ, không cần GPU (M1 dùng scikit-learn 1.9) |
| Thư viện | | PyTorch 2.14, Hugging Face Transformers 5.22, scikit-learn 1.6, Gensim 4.4 (fastText), bitsandbytes 0.50 (nạp LLM 4-bit), py_vncorenlp (tách từ). Phiên bản ghi trên Colab ngày 18/11; Colab tự cập nhật thư viện nên các lần chạy trước có thể khác bản phụ |
| Mã nguồn | | github.com/quanuiter/NLI; dữ liệu đã xử lý, kết quả và checkpoint trên Google Drive của nhóm |

Để lấy phiên bản thư viện, chạy một ô trên Colab:
`import torch, transformers, sklearn, gensim; print(torch.__version__, transformers.__version__, sklearn.__version__, gensim.__version__)`.

**Tái lập:** mọi lần chạy cố định seed (`set_seed` cho random, NumPy, PyTorch). Tập con 100.000 cặp XNLI được chọn
một lần (phân tầng theo nhãn, seed 42) và lưu lại để mọi mô hình dùng chung.

### 4.2. Dữ liệu và kịch bản

Ba kịch bản (chi tiết ở mục 2 và 3.3):

| Kịch bản | Huấn luyện | Chọn mô hình (dev) | Kiểm tra |
|---|---|---|---|
| S1 | XNLI tiếng Việt, 100.000 cặp | XNLI dev (2.490) | XNLI test (5.010), ViANLI test (1.000), ViNLI test (2.264) |
| S2 | ViANLI train (8.012) | ViANLI dev (1.000) | ViANLI test, ViNLI test |
| S3 | XNLI 100.000 cặp, rồi học tiếp ViANLI train | ViANLI dev | ViANLI test, ViNLI test |

Tập test không được dùng ở bất kỳ bước chọn siêu tham số hay chọn checkpoint nào.

**Lưu ý về cách chia của ViANLI:** 956/1.000 cặp test (963/1.000 cặp dev) có premise đã xuất hiện trong tập train,
nhưng chỉ 4,5% cặp test có nhãn trùng với một nhãn đã gặp của cùng premise đó trong train. Nói cách khác, cùng một premise
được người viết đối kháng dùng để tạo các hypothesis khác nhau, và các hypothesis đó được chia vào train, dev, test với nhãn khác nhau.
Một luật "đoán nhãn chưa từng gặp với premise này" đúng 96,3% trên 564 cặp test mà premise chỉ còn đúng 1 nhãn chưa gặp trong train. Nhóm **không** dùng
thông tin này ở bất kỳ mô hình nào, nhưng nó ảnh hưởng đến cách đọc kết quả (mục 5): mô hình học thuộc premise sẽ bị phạt
trên dev/test, điển hình là Naive Bayes ở S2 chỉ đạt macro-F1 0,08–0,13 trên dev. Chi tiết: `docs/phan_tich_loi_transformer.md`, mục (f).

### 4.3. Độ đo đánh giá

Với mỗi nhãn c, gọi TP_c là số mẫu nhãn c được đoán đúng, FP_c là số mẫu nhãn khác bị đoán thành c, FN_c là số mẫu nhãn c bị đoán thành nhãn khác:

    Precision_c = TP_c / (TP_c + FP_c)      Recall_c = TP_c / (TP_c + FN_c)
    F1_c = 2 · Precision_c · Recall_c / (Precision_c + Recall_c)
    Macro-F1 = (F1_entailment + F1_neutral + F1_contradiction) / 3
    Accuracy = số mẫu đoán đúng / tổng số mẫu

- **Độ đo chính là macro-F1**, vì nó coi 3 nhãn quan trọng như nhau. Một mô hình chỉ đoán một nhãn vẫn có accuracy 33%
  nhưng macro-F1 chỉ khoảng 17%. Báo cáo cả accuracy để so với số liệu công bố (các bài báo thường chỉ báo accuracy).
- **Confusion matrix** (hàng là nhãn thật, cột là nhãn dự đoán) dùng để phân tích lỗi ở mục 5.
- **Nhiều seed:** mọi mô hình nơron (M2–M6) ở mọi kịch bản chạy 3 seed (42, 123, 2024), báo cáo trung bình ± độ lệch chuẩn.
  M0, M1, M1-h không phụ thuộc seed; M7 dùng 3 bộ ví dụ few-shot.

### 4.4. Siêu tham số và cách chọn

Mọi siêu tham số được chọn theo macro-F1 trên tập dev. Kết quả thử từng cấu hình lưu trong `results/analysis/`.

| Mô hình | Siêu tham số chọn | Cách chọn | Nguồn |
|---|---|---|---|
| M0 | Nhãn đa số của tập train: S1 contradiction, S2 neutral (các nhãn gần như cân bằng nên chọn nhãn nào cũng cho accuracy ≈ 33%) | – | `M0_*.json` (trường `config`) |
| M1 | Logistic Regression; S1: C = 0,1, S2: C = 0,01. Đặc trưng: TF-IDF 1–2-gram riêng cho premise và hypothesis (min_df 2, sublinear tf) + 5 đặc trưng so sánh (tỉ lệ từ trùng, số từ phủ định ở P và ở H, chênh lệch độ dài / 50, H có số mới) | Lưới 7 cấu hình trên dev (LR: C ∈ {0,01; 0,1; 1; 10}, Naive Bayes: alpha ∈ {0,1; 0,5; 1}); LR thắng ở cả hai kịch bản (dev 0,593 ở S1, 0,387 ở S2). Bỏ từng nhóm đặc trưng: bỏ tỉ lệ từ trùng làm dev giảm 5,4 điểm (S1) và 7,9 điểm (S2) | `m1_chon_sieu_tham_so.csv`, `m1_ablation.csv` |
| M1-h | Logistic Regression chỉ trên TF-IDF của hypothesis, C = 1 | Lưới C ∈ {0,1; 1; 10} trên dev | `M1h_*.json` |
| M2 | 2 lớp ẩn × 512, dropout 0,5, Adam lr 3·10⁻⁴, batch 128, dừng sớm (patience 3) | Lưới 16 cấu hình trên dev S2, kiểm tra lại 3 seed | `m2_tuning_S2.json` |
| M3 | BiLSTM 128 mỗi chiều, FFNN 512, dropout 0,3, embedding đóng băng, Adam lr 10⁻³, batch 64 | Lưới 8 cấu hình trên dev S2 (kiểm tra lại 3 seed), thử đóng băng embedding trên dev S1 | `m3_tuning_S2.json`, `m3_seedcheck_S2.json`, `m3_tuning_S1.json` |
| M6 | Bắt đầu từ `MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7` (đã học NLI), giữ lớp phân loại có sẵn. S2: cấu hình B như M4 (lr 10⁻⁵, batch 16, 7 epoch, dropout lớp phân loại 0,4) | So A và B trên dev S2: 0,507 và 0,511 | `M6_tuning_S2_seed42.json` |
| M7 | `Qwen/Qwen2.5-7B-Instruct` 4-bit, không huấn luyện. Prompt trắc nghiệm A/B/C cố định (`src/llm.py`, phiên bản v1); zero-shot và few-shot 6 ví dụ (2 mỗi nhãn) từ ViANLI train | Prompt và k cố định trước, không thử trên test; 3 bộ ví dụ (seed 42, 123, 2024) | `M7_*.json` (trường `demo_ids`) |
| M4, M5 | S1: lr 2·10⁻⁵, batch 32, 3 epoch. S2, S3: lr 10⁻⁵, batch 16, 7 epoch, dropout lớp phân loại 0,4. AdamW, weight decay 0,01, warmup 10%, tối đa 256 token | So 2 cấu hình trên dev S2 (0,444 và 0,448); S1 dùng cấu hình ngắn vì 100.000 cặp | `M4_tuning_S2_seed42.json`, `token_lengths.json` |

### 4.5. Kết quả chính

**Bảng 4.x – Accuracy / macro-F1 (%) trên các tập test.** M2–M6: trung bình ± độ lệch chuẩn 3 seed.
M6, M7 không có S1, S3; thay vào đó là S0 (không huấn luyện trên dữ liệu của nhóm), ghi ở cột S1 kèm dấu *. M7 few-shot (6 ví dụ ViANLI train, 3 bộ ví dụ) ghi ở cột S2 kèm dấu †.

| Mô hình | S1 → XNLI | S1 → ViANLI | S1 → ViNLI | S2 → ViANLI | S2 → ViNLI | S3 → ViANLI | S3 → ViNLI |
|---|---|---|---|---|---|---|---|
| M0 nhãn đa số | 33,3 / 16,7 | 33,3 / 16,7 | 32,6 / 16,4 | 33,3 / 16,7 | 34,3 / 17,0 | – | – |
| M1 TF-IDF + LR | 59,1 / 59,1 | 21,4 / 21,6 | 51,7 / 50,5 | 45,1 / 41,1 | 27,9 / 27,2 | – | – |
| M1-h (chỉ hypothesis) | 53,8 / 53,7 | 33,2 / 31,6 | 44,4 / 43,5 | 31,7 / 30,9 | 42,9 / 42,2 | – | – |
| M2 embedding + FFNN | 53,3 ± 0,4 / 53,3 ± 0,4 | 27,2 ± 0,8 / 26,4 ± 1,3 | 47,7 ± 0,8 / 46,1 ± 0,8 | 37,0 ± 2,5 / 35,8 ± 1,7 | 33,7 ± 1,3 / 32,0 ± 2,0 | – | – |
| M3 BiLSTM | 63,5 ± 0,3 / 63,4 ± 0,3 | 25,9 ± 0,3 / 24,6 ± 0,3 | 53,4 ± 0,8 / 52,2 ± 0,4 | 36,8 ± 2,8 / 36,1 ± 2,1 | 38,5 ± 1,3 / 37,4 ± 1,9 | – | – |
| M4 PhoBERT-base | **76,6 ± 0,6 / 76,7 ± 0,7** | 28,0 ± 0,6 / 27,6 ± 0,5 | **71,2 ± 0,5 / 70,8 ± 0,5** | **44,4 ± 1,6 / 44,1 ± 1,7** | **54,4 ± 1,6 / 54,4 ± 1,5** | **44,6 ± 0,5 / 44,3 ± 0,5** | **69,9 ± 1,4 / 69,6 ± 1,5** |
| M5 XLM-R-base | 75,6 ± 0,6 / 75,6 ± 0,6 | 26,2 ± 0,7 / 25,8 ± 0,8 | 68,2 ± 0,3 / 67,7 ± 0,3 | 43,1 ± 0,4 / 37,1 ± 3,5 | 30,4 ± 2,1 / 24,6 ± 3,6 | 43,3 ± 1,4 / 42,8 ± 1,4 | 63,4 ± 1,2 / 63,2 ± 1,3 |
| M6 mDeBERTa đã học NLI | 79,3 / 79,4* | 38,7 / 38,0* | 74,1 / 74,1* | **47,7 ± 0,9 / 47,7 ± 0,9** | **70,9 ± 0,5 / 70,8 ± 0,5** | – | – |
| M7 Qwen2.5-7B (prompt) | 63,0 / 61,4* | 42,7 / 39,8* | 67,4 / 67,3* | 45,9 ± 0,2 / 44,0 ± 0,5† | **72,7 ± 1,0 / 72,7 ± 1,1**† | – | – |
| E3 ensemble (M4 + M5 + M6, S2) | – | – | – | 48,5 / 47,9 | 60,0 / 60,1 | – | – |
| E4 ensemble (M4 S3 + M5 S3 + M6 S2) | – | – | – | – | – | 46,3 / 46,2 | 72,3 / 72,2 |

Nguồn: `results/<mô hình>_<kịch bản>_<tập test>_seed<seed>.json`; bảng tổng hợp `results/summary_bang_acc.csv` (accuracy)
và `results/summary_bang.csv` (macro-F1), tạo bằng `scripts/make_table.py`. Mức ngẫu nhiên: 33,3%.
\* M6 S0: chưa fine-tune trên dữ liệu của nhóm. Ensemble: bỏ phiếu đa số, thành viên cố định trước khi xem test (`scripts/ensemble.py`);
E1, E2 (bỏ phiếu 3 seed PhoBERT) gần như bằng trung bình từng seed nên không đưa vào bảng (xem `docs/ket_qua_m6.md`).

**Hình 4.x – So sánh accuracy các mô hình trên ViANLI test và ViNLI test** (`results/figures/so_sanh_mo_hinh.png`,
vẽ bằng `scripts/plot_results.py`).

Nhận xét ngắn cho mục 4 (phân tích chi tiết ở mục 5):
- Trên XNLI, các mô hình có học đều vượt xa M0 (33,3%), và PhoBERT tốt nhất (76,6%). M1 (59,1%) hơn M2 (53,3%):
  lấy trung bình vector từ làm mất thông tin từ nào trùng giữa hai câu, còn M1 có sẵn đặc trưng này.
- **M1-h chỉ nhìn hypothesis mà đạt 53,8% trên XNLI**, hơn M0 20 điểm: XNLI có lộ nhãn qua hypothesis.
  Trên ViANLI, M1-h chỉ đạt 31,7% (≈ mức ngẫu nhiên), tức cách xây dựng đối kháng đã loại được kiểu lộ nhãn này.
- Học trên XNLI thì **mọi mô hình đều thấp hơn mức ngẫu nhiên trên ViANLI** (M1 21,4%, các mô hình nơron 25,9–28,0%),
  nhưng vẫn đạt 48–71% trên ViNLI.
- Học trên ViANLI (S2), M1 đạt 45,1%, ngang PhoBERT (44,4%), nhưng chỉ đạt 27,9% trên ViNLI, thấp hơn M0.
  PhoBERT S2 vẫn đạt 54,4% trên ViNLI. M1 học được mẹo riêng của ViANLI chứ không học được suy luận (phân tích ở mục 5).
- Trên ViANLI, khoảng cách giữa các mô hình nhỏ: mô hình tốt nhất chỉ đạt khoảng 44–45%. Học trước trên XNLI (S3)
  không tăng điểm ViANLI nhưng giữ được điểm ViNLI (PhoBERT 69,9% so với 54,4% ở S2).
- **Cải thiện:** M6 (mDeBERTa đã học NLI trên khoảng 2,7 triệu cặp nhiều ngôn ngữ, có dữ liệu đối kháng ANLI) fine-tune thêm trên ViANLI
  đạt 47,7 ± 0,9%, hơn PhoBERT 3,3 điểm (kiểm định t trên 3 seed: p = 0,049), và vẫn đạt 70,9% trên ViNLI.
  Chưa fine-tune, M6 đã đạt 38,7% trên ViANLI, là mô hình duy nhất vượt mức ngẫu nhiên khi chưa học ViANLI.
  Kết hợp M6 với PhoBERT, XLM-R: E3 đạt 48,5% trên ViANLI, chỉ hơn M6 0,8 điểm (trong mức dao động seed của M6), E4 không tăng;
  hai mô hình yếu hơn thường cùng sai nên bỏ phiếu ít khi sửa được lỗi của M6.
- **XLM-R S2 không ổn định:** 3 seed cho macro-F1 ViANLI 41,0 / 34,1 / 36,1; seed 123 không đoán đúng câu contradiction nào (F1 contradiction = 0).
  Accuracy vẫn ổn định (43,1 ± 0,4) vì hai nhãn còn lại bù lại. Học trước trên XNLI (S3) khắc phục được: macro-F1 42,8 ± 1,4, F1 contradiction 36–40.
- **Khử mẹo trùng từ (M4P):** huấn luyện PhoBERT S1 kèm một mô hình mẹo chỉ dùng 5 đặc trưng bề mặt (product of experts, `src/debias.py`).
  ViANLI tăng từ 28,0 / 27,6 lên 32,8 ± 0,9 / 32,1 ± 0,9 (accuracy / macro-F1; kiểm định t: p = 0,004), XNLI giảm nhẹ (76,0 so với 76,6), ViNLI không đổi (71,0 so với 71,2).
  Khử mẹo xác nhận PhoBERT S1 dựa vào mẹo trùng từ, nhưng vẫn dưới mức ngẫu nhiên trên ViANLI (chi tiết `docs/ket_qua_khu_meo.md`).
  Khi kết hợp với học chuyển tiếp (S3): khử mẹo không tăng ViANLI (44,8% và 43,1% so với 44,6% của PhoBERT S3), nhưng khử mẹo ở cả hai giai đoạn
  tăng ViNLI lên 72,3 ± 0,5% (hơn PhoBERT S3 2,5 điểm, có ý nghĩa), chủ yếu ở câu trùng nhiều từ (54,7 → 64,0%).
- **LLM không huấn luyện (M7):** zero-shot thua rõ (XNLI 63,0%, ViANLI 42,7%, lệch về *neutral*), nhưng chỉ cần 6 ví dụ đã đạt 45,9% trên ViANLI
  (ngang PhoBERT, p = 0,25) và 72,7% trên ViNLI, cao nhất trong các mô hình có dùng dữ liệu ViANLI (chỉ M6 chưa fine-tune đạt cao hơn: 74,1%). Đổi lại, dự đoán chậm hơn PhoBERT khoảng 150 lần.

**Kiểm định chênh lệch trên từng câu.** Ngoài kiểm định t trên 3 seed, nhóm dùng bootstrap ghép cặp (10.000 lần lấy lại các câu test)
và McNemar để biết chênh lệch nào không phải do may rủi chọn câu (`scripts/significance.py`, chi tiết `docs/kiem_dinh.md`).
Có ý nghĩa: PhoBERT > M3 > M2 trên XNLI; S3 > S2 và M6 > PhoBERT trên ViNLI (hơn 15 điểm); khử mẹo +4,8 điểm accuracy trên ViANLI (khoảng tin cậy 95%: 3,3 đến 6,3).
M6 hơn PhoBERT trên ViANLI 3,3 điểm, khoảng tin cậy [0,1; 6,6]: có ý nghĩa nhưng sát ngưỡng. Không phân biệt được: M7 few-shot với PhoBERT S2,
S3 với S2 trên ViANLI, E3/E4 với M6, M1 với PhoBERT S2 trên ViANLI. Với 1.000 câu test, chênh lệch dưới khoảng 3 điểm trên ViANLI không kết luận được.

### 4.6. So sánh với số liệu công bố

| Thiết lập | Nhóm | Công bố | Nguồn công bố | Ghi chú |
|---|---|---|---|---|
| PhoBERT-base, S2 → ViANLI | 44,4 ± 1,6 | 44,3 | ViANLI, Bảng 10 | Cùng thiết lập, so sánh trực tiếp được |
| XLM-R-base, S2 → ViANLI | 43,1 ± 0,4 | 44,8 | ViANLI, Bảng 10 | Cùng thiết lập |
| PhoBERT-base, S1 → XNLI | 76,6 ± 0,6 | 78,5 | PhoBERT, Bảng 3 | Bài báo dùng đủ 392.702 cặp, nhóm dùng 100.000 cặp |
| XLM-R-base, S1 → XNLI | 75,6 ± 0,6 | 76,5 | XLM-R, Bảng 1 | Bài báo fine-tune trên tiếng Anh, nhóm fine-tune trên tiếng Việt |

Kết quả của nhóm khớp với số công bố trong khoảng 1–2 điểm, tức nằm trong mức dao động giữa các seed. Đây là bằng chứng cách cài đặt đúng.

### 4.7. Chi phí tính toán

| Mô hình | Số tham số | Thời gian huấn luyện S2 | Thời gian huấn luyện S1 | Dự đoán 1.000 cặp (ViANLI test) | Thiết bị |
|---|---|---|---|---|---|
| M0 | 0 (chỉ lưu 1 nhãn) | < 0,01 giây | < 0,01 giây | < 0,01 giây | CPU |
| M1 | 0,21 triệu (S2), 0,82 triệu (S1) | 1,7 giây | 31 giây | 0,1 giây | CPU |
| M2 | 0,88 triệu | 2 giây | 54 giây | 0,05 giây | CPU |
| M3 | 8,97 triệu (0,97 triệu được huấn luyện) | 26 giây | 7,6 phút | 0,08 giây | GPU T4 |
| M4 PhoBERT | 135 triệu | 6,8 phút | 24,5 phút | 1,8 giây | GPU T4 |
| M5 XLM-R | 278 triệu | 11,3 phút | 33,5 phút | 1,9 giây | GPU T4 |
| M6 mDeBERTa | 279 triệu | 21–36 phút (cấu hình B) | – (không chạy S1) | 5,6 giây | GPU T4 |
| M7 Qwen2.5-7B | 7,6 tỷ (4-bit) | 0 (không huấn luyện) | 0 | 262 giây (zero-shot) | GPU T4 |

Nguồn: trường `train_seconds`, `predict_seconds_vianli_test`, `n_params` trong file kết quả seed 42. File kết quả M0, M1
không ghi thời gian, nên nhóm đo lại bằng cách chạy lại đúng code của notebook `02_m1.ipynb` trên CPU (dự đoán trùng 100%
với file kết quả đã lưu). Thời gian M1 tính cả bước tạo đặc trưng TF-IDF; số tham số M1 = số trọng số của Logistic Regression
(3 nhãn × số đặc trưng, cộng 3 hệ số chặn), phụ thuộc kích thước từ vựng nên khác nhau giữa S1 và S2.
Thời gian M2 tính cả bước tính vector câu. Thời gian M3 trở đi đo trên GPU nên không so trực tiếp được với M2 (CPU).

- M1 nhỏ và nhanh nhất trong các mô hình có học, huấn luyện trên ViANLI chưa tới 2 giây, mà ngang PhoBERT trên ViANLI test.
  Nhưng M1 thua PhoBERT 18 điểm trên XNLI và 27 điểm trên ViNLI (S2), nên lợi thế này chỉ có trên ViANLI.
- PhoBERT tốt hơn M3 khoảng 8 điểm trên ViANLI và 13 điểm trên XNLI, nhưng lớn gấp 15 lần và huấn luyện lâu gấp khoảng 15 lần.
- XLM-R lớn gấp đôi PhoBERT, huấn luyện chậm hơn 37% (S1) đến 67% (S2), mà kết quả không tốt hơn.
- Bảng này dùng lại cho bảng ưu/nhược điểm ở mục 5.

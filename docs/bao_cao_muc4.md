# Bản nháp báo cáo mục 4 – Cài đặt và đánh giá (W5-01)

Bản viết lại theo văn phong học thuật (03/12, sau nhận xét kiểu hội đồng): không còn đường dẫn mã nguồn trong nội dung,
thêm khử thiên lệch vào bảng kết quả. Số liệu đối chiếu bằng `python scripts/verify_report.py docs/bao_cao_muc4.md`.
Nơi tra cứu file kết quả tương ứng từng con số: `docs/kiem_tra_tai_lap.md`, `docs/kiem_dinh.md`, `docs/ket_qua_*.md`.

---

## 4. Cài đặt và đánh giá

### 4.1. Môi trường thực nghiệm

Toàn bộ mô hình được cài đặt bằng Python trên một khung mã nguồn chung: cùng một bước đọc và tiền xử lý dữ liệu, cùng một hàm tính độ đo và lưu kết quả. Mỗi lần chạy sinh ra một bản ghi kết quả gồm độ đo, cấu hình, seed, thời gian chạy và dự đoán cho từng mẫu kiểm tra, nhờ đó mọi con số trong báo cáo đều truy vết được về lần chạy tương ứng (tổ chức mã nguồn ở Phụ lục A).

**Bảng 4.1.** *Môi trường thực nghiệm*

| Thành phần | Dùng cho | Chi tiết |
|---|---|---|
| Google Colab, GPU NVIDIA T4 (16 GB) | M3–M7 | Huấn luyện với độ chính xác hỗn hợp fp16 cho M4, M5, M6; M7 được lượng tử hóa 4-bit (NF4) |
| CPU 4 nhân | M0, M1, M2 | Các mô hình nhỏ, không cần GPU |
| Thư viện | Toàn bộ | PyTorch 2.14, Hugging Face Transformers 5.22, scikit-learn 1.6, Gensim 4.4, bitsandbytes 0.50, py_vncorenlp |

Mọi lần chạy cố định seed cho các bộ sinh số ngẫu nhiên của Python, NumPy và PyTorch. Tập con 100.000 cặp câu XNLI được chọn một lần (lấy mẫu phân tầng theo nhãn, seed 42) và dùng chung cho mọi mô hình.

### 4.2. Dữ liệu và kịch bản

**Bảng 4.2.** *Dữ liệu huấn luyện, chọn mô hình và kiểm tra theo kịch bản*

| Kịch bản | Huấn luyện | Chọn mô hình (dev) | Kiểm tra |
|---|---|---|---|
| S1 | XNLI tiếng Việt, 100.000 cặp | XNLI dev (2.490) | XNLI test (5.010), ViANLI test (1.000), ViNLI test (2.264) |
| S2 | ViANLI train (8.012) | ViANLI dev (1.000) | ViANLI test, ViNLI test |
| S3 | XNLI 100.000 cặp, sau đó ViANLI train | ViANLI dev | ViANLI test, ViNLI test |

Tập kiểm tra không được dùng ở bất kỳ bước chọn siêu tham số hay chọn checkpoint nào; ViNLI chỉ được dùng để đánh giá. Như đã phân tích ở mục 2.2, cách chia tập của ViANLI khiến phần lớn premise của tập kiểm tra đã xuất hiện trong tập huấn luyện với nhãn khác. Nhóm không khai thác đặc điểm này ở bất kỳ mô hình nào, nhưng cần lưu ý khi diễn giải kết quả: mô hình ghi nhớ quan hệ premise – nhãn sẽ bị phạt trên tập phát triển và tập kiểm tra.

### 4.3. Độ đo và kiểm định thống kê

Với mỗi nhãn c, gọi TP_c là số mẫu nhãn c được dự đoán đúng, FP_c là số mẫu nhãn khác bị dự đoán thành c, FN_c là số mẫu nhãn c bị dự đoán thành nhãn khác. Khi đó:

- Precision_c = TP_c / (TP_c + FP_c); Recall_c = TP_c / (TP_c + FN_c); F1_c = 2 · Precision_c · Recall_c / (Precision_c + Recall_c).
- Macro-F1 = (F1_entailment + F1_neutral + F1_contradiction) / 3; Accuracy = số mẫu dự đoán đúng / tổng số mẫu.

Macro-F1 là độ đo chính vì coi ba nhãn có vai trò ngang nhau: một mô hình chỉ dự đoán một nhãn vẫn đạt accuracy khoảng 33% nhưng macro-F1 chỉ khoảng 17%. Accuracy được báo cáo song song để so sánh với các công bố trước.

Mọi mô hình nơron (M2–M6) được chạy với ba seed (42, 123, 2024) và báo cáo dạng trung bình ± độ lệch chuẩn; M7 few-shot dùng ba bộ ví dụ khác nhau; M0 và M1 không phụ thuộc seed. Để đánh giá một chênh lệch có ý nghĩa thống kê hay không, nhóm dùng ba kiểm định bổ sung cho nhau: kiểm định t Welch trên kết quả của ba seed; bootstrap ghép cặp trên từng mẫu kiểm tra (10.000 lần lấy mẫu lại, báo khoảng tin cậy 95% của chênh lệch); và kiểm định McNemar trên lần chạy seed 42 của hai mô hình.

### 4.4. Siêu tham số và cách chọn

Mọi siêu tham số được chọn theo macro-F1 trên tập phát triển của kịch bản tương ứng.

**Bảng 4.3.** *Siêu tham số được chọn*

| Mô hình | Siêu tham số chọn | Cách chọn |
|---|---|---|
| M0 | Nhãn đa số của tập train: S1 contradiction, S2 neutral (các nhãn gần như cân bằng nên chọn nhãn nào cũng cho accuracy ≈ 33%) | – |
| M1 | Logistic Regression; S1: C = 0,1, S2: C = 0,01. Đặc trưng: TF-IDF 1–2-gram riêng cho premise và hypothesis (min_df 2, sublinear tf) + 5 đặc trưng so sánh (tỉ lệ từ trùng, số từ phủ định ở P và ở H, chênh lệch độ dài / 50, H có số mới) | Lưới 7 cấu hình trên dev (LR: C ∈ {0,01; 0,1; 1; 10}, Naive Bayes: alpha ∈ {0,1; 0,5; 1}); LR thắng ở cả hai kịch bản (dev 0,593 ở S1, 0,387 ở S2). Bỏ từng nhóm đặc trưng: bỏ tỉ lệ từ trùng làm dev giảm 5,4 điểm (S1) và 7,9 điểm (S2) |
| M1-h | Logistic Regression chỉ trên TF-IDF của hypothesis, C = 1 | Lưới C ∈ {0,1; 1; 10} trên dev |
| M2 | 2 lớp ẩn × 512, dropout 0,5, Adam lr 3·10⁻⁴, batch 128, dừng sớm (patience 3) | Lưới 16 cấu hình trên dev S2, kiểm tra lại 3 seed |
| M3 | BiLSTM 128 mỗi chiều, FFNN 512, dropout 0,3, embedding đóng băng, Adam lr 10⁻³, batch 64 | Lưới 8 cấu hình trên dev S2 (kiểm tra lại 3 seed), thử đóng băng embedding trên dev S1 |
| M4, M5 | S1: lr 2·10⁻⁵, batch 32, 3 epoch. S2, S3: lr 10⁻⁵, batch 16, 7 epoch, dropout lớp phân loại 0,4. AdamW, weight decay 0,01, warmup 10%, tối đa 256 token | So 2 cấu hình trên dev S2 (0,444 và 0,448); S1 dùng cấu hình ngắn vì 100.000 cặp |
| M6 | Bắt đầu từ `MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7` (đã học NLI), giữ lớp phân loại có sẵn. S2: cấu hình B như M4 (lr 10⁻⁵, batch 16, 7 epoch, dropout lớp phân loại 0,4) | So A và B trên dev S2: 0,507 và 0,511 |
| M7 | `Qwen/Qwen2.5-7B-Instruct` 4-bit, không huấn luyện. Prompt trắc nghiệm A/B/C cố định; zero-shot và few-shot 6 ví dụ (2 mỗi nhãn) từ ViANLI train | Prompt và k cố định trước, không thử trên test; 3 bộ ví dụ (seed 42, 123, 2024) |
| M4P, M4D | Như PhoBERT (S1: cấu hình S1; S3: cấu hình S2/S3). Mô hình thiên lệch: Logistic Regression (C = 1) trên 5 đặc trưng so sánh của M1, học trên tập huấn luyện của từng giai đoạn; khi dự đoán chỉ dùng PhoBERT | Cố định trước theo Clark và cộng sự [22], không chỉnh theo tập kiểm tra |

### 4.5. Kết quả chính

**Bảng 4.4.** *Accuracy / macro-F1 (%) trên các tập kiểm tra.* M2–M6: trung bình ± độ lệch chuẩn qua 3 seed. M6, M7 không có S1, S3; kết quả không huấn luyện trên dữ liệu của nhóm (S0) được đặt ở cột S1 kèm dấu *, kết quả M7 few-shot (6 ví dụ từ ViANLI train, 3 bộ ví dụ) đặt ở cột S2 kèm dấu †. Mức ngẫu nhiên: 33,3%.

| Mô hình | S1 → XNLI | S1 → ViANLI | S1 → ViNLI | S2 → ViANLI | S2 → ViNLI | S3 → ViANLI | S3 → ViNLI |
|---|---|---|---|---|---|---|---|
| M0 nhãn đa số | 33,3 / 16,7 | 33,3 / 16,7 | 32,6 / 16,4 | 33,3 / 16,7 | 34,3 / 17,0 | – | – |
| M1 TF-IDF + LR | 59,1 / 59,1 | 21,4 / 21,6 | 51,7 / 50,5 | 45,1 / 41,1 | 27,9 / 27,2 | – | – |
| M1-h (chỉ hypothesis) | 53,8 / 53,7 | 33,2 / 31,6 | 44,4 / 43,5 | 31,7 / 30,9 | 42,9 / 42,2 | – | – |
| M2 embedding + FFNN | 53,3 ± 0,4 / 53,3 ± 0,4 | 27,2 ± 0,8 / 26,4 ± 1,3 | 47,7 ± 0,8 / 46,1 ± 0,8 | 37,0 ± 2,5 / 35,8 ± 1,7 | 33,7 ± 1,3 / 32,0 ± 2,0 | – | – |
| M3 BiLSTM | 63,5 ± 0,3 / 63,4 ± 0,3 | 25,9 ± 0,3 / 24,6 ± 0,3 | 53,4 ± 0,8 / 52,2 ± 0,4 | 36,8 ± 2,8 / 36,1 ± 2,1 | 38,5 ± 1,3 / 37,4 ± 1,9 | – | – |
| M4 PhoBERT-base | 76,6 ± 0,6 / 76,7 ± 0,7 | 28,0 ± 0,6 / 27,6 ± 0,5 | 71,2 ± 0,5 / 70,8 ± 0,5 | 44,4 ± 1,6 / 44,1 ± 1,7 | 54,4 ± 1,6 / 54,4 ± 1,5 | 44,6 ± 0,5 / 44,3 ± 0,5 | 69,9 ± 1,4 / 69,6 ± 1,5 |
| M5 XLM-R-base | 75,6 ± 0,6 / 75,6 ± 0,6 | 26,2 ± 0,7 / 25,8 ± 0,8 | 68,2 ± 0,3 / 67,7 ± 0,3 | 43,1 ± 0,4 / 37,1 ± 3,5 | 30,4 ± 2,1 / 24,6 ± 3,6 | 43,3 ± 1,4 / 42,8 ± 1,4 | 63,4 ± 1,2 / 63,2 ± 1,3 |
| M6 mDeBERTa đã học NLI | 79,3 / 79,4* | 38,7 / 38,0* | 74,1 / 74,1* | 47,7 ± 0,9 / 47,7 ± 0,9 | 70,9 ± 0,5 / 70,8 ± 0,5 | – | – |
| M7 Qwen2.5-7B (prompt) | 63,0 / 61,4* | 42,7 / 39,8* | 67,4 / 67,3* | 45,9 ± 0,2 / 44,0 ± 0,5† | 72,7 ± 1,0 / 72,7 ± 1,1† | – | – |
| M4P PhoBERT khử thiên lệch (PoE) | 76,0 ± 0,4 / 76,0 ± 0,4 | 32,8 ± 0,9 / 32,1 ± 0,9 | 71,0 ± 0,9 / 70,6 ± 0,9 | – | – | 43,1 ± 0,1 / 43,0 ± 0,1 | 72,3 ± 0,5 / 72,2 ± 0,5 |
| M4D khử thiên lệch S1, rồi học ViANLI | – | – | – | – | – | 44,8 ± 0,2 / 44,7 ± 0,4 | 71,3 ± 0,8 / 71,1 ± 0,8 |
| E3 ensemble (M4 + M5 + M6, S2) | – | – | – | 48,5 / 47,9 | 60,0 / 60,1 | – | – |
| E4 ensemble (M4 S3 + M5 S3 + M6 S2) | – | – | – | – | – | 46,3 / 46,2 | 72,3 / 72,2 |

Ensemble được tạo bằng bỏ phiếu đa số với thành viên cố định trước khi xem tập kiểm tra. E1, E2 (bỏ phiếu ba seed của PhoBERT) cho kết quả gần bằng trung bình từng seed nên không đưa vào bảng.

![So sánh accuracy các mô hình](../results/figures/so_sanh_mo_hinh.png)

**Hình 4.1.** *So sánh accuracy các mô hình trên ViANLI test và ViNLI test.*

Trên XNLI, mọi mô hình có huấn luyện đều vượt xa mức ngẫu nhiên, trong đó PhoBERT đạt cao nhất (76,6%). M1 (59,1%) vượt M2 (53,3%) vì phép lấy trung bình vector từ làm mất thông tin về các từ trùng nhau giữa hai câu, trong khi M1 có sẵn đặc trưng này. M1-h, chỉ sử dụng hypothesis, vẫn đạt 53,8% trên XNLI, cao hơn M0 khoảng 20 điểm, cho thấy XNLI tồn tại hiện tượng lộ nhãn qua hypothesis; trên ViANLI, M1-h chỉ đạt 31,7%, xấp xỉ mức ngẫu nhiên.

Khi huấn luyện trên XNLI (S1), mọi mô hình đều đạt dưới mức ngẫu nhiên trên ViANLI (21,4–28,0%), trong khi vẫn đạt 48–71% trên ViNLI. Khi huấn luyện trên ViANLI (S2), M1 đạt 45,1%, ngang PhoBERT (44,4%), nhưng hiệu năng của M1 suy giảm nghiêm trọng trên ViNLI (27,9%, thấp hơn M0), trong khi PhoBERT S2 vẫn đạt 54,4%. Điều này cho thấy M1 khai thác các tương quan bề mặt đặc thù của ViANLI thay vì học được khả năng suy luận (phân tích ở mục 5). Học chuyển tiếp (S3) không làm tăng kết quả trên ViANLI nhưng giữ được kết quả trên ViNLI (PhoBERT 69,9% so với 54,4% ở S2).

Về các hướng cải thiện, M6 (mDeBERTa đã được huấn luyện trên khoảng 2,7 triệu cặp NLI đa ngữ, bao gồm dữ liệu đối kháng ANLI) sau khi tinh chỉnh trên ViANLI đạt 47,7 ± 0,9%, cao hơn PhoBERT 3,3 điểm; ngay cả khi chưa tinh chỉnh, M6 đã đạt 38,7%, là mô hình duy nhất vượt mức ngẫu nhiên trên ViANLI khi chưa học bộ này. Ensemble E3 đạt 48,5%, chỉ cao hơn M6 0,8 điểm, nằm trong mức dao động giữa các seed của M6. M7 không cần huấn luyện: ở chế độ zero-shot đạt 63,0% trên XNLI và 42,7% trên ViANLI, lệch nhiều về nhãn neutral; với 6 ví dụ, M7 đạt 45,9% trên ViANLI và 72,7% trên ViNLI, đổi lại thời gian dự đoán gấp khoảng 150 lần PhoBERT.

XLM-R ở S2 kém ổn định: macro-F1 trên ViANLI của ba seed lần lượt là 41,0, 34,1 và 36,1, trong đó seed 123 không dự đoán đúng mẫu contradiction nào, trong khi accuracy vẫn ổn định (43,1 ± 0,4). Học chuyển tiếp (S3) khắc phục được hiện tượng này (macro-F1 42,8 ± 1,4).

Thí nghiệm khử thiên lệch (M4P, product of experts) huấn luyện PhoBERT S1 kèm một mô hình thiên lệch chỉ dùng 5 đặc trưng bề mặt. Kết quả trên ViANLI tăng từ 28,0 / 27,6 lên 32,8 / 32,1 (accuracy / macro-F1; p = 0,004), XNLI giảm nhẹ (76,0 so với 76,6) và ViNLI không đổi (71,0 so với 71,2). Khi kết hợp với học chuyển tiếp, khử thiên lệch không làm tăng kết quả trên ViANLI (44,8% và 43,1% so với 44,6%), nhưng khử thiên lệch ở cả hai giai đoạn làm ViNLI tăng lên 72,3 ± 0,5%, chủ yếu ở nhóm câu có độ trùng từ cao (54,7% lên 64,0%).

Kiểm định bootstrap trên từng mẫu cho thấy các chênh lệch sau có ý nghĩa thống kê: PhoBERT > M3 > M2 trên XNLI; S3 > S2 và M6 > PhoBERT trên ViNLI (trên 15 điểm); khử thiên lệch ở S1 tăng 4,8 điểm accuracy trên ViANLI (khoảng tin cậy 95%: 3,3 đến 6,3). Chênh lệch giữa M6 và PhoBERT trên ViANLI (3,3 điểm, khoảng tin cậy [0,1; 6,6]) có ý nghĩa nhưng sát ngưỡng. Không phân biệt được M7 few-shot với PhoBERT S2, S3 với S2 trên ViANLI, E3 và E4 với M6, cũng như M1 với PhoBERT S2 trên ViANLI. Với 1.000 mẫu kiểm tra, các chênh lệch dưới khoảng 3 điểm trên ViANLI chưa đủ cơ sở để kết luận.

### 4.6. So sánh với số liệu công bố

**Bảng 4.5.** *So sánh với số liệu công bố (accuracy, %)*

| Thiết lập | Nhóm | Công bố | Nguồn công bố | Ghi chú |
|---|---|---|---|---|
| PhoBERT-base, S2 → ViANLI | 44,4 ± 1,6 | 44,3 | [2], Bảng 10 | Cùng thiết lập |
| XLM-R-base, S2 → ViANLI | 43,1 ± 0,4 | 44,8 | [2], Bảng 10 | Cùng thiết lập |
| PhoBERT-base, S1 → XNLI | 76,6 ± 0,6 | 78,5 | [8], Bảng 3 | Bài báo dùng đủ 392.702 cặp, nhóm dùng 100.000 cặp |
| XLM-R-base, S1 → XNLI | 75,6 ± 0,6 | 76,5 | [9], Bảng 1 | Bài báo tinh chỉnh trên tiếng Anh, nhóm tinh chỉnh trên tiếng Việt |

Kết quả của nhóm khớp với số liệu công bố trong khoảng 1–2 điểm, xấp xỉ mức dao động giữa các seed, cho thấy cách cài đặt và đánh giá là đáng tin cậy.

### 4.7. Chi phí tính toán

**Bảng 4.6.** *Số tham số và thời gian huấn luyện, dự đoán*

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

Thời gian được đo ở lần chạy seed 42; thời gian của M0, M1 được đo lại trên CPU với cùng mã nguồn (dự đoán trùng 100% với kết quả đã lưu). Thời gian M1 bao gồm bước tạo đặc trưng TF-IDF; số tham số của M1 là số trọng số của Logistic Regression nên phụ thuộc kích thước từ vựng. Thời gian M2 bao gồm bước tính vector câu; từ M3 trở đi đo trên GPU nên không so sánh trực tiếp được với M2.

M1 là mô hình có huấn luyện nhỏ và nhanh nhất, huấn luyện trên ViANLI dưới 2 giây và đạt kết quả ngang PhoBERT trên ViANLI, nhưng kém PhoBERT 17,5 điểm trên XNLI và 26,5 điểm trên ViNLI (S2). PhoBERT tốt hơn M3 khoảng 8 điểm trên ViANLI và 13 điểm trên XNLI, đổi lại số tham số và thời gian huấn luyện lớn gấp khoảng 15 lần. XLM-R có số tham số gấp đôi PhoBERT, huấn luyện chậm hơn 37% (S1) đến 67% (S2) nhưng không cho kết quả tốt hơn.

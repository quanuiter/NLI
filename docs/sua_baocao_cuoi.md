# Danh sách sửa BaoCao_NLI trước khi xuất PDF (01/12)

Đối chiếu bản BaoCao_NLI trên Drive (sửa lần cuối 28/11) với `results/` sau W7-01, W7-02, W7-04, W7-05.
Mỗi dòng: tìm đúng đoạn **cũ**, thay bằng **mới**. Phần in nghiêng là gợi ý thêm (không bắt buộc), người viết mục đó tự diễn đạt.
Sau khi sửa: chạy lại `python scripts/verify_report.py` nếu bảng mục 4 bị sửa.

## Mục 3.4 (Quang) – đoạn "Nhiều lần chạy"

| Cũ | Mới |
|---|---|
| với các mô hình chính trên ViANLI (M2, M3 ở S2; M4 ở S2 và S3; M6 ở S2), nhóm chạy với ba giá trị seed 42, 123 và 2024 … Các mô hình còn lại được chạy với seed 42. | mọi mô hình nơron (M2–M6) ở mọi kịch bản được chạy với ba giá trị seed 42, 123 và 2024 và báo cáo trung bình ± độ lệch chuẩn. M0, M1 không phụ thuộc seed; M7 few-shot dùng 3 bộ ví dụ. |

## Mục 4 (Quân) – còn trống

Chép từ `docs/bao_cao_muc4.md` (đã đủ số mới, đối chiếu 106/106) và **viết lại bằng lời của mình** (quy định môn: dùng AI phải trình bày lại).
Giữ nguyên bảng kết quả chính và các con số. Hình: `results/figures/so_sanh_mo_hinh.png`.

## Mục 5.1 – Bảng 5.1

| Dòng | Cũ | Mới |
|---|---|---|
| M2 | XNLI 53,0 | 53,3 ± 0,4 |
| M3 | XNLI 63,7 | 63,5 ± 0,3 |
| M4 | XNLI 77,1 | 76,6 ± 0,6 |
| M5 | 75,2 / 43,6 / 32,5 | 75,6 ± 0,6 / 43,1 ± 0,4 / 30,4 ± 2,1 |

Câu dẫn bảng: "Các giá trị dạng trung bình ± độ lệch chuẩn là kết quả của ba lần chạy" vẫn đúng.

## Mục 5.2 – Bảng 5.2

| Dòng | Cũ | Mới |
|---|---|---|
| XLM-R S2 ViANLI | 43,6 · "Chênh 1,2 điểm, nằm trong mức dao động giữa các seed; nhóm chỉ chạy 1 seed" | 43,1 ± 0,4 · "Chênh 1,7 điểm; ba seed của nhóm 42,9–43,6; bài báo không ghi số lần chạy" |
| PhoBERT S1 XNLI | 77,1 | 76,6 ± 0,6 (chênh 1,9 điểm) |
| XLM-R S1 XNLI | 75,2 | 75,6 ± 0,6 |

Câu "khớp với số liệu công bố trong khoảng 1–2 điểm" vẫn đúng.

## Mục 5.3

| Cũ | Mới |
|---|---|
| PhoBERT huấn luyện ở S1 đạt 70,9% trên ViNLI, không kém nhiều so với 77,1% trên XNLI | … đạt 71,2% trên ViNLI, không kém nhiều so với 76,6% trên XNLI |
| (21,4–27,8%) | (21,4–28,0%) |
| PhoBERT S1 chỉ đúng 19,6%, vì đã đoán entailment cho 160/333 câu neutral và 148/333 câu contradiction | PhoBERT S1 chỉ đúng 21,3%; trên cả tập kiểm tra, mô hình đoán entailment cho khoảng 150/333 câu neutral và 140/333 câu contradiction (trung bình 3 seed) |
| (69,9% so với 70,9%) | (69,9% so với 71,2%) |
| XLM-R ở S2 gần như không dự đoán contradiction (F1 21,0 trên ViANLI) | XLM-R ở S2 không ổn định ở nhãn contradiction: F1 trung bình ba seed chỉ 8,8 trên ViANLI, có seed không đoán contradiction câu nào; học chuyển tiếp (S3) khắc phục được (F1 37,8) |

*Gợi ý thêm cho CH1: thí nghiệm khử mẹo (mục 5.5) là bằng chứng trực tiếp cho nguyên nhân "học mẹo trùng từ".*

## Mục 5.4 – câu cuối bị cắt dở

Đoạn cuối đang dừng ở "Trên toàn tập kiểm tra ViANLI, có 94 câu". Viết tiếp, với số mới: **53 câu (5%) mà mọi mô hình đều sai ở mọi lần chạy**, phần lớn cần tính toán (đổi đơn vị, cộng trừ tuổi) hoặc kiến thức nền. (94 là số trước khi thêm seed W7-02 và khử mẹo.)

## Mục 5.5

| Cũ | Mới |
|---|---|
| kiểm định t trên ba lần chạy cho p = 0,049, tức chênh lệch có ý nghĩa thống kê ở mức 5% | kiểm định t trên ba lần chạy cho p = 0,049; kiểm định bootstrap trên từng câu kiểm tra cho khoảng tin cậy 95% của chênh lệch là 0,1 đến 6,6 điểm, tức có ý nghĩa nhưng sát ngưỡng |
| ensemble không làm tăng độ chính xác trên ViANLI (46,7–47,1% so với 47,7% của M6 dùng riêng) | ensemble gần như không làm tăng độ chính xác trên ViANLI (46,3–48,5% so với 47,7 ± 0,9% của M6; chênh lệch nằm trong mức dao động giữa các seed) |
| (72,6% so với 70,9%) | (72,3% so với 70,9%) |
| ngang PhoBERT (p = 0,25) | ngang PhoBERT (p = 0,25; bootstrap cũng không phân biệt được) |
| 72,7 ± 1,0% trên ViNLI, cao nhất trong các mô hình của nhóm | 72,7 ± 1,0% trên ViNLI, cao nhất trong các mô hình có dùng dữ liệu ViANLI (M6 chưa fine-tune đạt 74,1%, nên câu cũ sai) |

**Thêm hướng thứ tư (khử mẹo, W7-01 và W7-04)**, số liệu ở `docs/ket_qua_khu_meo.md`:
- PhoBERT S1 huấn luyện kèm mô hình mẹo 5 đặc trưng bề mặt (product of experts): ViANLI 28,0 → 32,8% (macro-F1 +4,5, p = 0,004), nhóm câu trùng nhiều từ 21,3 → 27,2%;
  XNLI giảm 0,6 điểm, ViNLI không đổi. Vẫn dưới mức ngẫu nhiên.
- Kết hợp với S3: khử mẹo không tăng ViANLI (44,8% và 43,1% so với 44,6%), nhưng khử mẹo ở cả hai giai đoạn tăng ViNLI lên 72,3% (+2,4 điểm, có ý nghĩa),
  chủ yếu ở câu trùng nhiều từ của ViNLI (54,7 → 64,0%).

Câu kết luận của 5.5 nên thêm ý: khử mẹo xác nhận nguyên nhân và giúp tổng quát sang văn bản gốc, nhưng không thay được dữ liệu đối kháng.

## Mục 5.6

| Cũ | Mới |
|---|---|
| Thứ hai, M1, M5 và mọi mô hình ở kịch bản S1 chỉ được chạy với một seed, nên chưa ước lượng được độ dao động của các kết quả này. | Thứ hai, mỗi mô hình chỉ chạy ba seed và tập kiểm tra ViANLI chỉ có 1.000 câu, nên các chênh lệch dưới khoảng 3 điểm trên ViANLI không kết luận được (kiểm định bootstrap). |
| Một là giảm việc mô hình học quy luật trùng từ … chẳng hạn kết hợp với một mô hình phụ chỉ dùng đặc trưng trùng từ … | Một là khử mẹo mạnh hơn: nhóm đã thử product of experts với mô hình mẹo 5 đặc trưng (mục 5.5); có thể dùng mô hình mẹo học được hoặc huấn luyện lâu hơn (M4P S3 vẫn đang tăng ở epoch cuối). |
| nhóm 94 câu | nhóm 53 câu |

## Kết luận

| Cũ | Mới |
|---|---|
| (PhoBERT đạt 70,9% trên ViNLI) | (PhoBERT đạt 71,2% trên ViNLI) |

*Gợi ý thêm một câu: thí nghiệm khử mẹo cho thấy mẹo trùng từ là một nguyên nhân thật; bỏ mẹo giúp ViANLI ở S1 và giúp ViNLI ở S3.*
Câu "Các hướng phát triển … giảm việc mô hình học quy luật trùng từ" nên sửa thành "khử mẹo mạnh hơn" vì nhóm đã làm bước đầu.

## Còn thiếu ngoài nội dung

- Trang bìa (trường, khoa, môn CS221, tên đề tài, giảng viên, hai thành viên + MSSV, ngày nộp).
- Mục lục: Google Docs → Chèn → Mục lục (lấy từ các Heading).
- Tài liệu tham khảo: thêm Clark et al. (2019) "Don't Take the Easy Way Out" và He et al. (2019) "Unlearn Dataset Bias in NLI by Fitting the Residual" cho phần khử mẹo.
- Xuất PDF: Tệp → Tải xuống → PDF.

# Làm sạch phần xuất từ Google Docs (mục 1–3, 5, Kết luận) theo văn phong học thuật.
KAPPA = ("Mức đồng thuận này cần được diễn giải thận trọng. Thứ nhất, κ ở đây đo độ khớp giữa nhãn của một người với nhãn gốc "
"trên 25 mẫu mỗi bộ, nên khoảng tin cậy của κ rất rộng. Theo thang của Landis và Koch [24], giá trị của ViANLI (0,167) ở mức "
"rất thấp (slight), giá trị của XNLI (0,217) vừa chạm ngưỡng mức thấp (fair). Thứ hai, có ít nhất ba nguyên nhân có thể góp phần: "
"(1) hai tác giả chỉ dựa trên định nghĩa ba nhãn của SNLI [1], không có bước thống nhất hướng dẫn gán nhãn hay gán thử trước, "
"trong khi người gán nhãn của các bộ dữ liệu gốc được hướng dẫn chi tiết; (2) nhãn gốc có nhiễu: trên XNLI, 9 trong 13 trường hợp "
"bất đồng có lỗi dịch, tức câu tiếng Việt không còn đủ căn cứ cho nhãn gốc; (3) khác biệt về mức độ chặt chẽ khi suy luận: "
"trên ViANLI, tác giả gán nhãn thường không chấp nhận các suy luận dựa trên kiến thức phổ thông mà người xây dựng bộ dữ liệu coi là hiển nhiên. "
"Để so sánh, SNLI báo cáo hệ số Fleiss κ khoảng 0,70 giữa các người gán nhãn đã được hướng dẫn [1]. "
"Do cỡ mẫu nhỏ, phân tích 50 mẫu được xem là khảo sát định tính ban đầu (case study) nhằm định hướng phân tích lỗi ở mục 5, "
"không nhằm ước lượng tỉ lệ các hiện tượng trên toàn bộ phân phối dữ liệu; các tỉ lệ như 13/25 mẫu có lỗi dịch chỉ mang tính minh họa.")
REF24 = ('[24] J. R. Landis and G. G. Koch, "The Measurement of Observer Agreement for Categorical Data," '
         'Biometrics, vol. 33, no. 1, pp. 159–174, 1977, doi: 10.2307/2529310.')
APPENDIX = '''## Phụ lục A. Tổ chức mã nguồn và tái lập kết quả

Mã nguồn, dữ liệu đã xử lý và toàn bộ kết quả được lưu tại kho GitHub https://github.com/quanuiter/NLI. Mỗi con số trong báo cáo tương ứng với một bản ghi kết quả có cấu hình, seed và dự đoán cho từng mẫu.

**Bảng A.1.** *Tổ chức mã nguồn*

| Thành phần | Vị trí | Nội dung |
|---|---|---|
| Dữ liệu và tiền xử lý | `src/data.py`, `scripts/prepare_data.py`, `scripts/segment_data.py` | Tải ba bộ dữ liệu, chuẩn hóa Unicode NFC, tách từ cho PhoBERT, tập con 100.000 cặp XNLI |
| Phân tích thủ công | `scripts/sample_manual.py`, `scripts/check_manual.py`, `data/manual/` | Chọn 50 mẫu, bộ thẻ hiện tượng, tính Cohen's kappa |
| Mô hình | `src/m2.py`, `src/m3.py`, `src/transformer.py`, `src/debias.py`, `src/llm.py`, `notebooks/` | M1 (notebook 02), M2, M3, PhoBERT, XLM-R, mDeBERTa, khử thiên lệch, Qwen2.5 |
| Đánh giá | `src/evaluate.py`, `scripts/make_table.py`, `scripts/error_analysis.py`, `scripts/significance.py`, `scripts/ensemble.py` | Độ đo, bảng tổng hợp, phân tích lỗi theo nhóm câu, kiểm định bootstrap và McNemar, ensemble |
| Kết quả | `results/*.json`, `results/preds/`, `results/analysis/`, `results/figures/` | Bản ghi từng lần chạy, dự đoán từng mẫu, kết quả chọn siêu tham số, hình |
| Kiểm tra tái lập | `scripts/verify_report.py` | Đối chiếu từng số trong bảng kết quả của báo cáo với các bản ghi kết quả |

Các mô hình M0–M2 chạy được trên CPU; M3–M7 được huấn luyện trên Google Colab với GPU T4 theo các notebook đánh số 01–11. Việc chạy lại M0, M1 trên một máy khác cho dự đoán trùng với kết quả đã lưu, và toàn bộ số liệu trong Bảng 4.4 khớp với các bản ghi kết quả.
'''
R = [
 ("những câu được thiết kế để đánh lừa.", "những mẫu đối kháng được thiết kế nhằm thử thách tính bền vững của mô hình."),
 ("bằng cùng một hàm trong src/data.py để", "bằng cùng một quy trình tiền xử lý để"),
 ("Chuẩn hóa trong src/data.py", "Chuẩn hóa ở bước tiền xử lý"),
 ("Ngược lại, một mẹo không cần đọc hypothesis", "Ngược lại, một heuristic không cần đọc hypothesis"),
 ("Nhóm không sử dụng mẹo này.", "Nhóm không sử dụng heuristic này."),
 ("cố tình không lặp lại từ của premise để đánh lừa mô hình", "chủ động tránh lặp lại từ của premise để mô hình không thể dựa vào độ trùng từ"),
 (", với seed cố định để có thể tái lập (scripts/sample_manual.py). Quân phân tích các mẫu XNLI, Quang phân tích các mẫu ViANLI.",
  ", với seed cố định để có thể tái lập. Mỗi bộ do một tác giả phân tích chính và tác giả còn lại gán nhãn độc lập (phân công cụ thể ở Bảng 0.1)."),
 ('cách người viết tạo "bẫy" để đánh lừa mô hình:', "cách các mẫu đối kháng được xây dựng:"),
 ("M7 few-shot dùng 3 bộ ví dụ.Mọi kết quả được lưu tự động kèm cấu hình huấn luyện trong thư mục results/ để có thể đối chiếu và tái lập.",
  "M7 few-shot dùng 3 bộ ví dụ. Mọi kết quả được lưu tự động kèm cấu hình huấn luyện để có thể đối chiếu và tái lập (Phụ lục A)."),
 ("chẳng hạn mô hình học mẹo hay", "chẳng hạn mô hình học tương quan bề mặt hay"),
 ("Hướng thứ tư là khử mẹo:", "Hướng thứ tư là khử thiên lệch (debiasing):"),
 ("Mô hình mẹo hấp thụ", "Mô hình thiên lệch hấp thụ"),
 ("Bỏ mẹo giúp", "Loại bỏ tương quan này giúp"), ("bỏ mẹo giúp", "loại bỏ tương quan này giúp"),
 ("Code khử mẹo;", "Cài đặt khử thiên lệch;"),
 ("khử mẹo", "khử thiên lệch"), ("Khử mẹo", "Khử thiên lệch"), ("mô hình mẹo", "mô hình thiên lệch"), ("Mô hình mẹo", "Mô hình thiên lệch"),
 ("Available:[ https://", "Available: [https://"),
 ("***Bảng 1.1.**** Ví dụ ba nhãn NLI trong tập huấn luyện ViANLI*", "**Bảng 1.1.** *Ví dụ ba nhãn NLI trong tập huấn luyện ViANLI*"),
]
def polish(txt):
    import re
    for a, b in R:
        txt = txt.replace(a, b)
    txt = re.sub(r'^\*Định dạng IEEE\..*\n?', '', txt, flags=re.M)
    anchor = '| ViANLI  | Quang  | 11/25 (44%)  | 0,167  | Rất thấp  |'
    assert txt.count(anchor) == 1, 'kappa anchor'
    txt = txt.replace(anchor, anchor + '\n\n' + KAPPA)
    assert 'mẹo' not in txt, [l for l in txt.split('\n') if 'mẹo' in l][:3]
    for bad in ('scripts/', 'src/', 'results/', 'docs/', 'đánh lừa', 'Quân phân tích'):
        assert bad not in txt.replace('../results/figures', ''), bad
    return txt

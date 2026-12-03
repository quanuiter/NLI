# Danh sách sửa BaoCao_NLI lần 2 (03/12, theo nhận xét kiểu hội đồng)

Bản `docs/BaoCao_NLI.md` / `docs/BaoCao_NLI.pdf` đã áp dụng đủ các điểm dưới. Nếu nộp bản Google Docs thì sửa tay theo danh sách này.

## 1. Xóa ghi chú nội bộ

- Dòng nghiêng dưới tiêu đề Tài liệu tham khảo: "*Định dạng IEEE. Ghi đủ: SLP3 …*" → xóa.
- Dòng nghiêng "(Điền ở W5-04: …)" dưới Bảng phân công (nếu còn) → xóa.

## 2. Thay câu chữ (tìm → thay)

| Tìm | Thay bằng |
|---|---|
| những câu được thiết kế để đánh lừa. | những mẫu đối kháng được thiết kế nhằm thử thách tính bền vững của mô hình. |
| bằng cùng một hàm trong src/data.py để | bằng cùng một quy trình tiền xử lý để |
| Chuẩn hóa trong src/data.py | Chuẩn hóa ở bước tiền xử lý |
| Ngược lại, một mẹo không cần đọc hypothesis | Ngược lại, một heuristic không cần đọc hypothesis |
| Nhóm không sử dụng mẹo này. | Nhóm không sử dụng heuristic này. |
| cố tình không lặp lại từ của premise để đánh lừa mô hình | chủ động tránh lặp lại từ của premise để mô hình không thể dựa vào độ trùng từ |
| , với seed cố định để có thể tái lập (scripts/sample_manual.py). Quân phân tích các mẫu XNLI, Quang phân tích các mẫu ViANLI. | , với seed cố định để có thể tái lập. Mỗi bộ do một tác giả phân tích chính và tác giả còn lại gán nhãn độc lập (phân công cụ thể ở Bảng 0.1). |
| cách người viết tạo "bẫy" để đánh lừa mô hình: | cách các mẫu đối kháng được xây dựng: |
| M7 few-shot dùng 3 bộ ví dụ.Mọi kết quả được lưu tự động kèm cấu hình huấn luyện trong thư mục results/ để có thể đối chiếu và tái lập. | M7 few-shot dùng 3 bộ ví dụ. Mọi kết quả được lưu tự động kèm cấu hình huấn luyện để có thể đối chiếu và tái lập (Phụ lục A). |
| chẳng hạn mô hình học mẹo hay | chẳng hạn mô hình học tương quan bề mặt hay |
| Hướng thứ tư là khử mẹo: | Hướng thứ tư là khử thiên lệch (debiasing): |
| Mô hình mẹo hấp thụ | Mô hình thiên lệch hấp thụ |
| Bỏ mẹo giúp | Loại bỏ tương quan này giúp |
| bỏ mẹo giúp | loại bỏ tương quan này giúp |
| Code khử mẹo; | Cài đặt khử thiên lệch; |
| khử mẹo | khử thiên lệch |
| Khử mẹo | Khử thiên lệch |
| mô hình mẹo | mô hình thiên lệch |
| Mô hình mẹo | Mô hình thiên lệch |

Thuật ngữ thống nhất: "khử mẹo" → "khử thiên lệch (debiasing)"; "mô hình mẹo" → "mô hình thiên lệch"; "mẹo" → "tương quan bề mặt" hoặc "heuristic".

## 3. Định dạng

- Bảng 1.1: tiêu đề đang lỗi định dạng (in đậm, nghiêng lẫn lộn) → "**Bảng 1.1.** *Ví dụ ba nhãn NLI trong tập huấn luyện ViANLI*".
- Bỏ mọi đường dẫn file khỏi nội dung (src/data.py, scripts/sample_manual.py, results/…): đã thay ở bảng trên; danh sách file đưa vào Phụ lục A.

## 4. Thêm đoạn biện luận kappa (cuối mục 2.4, ngay sau Bảng 2.5)

Mức đồng thuận này cần được diễn giải thận trọng. Thứ nhất, κ ở đây đo độ khớp giữa nhãn của một người với nhãn gốc trên 25 mẫu mỗi bộ, nên khoảng tin cậy của κ rất rộng. Theo thang của Landis và Koch [24], giá trị của ViANLI (0,167) ở mức rất thấp (slight), giá trị của XNLI (0,217) vừa chạm ngưỡng mức thấp (fair). Thứ hai, có ít nhất ba nguyên nhân có thể góp phần: (1) hai tác giả chỉ dựa trên định nghĩa ba nhãn của SNLI [1], không có bước thống nhất hướng dẫn gán nhãn hay gán thử trước, trong khi người gán nhãn của các bộ dữ liệu gốc được hướng dẫn chi tiết; (2) nhãn gốc có nhiễu: trên XNLI, 9 trong 13 trường hợp bất đồng có lỗi dịch, tức câu tiếng Việt không còn đủ căn cứ cho nhãn gốc; (3) khác biệt về mức độ chặt chẽ khi suy luận: trên ViANLI, tác giả gán nhãn thường không chấp nhận các suy luận dựa trên kiến thức phổ thông mà người xây dựng bộ dữ liệu coi là hiển nhiên. Để so sánh, SNLI báo cáo hệ số Fleiss κ khoảng 0,70 giữa các người gán nhãn đã được hướng dẫn [1]. Do cỡ mẫu nhỏ, phân tích 50 mẫu được xem là khảo sát định tính ban đầu (case study) nhằm định hướng phân tích lỗi ở mục 5, không nhằm ước lượng tỉ lệ các hiện tượng trên toàn bộ phân phối dữ liệu; các tỉ lệ như 13/25 mẫu có lỗi dịch chỉ mang tính minh họa.

## 5. Thêm tài liệu tham khảo

[24] J. R. Landis and G. G. Koch, "The Measurement of Observer Agreement for Categorical Data," Biometrics, vol. 33, no. 1, pp. 159–174, 1977, doi: 10.2307/2529310.

## 6. Thêm Phụ lục A (sau Tài liệu tham khảo)

Chép mục "Phụ lục A. Tổ chức mã nguồn và tái lập kết quả" ở cuối `docs/BaoCao_NLI.md`.

## 7. Mục 4

Dùng bản viết lại theo văn phong học thuật ở `docs/bao_cao_muc4.md` (mục 4 trong `docs/BaoCao_NLI.md`): không còn đường dẫn file, gạch đầu dòng nháp, câu lệnh Colab; bảng kết quả có thêm khử thiên lệch. Quân vẫn nên viết lại bằng lời mình.

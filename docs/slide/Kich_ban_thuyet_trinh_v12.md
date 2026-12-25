# Kịch bản thuyết trình – NLI tiếng Việt (CS221), bản v12

Quang: slide 1–9 · Quân: slide 10–20. Mỗi slide khoảng 30–45 giây, tổng khoảng 12–15 phút.

---

## PHẦN CỦA QUANG

### Slide 1 – Tiêu đề
Em chào thầy ạ. Nhóm em gồm em là Trương Thanh Quang và bạn Ngô Nhật Quân. Đề tài của nhóm là suy luận ngôn ngữ tự nhiên tiếng Việt trên ba bộ dữ liệu XNLI, ViANLI và ViNLI.

### Slide 2 – Bài toán NLI
Bài toán NLI nhận vào hai câu: premise là câu tiền đề, hypothesis là câu giả thuyết. Mô hình phải chọn một trong ba nhãn. Entailment là suy ra được, như câu Djokovic áp đảo đối thủ cả trận thì suy ra thắng dễ dàng. Neutral là chưa đủ thông tin, như ví dụ Bezos. Contradiction là mâu thuẫn, như câu Zhang bị đảo ngược hướng chuyển việc. Hình tròn phía trên biểu diễn tập các tình huống mà mỗi câu đúng: nằm trọn bên trong là entailment, giao nhau một phần là neutral, tách rời là contradiction.

### Slide 3 – Ba bộ dữ liệu
Diện tích mỗi hình vuông tỉ lệ với số cặp câu. Ba bộ dữ liệu có ba vai trò khác nhau. XNLI là dữ liệu lớn dịch máy; do giới hạn GPU, nhóm lấy 100.000 trong 392.702 cặp huấn luyện. ViANLI là bộ chính: 8.012 cặp huấn luyện, hypothesis được người viết ra cố tình để mô hình đoán sai, nên gọi là đối kháng. ViNLI là văn bản tiếng Việt gốc, nhóm chỉ dùng 2.264 cặp test để đánh giá, sau khi bỏ 727 mẫu nhãn other.

### Slide 4 – Ba đặc trưng bề mặt
Trước khi huấn luyện, nhóm thống kê ba đặc trưng bề mặt theo nhãn. Cột đậm là nhãn mà mỗi đặc trưng làm lộ ở XNLI. Thứ nhất là độ trùng từ: ở XNLI, entailment trùng nhiều nhất, 32,5%, còn ở ViANLI lại thấp nhất, 21,4%. Thứ hai là từ phủ định: ở XNLI, 42% câu contradiction có từ phủ định, gấp khoảng 2,5 lần entailment, còn ở ViANLI tín hiệu này gần như mất. Thứ ba là độ dài hypothesis: ở XNLI, neutral dài nhất, tuy chênh lệch chỉ một đến hai âm tiết, còn ở ViANLI test thì contradiction dài nhất. Như vậy, mô hình học trên XNLI dễ học các quy luật này, và chúng không còn đúng trên ViANLI.

### Slide 5 – Ví dụ về độ trùng từ
Đây là một mẫu thật trong ViANLI minh họa cho đặc trưng thứ nhất, độ trùng từ. Theo premise, người phụ nữ 33 tuổi là trường hợp tiếp xúc gần với bệnh nhân 4780, tức bà chủ quán bánh canh. Hypothesis dùng lại gần như toàn bộ từ ngữ của premise, nhưng gán sai vai, khiến bà chủ quán trở thành người tiếp xúc gần với chính mình. Vì vậy nhãn đúng là contradiction. Mô hình chỉ dựa vào độ trùng từ sẽ dự đoán entailment và sai.

### Slide 6 – Phân tích thủ công 50 mẫu
Nhóm cũng tự gán nhãn mù 50 mẫu, mỗi bộ 25 mẫu, rồi đối chiếu với nhãn gốc. Ở XNLI, hai người khớp nhãn gốc 17 và 16 trên 25 mẫu. Ở ViANLI, cả hai chỉ khớp 12 trên 25, tức 48%. Trong khi đó, mức đồng thuận giữa hai người ở hai bộ là như nhau, đều 16 trên 25, kappa khoảng 0,46 đến 0,47, mức trung bình. Ngay cả khi hai người cùng chọn một nhãn, ViANLI cũng chỉ khớp 9 trên 16 mẫu, còn XNLI là 13 trên 16. Như vậy ViANLI khó ngay cả với người đọc. Bên phải là các hiện tượng trong mẫu: XNLI có 13 mẫu lỗi dịch máy, còn ViANLI không có lỗi dịch nhưng nhiều lượng từ, kiến thức nền, số liệu và đảo vai hơn. Mẫu chỉ có 25 câu mỗi bộ nên đây là quan sát định tính.

### Slide 7 – Câu hỏi và kịch bản
Từ những quan sát trên dữ liệu, nhóm đặt ra ba câu hỏi nghiên cứu, mỗi câu ứng với một kịch bản huấn luyện. Diện tích vòng tròn là số cặp huấn luyện. Thứ nhất là khả năng tổng quát hóa: mô hình học từ XNLI dịch máy có áp dụng được cho tiếng Việt gốc và dữ liệu đối kháng hay không. Thứ hai là bản chất của điều mô hình học được: với 8.012 cặp ViANLI, mô hình thật sự suy luận hay chỉ khai thác quy luật bề mặt. Thứ ba là hiệu quả của học chuyển giao: huấn luyện trên XNLI rồi tinh chỉnh tiếp trên ViANLI có tốt hơn chỉ huấn luyện trên ViANLI hay không. Ngoài ra, kịch bản dùng sẵn đánh giá trực tiếp các mô hình có sẵn mà không huấn luyện thêm. Trong báo cáo, bốn kịch bản này ký hiệu S0 đến S3.

### Slide 8 – Các mô hình
Nhóm chạy các mô hình theo bậc từ đơn giản đến phức tạp. Đầu tiên là nhóm đặc trưng thủ công: nhãn đa số làm mức sàn, TF-IDF kết hợp Logistic Regression, và một mô hình chỉ đọc hypothesis. Tiếp theo là mạng nơron fastText và BiLSTM, rồi Transformer như PhoBERT, XLM-R, mDeBERTa, và cuối cùng là LLM Qwen2.5-7B dùng prompting. Trục ngang là số tham số theo thang log, tăng từ 0,21 triệu lên 7,6 tỷ.

### Slide 9 – Mô hình cổ điển
Với nhóm cổ điển, kết quả cho thấy độ chính xác chủ yếu đến từ đặc trưng bề mặt. Bên phải là mô hình chỉ đọc hypothesis, không hề đọc premise. Trên bộ tiếng Anh SNLI, Poliak và cộng sự cho thấy cách này đã đạt 69,0%. Nhóm em làm tương tự trên XNLI thì đạt 53,8%, cao hơn nhãn đa số khoảng 20 điểm, đúng với hiện tượng lộ nhãn đã nêu. Còn trên ViANLI chỉ đạt 31,7%, xấp xỉ mức ngẫu nhiên. Bên trái, TF-IDF học trên ViANLI đạt 45,1%, nhưng sang ViNLI chỉ còn 27,9%. Vậy đặc trưng bề mặt là không đủ, cần một mô hình đọc cả cặp câu. Phần này bạn Quân sẽ trình bày tiếp.

---

## PHẦN CỦA QUÂN

### Slide 10 – Mã hóa riêng hay đọc chung
Vâng, để đọc được cả cặp câu thì cách đưa hai câu vào mô hình rất quan trọng. Bên trái, với fastText và BiLSTM, mỗi câu được nén riêng thành một vector rồi mới ghép lại, nên hai câu chỉ gặp nhau khi đã bị nén, không so được từng từ. Bên phải, Transformer như PhoBERT ghép premise và hypothesis thành một chuỗi, nhờ self-attention mà mỗi từ của hypothesis nhìn được từng từ của premise. Đây là lý do chính khiến Transformer vượt trội.

### Slide 11 – Kết quả học XNLI
Đây là kết quả khi huấn luyện trên XNLI, đường xanh đậm là PhoBERT. PhoBERT đạt 76,6% trên XNLI và vẫn giữ 71,2% trên ViNLI, nghĩa là học từ câu dịch máy vẫn dùng được cho tiếng Việt gốc. Nhưng sang ViANLI, tất cả mô hình trên hình đều thấp hơn mức ngẫu nhiên 33,3%, PhoBERT chỉ còn 28%. Thấp hơn cả đoán ngẫu nhiên nghĩa là mô hình không chỉ thiếu kiến thức, mà học quy luật "trùng nhiều từ thì là entailment", còn ViANLI được thiết kế để phá đúng quy luật đó.

### Slide 12 – Kết quả học ViANLI
Khi huấn luyện trực tiếp trên ViANLI, độ chính xác chỉ nằm trong khoảng 31,7 đến 48,5%. Cao nhất trong các mô hình đơn là mDeBERTa với 47,7%. Trong các mô hình nhóm tự huấn luyện, PhoBERT giữ được 54,4% trên ViNLI. Ngược lại, XLM-R chỉ còn 30,4% trên ViNLI vì mất ổn định ở nhãn contradiction. Với 8.012 cặp, mô hình vẫn chủ yếu học quy luật bề mặt.

### Slide 13 – Kết quả chuyển giao
Trên hình này, trục ngang là điểm ViANLI, trục dọc là điểm ViNLI. Khi chuyển từ chỉ học ViANLI sang học chuyển giao, cả hai mũi tên đi gần như thẳng đứng. PhoBERT tăng từ 54,4 lên 69,9% trên ViNLI, XLM-R từ 30,4 lên 63,4%. Theo chiều ngang, điểm ViANLI gần như không đổi, cả hai chỉ tăng 0,2 điểm. Tức là học chuyển giao không làm tăng điểm đối kháng, nhưng giúp mô hình giữ lại kiến thức chung.

### Slide 14 – So sánh tổng hợp
Tổng hợp lại, mDeBERTa dẫn đầu trên ViANLI với 47,7%. Mô hình này đã được học NLI trên lượng lớn dữ liệu đa ngôn ngữ, có cả dữ liệu đối kháng. Qwen2.5-7B few-shot cao nhất trên ViNLI với 72,7%. Kết quả PhoBERT khi học ViANLI là 44,4%, khớp với số 44,3% trong bài báo gốc, cho thấy cách cài đặt của nhóm đáng tin cậy.

### Slide 15 – Chi phí tính toán
Mô hình càng lớn thì càng chậm. Với 1.000 cặp câu, PhoBERT cần 1,8 giây, còn Qwen2.5-7B cần 262 giây, tức hơn 4 vòng đồng hồ và chậm hơn khoảng 145 lần. Bù lại, trên ViNLI Qwen đạt 72,7% so với 54,4% của PhoBERT học ViANLI. Còn trên ViANLI, 45,9 và 44,4% thì chưa đủ cơ sở thống kê để kết luận mô hình nào tốt hơn. Vì vậy chọn mô hình phải tính cả chi phí, không chỉ độ chính xác.

### Slide 16 – PoE
Vì mô hình hay học quy luật bề mặt, nhóm thử khử thiên lệch bằng Product of Experts. Khi huấn luyện, PhoBERT chạy song song với một mô hình thiên lệch chỉ nhìn 5 đặc trưng bề mặt, rồi kết hợp hai bên để tính loss. Mô hình thiên lệch đã nắm phần dễ, nên PhoBERT tập trung vào phần còn lại. Khi dự đoán thì chỉ dùng PhoBERT. Kết quả khi học XNLI: ViANLI tăng từ 28 lên 32,8%, có ý nghĩa thống kê, trong khi XNLI và ViNLI gần như không giảm. Con số này vẫn quanh mức ngẫu nhiên, nên PoE mới giảm được thiên lệch chứ chưa giải được bài toán. Khi chuyển giao thì ViNLI tăng lên 72,3% nhưng ViANLI giảm nhẹ còn 43,1%.

### Slide 17 – Phân tích lỗi
Mỗi chấm ở đây là một câu trong 1.000 câu test của ViANLI. 33 chấm vàng là những câu mà mọi mô hình đều dự đoán sai, ở mọi kịch bản và mọi lần chạy. Trong đó 32 câu mang nhãn contradiction, nhiều câu chỉ thay đổi hoặc thêm một chi tiết so với premise. Bên phải là ba kiểu lỗi của PhoBERT. Đảo vai: người nhận tim là chàng trai ngụ Đồng Nai, chứ không phải Đồng Nai. Kiến thức nền: "nuôi con tu hú" là thành ngữ nhưng bị hiểu theo nghĩa đen. Tính toán số: Chelsea kiểm soát 37% bóng thì mô hình phải suy ra Real kiểm soát 63%.

### Slide 18 – Kết luận
Trả lời ba câu hỏi: thứ nhất, học trên XNLI dùng được cho ViNLI với 71,2%, nhưng không dùng được cho ViANLI, chỉ 21,4 đến 28%. Thứ hai, với dữ liệu đối kháng ít, mô hình chỉ đạt 37 đến 48% và chủ yếu dựa vào quy luật bề mặt. Thứ ba, học chuyển giao không tăng điểm ViANLI nhưng giữ được ViNLI và ổn định hơn. Ngoài ra, PhoBERT bằng hoặc hơn XLM-R ở mọi kịch bản dù chỉ có khoảng một nửa số tham số.

### Slide 19 – Hạn chế và hướng phát triển
Đồ án còn một số hạn chế: chỉ dùng 100.000 cặp XNLI; mỗi mô hình chạy 3 seed trên 1.000 mẫu ViANLI nên chênh lệch dưới 3 điểm chưa kết luận được; và 95,6% premise test của ViANLI có trong train do bộ dữ liệu chia theo cặp câu, cần lưu ý khi đọc kết quả. Hướng tiếp theo là khử thiên lệch mạnh hơn, tăng dữ liệu đối kháng tiếng Việt, và tinh chỉnh LLM bằng LoRA.

### Slide 20 – Hỏi & Đáp
Phần trình bày của nhóm em đến đây là hết. Mô hình đơn tốt nhất trên ViANLI là mDeBERTa với 47,7%, cho thấy dữ liệu đối kháng tiếng Việt vẫn còn rất khó. Em cảm ơn thầy và các bạn đã lắng nghe, nhóm em sẵn sàng nhận câu hỏi ạ.

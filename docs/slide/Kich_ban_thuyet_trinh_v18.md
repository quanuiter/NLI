# Kịch bản thuyết trình – NLI tiếng Việt (CS221), bản v18

Quang: slide 1–7 · Quân: slide 8–15.

### Slide 1 – Tiêu đề (Quang)
Em chào thầy và các bạn. Nhóm em gồm em là Trương Thanh Quang và bạn Ngô Nhật Quân. Đề tài của nhóm là suy luận ngôn ngữ tự nhiên tiếng Việt.

### Slide 2 – Bài toán NLI (Quang)
Bài toán nhận vào một cặp câu gồm premise và hypothesis, rồi xác định quan hệ giữa chúng. Entailment là premise đúng thì hypothesis cũng đúng, contradiction là hai câu không thể cùng đúng, còn neutral là chưa đủ thông tin để kết luận. Thách thức là mô hình phải hiểu quan hệ giữa hai câu, chứ không chỉ so từ giống nhau.

### Slide 3 – Ba bộ dữ liệu (Quang)
Ba bộ dữ liệu được chọn vì khác nhau về quy mô và nguồn gốc. XNLI có quy mô lớn nhất nhưng tập huấn luyện được dịch máy. ViANLI là bộ chính, với 8.012 cặp huấn luyện do người viết có chủ đích để mô hình dự đoán sai, gọi là dữ liệu đối kháng. ViNLI là văn bản tiếng Việt gốc, chỉ dùng để kiểm tra.

### Slide 4 – Phân tích dữ liệu: ba đặc trưng bề mặt (Quang)
Nhóm kiểm tra xem nhãn có bị lộ qua đặc trưng bề mặt hay không. Rõ nhất là độ trùng từ: ở XNLI, entailment trùng từ nhiều nhất với 32,5%, còn ở ViANLI lại thấp nhất với 21,4%. Từ phủ định cũng vậy, báo hiệu contradiction ở XNLI nhưng gần như mất tác dụng trên ViANLI. Vì vậy, mô hình học quy luật này từ XNLI sẽ dễ sai trên ViANLI.

### Slide 5 – Phân tích thủ công 50 mẫu (Quang)
Nhóm phân tích thủ công 50 mẫu, hai thành viên gán nhãn độc lập mà không biết nhãn gốc. Trên XNLI, hai người khớp 17 và 16 trên 25 mẫu; trên ViANLI cả hai chỉ khớp 12 mẫu, tức 48%. XNLI có 13 mẫu bị lỗi dịch, còn ViANLI khó ở lượng từ, kiến thức nền và đảo vai.

### Slide 6 – Các mô hình (Quang)
Nhóm chọn PhoBERT làm mô hình chính vì được tiền huấn luyện riêng cho tiếng Việt và chưa học NLI trước, nên thấy rõ tác động của từng bước. Các mô hình còn lại để đối chứng: TF-IDF dùng đặc trưng thủ công, fastText và BiLSTM mã hóa riêng từng câu, XLM-R và mDeBERTa đọc cả cặp câu như PhoBERT, còn Qwen là mô hình ngôn ngữ lớn.

### Slide 7 – Phương pháp chính (Quang)
Phương pháp chính của nhóm là PhoBERT kết hợp hai kỹ thuật. Thứ nhất là học chuyển giao: PhoBERT học 100.000 cặp XNLI trước, rồi tinh chỉnh tiếp trên 8.012 cặp ViANLI. Thứ hai là khử thiên lệch bằng Product of Experts: khi huấn luyện, PhoBERT được ghép với một mô hình chỉ thấy 5 đặc trưng bề mặt. Câu nào đặc trưng bề mặt đoán sai thì loss tăng, buộc PhoBERT phải đọc nội dung. Khi dự đoán thì chỉ dùng PhoBERT.

### Slide 8 – Ví dụ qua từng bước (Quân)
Em xin minh họa bằng một cặp câu thật. Tim Cook nói “10 năm nữa ư, chắc là không”, còn hypothesis nói việc đó sẽ diễn ra sau 10 năm, nên nhãn đúng là contradiction. TF-IDF đoán sai vì không biết chữ “không” phủ định điều gì. PhoBERT đọc hai câu cùng lúc: mới học XNLI thì đúng một trên ba lần chạy, thêm PoE đúng hai lần, tinh chỉnh tiếp trên ViANLI thì đúng cả ba.

### Slide 9 – Cài đặt thử nghiệm (Quân)
Về cài đặt, nhóm chạy trên Google Colab với GPU T4. Khi học XNLI, PhoBERT dùng batch 32 và 3 epoch; khi học ViANLI dùng tốc độ học nhỏ hơn, batch 16 và 7 epoch. Siêu tham số chỉ chọn trên tập dev, tập test chỉ để báo cáo. Mỗi mô hình nơron chạy ba seed rồi lấy trung bình, đo bằng accuracy và macro F1.

### Slide 10 – Kết quả chung (Quân)
Đây là kết quả chung. mDeBERTa cao nhất trên ViANLI với 47,7%, Qwen cao nhất trên ViNLI với 72,7%; cả hai đều dùng tri thức có sẵn từ bên ngoài. Trên ViANLI, không mô hình nào đạt 50%. PhoBERT của nhóm đạt 44,4%, gần trùng với 44,3% trong bài báo ViANLI, nên quy trình cài đặt đáng tin cậy.

### Slide 11 – Kết quả của phương pháp chính (Quân)
Đây là kết quả của phương pháp chính theo từng bước. So với chỉ học ViANLI, chuyển giao nâng ViNLI từ 54,4 lên 69,9%, còn ViANLI gần như không đổi. PoE khi học XNLI nâng ViANLI từ 28,0 lên 32,8%, có ý nghĩa thống kê nhưng vẫn dưới mức ngẫu nhiên. Kết hợp cả hai thì ViNLI đạt 72,3%. Như vậy, phương pháp giúp tổng quát hóa tốt hơn, nhưng chưa giải quyết được dữ liệu đối kháng.

### Slide 12 – Mẫu đúng và mẫu sai (Quân)
Nhóm diễn giải 20 mẫu, ở đây là bốn mẫu tiêu biểu. Bên trái là hai mẫu đúng: PhoBERT hiểu “đứa con thứ nhất, chạy bằng pin” là mẫu xe điện đầu tiên, và hiểu chữ “chỉ” loại trừ camera trên tên lửa. Bên phải là hai mẫu sai: thành ngữ “nuôi con tu hú” cần kiến thức nền, còn câu về Chelsea cần lấy 100 trừ 37 ra 63. Toàn tập có 33 câu mà mọi mô hình đều sai.

### Slide 13 – Điểm tốt và điểm xấu (Quân)
Mỗi mô hình có điểm tốt và điểm xấu riêng. TF-IDF nhanh, dễ giải thích nhưng dựa vào đặc trưng bề mặt. Phương pháp chính giữ được ViNLI ở 72,3% và dự đoán nhanh, nhưng chưa cải thiện được ViANLI. mDeBERTa cao nhất trên ViANLI, đổi lại cần 2,7 triệu cặp NLI có sẵn. Qwen không cần huấn luyện nhưng chậm hơn PhoBERT khoảng 145 lần.

### Slide 14 – Kết luận (Quân)
Tổng kết lại, mô hình học từ dữ liệu dịch máy tổng quát hóa tốt sang tiếng Việt gốc, nhưng không tốt trên dữ liệu đối kháng. Khi học ViANLI, mô hình chủ yếu khai thác đặc trưng bề mặt. Học chuyển giao giữ được ViNLI nhưng không tăng ViANLI. Hạn chế là nhóm mới dùng một phần tư XNLI và tập kiểm tra ViANLI chỉ có 1.000 câu. Hướng tiếp theo là khử thiên lệch mạnh hơn và mở rộng dữ liệu đối kháng.

### Slide 15 – Hỏi và đáp (Quân)
Phần trình bày của nhóm em đến đây là hết. Em cảm ơn thầy và các bạn đã lắng nghe. Nhóm em rất mong nhận được câu hỏi và góp ý ạ.

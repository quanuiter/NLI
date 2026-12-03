<div align="center">

**ĐẠI HỌC QUỐC GIA THÀNH PHỐ HỒ CHÍ MINH**<br>
**TRƯỜNG ĐẠI HỌC CÔNG NGHỆ THÔNG TIN**

# SUY LUẬN NGÔN NGỮ TỰ NHIÊN TIẾNG VIỆT TRÊN XNLI-vi VÀ ViANLI

**Đồ án môn học Xử lý ngôn ngữ tự nhiên – CS221**

Giảng viên hướng dẫn: TS. Nguyễn Trọng Chỉnh

Nhóm sinh viên thực hiện:<br>
Ngô Nhật Quân – 23521258<br>
Trương Thanh Quang – 23521295

TP. Hồ Chí Minh, năm 2026

</div>

---

## Mục lục

- [Bảng phân công](#bảng-phân-công)
- [1. Giới thiệu bài toán](#1-giới-thiệu-bài-toán)
  - [1.1. Bài toán suy luận ngôn ngữ tự nhiên](#11-bài-toán-suy-luận-ngôn-ngữ-tự-nhiên)
  - [1.2. Ứng dụng](#12-ứng-dụng)
  - [1.3. Thách thức](#13-thách-thức)
  - [1.4. Công trình liên quan](#14-công-trình-liên-quan)
  - [1.5. Mục tiêu và câu hỏi nghiên cứu](#15-mục-tiêu-và-câu-hỏi-nghiên-cứu)
- [2. Ngữ liệu](#2-ngữ-liệu)
  - [2.1. Các bộ dữ liệu sử dụng](#21-các-bộ-dữ-liệu-sử-dụng)
  - [2.2. Tiền xử lý và kiểm tra chất lượng dữ liệu](#22-tiền-xử-lý-và-kiểm-tra-chất-lượng-dữ-liệu)
  - [2.3. Thống kê mô tả](#23-thống-kê-mô-tả)
  - [2.4. Phân tích thủ công 50 mẫu](#24-phân-tích-thủ-công-50-mẫu)
- [3. Phương pháp](#3-phương-pháp)
  - [3.1. Kiến thức nền](#31-kiến-thức-nền)
  - [3.2. Các mô hình M0–M7](#32-các-mô-hình-m0m7)
  - [3.3. Các kịch bản thí nghiệm S1–S3](#33-các-kịch-bản-thí-nghiệm-s1s3)
  - [3.4. Phương pháp đánh giá](#34-phương-pháp-đánh-giá)
- [4. Cài đặt và đánh giá](#4-cài-đặt-và-đánh-giá)
  - [4.1. Môi trường thực nghiệm](#41-môi-trường-thực-nghiệm)
  - [4.2. Dữ liệu và kịch bản](#42-dữ-liệu-và-kịch-bản)
  - [4.3. Độ đo và kiểm định thống kê](#43-độ-đo-và-kiểm-định-thống-kê)
  - [4.4. Siêu tham số và cách chọn](#44-siêu-tham-số-và-cách-chọn)
  - [4.5. Kết quả chính](#45-kết-quả-chính)
  - [4.6. So sánh với số liệu công bố](#46-so-sánh-với-số-liệu-công-bố)
  - [4.7. Chi phí tính toán](#47-chi-phí-tính-toán)
- [5. Nhận xét kết quả](#5-nhận-xét-kết-quả)
  - [5.1. So sánh tổng hợp các mô hình](#51-so-sánh-tổng-hợp-các-mô-hình)
  - [5.2. So sánh với số liệu công bố](#52-so-sánh-với-số-liệu-công-bố)
  - [5.3. Trả lời các câu hỏi nghiên cứu](#53-trả-lời-các-câu-hỏi-nghiên-cứu)
  - [5.4. Diễn giải các mẫu dự đoán đúng và sai](#54-diễn-giải-các-mẫu-dự-đoán-đúng-và-sai)
  - [5.5. Thử cải thiện kết quả](#55-thử-cải-thiện-kết-quả)
  - [5.6. Hạn chế và hướng phát triển](#56-hạn-chế-và-hướng-phát-triển)
- [Kết luận](#kết-luận)
- [Tài liệu tham khảo](#tài-liệu-tham-khảo)
- [Phụ lục A. Tổ chức mã nguồn và tái lập kết quả](#phụ-lục-a-tổ-chức-mã-nguồn-và-tái-lập-kết-quả)

---

## Bảng phân công

**Bảng 0.1.** *Phân công công việc* 

| Hạng mục | Trương Thanh Quang (A) | Ngô Nhật Quân (B) |
|---|---|---|
| Dữ liệu | Thống kê mô tả (EDA), kiểm tra chất lượng dữ liệu | Khung code chung, tải và chuẩn hóa dữ liệu, tách từ, thêm ViNLI |
| Phân tích thủ công 50 mẫu | Phân tích 25 mẫu ViANLI; gán nhãn độc lập mẫu XNLI | Phân tích 25 mẫu XNLI; gán nhãn độc lập mẫu ViANLI; bộ thẻ hiện tượng |
| Mô hình | M0, M1, M1-h, ablation M1; chạy nhiều seed M2, M3; chạy M6, M7 | M2, M3, M4 PhoBERT, M5 XLM-R; code M6, M7; ensemble |
| Thí nghiệm bổ sung | Chạy khử thiên lệch PhoBERT S1 và PhoBERT S1 thêm seed (W7-01) | Cài đặt khử thiên lệch; chạy thêm seed M2, M3, XLM-R (W7-02); khử thiên lệch kết hợp S3 (W7-04); kiểm định bootstrap, McNemar (W7-05) |
| Phân tích lỗi | So sánh M1-h với M1, phân tích mô hình cổ điển | Phân tích lỗi PhoBERT, XLM-R |
| Báo cáo | Mục 1, 2, 3, 5; ghép báo cáo | Mục 4; kiểm tra tái lập, đối chiếu số liệu |
| Slide và thuyết trình | Slide phần A (bài toán, dữ liệu, mô hình cổ điển) | Slide phần B (mô hình nơron, kết quả) |
| Làm chung | Họp lên kế hoạch, đọc bài báo, tính kappa, review chéo code và báo cáo, chốt số liệu, tập thuyết trình, nộp bài |  |

## 1. Giới thiệu bài toán

### 1.1. Bài toán suy luận ngôn ngữ tự nhiên

Suy luận ngôn ngữ tự nhiên (Natural Language Inference – NLI) là bài toán xác định quan hệ ngữ nghĩa giữa hai câu. Đầu vào của bài toán là một cặp câu gồm câu tiền đề (premise) và câu giả thuyết (hypothesis). Đầu ra là một nhãn cho biết, dựa trên nội dung của premise, có thể kết luận gì về tính đúng sai của hypothesis.

Theo định nghĩa được dùng khi xây dựng bộ dữ liệu SNLI [1], nếu một người đọc coi premise là đúng thì quan hệ giữa hai câu thuộc một trong ba trường hợp. Kéo theo (entailment): hypothesis chắc chắn hoặc gần như chắc chắn đúng. Mâu thuẫn (contradiction): hypothesis chắc chắn sai, tức là hai câu không thể cùng đúng. Trung lập (neutral): thông tin trong premise không đủ để khẳng định hypothesis đúng hay sai.

Như vậy, NLI có thể phát biểu dưới dạng bài toán phân loại ba lớp: cần tìm một hàm f(premise, hypothesis) → {entailment, neutral, contradiction}. Bài toán này gần với phân loại văn bản ở chương 1 của môn học. Điểm khác là đối tượng cần phân loại không phải một văn bản riêng lẻ mà là một cặp câu, nên mô hình phải xét được mối liên hệ giữa hai câu chứ không chỉ nội dung của từng câu. Bảng 1.1 minh họa ba nhãn bằng các mẫu lấy từ tập huấn luyện của ViANLI.

**Bảng 1.1.** *Ví dụ ba nhãn NLI trong tập huấn luyện ViANLI*

| Nhãn | id | Premise  | Hypothesis  |
|---|---|---|---|
| entailment  | uit_Adver_1851_2_11_10  | Trái với trận đấu khó khăn ở vòng hai gặp Taylor Fritz, Novak Djokovic áp đảo Alejandro Davidovich Fokina cả trận.  | Novak Djokovic thắng Alejandro Davidovich Fokina một cách dễ dàng.  |
| neutral  | uit_Adver_1085_4_31_06  | Vài năm gần đây, Bezos tăng tốc bán cổ phiếu.  | Bezos giao dịch cổ phiếu một cách chóng mặt hơn các mã khác.  |
| contradiction  | uit_Adver_2540_5_21_13  | Báo chí vài năm trước từng đăng tin Zhang bỏ mức lương hàng triệu đôla mỗi năm để về làm thầy giáo cho một trường cao đẳng ở quê nhà.  | Zhang bỏ làm thầy giáo cho một trường cao đẳng để đi làm với mức lương hàng triệu đôla mỗi năm.  |

Ở mẫu thứ nhất, việc Djokovic "áp đảo cả trận" cho phép suy ra anh "thắng một cách dễ dàng", nên nhãn là entailment. Ở mẫu thứ hai, premise chỉ cho biết Bezos bán cổ phiếu nhanh hơn trước, không so sánh với các mã cổ phiếu khác, nên không xác định được hypothesis đúng hay sai (neutral). Ở mẫu thứ ba, hypothesis dùng gần như toàn bộ từ ngữ của premise nhưng đảo ngược thứ tự hai việc: Zhang bỏ lương cao để đi dạy chứ không phải bỏ dạy để đi làm lương cao, nên hai câu mâu thuẫn (contradiction). Mẫu này cũng cho thấy chỉ dựa vào mức độ trùng từ thì không đủ để giải bài toán NLI.

### 1.2. Ứng dụng

NLI được xem là một năng lực nền của hiểu ngôn ngữ, vì nhiều bài toán thực tế có thể quy về câu hỏi "từ văn bản này có suy ra được phát biểu kia hay không". Thứ nhất, trong hệ thống hỏi đáp (question answering), NLI giúp kiểm tra câu trả lời có thật sự được suy ra từ đoạn văn chứa thông tin hay không, thay vì chỉ trùng từ khóa với câu hỏi. Thứ hai, trong kiểm chứng thông tin (fact-checking), một phát biểu cần kiểm tra được đối chiếu với các bằng chứng thu thập được; nếu bằng chứng kéo theo phát biểu thì phát biểu được ủng hộ, còn nếu bằng chứng mâu thuẫn với phát biểu thì phát biểu bị bác bỏ. Thứ ba, NLI được dùng để kiểm tra mức độ trung thành của văn bản do mô hình sinh ra. Khi một mô hình ngôn ngữ lớn trả lời dựa trên tài liệu truy xuất được (Retrieval-Augmented Generation – RAG) hoặc khi tóm tắt văn bản, mỗi câu trong kết quả có thể được xem như một hypothesis và tài liệu gốc là premise; những câu không được tài liệu gốc kéo theo là dấu hiệu mô hình đã thêm thông tin không có cơ sở. Cuối cùng, NLI còn cho phép phân loại văn bản mà không cần dữ liệu gán nhãn cho từng lớp (zero-shot): mỗi nhãn được viết thành một hypothesis, chẳng hạn "Văn bản này nói về thể thao", và nhãn nào được dự đoán là entailment với xác suất cao nhất sẽ được chọn.

### 1.3. Thách thức

Mặc dù có thể phát biểu như một bài toán phân loại, NLI khó hơn nhiều so với phân loại văn bản thông thường vì những lý do sau.

Cần hiểu nghĩa thay vì so khớp từ. Hai câu có nhiều từ trùng nhau chưa chắc có quan hệ kéo theo. Ở mẫu thứ ba trong Bảng 1.1, hypothesis dùng lại gần như toàn bộ từ ngữ của premise nhưng đảo thứ tự hai hành động, khiến hai câu mâu thuẫn. Một mô hình chỉ dựa vào mức độ trùng từ sẽ dễ dự đoán sai những trường hợp như vậy.

Nhiều hiện tượng ngôn ngữ khó. Nhãn của một cặp câu có thể bị quyết định bởi một từ phủ định, một lượng từ như "hầu hết", "chỉ", một con số hay mốc thời gian, hoặc một đại từ cần xác định đang chỉ đối tượng nào trong premise. Ví dụ, với premise "Vài năm gần đây, Bezos tăng tốc bán cổ phiếu." và hypothesis "Gia tốc tuồn cổ phiếu ra ngoài không thể vượt qua ngưỡng 0." (ViANLI, tập train, uit_Adver_1085_4_21_06), mô hình phải hiểu cụm phủ định "không thể vượt qua ngưỡng 0" đồng nghĩa với việc không tăng tốc, mới kết luận được hai câu mâu thuẫn.

Cần kiến thức nền. Có những cặp câu không thể gán nhãn nếu chỉ dựa vào nội dung hai câu, mà cần hiểu biết bên ngoài, chẳng hạn phải biết "thành phố Cảng" là cách gọi khác của Hải Phòng.

Dấu vết của người gán nhãn (annotation artifacts). Khi tự viết hypothesis, người gán nhãn thường để lại những quy luật bề mặt, ví dụ hay dùng từ phủ định cho câu mâu thuẫn. Vì vậy, trên nhiều bộ dữ liệu, mô hình có thể đoán đúng nhãn mà chỉ cần nhìn hypothesis: trên SNLI, độ chính xác của cách làm này khoảng 69% ([2], Bảng 13), trong khi đoán ngẫu nhiên chỉ đạt khoảng 33%. Điều này có nghĩa là điểm số cao chưa chắc phản ánh khả năng suy luận thật sự.

Thách thức riêng của tiếng Việt. Dữ liệu NLI tiếng Việt gốc còn ít. Bộ XNLI tiếng Việt có tập huấn luyện được dịch máy từ tiếng Anh nên chứa nhiều câu dịch thiếu tự nhiên hoặc sai nghĩa: khi phân tích thủ công 25 mẫu XNLI, nhóm ghi nhận 13 mẫu có lỗi dịch. Bên cạnh đó, tiếng Việt viết theo âm tiết và một từ có thể gồm nhiều âm tiết (ví dụ "học sinh"), nên các mô hình như PhoBERT cần bước tách từ trước khi xử lý.

Dữ liệu đối kháng (adversarial data). ViANLI được xây dựng bằng cách để người gán nhãn viết những cặp câu khiến các mô hình mạnh dự đoán sai. Do đó, mô hình tốt nhất được công bố trong bài ViANLI chỉ đạt 47,3% độ chính xác trên tập test ([2], Bảng 10), trong khi các mô hình này đạt khoảng 65–83% trên bộ ViNLI [6]. Khoảng cách này cho thấy các mô hình hiện nay vẫn chưa thực sự vững trước những mẫu đối kháng được thiết kế nhằm thử thách tính bền vững của mô hình.

### 1.4. Công trình liên quan

Các bộ dữ liệu NLI. Bộ dữ liệu NLI quy mô lớn đầu tiên là SNLI [1], gồm khoảng 570 nghìn cặp câu tiếng Anh. Premise trong SNLI là chú thích mô tả ảnh, còn hypothesis do người gán nhãn tự viết cho từng nhãn. Vì SNLI chỉ có một thể loại văn bản, MultiNLI [3] được xây dựng theo cùng quy trình nhưng mở rộng sang nhiều thể loại khác nhau như hội thoại, tin tức hay tiểu thuyết, với khoảng 433 nghìn cặp câu. Từ MultiNLI, XNLI [4] mở rộng bài toán sang 15 ngôn ngữ, trong đó có tiếng Việt: tập phát triển và tập kiểm tra được người dịch thủ công, còn tập huấn luyện là bản dịch máy. Đây cũng là lý do XNLI tiếng Việt chứa nhiều lỗi dịch như đã nêu ở mục 1.3. Khi các mô hình đạt điểm rất cao trên những bộ dữ liệu này, ANLI [5] đề xuất cách thu thập dữ liệu đối kháng: người gán nhãn viết hypothesis sao cho một mô hình mạnh dự đoán sai, quá trình lặp lại qua nhiều vòng với mô hình ngày càng mạnh hơn. Với tiếng Việt, ViNLI [6] là bộ dữ liệu NLI được xây dựng trực tiếp từ các bài báo tiếng Việt, gồm khoảng 30 nghìn cặp câu, còn ViANLI [2] áp dụng phương pháp của ANLI để tạo bộ dữ liệu đối kháng đầu tiên cho tiếng Việt.

Các hướng tiếp cận mô hình. Những nghiên cứu ban đầu dùng bộ phân loại với các đặc trưng được thiết kế thủ công, chẳng hạn mức độ trùng từ giữa hai câu, sự xuất hiện của từ phủ định hay chênh lệch độ dài; chính bài SNLI [1] cũng dùng một mô hình như vậy làm mức cơ sở. Hướng tiếp theo là mã hóa từng câu thành một vector rồi so sánh hai vector. Tiêu biểu là InferSent [7], mã hóa câu bằng BiLSTM kết hợp max-pooling, sau đó ghép hai vector u, v thành [u, v, |u − v|, u * v] để đưa vào bộ phân loại. Hiện nay, cách tiếp cận phổ biến nhất là tinh chỉnh các mô hình Transformer đã được tiền huấn luyện trên lượng lớn văn bản, đưa cả hai câu vào cùng một chuỗi đầu vào để mô hình xét được mối liên hệ giữa từng từ của hai câu. Với tiếng Việt, PhoBERT [8] là mô hình đơn ngữ được tiền huấn luyện trên dữ liệu tiếng Việt đã tách từ, còn XLM-R [9] là mô hình đa ngữ được tiền huấn luyện đồng thời trên khoảng 100 ngôn ngữ.

Hiện tượng lộ nhãn qua hypothesis. Poliak và cộng sự [10] cùng Gururangan và cộng sự [11] chỉ ra rằng trên SNLI và MultiNLI, một mô hình chỉ nhìn hypothesis mà không cần premise vẫn đạt độ chính xác cao hơn hẳn mức ngẫu nhiên. Nguyên nhân là người gán nhãn để lại các dấu vết có quy luật khi viết hypothesis, ví dụ hay dùng từ phủ định cho câu mâu thuẫn hoặc thêm chi tiết mới cho câu trung lập. Phát hiện này cho thấy cần kiểm tra xem mô hình có thật sự suy luận hay chỉ học các dấu vết đó, và cũng là một động lực để xây dựng các bộ dữ liệu đối kháng như ANLI và ViANLI.

Vị trí của đồ án. Đồ án kế thừa các hướng trên theo bốn cách. Thứ nhất, các mô hình M1, M2, M3 và M4, M5 lần lượt đại diện cho ba hướng tiếp cận: đặc trưng thủ công, mã hóa câu theo kiểu InferSent và Transformer tiền huấn luyện, giúp so sánh chúng trên cùng dữ liệu tiếng Việt. Thứ hai, mô hình M1-h áp dụng ý tưởng của Poliak và Gururangan để kiểm tra mức độ lộ nhãn trên XNLI tiếng Việt và ViANLI. Thứ ba, khác với bài ViANLI vốn chủ yếu báo cáo kết quả của các mô hình Transformer, đồ án so sánh thêm các mô hình cổ điển, đánh giá chéo giữa dữ liệu dịch máy, dữ liệu tiếng Việt gốc và dữ liệu đối kháng, đồng thời phân tích thủ công các mẫu dữ liệu để giải thích kết quả. Thứ tư, đồ án thử thêm hai hướng chưa có trong bài ViANLI là dùng mô hình đã học NLI từ trước (M6) và dùng mô hình ngôn ngữ lớn với câu lệnh (M7). 

### 1.5. Mục tiêu và câu hỏi nghiên cứu

Mục tiêu của đồ án là xây dựng và so sánh một loạt mô hình NLI cho tiếng Việt, đi từ đơn giản đến phức tạp, để thấy rõ mỗi cách biểu diễn cặp câu mang lại lợi ích gì. Các mô hình gồm: mô hình luôn dự đoán nhãn phổ biến nhất (M0) làm mức sàn; mô hình phân loại dùng đặc trưng TF-IDF kết hợp Naive Bayes hoặc Logistic Regression (M1) và biến thể chỉ dùng hypothesis (M1-h); mô hình dùng trung bình vector từ kết hợp mạng truyền thẳng (M2); mô hình BiLSTM (M3); và hai mô hình Transformer đã tiền huấn luyện là PhoBERT (M4) và XLM-R (M5). Ngoài ra, để thử cải thiện kết quả trên dữ liệu đối kháng, nhóm thử nghiệm thêm hai mô hình: mDeBERTa đã được học NLI trên lượng lớn dữ liệu đa ngữ (M6) và mô hình ngôn ngữ lớn Qwen2.5-7B dùng câu lệnh mà không huấn luyện (M7). Các mô hình được huấn luyện trên hai bộ dữ liệu là XNLI tiếng Việt (lấy mẫu 100.000 cặp câu) và ViANLI, rồi được đánh giá trên ba tập kiểm tra là XNLI, ViANLI và ViNLI.

Đồ án tập trung trả lời ba câu hỏi nghiên cứu, mỗi câu gắn với một kịch bản thí nghiệm được trình bày ở mục 3:

- CH1 (kịch bản S1): Mô hình được huấn luyện trên dữ liệu dịch máy (XNLI tiếng Việt) có hoạt động tốt trên dữ liệu tiếng Việt gốc (ViNLI) và dữ liệu đối kháng (ViANLI) hay không?

- CH2 (kịch bản S2): Khi chỉ có một lượng nhỏ dữ liệu đối kháng (8.012 cặp câu trong tập huấn luyện ViANLI), các mô hình đạt được đến mức nào? Mô hình thật sự suy luận hay chỉ học các quy luật bề mặt? Câu hỏi này được kiểm tra thêm bằng cách so sánh M1 với M1-h.

- CH3 (kịch bản S3): Huấn luyện trên XNLI tiếng Việt rồi tiếp tục huấn luyện trên ViANLI (học chuyển tiếp – transfer learning) có tốt hơn chỉ huấn luyện trên ViANLI hay không? Mô hình đơn ngữ PhoBERT và mô hình đa ngữ XLM-R khác nhau thế nào?

Phần còn lại của báo cáo được tổ chức như sau. Mục 2 trình bày các bộ dữ liệu, kết quả thống kê mô tả và phân tích thủ công 50 mẫu. Mục 3 trình bày cơ sở lý thuyết, các mô hình và các kịch bản thí nghiệm. Mục 4 mô tả cài đặt và báo cáo kết quả đánh giá. Mục 5 nhận xét kết quả, phân tích các mẫu dự đoán đúng và sai, đồng thời trả lời ba câu hỏi nghiên cứu.

## 2. Ngữ liệu

### 2.1. Các bộ dữ liệu sử dụng

Đồ án sử dụng ba bộ dữ liệu NLI tiếng Việt với vai trò khác nhau: XNLI tiếng Việt đại diện cho dữ liệu lớn nhưng được dịch máy, ViANLI là dữ liệu đối kháng viết trực tiếp bằng tiếng Việt và là bộ dữ liệu chính của đồ án, còn ViNLI chỉ được dùng để kiểm tra khả năng tổng quát hóa sang văn bản tiếng Việt gốc không đối kháng. Bảng 2.1 tóm tắt thông tin của ba bộ dữ liệu.

XNLI tiếng Việt. XNLI [4] được xây dựng bằng cách dịch bộ MultiNLI [3] sang nhiều ngôn ngữ. Với tiếng Việt, tập huấn luyện gồm 392.702 cặp câu được dịch máy, còn tập phát triển (2.490 cặp) và tập kiểm tra (5.010 cặp) do người dịch thủ công. Bộ dữ liệu được phát hành theo giấy phép CC BY-NC 4.0. Do giới hạn GPU trên Google Colab, nhóm chỉ sử dụng 100.000 cặp câu của tập huấn luyện, được lấy mẫu ngẫu nhiên phân tầng theo nhãn với seed 42, nhờ đó tỉ lệ ba nhãn được giữ nguyên như bộ gốc.

ViANLI. ViANLI [2] là bộ dữ liệu chính, được dùng trong cả ba kịch bản thí nghiệm. Premise được lấy từ các bài báo trên VnExpress thuộc 13 chủ đề. Người gán nhãn viết hypothesis qua nhiều vòng sao cho mô hình dự đoán sai, tức là dữ liệu mang tính đối kháng. Bộ dữ liệu gồm 8.012 cặp câu huấn luyện, 1.000 cặp phát triển và 1.000 cặp kiểm tra. Về giấy phép, phần mô tả trên Hugging Face ghi CC BY-NC-SA 4.0 trong khi phần metadata ghi MIT; nhóm tuân theo điều khoản chặt hơn, tức chỉ sử dụng cho mục đích phi thương mại.

ViNLI. ViNLI [6] là bộ dữ liệu NLI được xây dựng trực tiếp từ văn bản tiếng Việt và không mang tính đối kháng. Nhóm sử dụng bản đăng lại trên Hugging Face (presencesw/vinli_4_label), chỉ lấy tập kiểm tra và loại bỏ 727 mẫu có nhãn other để đưa về ba nhãn giống hai bộ còn lại, còn lại 2.264 cặp câu. Bộ dữ liệu chỉ được phép dùng cho mục đích nghiên cứu. ViNLI không được dùng để huấn luyện mà chỉ dùng để đánh giá xem mô hình có tổng quát hóa được sang văn bản tiếng Việt gốc hay không. Nhóm đã kiểm tra trùng lặp giữa ViNLI và ViANLI và không tìm thấy cặp câu nào trùng.

**Bảng 2.1.** *Thông tin ba bộ dữ liệu * 

| Bộ dữ liệu  | Train  | Dev  | Test  | Tỉ lệ E / N / C  | Nguồn văn bản  | Giấy phép  |
|---|---|---|---|---|---|---|
| XNLI tiếng Việt  | 100.000 (từ 392.702)  | 2.490  | 5.010  | 33,3 / 33,3 / 33,3 (cân bằng ở mọi tập)  | MultiNLI dịch sang tiếng Việt  | CC BY-NC 4.0  |
| ViANLI  | 8.012  | 1.000  | 1.000  | Train: 32,6 / 36,5 / 30,9 · Test: 33,4 / 33,3 / 33,3  | VnExpress, 13 chủ đề  | CC BY-NC-SA 4.0 / MIT  |
| ViNLI  | – | – | 2.264  | Test: 33,1 / 34,3 / 32,6  | Văn bản tiếng Việt gốc  | Chỉ dùng cho nghiên cứu  |

Ba kịch bản thí nghiệm sử dụng các bộ dữ liệu trên được tóm tắt ở Bảng 2.2. 

**Bảng 2.2.** *Các kịch bản thí nghiệm* 

| Kịch bản  | Dữ liệu huấn luyện  | Tập kiểm tra  | Mục đích  |
|---|---|---|---|
| S1  | XNLI tiếng Việt (100.000 cặp)  | XNLI, ViANLI, ViNLI  | Mô hình học trên dữ liệu dịch máy có dùng tốt trên dữ liệu tiếng Việt gốc và dữ liệu đối kháng không  |
| S2 | ViANLI  | ViANLI, ViNLI  | Hiệu năng khi chỉ có ít dữ liệu đối kháng  |
| S3  | XNLI tiếng Việt, sau đó ViANLI  | ViANLI, ViNLI  | Học chuyển tiếp từ bộ lớn sang bộ nhỏ có giúp ích không  |

### 2.2. Tiền xử lý và kiểm tra chất lượng dữ liệu

Trước khi đưa vào mô hình, cả ba bộ dữ liệu được xử lý bằng cùng một quy trình tiền xử lý để mọi mô hình dùng chung một phiên bản dữ liệu. Các bước gồm: (1) chuẩn hóa Unicode về dạng NFC, vì cùng một chữ có dấu trong tiếng Việt có thể được mã hóa theo hai cách khác nhau, khiến hai từ giống hệt nhau bị coi là khác nhau; (2) giải mã các ký tự HTML như " thành dấu ngoặc kép; (3) bỏ khoảng trắng thừa; (4) bỏ khoảng trắng đứng trước dấu câu. Bước cuối cần thiết vì khoảng 91% câu trong tập huấn luyện XNLI có dạng "từ ." (dấu câu tách rời khỏi từ), trong khi tập phát triển và tập kiểm tra gần như không có, nên nếu không xử lý thì dữ liệu huấn luyện và kiểm tra khác nhau về hình thức. Riêng với PhoBERT, câu còn được tách từ bằng VnCoreNLP, vì mô hình này được tiền huấn luyện trên văn bản đã tách từ.

Nhóm cũng kiểm tra chất lượng dữ liệu, gồm các cặp câu trùng lặp, câu rỗng, lỗi mã hóa ký tự và trường hợp cùng một cặp câu xuất hiện ở cả tập huấn luyện lẫn tập kiểm tra. Kết quả và cách xử lý được tóm tắt ở Bảng 2.3.

**Bảng 2.3.** *Lỗi dữ liệu và cách xử lý* 

| Loại lỗi  | Số lượng  | Cách xử lý  |
|---|---|---|
| Dấu cách trước dấu câu (XNLI train)  | Khoảng 91% câu  | Chuẩn hóa ở bước tiền xử lý  |
| Chưa chuẩn hóa Unicode NFC (ViANLI)  | Khoảng 1,7% câu  | Chuẩn hóa về NFC  |
| Hai kiểu đặt dấu thanh (hóa / hoá)  | –  | Chuyển đổi khi tra word embedding  |
| uid của ViANLI chứa mã nhãn  | 100% dev/test  | Không dùng làm đặc trưng; bỏ khỏi file gán nhãn độc lập  |
| Câu rỗng hoàn toàn  | 0 | Không cần xử lý  |
| Câu rất ngắn (premise < 3 hoặc hypothesis < 2 âm tiết)  | 286 mẫu, đều ở XNLI train  | Giữ nguyên: phần lớn là câu hội thoại hợp lệ, chỉ chiếm 0,3%  |
| Ký tự lỗi mã hóa (�)  | 1 mẫu (XNLI train)  | Giữ nguyên: nằm trong tên riêng, không ảnh hưởng nhãn  |
| Cặp câu trùng lặp trong cùng một tập  | XNLI train: 19 cặp; ViANLI test: 1 cặp  | Giữ nguyên: dưới 0,04%  |
| Cặp câu trùng nhưng khác nhãn  | 15 cặp (XNLI train)  | Giữ nguyên, ghi nhận là nhiễu nhãn của bản dịch máy  |
| Cặp câu test xuất hiện trong train  | XNLI 0/5.010; ViANLI 2/1.000; ViNLI 0/2.264  | Giữ nguyên (0,2%), báo cáo minh bạch  |
| Premise test xuất hiện trong train  | XNLI 0; ViANLI 956/1.000; ViNLI 29/2.264  | Giữ nguyên, phân tích ở đoạn dưới  |

Trong quá trình kiểm tra, nhóm phát hiện hai đặc điểm của ViANLI cần lưu ý khi đánh giá. Thứ nhất, mã định danh uid của mỗi mẫu chứa mã nhãn mà người gán nhãn được yêu cầu tạo ra, và mã này trùng 100% với nhãn trên tập phát triển và tập kiểm tra. Vì vậy, nhóm không dùng uid làm đặc trưng và loại nó khỏi file dùng cho việc gán nhãn độc lập ở mục 2.4.

Thứ hai, cách chia tập của ViANLI có một lỗ hổng. Có 963/1.000 cặp câu của tập phát triển và 956/1.000 cặp câu của tập kiểm tra có premise đã xuất hiện trong tập huấn luyện. Tuy nhiên, chỉ 5,0% (tập phát triển) và 4,5% (tập kiểm tra) trong số đó mang nhãn trùng với một nhãn mà premise này từng có trong tập huấn luyện. Nguyên nhân là người gán nhãn viết nhiều hypothesis với các nhãn khác nhau cho cùng một premise, rồi các cặp câu được chia sao cho nhãn ở tập phát triển và tập kiểm tra là nhãn "còn lại". Hệ quả là một mô hình học thuộc quan hệ "premise → nhãn" sẽ dự đoán gần như ngược. Đây là lý do mô hình Naive Bayes ở kịch bản S2 chỉ đạt macro-F1 0,08–0,13 trên tập phát triển, thấp hơn cả việc luôn đoán một nhãn (0,17), và cũng giải thích vì sao bỏ đặc trưng TF-IDF của premise lại giúp M1 tốt hơn (mục 3). Ngược lại, một heuristic không cần đọc hypothesis là "đoán nhãn mà premise đó chưa từng có trong tập huấn luyện" đạt độ chính xác 96,3% trên 564 cặp câu kiểm tra chỉ còn đúng một nhãn chưa xuất hiện. Nhóm không sử dụng heuristic này. Đặc điểm trên được nêu như một hạn chế của bộ dữ liệu và sẽ được thảo luận lại ở mục 5.

### 2.3. Thống kê mô tả

Phân bố nhãn của các tập dữ liệu được trình bày ở Bảng 2.1. Tập huấn luyện, phát triển và kiểm tra của XNLI tiếng Việt, cùng tập phát triển và kiểm tra của ViANLI, gần như cân bằng tuyệt đối với khoảng 33,3% cho mỗi nhãn. Tập huấn luyện ViANLI hơi lệch về nhãn neutral (36,5%) và ít contradiction nhất (30,9%), còn tập kiểm tra ViNLI gần cân bằng (33,1% / 34,3% / 32,6%). Vì các tập kiểm tra gần như cân bằng, mô hình luôn đoán nhãn phổ biến nhất (M0) chỉ đạt độ chính xác khoảng 33–34% và macro-F1 khoảng 0,17, do hai nhãn không bao giờ được dự đoán có F1 bằng 0. Đây là lý do nhóm dùng macro-F1 bên cạnh độ chính xác để so sánh các mô hình. 

Về độ dài câu, premise của ba bộ dữ liệu dài tương đương nhau (trung bình 25–30 âm tiết), nhưng hypothesis khác nhau rõ rệt (Hình 2.1). Hypothesis của XNLI tiếng Việt ngắn nhất (trung bình 12,4–13,8 âm tiết), ViANLI dài hơn (16,8–17,5) và ViNLI dài nhất (20,1). Nguyên nhân có thể là ViANLI và ViNLI do người Việt viết trực tiếp, còn XNLI được dịch từ các câu tiếng Anh vốn ngắn. Ở hầu hết các tập, hypothesis mang nhãn neutral dài nhất, ví dụ ở tập huấn luyện XNLI là 14,7 âm tiết so với 13,7 (entailment) và 13,1 (contradiction). Điều này phù hợp với việc câu trung lập thường thêm thông tin mà premise không nhắc tới (thẻ SPEC ở mục 2.4). Riêng tập kiểm tra ViANLI, hypothesis mang nhãn contradiction lại dài nhất (18,0), cho thấy dữ liệu đối kháng đã làm yếu đi quy luật bề mặt này. 

![Phân bố độ dài hypothesis](../results/figures/eda_do_dai.png)
Hình 2.1. Phân bố độ dài hypothesis của ba bộ dữ liệu

Đặc điểm quan trọng nhất là độ trùng lặp từ giữa premise và hypothesis, được đo bằng hệ số Jaccard trên tập âm tiết (Hình 2.2). Ở XNLI tiếng Việt và ViNLI, các cặp entailment có độ trùng lặp cao nhất (32,5% ở tập huấn luyện XNLI và 30,9% ở ViNLI), tức hypothesis thường lặp lại nhiều từ của premise. ViANLI thì ngược lại: các cặp entailment có độ trùng lặp thấp nhất (21,4% ở tập kiểm tra), còn neutral và contradiction cao hơn hẳn (33,5% và 30,6%), vì người viết ViANLI chủ động tránh lặp lại từ của premise để mô hình không thể dựa vào độ trùng từ. Hệ quả là một mô hình học trên XNLI dễ học được quy luật "trùng nhiều từ thì là entailment", và quy luật này sẽ sai trên ViANLI. Mục 5 sẽ kiểm chứng nhận định này bằng kết quả của các mô hình. 

![Độ trùng lặp từ theo nhãn](../results/figures/eda_jaccard.png)
**Hình 2.2.** *Độ trùng lặp từ giữa premise và hypothesis theo nhãn* 

Cuối cùng, Hình 2.3 so sánh tỉ lệ hypothesis có từ phủ định ("không", "chưa", "chẳng", "chả"…) theo nhãn. Ở XNLI tiếng Việt, từ phủ định là dấu hiệu rất mạnh của nhãn contradiction: 42,0% câu contradiction ở tập huấn luyện (45,5% ở tập kiểm tra) có từ phủ định, gấp khoảng 2,5 lần entailment (17,0%) và neutral (18,7%). Đây chính là hiện tượng lộ nhãn qua hypothesis mà mô hình M1-h sẽ kiểm tra. ViNLI cũng có xu hướng này nhưng yếu hơn (30,7% so với 16,1% và 14,9%). Con số 30,7% cao hơn mức 22% câu mâu thuẫn được tạo bằng từ phủ định mà bài ViNLI [6] báo cáo, vì ở đây nhóm đếm mọi câu có từ phủ định, kể cả khi từ phủ định không quyết định nhãn. Ở ViANLI, tín hiệu này gần như biến mất (tập kiểm tra: 17,7% / 13,5% / 17,1%, entailment ngang contradiction), nên một mô hình dựa vào từ phủ định sẽ không hiệu quả trên dữ liệu đối kháng. 

![Tỉ lệ hypothesis có từ phủ định](../results/figures/eda_phu_dinh.png)
**Hình 2.3.** *Tỉ lệ hypothesis có từ phủ định theo nhãn* 

### 2.4. Phân tích thủ công 50 mẫu

Để hiểu rõ đặc điểm và độ khó của dữ liệu, nhóm phân tích thủ công 50 mẫu. Các mẫu được chọn ngẫu nhiên phân tầng từ tập huấn luyện, không lấy từ tập kiểm tra để không ảnh hưởng đến việc đánh giá mô hình: 25 mẫu từ XNLI tiếng Việt và 25 mẫu từ ViANLI, mỗi bộ chia đều cho ba nhãn, với seed cố định để có thể tái lập. Mỗi bộ do một tác giả phân tích chính và tác giả còn lại gán nhãn độc lập (phân công cụ thể ở Bảng 0.1). Quy trình gồm hai bước. Ở bước thứ nhất, mỗi người tự gán nhãn cho các mẫu khi chưa biết nhãn gốc, sau đó đo mức đồng thuận với nhãn gốc bằng hệ số Cohen's kappa. Ở bước thứ hai, người phân tích xem nhãn gốc, gắn từ một đến ba thẻ hiện tượng ngôn ngữ cho mỗi mẫu và giải thích vì sao mẫu có nhãn đó. Bộ 11 thẻ hiện tượng được trình bày ở Bảng 2.4.

**Bảng 2.4.** *Bộ thẻ hiện tượng ngôn ngữ* 

| Thẻ  | Tên  | Định nghĩa / dấu hiệu  |
|---|---|---|
| LEX  | Trùng từ vựng  | Hypothesis lặp lại phần lớn từ của premise (khoảng ≥ 80%)  |
| PARA  | Diễn đạt lại  | Cùng nghĩa nhưng khác từ hoặc cấu trúc  |
| ANT  | Từ trái nghĩa  | Một từ trong hypothesis trái nghĩa với một từ trong premise  |
| NEG  | Phủ định  | Từ phủ định (không, chưa, chẳng, chả…) ở một câu và quyết định nhãn  |
| NUM  | Số liệu / thời gian  | Phải so sánh hoặc tính số lượng, ngày giờ, khoảng thời gian  |
| QUANT  | Lượng từ  | tất cả, mọi, hầu hết, một số, chỉ, duy nhất… làm đổi nhãn  |
| ROLE  | Đảo vai / đổi thực thể  | Giữ nguyên từ nhưng đổi ai làm gì, hoặc thay người, nơi chốn  |
| COREF  | Đồng tham chiếu  | Phải hiểu "đây", "ông", "miếng đất này"… chỉ cùng đối tượng trong premise  |
| WORLD  | Kiến thức nền  | Cần hiểu biết ngoài hai câu để ra nhãn  |
| SPEC  | Thêm thông tin  | Hypothesis có chi tiết mà premise không nói tới, thường là neutral  |
| TRANS  | Lỗi dịch (chỉ XNLI)  | Câu dịch vô nghĩa hoặc sai nghĩa, ảnh hưởng đến việc gán nhãn  |

Bảng 2.5 cho thấy mức đồng thuận giữa nhãn do nhóm tự gán và nhãn gốc đều thấp ở cả hai bộ dữ liệu. Với XNLI, nhãn tự gán trùng với nhãn gốc ở 12/25 mẫu (48%), kappa 0,217. Với ViANLI, tỉ lệ này còn thấp hơn: 11/25 mẫu (44%), kappa 0,167. Kết quả này cho thấy cả hai bộ dữ liệu đều khó ngay cả với người đọc, và ViANLI khó hơn, phù hợp với cách xây dựng mang tính đối kháng của bộ này. 

**Bảng 2.5.** *Mức đồng thuận giữa nhãn tự gán và nhãn gốc* 

| Bộ dữ liệu  | Người gán  | Trùng nhãn gốc  | Cohen's kappa  | Mức đồng thuận  |
|---|---|---|---|---|
| XNLI tiếng Việt  | Quân  | 12/25 (48%)  | 0,217  | Thấp  |
| ViANLI  | Quang  | 11/25 (44%)  | 0,167  | Rất thấp  |

Mức đồng thuận này cần được diễn giải thận trọng. Thứ nhất, κ ở đây đo độ khớp giữa nhãn của một người với nhãn gốc trên 25 mẫu mỗi bộ, nên khoảng tin cậy của κ rất rộng. Theo thang của Landis và Koch [24], giá trị của ViANLI (0,167) ở mức rất thấp (slight), giá trị của XNLI (0,217) vừa chạm ngưỡng mức thấp (fair). Thứ hai, có ít nhất ba nguyên nhân có thể góp phần: (1) hai tác giả chỉ dựa trên định nghĩa ba nhãn của SNLI [1], không có bước thống nhất hướng dẫn gán nhãn hay gán thử trước, trong khi người gán nhãn của các bộ dữ liệu gốc được hướng dẫn chi tiết; (2) nhãn gốc có nhiễu: trên XNLI, 9 trong 13 trường hợp bất đồng có lỗi dịch, tức câu tiếng Việt không còn đủ căn cứ cho nhãn gốc; (3) khác biệt về mức độ chặt chẽ khi suy luận: trên ViANLI, tác giả gán nhãn thường không chấp nhận các suy luận dựa trên kiến thức phổ thông mà người xây dựng bộ dữ liệu coi là hiển nhiên. Để so sánh, SNLI báo cáo hệ số Fleiss κ khoảng 0,70 giữa các người gán nhãn đã được hướng dẫn [1]. Do cỡ mẫu nhỏ, phân tích 50 mẫu được xem là khảo sát định tính ban đầu (case study) nhằm định hướng phân tích lỗi ở mục 5, không nhằm ước lượng tỉ lệ các hiện tượng trên toàn bộ phân phối dữ liệu; các tỉ lệ như 13/25 mẫu có lỗi dịch chỉ mang tính minh họa.

Tần suất các thẻ hiện tượng được tổng hợp ở Bảng 2.6. Hai bộ dữ liệu có đặc điểm khác nhau rõ rệt. Ở XNLI, thẻ phổ biến nhất là TRANS (13/25 mẫu), tức hơn một nửa số mẫu có lỗi dịch, tiếp theo là SPEC (8) và PARA (7). Ở ViANLI, không có lỗi dịch nhưng các hiện tượng đòi hỏi suy luận xuất hiện nhiều hơn hẳn: QUANT (6), WORLD (5), NUM (4) và ROLE (4), trong khi NUM không xuất hiện ở XNLI và ROLE chỉ xuất hiện một lần. 

**Bảng 2.6.** *Tần suất thẻ hiện tượng theo bộ dữ liệu và theo nhãn gốc (50 mẫu)* 

| Thẻ  | ViANLI  | XNLI  | entailment  | neutral  | contradiction  |
|---|---|---|---|---|---|
| SPEC  | 7 | 8 | 0 | 13 | 2 |
| QUANT  | 6 | 4 | 1 | 5 | 4 |
| WORLD  | 5 | 2 | 5 | 0 | 2 |
| PARA  | 4 | 7 | 11 | 0 | 0 |
| NUM  | 4 | 0 | 2 | 0 | 2 |
| ROLE  | 4 | 1 | 0 | 0 | 5 |
| ANT  | 3 | 1 | 1 | 0 | 3 |
| NEG  | 1 | 5 | 0 | 1 | 5 |
| LEX  | 0 | 1 | 1 | 0 | 0 |
| COREF  | 0 | 1 | 1 | 0 | 0 |
| TRANS  | 0 | 13 | 6 | 3 | 4 |

Bảng 2.7 trình bày bốn mẫu tiêu biểu. Hai mẫu XNLI cho thấy lỗi dịch máy và chất lượng nhãn ảnh hưởng trực tiếp đến việc gán nhãn. Hai mẫu ViANLI cho thấy cách các mẫu đối kháng được xây dựng: giữ lại gần hết từ ngữ của premise nhưng đổi vai thực thể, hoặc dùng con số ở đơn vị khác.

**Bảng 2.7.** *Một số mẫu tiêu biểu trong phân tích thủ công* 

| Nguồn (stt, id)  | Premise  | Hypothesis  | Nhãn gốc  | Thẻ  | Giải thích  |
|---|---|---|---|---|---|
| XNLI (stt 8, xnli_train_329015)  | Luật sư gọi nó là công việc chuyên nghiệp, một cụm từ latin có nghĩa là, cho công chúng tốt.  | Luật sư gọi nó là Pro bono.  | entailment  | TRANS  | Câu gốc tiếng Anh là "pro bono, cụm từ Latin nghĩa là vì lợi ích công chúng". Bản dịch đã thay "pro bono" bằng "công việc chuyên nghiệp", nên khi đọc bản tiếng Việt thì không còn căn cứ để suy ra hypothesis. Lỗi dịch làm mất căn cứ của nhãn.  |
| XNLI (stt 1, xnli_train_26640)  | Nó là loại gì vậy.  | Đó là loại đó.  | entailment  | LEX, COREF  | "Đó" chỉ lại "nó" và hai câu lặp lại từ "loại". Tuy nhiên premise là câu hỏi, không khẳng định điều gì, nên không đủ căn cứ để suy ra hypothesis. Nhóm nghi nhãn gốc bị sai.  |
| ViANLI (stt 43, uit_Adver_1427_1_21_08)  | Người phụ nữ 33 tuổi xét nghiệm PCR âm tính, xét nghiệm kháng thể dương tính nCoV, là trường hợp tiếp xúc gần "bệnh nhân 4780" (bà chủ quán bánh canh O Thanh).  | Bà chủ quán bánh canh O Thanh là trường hợp tiếp xúc gần "bệnh nhân 4780".  | contradiction  | ROLE  | Phần trong ngoặc cho biết bà chủ quán chính là bệnh nhân 4780. Người tiếp xúc gần là người phụ nữ 33 tuổi, còn hypothesis gán vai đó cho chính bệnh nhân. Hypothesis dùng lại gần như toàn bộ cụm từ của premise, nên mô hình dựa vào trùng từ sẽ đoán entailment.  |
| ViANLI (stt 36, uit_Adver_874_3_11_05)  | Nhiều khả năng mảnh vỡ nặng 21 tấn sẽ vỡ ở tầng cao của khí quyển và cháy rụi phần lớn.  | Mảnh vụng nặng 21000kg sẽ bị cháy trước khi va chạm với mặt đất do ma sát.  | entailment  | WORLD, NUM  | Cần đổi đơn vị 21 tấn = 21.000 kg và biết rằng vật cháy rụi ở tầng cao khí quyển thì cháy trước khi chạm đất. Hai con số ở hai đơn vị khác nhau dễ khiến mô hình đoán contradiction.  |

Từ kết quả trên, nhóm rút ra bốn nhận xét. Thứ nhất, lỗi dịch máy là nguyên nhân chính gây bất đồng trên XNLI: 9 trong 13 mẫu mà nhãn tự gán khác nhãn gốc có thẻ TRANS. Thứ hai, trên XNLI, người gán nhãn thường bỏ sót quan hệ mâu thuẫn: chỉ 4 mẫu được gán contradiction so với 8 mẫu trong nhãn gốc. Thứ ba, trên ViANLI, người gán nhãn có xu hướng đọc quá chặt theo câu chữ: 7 trong 9 mẫu entailment gốc bị gán thành neutral hoặc contradiction, vì người gán không chấp nhận các suy luận dựa trên kiến thức phổ thông mà người viết ViANLI coi là hiển nhiên (13 mẫu bất đồng có thẻ phổ biến nhất là WORLD, QUANT và SPEC). Thứ tư, XNLI có quan hệ rõ ràng giữa thẻ và nhãn (PARA luôn đi với entailment ở 11/11 mẫu, SPEC đi với neutral ở 13/15 mẫu, NEG đi với contradiction ở 5/6 mẫu), còn ViANLI thì không. Điều này gợi ý rằng trên XNLI, mô hình có thể đoán nhãn chỉ từ hypothesis, và nhận định này được kiểm chứng bằng mô hình M1-h: macro-F1 đạt 53,7% trên tập kiểm tra XNLI nhưng chỉ 30,9% trên ViANLI (mục 4). 

## 3. Phương pháp

### 3.1. Kiến thức nền

Mục này trình bày các khái niệm dùng chung cho các mô hình cổ điển. Cơ chế của LSTM và self-attention được trình bày cùng mô hình tương ứng ở mục 3.2.

Biểu diễn TF-IDF. Để đưa văn bản vào bộ phân loại, mỗi câu được biểu diễn bằng một vector, trong đó mỗi chiều ứng với một từ (hoặc cụm hai từ liên tiếp) trong bộ từ vựng. Trọng số TF-IDF của từ t trong văn bản d là: tfidf(t, d) = tf(t, d) · log(N / df(t)), với tf(t, d) là số lần t xuất hiện trong d, N là tổng số văn bản và df(t) là số văn bản chứa t. Cách tính này làm tăng trọng số của những từ xuất hiện nhiều trong câu đang xét nhưng hiếm trong toàn bộ dữ liệu, và giảm trọng số của những từ phổ biến như "là", "của".

Naive Bayes. Bộ phân loại Naive Bayes chọn nhãn y có xác suất hậu nghiệm lớn nhất, với giả định các đặc trưng độc lập với nhau khi biết nhãn: P(y | x) ∝ P(y) · Π_i P(x_i | y). Mô hình huấn luyện rất nhanh nhưng giả định độc lập thường không đúng với ngôn ngữ, và mô hình không xét được quan hệ giữa hai câu.

Logistic Regression, softmax và cross-entropy. Logistic Regression nhiều lớp tính điểm cho mỗi nhãn k bằng một tổ hợp tuyến tính của đặc trưng: z_k = w_k · x + b_k, rồi đổi các điểm này thành xác suất bằng hàm softmax: p_k = exp(z_k) / Σ_j exp(z_j) [21] . Mô hình được huấn luyện bằng cách cực tiểu hàm mất mát cross-entropy trên N mẫu: L = −(1/N) · Σ_i log p_{y_i}, với y_i là nhãn đúng của mẫu thứ i, cộng thêm thành phần điều chuẩn L2 để tránh quá khớp, có độ mạnh điều khiển bởi siêu tham số C. Cũng hàm softmax và hàm mất mát cross-entropy này được dùng ở lớp cuối của mọi mô hình nơron trong đồ án.

Word embedding. TF-IDF coi mỗi từ là một chiều độc lập, nên "ô tô" và "xe hơi" không có gì chung. Word embedding biểu diễn mỗi từ bằng một vector số thực có số chiều nhỏ (ví dụ 300), học từ lượng văn bản lớn sao cho các từ xuất hiện trong ngữ cảnh giống nhau có vector gần nhau. Đồ án dùng bộ vector fastText cho tiếng Việt [12], mỗi âm tiết là một vector 300 chiều.

### 3.2. Các mô hình M0–M7

Nhóm xây dựng các mô hình theo thứ tự từ đơn giản đến phức tạp: mô hình nhãn đa số (M0), mô hình phân loại với đặc trưng thủ công (M1, M1-h), mô hình dùng word embedding (M2), mô hình mạng hồi quy BiLSTM (M3) và hai mô hình Transformer đã huấn luyện trước (M4 PhoBERT, M5 XLM-R). Ngoài ra, nhóm thử nghiệm thêm mô hình mDeBERTa đã học NLI (M6). Để minh họa cách mỗi mô hình xử lý một cặp câu, nhóm dùng chung ví dụ ở Bảng 3.1, lấy từ tập kiểm tra ViANLI. 

**Bảng 3.1.** *Cặp câu dùng làm ví dụ minh họa (ViANLI, tập test, uit_Adver_110_3_21_01)* 

|  | Câu  |
|---|---|
| Premise  | "10 năm nữa ư, chắc là không", Tim Cook đáp.  |
| Hypothesis  | Ông Cook cho rằng nó sẽ diễn ra sau 10 năm.  |
| Nhãn  | contradiction  |

Để ra nhãn đúng, mô hình phải nhận ra từ "không" trong premise phủ định đúng điều mà hypothesis khẳng định (thẻ NEG), đồng thời hiểu "Ông Cook" và "nó" lần lượt chỉ Tim Cook và sự việc "10 năm nữa" (thẻ COREF). Hai câu chỉ có ba âm tiết chung ("10", "năm", "Cook"), độ trùng lặp Jaccard là 0,17.

M0

M0 – Mô hình nhãn đa số. M0 luôn dự đoán nhãn xuất hiện nhiều nhất trong tập huấn luyện, không cần đọc câu. Mô hình này đóng vai trò mức sàn: mọi mô hình khác phải vượt được M0 thì mới có ý nghĩa. Với ví dụ ở Bảng 3.1, M0 trong kịch bản S2 luôn đoán neutral, nhãn chiếm nhiều nhất trong tập huấn luyện ViANLI (36,5%), nên dự đoán sai.

M1

M1 – TF-IDF kết hợp đặc trưng thủ công. M1 dùng Logistic Regression (có so sánh với Naive Bayes) trên hai nhóm đặc trưng. Nhóm thứ nhất là vector TF-IDF với từ đơn và cụm hai từ, tính riêng cho premise và cho hypothesis. Nhóm thứ hai gồm các đặc trưng so sánh hai câu, mỗi đặc trưng được chọn dựa trên kết quả thống kê ở mục 2.3 và phân tích thủ công ở mục 2.4: (1) tỉ lệ từ của hypothesis có xuất hiện trong premise, vì độ trùng lặp khác nhau rõ giữa các nhãn (Hình 2.2); (2) số từ phủ định trong mỗi câu, vì từ phủ định gắn chặt với nhãn contradiction ở XNLI (Hình 2.3); (3) chênh lệch độ dài hai câu, vì hypothesis mang nhãn neutral thường dài hơn (mục 2.3); (4) hai câu có chứa số khác nhau hay không, vì thẻ NUM xuất hiện nhiều ở ViANLI (Bảng 2.6). Siêu tham số C của Logistic Regression và alpha của Naive Bayes được chọn trên tập phát triển.

Với ví dụ ở Bảng 3.1, các đặc trưng so sánh của M1 gồm: tỉ lệ từ của hypothesis có trong premise là 3/11 ≈ 0,27; premise có 1 từ phủ định ("không"), hypothesis không có; hypothesis dài hơn premise 1 âm tiết; hai câu có cùng số "10" nên đặc trưng "số khác nhau" bằng 0. Các giá trị này được ghép với vector TF-IDF của hai câu rồi đưa vào Logistic Regression để tính xác suất ba nhãn. M1 dự đoán neutral, sai: các đặc trưng bề mặt cho biết premise có từ phủ định nhưng không cho biết từ đó phủ định điều gì, nên mô hình không nhận ra hai câu mâu thuẫn. 

Để kiểm tra các đặc trưng có thật sự hữu ích, nhóm lần lượt bỏ từng nhóm đặc trưng và đo lại macro-F1 trên tập phát triển (Bảng 3.2).

**Bảng 3.2.** *Ablation đặc trưng của M1 (macro-F1 trên tập phát triển)* 

| Cấu hình  | S2 (ViANLI)  | Chênh lệch  | S1 (XNLI)  | Chênh lệch  |
|---|---|---|---|---|
| Đủ đặc trưng  | 0,387  | – | 0,593  | – |
| Bỏ TF-IDF premise  | 0,391  | +0,004  | 0,592  | −0,002  |
| Bỏ TF-IDF hypothesis  | 0,383  | −0,004  | 0,523  | −0,070  |
| Bỏ độ trùng từ  | 0,308  | −0,079  | 0,540  | −0,054  |
| Bỏ từ phủ định  | 0,347  | −0,040  | 0,590  | −0,003  |
| Bỏ chênh lệch độ dài  | 0,386  | −0,001  | 0,590  | −0,003  |
| Bỏ đặc trưng số  | 0,380  | −0,007  | 0,587  | −0,006  |
| Chỉ TF-IDF  | 0,167  | −0,221  | 0,536  | −0,057  |
| Chỉ đặc trưng so sánh  | 0,391  | +0,004  | 0,523  | −0,070  |

Bảng 3.2 cho thấy độ trùng từ là đặc trưng quan trọng nhất ở cả hai kịch bản: bỏ đi làm macro-F1 giảm 0,079 ở S2 và 0,054 ở S1. Đặc trưng từ phủ định quan trọng ở S2 (giảm 0,040). Ở S1, TF-IDF của hypothesis đóng góp nhiều (giảm 0,070 khi bỏ), phù hợp với hiện tượng lộ nhãn qua hypothesis của XNLI. Ngược lại, ở S2, chỉ dùng TF-IDF cho kết quả rất thấp (0,167, ngang mô hình nhãn đa số), còn bỏ TF-IDF của premise lại giúp mô hình tốt hơn một chút. Điều này khớp với lỗ hổng chia dữ liệu của ViANLI ở mục 2.2: học thuộc từ ngữ của premise khiến mô hình dự đoán ngược trên tập phát triển. Như vậy, các đặc trưng so sánh được chọn có cơ sở, và chính chúng chứ không phải TF-IDF tạo nên phần lớn hiệu năng của M1 trên ViANLI.

M1-h

M1-h – Logistic Regression chỉ dùng hypothesis. M1-h giống M1 nhưng bỏ hoàn toàn premise, chỉ dùng vector TF-IDF của hypothesis, không có các đặc trưng so sánh hai câu. Mô hình này không thể suy luận vì không biết premise nói gì, nên nếu M1-h vượt xa M0 thì chứng tỏ nhãn bị lộ qua cách viết hypothesis [10], [11]. Với ví dụ ở Bảng 3.1, M1-h chỉ nhìn thấy câu "Ông Cook cho rằng nó sẽ diễn ra sau 10 năm.": câu không có từ phủ định và không có dấu hiệu bề mặt nào của mâu thuẫn, nên M1-h không có căn cứ để đoán contradiction.

Phần chung của M2 và M3. Hai mô hình này đều theo cách tiếp cận của InferSent [7]: mã hóa riêng từng câu thành một vector, u cho premise và v cho hypothesis, rồi ghép thành vector đặc trưng của cặp câu: x = [u ; v ; |u − v| ; u ⊙ v], trong đó dấu ";" là phép ghép vector, |u − v| là trị tuyệt đối hiệu từng thành phần và ⊙ là phép nhân từng thành phần. Thành phần |u − v| có giá trị nhỏ ở những chiều mà hai câu giống nhau và lớn ở những chiều khác nhau, còn u ⊙ v lớn khi cả hai câu cùng có giá trị lớn ở một chiều. Nhờ đó, phép so sánh hai câu được đưa sẵn vào đặc trưng, bộ phân loại không phải tự học cách so sánh. Vector x đi qua mạng nơron truyền thẳng (FFNN) với hàm kích hoạt ReLU: h = ReLU(W1 · x + b1), rồi qua lớp softmax để ra xác suất ba nhãn. Mô hình được huấn luyện bằng hàm mất mát cross-entropy (mục 3.1) với thuật toán tối ưu Adam. Sau mỗi epoch, nhóm tính macro-F1 trên tập phát triển; nếu ba epoch liên tiếp không cải thiện thì dừng huấn luyện (early stopping) và giữ trọng số tốt nhất. Cả hai mô hình dùng word embedding fastText 300 chiều; khoảng 0,4–1% lượt âm tiết không có vector được gán vector 0.

M2

M2 – Embedding trung bình kết hợp FFNN. Vector của một câu gồm n âm tiết w_1, …, w_n là trung bình vector embedding của các âm tiết: u = (1/n) · Σ_i e(w_i). Ngoài bốn thành phần ở trên, M2 thêm độ tương đồng cosine cos(u, v) = (u · v) / (‖u‖ · ‖v‖), tổng cộng 4 × 300 + 1 = 1.201 chiều; mỗi chiều được chuẩn hóa về trung bình 0, độ lệch chuẩn 1 theo tập huấn luyện. Bộ phân loại gồm 2 lớp ẩn 512 nơron, dropout 0,5, tốc độ học 3·10⁻⁴, batch 128, tối đa 30 epoch, tổng cộng 0,88 triệu tham số. Với ví dụ ở Bảng 3.1, u là trung bình của 10 vector âm tiết trong premise và v là trung bình của 11 vector trong hypothesis. Vì hai câu cùng nói về một chủ đề nên hai vector trung bình rất giống nhau (cos(u, v) = 0,80), trong khi từ "không" chỉ chiếm 1/10 trong trung bình của premise nên tín hiệu phủ định gần như biến mất. M2 dự đoán entailment, sai. M2 được chọn vì đây là cách đơn giản nhất để dùng word embedding, làm mốc để đánh giá phần cải thiện của các mô hình có xét thứ tự từ. Hạn chế chính của M2 là bỏ qua thứ tự từ: "Việt Nam thắng Thái Lan" và "Thái Lan thắng Việt Nam" cho cùng một vector.

M3

M3 – BiLSTM kết hợp max-pooling. M3 dùng mạng LSTM [13] để đọc câu lần lượt từng âm tiết. Tại vị trí t, với vector đầu vào x_t và trạng thái ẩn trước đó h_{t−1}, LSTM tính ba cổng: cổng quên f_t = σ(W_f · [h_{t−1} ; x_t] + b_f) quyết định giữ lại bao nhiêu phần bộ nhớ cũ; cổng vào i_t = σ(W_i · [h_{t−1} ; x_t] + b_i) quyết định ghi thêm bao nhiêu thông tin mới; cổng ra o_t = σ(W_o · [h_{t−1} ; x_t] + b_o) quyết định đưa ra bao nhiêu phần bộ nhớ. Bộ nhớ và trạng thái ẩn được cập nhật theo: c_t = f_t ⊙ c_{t−1} + i_t ⊙ tanh(W_c · [h_{t−1} ; x_t] + b_c) và h_t = o_t ⊙ tanh(c_t), với σ là hàm sigmoid. Nhờ các cổng, LSTM giữ được thông tin qua nhiều bước và khắc phục hiện tượng tiêu biến gradient của mạng hồi quy thông thường. M3 dùng LSTM hai chiều (BiLSTM): một LSTM đọc từ trái sang phải và một LSTM đọc từ phải sang trái, trạng thái ẩn tại mỗi vị trí là ghép của hai chiều, nên mỗi vị trí biết ngữ cảnh ở cả hai phía. Vector câu được lấy bằng max-pooling, tức giá trị lớn nhất theo từng chiều qua mọi vị trí: u_j = max_t h_{t,j}. Khác với phép lấy trung bình của M2, max-pooling giữ nguyên tín hiệu mạnh của một từ quan trọng như "không". Premise và hypothesis đi qua cùng một BiLSTM (dùng chung trọng số), rồi ghép thành [u ; v ; |u − v| ; u ⊙ v] và đưa vào FFNN. Với ví dụ ở Bảng 3.1, mỗi câu được đổi thành dãy vector 300 chiều, qua BiLSTM (128 chiều mỗi hướng) thành 256 chiều tại mỗi vị trí, rồi max-pooling ra u và v 256 chiều, đặc trưng cặp câu có 1.024 chiều. M3 dự đoán neutral: không còn coi hai câu là kéo theo như M2, nhưng vẫn chưa nhận ra quan hệ mâu thuẫn. Siêu tham số: embedding fastText được giữ cố định trong quá trình huấn luyện, FFNN 1 lớp ẩn 512 nơron, dropout 0,3, tốc độ học 10⁻³, batch 64, cắt gradient ở ngưỡng 5, tối đa 15 epoch, câu dài tối đa 64 âm tiết; tổng 8,97 triệu tham số, trong đó 0,97 triệu được huấn luyện. Nhóm giữ cố định embedding vì cập nhật khoảng 8 triệu tham số embedding với chỉ khoảng 8.000 cặp câu làm mô hình quá khớp rất nhanh. M3 được chọn để kiểm tra xem việc xét thứ tự từ có giúp cải thiện so với M2 hay không.

Phần chung của M4 và M5

Phần chung của M4 và M5: Transformer và tinh chỉnh trên cặp câu. M4 và M5 dựa trên kiến trúc Transformer [14]. Thành phần cốt lõi là cơ chế self-attention, cho phép mỗi token tổng hợp thông tin từ mọi token khác trong chuỗi: Attention(Q, K, V) = softmax(Q · Kᵀ / √d_k) · V, trong đó Q, K, V là ba phép chiếu tuyến tính của các vector token, tích Q · Kᵀ đo mức liên quan giữa từng cặp token, và phép chia cho √d_k giữ cho giá trị không quá lớn. Multi-head attention chạy 12 phép attention song song với các phép chiếu khác nhau rồi ghép kết quả lại. Mỗi lớp Transformer gồm multi-head attention và một mạng truyền thẳng, có kết nối tắt và chuẩn hóa lớp; phiên bản base có 12 lớp, vector 768 chiều. Mô hình được huấn luyện trước trên lượng văn bản rất lớn với nhiệm vụ đoán từ bị che, nên đã có sẵn kiến thức về ngôn ngữ. Đồ án tinh chỉnh (fine-tune) mô hình: thêm một lớp phân loại lên trên và huấn luyện tiếp toàn bộ mô hình trên dữ liệu NLI. Hai câu được đưa vào cùng một chuỗi dạng `<s> premise </s></s> hypothesis </s>`, nên self-attention cho phép mỗi token của hypothesis "nhìn" trực tiếp mọi token của premise. Đây là khác biệt lớn nhất so với M2 và M3, vốn mã hóa riêng từng câu. Lớp phân loại lấy vector của token `<s>` ở lớp cuối, qua dropout, một lớp dense 768 chiều với hàm tanh, dropout, rồi lớp ra ba nhãn với softmax. Mô hình được tối ưu bằng AdamW (weight decay 0,01), tốc độ học tăng dần trong 10% số bước đầu rồi giảm tuyến tính về 0; sau mỗi epoch nhóm giữ checkpoint có macro-F1 cao nhất trên tập phát triển. Độ dài tối đa là 256 token; 99% cặp câu ngắn hơn 105 token và chỉ 17/100.000 cặp câu XNLI bị cắt. Nhóm so sánh hai cấu hình huấn luyện trên tập phát triển của ViANLI (Bảng 3.3).

**Bảng 3.3.** *Hai cấu hình tinh chỉnh M4 và M5* 

| Cấu hình  | Tốc độ học  | Batch  | Số epoch  | Dropout lớp phân loại  | Macro-F1 dev (PhoBERT, S2)  |
|---|---|---|---|---|---|
| A (thường dùng khi tinh chỉnh BERT)  | 2·10⁻⁵  | 32 | 3 | 0,1 | 0,444 |
| B (theo bài ViANLI [2])  | 10⁻⁵  | 16 | 7 | 0,4 | 0,448 |

Cấu hình B được dùng cho kịch bản S2 và S3. Cấu hình A được dùng cho S1, vì với 100.000 cặp câu thì 3 epoch đã đủ, còn cấu hình B sẽ tốn gần 1,5 giờ GPU. M5 dùng đúng cấu hình như M4 để so sánh công bằng.

M4

M4 – PhoBERT-base. PhoBERT [8] có kiến trúc RoBERTa [15], được huấn luyện trước chỉ trên văn bản tiếng Việt (khoảng 20 GB từ Wikipedia và tin tức), có 135 triệu tham số. Văn bản huấn luyện trước của PhoBERT đã được tách từ bằng VnCoreNLP [16], nên mô hình coi các từ ghép như "học_sinh" là một đơn vị. Vì vậy, nhóm tách từ toàn bộ dữ liệu bằng VnCoreNLP trước khi đưa vào PhoBERT để đầu vào giống với lúc huấn luyện trước. Với ví dụ ở Bảng 3.1, sau khi tách từ và tách token, cặp câu thành chuỗi 31 token. Nhờ self-attention, "10 năm" trong hypothesis được liên kết trực tiếp với "10 năm nữa … không" trong premise, và M4 dự đoán đúng contradiction.

M5

M5 – XLM-RoBERTa-base. XLM-R [9] có cùng kiến trúc RoBERTa nhưng được huấn luyện trước trên 100 ngôn ngữ (2,5 TB văn bản), dùng bộ tách token SentencePiece với 250.000 đơn vị và nhận thẳng văn bản thô, không cần tách từ. Mô hình có 278 triệu tham số, nhiều hơn PhoBERT chủ yếu do bộ từ vựng lớn hơn. Với ví dụ ở Bảng 3.1, cặp câu cũng thành 31 token nhưng được chia theo cách khác, và M5 dự đoán neutral, sai. M5 được chọn để so sánh mô hình đơn ngữ (PhoBERT) với mô hình đa ngữ.

M6

M6 – mDeBERTa-v3-base đã học NLI. Sau khi thấy các mô hình M1–M5 đều gặp khó trên ViANLI, nhóm thử thêm một mô hình đã được học sẵn bài toán NLI. M6 dùng kiến trúc DeBERTa-v3 [17], [18], khác RoBERTa ở hai điểm: attention tách rời, trong đó mỗi token có một vector cho nội dung và một vector cho vị trí tương đối, giúp mô hình biết rõ hơn từ nào đứng cách từ nào bao xa; và cách huấn luyện trước kiểu ELECTRA, trong đó mô hình đoán từng token có bị thay thế hay không, nên học được từ mọi token. Nhóm dùng bản đa ngữ đã được tinh chỉnh NLI trên khoảng 2,7 triệu cặp câu ở 27 ngôn ngữ, gồm cả tiếng Việt và dữ liệu đối kháng ANLI [19]. M6 được đánh giá theo hai cách: S0, dùng thẳng mô hình mà không huấn luyện thêm; và S2, tinh chỉnh thêm trên ViANLI với cấu hình B. Với ví dụ ở Bảng 3.1, M6 dự đoán đúng contradiction ở cả S0 và S2, tức đúng ngay cả khi chưa học ViANLI.

Bảng tóm tắt

Bảng 3.4 tóm tắt đặc điểm của các mô hình nơron.

**Bảng 3.4.** *Tóm tắt các mô hình M2–M6* 

|  | M2  | M3 | M4 PhoBERT  | M5 XLM-R  | M6 mDeBERTa  |
|---|---|---|---|---|---|
| Đơn vị đầu vào  | Âm tiết  | Âm tiết  | Từ đã tách → BPE  | SentencePiece  | SentencePiece  |
| Biểu diễn câu  | Trung bình embedding  | BiLSTM + max-pooling  | Đọc cặp câu cùng lúc  | Như M4  | Như M4, attention tách rời  |
| Xét thứ tự từ  | Không  | Có  | Có  | Có  | Có  |
| Kiến thức có sẵn  | fastText  | fastText  | 20 GB tiếng Việt  | 2,5 TB, 100 ngôn ngữ  | 100 ngôn ngữ + 2,7 triệu cặp NLI  |
| Số tham số  | 0,88 triệu  | 8,97 triệu  | 135 triệu  | 278 triệu  | 279 triệu  |
| Dự đoán ví dụ Bảng 3.1  | *entailment* (sai)  | *neutral* (sai)  | *contradiction* (đúng)  | *neutral* (sai)  | *contradiction* (đúng)  |

Ngoài các mô hình trên, nhóm thử nghiệm thêm một mô hình ngôn ngữ lớn là Qwen2.5-7B-Instruct [20] (M7) để so sánh cách dùng một mô hình tổng quát, không huấn luyện thêm, với các mô hình được tinh chỉnh. M7 được yêu cầu phân loại cặp câu bằng một câu lệnh (prompt) mô tả bài toán và ba nhãn, theo hai cách: không có ví dụ mẫu (zero-shot) và có 6 ví dụ mẫu lấy từ tập huấn luyện ViANLI (few-shot). Ở cách few-shot, nhóm thử ba bộ ví dụ khác nhau (seed 42, 123, 2024) và báo cáo trung bình. M7 không cập nhật trọng số nào, nên kết quả phản ánh khả năng suy luận có sẵn của mô hình. Với ví dụ ở Bảng 3.1, M7 dự đoán neutral khi không có ví dụ mẫu, nhưng dự đoán đúng contradiction khi có 6 ví dụ mẫu. 

### 3.3. Các kịch bản thí nghiệm S1–S3

Để trả lời ba câu hỏi nghiên cứu ở mục 1.5, các mô hình được huấn luyện và đánh giá theo ba kịch bản đã giới thiệu ở Bảng 2.2.

Kịch bản S1 huấn luyện trên 100.000 cặp câu XNLI tiếng Việt và đánh giá trên cả ba tập kiểm tra XNLI, ViANLI và ViNLI. Kịch bản này cho biết một mô hình học trên dữ liệu dịch máy có dùng được cho văn bản tiếng Việt gốc và cho dữ liệu đối kháng hay không (câu hỏi nghiên cứu 1).

Kịch bản S2 chỉ huấn luyện trên tập huấn luyện ViANLI (8.012 cặp câu) và đánh giá trên ViANLI và ViNLI. Kịch bản này cho biết các mô hình đạt đến mức nào khi chỉ có một lượng nhỏ dữ liệu đối kháng, và kết hợp với M1-h để xét mô hình thật sự suy luận hay chỉ học quy luật bề mặt (câu hỏi nghiên cứu 2).

Kịch bản S3 lấy mô hình đã tinh chỉnh ở S1 làm điểm xuất phát, rồi tinh chỉnh tiếp trên ViANLI với tốc độ học nhỏ hơn (cấu hình B) và chọn checkpoint theo tập phát triển ViANLI. Kịch bản này cho biết học chuyển tiếp từ bộ dữ liệu lớn sang bộ dữ liệu nhỏ có giúp ích hay không (câu hỏi nghiên cứu 3). S3 chỉ áp dụng cho M4 và M5, vì đây là hai mô hình có thể tinh chỉnh tiếp một cách tự nhiên từ checkpoint đã có.

Các mô hình M0–M3 được chạy ở S1 và S2; M4 và M5 được chạy ở cả ba kịch bản. Hai mô hình thêm được đánh giá theo cách riêng: M6 ở S0 (đánh giá trực tiếp, không huấn luyện thêm) và S2; M7 ở hai cách zero-shot và few-shot, không huấn luyện. Bảng 3.5 tóm tắt các mô hình được chạy ở từng kịch bản.

**Bảng 3.5.** *Các mô hình được chạy ở từng kịch bản*

| Mô hình  | S0 | S1 | S2 | S3 |
|---|---|---|---|---|
| M0, M1, M1-h, M2, M3  |  | ✓  | ✓  |  |
| M4 PhoBERT, M5 XLM-R  |  | ✓  | ✓  | ✓  |
| M6 mDeBERTa  | ✓  |  | ✓  |  |
| M7 Qwen2.5  | ✓ (zero-shot, few-shot)  |  |  |  |

### 3.4. Phương pháp đánh giá

Chia dữ liệu và chọn siêu tham số. Nhóm giữ nguyên cách chia train/dev/test của các bộ dữ liệu gốc. Mọi lựa chọn trong quá trình xây dựng mô hình, gồm siêu tham số, cấu hình huấn luyện, thời điểm dừng sớm và checkpoint tốt nhất, chỉ dựa trên tập phát triển. Tập kiểm tra chỉ được dùng một lần để báo cáo kết quả cuối cùng, nhằm tránh việc vô tình chọn mô hình phù hợp với tập kiểm tra.

Độ chính xác. Độ chính xác (accuracy) là tỉ lệ mẫu được dự đoán đúng: accuracy = số mẫu đúng / tổng số mẫu. Đây là độ đo dễ hiểu nhất, nhưng không cho biết mô hình làm tốt hay kém ở nhãn nào.

Precision, recall và F1. Với mỗi nhãn k, gọi TP_k là số mẫu thuộc nhãn k được đoán đúng là k, FP_k là số mẫu không thuộc k nhưng bị đoán là k, và FN_k là số mẫu thuộc k nhưng bị đoán thành nhãn khác. Khi đó: precision_k = TP_k / (TP_k + FP_k) cho biết trong các mẫu mô hình đoán là k, bao nhiêu phần trăm đúng; recall_k = TP_k / (TP_k + FN_k) cho biết trong các mẫu thật sự thuộc k, mô hình tìm ra được bao nhiêu phần trăm; và F1_k = 2 · precision_k · recall_k / (precision_k + recall_k) là trung bình điều hòa của hai đại lượng trên.

Macro-F1. Macro-F1 là trung bình cộng F1 của ba nhãn: macro-F1 = (F1_entailment + F1_neutral + F1_contradiction) / 3. Nhóm dùng macro-F1 làm độ đo chính vì nó đánh giá ba nhãn ngang nhau. Một mô hình chỉ đoán tốt một nhãn mà bỏ qua các nhãn khác vẫn có thể có độ chính xác chấp nhận được, nhưng macro-F1 sẽ thấp. Ví dụ, M0 luôn đoán một nhãn nên có độ chính xác khoảng 33% nhưng macro-F1 chỉ khoảng 0,17 (mục 2.3).

Ma trận nhầm lẫn. Ma trận nhầm lẫn (confusion matrix) là bảng 3 × 3, trong đó hàng là nhãn thật, cột là nhãn dự đoán và mỗi ô là số mẫu tương ứng. Ma trận này cho biết mô hình hay nhầm nhãn nào thành nhãn nào, và được dùng cho phân tích lỗi ở mục 5.

Nhiều lần chạy. Kết quả của mô hình nơron phụ thuộc vào khởi tạo ngẫu nhiên. Vì vậy, mọi mô hình nơron (M2–M6) ở mọi kịch bản được chạy với ba giá trị seed 42, 123 và 2024 và báo cáo trung bình ± độ lệch chuẩn. M0, M1 không phụ thuộc seed; M7 few-shot dùng 3 bộ ví dụ. Mọi kết quả được lưu tự động kèm cấu hình huấn luyện để có thể đối chiếu và tái lập (Phụ lục A).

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

## 5. Nhận xét kết quả

### 5.1. So sánh tổng hợp các mô hình

Bảng 5.1 tổng hợp độ chính xác của các mô hình trên ba tập kiểm tra cùng các tiêu chí về chi phí và khả năng sử dụng. Kết quả trên XNLI lấy từ kịch bản S1; kết quả trên ViANLI và ViNLI lấy từ kịch bản S2. Các giá trị dạng trung bình ± độ lệch chuẩn là kết quả của ba lần chạy với ba seed khác nhau.

Bảng 5.1. So sánh tổng hợp các mô hình (độ chính xác, %)

| Mô hình | XNLI (S1) | ViANLI (S2) | ViNLI (S2) | Số tham số | Huấn luyện S2 | Dự đoán 1.000 cặp | Khả năng giải thích | Dữ liệu cần |
|---|---|---|---|---|---|---|---|---|
| M0 nhãn đa số | 33,3 | 33,3 | 34,3 | 0 | < 0,01 giây | < 0,01 giây | Hoàn toàn | Không |
| M1 TF-IDF + LR | 59,1 | 45,1 | 27,9 | 0,21 triệu | 1,7 giây | 0,1 giây | Cao | Ít |
| M2 Embedding + FFNN | 53,3 ± 0,4  | 37,0 ± 2,5 | 33,7 ± 1,3 | 0,88 triệu | 2 giây | 0,05 giây | Thấp | Ít |
| M3 BiLSTM | 63,5 ± 0,3  | 36,8 ± 2,8 | 38,5 ± 1,3 | 8,97 triệu | 26 giây | 0,08 giây | Thấp | Trung bình |
| M4 PhoBERT | 76,6 ± 0,6  | 44,4 ± 1,6 | 54,4 ± 1,6 | 135 triệu | 6,8 phút | 1,8 giây | Rất thấp | Nhiều |
| M5 XLM-R | 75,6 ± 0,6  | 43,1 ± 0,4  | 30,4 ± 2,1 | 278 triệu | 11,3 phút | 1,9 giây | Rất thấp | Nhiều |
| M6 mDeBERTa | 79,3* | 47,7 ± 0,9 | 70,9 ± 0,5 | 279 triệu | 21–36 phút | 5,6 giây | Rất thấp | Rất nhiều |
| M7 Qwen2.5-7B | 63,0* | 45,9 ± 0,2** | 72,7 ± 1,0** | 7,6 tỷ | Không huấn luyện | Khoảng 260 giây | Thấp | 0–6 ví dụ |

* Không huấn luyện trên dữ liệu của nhóm (zero-shot). ** M7 với 6 ví dụ trong prompt, trung bình 3 bộ ví dụ.

### 5.2. So sánh với số liệu công bố

**Bảng 5.2.** *So sánh với số liệu công bố (độ chính xác, %)* 

| Thiết lập | Nhóm | Công bố | Nguồn | Giải thích chênh lệch |
|---|---|---|---|---|
| PhoBERT-base, S2, ViANLI | 44,4 ± 1,6 | 44,3 | [2], Bảng 10 | Cùng thiết lập; chênh 0,1 điểm, nhỏ hơn độ lệch chuẩn giữa các seed |
| XLM-R-base, S2, ViANLI | 43,1 ± 0,4  | 44,8 | [2], Bảng 10 | Chênh 1,7 điểm; ba seed của nhóm 42,9–43,6; bài báo không ghi số lần chạy |
| PhoBERT-base, S1, XNLI | 76,6 ± 0,6 | 78,5 | [8], Bảng 3 | Nhóm dùng 100.000 cặp, bài báo dùng đủ 392.702 cặp |
| XLM-R-base, S1, XNLI | 75,6 ± 0,6 | 76,5 | [9], Bảng 1 | Bài báo tinh chỉnh trên tiếng Anh rồi đánh giá trên tiếng Việt; nhóm tinh chỉnh trên dữ liệu tiếng Việt dịch máy |

Như Bảng 5.2 cho thấy, kết quả của nhóm khớp với số liệu công bố trong khoảng 1–2 điểm. Với PhoBERT trên ViANLI, hai kết quả gần như trùng nhau (44,4% so với 44,3%). Các chênh lệch còn lại có thể giải thích bằng lượng dữ liệu huấn luyện hoặc cách thiết lập khác nhau. Điều này cho thấy cách cài đặt và đánh giá của nhóm là đúng, và các nhận xét ở những phần sau, chẳng hạn mô hình học tương quan bề mặt hay các mô hình ở S1 dưới mức ngẫu nhiên trên ViANLI, không phải do lỗi cài đặt. M6 đạt 47,7%, cao hơn mọi mô hình base trong bài ViANLI (44,3–44,8%), nhưng bài báo không có mô hình nào đã học NLI từ trước nên hai kết quả không so sánh trực tiếp được. 

### 5.3. Trả lời các câu hỏi nghiên cứu

CH1: Mô hình học trên dữ liệu dịch máy có dùng tốt trên dữ liệu tiếng Việt gốc và dữ liệu đối kháng không? Với văn bản tiếng Việt gốc, câu trả lời là có. PhoBERT huấn luyện ở S1 đạt 71,2% trên ViNLI, không kém nhiều so với 76,6% trên XNLI, nên việc học trên câu dịch máy không làm mô hình kém đi trên văn bản gốc. Với dữ liệu đối kháng, câu trả lời là không: mọi mô hình ở S1 đều thấp hơn mức ngẫu nhiên trên ViANLI (21,4–28,0%). Phân tích lỗi cho thấy nguyên nhân là mô hình đã học từ XNLI quy luật "hai câu trùng nhiều từ thì là entailment". Ở nhóm câu trùng nhiều từ của ViANLI, PhoBERT S1 chỉ đúng 21,3%; trên cả tập kiểm tra, mô hình đoán entailment cho khoảng 150/333 câu neutral và 140/333 câu contradiction (trung bình 3 seed), trong khi ViANLI được viết ra để đánh vào đúng quy luật này (mục 2.3).

CH2: Với 8.012 cặp câu đối kháng, các mô hình đạt đến mức nào, và chúng thật sự suy luận hay chỉ học quy luật bề mặt? Độ chính xác ở S2 dao động từ khoảng 37% (M2, M3) đến 44–45% (M1, PhoBERT, XLM-R) và 47,7% (M6), còn rất xa mức đạt được trên XNLI. Phần lớn hiệu năng này đến từ quy luật bề mặt. M1 đạt 45,1% trên ViANLI nhưng chỉ 27,9% trên ViNLI. PhoBERT ở S2 học một quy luật ngược với S1 ("trùng nhiều từ thì không phải entailment"), nên khi sang ViNLI, nhóm câu trùng nhiều từ chỉ đúng 40,1%. Kết quả của M1-h cho thấy XNLI bị lộ nhãn qua hypothesis rõ rệt (53,8% so với 33,3% của M0), còn ViANLI gần như không (31,7%). Ngoài ra, lỗ hổng chia dữ liệu của ViANLI (mục 2.2) khiến mô hình học thuộc premise bị dự đoán ngược trên tập kiểm tra.

CH3: Học chuyển tiếp có tốt hơn chỉ học trên ViANLI không, và PhoBERT so với XLM-R thế nào? Trên ViANLI, S3 gần như ngang S2 (PhoBERT 44,6% so với 44,4%), nhưng S3 tốt hơn rõ ở các câu trùng nhiều từ (49,9% so với 44,3%) và các câu có phủ định trong hypothesis (43,3% so với 36,4%). Trên ViNLI, S3 giữ được gần hết kết quả của S1 (69,9% so với 71,2%), trong khi S2 chỉ đạt 54,4%. Như vậy, học trước trên XNLI giúp mô hình không quên kiến thức chung, dù không làm tăng điểm trên ViANLI. Chỉ khi học chuyển tiếp từ một lượng dữ liệu NLI lớn hơn nhiều và có cả dữ liệu đối kháng, như M6, kết quả trên ViANLI mới tăng lên 47,7%. Về loại mô hình, PhoBERT tốt hơn hoặc ngang XLM-R ở mọi kịch bản dù chỉ bằng khoảng một nửa số tham số; XLM-R ở S2 không ổn định ở nhãn contradiction: F1 trung bình ba seed chỉ 8,8 trên ViANLI, có seed không đoán contradiction câu nào; học chuyển tiếp (S3) khắc phục được (F1 37,8).

### 5.4. Diễn giải các mẫu dự đoán đúng và sai

Để hiểu mô hình đúng và sai ở đâu, nhóm diễn giải 20 mẫu trong tập kiểm tra ViANLI, lấy mô hình PhoBERT ở kịch bản S2 làm mốc. Bảng 5.3 gồm 10 mẫu PhoBERT dự đoán đúng, phần lớn là những mẫu mà các mô hình cổ điển dự đoán sai. Bảng 5.4 gồm 10 mẫu PhoBERT dự đoán sai. Nhãn được viết tắt: E là entailment, N là neutral, C là contradiction.

**Bảng 5.3.** *Mười mẫu PhoBERT (S2) dự đoán đúng* 

| # | Premise | Hypothesis | Nhãn | Dự đoán | Giải thích |
|---|---|---|---|---|---|
| 1 | "10 năm nữa ư, chắc là không", Tim Cook đáp. | Ông Cook cho rằng nó sẽ diễn ra sau 10 năm. | C | PhoBERT: C; M2: E; M3: N | "Không" phủ định đúng điều hypothesis khẳng định, "nó" chỉ sự việc "10 năm nữa". PhoBERT đọc hai câu cùng lúc nên nối được hai chi tiết này. |
| 2 | Electrified G80 là mẫu ôtô điện đầu tiên của Genesis. | Electrified G80 là đứa con thứ nhất của Genesis chạy bằng pin. | E | PhoBERT: E; M1–M3: N | Hypothesis diễn đạt lại bằng cách nói ẩn dụ ("đứa con thứ nhất", "chạy bằng pin"). Ít từ trùng nên mô hình cổ điển chọn N. |
| 3 | "Trông anh ta giống một thành viên Chelsea hơn là Real", tờ AS bình luận. | Anh ta là một thành viên của Chelsea. | C | PhoBERT: C; M2, M3: E | "Trông giống thành viên Chelsea hơn là Real" ngầm cho biết anh ta là người của Real, không phải Chelsea. Độ trùng từ cao (0,37) khiến M2, M3 đoán E. |
| 4 | "Không kiểm dịch" là thay đổi quan trọng trong chính sách mở cửa mới của Thái Lan. | Thái Lan nổi bật với chính sách không khai báo y tế. | C | PhoBERT: C; M1–M3: E | "Không kiểm dịch" khác "không khai báo y tế". Hai câu cùng chủ đề và cùng có từ "không" nên mô hình cổ điển coi là kéo theo. |
| 5 | Thực khách có thể thưởng thức bữa tối ngay gần 22 xác ướp Pharaoh và nữ hoàng Ai Cập. | Xác ướp Pharaoh và nữ hoàng không được trưng bày tại khu vực ăn uống. | C | PhoBERT: C; M1–M3: N | Ăn tối ngay gần xác ướp nghĩa là xác ướp có ở khu vực ăn uống, nên hypothesis phủ định sai. |
| 6 | Camera gắn ở tầng trên của tên lửa Electron ghi lại quá trình phóng tên lửa. | Chỉ dùng thiết bị quay hình dưới đất để quay lại toàn bộ quá trình phóng tên lửa. | C | PhoBERT: C; M1–M3: N | Lượng từ "chỉ" loại trừ camera gắn trên tên lửa mà premise nhắc tới (thẻ QUANT). |
| 7 | Do ảnh hưởng của Covid-19, Ấn Độ đã phong tỏa từ đầu năm 2020, khiến hàng triệu người dân mất việc làm. | Rất nhiều người dân Ấn Độ thất nghiệp do đại dịch Covid-19. | E | PhoBERT: E; M1, M2: N; M3: C | "Hàng triệu người mất việc làm" được diễn đạt lại thành "rất nhiều người thất nghiệp". |
| 8 | Không chỉ mua nhiên liệu, hàng tạp hóa, quần áo, mà nhiều món đồ khác cũng có thể được thanh toán qua điện thoại di động. | Người dùng chỉ có thể dùng điện thoại di động để thanh toán online. | C | PhoBERT: C; M2, M3: E | Lượng từ "chỉ" trong hypothesis giới hạn sai phạm vi của premise. Độ trùng từ cao (0,30) khiến M2, M3 đoán E. |
| 9 | Hayabusa thế hệ mới … siêu môtô mệnh danh là "thần gió" ra trình làng tại Ấn Độ. | Hayabusa là đàn ông. | C | PhoBERT: C; M2, M3: E | Hayabusa là một mẫu siêu môtô, không phải người. Hai câu gần như không trùng từ (0,07), và mô hình cổ điển học trên ViANLI đoán E theo quy luật "trùng ít từ thì là entailment". |
| 10 | Các địa phương dừng lễ hội, hoạt động văn hóa, thể thao … tại nơi công cộng. | Các địa phương từ đó không còn lễ hội. | N | PhoBERT: N; M1: C; M2, M3: E | "Dừng lễ hội" không cho biết từ đó về sau có còn lễ hội hay không. M1 thấy từ "không" nên đoán C. |

**Bảng 5.4.** *Mười mẫu PhoBERT (S2) dự đoán sai*

| # | Premise | Hypothesis | Nhãn | Dự đoán | Giải thích |
|---|---|---|---|---|---|
| 1 | Người nhận tim là chàng trai 27 tuổi ngụ Đồng Nai bị cơ tim giãn, suy tim độ 4. | Đồng Nai đã xin một trái tim. | C | PhoBERT: E; M1–M6: E hoặc N | Người nhận tim là chàng trai, không phải "Đồng Nai" (thẻ ROLE). Mọi mô hình đều sai vì hai câu cùng chủ đề. |
| 2 | Chia sẻ với báo giới, anh Tang cho biết vô cùng bàng hoàng khi "nuôi con tu hú" ba năm qua. | Con tu hú đã được anh Tang chăm sóc ba năm. | C | PhoBERT: N; M6, M7: E | "Nuôi con tu hú" là thành ngữ chỉ việc nuôi con không phải con mình, còn hypothesis hiểu theo nghĩa đen. Cần kiến thức thành ngữ (thẻ WORLD). |
| 3 | Tương tự tôm hùm vàng, tôm hùm calico tồn tại với tỷ lệ 1/30.000.000 con. | Tôm hùm vàng cùng với tôm hùm calico thuộc loài tôm phổ biến trên thế giới. | C | PhoBERT: N; hầu hết mô hình: N | Tỉ lệ 1/30.000.000 nghĩa là rất hiếm, trái với "phổ biến". Mô hình phải hiểu ý nghĩa của con số (thẻ NUM). |
| 4 | Theo Hancinema, Hye Kyo vẫn giữ được sức hút từ sau khi ly hôn Song Joong Ki. | Mối tình của Hye Kyo và Song Joong Ki chính là biểu tượng của sự trường tồn. | C | PhoBERT: E | Hai người đã ly hôn nên mối tình không thể là biểu tượng của sự trường tồn. Cần suy luận một bước từ "ly hôn". |
| 5 | Sau khi bình tĩnh lại, Tang quyết định đệ đơn ly hôn, hôm 3/3. | Anh Tang đã quyết định ly thân với vợ mặc dù rất tức giận. | C | PhoBERT: E | "Ly hôn" khác "ly thân", và "sau khi bình tĩnh lại" trái với "rất tức giận". Hai câu cùng chủ đề nên mô hình coi là kéo theo. |
| 6 | Nếu gia đình hai bên tổ chức đám cưới cho hai cháu, về mặt pháp lý có vấn đề gì không? | Gia đình muốn tổ chức đám cưới cho hai cháu nhưng không hiểu rõ về pháp lý. | E | PhoBERT: N; M1: C | Premise là câu hỏi; người hỏi muốn biết về pháp lý tức là chưa hiểu rõ. Mô hình phải suy ra ý định ẩn trong câu hỏi. M1 thấy từ "không" nên đoán C. |
| 7 | Khả năng thứ hai là Toyota Corolla Cross. | Mẫu xe thứ hai là Toyota Corolla Cross. | N | PhoBERT S2: C; S1: E; S3: N (đúng) | "Khả năng" chỉ một phương án dự đoán, khác "mẫu xe" đã có. Độ trùng từ 0,6: PhoBERT S1 đoán E theo quy luật của XNLI, S2 đoán C theo quy luật ngược của ViANLI, chỉ S3 đúng. |
| 8 | Aubrey Plaza, sinh năm 1984, là diễn viên người Mỹ gốc Puerto Rica. | Aubrey Plaza đến năm 1990 thì được 6 tuổi. | E | PhoBERT: N; M1, M2: E | Cần tính 1990 − 1984 = 6. M1, M2 "đúng" không phải nhờ tính mà nhờ quy luật trùng ít từ thì là entailment. |
| 9 | Chỉ kiểm soát bóng 37%, Chelsea vẫn tạo nhiều cơ hội ghi bàn hơn Real. | Real kiểm soát bóng 63%, phần còn lại là của Chelsea. | E | PhoBERT: C | Cần tính 100% − 37% = 63%. Mô hình thấy hai con số khác nhau nên đoán mâu thuẫn. |
| 10 | Taylor Swift hẹn hò diễn viên người Anh - Joe Alwyn - từ tháng 5/2017. | Joe Alwyn là chồng của Taylor Swift. | N | PhoBERT: E; M6: E | Hẹn hò không cho biết hai người đã kết hôn hay chưa, nên "chồng" là thông tin mới (thẻ SPEC). |

Từ Bảng 5.3 có thể thấy PhoBERT đúng ở những câu mà mô hình phải đối chiếu từng chi tiết giữa hai câu: nhận ra từ phủ định nào phủ định điều gì (mẫu 1, 5), nhận ra lượng từ "chỉ" làm đổi nhãn (mẫu 6, 8), phân biệt "trông giống" với "là" (mẫu 3) và hiểu cách diễn đạt lại ít trùng từ (mẫu 2, 7). Ở chính những mẫu này, các mô hình cổ điển chủ yếu dựa vào độ trùng từ và sự có mặt của từ phủ định: M2 đoán entailment cho 6/10 mẫu, và M1 đoán contradiction chỉ vì thấy từ "không" (mẫu 10). Điều này khớp với lợi thế của việc đọc hai câu cùng lúc bằng self-attention đã nêu ở mục 3.2.

Bảng 5.4 cho thấy các lỗi của PhoBERT tập trung vào bốn nhóm. Thứ nhất là các câu cần tính toán hoặc hiểu ý nghĩa của con số (mẫu 3, 8, 9): mô hình không làm phép trừ và thường coi hai con số khác nhau là mâu thuẫn. Thứ hai là các câu cần kiến thức nền, thành ngữ hoặc suy luận một bước (mẫu 2, 4, 6). Thứ ba là các câu đổi vai hoặc đổi hành động nhưng giữ nguyên chủ đề (mẫu 1, 5), trong đó mẫu 1 làm sai mọi mô hình. Thứ tư là các câu mà mô hình bị ảnh hưởng bởi quy luật trùng từ của dữ liệu huấn luyện (mẫu 7, 10). Mẫu 7 minh họa rõ cả hai chiều của quy luật này: cùng một cặp câu, PhoBERT học trên XNLI đoán entailment, học trên ViANLI đoán contradiction, và chỉ khi học chuyển tiếp (S3) mới đoán đúng neutral. Ngoài ra, mẫu 8 cho thấy một dự đoán đúng chưa chắc phản ánh suy luận đúng: M1 và M2 đoán đúng nhãn entailment nhưng chỉ nhờ quy luật trùng ít từ, chứ không phải nhờ tính được tuổi. Trên toàn tập kiểm tra ViANLI, có 53 câu (5%) mà mọi mô hình đều sai ở mọi lần chạy, phần lớn thuộc hai nhóm đầu: cần tính toán hoặc cần kiến thức nền.

### 5.5. Thử cải thiện kết quả

Sau khi thấy các mô hình M1–M5 đều gặp khó trên ViANLI, nhóm thử bốn hướng cải thiện. Hướng thứ nhất là dùng mô hình đã học NLI từ trước (M6). Sau khi tinh chỉnh thêm trên ViANLI, M6 đạt 47,7 ± 0,9%, cao hơn PhoBERT 3,3 điểm; kiểm định t trên ba lần chạy cho p = 0,049; kiểm định bootstrap trên từng câu kiểm tra cho khoảng tin cậy 95% của chênh lệch là 0,1 đến 6,6 điểm, tức chênh lệch có ý nghĩa nhưng sát ngưỡng. Đáng chú ý, ngay cả khi chưa học ViANLI, M6 đã đạt 38,7%, là mô hình duy nhất vượt mức ngẫu nhiên trên ViANLI mà không cần dữ liệu huấn luyện của bộ này.

Hướng thứ hai là kết hợp nhiều mô hình bằng cách bỏ phiếu đa số (ensemble). Các tổ hợp được cố định trước khi xem tập kiểm tra. Kết quả là ensemble gần như không làm tăng độ chính xác trên ViANLI (46,3–48,5% so với 47,7 ± 0,9% của M6 dùng riêng; chênh lệch nằm trong mức dao động giữa các seed), vì các mô hình yếu hơn thường cùng sai ở những câu giống nhau. Chỉ có tổ hợp PhoBERT S3, XLM-R S3 và M6 tăng nhẹ trên ViNLI (72,3% so với 70,9%).

Hướng thứ ba là dùng mô hình ngôn ngữ lớn (M7) mà không huấn luyện. Khi không có ví dụ mẫu, M7 kém các mô hình được tinh chỉnh (63,0% trên XNLI, 42,7% trên ViANLI) và lệch nhiều về nhãn neutral. Khi được cho 6 ví dụ mẫu, M7 đạt 45,9 ± 0,2% trên ViANLI, ngang PhoBERT (p = 0,25; bootstrap cũng không phân biệt được), và 72,7 ± 1,0% trên ViNLI, cao nhất trong các mô hình có dùng dữ liệu ViANLI (M6 chưa tinh chỉnh đạt 74,1%). Đổi lại, M7 dự đoán chậm hơn PhoBERT khoảng 150 lần. Ngoài ra, M7 không dùng quy luật trùng từ của ViANLI: ở nhóm câu trùng ít từ, M7 chỉ đúng 38,6%, trong khi các mô hình học trên ViANLI đạt 47–58% ở nhóm này nhờ quy luật đó.

Hướng thứ tư là khử thiên lệch (debiasing): buộc mô hình bỏ quy luật trùng từ thay vì tìm cách tăng điểm trực tiếp. Khi huấn luyện PhoBERT ở S1, nhóm ghép thêm một mô hình thiên lệch chỉ dùng 5 đặc trưng bề mặt của M1 (product of experts). Mô hình thiên lệch hấp thụ những câu đoán được nhờ trùng từ, nên PhoBERT phải học từ các câu còn lại; khi dự đoán chỉ dùng PhoBERT. Kết quả trên ViANLI tăng từ 28,0% lên 32,8% (macro-F1 tăng 4,5 điểm, p = 0,004), riêng nhóm câu trùng nhiều từ tăng từ 21,3% lên 27,2%, trong khi XNLI chỉ giảm 0,6 điểm và ViNLI không đổi. Dù vậy, mô hình vẫn dưới mức ngẫu nhiên trên ViANLI. Khi kết hợp với học chuyển tiếp (S3), khử thiên lệch không làm tăng điểm trên ViANLI (44,8% và 43,1% so với 44,6% của PhoBERT S3). Tuy nhiên, khi khử thiên lệch ở cả hai giai đoạn, độ chính xác trên ViNLI tăng lên 72,3% (tăng 2,4 điểm, có ý nghĩa thống kê), chủ yếu ở nhóm câu trùng nhiều từ (từ 54,7% lên 64,0%).

Từ bốn thử nghiệm trên, nhóm rút ra rằng cách cải thiện hiệu quả là tận dụng kiến thức NLI có sẵn từ dữ liệu lớn và đa dạng (M6), hoặc dùng mô hình ngôn ngữ lớn kèm một vài ví dụ (M7), chứ không phải ghép các mô hình đã có lại với nhau. Thí nghiệm khử thiên lệch còn xác nhận quy luật trùng từ là một nguyên nhân thật khiến mô hình học trên XNLI làm kém trên ViANLI. Loại bỏ tương quan này giúp mô hình tổng quát tốt hơn sang văn bản tiếng Việt gốc, nhưng không thay được dữ liệu đối kháng.

### 5.6. Hạn chế và hướng phát triển 

Đồ án còn một số hạn chế. Thứ nhất, do giới hạn GPU trên Google Colab, nhóm chỉ dùng 100.000 trong 392.702 cặp câu huấn luyện của XNLI, nên kết quả ở kịch bản S1 có thể thấp hơn khi dùng toàn bộ dữ liệu. Thứ hai, mỗi mô hình chỉ chạy ba seed và tập kiểm tra ViANLI chỉ có 1.000 câu, nên các chênh lệch dưới khoảng 3 điểm trên ViANLI không kết luận được (kiểm định bootstrap). Thứ ba, các nhóm câu dùng trong phân tích lỗi (có phủ định, có số, độ trùng từ cao hay thấp) được gắn tự động bằng luật chứ chưa được gắn thủ công trên toàn bộ tập kiểm tra. Thứ tư, ViANLI có lỗ hổng trong cách chia dữ liệu (mục 2.2), nên các kết quả trên ViANLI cần được đọc kèm hạn chế này. Cuối cùng, M6 và M7 sử dụng kiến thức và dữ liệu từ bên ngoài, nên việc so sánh chúng với M1–M5 là so sánh cách tiếp cận chứ không chỉ so sánh kiến trúc mô hình.

Từ các kết quả và hạn chế trên, nhóm đề xuất một số hướng phát triển. Một là khử thiên lệch mạnh hơn: nhóm đã thử product of experts với mô hình thiên lệch 5 đặc trưng (mục 5.5); có thể dùng mô hình thiên lệch học được hoặc huấn luyện lâu hơn (M4P S3 vẫn đang tăng ở epoch cuối). Hai là tăng lượng dữ liệu đối kháng tiếng Việt, ví dụ dùng mô hình ngôn ngữ lớn sinh thêm cặp câu rồi kiểm tra thủ công. Ba là tinh chỉnh mô hình ngôn ngữ lớn trên ViANLI bằng các kỹ thuật tiết kiệm tài nguyên như LoRA. Bốn là bổ sung khả năng tính toán (so sánh số, tính tuổi, đổi đơn vị) cho nhóm 53 câu mà mọi mô hình đều dự đoán sai, phần lớn trong số đó cần phép tính hoặc kiến thức nền.

## Kết luận

Đồ án đã xây dựng và so sánh một loạt mô hình cho bài toán suy luận ngôn ngữ tự nhiên tiếng Việt, từ mô hình nhãn đa số, mô hình phân loại với đặc trưng thủ công, mô hình dùng word embedding, BiLSTM, đến các mô hình Transformer PhoBERT và XLM-R, cùng hai mô hình thử nghiệm thêm là mDeBERTa đã học NLI và mô hình ngôn ngữ lớn Qwen2.5. Các mô hình được huấn luyện trên XNLI tiếng Việt và ViANLI, rồi được đánh giá trên ba tập kiểm tra XNLI, ViANLI và ViNLI theo ba kịch bản. Bên cạnh đó, nhóm phân tích thủ công 50 mẫu để hiểu đặc điểm của dữ liệu.

Kết quả cho thấy ba điểm chính. Thứ nhất, mô hình học trên dữ liệu dịch máy vẫn dùng tốt cho văn bản tiếng Việt gốc (PhoBERT đạt 71,2% trên ViNLI) nhưng thất bại trên dữ liệu đối kháng, thấp hơn cả mức đoán ngẫu nhiên trên ViANLI. Thứ hai, phần lớn hiệu năng trên ViANLI đến từ các quy luật bề mặt như độ trùng từ giữa hai câu, và các quy luật này đảo chiều giữa các bộ dữ liệu, nên một mô hình đạt điểm cao trên một bộ chưa chắc đã thật sự suy luận. Thí nghiệm khử thiên lệch cho thấy quy luật trùng từ là một nguyên nhân thật: loại bỏ tương quan này giúp tăng điểm trên ViANLI ở kịch bản S1 và tăng điểm trên ViNLI ở kịch bản S3. Thứ ba, học chuyển tiếp từ XNLI giúp mô hình giữ được kiến thức chung nhưng không tăng điểm trên ViANLI; kết quả tốt nhất (47,7% với M6) chỉ đạt được khi tận dụng một lượng lớn dữ liệu NLI đa dạng, có cả dữ liệu đối kháng. Kết quả của nhóm khớp với số liệu công bố trong khoảng 1–2 điểm, cho thấy cách cài đặt và đánh giá là đáng tin cậy.

Các hướng phát triển tiếp theo gồm khử thiên lệch mạnh hơn trong quá trình huấn luyện, tăng lượng dữ liệu đối kháng tiếng Việt, và bổ sung khả năng tính toán cũng như kiến thức nền cho nhóm câu mà mọi mô hình hiện tại đều dự đoán sai.

## Tài liệu tham khảo


[1] S. R. Bowman, G. Angeli, C. Potts, and C. D. Manning, "A large annotated corpus for learning natural language inference," in Proc. EMNLP, 2015.

[2] T. V. Huynh, K. V. Nguyen, and N. L.-T. Nguyen, "ViANLI: Adversarial natural language inference for Vietnamese," Expert Systems with Applications, 2025.

[3] A. Williams, N. Nangia, and S. R. Bowman, "A broad-coverage challenge corpus for sentence understanding through inference," in Proc. NAACL-HLT, 2018.

[4] A. Conneau, R. Rinott, G. Lample, A. Williams, S. R. Bowman, H. Schwenk, and V. Stoyanov, "XNLI: Evaluating cross-lingual sentence representations," in Proc. EMNLP, 2018.

[5] Y. Nie, A. Williams, E. Dinan, M. Bansal, J. Weston, and D. Kiela, "Adversarial NLI: A new benchmark for natural language understanding," in Proc. ACL, 2020.

[6] T. V. Huynh, K. V. Nguyen, and N. L.-T. Nguyen, "ViNLI: A Vietnamese corpus for studies on open-domain natural language inference," in Proc. COLING, 2022.

[7] A. Conneau, D. Kiela, H. Schwenk, L. Barrault, and A. Bordes, "Supervised learning of universal sentence representations from natural language inference data," in Proc. EMNLP, 2017.

[8] D. Q. Nguyen and A. T. Nguyen, "PhoBERT: Pre-trained language models for Vietnamese," in Findings of EMNLP, 2020.

[9] A. Conneau, K. Khandelwal, N. Goyal, V. Chaudhary, G. Wenzek, F. Guzmán, E. Grave, M. Ott, L. Zettlemoyer, and V. Stoyanov, "Unsupervised cross-lingual representation learning at scale," in Proc. ACL, 2020.

[10] A. Poliak, J. Naradowsky, A. Haldar, R. Rudinger, and B. Van Durme, "Hypothesis only baselines in natural language inference," in Proc. *SEM, 2018.

[11] S. Gururangan, S. Swayamdipta, O. Levy, R. Schwartz, S. R. Bowman, and N. A. Smith, "Annotation artifacts in natural language inference data," in Proc. NAACL-HLT, 2018.

[12] E. Grave, P. Bojanowski, P. Gupta, A. Joulin, and T. Mikolov, "Learning word vectors for 157 languages," in Proc. LREC, 2018.

[13] S. Hochreiter and J. Schmidhuber, "Long short-term memory," Neural Computation, vol. 9, no. 8, pp. 1735–1780, 1997.

[14] A. Vaswani, N. Shazeer, N. Parmar, J. Uszkoreit, L. Jones, A. N. Gomez, Ł. Kaiser, and I. Polosukhin, "Attention is all you need," in Proc. NeurIPS, 2017.

[15] Y. Liu, M. Ott, N. Goyal, J. Du, M. Joshi, D. Chen, O. Levy, M. Lewis, L. Zettlemoyer, and V. Stoyanov, "RoBERTa: A robustly optimized BERT pretraining approach," arXiv:1907.11692, 2019.

[16] T. Vu, D. Q. Nguyen, D. Q. Nguyen, M. Dras, and M. Johnson, "VnCoreNLP: A Vietnamese natural language processing toolkit," in Proc. NAACL-HLT (Demonstrations), 2018.

[17] P. He, X. Liu, J. Gao, and W. Chen, "DeBERTa: Decoding-enhanced BERT with disentangled attention," in Proc. ICLR, 2021.

[18] P. He, J. Gao, and W. Chen, "DeBERTaV3: Improving DeBERTa using ELECTRA-style pre-training with gradient-disentangled embedding sharing," in Proc. ICLR, 2023.

[19] M. Laurer, W. van Atteveldt, A. Casas, and K. Welbers, "Less annotating, more classifying: Addressing the data scarcity issue of supervised machine learning with deep transfer learning and BERT-NLI," Political Analysis, 2024.

[20] Qwen Team, "Qwen2.5 technical report," arXiv:2412.15115, 2024.

[21] D. Jurafsky and J. H. Martin, Speech and Language Processing, 3rd ed. draft, 2024. [Online]. Available: [https://web.stanford.edu/~jurafsky/slp3/](https://web.stanford.edu/~jurafsky/slp3/) 

[22] C. Clark, M. Yatskar, and L. Zettlemoyer, "Don't Take the Easy Way Out: Ensemble Based Methods for Avoiding Known Dataset Biases," in Proc. 2019 Conf. Empirical Methods in Natural Language Processing and 9th Int. Joint Conf. Natural Language Processing (EMNLP-IJCNLP), Hong Kong, China, 2019, pp. 4069–4082, doi: 10.18653/v1/D19-1418.

[23] H. He, S. Zha, and H. Wang, "Unlearn Dataset Bias in Natural Language Inference by Fitting the Residual," in Proc. 2nd Workshop on Deep Learning Approaches for Low-Resource NLP (DeepLo 2019), Hong Kong, China, 2019, pp. 132–142, doi: 10.18653/v1/D19-6115.

[24] J. R. Landis and G. G. Koch, "The Measurement of Observer Agreement for Categorical Data," Biometrics, vol. 33, no. 1, pp. 159–174, 1977, doi: 10.2307/2529310.

## Phụ lục A. Tổ chức mã nguồn và tái lập kết quả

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

<div align="center">

**ĐẠI HỌC QUỐC GIA THÀNH PHỐ HỒ CHÍ MINH**<br>
**TRƯỜNG ĐẠI HỌC CÔNG NGHỆ THÔNG TIN**<br>
**KHOA HỆ THỐNG THÔNG TIN**

# SUY LUẬN NGÔN NGỮ TỰ NHIÊN TIẾNG VIỆT TRÊN XNLI, ViANLI VÀ ViNLI

**Đồ án môn học Xử lý ngôn ngữ tự nhiên - CS221**

Giảng viên hướng dẫn: TS. Nguyễn Trọng Chỉnh

Nhóm sinh viên thực hiện:<br>
Ngô Nhật Quân - 23521258<br>
Trương Thanh Quang - 23521295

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
  - [3.2. Các mô hình thực nghiệm](#32-các-mô-hình-thực-nghiệm)
  - [3.3. Các kịch bản thí nghiệm S1-S3](#33-các-kịch-bản-thí-nghiệm-s1-s3)
  - [3.4. Phương pháp đánh giá](#34-phương-pháp-đánh-giá)
- [4. Cài đặt và đánh giá](#4-cài-đặt-và-đánh-giá)
  - [4.1. Môi trường thực nghiệm](#41-môi-trường-thực-nghiệm)
  - [4.2. Dữ liệu và kịch bản](#42-dữ-liệu-và-kịch-bản)
  - [4.3. Độ đo và kiểm định thống kê](#43-độ-đo-và-kiểm-định-thống-kê)
  - [4.4. Siêu tham số và cách chọn](#44-siêu-tham-số-và-cách-chọn)
  - [4.5. Kết quả chính](#45-kết-quả-chính)
  - [4.6. Chi phí tính toán](#46-chi-phí-tính-toán)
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
- [Phụ lục B. Hai mươi mẫu diễn giải dự đoán của PhoBERT-base (S2)](#phụ-lục-b-hai-mươi-mẫu-diễn-giải-dự-đoán-của-phobert-base-s2)

---

## Bảng phân công

**Bảng 0.1.** *Phân công công việc* 

| Hạng mục | Thành viên A (Trương Thanh Quang) | Thành viên B (Ngô Nhật Quân) |
|---|---|---|
| Dữ liệu | Thống kê mô tả (EDA), kiểm tra chất lượng dữ liệu | Khung mã nguồn chung, tải và chuẩn hóa dữ liệu, tách từ, bổ sung ViNLI |
| Phân tích thủ công 50 mẫu | Gán nhãn độc lập đủ 50 mẫu; gắn thẻ 25 mẫu | Gán nhãn độc lập đủ 50 mẫu; gắn thẻ 25 mẫu; xây dựng bộ thẻ hiện tượng |
| Mô hình | Nhãn đa số, TF-IDF + LR, mô hình chỉ dùng hypothesis, khảo sát loại bỏ đặc trưng (ablation); chạy nhiều seed cho fastText + FFNN và BiLSTM; chạy mDeBERTa-v3 và Qwen2.5-7B | fastText + FFNN, BiLSTM, PhoBERT, XLM-R; cài đặt mDeBERTa-v3 và Qwen2.5-7B; tổ hợp mô hình (ensemble) |
| Thí nghiệm bổ sung | Chạy khử thiên lệch PoE và bổ sung seed cho PhoBERT ở kịch bản S1 | Cài đặt khử thiên lệch PoE; bổ sung seed cho fastText + FFNN, BiLSTM và XLM-R; khử thiên lệch PoE kết hợp học chuyển giao (S3); kiểm định bootstrap và McNemar |
| Phân tích lỗi | So sánh mô hình chỉ dùng hypothesis với TF-IDF + LR, phân tích lỗi mô hình cổ điển | Phân tích lỗi PhoBERT và XLM-R |
| Báo cáo | Mục 1, 2, 3, 5; ghép báo cáo | Mục 4; kiểm tra tái lập, đối chiếu số liệu |
| Slide và thuyết trình | Slide phần A (bài toán, dữ liệu, mô hình cổ điển) | Slide phần B (mô hình nơron, kết quả) |
| Làm chung | Họp lên kế hoạch, đọc bài báo, tính Cohen's kappa, rà soát chéo mã nguồn và báo cáo, chốt số liệu, tập thuyết trình, nộp bài | - |

## 1. Giới thiệu bài toán

### 1.1. Bài toán suy luận ngôn ngữ tự nhiên

Suy luận ngôn ngữ tự nhiên (Natural Language Inference - NLI) là bài toán xác định quan hệ ngữ nghĩa giữa hai câu. Đầu vào của bài toán là một cặp câu gồm câu tiền đề (premise) và câu giả thuyết (hypothesis). Đầu ra là một nhãn cho biết, dựa trên nội dung của premise, có thể kết luận gì về tính đúng sai của hypothesis.

Theo định nghĩa được dùng khi xây dựng bộ dữ liệu SNLI (Bowman và cộng sự, 2015) [1], nếu một người đọc coi premise là đúng thì quan hệ giữa hai câu thuộc một trong ba trường hợp. Kéo theo (entailment): hypothesis chắc chắn hoặc gần như chắc chắn đúng. Mâu thuẫn (contradiction): hypothesis chắc chắn sai, tức là hai câu không thể cùng đúng. Trung lập (neutral): thông tin trong premise không đủ để khẳng định hypothesis đúng hay sai.

Như vậy, NLI có thể phát biểu dưới dạng bài toán phân loại ba lớp: cần tìm một hàm f(premise, hypothesis) → {entailment, neutral, contradiction}. Bài toán này gần với phân loại văn bản ở chương 1 của môn học. Điểm khác là đối tượng cần phân loại không phải một văn bản riêng lẻ mà là một cặp câu, nên mô hình phải xét được mối liên hệ giữa hai câu chứ không chỉ nội dung của từng câu. Bảng 1.1 minh họa ba nhãn bằng các mẫu lấy từ tập huấn luyện của ViANLI.

**Bảng 1.1.** *Ví dụ ba nhãn NLI trong tập huấn luyện ViANLI*

| Nhãn | Premise | Hypothesis |
|---|---|---|
| entailment | Trái với trận đấu khó khăn ở vòng hai gặp Taylor Fritz, Novak Djokovic áp đảo Alejandro Davidovich Fokina cả trận. | Novak Djokovic thắng Alejandro Davidovich Fokina một cách dễ dàng. |
| neutral | Vài năm gần đây, Bezos tăng tốc bán cổ phiếu. | Bezos giao dịch cổ phiếu một cách chóng mặt hơn các mã khác. |
| contradiction | Báo chí vài năm trước từng đăng tin Zhang bỏ mức lương hàng triệu đôla mỗi năm để về làm thầy giáo cho một trường cao đẳng ở quê nhà. | Zhang bỏ làm thầy giáo cho một trường cao đẳng để đi làm với mức lương hàng triệu đôla mỗi năm. |

Ở mẫu thứ nhất, việc Djokovic "áp đảo cả trận" cho phép suy ra anh "thắng một cách dễ dàng", nên nhãn là entailment. Ở mẫu thứ hai, premise chỉ cho biết Bezos bán cổ phiếu nhanh hơn trước, không so sánh với các mã cổ phiếu khác, nên không xác định được hypothesis đúng hay sai (neutral). Ở mẫu thứ ba, hypothesis dùng gần như toàn bộ từ ngữ của premise nhưng đảo ngược thứ tự hai việc: Zhang bỏ lương cao để đi dạy chứ không phải bỏ dạy để đi làm lương cao, nên hai câu mâu thuẫn (contradiction). Mẫu này cũng cho thấy chỉ dựa vào mức độ trùng từ thì không đủ để giải bài toán NLI.

### 1.2. Ứng dụng

NLI được xem là một năng lực nền của hiểu ngôn ngữ, vì nhiều bài toán thực tế có thể quy về câu hỏi "từ văn bản này có suy ra được phát biểu kia hay không". Thứ nhất, trong hệ thống hỏi đáp (question answering), NLI giúp kiểm tra câu trả lời có thật sự được suy ra từ đoạn văn chứa thông tin hay không, thay vì chỉ trùng từ khóa với câu hỏi. Thứ hai, trong kiểm chứng thông tin (fact-checking), một phát biểu cần kiểm tra được đối chiếu với các bằng chứng thu thập được; nếu bằng chứng kéo theo phát biểu thì phát biểu được ủng hộ, còn nếu bằng chứng mâu thuẫn với phát biểu thì phát biểu bị bác bỏ. Thứ ba, NLI được dùng để kiểm tra mức độ trung thành của văn bản do mô hình sinh ra. Khi một mô hình ngôn ngữ lớn trả lời dựa trên tài liệu truy xuất được (Retrieval-Augmented Generation - RAG) hoặc khi tóm tắt văn bản, mỗi câu trong kết quả có thể được xem như một hypothesis và tài liệu gốc là premise; những câu không được tài liệu gốc kéo theo là dấu hiệu mô hình sinh thông tin không có cơ sở (hallucination). Cuối cùng, NLI còn cho phép phân loại văn bản không cần dữ liệu gán nhãn cho từng lớp (zero-shot classification): mỗi nhãn được viết thành một hypothesis, chẳng hạn "Văn bản này nói về thể thao", và nhãn nào được dự đoán là entailment với xác suất cao nhất sẽ được chọn.

### 1.3. Thách thức

Mặc dù có thể phát biểu như một bài toán phân loại, NLI khó hơn nhiều so với phân loại văn bản thông thường vì những lý do sau.

Cần hiểu nghĩa thay vì so khớp từ. Hai câu có nhiều từ trùng nhau chưa chắc có quan hệ kéo theo. Ở mẫu thứ ba trong Bảng 1.1, hypothesis dùng lại gần như toàn bộ từ ngữ của premise nhưng đảo thứ tự hai hành động, khiến hai câu mâu thuẫn. Một mô hình chỉ dựa vào mức độ trùng từ sẽ dễ dự đoán sai những trường hợp như vậy.

Nhiều hiện tượng ngôn ngữ khó. Nhãn của một cặp câu có thể bị quyết định bởi một từ phủ định, một lượng từ như "hầu hết", "chỉ", một con số hay mốc thời gian, hoặc một đại từ cần xác định đang chỉ đối tượng nào trong premise. Ví dụ, với premise "Vài năm gần đây, Bezos tăng tốc bán cổ phiếu." và hypothesis "Gia tốc tuồn cổ phiếu ra ngoài không thể vượt qua ngưỡng 0." (ViANLI, tập train), mô hình phải hiểu cụm phủ định "không thể vượt qua ngưỡng 0" đồng nghĩa với việc không tăng tốc, mới kết luận được hai câu mâu thuẫn.

Cần kiến thức nền. Có những cặp câu không thể gán nhãn nếu chỉ dựa vào nội dung hai câu, mà cần kiến thức bên ngoài, chẳng hạn phải biết "thành phố Cảng" là cách gọi khác của Hải Phòng.

Thiên lệch từ quá trình gán nhãn (annotation artifacts). Khi tự viết hypothesis, người gán nhãn thường để lại những quy luật bề mặt, ví dụ hay dùng từ phủ định cho câu mâu thuẫn. Vì vậy, trên nhiều bộ dữ liệu, mô hình có thể đoán đúng nhãn mà chỉ cần nhìn hypothesis: trên SNLI, mô hình chỉ dùng hypothesis đạt độ chính xác 69,0% (Poliak và cộng sự, 2018) [10] và 67,0% với bộ phân loại fastText (Gururangan và cộng sự, 2018) [11], trong khi đoán ngẫu nhiên chỉ đạt khoảng 33%. Điều này có nghĩa là điểm số cao chưa chắc phản ánh khả năng suy luận thực sự của mô hình.

Thách thức riêng của tiếng Việt. Dữ liệu NLI tiếng Việt gốc còn ít. Bộ XNLI tiếng Việt có tập huấn luyện được dịch máy từ tiếng Anh nên chứa nhiều câu dịch thiếu tự nhiên hoặc sai nghĩa: khi phân tích thủ công 25 mẫu XNLI, nhóm ghi nhận 13/25 mẫu (khoảng 52%) có lỗi dịch. Bên cạnh đó, tiếng Việt được viết theo âm tiết và một từ có thể gồm nhiều âm tiết (ví dụ "học sinh"), nên các mô hình như PhoBERT cần bước tách từ bằng công cụ tách từ VnCoreNLP [16] trước khi xử lý.

Dữ liệu đối kháng (adversarial data). ViANLI được xây dựng bằng cách để người gán nhãn viết những cặp câu khiến các mô hình mạnh dự đoán sai. Do đó, mô hình tốt nhất được công bố trong bài ViANLI chỉ đạt 47,3% độ chính xác trên tập test ([2], Bảng 10), trong khi các mô hình này đạt khoảng 65-83% trên bộ ViNLI [6]. Khoảng cách này cho thấy các mô hình hiện nay vẫn chưa thực sự vững trước những mẫu đối kháng được thiết kế nhằm thử thách tính bền vững của mô hình.

### 1.4. Công trình liên quan

Các bộ dữ liệu NLI. Bộ dữ liệu NLI quy mô lớn đầu tiên là SNLI (Bowman và cộng sự, 2015) [1], gồm khoảng 570 nghìn cặp câu tiếng Anh. Premise trong SNLI là chú thích mô tả ảnh, còn hypothesis do người gán nhãn tự viết cho từng nhãn. Vì SNLI chỉ có một thể loại văn bản, MultiNLI (Williams và cộng sự, 2018) [3] được xây dựng theo cùng quy trình nhưng mở rộng sang nhiều thể loại khác nhau như hội thoại, tin tức hay tiểu thuyết, với khoảng 433 nghìn cặp câu. Từ MultiNLI, XNLI [4] mở rộng bài toán sang 15 ngôn ngữ, trong đó có tiếng Việt: tập phát triển và tập kiểm tra được người dịch thủ công, còn tập huấn luyện là bản dịch máy. Đây cũng là lý do XNLI tiếng Việt chứa nhiều lỗi dịch như đã nêu ở mục 1.3. Khi các mô hình đạt điểm rất cao trên những bộ dữ liệu này, ANLI [5] đề xuất cách thu thập dữ liệu đối kháng: người gán nhãn viết hypothesis sao cho một mô hình mạnh dự đoán sai, quá trình lặp lại qua nhiều vòng với mô hình ngày càng mạnh hơn. Với tiếng Việt, ViNLI [6] là bộ dữ liệu NLI được xây dựng trực tiếp từ các bài báo tiếng Việt, gồm khoảng 30 nghìn cặp câu, còn ViANLI [2] áp dụng phương pháp của ANLI để tạo bộ dữ liệu đối kháng đầu tiên cho tiếng Việt.

Các hướng tiếp cận mô hình. Những nghiên cứu ban đầu dùng bộ phân loại với các đặc trưng được thiết kế thủ công, chẳng hạn mức độ trùng từ giữa hai câu, sự xuất hiện của từ phủ định hay chênh lệch độ dài; chính bài SNLI [1] cũng dùng một mô hình như vậy làm mức cơ sở. Hướng tiếp theo là mã hóa từng câu thành một vector rồi so sánh hai vector. Tiêu biểu là InferSent [7], mã hóa câu bằng BiLSTM kết hợp max-pooling, sau đó ghép hai vector u, v thành [u, v, |u − v|, u * v] để đưa vào bộ phân loại. Hiện nay, cách tiếp cận phổ biến nhất là tinh chỉnh các mô hình Transformer đã được tiền huấn luyện trên lượng lớn văn bản, đưa cả hai câu vào cùng một chuỗi đầu vào để mô hình xét được mối liên hệ giữa từng từ của hai câu. Với tiếng Việt, PhoBERT [8] là mô hình đơn ngữ được tiền huấn luyện trên dữ liệu tiếng Việt đã tách từ, còn XLM-R [9] là mô hình đa ngữ được tiền huấn luyện đồng thời trên khoảng 100 ngôn ngữ.

Hiện tượng lộ nhãn qua hypothesis. Poliak và cộng sự [10] cùng Gururangan và cộng sự [11] chỉ ra rằng trên SNLI và MultiNLI, một mô hình chỉ nhìn hypothesis mà không cần premise vẫn đạt độ chính xác cao hơn hẳn mức ngẫu nhiên. Nguyên nhân là người gán nhãn để lại các dấu vết có quy luật khi viết hypothesis, ví dụ hay dùng từ phủ định cho câu mâu thuẫn hoặc thêm chi tiết mới cho câu trung lập. Phát hiện này cho thấy cần kiểm tra xem mô hình có thật sự suy luận hay chỉ học các dấu vết đó, và cũng là một động lực để xây dựng các bộ dữ liệu đối kháng như ANLI và ViANLI.

Vị trí của đồ án. Đồ án kế thừa các hướng trên theo bốn cách. Thứ nhất, đồ án triển khai nhiều mô hình từ đơn giản đến phức tạp, đại diện cho ba hướng tiếp cận là đặc trưng thủ công, mã hóa câu theo kiểu InferSent và Transformer tiền huấn luyện, giúp so sánh chúng trên cùng dữ liệu tiếng Việt. Thứ hai, biến thể chỉ dùng hypothesis áp dụng ý tưởng của Poliak và Gururangan để kiểm tra mức độ lộ nhãn trên XNLI và ViANLI. Thứ ba, khác với bài ViANLI vốn chủ yếu báo cáo kết quả của các mô hình Transformer, đồ án so sánh thêm các mô hình cổ điển, đánh giá chéo giữa dữ liệu dịch máy, dữ liệu tiếng Việt gốc và dữ liệu đối kháng, đồng thời phân tích thủ công các mẫu dữ liệu để giải thích kết quả. Thứ tư, đồ án thử nghiệm thêm hai hướng chưa có trong bài ViANLI là dùng mô hình đã học NLI từ trước (mDeBERTa-v3) và dùng mô hình ngôn ngữ lớn thông qua prompting với Qwen2.5-7B.

### 1.5. Mục tiêu và câu hỏi nghiên cứu

Mục tiêu của đồ án là xây dựng và so sánh nhiều mô hình từ đơn giản đến phức tạp cho bài toán NLI tiếng Việt (danh sách và chi tiết từng mô hình được trình bày ở mục 3), nhằm đánh giá lợi ích của từng cách biểu diễn cặp câu. Bên cạnh đó, để thử cải thiện kết quả trên dữ liệu đối kháng, nhóm thử nghiệm thêm mô hình đã học NLI đa ngữ quy mô lớn (mDeBERTa-v3), mô hình ngôn ngữ lớn sử dụng thông qua prompting (Qwen2.5-7B), tổ hợp mô hình (ensemble) và kỹ thuật khử thiên lệch. Các mô hình được huấn luyện trên hai bộ dữ liệu là XNLI (tập con 100.000 cặp câu tiếng Việt) và ViANLI, rồi đánh giá trên ba tập kiểm tra là XNLI, ViANLI và ViNLI.

Đồ án tập trung trả lời ba câu hỏi nghiên cứu, mỗi câu gắn với một kịch bản thí nghiệm được mô tả ở mục 3 và báo cáo kết quả ở mục 4:

- CH1 (S1): Khi huấn luyện trên dữ liệu dịch máy (XNLI tiếng Việt): (a) mô hình có tổng quát tốt sang dữ liệu tiếng Việt gốc (ViNLI) hay không? (b) mô hình hoạt động thế nào trên dữ liệu đối kháng (ViANLI)?

- CH2 (S2): Khi chỉ có một lượng nhỏ dữ liệu đối kháng (8.012 cặp câu trong tập huấn luyện ViANLI): (a) các mô hình đạt hiệu năng đến mức nào? (b) mô hình thật sự suy luận hay chủ yếu học các quy luật bề mặt? (c) mức độ lộ nhãn qua hypothesis giữa XNLI và ViANLI khác nhau ra sao?

- CH3 (S3): Trong thiết lập học chuyển giao (transfer learning) từ XNLI sang ViANLI: (a) học chuyển giao có tốt hơn chỉ huấn luyện trên ViANLI hay không? (b) mô hình đơn ngữ PhoBERT và mô hình đa ngữ XLM-R khác nhau thế nào về hiệu năng và độ ổn định?

Phần còn lại của báo cáo được tổ chức như sau. Mục 2 trình bày các bộ dữ liệu, kết quả thống kê mô tả và phân tích thủ công 50 mẫu. Mục 3 trình bày cơ sở lý thuyết, chi tiết các mô hình và các kịch bản thí nghiệm. Mục 4 mô tả cài đặt thực nghiệm và báo cáo các bảng kết quả đánh giá. Mục 5 nhận xét kết quả, diễn giải các mẫu dự đoán đúng và sai, đồng thời trả lời ba câu hỏi nghiên cứu.

## 2. Ngữ liệu

### 2.1. Các bộ dữ liệu sử dụng

Đồ án sử dụng ba bộ dữ liệu NLI tiếng Việt với vai trò khác nhau: XNLI tiếng Việt đại diện cho dữ liệu lớn nhưng được dịch máy, ViANLI là dữ liệu đối kháng viết trực tiếp bằng tiếng Việt và là bộ dữ liệu chính của đồ án, còn ViNLI chỉ được dùng để kiểm tra khả năng tổng quát hóa sang văn bản tiếng Việt gốc không đối kháng. Bảng 2.1 tóm tắt thông tin của ba bộ dữ liệu.

XNLI tiếng Việt. XNLI [4] được xây dựng bằng cách dịch bộ MultiNLI [3] sang nhiều ngôn ngữ. Với tiếng Việt, tập huấn luyện gồm 392.702 cặp câu được dịch máy, còn tập phát triển (2.490 cặp) và tập kiểm tra (5.010 cặp) do người dịch thủ công. Bộ dữ liệu được phát hành theo giấy phép CC BY-NC 4.0. Do giới hạn GPU trên Google Colab, nhóm chỉ sử dụng 100.000 cặp câu của tập huấn luyện, được lấy mẫu ngẫu nhiên phân tầng theo nhãn một lần duy nhất với seed 42, nhờ đó tỉ lệ ba nhãn được giữ nguyên như bộ gốc.

ViANLI. ViANLI [2] là bộ dữ liệu chính, được dùng trong cả ba kịch bản thí nghiệm. Premise được lấy từ các bài báo trên VnExpress thuộc 13 chủ đề. Người gán nhãn viết hypothesis qua nhiều vòng sao cho mô hình dự đoán sai, tức là dữ liệu mang tính đối kháng. Bộ dữ liệu gồm 8.012 cặp câu huấn luyện, 1.000 cặp phát triển và 1.000 cặp kiểm tra. Về giấy phép, phần mô tả trên Hugging Face ghi CC BY-NC-SA 4.0 trong khi phần metadata ghi MIT; nhóm tuân theo điều khoản chặt hơn, tức chỉ sử dụng cho mục đích phi thương mại.

ViNLI. ViNLI [6] là bộ dữ liệu NLI được xây dựng trực tiếp từ văn bản tiếng Việt và không mang tính đối kháng. Nhóm sử dụng bản đăng lại trên Hugging Face (presencesw/vinli_4_label), chỉ lấy tập kiểm tra và loại bỏ 727 mẫu có nhãn other để đưa về ba nhãn giống hai bộ còn lại, còn lại 2.264 cặp câu. Bộ dữ liệu chỉ được phép dùng cho mục đích nghiên cứu. ViNLI không được dùng để huấn luyện mà chỉ dùng để đánh giá xem mô hình có tổng quát hóa được sang văn bản tiếng Việt gốc hay không. Nhóm đã kiểm tra trùng lặp giữa ViNLI và ViANLI và không tìm thấy cặp câu nào trùng.

**Bảng 2.1.** *Thông tin ba bộ dữ liệu*

| Bộ dữ liệu | Train | Dev | Test | Tỉ lệ E / N / C | Nguồn văn bản | Giấy phép |
|---|---|---|---|---|---|---|
| XNLI tiếng Việt | 100.000 (từ 392.702) | 2.490 | 5.010 | 33,3 / 33,3 / 33,3 (cân bằng ở mọi tập) | MultiNLI dịch sang tiếng Việt | CC BY-NC 4.0 |
| ViANLI | 8.012 | 1.000 | 1.000 | Train: 32,6 / 36,5 / 30,9 · Test: 33,4 / 33,3 / 33,3 | VnExpress, 13 chủ đề | CC BY-NC-SA 4.0 / MIT |
| ViNLI | - | - | 2.264 | Test: 33,1 / 34,3 / 32,6 | Văn bản tiếng Việt gốc | Chỉ dùng cho nghiên cứu |

Ba kịch bản thí nghiệm sử dụng các bộ dữ liệu trên được tóm tắt ở Bảng 2.2.

**Bảng 2.2.** *Các kịch bản thí nghiệm*

| Kịch bản | Dữ liệu huấn luyện | Tập kiểm tra | Mục đích |
|---|---|---|---|
| S1 | XNLI tiếng Việt (100.000 cặp) | XNLI, ViANLI, ViNLI | Mô hình học trên dữ liệu dịch máy có dùng tốt trên dữ liệu tiếng Việt gốc và dữ liệu đối kháng không |
| S2 | ViANLI | ViANLI, ViNLI | Hiệu năng khi chỉ có ít dữ liệu đối kháng |
| S3 | XNLI tiếng Việt, sau đó ViANLI | ViANLI, ViNLI | Học chuyển giao từ bộ lớn sang bộ nhỏ có giúp ích không |

### 2.2. Tiền xử lý và kiểm tra chất lượng dữ liệu

Trước khi đưa vào mô hình, cả ba bộ dữ liệu được xử lý bằng cùng một quy trình tiền xử lý để mọi mô hình dùng chung một phiên bản dữ liệu. Các bước gồm:

1. Chuẩn hóa Unicode về dạng NFC, vì cùng một chữ có dấu trong tiếng Việt có thể được mã hóa theo hai cách khác nhau, khiến hai từ trông giống hệt nhau nhưng bị coi là khác nhau.
2. Giải mã các ký tự HTML như `&quot;` thành dấu ngoặc kép.
3. Loại bỏ khoảng trắng thừa trong câu.
4. Loại bỏ khoảng trắng đứng trước dấu câu. Bước này cần thiết vì khoảng 91% câu trong tập huấn luyện XNLI có dạng "từ ." (dấu câu tách rời khỏi từ), trong khi tập phát triển và tập kiểm tra gần như không có; nếu không chuẩn hóa thì dữ liệu huấn luyện và kiểm tra sẽ khác nhau về hình thức.

Riêng với PhoBERT, dữ liệu còn được tách từ bằng công cụ tách từ VnCoreNLP [16], vì mô hình này được tiền huấn luyện trên văn bản đã tách từ.

Nhóm cũng kiểm tra chất lượng dữ liệu, gồm các cặp câu trùng lặp, câu rỗng, lỗi mã hóa ký tự và trường hợp cùng một cặp câu xuất hiện ở cả tập huấn luyện lẫn tập kiểm tra. Kết quả và cách xử lý được tóm tắt ở Bảng 2.3.

**Bảng 2.3.** *Lỗi dữ liệu và cách xử lý*

| Loại vấn đề | Số lượng | Cách xử lý |
|---|---|---|
| Dấu cách trước dấu câu (XNLI train) | Khoảng 91% câu | Chuẩn hóa ở bước tiền xử lý |
| Chưa chuẩn hóa Unicode NFC (ViANLI) | Khoảng 1,7% câu | Chuẩn hóa về NFC |
| Hai kiểu đặt dấu thanh (hóa / hoá) | Xuất hiện rải rác ở cả ba bộ | Chuyển đổi thống nhất kiểu đặt dấu thanh khi tra word embedding fastText để tránh lệch khóa từ vựng |
| UID của ViANLI chứa mã nhãn | 100% tập dev và test | Không đưa UID vào đặc trưng mô hình; loại bỏ hoàn toàn khỏi tệp gán nhãn độc lập |
| Câu rỗng hoàn toàn | 0 | Không cần xử lý |
| Câu rất ngắn (premise < 3 hoặc hypothesis < 2 âm tiết) | 286 mẫu, đều ở XNLI train | Giữ nguyên: phần lớn là câu hội thoại hợp lệ, chỉ chiếm 0,3% |
| Ký tự lỗi mã hóa (U+FFFD) | 1 mẫu (XNLI train) | Giữ nguyên: nằm trong tên riêng, không ảnh hưởng nhãn |
| Cặp câu trùng lặp trong cùng một tập | XNLI train: 19 cặp; ViANLI test: 1 cặp | Giữ nguyên, do chiếm dưới 0,04%. |
| Cặp câu trùng nhưng khác nhãn | 15 cặp (XNLI train) | Giữ nguyên, ghi nhận là nhiễu nhãn của bản dịch máy |
| Cặp câu test xuất hiện trong train | XNLI 0/5.010; ViANLI 2/1.000; ViNLI 0/2.264 | Giữ nguyên (0,2%), báo cáo minh bạch |
| Premise test xuất hiện trong train | XNLI 0; ViANLI 956/1.000; ViNLI 29/2.264 | Giữ nguyên, phân tích ở đoạn dưới |

Trong quá trình kiểm tra, nhóm ghi nhận hai đặc điểm của ViANLI cần lưu ý khi đánh giá. Thứ nhất, mã định danh UID của mỗi mẫu chứa mã nhãn mà người gán nhãn được yêu cầu tạo ra, và mã này trùng 100% với nhãn trên cả tập phát triển lẫn tập kiểm tra. Vì vậy, nhóm không dùng UID làm đặc trưng và loại bỏ cột này khỏi tệp gán nhãn độc lập ở mục 2.4.

Thứ hai, theo cách chia tập chính thức của bộ dữ liệu ViANLI, có 963/1.000 cặp câu ở tập phát triển và 956/1.000 cặp câu ở tập kiểm tra có premise đã xuất hiện trong tập huấn luyện. Tuy nhiên, chỉ 5,0% ở tập phát triển và 4,5% ở tập kiểm tra mang nhãn trùng với một nhãn mà premise này từng có trong tập huấn luyện. Nguyên nhân là người gán nhãn viết nhiều hypothesis với các nhãn khác nhau cho cùng một premise, rồi các cặp câu được chia theo cách chia tập chính thức của bộ dữ liệu sao cho nhãn ở tập phát triển và tập kiểm tra phần lớn là nhãn còn lại. Hệ quả là một mô hình học thuộc quan hệ "premise → nhãn" sẽ dự đoán gần như ngược. Đây là lý do mô hình Naive Bayes ở kịch bản S2 chỉ đạt macro F1 0,08-0,13 trên tập phát triển, thấp hơn cả việc luôn đoán một nhãn (0,17), và cũng giải thích vì sao bỏ đặc trưng TF-IDF của premise lại giúp mô hình TF-IDF + LR tốt hơn (mục 3). Ngược lại, một heuristic không cần đọc hypothesis là "đoán nhãn mà premise đó chưa từng có trong tập huấn luyện" đạt độ chính xác 96,3% trên 564 cặp câu kiểm tra chỉ còn đúng một nhãn chưa xuất hiện. Nhóm không sử dụng heuristic này, và đặc điểm chia tập này cần được lưu ý khi diễn giải kết quả mô hình ở mục 5.

### 2.3. Thống kê mô tả

Phân bố nhãn của các tập dữ liệu được trình bày ở Bảng 2.1. Tập huấn luyện, phát triển và kiểm tra của XNLI tiếng Việt, cùng tập phát triển và kiểm tra của ViANLI, gần như cân bằng tuyệt đối với khoảng 33,3% cho mỗi nhãn. Tập huấn luyện ViANLI hơi lệch về nhãn neutral (36,5%) và ít contradiction nhất (30,9%), còn tập kiểm tra ViNLI gần cân bằng (33,1% / 34,3% / 32,6%). Vì các tập kiểm tra gần như cân bằng, mô hình nhãn đa số chỉ đạt độ chính xác khoảng 33-34% và macro F1 khoảng 0,17, do hai nhãn không bao giờ được dự đoán có F1 bằng 0. Đây là lý do nhóm dùng macro F1 bên cạnh độ chính xác để so sánh các mô hình.

Về độ dài câu, premise của ba bộ dữ liệu nằm trong cùng khoảng (trung bình 27,2 âm tiết ở XNLI train, 25,4 ở XNLI test, 29,4 ở ViANLI train, 29,5 ở ViANLI test và 28,5 ở ViNLI test), nhưng hypothesis khác nhau rõ rệt (Hình 2.1). Hypothesis của XNLI ngắn nhất (trung bình 12,4 ở tập test và 13,8 ở tập train), ViANLI dài hơn (16,8 ở tập train và 17,5 ở tập test) và ViNLI dài nhất (20,1). Nguyên nhân có thể là ViANLI và ViNLI do người Việt viết trực tiếp, còn XNLI được dịch từ các câu tiếng Anh vốn ngắn. Ở hầu hết các tập, hypothesis mang nhãn neutral dài nhất, ví dụ ở tập huấn luyện XNLI là 14,7 âm tiết so với 13,7 (entailment) và 13,1 (contradiction). Hiện tượng hypothesis nhãn neutral dài hơn là một dạng thiên lệch từ quá trình gán nhãn (annotation artifacts) đã được Gururangan và cộng sự (2018) [11] ghi nhận, do người gán nhãn thường thêm chi tiết mới mà premise không nhắc tới (thẻ SPEC ở mục 2.4). Riêng tập kiểm tra ViANLI, hypothesis mang nhãn contradiction lại dài nhất (18,0), cho thấy dữ liệu đối kháng đã làm yếu đi quy luật bề mặt này.

![Phân bố độ dài hypothesis](../results/figures/eda_do_dai.png)
**Hình 2.1.** *Phân bố độ dài hypothesis của ba bộ dữ liệu*

Đặc điểm quan trọng nhất là độ trùng lặp từ giữa premise và hypothesis, được đo bằng hệ số Jaccard trên tập âm tiết (Hình 2.2). Ở XNLI và ViNLI, các cặp entailment có độ trùng lặp cao nhất (32,5% ở tập huấn luyện XNLI và 30,9% ở ViNLI), tức hypothesis thường lặp lại nhiều từ của premise. ViANLI thì ngược lại: các cặp entailment có độ trùng lặp thấp nhất (21,4% ở tập kiểm tra), còn neutral và contradiction cao hơn hẳn (33,5% và 30,6%), vì người viết ViANLI chủ động tránh lặp lại từ của premise để mô hình không thể dựa vào độ trùng từ. Hệ quả là một mô hình học trên XNLI dễ học được quy luật "trùng nhiều từ thì là entailment", và quy luật này sẽ sai trên ViANLI. Mục 5 sẽ kiểm chứng nhận định này bằng kết quả của các mô hình.

![Độ trùng lặp từ theo nhãn](../results/figures/eda_jaccard.png)
**Hình 2.2.** *Độ trùng lặp từ giữa premise và hypothesis theo nhãn*

Cuối cùng, Hình 2.3 so sánh tỉ lệ hypothesis có từ phủ định ("không", "chưa", "chẳng", "chả"…) theo nhãn. Ở XNLI, từ phủ định là dấu hiệu rất mạnh của nhãn contradiction: 42,0% câu contradiction ở tập huấn luyện (45,5% ở tập kiểm tra) có từ phủ định, gấp khoảng 2,5 lần entailment (17,0%) và neutral (18,7%). Đây chính là hiện tượng lộ nhãn qua hypothesis mà mô hình chỉ dùng hypothesis sẽ kiểm tra. ViNLI cũng có xu hướng này nhưng yếu hơn (30,7% so với 16,1% và 14,9%). Con số 30,7% cao hơn mức 22% câu mâu thuẫn được tạo bằng từ phủ định mà bài ViNLI [6] báo cáo, vì ở đây nhóm đếm mọi câu có từ phủ định, kể cả khi từ phủ định không quyết định nhãn. Ở ViANLI, tín hiệu này gần như biến mất (tập kiểm tra: 17,7% / 13,5% / 17,1%, entailment ngang contradiction), nên một mô hình dựa vào từ phủ định sẽ không hiệu quả trên dữ liệu đối kháng.

![Tỉ lệ hypothesis có từ phủ định](../results/figures/eda_phu_dinh.png)
**Hình 2.3.** *Tỉ lệ hypothesis có từ phủ định theo nhãn*

### 2.4. Phân tích thủ công 50 mẫu

Để hiểu rõ đặc điểm và độ khó của dữ liệu, nhóm phân tích thủ công 50 mẫu. Các mẫu được chọn ngẫu nhiên phân tầng từ tập huấn luyện, không lấy từ tập kiểm tra để không ảnh hưởng đến việc đánh giá mô hình: 25 mẫu từ XNLI và 25 mẫu từ ViANLI, mỗi bộ chia đều cho ba nhãn (9 entailment, 8 neutral và 8 contradiction), với seed cố định (seed 42) để có thể tái lập. Quy trình gồm hai bước. Ở bước thứ nhất, hai thành viên của nhóm gán nhãn độc lập cho toàn bộ 50 mẫu theo hình thức gán nhãn mù. Các mẫu được trộn ngẫu nhiên theo hai thứ tự khác nhau, đồng thời ẩn hoàn toàn nguồn dữ liệu, mã mẫu và nhãn gốc. Từ đó, nhóm đo mức đồng thuận giữa hai người gán (inter-annotator agreement - IAA) và mức đồng thuận với nhãn gốc bằng hệ số Cohen's kappa. Ở bước thứ hai, mỗi thành viên phụ trách 25 mẫu, xem nhãn gốc, gắn từ 1 đến 3 thẻ hiện tượng ngôn ngữ cho mỗi mẫu và giải thích lý do. Bộ 11 thẻ hiện tượng được trình bày ở Bảng 2.4.

**Bảng 2.4.** *Bộ thẻ hiện tượng ngôn ngữ*

| Thẻ | Tên | Định nghĩa / dấu hiệu |
|---|---|---|
| LEX | Trùng từ vựng | Hypothesis lặp lại phần lớn từ của premise (khoảng ≥ 80%) |
| PARA | Diễn đạt lại | Cùng nghĩa nhưng khác từ hoặc cấu trúc |
| ANT | Từ trái nghĩa | Một từ trong hypothesis trái nghĩa với một từ trong premise |
| NEG | Phủ định | Từ phủ định (không, chưa, chẳng, chả…) ở một câu và quyết định nhãn |
| NUM | Số liệu / thời gian | Phải so sánh hoặc tính số lượng, ngày giờ, khoảng thời gian |
| QUANT | Lượng từ | tất cả, mọi, hầu hết, một số, chỉ, duy nhất… làm đổi nhãn |
| ROLE | Đảo vai / đổi thực thể | Giữ nguyên từ nhưng đổi ai làm gì, hoặc thay người, nơi chốn |
| COREF | Đồng tham chiếu | Phải hiểu "đây", "ông", "miếng đất này"… chỉ cùng đối tượng trong premise |
| WORLD | Kiến thức nền | Cần hiểu biết ngoài hai câu để ra nhãn |
| SPEC | Thêm thông tin | Hypothesis có chi tiết mà premise không nói tới, thường là neutral |
| TRANS | Lỗi dịch (chỉ XNLI) | Câu dịch vô nghĩa hoặc sai nghĩa, ảnh hưởng đến việc gán nhãn |

Bảng 2.5 tổng hợp kết quả đợt gán nhãn mù độc lập của hai thành viên sau khi chuẩn hóa hướng dẫn theo hướng dẫn gán nhãn của MultiNLI (quy định rõ việc chấp nhận suy luận lẽ thường cho entailment và phân biệt mâu thuẫn tình huống với trung lập). Độ đồng thuận giữa hai thành viên đạt 32/50 mẫu (64,0%, κ = 0,464) và ổn định ngang nhau trên cả XNLI (κ = 0,473) lẫn ViANLI (κ = 0,457). Khi đối chiếu với nhãn gốc, hai bộ dữ liệu phân hóa rõ rệt: trên XNLI, Thành viên A đạt 68,0% (κ = 0,522), Thành viên B đạt 64,0% (κ = 0,453), và riêng 16 mẫu hai thành viên đồng thuận khớp nhãn gốc tới 13/16 mẫu (81,2%, κ = 0,716); ngược lại, trên ViANLI, cả hai thành viên đều dừng ở 48,0% (κ = 0,219 và κ = 0,209) và tập 16 mẫu đồng thuận chỉ khớp 9/16 mẫu (56,2%, κ = 0,333). Việc ViANLI chỉ khớp 9/16 mẫu ngay cả khi hai thành viên đồng thuận là do có 1 mẫu nghi sai nhãn gốc (mẫu 40) và 6 mẫu nằm trên ranh giới tinh vi giữa suy luận lẽ thường với các biến đổi đối kháng về thực thể, thời thì hoặc lượng từ (chẳng hạn đổi tên tuyến cao tốc Mộc Bài thành Tây Ninh ở mẫu 41, hay đổi "đang trên đường chinh phục" thành "đã giúp" ở mẫu 49).

**Bảng 2.5.** *Mức đồng thuận giữa hai thành viên gán độc lập (IAA) và đối chiếu nhãn gốc trên 50 mẫu*

| Đối chiếu | Tổng thể (50 mẫu) | XNLI tiếng Việt (25 mẫu) | ViANLI (25 mẫu) |
|---|---|---|---|
| Thành viên A vs Thành viên B (IAA) | 32/50 (64,0%), κ = 0,464 | 16/25 (64,0%), κ = 0,473 | 16/25 (64,0%), κ = 0,457 |
| Thành viên A vs Nhãn gốc | 29/50 (58,0%), κ = 0,371 | 17/25 (68,0%), κ = 0,522 | 12/25 (48,0%), κ = 0,219 |
| Thành viên B vs Nhãn gốc | 28/50 (56,0%), κ = 0,331 | 16/25 (64,0%), κ = 0,453 | 12/25 (48,0%), κ = 0,209 |
| Mẫu 2 thành viên đồng thuận vs Nhãn gốc | 22/32 (68,8%), κ = 0,525 | 13/16 (81,2%), κ = 0,716 | 9/16 (56,2%), κ = 0,333 |

Theo thang Landis & Koch [24], độ đồng thuận giữa hai thành viên (κ = 0,464) đạt mức trung bình (*moderate*), còn tập XNLI hai thành viên đồng thuận (κ = 0,716) đạt mức khá tốt (*substantial*). Ngược lại, mức khớp 48,0% trên ViANLI của cả hai thành viên cho thấy độ khó đối kháng cao ngay cả với người đọc tiếng Việt. Vì cỡ mẫu chỉ gồm 25 cặp mỗi bộ, phân tích 50 mẫu này chỉ mang tính định tính nhằm định hướng phân tích lỗi ở mục 5, không nhằm ước lượng chính xác tỉ lệ hiện tượng trên toàn bộ bộ dữ liệu.

Tần suất các thẻ hiện tượng được tổng hợp ở Bảng 2.6. Hai bộ dữ liệu có đặc điểm khác nhau rõ rệt. Ở XNLI, thẻ phổ biến nhất là TRANS (13/25 mẫu), tức hơn một nửa số mẫu có lỗi dịch, tiếp theo là SPEC (8) và PARA (7). Ở ViANLI, không có lỗi dịch nhưng các hiện tượng đòi hỏi suy luận xuất hiện nhiều hơn hẳn: QUANT (6), WORLD (5), NUM (4) và ROLE (4), trong khi NUM không xuất hiện ở XNLI và ROLE chỉ xuất hiện một lần.

**Bảng 2.6.** *Tần suất thẻ hiện tượng theo bộ dữ liệu và theo nhãn gốc (50 mẫu)*

| Thẻ | ViANLI | XNLI | entailment | neutral | contradiction |
|---|---|---|---|---|---|
| SPEC | 7 | 8 | 0 | 13 | 2 |
| QUANT | 6 | 4 | 1 | 5 | 4 |
| WORLD | 5 | 2 | 5 | 0 | 2 |
| PARA | 4 | 7 | 11 | 0 | 0 |
| NUM | 4 | 0 | 2 | 0 | 2 |
| ROLE | 4 | 1 | 0 | 0 | 5 |
| ANT | 3 | 1 | 1 | 0 | 3 |
| NEG | 1 | 5 | 0 | 1 | 5 |
| LEX | 0 | 1 | 1 | 0 | 0 |
| COREF | 0 | 1 | 1 | 0 | 0 |
| TRANS | 0 | 13 | 6 | 3 | 4 |

Bảng 2.7 trình bày bốn mẫu tiêu biểu. Hai mẫu XNLI cho thấy lỗi dịch máy và chất lượng nhãn ảnh hưởng trực tiếp đến việc gán nhãn. Hai mẫu ViANLI cho thấy cách các mẫu đối kháng được xây dựng: giữ lại gần hết từ ngữ của premise nhưng đổi vai thực thể, hoặc dùng con số ở đơn vị khác.

**Bảng 2.7.** *Một số mẫu tiêu biểu trong phân tích thủ công*

| Mẫu | Premise | Hypothesis | Nhãn gốc | Thẻ | Giải thích |
|---|---|---|---|---|---|
| XNLI (mẫu 8) | Luật sư gọi nó là công việc chuyên nghiệp, một cụm từ latin có nghĩa là, cho công chúng tốt. | Luật sư gọi nó là Pro bono. | entailment | TRANS | Câu gốc tiếng Anh là "pro bono, cụm từ Latin nghĩa là vì lợi ích công chúng". Bản dịch đã thay "pro bono" bằng "công việc chuyên nghiệp", nên khi đọc bản tiếng Việt thì không còn căn cứ để suy ra hypothesis. Lỗi dịch làm mất căn cứ của nhãn. |
| XNLI (mẫu 1) | Nó là loại gì vậy. | Đó là loại đó. | entailment | LEX, COREF | "Đó" chỉ lại "nó" và hai câu lặp lại từ "loại". Tuy nhiên premise là câu hỏi, không khẳng định điều gì, nên không đủ căn cứ để suy ra hypothesis. Nhóm nghi nhãn gốc bị sai. |
| ViANLI (mẫu 43) | Người phụ nữ 33 tuổi xét nghiệm PCR âm tính, xét nghiệm kháng thể dương tính nCoV, là trường hợp tiếp xúc gần "bệnh nhân 4780" (bà chủ quán bánh canh O Thanh). | Bà chủ quán bánh canh O Thanh là trường hợp tiếp xúc gần "bệnh nhân 4780". | contradiction | ROLE | Phần trong ngoặc cho biết bà chủ quán chính là bệnh nhân 4780. Người tiếp xúc gần là người phụ nữ 33 tuổi, còn hypothesis gán vai đó cho chính bệnh nhân. Hypothesis dùng lại gần như toàn bộ cụm từ của premise, nên mô hình dựa vào trùng từ sẽ đoán entailment. |
| ViANLI (mẫu 36) | Nhiều khả năng mảnh vỡ nặng 21 tấn sẽ vỡ ở tầng cao của khí quyển và cháy rụi phần lớn. | Mảnh vụng nặng 21000kg sẽ bị cháy trước khi va chạm với mặt đất do ma sát. | entailment | WORLD, NUM | Cần đổi đơn vị 21 tấn = 21.000 kg và biết rằng vật cháy rụi ở tầng cao khí quyển thì cháy trước khi chạm đất. Hai con số ở hai đơn vị khác nhau dễ khiến mô hình đoán contradiction. |

Các chỉ số chi tiết tách theo nguyên nhân lệch nhãn của hai thành viên và mối liên hệ giữa thẻ hiện tượng với nhãn gốc được tóm tắt ở Bảng 2.8.

**Bảng 2.8.** *Một số chỉ số chi tiết từ phân tích thủ công 50 mẫu*

| Hạng mục đối chiếu | Thành viên A | Thành viên B | Ghi chú |
|---|---|---|---|
| Tỉ lệ ca lệch XNLI có lỗi dịch (TRANS) | 6/8 mẫu | 5/9 mẫu | Lỗi dịch là nguyên nhân lệch chính trên XNLI |
| Độ khớp trên 12 mẫu XNLI không lỗi dịch | 10/12 (83,3%) | 8/12 (66,7%) | Tập đồng thuận XNLI chỉ lệch 3/16 mẫu (mẫu 1, 5, 6) |
| Độ khớp trên 25 mẫu ViANLI | 12/25 (48,0%) | 12/25 (48,0%) | Tập đồng thuận ViANLI lệch 7/16 mẫu (mẫu 40 và 6 ca ranh giới) |
| Gắn kết thẻ - nhãn (trên cả 50 mẫu) | PARA → E: 11/11 · SPEC → N: 13/15 · NEG → C: 5/6 | - | Rõ rệt trên XNLI, yếu hơn nhiều trên ViANLI |

Từ Bảng 2.5 đến Bảng 2.8, nhóm rút ra bốn nhận xét chính:

- Thứ nhất, lỗi dịch máy là nguyên nhân chính gây bất đồng trên XNLI: khi loại bỏ các mẫu có thẻ TRANS, độ khớp trên 12 mẫu XNLI sạch dịch tăng lên tới 83,3% ở Thành viên A.
- Thứ hai, ViANLI khó hơn XNLI rõ rệt ngay cả với cùng hai thành viên trong cùng lượt gán mù, khi cả hai chỉ khớp 48,0% so với 64,0-68,0% trên XNLI.
- Thứ ba, ngưỡng khớp của người đọc trên ViANLI (48,0% cá nhân và 56,2% ở tập đồng thuận) giúp giải thích một phần vì sao các mô hình mạnh ở mục 4 cũng hội tụ quanh vùng 44-48%.
- Thứ tư, các thẻ hiện tượng gắn khá chặt với nhãn ở XNLI (như NEG đi với contradiction ở 5/6 mẫu), còn ở ViANLI thì không; điều này khớp với kết quả mô hình chỉ dùng hypothesis ở mục 4 (macro F1 đạt 53,7% trên XNLI nhưng chỉ 30,9% trên ViANLI).

## 3. Phương pháp

### 3.1. Kiến thức nền

Mục này trình bày các khái niệm dùng chung cho các mô hình cổ điển. Cơ chế của LSTM và self-attention được trình bày cùng mô hình tương ứng ở mục 3.2.

Biểu diễn TF-IDF. Để đưa văn bản vào bộ phân loại, mỗi câu được biểu diễn bằng một vector, trong đó mỗi chiều ứng với một từ (hoặc cụm hai từ liên tiếp) trong bộ từ vựng. Trọng số TF-IDF của từ t trong văn bản d là: tfidf(t, d) = tf(t, d) · log(N / df(t)), với tf(t, d) là số lần t xuất hiện trong d, N là tổng số văn bản và df(t) là số văn bản chứa t. Cách tính này làm tăng trọng số của những từ xuất hiện nhiều trong câu đang xét nhưng hiếm trong toàn bộ dữ liệu, và giảm trọng số của những từ phổ biến như "là", "của".

Naive Bayes. Bộ phân loại Naive Bayes chọn nhãn y có xác suất hậu nghiệm lớn nhất, với giả định các đặc trưng độc lập với nhau khi biết nhãn: P(y | x) ∝ P(y) · Π_i P(x_i | y). Mô hình huấn luyện rất nhanh nhưng giả định độc lập thường không đúng với ngôn ngữ, và mô hình không xét được quan hệ giữa hai câu.

Logistic Regression, softmax và cross-entropy. Logistic Regression nhiều lớp tính điểm cho mỗi nhãn k bằng một tổ hợp tuyến tính của đặc trưng: z_k = w_k · x + b_k, rồi đổi các điểm này thành xác suất bằng hàm softmax: p_k = exp(z_k) / Σ_j exp(z_j) [21] . Mô hình được huấn luyện bằng cách cực tiểu hàm mất mát cross-entropy trên N mẫu: L = −(1/N) · Σ_i log p_{y_i}, với y_i là nhãn đúng của mẫu thứ i, cộng thêm thành phần điều chuẩn L2 để tránh quá khớp, có độ mạnh điều khiển bởi siêu tham số C. Cũng hàm softmax và hàm mất mát cross-entropy này được dùng ở lớp cuối của mọi mô hình nơron trong đồ án.

Word embedding. TF-IDF coi mỗi từ là một chiều độc lập, nên "ô tô" và "xe hơi" không có gì chung. Word embedding biểu diễn mỗi từ bằng một vector số thực có số chiều nhỏ (ví dụ 300), học từ lượng văn bản lớn sao cho các từ xuất hiện trong ngữ cảnh giống nhau có vector gần nhau. Đồ án dùng bộ vector fastText cho tiếng Việt [12], mỗi âm tiết là một vector 300 chiều.

### 3.2. Các mô hình thực nghiệm

Nhóm xây dựng các mô hình theo thứ tự từ đơn giản đến phức tạp: mô hình nhãn đa số, mô hình phân loại với đặc trưng thủ công (TF-IDF + LR và biến thể chỉ dùng hypothesis), mô hình dùng word embedding (fastText + FFNN), mô hình mạng hồi quy BiLSTM và hai mô hình Transformer đã tiền huấn luyện (PhoBERT-base và XLM-RoBERTa-base). Ngoài ra, nhóm thử nghiệm thêm mô hình mDeBERTa-v3 đã học NLI và mô hình ngôn ngữ lớn Qwen2.5-7B-Instruct. Để minh họa cách mỗi mô hình xử lý một cặp câu, nhóm dùng chung ví dụ ở Bảng 3.1, lấy từ tập kiểm tra ViANLI.

**Bảng 3.1.** *Cặp câu dùng làm ví dụ minh họa (ViANLI, tập test)*

|  | Câu |
|---|---|
| Premise | "10 năm nữa ư, chắc là không", Tim Cook đáp. |
| Hypothesis | Ông Cook cho rằng nó sẽ diễn ra sau 10 năm. |
| Nhãn | contradiction |

Để ra nhãn đúng, mô hình phải nhận ra từ "không" trong premise phủ định đúng điều mà hypothesis khẳng định (thẻ NEG), đồng thời hiểu "Ông Cook" và "nó" lần lượt chỉ Tim Cook và sự việc "10 năm nữa" (thẻ COREF). Hai câu chỉ có ba âm tiết chung ("10", "năm", "Cook"), độ trùng lặp Jaccard là 0,17.

#### Mô hình nhãn đa số

Mô hình nhãn đa số luôn dự đoán nhãn xuất hiện nhiều nhất trong tập huấn luyện mà không cần đọc câu. Mô hình này đóng vai trò mức sàn: mọi mô hình khác phải vượt được mốc này thì mới có ý nghĩa. Với ví dụ ở Bảng 3.1, mô hình nhãn đa số trong kịch bản S2 luôn đoán neutral, nhãn chiếm nhiều nhất trong tập huấn luyện ViANLI (36,5%), nên dự đoán sai.

#### TF-IDF kết hợp đặc trưng thủ công (TF-IDF + LR)

Mô hình TF-IDF + LR dùng Logistic Regression (có so sánh với Naive Bayes) trên hai nhóm đặc trưng. Nhóm thứ nhất là vector TF-IDF với từ đơn và cụm hai từ, tính riêng cho premise và cho hypothesis. Nhóm thứ hai gồm bốn nhóm đặc trưng so sánh hai câu (tổng cộng 5 giá trị số), mỗi đặc trưng được chọn dựa trên kết quả thống kê ở mục 2.3 và phân tích thủ công ở mục 2.4:

1. Tỉ lệ từ của hypothesis có xuất hiện trong premise, vì độ trùng lặp khác nhau rõ giữa các nhãn (Hình 2.2).
2. Số từ phủ định trong premise và số từ phủ định trong hypothesis, vì từ phủ định gắn chặt với nhãn contradiction ở XNLI (Hình 2.3).
3. Chênh lệch độ dài giữa hai câu (tính theo hiệu số âm tiết chia cho 50), vì hypothesis mang nhãn neutral thường dài hơn (mục 2.3).
4. Cờ đánh dấu hypothesis có chứa chữ số khác với premise hay không, vì thẻ NUM xuất hiện nhiều ở ViANLI (Bảng 2.6).

Siêu tham số C của Logistic Regression và alpha của Naive Bayes được chọn trên tập phát triển.

Bảng 3.2 minh họa giá trị các đặc trưng so sánh của mô hình TF-IDF + LR trên ví dụ ở Bảng 3.1. Các giá trị này được ghép với vector TF-IDF của hai câu rồi đưa vào Logistic Regression để tính xác suất ba nhãn.

**Bảng 3.2.** *Giá trị các đặc trưng so sánh của TF-IDF + LR trên ví dụ ở Bảng 3.1*

| Đặc trưng | Giá trị | Ý nghĩa |
|---|---|---|
| Tỉ lệ từ của hypothesis có trong premise | 3/11 ≈ 0,27 | Có 3 trong 11 âm tiết của hypothesis xuất hiện ở premise ("10", "năm", "Cook") |
| Số từ phủ định trong premise | 1 | Premise có từ phủ định "không" |
| Số từ phủ định trong hypothesis | 0 | Hypothesis không chứa từ phủ định |
| Chênh lệch độ dài (hypothesis trừ premise) | +1 âm tiết (+0,02) | Hypothesis dài hơn premise 1 âm tiết |
| Hypothesis có chứa số khác với premise | 0 | Hai câu có cùng con số "10" |

Trên ví dụ này, mô hình TF-IDF + LR dự đoán neutral, sai: các đặc trưng bề mặt cho biết premise có từ phủ định nhưng không cho biết từ đó phủ định điều gì, nên mô hình không nhận ra hai câu mâu thuẫn.

Để kiểm tra các đặc trưng có thật sự hữu ích, nhóm lần lượt bỏ từng nhóm đặc trưng và đo lại macro F1 trên tập phát triển (Bảng 3.3).

**Bảng 3.3.** *Khảo sát loại bỏ đặc trưng (ablation) của TF-IDF + LR (macro F1 trên tập phát triển)*

| Cấu hình | S2 (ViANLI) | Chênh lệch | S1 (XNLI) | Chênh lệch |
|---|---|---|---|---|
| Đủ đặc trưng | 0,387 | - | 0,593 | - |
| Bỏ TF-IDF premise | 0,391 | +0,004 | 0,592 | −0,002 |
| Bỏ TF-IDF hypothesis | 0,383 | −0,004 | 0,523 | −0,070 |
| Bỏ độ trùng từ | 0,308 | −0,079 | 0,540 | −0,054 |
| Bỏ từ phủ định | 0,347 | −0,040 | 0,590 | −0,003 |
| Bỏ chênh lệch độ dài | 0,386 | −0,001 | 0,590 | −0,003 |
| Bỏ đặc trưng số | 0,380 | −0,007 | 0,587 | −0,006 |
| Chỉ TF-IDF | 0,167 | −0,221 | 0,536 | −0,057 |
| Chỉ đặc trưng so sánh | 0,391 | +0,004 | 0,523 | −0,070 |

Bảng 3.3 cho thấy độ trùng từ là đặc trưng quan trọng nhất ở cả hai kịch bản: bỏ đi làm macro F1 giảm 0,079 ở S2 và 0,054 ở S1. Đặc trưng từ phủ định quan trọng ở S2 (giảm 0,040). Ở S1, TF-IDF của hypothesis đóng góp nhiều (giảm 0,070 khi bỏ), phù hợp với hiện tượng lộ nhãn qua hypothesis của XNLI. Ngược lại, ở S2, chỉ dùng TF-IDF cho kết quả rất thấp (0,167, ngang mô hình nhãn đa số), còn bỏ TF-IDF của premise lại giúp mô hình tốt hơn một chút. Điều này khớp với đặc điểm chia tập của ViANLI ở mục 2.2: học thuộc từ ngữ của premise khiến mô hình dự đoán ngược trên tập phát triển. Như vậy, các đặc trưng so sánh được chọn có cơ sở, và chính chúng chứ không phải TF-IDF tạo nên phần lớn hiệu năng của mô hình TF-IDF + LR trên ViANLI.

#### Logistic Regression chỉ dùng hypothesis

Mô hình chỉ dùng hypothesis (TF-IDF + LR) giống mô hình TF-IDF + LR đầy đủ nhưng bỏ hoàn toàn premise, chỉ dùng vector TF-IDF của hypothesis và không có các đặc trưng so sánh hai câu. Mô hình này không thể suy luận vì không biết premise nói gì, nên nếu nó vượt xa mô hình nhãn đa số thì chứng tỏ nhãn bị lộ qua cách viết hypothesis [10], [11]. Với ví dụ ở Bảng 3.1, mô hình chỉ nhìn thấy câu "Ông Cook cho rằng nó sẽ diễn ra sau 10 năm.": câu không có từ phủ định và không có dấu hiệu bề mặt nào của mâu thuẫn, nên mô hình không có căn cứ để đoán contradiction.

#### Kiến trúc chung của fastText + FFNN và BiLSTM

Hai mô hình fastText + FFNN và BiLSTM đều theo cách tiếp cận của InferSent [7]: mã hóa riêng từng câu thành một vector, u cho premise và v cho hypothesis, rồi ghép thành vector đặc trưng của cặp câu: x = [u ; v ; |u − v| ; u ⊙ v], trong đó dấu ";" là phép ghép vector, |u − v| là trị tuyệt đối hiệu từng thành phần và ⊙ là phép nhân từng thành phần. Thành phần |u − v| có giá trị nhỏ ở những chiều mà hai câu giống nhau và lớn ở những chiều khác nhau, còn u ⊙ v lớn khi cả hai câu cùng có giá trị lớn ở một chiều. Nhờ đó, phép so sánh hai câu được đưa sẵn vào đặc trưng, bộ phân loại không phải tự học cách so sánh. Vector x đi qua mạng nơron truyền thẳng (Feedforward Neural Network - FFNN) với hàm kích hoạt ReLU: h = ReLU(W1 · x + b1), rồi qua lớp softmax để ra xác suất ba nhãn. Mô hình được huấn luyện bằng hàm mất mát cross-entropy (mục 3.1) với thuật toán tối ưu Adam. Sau mỗi epoch, nhóm tính macro F1 trên tập phát triển; nếu ba epoch liên tiếp không cải thiện thì dừng huấn luyện (early stopping) và giữ trọng số tốt nhất. Cả hai mô hình dùng word embedding fastText 300 chiều; khoảng 0,4-1% lượt âm tiết không có vector được gán vector 0.

#### fastText trung bình kết hợp FFNN

Ở mô hình fastText + FFNN, vector của một câu gồm n âm tiết w_1, …, w_n là trung bình vector embedding của các âm tiết: u = (1/n) · Σ_i e(w_i). Ngoài bốn thành phần ở trên, mô hình thêm độ tương đồng cosine cos(u, v) = (u · v) / (‖u‖ · ‖v‖), tổng cộng 4 × 300 + 1 = 1.201 chiều; mỗi chiều được chuẩn hóa về trung bình 0, độ lệch chuẩn 1 theo tập huấn luyện. Bộ phân loại gồm 2 lớp ẩn 512 nơron, dropout 0,5, tốc độ học 3·10⁻⁴, batch 128, tối đa 30 epoch, tổng cộng 0,88 triệu tham số. Với ví dụ ở Bảng 3.1, u là trung bình của 10 vector âm tiết trong premise và v là trung bình của 11 vector trong hypothesis. Vì hai câu cùng nói về một chủ đề nên hai vector trung bình rất giống nhau (cos(u, v) = 0,80), trong khi từ "không" chỉ chiếm 1/10 trong trung bình của premise nên tín hiệu phủ định gần như biến mất. Mô hình fastText + FFNN dự đoán entailment, sai. Cách tiếp cận này được chọn vì đây là cách đơn giản nhất để dùng word embedding, làm mốc để đánh giá phần cải thiện của các mô hình có xét thứ tự từ. Hạn chế chính của mô hình là bỏ qua thứ tự từ: "Việt Nam thắng Thái Lan" và "Thái Lan thắng Việt Nam" cho cùng một vector.

#### BiLSTM kết hợp max-pooling

Mô hình BiLSTM dùng mạng LSTM [13] để đọc câu lần lượt từng âm tiết. Tại vị trí t, với vector đầu vào x_t và trạng thái ẩn trước đó h_{t−1}, LSTM tính ba cổng: cổng quên f_t = σ(W_f · [h_{t−1} ; x_t] + b_f) quyết định giữ lại bao nhiêu phần bộ nhớ cũ; cổng vào i_t = σ(W_i · [h_{t−1} ; x_t] + b_i) quyết định ghi thêm bao nhiêu thông tin mới; cổng ra o_t = σ(W_o · [h_{t−1} ; x_t] + b_o) quyết định đưa ra bao nhiêu phần bộ nhớ. Bộ nhớ và trạng thái ẩn được cập nhật theo: c_t = f_t ⊙ c_{t−1} + i_t ⊙ tanh(W_c · [h_{t−1} ; x_t] + b_c) và h_t = o_t ⊙ tanh(c_t), với σ là hàm sigmoid. Nhờ các cổng, LSTM giữ được thông tin qua nhiều bước và khắc phục hiện tượng tiêu biến gradient của mạng hồi quy thông thường. Mô hình dùng LSTM hai chiều (BiLSTM): một LSTM đọc từ trái sang phải và một LSTM đọc từ phải sang trái, trạng thái ẩn tại mỗi vị trí là ghép của hai chiều, nên mỗi vị trí biết ngữ cảnh ở cả hai phía. Vector câu được lấy bằng max-pooling, tức giá trị lớn nhất theo từng chiều qua mọi vị trí: u_j = max_t h_{t,j}. Khác với phép lấy trung bình của fastText + FFNN, max-pooling giữ nguyên tín hiệu mạnh của một từ quan trọng như "không". Premise và hypothesis đi qua cùng một BiLSTM (dùng chung trọng số), rồi ghép thành [u ; v ; |u − v| ; u ⊙ v] và đưa vào FFNN. Với ví dụ ở Bảng 3.1, mỗi câu được đổi thành dãy vector 300 chiều, qua BiLSTM (128 chiều mỗi hướng) thành 256 chiều tại mỗi vị trí, rồi max-pooling ra u và v 256 chiều, đặc trưng cặp câu có 1.024 chiều. BiLSTM dự đoán neutral: không còn coi hai câu là kéo theo như fastText + FFNN, nhưng vẫn chưa nhận ra quan hệ mâu thuẫn. Siêu tham số: embedding fastText được giữ cố định trong quá trình huấn luyện, FFNN 1 lớp ẩn 512 nơron, dropout 0,3, tốc độ học 10⁻³, batch 64, cắt gradient (gradient clipping) ở ngưỡng 5, tối đa 15 epoch, câu dài tối đa 64 âm tiết; tổng 8,97 triệu tham số, trong đó 0,97 triệu được huấn luyện. Nhóm giữ cố định embedding vì cập nhật khoảng 8 triệu tham số embedding với chỉ khoảng 8.000 cặp câu làm mô hình quá khớp rất nhanh. BiLSTM được chọn để kiểm tra xem việc xét thứ tự từ có giúp cải thiện so với fastText + FFNN hay không.

#### Kiến trúc chung của Transformer: tinh chỉnh trên cặp câu

PhoBERT-base và XLM-RoBERTa-base đều dựa trên kiến trúc Transformer [14]. Thành phần cốt lõi là cơ chế self-attention, cho phép mỗi token tổng hợp thông tin từ mọi token khác trong chuỗi: Attention(Q, K, V) = softmax(Q · Kᵀ / √d_k) · V, trong đó Q, K, V là ba phép chiếu tuyến tính của các vector token, tích Q · Kᵀ đo mức liên quan giữa từng cặp token, và phép chia cho √d_k giữ cho giá trị không quá lớn. Multi-head attention chạy 12 phép attention song song với các phép chiếu khác nhau rồi ghép kết quả lại. Mỗi lớp Transformer gồm multi-head attention và một mạng truyền thẳng (Feedforward), có kết nối tắt (residual connection) và chuẩn hóa lớp (layer normalization); phiên bản base có 12 lớp, vector 768 chiều. Mô hình được tiền huấn luyện trên lượng văn bản rất lớn với nhiệm vụ đoán từ bị che, nên đã có sẵn kiến thức về ngôn ngữ. Đồ án tinh chỉnh (fine-tune) mô hình: thêm một lớp phân loại lên trên và huấn luyện tiếp toàn bộ mô hình trên dữ liệu NLI. Hai câu được đưa vào cùng một chuỗi dạng `<s> premise </s></s> hypothesis </s>`, nên self-attention cho phép mỗi token của hypothesis "nhìn" trực tiếp mọi token của premise. Đây là khác biệt lớn nhất so với fastText + FFNN và BiLSTM, vốn mã hóa riêng từng câu. Lớp phân loại lấy vector của token `<s>` ở lớp cuối, qua dropout, một lớp dense 768 chiều với hàm tanh, dropout, rồi lớp ra ba nhãn với softmax. Mô hình được tối ưu bằng AdamW (weight decay 0,01), tốc độ học tăng dần trong 10% số bước đầu rồi giảm tuyến tính về 0; sau mỗi epoch nhóm giữ checkpoint có macro F1 cao nhất trên tập phát triển. Độ dài tối đa là 256 token; 99% cặp câu ngắn hơn 105 token và chỉ 17/100.000 cặp câu XNLI bị cắt. Nhóm so sánh hai cấu hình huấn luyện trên tập phát triển của ViANLI (Bảng 3.4).

**Bảng 3.4.** *Hai cấu hình tinh chỉnh PhoBERT-base và XLM-R-base*

| Cấu hình | Tốc độ học | Batch | Số epoch | Dropout lớp phân loại | Macro F1 dev (PhoBERT, S2) |
|---|---|---|---|---|---|
| A (thường dùng khi tinh chỉnh BERT) | 2·10⁻⁵ | 32 | 3 | 0,1 | 0,444 |
| B (theo bài ViANLI [2]) | 10⁻⁵ | 16 | 7 | 0,4 | 0,448 |

Cấu hình B được dùng cho kịch bản S2 và S3. Cấu hình A được dùng cho S1, vì với 100.000 cặp câu thì 3 epoch đã đủ, còn cấu hình B sẽ tốn gần 1,5 giờ GPU. XLM-R-base dùng đúng cấu hình như PhoBERT-base để so sánh công bằng.

#### PhoBERT-base

PhoBERT [8] có kiến trúc RoBERTa [15], được tiền huấn luyện chỉ trên văn bản tiếng Việt (khoảng 20 GB từ Wikipedia và tin tức), có 135 triệu tham số. Văn bản tiền huấn luyện của PhoBERT đã được tách từ bằng công cụ tách từ VnCoreNLP [16], nên mô hình coi các từ ghép như "học_sinh" là một đơn vị. Vì vậy, nhóm tách từ toàn bộ dữ liệu bằng công cụ tách từ VnCoreNLP trước khi đưa vào PhoBERT để đầu vào giống với lúc tiền huấn luyện. Với ví dụ ở Bảng 3.1, sau khi tách từ và tách token, cặp câu thành chuỗi 31 token. Nhờ self-attention, "10 năm" trong hypothesis được liên kết trực tiếp với "10 năm nữa … không" trong premise, và PhoBERT dự đoán đúng contradiction.

#### XLM-RoBERTa-base

XLM-R [9] có cùng kiến trúc RoBERTa nhưng được tiền huấn luyện trên 100 ngôn ngữ (2,5 TB văn bản), dùng bộ tách token SentencePiece với 250.000 đơn vị và nhận thẳng văn bản thô, không cần tách từ. Mô hình có 278 triệu tham số, nhiều hơn PhoBERT chủ yếu do bộ từ vựng lớn hơn. Với ví dụ ở Bảng 3.1, cặp câu cũng thành 31 token nhưng được chia theo cách khác, và XLM-R dự đoán neutral, sai. XLM-R được chọn để so sánh mô hình đơn ngữ (PhoBERT) với mô hình đa ngữ.

#### mDeBERTa-v3-base đã học NLI

Sau khi thấy các mô hình từ TF-IDF + LR đến PhoBERT và XLM-R đều gặp khó trên ViANLI, nhóm thử nghiệm thêm một mô hình đã được học sẵn bài toán NLI. mDeBERTa-v3 dùng kiến trúc DeBERTa-v3 [17], [18], khác RoBERTa ở hai điểm: attention tách rời (disentangled attention), trong đó mỗi token có một vector cho nội dung và một vector cho vị trí tương đối, giúp mô hình biết rõ hơn từ nào đứng cách từ nào bao xa; và cách tiền huấn luyện kiểu ELECTRA, trong đó mô hình đoán từng token có bị thay thế hay không, nên học được từ mọi token. Nhóm dùng bản đa ngữ đã được tinh chỉnh NLI trên khoảng 2,7 triệu cặp câu ở 27 ngôn ngữ, gồm cả tiếng Việt và dữ liệu đối kháng ANLI [19]. mDeBERTa-v3 được đánh giá theo hai cách: S0, dùng thẳng mô hình mà không huấn luyện thêm; và S2, tinh chỉnh thêm trên ViANLI với cấu hình B. Với ví dụ ở Bảng 3.1, mDeBERTa-v3 dự đoán đúng contradiction ở cả S0 và S2, tức đúng ngay cả khi chưa học ViANLI.

#### Tóm tắt các mô hình nơron

Bảng 3.5 tóm tắt đặc điểm của các mô hình nơron được huấn luyện hoặc tinh chỉnh.

**Bảng 3.5.** *Tóm tắt các mô hình nơron (từ fastText + FFNN đến mDeBERTa-v3)*

|  | fastText + FFNN | BiLSTM | PhoBERT-base | XLM-R-base | mDeBERTa-v3 |
|---|---|---|---|---|---|
| Đơn vị đầu vào | Âm tiết | Âm tiết | Từ đã tách (VnCoreNLP) → BPE | SentencePiece | SentencePiece |
| Biểu diễn câu | Trung bình embedding | BiLSTM + max-pooling | Đọc cặp câu cùng lúc | Như PhoBERT | Như PhoBERT, attention tách rời |
| Xét thứ tự từ | Không | Có | Có | Có | Có |
| Kiến thức có sẵn | fastText | fastText | 20 GB tiếng Việt | 2,5 TB, 100 ngôn ngữ | 100 ngôn ngữ + 2,7 triệu cặp NLI |
| Số tham số | 0,88 triệu | 8,97 triệu | 135 triệu | 278 triệu | 279 triệu |
| Dự đoán ví dụ Bảng 3.1 | *entailment* (sai) | *neutral* (sai) | *contradiction* (đúng) | *neutral* (sai) | *contradiction* (đúng) |

#### Qwen2.5-7B-Instruct (prompting)

Ngoài các mô hình trên, nhóm thử nghiệm thêm một mô hình ngôn ngữ lớn là Qwen2.5-7B-Instruct [20] để so sánh cách dùng một mô hình tổng quát, không huấn luyện thêm, với các mô hình được tinh chỉnh. Qwen2.5-7B được yêu cầu phân loại cặp câu thông qua prompting mô tả bài toán và ba nhãn, theo hai cách: không có ví dụ mẫu (zero-shot) và có 6 ví dụ mẫu lấy từ tập huấn luyện ViANLI (few-shot). Ở cách few-shot, nhóm thử ba bộ ví dụ khác nhau (seed 42, 123, 2024) và báo cáo trung bình. Mô hình không cập nhật trọng số nào, nên kết quả phản ánh khả năng suy luận có sẵn của mô hình. Với ví dụ ở Bảng 3.1, Qwen2.5-7B dự đoán neutral khi không có ví dụ mẫu, nhưng dự đoán đúng contradiction khi có 6 ví dụ mẫu.

### 3.3. Các kịch bản thí nghiệm S1-S3

Để trả lời ba câu hỏi nghiên cứu ở mục 1.5, các mô hình được huấn luyện và đánh giá theo ba kịch bản đã giới thiệu ở Bảng 2.2.

Kịch bản S1 huấn luyện trên 100.000 cặp câu XNLI tiếng Việt và đánh giá trên cả ba tập kiểm tra XNLI, ViANLI và ViNLI. Kịch bản này cho biết một mô hình học trên dữ liệu dịch máy có dùng được cho văn bản tiếng Việt gốc và cho dữ liệu đối kháng hay không (CH1).

Kịch bản S2 chỉ huấn luyện trên tập huấn luyện ViANLI (8.012 cặp câu) và đánh giá trên ViANLI và ViNLI. Kịch bản này cho biết các mô hình đạt đến mức nào khi chỉ có một lượng nhỏ dữ liệu đối kháng, và kết hợp với mô hình chỉ dùng hypothesis để xét mô hình thật sự suy luận hay chỉ học quy luật bề mặt (CH2).

Kịch bản S3 lấy mô hình đã tinh chỉnh ở S1 làm điểm xuất phát, rồi tinh chỉnh tiếp trên ViANLI với tốc độ học nhỏ hơn (cấu hình B) và chọn checkpoint theo tập phát triển ViANLI. Kịch bản này cho biết học chuyển giao (transfer learning) từ bộ dữ liệu lớn sang bộ dữ liệu nhỏ có giúp ích hay không (CH3). S3 chỉ áp dụng cho PhoBERT-base và XLM-R-base, vì đây là hai mô hình có thể tinh chỉnh tiếp một cách tự nhiên từ checkpoint đã có.

Các mô hình nhãn đa số, TF-IDF + LR, chỉ dùng hypothesis, fastText + FFNN và BiLSTM được chạy ở S1 và S2; PhoBERT-base và XLM-R-base được chạy ở cả ba kịch bản. Hai mô hình thử nghiệm thêm được đánh giá theo cách riêng: mDeBERTa-v3 ở S0 (đánh giá trực tiếp, không huấn luyện thêm) và S2; Qwen2.5-7B ở hai cách zero-shot và few-shot, không huấn luyện. Bảng 3.6 tóm tắt các mô hình được chạy ở từng kịch bản (lưu ý VnCoreNLP là công cụ tách từ tiền xử lý cho PhoBERT-base, không phải một mô hình phân loại).

**Bảng 3.6.** *Các mô hình được chạy ở từng kịch bản*

| Mô hình | S0 | S1 | S2 | S3 |
|---|---|---|---|---|
| Nhãn đa số | - | ✓ | ✓ | - |
| TF-IDF + LR | - | ✓ | ✓ | - |
| Chỉ hypothesis (TF-IDF + LR) | - | ✓ | ✓ | - |
| fastText + FFNN | - | ✓ | ✓ | - |
| BiLSTM | - | ✓ | ✓ | - |
| PhoBERT-base | - | ✓ | ✓ | ✓ |
| XLM-R-base | - | ✓ | ✓ | ✓ |
| mDeBERTa-v3 (đã học NLI) | ✓ | - | ✓ | - |
| Qwen2.5-7B (prompting) | ✓ (zero-shot, few-shot) | - | - | - |

### 3.4. Phương pháp đánh giá

Chia dữ liệu và chọn siêu tham số. Nhóm giữ nguyên cách chia tập train/dev/test chính thức của các bộ dữ liệu gốc. Mọi lựa chọn trong quá trình xây dựng mô hình, gồm siêu tham số, cấu hình huấn luyện, thời điểm dừng sớm và checkpoint tốt nhất, chỉ dựa trên tập phát triển. Tập kiểm tra chỉ được dùng một lần để báo cáo kết quả cuối cùng, nhằm tránh việc vô tình chọn mô hình phù hợp với tập kiểm tra.

Độ chính xác. Độ chính xác (accuracy) là tỉ lệ mẫu được dự đoán đúng: accuracy = số mẫu đúng / tổng số mẫu. Đây là độ đo dễ hiểu nhất, nhưng không cho biết mô hình làm tốt hay kém ở nhãn nào.

Precision, recall và F1. Với mỗi nhãn k, gọi TP_k là số mẫu thuộc nhãn k được đoán đúng là k, FP_k là số mẫu không thuộc k nhưng bị đoán là k, và FN_k là số mẫu thuộc k nhưng bị đoán thành nhãn khác. Khi đó: precision_k = TP_k / (TP_k + FP_k) cho biết trong các mẫu mô hình đoán là k, bao nhiêu phần trăm đúng; recall_k = TP_k / (TP_k + FN_k) cho biết trong các mẫu thật sự thuộc k, mô hình tìm ra được bao nhiêu phần trăm; và F1_k = 2 · precision_k · recall_k / (precision_k + recall_k) là trung bình điều hòa của hai đại lượng trên.

Macro F1. Macro F1 là trung bình cộng F1 của ba nhãn: macro F1 = (F1_entailment + F1_neutral + F1_contradiction) / 3. Nhóm dùng macro F1 làm độ đo chính vì nó đánh giá ba nhãn ngang nhau. Một mô hình chỉ đoán tốt một nhãn mà bỏ qua các nhãn khác vẫn có thể có độ chính xác chấp nhận được, nhưng macro F1 sẽ thấp. Ví dụ, mô hình nhãn đa số luôn đoán một nhãn nên có độ chính xác khoảng 33% nhưng macro F1 chỉ khoảng 0,17 (mục 2.3).

Ma trận nhầm lẫn. Ma trận nhầm lẫn (confusion matrix) là bảng 3 × 3, trong đó hàng là nhãn thật, cột là nhãn dự đoán và mỗi ô là số mẫu tương ứng. Ma trận này cho biết mô hình hay nhầm nhãn nào thành nhãn nào, và được dùng cho phân tích lỗi ở mục 5.

Nhiều lần chạy và phạm vi ảnh hưởng của seed. Kết quả của mô hình nơron phụ thuộc vào yếu tố ngẫu nhiên trong quá trình huấn luyện. Cụ thể, giá trị seed chi phối việc khởi tạo trọng số ngẫu nhiên (hoặc lớp phân loại mới thêm khi tinh chỉnh Transformer), mặt nạ dropout và thứ tự xáo trộn các mini-batch trong mỗi epoch; với Qwen2.5-7B ở chế độ few-shot, seed chi phối việc chọn 3 bộ gồm 6 ví dụ mẫu từ tập huấn luyện ViANLI. Cách chia tập train/dev/test là bản chính thức của các bộ dữ liệu gốc nên không thay đổi theo seed; tương tự, tập con 100.000 cặp câu huấn luyện của XNLI được lấy mẫu phân tầng một lần duy nhất với seed cố định (seed 42) và giữ nguyên cho mọi mô hình và mọi lần chạy. Do đó, mọi mô hình nơron được huấn luyện hoặc tinh chỉnh (từ fastText + FFNN đến mDeBERTa-v3) ở mọi kịch bản đều được chạy với ba giá trị seed 42, 123 và 2024 và báo cáo trung bình ± độ lệch chuẩn. Mô hình nhãn đa số và TF-IDF + LR không phụ thuộc seed. Mọi kết quả được lưu tự động kèm cấu hình huấn luyện để có thể đối chiếu và tái lập (Phụ lục A).

## 4. Cài đặt và đánh giá

### 4.1. Môi trường thực nghiệm

Toàn bộ mô hình được cài đặt bằng Python trên một khung mã nguồn chung: cùng một bước đọc và tiền xử lý dữ liệu, cùng một hàm tính độ đo và lưu kết quả. Mỗi lần chạy sinh ra một bản ghi kết quả gồm độ đo, cấu hình, seed, thời gian chạy và dự đoán cho từng mẫu kiểm tra, nhờ đó mọi con số trong báo cáo đều truy vết được về lần chạy tương ứng (tổ chức mã nguồn ở Phụ lục A).

**Bảng 4.1.** *Môi trường thực nghiệm*

| Thành phần | Dùng cho | Chi tiết |
|---|---|---|
| Google Colab, GPU NVIDIA T4 (16 GB) | BiLSTM, PhoBERT, XLM-R, mDeBERTa-v3, Qwen2.5-7B | Huấn luyện với độ chính xác hỗn hợp (mixed precision, fp16) cho PhoBERT, XLM-R, mDeBERTa-v3; Qwen2.5-7B được lượng tử hóa 4-bit (NF4) |
| CPU 4 nhân | Nhãn đa số, TF-IDF + LR, Chỉ hypothesis, fastText + FFNN | Các mô hình nhỏ, không cần GPU |
| Thư viện | Toàn bộ | PyTorch 2.14, Hugging Face Transformers 5.22, scikit-learn 1.6, Gensim 4.4, bitsandbytes 0.50, py_vncorenlp |

Mọi lần chạy cố định seed cho các bộ sinh số ngẫu nhiên của Python, NumPy và PyTorch (ảnh hưởng đến khởi tạo trọng số, dropout và thứ tự xáo trộn mini-batch). Cách chia tập train/dev/test là bản chính thức của các bộ dữ liệu gốc, còn tập con 100.000 cặp câu XNLI được lấy mẫu phân tầng theo nhãn một lần duy nhất với seed cố định 42 và dùng chung cho mọi mô hình, không thay đổi theo ba seed huấn luyện (42, 123, 2024).

### 4.2. Dữ liệu và kịch bản

**Bảng 4.2.** *Dữ liệu huấn luyện, chọn mô hình và kiểm tra theo kịch bản*

| Kịch bản | Huấn luyện | Chọn mô hình (dev) | Kiểm tra |
|---|---|---|---|
| S1 | XNLI tiếng Việt, 100.000 cặp | XNLI dev (2.490) | XNLI test (5.010), ViANLI test (1.000), ViNLI test (2.264) |
| S2 | ViANLI train (8.012) | ViANLI dev (1.000) | ViANLI test, ViNLI test |
| S3 | XNLI 100.000 cặp, sau đó ViANLI train | ViANLI dev | ViANLI test, ViNLI test |

Tập kiểm tra không được dùng ở bất kỳ bước chọn siêu tham số hay chọn checkpoint nào; ViNLI chỉ được dùng để đánh giá. Như đã phân tích ở mục 2.2, cách chia tập chính thức của ViANLI khiến phần lớn premise của tập kiểm tra đã xuất hiện trong tập huấn luyện với nhãn khác. Nhóm không khai thác đặc điểm này ở bất kỳ mô hình nào, nhưng cần lưu ý khi diễn giải kết quả: mô hình ghi nhớ quan hệ "premise → nhãn" sẽ bị phạt trên tập phát triển và tập kiểm tra.

### 4.3. Độ đo và kiểm định thống kê

Đồ án sử dụng macro F1 làm độ đo chính và báo cáo song song accuracy theo đúng định nghĩa ở mục 3.4.

Mọi mô hình nơron được huấn luyện hoặc tinh chỉnh (từ fastText + FFNN đến mDeBERTa-v3) được chạy với ba seed (42, 123, 2024) và báo cáo dạng trung bình ± độ lệch chuẩn; Qwen2.5-7B few-shot dùng ba bộ ví dụ khác nhau; mô hình nhãn đa số và TF-IDF + LR không phụ thuộc seed. Để đánh giá một chênh lệch có ý nghĩa thống kê hay không, nhóm dùng ba kiểm định bổ sung cho nhau: kiểm định t Welch trên kết quả của ba seed; bootstrap ghép cặp (paired bootstrap) trên từng mẫu kiểm tra (10.000 lần lấy mẫu lại, báo khoảng tin cậy 95% của chênh lệch); và kiểm định McNemar trên lần chạy seed 42 của hai mô hình.

### 4.4. Siêu tham số và cách chọn

Mọi siêu tham số được chọn theo macro F1 trên tập phát triển của kịch bản tương ứng, vì độ đo này đánh giá đồng đều cả ba lớp và tránh chọn cấu hình bỏ qua một nhãn. Bảng 4.3 liệt kê từng siêu tham số, lưới tìm kiếm và giá trị được chọn ở S1 và S2.

**Bảng 4.3.** *Siêu tham số và giá trị được chọn trên tập phát triển*

| Mô hình | Siêu tham số | Lưới tìm | Giá trị S1 | Giá trị S2 |
|---|---|---|---|---|
| TF-IDF + LR | Bộ phân loại | {Logistic Regression; Naive Bayes} | Logistic Regression | Logistic Regression |
| TF-IDF + LR | Hệ số điều chuẩn C (LR) | {0,01; 0,1; 1; 10} | 0,1 | 0,01 |
| TF-IDF + LR | Hệ số làm mịn alpha (Naive Bayes) | {0,1; 0,5; 1} | Không chọn (thua LR) | Không chọn (thua LR) |
| Chỉ hypothesis (TF-IDF + LR) | Hệ số điều chuẩn C | {0,1; 1; 10} | 1 | 1 |
| fastText + FFNN | Số lớp ẩn | {1; 2} | 2 | 2 |
| fastText + FFNN | Kích thước lớp ẩn | {256; 512} | 512 | 512 |
| fastText + FFNN | Dropout | {0,3; 0,5} | 0,5 | 0,5 |
| fastText + FFNN | Tốc độ học (Adam) | {10⁻³; 3·10⁻⁴} | 3·10⁻⁴ | 3·10⁻⁴ |
| BiLSTM | Kích thước ẩn mỗi chiều | {128; 256} | 128 | 128 |
| BiLSTM | Dropout | {0,3; 0,5} | 0,3 | 0,3 |
| BiLSTM | Đóng băng embedding fastText | {có; không} | Có | Có |
| PhoBERT-base, XLM-R-base | Tốc độ học (AdamW) | {2·10⁻⁵; 10⁻⁵} | 2·10⁻⁵ | 10⁻⁵ |
| PhoBERT-base, XLM-R-base | Kích thước batch | {32; 16} | 32 | 16 |
| PhoBERT-base, XLM-R-base | Số epoch | {3; 7} | 3 | 7 |
| PhoBERT-base, XLM-R-base | Dropout lớp phân loại | {0,1; 0,4} | 0,1 | 0,4 |
| mDeBERTa-v3 (đã học NLI) | Tốc độ học (AdamW) | {2·10⁻⁵; 10⁻⁵} | - | 10⁻⁵ |
| mDeBERTa-v3 (đã học NLI) | Kích thước batch | {32; 16} | - | 16 |
| mDeBERTa-v3 (đã học NLI) | Số epoch | {3; 7} | - | 7 |
| mDeBERTa-v3 (đã học NLI) | Dropout lớp phân loại | {0,1; 0,4} | - | 0,4 |
| Qwen2.5-7B (prompting) | Số ví dụ mẫu (k) | Cố định trước | 0 (zero-shot, S0) | 6 (few-shot, 2/nhãn) |
| PhoBERT + PoE | Hệ số C mô hình thiên lệch (LR) | Cố định theo [22] | 1 (5 đặc trưng) | 1 (5 đặc trưng, S3) |

* Chú thích: Mô hình nhãn đa số không có siêu tham số; mô hình luôn dự đoán nhãn xuất hiện nhiều nhất trong tập huấn luyện (contradiction ở S1 và neutral ở S2, cho accuracy xấp xỉ 33%). Ở kịch bản S3, PhoBERT-base, XLM-R-base, PhoBERT + PoE và PhoBERT (PoE S1 → ViANLI) dùng cùng cấu hình siêu tham số như S2 (cấu hình B ở Bảng 3.4). Các thiết lập cố định khác gồm: TF-IDF 1-2-gram (min_df = 2, sublinear tf) ghép 5 đặc trưng so sánh; fastText + FFNN dùng batch 128 và dừng sớm patience 3; BiLSTM dùng FFNN 512, lr 10⁻³, batch 64 và gradient clipping 5; các mô hình Transformer dùng AdamW với weight decay 0,01, warmup 10% và tối đa 256 token; mDeBERTa-v3 dùng checkpoint `MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7` (dev macro F1 cấu hình A là 0,507 và cấu hình B là 0,511); Qwen2.5-7B (`Qwen/Qwen2.5-7B-Instruct`, lượng tử hóa 4-bit) dùng prompt trắc nghiệm A/B/C cố định.

### 4.5. Kết quả chính

Kết quả đánh giá trên các tập kiểm tra được tách thành ba bảng tương ứng với ba kịch bản: Bảng 4.4 (kịch bản S1), Bảng 4.5 (kịch bản S2) và Bảng 4.6 (kịch bản S3), giữ nguyên thứ tự mô hình ở cả ba bảng và in đậm kết quả cao nhất ở mỗi cột. Mức đoán ngẫu nhiên là 33,3%. Các mô hình nơron được huấn luyện hoặc tinh chỉnh (từ fastText + FFNN đến mDeBERTa-v3) báo cáo trung bình ± độ lệch chuẩn qua 3 seed (42, 123, 2024).

**Bảng 4.4.** *Kết quả kịch bản S1 (huấn luyện trên 100.000 cặp XNLI tiếng Việt, đơn vị %).* Ký hiệu * chỉ các mô hình đánh giá trực tiếp ở S0 (không huấn luyện trên XNLI của nhóm).

| Mô hình | XNLI (Acc) | XNLI (Macro F1) | ViANLI (Acc) | ViANLI (Macro F1) | ViNLI (Acc) | ViNLI (Macro F1) |
|---|---|---|---|---|---|---|
| Nhãn đa số | 33,3 | 16,7 | 33,3 | 16,7 | 32,6 | 16,4 |
| TF-IDF + LR | 59,1 | 59,1 | 21,4 | 21,6 | 51,7 | 50,5 |
| Chỉ hypothesis (TF-IDF + LR) | 53,8 | 53,7 | 33,2 | 31,6 | 44,4 | 43,5 |
| fastText + FFNN | 53,3 ± 0,4 | 53,3 ± 0,4 | 27,2 ± 0,8 | 26,4 ± 1,3 | 47,7 ± 0,8 | 46,1 ± 0,8 |
| BiLSTM | 63,5 ± 0,3 | 63,4 ± 0,3 | 25,9 ± 0,3 | 24,6 ± 0,3 | 53,4 ± 0,8 | 52,2 ± 0,4 |
| PhoBERT-base | 76,6 ± 0,6 | 76,7 ± 0,7 | 28,0 ± 0,6 | 27,6 ± 0,5 | 71,2 ± 0,5 | 70,8 ± 0,5 |
| XLM-R-base | 75,6 ± 0,6 | 75,6 ± 0,6 | 26,2 ± 0,7 | 25,8 ± 0,8 | 68,2 ± 0,3 | 67,7 ± 0,3 |
| mDeBERTa-v3 (đã học NLI)* | **79,3** | **79,4** | 38,7 | 38,0 | **74,1** | **74,1** |
| Qwen2.5-7B (prompting)* | 63,0 | 61,4 | **42,7** | **39,8** | 67,4 | 67,3 |
| PhoBERT + PoE (khử thiên lệch) | 76,0 ± 0,4 | 76,0 ± 0,4 | 32,8 ± 0,9 | 32,1 ± 0,9 | 71,0 ± 0,9 | 70,6 ± 0,9 |

**Bảng 4.5.** *Kết quả kịch bản S2 (huấn luyện trên 8.012 cặp ViANLI, đơn vị %).* Ký hiệu † chỉ Qwen2.5-7B ở chế độ few-shot (6 ví dụ từ ViANLI train, trung bình 3 bộ ví dụ).

| Mô hình | ViANLI (Acc) | ViANLI (Macro F1) | ViNLI (Acc) | ViNLI (Macro F1) |
|---|---|---|---|---|
| Nhãn đa số | 33,3 | 16,7 | 34,3 | 17,0 |
| TF-IDF + LR | 45,1 | 41,1 | 27,9 | 27,2 |
| Chỉ hypothesis (TF-IDF + LR) | 31,7 | 30,9 | 42,9 | 42,2 |
| fastText + FFNN | 37,0 ± 2,5 | 35,8 ± 1,7 | 33,7 ± 1,3 | 32,0 ± 2,0 |
| BiLSTM | 36,8 ± 2,8 | 36,1 ± 2,1 | 38,5 ± 1,3 | 37,4 ± 1,9 |
| PhoBERT-base | 44,4 ± 1,6 | 44,1 ± 1,7 | 54,4 ± 1,6 | 54,4 ± 1,5 |
| XLM-R-base | 43,1 ± 0,4 | 37,1 ± 3,5 | 30,4 ± 2,1 | 24,6 ± 3,6 |
| mDeBERTa-v3 (đã học NLI) | 47,7 ± 0,9 | 47,7 ± 0,9 | 70,9 ± 0,5 | 70,8 ± 0,5 |
| Qwen2.5-7B (prompting)† | 45,9 ± 0,2 | 44,0 ± 0,5 | **72,7 ± 1,0** | **72,7 ± 1,1** |
| Ensemble (PhoBERT + XLM-R + mDeBERTa-v3, S2) | **48,5** | **47,9** | 60,0 | 60,1 |

**Bảng 4.6.** *Kết quả kịch bản S3 (học chuyển giao từ XNLI sang ViANLI, đơn vị %).*

| Mô hình | ViANLI (Acc) | ViANLI (Macro F1) | ViNLI (Acc) | ViNLI (Macro F1) |
|---|---|---|---|---|
| PhoBERT-base | 44,6 ± 0,5 | 44,3 ± 0,5 | 69,9 ± 1,4 | 69,6 ± 1,5 |
| XLM-R-base | 43,3 ± 1,4 | 42,8 ± 1,4 | 63,4 ± 1,2 | 63,2 ± 1,3 |
| PhoBERT + PoE (khử thiên lệch) | 43,1 ± 0,1 | 43,0 ± 0,1 | **72,3 ± 0,5** | **72,2 ± 0,5** |
| PhoBERT (PoE S1 → ViANLI) | 44,8 ± 0,2 | 44,7 ± 0,4 | 71,3 ± 0,8 | 71,1 ± 0,8 |
| Ensemble (PhoBERT S3 + XLM-R S3 + mDeBERTa-v3 S2) | **46,3** | **46,2** | **72,3** | **72,2** |

Các mô hình tổ hợp (ensemble) được tạo bằng bỏ phiếu đa số, với các mô hình thành viên được chọn từ trước, khi chưa xem kết quả trên tập kiểm tra. Ngoài hai ensemble đa mô hình ở Bảng 4.5 và Bảng 4.6, nhóm cũng thử ensemble bỏ phiếu 3 seed của riêng PhoBERT-base: ở S2 đạt 43,9% accuracy / 43,8% macro F1 trên ViANLI và 54,8% / 54,8% trên ViNLI; ở S3 đạt 44,8% / 44,5% trên ViANLI và 70,2% / 70,0% trên ViNLI. Vì các kết quả này chỉ chênh trong khoảng ±0,5 điểm so với trung bình từng seed nên không đưa vào bảng chính.

![So sánh accuracy các mô hình](../results/figures/so_sanh_mo_hinh.png)

**Hình 4.1.** *So sánh accuracy các mô hình trên ViANLI test và ViNLI test.*

Từ Bảng 4.4 đến Bảng 4.6 và Hình 4.1, có thể rút ra sáu nhận xét chính:

- **Hiệu năng trên XNLI và hiện tượng lộ nhãn (Bảng 4.4):** Mọi mô hình có huấn luyện đều vượt xa mức ngẫu nhiên (33,3%), trong đó PhoBERT-base đạt cao nhất trong nhóm huấn luyện ở S1 (76,6% accuracy). TF-IDF + LR (59,1%) vượt fastText + FFNN (53,3%) vì phép lấy trung bình vector từ làm mất thông tin về các từ trùng nhau giữa hai câu, trong khi TF-IDF + LR có sẵn đặc trưng này. Biến thể chỉ dùng hypothesis vẫn đạt 53,8% trên XNLI (cao hơn mô hình nhãn đa số khoảng 20 điểm), xác nhận XNLI tồn tại hiện tượng lộ nhãn qua hypothesis rõ rệt; trái lại trên ViANLI, mô hình này chỉ đạt 31,7% (S2), xấp xỉ mức ngẫu nhiên.
- **Sự khác biệt giữa S1, S2 và S3 (Bảng 4.4 đến Bảng 4.6):** Khi huấn luyện trên XNLI (S1), mọi mô hình đều đạt dưới mức ngẫu nhiên trên ViANLI (21,4-28,0%), dù vẫn đạt 47,7-71,2% trên ViNLI. Khi huấn luyện trên ViANLI (S2), TF-IDF + LR đạt 45,1% trên ViANLI (ngang PhoBERT-base 44,4%), nhưng giảm mạnh xuống 27,9% trên ViNLI (thấp hơn mô hình nhãn đa số), trong khi PhoBERT-base vẫn giữ được 54,4% - cho thấy TF-IDF + LR chủ yếu khai thác tương quan bề mặt đặc thù của ViANLI (phân tích chi tiết ở mục 5). Học chuyển giao (S3) không làm tăng điểm trên ViANLI nhưng giúp giữ lại kết quả trên ViNLI (PhoBERT-base đạt 69,9% so với 54,4% ở S2).
- **Độ ổn định của XLM-R-base ở S2:** Trên ViANLI, macro F1 của ba seed lần lượt là 41,0%, 34,1% và 36,1% (riêng seed 123 không dự đoán đúng mẫu contradiction nào), dù accuracy vẫn ổn định quanh 43,1 ± 0,4%. Học chuyển giao ở S3 khắc phục được hiện tượng này, đưa macro F1 lên 42,8 ± 1,4%.
- **Các mô hình mở rộng (mDeBERTa-v3, Qwen2.5-7B và ensemble):** mDeBERTa-v3 (đã học sẵn 2,7 triệu cặp NLI đa ngữ, gồm cả ANLI) đạt 38,7% trên ViANLI ngay cả khi chưa tinh chỉnh (S0) - là mô hình phân loại nhỏ duy nhất vượt mức ngẫu nhiên khi chưa học ViANLI - và tăng lên 47,7 ± 0,9% sau khi tinh chỉnh (S2), cao hơn PhoBERT-base 3,3 điểm. Ensemble ba mô hình ở S2 đạt 48,5% trên ViANLI, chỉ cao hơn mDeBERTa-v3 dùng riêng 0,8 điểm (nằm trong mức dao động giữa các seed). Qwen2.5-7B không cần huấn luyện đạt 63,0% trên XNLI và 42,7% trên ViANLI ở chế độ zero-shot (lệch nhiều về nhãn neutral); với 6 ví dụ few-shot, mô hình đạt 45,9% trên ViANLI và 72,7% trên ViNLI, đổi lại thời gian dự đoán chậm hơn PhoBERT-base khoảng 150 lần.
- **Khử thiên lệch bằng Product of Experts (PoE):** Khi ghép thêm mô hình thiên lệch 5 đặc trưng bề mặt lúc huấn luyện PhoBERT-base ở S1, kết quả trên ViANLI tăng từ 28,0% / 27,6% lên 32,8% / 32,1% (accuracy / macro F1; p = 0,004), trong khi XNLI giảm nhẹ (76,0% so với 76,6%) và ViNLI gần như không đổi (71,0% so với 71,2%). Khi kết hợp với học chuyển giao (S3), PoE không làm tăng kết quả trên ViANLI (44,8% ở PoE S1 → ViANLI và 43,1% ở PoE cả hai giai đoạn, so với 44,6% của PhoBERT S3), nhưng khử thiên lệch ở cả hai giai đoạn đưa ViNLI lên 72,3 ± 0,5%, chủ yếu ở nhóm câu trùng nhiều từ (từ 54,7% lên 64,0%).
- **Kiểm định ý nghĩa thống kê (bootstrap):** Các chênh lệch có ý nghĩa thống kê gồm: PhoBERT-base > BiLSTM > fastText + FFNN trên XNLI; S3 > S2 và mDeBERTa-v3 > PhoBERT-base trên ViNLI (trên 15 điểm); PoE ở S1 tăng 4,8 điểm accuracy trên ViANLI (khoảng tin cậy 95%: 3,3 đến 6,3). Chênh lệch giữa mDeBERTa-v3 và PhoBERT-base trên ViANLI (3,3 điểm, khoảng tin cậy 95%: [0,1; 6,6]) có ý nghĩa nhưng sát ngưỡng. Ngược lại, không đủ cơ sở thống kê để phân biệt Qwen2.5-7B few-shot với PhoBERT-base S2, S3 với S2 trên ViANLI, hai ensemble với mDeBERTa-v3, cũng như TF-IDF + LR với PhoBERT-base S2 trên ViANLI. Với 1.000 mẫu kiểm tra, các chênh lệch dưới khoảng 3 điểm trên ViANLI chưa đủ cơ sở để kết luận.

### 4.6. Chi phí tính toán

**Bảng 4.7.** *Số tham số và thời gian huấn luyện, dự đoán*

| Mô hình | Số tham số | Thời gian huấn luyện S2 | Thời gian huấn luyện S1 | Dự đoán 1.000 cặp (ViANLI test) | Thiết bị |
|---|---|---|---|---|---|
| Nhãn đa số | 0 (chỉ lưu 1 nhãn) | < 0,01 giây | < 0,01 giây | < 0,01 giây | CPU |
| TF-IDF + LR | 0,21 triệu (S2), 0,82 triệu (S1) | 1,7 giây | 31 giây | 0,1 giây | CPU |
| fastText + FFNN | 0,88 triệu | 2 giây | 54 giây | 0,05 giây | CPU |
| BiLSTM | 8,97 triệu (0,97 triệu được huấn luyện) | 26 giây | 7,6 phút | 0,08 giây | GPU T4 |
| PhoBERT-base | 135 triệu | 6,8 phút | 24,5 phút | 1,8 giây | GPU T4 |
| XLM-R-base | 278 triệu | 11,3 phút | 33,5 phút | 1,9 giây | GPU T4 |
| mDeBERTa-v3 | 279 triệu | 21-36 phút (cấu hình B) | - (không chạy S1) | 5,6 giây | GPU T4 |
| Qwen2.5-7B | 7,6 tỷ (4-bit) | 0 (không huấn luyện) | 0 | 262 giây (zero-shot) | GPU T4 |

Thời gian được đo ở lần chạy seed 42; thời gian của mô hình nhãn đa số và TF-IDF + LR được đo lại trên CPU với cùng mã nguồn (dự đoán trùng 100% với kết quả đã lưu). Thời gian của TF-IDF + LR bao gồm bước tạo đặc trưng TF-IDF; số tham số của mô hình này là số trọng số của Logistic Regression nên phụ thuộc kích thước từ vựng. Thời gian của fastText + FFNN bao gồm bước tính vector câu; từ BiLSTM trở đi đo trên GPU nên không so sánh trực tiếp được với fastText + FFNN.

TF-IDF + LR là mô hình có huấn luyện nhỏ và nhanh nhất, huấn luyện trên ViANLI dưới 2 giây và đạt kết quả ngang PhoBERT-base trên ViANLI, nhưng kém PhoBERT-base 17,5 điểm trên XNLI và 26,5 điểm trên ViNLI (S2). PhoBERT-base tốt hơn BiLSTM khoảng 8 điểm trên ViANLI và 13 điểm trên XNLI, đổi lại số tham số và thời gian huấn luyện lớn gấp khoảng 15 lần. XLM-R-base có số tham số gấp đôi PhoBERT-base, huấn luyện chậm hơn 37% (S1) đến 67% (S2) nhưng không cho kết quả tốt hơn.

## 5. Nhận xét kết quả

### 5.1. So sánh tổng hợp các mô hình

Bảng 5.1 tổng hợp độ chính xác của các mô hình trên ba tập kiểm tra cùng các tiêu chí về chi phí và khả năng sử dụng. Kết quả trên XNLI lấy từ kịch bản S1; kết quả trên ViANLI và ViNLI lấy từ kịch bản S2. Các giá trị dạng trung bình ± độ lệch chuẩn là kết quả của ba lần chạy với ba seed khác nhau.

**Bảng 5.1.** *So sánh tổng hợp các mô hình (độ chính xác, %)*

| Mô hình | XNLI (S1) | ViANLI (S2) | ViNLI (S2) | Số tham số | Huấn luyện S2 | Dự đoán 1.000 cặp | Khả năng giải thích | Dữ liệu cần |
|---|---|---|---|---|---|---|---|---|
| Nhãn đa số | 33,3 | 33,3 | 34,3 | 0 | < 0,01 giây | < 0,01 giây | Hoàn toàn | Không |
| TF-IDF + LR | 59,1 | 45,1 | 27,9 | 0,21 triệu | 1,7 giây | 0,1 giây | Cao | Ít |
| fastText + FFNN | 53,3 ± 0,4  | 37,0 ± 2,5 | 33,7 ± 1,3 | 0,88 triệu | 2 giây | 0,05 giây | Thấp | Ít |
| BiLSTM | 63,5 ± 0,3  | 36,8 ± 2,8 | 38,5 ± 1,3 | 8,97 triệu | 26 giây | 0,08 giây | Thấp | Trung bình |
| PhoBERT-base | 76,6 ± 0,6  | 44,4 ± 1,6 | 54,4 ± 1,6 | 135 triệu | 6,8 phút | 1,8 giây | Rất thấp | Nhiều |
| XLM-R-base | 75,6 ± 0,6  | 43,1 ± 0,4  | 30,4 ± 2,1 | 278 triệu | 11,3 phút | 1,9 giây | Rất thấp | Nhiều |
| mDeBERTa-v3 | 79,3* | 47,7 ± 0,9 | 70,9 ± 0,5 | 279 triệu | 21-36 phút | 5,6 giây | Rất thấp | Rất nhiều |
| Qwen2.5-7B | 63,0* | 45,9 ± 0,2† | 72,7 ± 1,0† | 7,6 tỷ | Không huấn luyện | Khoảng 260 giây | Thấp | 0-6 ví dụ |

* Không huấn luyện trên dữ liệu của nhóm (S0, zero-shot). † Qwen2.5-7B với 6 ví dụ trong prompt (few-shot), trung bình 3 bộ ví dụ.

### 5.2. So sánh với số liệu công bố

**Bảng 5.2.** *So sánh với số liệu công bố (độ chính xác, %)*

| Thiết lập | Nhóm | Công bố | Nguồn | Giải thích chênh lệch |
|---|---|---|---|---|
| PhoBERT-base, S2, ViANLI | 44,4 ± 1,6 | 44,3 | [2], Bảng 10 | Cùng thiết lập; chênh 0,1 điểm, nhỏ hơn độ lệch chuẩn giữa các seed |
| XLM-R-base, S2, ViANLI | 43,1 ± 0,4 | 44,8 | [2], Bảng 10 | Chênh 1,7 điểm; ba seed của nhóm đạt 42,9-43,6%; bài báo không ghi số lần chạy |
| PhoBERT-base, S1, XNLI | 76,6 ± 0,6 | 78,5 | [8], Bảng 3 | Nhóm dùng 100.000 cặp, bài báo dùng đủ 392.702 cặp |
| XLM-R-base, S1, XNLI | 75,6 ± 0,6 | 76,5 | [9], Bảng 1 | Bài báo tinh chỉnh trên tiếng Anh rồi đánh giá trên tiếng Việt; nhóm tinh chỉnh trên dữ liệu tiếng Việt dịch máy |

Như Bảng 5.2 cho thấy, kết quả của nhóm khớp với số liệu công bố trong khoảng 1-2 điểm. Với PhoBERT-base trên ViANLI, hai kết quả gần như trùng nhau (44,4% so với 44,3%). Các chênh lệch còn lại có thể giải thích bằng lượng dữ liệu huấn luyện hoặc cách thiết lập khác nhau. Điều này cho thấy cách cài đặt và đánh giá của nhóm là đúng, và các nhận xét ở những phần sau, chẳng hạn mô hình học tương quan bề mặt hay các mô hình ở S1 dưới mức ngẫu nhiên trên ViANLI, không phải do lỗi cài đặt. mDeBERTa-v3 đạt 47,7%, cao hơn mọi mô hình base trong bài ViANLI (44,3-44,8%), nhưng bài báo không có mô hình nào đã học NLI từ trước nên hai kết quả không so sánh trực tiếp được.

### 5.3. Trả lời các câu hỏi nghiên cứu

**CH1 (S1): Khi huấn luyện trên dữ liệu dịch máy (XNLI tiếng Việt): (a) mô hình có tổng quát tốt sang dữ liệu tiếng Việt gốc (ViNLI) hay không? (b) mô hình hoạt động thế nào trên dữ liệu đối kháng (ViANLI)?**

Câu trả lời ngắn gọn là **có** với dữ liệu tiếng Việt gốc (ViNLI), nhưng **không** với dữ liệu đối kháng (ViANLI).

- **(a) Tổng quát sang ViNLI:** PhoBERT-base huấn luyện ở S1 đạt 71,2% trên ViNLI, không thấp hơn nhiều so với 76,6% trên XNLI (XLM-R-base đạt 68,2% so với 75,6%). Việc huấn luyện trên câu dịch máy không làm mô hình suy giảm mạnh khi đánh giá trên văn bản tiếng Việt gốc không đối kháng.
- **(b) Hiệu năng trên ViANLI:** Mọi mô hình ở S1 đều đạt thấp hơn mức ngẫu nhiên trên ViANLI (21,4-28,0%). Phân tích lỗi cho thấy nguyên nhân là mô hình học từ XNLI quy luật "hai câu trùng nhiều từ thì là entailment": ở nhóm câu trùng nhiều từ của ViANLI, PhoBERT-base S1 chỉ đúng 21,3%, và trên toàn tập kiểm tra mô hình đoán entailment cho khoảng 150/333 câu neutral cùng 140/333 câu contradiction (trung bình 3 seed), đúng vào quy luật bề mặt mà ViANLI được thiết kế để vô hiệu hóa (mục 2.3).

**CH2 (S2): Khi chỉ có một lượng nhỏ dữ liệu đối kháng (8.012 cặp câu trong tập huấn luyện ViANLI): (a) các mô hình đạt hiệu năng đến mức nào? (b) mô hình thật sự suy luận hay chủ yếu học các quy luật bề mặt? (c) mức độ lộ nhãn qua hypothesis giữa XNLI và ViANLI khác nhau ra sao?**

Với 8.012 cặp câu ViANLI, các mô hình chỉ đạt quanh 37-48% và phần lớn hiệu năng vẫn đến từ các quy luật bề mặt thay vì suy luận thực sự; trong khi đó, hiện tượng lộ nhãn qua hypothesis rất rõ rệt ở XNLI nhưng gần như không còn ở ViANLI.

- **(a) Mức hiệu năng đạt được:** Độ chính xác ở S2 dao động từ khoảng 37% (fastText + FFNN, BiLSTM) lên 43-45% (XLM-R-base, PhoBERT-base, TF-IDF + LR) và cao nhất ở mô hình đơn là 47,7% với mDeBERTa-v3 (48,5% với ensemble S2), còn rất xa mức đạt được trên XNLI và ViNLI.
- **(b) Suy luận thực sự hay quy luật bề mặt:** Phần lớn hiệu năng trên ViANLI đến từ tương quan bề mặt. TF-IDF + LR đạt 45,1% trên ViANLI nhưng tụt xuống chỉ còn 27,9% trên ViNLI. PhoBERT-base S2 học một quy luật đảo chiều so với S1 ("trùng nhiều từ thì không phải entailment"), khiến nhóm câu trùng nhiều từ trên ViNLI chỉ đúng 40,1%. Ngoài ra, đặc điểm chia tập chính thức theo cặp câu của ViANLI (mục 2.2) khiến mô hình học thuộc quan hệ "premise → nhãn" bị dự đoán ngược trên tập kiểm tra.
- **(c) Mức độ lộ nhãn qua hypothesis:** Mô hình chỉ dùng hypothesis (TF-IDF + LR) đạt 53,8% trên XNLI (cao hơn mô hình nhãn đa số hơn 20 điểm), xác nhận hiện tượng lộ nhãn qua hypothesis rõ rệt ở XNLI; ngược lại, trên ViANLI mô hình này chỉ đạt 31,7% (S2), xấp xỉ mức đoán ngẫu nhiên.

**CH3 (S3): Trong thiết lập học chuyển giao (transfer learning) từ XNLI sang ViANLI: (a) học chuyển giao có tốt hơn chỉ huấn luyện trên ViANLI hay không? (b) mô hình đơn ngữ PhoBERT và mô hình đa ngữ XLM-R khác nhau thế nào về hiệu năng và độ ổn định?**

Học chuyển giao từ XNLI không làm tăng điểm tổng trên ViANLI nhưng giúp giữ lại kiến thức tổng quát trên ViNLI và cải thiện độ ổn định; đồng thời PhoBERT-base vượt trội hoặc ngang XLM-R-base ở mọi kịch bản dù chỉ có khoảng một nửa số tham số.

- **(a) Tác động của học chuyển giao:** Trên ViANLI, S3 gần như ngang S2 (PhoBERT-base 44,6% so với 44,4%), nhưng cải thiện rõ ở nhóm câu trùng nhiều từ (49,9% so với 44,3%) và nhóm câu có từ phủ định trong hypothesis (43,3% so với 36,4%). Trên ViNLI, S3 giữ lại được gần hết hiệu năng của S1 (69,9% so với 71,2%), trong khi S2 chỉ đạt 54,4%. Chỉ khi học chuyển giao từ nguồn dữ liệu NLI lớn hơn nhiều và có dữ liệu đối kháng (như mDeBERTa-v3) thì kết quả trên ViANLI mới tăng lên 47,7%.
- **(b) So sánh PhoBERT-base và XLM-R-base:** PhoBERT-base (135 triệu tham số) đạt kết quả cao hơn hoặc tương đương XLM-R-base (278 triệu tham số) ở mọi kịch bản. Đặc biệt, ở S2 trên ViANLI, XLM-R-base mất ổn định nặng ở nhãn contradiction (F1 trung bình ba seed chỉ 8,8%, riêng seed 123 không đoán contradiction câu nào); học chuyển giao ở S3 khắc phục được hiện tượng này (đưa F1 nhãn contradiction lên 37,8% và macro F1 chung lên 42,8 ± 1,4%).

### 5.4. Diễn giải các mẫu dự đoán đúng và sai

Để hiểu mô hình đúng và sai ở đâu, nhóm diễn giải 20 mẫu trong tập kiểm tra ViANLI, lấy PhoBERT-base ở kịch bản S2 làm mốc. Phần này trình bày 3 mẫu tiêu biểu PhoBERT-base dự đoán đúng (Bảng 5.3) và 3 mẫu tiêu biểu dự đoán sai (Bảng 5.4), mỗi mẫu đại diện cho một hiện tượng ngôn ngữ hoặc nhóm lỗi khác nhau, kèm bảng tóm tắt bốn nhóm lỗi trên toàn bộ 10 mẫu sai (Bảng 5.5). Danh sách đầy đủ cả 20 mẫu (10 mẫu đúng và 10 mẫu sai) được trình bày ở Phụ lục B (Bảng B.1 và Bảng B.2). Nhãn được viết tắt: E là entailment, N là neutral, C là contradiction.

**Bảng 5.3.** *Ba mẫu tiêu biểu PhoBERT-base (S2) dự đoán đúng (số thứ tự tương ứng với Bảng B.1)*

| Mẫu | Hiện tượng | Premise | Hypothesis | Nhãn | Dự đoán | Giải thích |
|---|---|---|---|---|---|---|
| 1 | Phủ định và đồng tham chiếu (NEG, COREF) | "10 năm nữa ư, chắc là không", Tim Cook đáp. | Ông Cook cho rằng nó sẽ diễn ra sau 10 năm. | C | PhoBERT: C; fastText: E; BiLSTM: N | "Không" phủ định đúng điều hypothesis khẳng định, "nó" chỉ sự việc "10 năm nữa". PhoBERT-base đọc hai câu cùng lúc nên nối được hai chi tiết này. |
| 2 | Diễn đạt lại ít trùng từ (PARA) | Electrified G80 là mẫu ôtô điện đầu tiên của Genesis. | Electrified G80 là đứa con thứ nhất của Genesis chạy bằng pin. | E | PhoBERT: E; TF-IDF+LR, fastText, BiLSTM: N | Hypothesis diễn đạt lại bằng cách nói ẩn dụ ("đứa con thứ nhất", "chạy bằng pin"). Ít từ trùng nên các mô hình cổ điển và nơron nhỏ chọn N. |
| 6 | Lượng từ giới hạn (QUANT) | Camera gắn ở tầng trên của tên lửa Electron ghi lại quá trình phóng tên lửa. | Chỉ dùng thiết bị quay hình dưới đất để quay lại toàn bộ quá trình phóng tên lửa. | C | PhoBERT: C; TF-IDF+LR, fastText, BiLSTM: N | Lượng từ "chỉ" loại trừ camera gắn trên tên lửa mà premise nhắc tới. |

Xét trên đủ 10 mẫu đúng ở Bảng B.1, PhoBERT-base làm tốt ở các cặp câu đòi hỏi đối chiếu trực tiếp từng chi tiết giữa hai câu: xác định phạm vi phủ định (mẫu 1, 5), lượng từ giới hạn "chỉ" (mẫu 6, 8), phân biệt "trông giống" với "là" (mẫu 3) và nhận diện diễn đạt lại ít trùng từ (mẫu 2, 7). Trên chính 10 mẫu này, các mô hình nhẹ chủ yếu dựa vào độ trùng từ và sự xuất hiện bề mặt của từ phủ định: fastText + FFNN đoán entailment cho 6/10 mẫu, còn TF-IDF + LR đoán contradiction chỉ vì thấy từ "không" (mẫu 10). Điều này minh họa trực tiếp lợi thế của cơ chế self-attention khi đọc chung hai câu (mục 3.2).

**Bảng 5.4.** *Ba mẫu tiêu biểu PhoBERT-base (S2) dự đoán sai (số thứ tự tương ứng với Bảng B.2)*

| Mẫu | Nhóm lỗi | Premise | Hypothesis | Nhãn | Dự đoán | Giải thích |
|---|---|---|---|---|---|---|
| 1 | Đảo vai / đổi thực thể (ROLE) | Người nhận tim là chàng trai 27 tuổi ngụ Đồng Nai bị cơ tim giãn, suy tim độ 4. | Đồng Nai đã xin một trái tim. | C | PhoBERT: E; từ TF-IDF+LR đến mDeBERTa-v3: E hoặc N | Người nhận tim là chàng trai, không phải "Đồng Nai". Mọi mô hình đều sai vì hai câu cùng chủ đề. |
| 2 | Kiến thức nền / thành ngữ (WORLD) | Chia sẻ với báo giới, anh Tang cho biết vô cùng bàng hoàng khi "nuôi con tu hú" ba năm qua. | Con tu hú đã được anh Tang chăm sóc ba năm. | C | PhoBERT: N; mDeBERTa-v3, Qwen2.5-7B: E | "Nuôi con tu hú" là thành ngữ chỉ việc nuôi con không phải con mình, còn hypothesis hiểu theo nghĩa đen. |
| 9 | Tính toán số học (NUM) | Chỉ kiểm soát bóng 37%, Chelsea vẫn tạo nhiều cơ hội ghi bàn hơn Real. | Real kiểm soát bóng 63%, phần còn lại là của Chelsea. | E | PhoBERT: C | Cần tính 100% − 37% = 63%. Mô hình thấy hai con số khác nhau nên đoán contradiction. |

Tổng hợp trên toàn bộ 10 mẫu sai của PhoBERT-base (S2) ở Bảng B.2, các lỗi tập trung vào bốn nhóm chính như tóm tắt ở Bảng 5.5.

**Bảng 5.5.** *Tóm tắt bốn nhóm lỗi của PhoBERT-base (S2) trên 10 mẫu sai (Bảng B.2)*

| Nhóm lỗi | Mẫu (Bảng B.2) | Số lượng | Đặc điểm lỗi |
|---|---|---|---|
| Tính toán và hiểu ý nghĩa con số (NUM) | 3, 8, 9 | 3/10 | Không thực hiện được phép trừ (1990 − 1984 = 6; 100% − 37% = 63%) hoặc không hiểu tỉ lệ rất hiếm; thường coi hai con số khác nhau là mâu thuẫn. |
| Kiến thức nền, thành ngữ và suy luận một bước (WORLD) | 2, 4, 6 | 3/10 | Hiểu thành ngữ theo nghĩa đen ("nuôi con tu hú"), không suy ra hàm ý từ trạng thái ("ly hôn") hoặc ý định ẩn trong câu hỏi. |
| Đảo vai hoặc đổi hành động cùng chủ đề (ROLE) | 1, 5 | 2/10 | Giữ nguyên bối cảnh và nhiều từ gần nhau nên mô hình đoán E hoặc N dù chủ thể hay hành động đã đổi (mẫu 1 làm sai mọi mô hình). |
| Ảnh hưởng quy luật trùng từ của tập huấn luyện | 7, 10 | 2/10 | Bị chi phối bởi quy luật trùng từ (mẫu 7: S1 đoán E, S2 đoán C, chỉ S3 đúng N) hoặc bỏ qua chi tiết thêm mới ("chồng" so với "hẹn hò"). |

Hai mẫu đáng chú ý khác trong Bảng B.2 cho thấy bản chất của các quy luật bề mặt: ở mẫu 7 (độ trùng từ 0,6), cùng một cặp câu nhưng PhoBERT-base học trên XNLI (S1) đoán entailment, học trên ViANLI (S2) đoán contradiction và chỉ khi học chuyển giao (S3) mới đoán đúng neutral; ở mẫu 8, TF-IDF + LR và fastText + FFNN đoán đúng entailment nhưng không phải nhờ tính 1990 − 1984 = 6 mà chỉ nhờ quy luật "trùng ít từ thì là entailment". Trên toàn tập kiểm tra ViANLI, có 53 câu (5%) mà mọi mô hình đều dự đoán sai ở mọi lần chạy, phần lớn thuộc hai nhóm đầu: cần tính toán hoặc cần kiến thức nền.

### 5.5. Thử cải thiện kết quả

Sau khi nhận thấy các mô hình từ TF-IDF + LR đến PhoBERT-base và XLM-R-base đều gặp khó trên ViANLI, nhóm thử nghiệm bốn hướng cải thiện với kết quả tóm tắt như sau:

1. **Dùng mô hình đã học NLI đa ngữ quy mô lớn (mDeBERTa-v3):** Khi đánh giá trực tiếp chưa tinh chỉnh (S0), mDeBERTa-v3 đạt 38,7% trên ViANLI - là mô hình phân loại nhỏ duy nhất vượt mức ngẫu nhiên khi chưa học bộ này (bên cạnh Qwen2.5-7B zero-shot đạt 42,7%). Sau khi tinh chỉnh thêm trên ViANLI (S2), mô hình đạt 47,7 ± 0,9%, cao hơn PhoBERT-base 3,3 điểm (kiểm định t trên 3 seed cho p = 0,049; bootstrap ghép cặp cho khoảng tin cậy 95% là [0,1; 6,6], tức có ý nghĩa thống kê nhưng sát ngưỡng).
2. **Kết hợp nhiều mô hình bằng bỏ phiếu đa số (ensemble):** Với các thành viên cố định trước khi xem tập kiểm tra, ensemble gần như không cải thiện độ chính xác trên ViANLI (đạt 48,5% ở S2 và 46,3% ở S3 so với 47,7 ± 0,9% của mDeBERTa-v3 dùng riêng; chênh lệch nằm trong mức dao động giữa các seed), vì các mô hình yếu hơn thường cùng mắc lỗi trên các câu giống nhau. Riêng ensemble S3 tăng nhẹ trên ViNLI (72,3% so với 70,9% của mDeBERTa-v3 S2).
3. **Dùng mô hình ngôn ngữ lớn không huấn luyện (Qwen2.5-7B):** Ở chế độ zero-shot, Qwen2.5-7B đạt 63,0% trên XNLI và 42,7% trên ViANLI nhưng lệch nhiều về nhãn neutral. Khi cung cấp 6 ví dụ mẫu (few-shot), mô hình đạt 45,9 ± 0,2% trên ViANLI (tương đương PhoBERT-base S2, p = 0,25) và 72,7 ± 1,0% trên ViNLI - cao nhất trong nhóm mô hình có dùng dữ liệu ViANLI (mDeBERTa-v3 S0 đạt 74,1%). Đổi lại, tốc độ dự đoán chậm hơn PhoBERT-base khoảng 150 lần. Đáng chú ý, Qwen2.5-7B không dựa vào quy luật trùng từ của ViANLI: ở nhóm câu trùng ít từ, mô hình chỉ đúng 38,6%, trong khi các mô hình huấn luyện trên ViANLI đạt 47-58% nhờ quy luật đó.
4. **Khử thiên lệch bằng Product of Experts (PoE):** Thay vì chỉ tối ưu điểm số, nhóm ghép thêm mô hình thiên lệch 5 đặc trưng bề mặt của TF-IDF + LR lúc huấn luyện PhoBERT-base để buộc mô hình chính không phụ thuộc quy luật trùng từ (khi dự đoán chỉ dùng PhoBERT-base). Ở S1, PoE đưa kết quả ViANLI từ 28,0% lên 32,8% (macro F1 tăng 4,5 điểm, p = 0,004; riêng nhóm câu trùng nhiều từ tăng từ 21,3% lên 27,2%), trong khi XNLI chỉ giảm 0,6 điểm và ViNLI giữ nguyên - dù vẫn dưới mức ngẫu nhiên. Khi kết hợp với học chuyển giao (S3), PoE không tăng điểm trên ViANLI (44,8% ở PoE S1 → ViANLI và 43,1% ở PoE cả hai giai đoạn, so với 44,6% của PhoBERT-base S3), nhưng PoE cả hai giai đoạn nâng kết quả ViNLI lên 72,3% (tăng 2,4 điểm, có ý nghĩa thống kê), chủ yếu ở nhóm câu trùng nhiều từ (54,7% lên 64,0%).

**Tổng kết bốn hướng thử nghiệm:** Hướng cải thiện hiệu quả nhất trên dữ liệu đối kháng là tận dụng kiến thức NLI đã học từ nguồn dữ liệu lớn và đa dạng (mDeBERTa-v3) hoặc dùng mô hình ngôn ngữ lớn kèm vài ví dụ mẫu (Qwen2.5-7B), thay vì ghép các mô hình hiện có bằng bỏ phiếu đa số. Đồng thời, thí nghiệm PoE xác nhận quy luật trùng từ là một nguyên nhân thật khiến mô hình huấn luyện trên XNLI kém trên ViANLI: loại bỏ tương quan này cải thiện khả năng tổng quát hóa sang văn bản tiếng Việt gốc, nhưng chưa thể thay thế dữ liệu huấn luyện đối kháng.

### 5.6. Hạn chế và hướng phát triển

Đồ án còn một số hạn chế. Thứ nhất, do giới hạn GPU trên Google Colab, nhóm chỉ dùng 100.000 trong 392.702 cặp câu huấn luyện của XNLI, nên kết quả ở kịch bản S1 có thể thấp hơn khi dùng toàn bộ dữ liệu. Thứ hai, mỗi mô hình chỉ chạy ba seed và tập kiểm tra ViANLI chỉ có 1.000 câu, nên các chênh lệch dưới khoảng 3 điểm trên ViANLI không kết luận được (kiểm định bootstrap). Thứ ba, các nhóm câu dùng trong phân tích lỗi (có phủ định, có số, độ trùng từ cao hay thấp) được gắn tự động bằng luật chứ chưa được gắn thủ công trên toàn bộ tập kiểm tra. Thứ tư, cách chia tập chính thức theo cặp câu của ViANLI khiến 95,6% premise kiểm tra đã xuất hiện trong tập huấn luyện nhưng phần lớn khác nhãn (mục 2.2), nên kết quả trên ViANLI cần được diễn giải kèm đặc điểm phân chia dữ liệu này. Cuối cùng, mDeBERTa-v3 và Qwen2.5-7B sử dụng kiến thức và dữ liệu từ bên ngoài, nên việc so sánh chúng với nhóm mô hình cơ bản (từ TF-IDF + LR đến PhoBERT-base và XLM-R-base) là so sánh cách tiếp cận chứ không chỉ so sánh kiến trúc mô hình.

Từ các kết quả và hạn chế trên, nhóm đề xuất một số hướng phát triển. Một là khử thiên lệch mạnh hơn: nhóm đã thử Product of Experts với mô hình thiên lệch 5 đặc trưng (mục 5.5); có thể dùng mô hình thiên lệch học được hoặc huấn luyện lâu hơn (PhoBERT + PoE ở S3 vẫn đang tăng ở epoch cuối). Hai là tăng lượng dữ liệu đối kháng tiếng Việt, ví dụ dùng mô hình ngôn ngữ lớn sinh thêm cặp câu rồi kiểm tra thủ công. Ba là tinh chỉnh mô hình ngôn ngữ lớn trên ViANLI bằng các kỹ thuật tiết kiệm tài nguyên như LoRA. Bốn là bổ sung khả năng tính toán (so sánh số, tính tuổi, đổi đơn vị) cho nhóm 53 câu mà mọi mô hình đều dự đoán sai, phần lớn trong số đó cần phép tính hoặc kiến thức nền.

## Kết luận

Đồ án đã xây dựng và so sánh một loạt mô hình cho bài toán suy luận ngôn ngữ tự nhiên tiếng Việt, từ mô hình nhãn đa số, mô hình phân loại với đặc trưng thủ công (TF-IDF + LR), mô hình dùng word embedding (fastText + FFNN), BiLSTM, đến các mô hình Transformer PhoBERT-base và XLM-R-base, cùng hai mô hình thử nghiệm thêm là mDeBERTa-v3 đã học NLI và mô hình ngôn ngữ lớn Qwen2.5-7B. Các mô hình được huấn luyện trên XNLI tiếng Việt và ViANLI, rồi được đánh giá trên ba tập kiểm tra XNLI, ViANLI và ViNLI theo ba kịch bản. Bên cạnh đó, nhóm phân tích thủ công 50 mẫu để hiểu đặc điểm của dữ liệu.

Kết quả cho thấy ba điểm chính. Thứ nhất, mô hình học trên dữ liệu dịch máy vẫn dùng tốt cho văn bản tiếng Việt gốc (PhoBERT-base đạt 71,2% trên ViNLI) nhưng thất bại trên dữ liệu đối kháng, thấp hơn cả mức đoán ngẫu nhiên trên ViANLI. Thứ hai, phần lớn hiệu năng trên ViANLI đến từ các quy luật bề mặt như độ trùng từ giữa hai câu, và các quy luật này đảo chiều giữa các bộ dữ liệu, nên một mô hình đạt điểm cao trên một bộ chưa chắc đã thật sự suy luận. Thí nghiệm khử thiên lệch PoE cho thấy quy luật trùng từ là một nguyên nhân thật: loại bỏ tương quan này giúp tăng điểm trên ViANLI ở kịch bản S1 và tăng điểm trên ViNLI ở kịch bản S3. Thứ ba, học chuyển giao từ XNLI giúp mô hình giữ được kiến thức chung nhưng không tăng điểm trên ViANLI; kết quả tốt nhất (47,7% với mDeBERTa-v3) chỉ đạt được khi tận dụng một lượng lớn dữ liệu NLI đa dạng, có cả dữ liệu đối kháng. Kết quả của nhóm khớp với số liệu công bố trong khoảng 1-2 điểm, cho thấy cách cài đặt và đánh giá là đáng tin cậy.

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

[13] S. Hochreiter and J. Schmidhuber, "Long short-term memory," Neural Computation, vol. 9, no. 8, pp. 1735-1780, 1997.

[14] A. Vaswani, N. Shazeer, N. Parmar, J. Uszkoreit, L. Jones, A. N. Gomez, Ł. Kaiser, and I. Polosukhin, "Attention is all you need," in Proc. NeurIPS, 2017.

[15] Y. Liu, M. Ott, N. Goyal, J. Du, M. Joshi, D. Chen, O. Levy, M. Lewis, L. Zettlemoyer, and V. Stoyanov, "RoBERTa: A robustly optimized BERT pretraining approach," arXiv:1907.11692, 2019.

[16] T. Vu, D. Q. Nguyen, D. Q. Nguyen, M. Dras, and M. Johnson, "VnCoreNLP: A Vietnamese natural language processing toolkit," in Proc. NAACL-HLT (Demonstrations), 2018.

[17] P. He, X. Liu, J. Gao, and W. Chen, "DeBERTa: Decoding-enhanced BERT with disentangled attention," in Proc. ICLR, 2021.

[18] P. He, J. Gao, and W. Chen, "DeBERTaV3: Improving DeBERTa using ELECTRA-style pre-training with gradient-disentangled embedding sharing," in Proc. ICLR, 2023.

[19] M. Laurer, W. van Atteveldt, A. Casas, and K. Welbers, "Less annotating, more classifying: Addressing the data scarcity issue of supervised machine learning with deep transfer learning and BERT-NLI," Political Analysis, 2024.

[20] Qwen Team, "Qwen2.5 technical report," arXiv:2412.15115, 2024.

[21] D. Jurafsky and J. H. Martin, Speech and Language Processing, 3rd ed. draft, 2024. [Online]. Available: [https://web.stanford.edu/~jurafsky/slp3/](https://web.stanford.edu/~jurafsky/slp3/)

[22] C. Clark, M. Yatskar, and L. Zettlemoyer, "Don't Take the Easy Way Out: Ensemble Based Methods for Avoiding Known Dataset Biases," in Proc. 2019 Conf. Empirical Methods in Natural Language Processing and 9th Int. Joint Conf. Natural Language Processing (EMNLP-IJCNLP), Hong Kong, China, 2019, pp. 4069-4082, doi: 10.18653/v1/D19-1418.

[23] H. He, S. Zha, and H. Wang, "Unlearn Dataset Bias in Natural Language Inference by Fitting the Residual," in Proc. 2nd Workshop on Deep Learning Approaches for Low-Resource NLP (DeepLo 2019), Hong Kong, China, 2019, pp. 132-142, doi: 10.18653/v1/D19-6115.

[24] J. R. Landis and G. G. Koch, "The Measurement of Observer Agreement for Categorical Data," Biometrics, vol. 33, no. 1, pp. 159-174, 1977, doi: 10.2307/2529310.

## Phụ lục A. Tổ chức mã nguồn và tái lập kết quả

Toàn bộ mã nguồn, dữ liệu đã xử lý và bản ghi kết quả được lưu tại kho GitHub https://github.com/quanuiter/NLI (tóm tắt ở Bảng A.1). Mỗi lần chạy lưu đầy đủ cấu hình, seed và dự đoán từng mẫu để có thể truy vết và kiểm chứng lại mọi con số trong báo cáo.

**Bảng A.1.** *Tổ chức mã nguồn*

| Thành phần | Vị trí | Nội dung |
|---|---|---|
| Dữ liệu và tiền xử lý | `src/data.py`, `scripts/prepare_data.py`, `scripts/segment_data.py` | Tải ba bộ dữ liệu, chuẩn hóa Unicode NFC, tách từ cho PhoBERT, lấy tập con 100.000 cặp XNLI |
| Phân tích thủ công | `scripts/sample_manual.py`, `scripts/check_manual.py`, `scripts/evaluate_manual_v2.py`, `data/manual/` | Chọn 50 mẫu, bộ thẻ hiện tượng, tính IAA và Cohen's kappa |
| Mô hình | `src/ffnn.py`, `src/bilstm.py`, `src/transformer.py`, `src/debias.py`, `src/llm.py`, `notebooks/` | TF-IDF + LR (notebook 02), fastText + FFNN, BiLSTM, PhoBERT, XLM-R, mDeBERTa-v3, PoE, Qwen2.5-7B |
| Đánh giá | `src/evaluate.py`, `scripts/make_table.py`, `scripts/error_analysis.py`, `scripts/significance.py`, `scripts/ensemble.py` | Độ đo, bảng tổng hợp, phân tích lỗi theo nhóm câu, bootstrap, McNemar, ensemble |
| Kết quả | `results/*.json`, `results/preds/`, `results/analysis/`, `results/figures/` | Bản ghi từng lần chạy, dự đoán từng mẫu, kết quả chọn siêu tham số, biểu đồ |
| Kiểm tra tái lập | `scripts/verify_report.py` | Đối chiếu từng con số trong bảng kết quả với các tệp kết quả đã lưu |

Các mô hình nhỏ (nhãn đa số, TF-IDF + LR, chỉ dùng hypothesis và fastText + FFNN) chạy trực tiếp trên CPU; các mô hình lớn hơn (BiLSTM, PhoBERT-base, XLM-R-base, mDeBERTa-v3 và Qwen2.5-7B) được chạy trên Google Colab với GPU T4 qua các notebook 01-11. Trong mã nguồn và thư mục `results/`, các mô hình dùng mã tệp ngắn (`M0`-`M7`, `M1h`, `M4P`, `M4D`, `E1`-`E4`) để tự động hóa lưu trữ và đối chiếu. Khi chạy lại mô hình nhãn đa số và TF-IDF + LR trên máy khác, dự đoán trùng khớp hoàn toàn với bản ghi đã lưu; đồng thời `scripts/verify_report.py` xác nhận toàn bộ số liệu trong Bảng 4.4, Bảng 4.5 và Bảng 4.6 khớp tuyệt đối với các tệp kết quả.

## Phụ lục B. Hai mươi mẫu diễn giải dự đoán của PhoBERT-base (S2)

Phụ lục này liệt kê đầy đủ 20 mẫu trên tập kiểm tra ViANLI được phân tích ở mục 5.4, gồm 10 mẫu PhoBERT-base (S2) dự đoán đúng (Bảng B.1) và 10 mẫu dự đoán sai (Bảng B.2). Nhãn được viết tắt: E là entailment, N là neutral, C là contradiction.

**Bảng B.1.** *Mười mẫu PhoBERT-base (S2) dự đoán đúng trên tập kiểm tra ViANLI*

| # | Premise | Hypothesis | Nhãn | Dự đoán | Giải thích |
|---|---|---|---|---|---|
| 1 | "10 năm nữa ư, chắc là không", Tim Cook đáp. | Ông Cook cho rằng nó sẽ diễn ra sau 10 năm. | C | PhoBERT: C; fastText: E; BiLSTM: N | "Không" phủ định đúng điều hypothesis khẳng định, "nó" chỉ sự việc "10 năm nữa". PhoBERT đọc hai câu cùng lúc nên nối được hai chi tiết này. |
| 2 | Electrified G80 là mẫu ôtô điện đầu tiên của Genesis. | Electrified G80 là đứa con thứ nhất của Genesis chạy bằng pin. | E | PhoBERT: E; TF-IDF+LR, fastText, BiLSTM: N | Hypothesis diễn đạt lại bằng cách nói ẩn dụ ("đứa con thứ nhất", "chạy bằng pin"). Ít từ trùng nên mô hình cổ điển và nơron nhỏ chọn N. |
| 3 | "Trông anh ta giống một thành viên Chelsea hơn là Real", tờ AS bình luận. | Anh ta là một thành viên của Chelsea. | C | PhoBERT: C; fastText, BiLSTM: E | "Trông giống thành viên Chelsea hơn là Real" ngầm cho biết anh ta là người của Real, không phải Chelsea. Độ trùng từ cao (0,37) khiến fastText và BiLSTM đoán E. |
| 4 | "Không kiểm dịch" là thay đổi quan trọng trong chính sách mở cửa mới của Thái Lan. | Thái Lan nổi bật với chính sách không khai báo y tế. | C | PhoBERT: C; TF-IDF+LR, fastText, BiLSTM: E | "Không kiểm dịch" khác "không khai báo y tế". Hai câu cùng chủ đề và cùng có từ "không" nên các mô hình nhẹ hơn coi là kéo theo. |
| 5 | Thực khách có thể thưởng thức bữa tối ngay gần 22 xác ướp Pharaoh và nữ hoàng Ai Cập. | Xác ướp Pharaoh và nữ hoàng không được trưng bày tại khu vực ăn uống. | C | PhoBERT: C; TF-IDF+LR, fastText, BiLSTM: N | Ăn tối ngay gần xác ướp nghĩa là xác ướp có ở khu vực ăn uống, nên hypothesis phủ định sai. |
| 6 | Camera gắn ở tầng trên của tên lửa Electron ghi lại quá trình phóng tên lửa. | Chỉ dùng thiết bị quay hình dưới đất để quay lại toàn bộ quá trình phóng tên lửa. | C | PhoBERT: C; TF-IDF+LR, fastText, BiLSTM: N | Lượng từ "chỉ" loại trừ camera gắn trên tên lửa mà premise nhắc tới (thẻ QUANT). |
| 7 | Do ảnh hưởng của Covid-19, Ấn Độ đã phong tỏa từ đầu năm 2020, khiến hàng triệu người dân mất việc làm. | Rất nhiều người dân Ấn Độ thất nghiệp do đại dịch Covid-19. | E | PhoBERT: E; TF-IDF+LR, fastText: N; BiLSTM: C | "Hàng triệu người mất việc làm" được diễn đạt lại thành "rất nhiều người thất nghiệp". |
| 8 | Không chỉ mua nhiên liệu, hàng tạp hóa, quần áo, mà nhiều món đồ khác cũng có thể được thanh toán qua điện thoại di động. | Người dùng chỉ có thể dùng điện thoại di động để thanh toán online. | C | PhoBERT: C; fastText, BiLSTM: E | Lượng từ "chỉ" trong hypothesis giới hạn sai phạm vi của premise. Độ trùng từ cao (0,30) khiến fastText và BiLSTM đoán E. |
| 9 | Hayabusa thế hệ mới … siêu môtô mệnh danh là "thần gió" ra trình làng tại Ấn Độ. | Hayabusa là đàn ông. | C | PhoBERT: C; fastText, BiLSTM: E | Hayabusa là một mẫu siêu môtô, không phải người. Hai câu gần như không trùng từ (0,07), và các mô hình nhẹ học trên ViANLI đoán E theo quy luật "trùng ít từ thì là entailment". |
| 10 | Các địa phương dừng lễ hội, hoạt động văn hóa, thể thao … tại nơi công cộng. | Các địa phương từ đó không còn lễ hội. | N | PhoBERT: N; TF-IDF+LR: C; fastText, BiLSTM: E | "Dừng lễ hội" không cho biết từ đó về sau có còn lễ hội hay không. TF-IDF+LR thấy từ "không" nên đoán C. |

**Bảng B.2.** *Mười mẫu PhoBERT-base (S2) dự đoán sai trên tập kiểm tra ViANLI*

| # | Premise | Hypothesis | Nhãn | Dự đoán | Giải thích |
|---|---|---|---|---|---|
| 1 | Người nhận tim là chàng trai 27 tuổi ngụ Đồng Nai bị cơ tim giãn, suy tim độ 4. | Đồng Nai đã xin một trái tim. | C | PhoBERT: E; từ TF-IDF+LR đến mDeBERTa-v3: E hoặc N | Người nhận tim là chàng trai, không phải "Đồng Nai" (thẻ ROLE). Mọi mô hình đều sai vì hai câu cùng chủ đề. |
| 2 | Chia sẻ với báo giới, anh Tang cho biết vô cùng bàng hoàng khi "nuôi con tu hú" ba năm qua. | Con tu hú đã được anh Tang chăm sóc ba năm. | C | PhoBERT: N; mDeBERTa-v3, Qwen2.5-7B: E | "Nuôi con tu hú" là thành ngữ chỉ việc nuôi con không phải con mình, còn hypothesis hiểu theo nghĩa đen. Cần kiến thức thành ngữ (thẻ WORLD). |
| 3 | Tương tự tôm hùm vàng, tôm hùm calico tồn tại với tỷ lệ 1/30.000.000 con. | Tôm hùm vàng cùng với tôm hùm calico thuộc loài tôm phổ biến trên thế giới. | C | PhoBERT: N; hầu hết mô hình: N | Tỉ lệ 1/30.000.000 nghĩa là rất hiếm, trái với "phổ biến". Mô hình phải hiểu ý nghĩa của con số (thẻ NUM). |
| 4 | Theo Hancinema, Hye Kyo vẫn giữ được sức hút từ sau khi ly hôn Song Joong Ki. | Mối tình của Hye Kyo và Song Joong Ki chính là biểu tượng của sự trường tồn. | C | PhoBERT: E | Hai người đã ly hôn nên mối tình không thể là biểu tượng của sự trường tồn. Cần suy luận một bước từ "ly hôn". |
| 5 | Sau khi bình tĩnh lại, Tang quyết định đệ đơn ly hôn, hôm 3/3. | Anh Tang đã quyết định ly thân với vợ mặc dù rất tức giận. | C | PhoBERT: E | "Ly hôn" khác "ly thân", và "sau khi bình tĩnh lại" trái với "rất tức giận". Hai câu cùng chủ đề nên mô hình coi là kéo theo. |
| 6 | Nếu gia đình hai bên tổ chức đám cưới cho hai cháu, về mặt pháp lý có vấn đề gì không? | Gia đình muốn tổ chức đám cưới cho hai cháu nhưng không hiểu rõ về pháp lý. | E | PhoBERT: N; TF-IDF+LR: C | Premise là câu hỏi; người hỏi muốn biết về pháp lý tức là chưa hiểu rõ. Mô hình phải suy ra ý định ẩn trong câu hỏi. TF-IDF+LR thấy từ "không" nên đoán C. |
| 7 | Khả năng thứ hai là Toyota Corolla Cross. | Mẫu xe thứ hai là Toyota Corolla Cross. | N | PhoBERT S2: C; S1: E; S3: N (đúng) | "Khả năng" chỉ một phương án dự đoán, khác "mẫu xe" đã có. Độ trùng từ 0,6: PhoBERT S1 đoán E theo quy luật của XNLI, S2 đoán C theo quy luật ngược của ViANLI, chỉ S3 đúng. |
| 8 | Aubrey Plaza, sinh năm 1984, là diễn viên người Mỹ gốc Puerto Rica. | Aubrey Plaza đến năm 1990 thì được 6 tuổi. | E | PhoBERT: N; TF-IDF+LR, fastText: E | Cần tính 1990 − 1984 = 6. TF-IDF+LR và fastText "đúng" không phải nhờ tính mà nhờ quy luật trùng ít từ thì là entailment. |
| 9 | Chỉ kiểm soát bóng 37%, Chelsea vẫn tạo nhiều cơ hội ghi bàn hơn Real. | Real kiểm soát bóng 63%, phần còn lại là của Chelsea. | E | PhoBERT: C | Cần tính 100% − 37% = 63%. Mô hình thấy hai con số khác nhau nên đoán mâu thuẫn. |
| 10 | Taylor Swift hẹn hò diễn viên người Anh - Joe Alwyn - từ tháng 5/2017. | Joe Alwyn là chồng của Taylor Swift. | N | PhoBERT: E; mDeBERTa-v3: E | Hẹn hò không cho biết hai người đã kết hôn hay chưa, nên "chồng" là thông tin mới (thẻ SPEC). |

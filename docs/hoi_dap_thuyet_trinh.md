# Câu hỏi dự kiến khi thuyết trình (W6-05)

Đọc để hiểu, rồi tự trả lời bằng lời của mình: phần trình bày chiếm 50% điểm và chấm từng người.
Mỗi câu có ý chính và số liệu để dẫn chứng; nguồn số liệu ở `results/` và các file `docs/ket_qua_*.md`.

## Bài toán và dữ liệu

**1. NLI là gì, dùng để làm gì?**
Cho câu tiền đề (premise) và câu giả thuyết (hypothesis), xác định giả thuyết được suy ra (entailment), mâu thuẫn (contradiction) hay không xác định
(neutral). Ứng dụng: kiểm chứng câu trả lời trong QA/RAG (câu trả lời có được tài liệu hỗ trợ không), kiểm chứng thông tin, tóm tắt có giữ đúng nội dung không.

**2. Vì sao dùng ba bộ dữ liệu?**
XNLI tiếng Việt: lớn (dùng 100.000 cặp) nhưng dịch máy. ViANLI: 8.012 cặp đối kháng, người viết câu để lừa mô hình. ViNLI test: tiếng Việt gốc,
không đối kháng, chỉ dùng để kiểm tra mô hình có tổng quát sang văn bản gốc không. Ba bộ tách được hai nguyên nhân gây sai: dịch máy và câu đối kháng.

**3. Vì sao không dùng hết 392.702 cặp XNLI?**
Giới hạn GPU Colab miễn phí. Tập con 100.000 cặp chọn phân tầng theo nhãn (seed 42). PhoBERT S1 vẫn đạt 76,6%, chỉ kém bài báo dùng đủ dữ liệu 1,9 điểm.

**4. Vì sao neutral khó?**
Neutral là "không đủ thông tin": hypothesis có thể đúng hoặc sai. Mô hình phải nhận ra thông tin *thiếu*, không có dấu hiệu bề mặt rõ như từ phủ định
(thường gặp ở contradiction) hay trùng nhiều từ (thường gặp ở entailment). M7 (LLM) thì ngược lại: đoán neutral quá nhiều (731/1.000 câu ViANLI) khi không chắc.

**5. Phân tích 50 mẫu thủ công cho thấy gì?**
Sau khi chuẩn hóa hướng dẫn và cho cả hai thành viên gán mù độc lập đủ 50 mẫu xáo trộn (ẩn nguồn & đáp án), độ đồng thuận giữa hai người (IAA) đạt 32/50 (64,0%; κ = 0,464), đồng đều trên cả hai bộ (XNLI-vi: κ = 0,473; ViANLI: κ = 0,457).
Khi đối chiếu nhãn gốc, XNLI-vi đạt 64,0% (Quân, κ = 0,453) và 68,0% (Quang, κ = 0,522), riêng 16 mẫu hai người đồng thuận khớp nhãn gốc tới 81,2% (κ = 0,716); lỗi dịch máy (`TRANS`, 13/25 mẫu) chiếm 5/9 ca lệch của Quân và 6/8 ca lệch của Quang (trên 12 mẫu không lỗi dịch, Quang đúng 83,3%).
Ngược lại, trên ViANLI cả hai người cùng dừng ở 48,0% (κ = 0,209–0,219; đồng thuận chung 56,2%, κ = 0,333), phản ánh độ khó đối kháng cao với các thẻ SPEC 7, QUANT 6, WORLD 5, NUM 4, ROLE 4 — tương đồng với vùng 44–48% của các mô hình mạnh.
XNLI có quy luật thẻ → nhãn rõ (PARA → entailment 11/11, SPEC → neutral 13/15), ViANLI thì không. Chi tiết: `docs/tong_hop_W2-04.md`.

**6. Đặc điểm chia tập theo cặp câu của ViANLI (95,6% trùng premise) là gì? Nhóm có khai thác không?**
95,6% cặp test có premise đã xuất hiện trong train, nhưng 95,5% mang nhãn khác — đây là đặc điểm thiết kế chia tập theo cặp câu nhằm kiểm tra khả năng phân biệt giả thuyết trên cùng ngữ cảnh (hạn chế học thuộc premise → nhãn).
Nhóm **không** khai thác heuristic loại trừ nhãn; đặc điểm này cũng lý giải vì sao Naive Bayes S2 chỉ đạt macro-F1 0,08–0,13 trên dev (học thuộc premise sẽ dự đoán ngược).

## Mô hình

**7. Vì sao chọn các mô hình này?**
Đi từ đơn giản đến phức tạp theo đúng lịch sử NLI: mốc đoán nhãn đa số (M0) → đặc trưng thủ công (M1) → vector từ (M2) → RNN/LSTM (M3) → Transformer
(M4 PhoBERT đơn ngữ, M5 XLM-R đa ngữ) → Transformer đã học NLI (M6) → LLM bằng prompt (M7). Mỗi bước trả lời "thêm thành phần này có giúp không".

**8. Vì sao dùng macro-F1 làm độ đo chính?**
Coi 3 nhãn quan trọng như nhau. Mô hình chỉ đoán một nhãn vẫn có accuracy 33% nhưng macro-F1 chỉ khoảng 17%. Vẫn báo accuracy để so với bài báo.

**9. M1-h là gì, để làm gì?**
M1 chỉ đọc hypothesis. Nếu vẫn đoán đúng nhiều thì bộ dữ liệu "lộ nhãn" qua cách viết hypothesis. XNLI: 53,8% (hơn M0 20 điểm), lộ nhãn rõ.
ViANLI: 31,7%, ngang mức ngẫu nhiên: cách xây dựng đối kháng đã loại kiểu lộ nhãn này.

**10. LSTM khác Transformer chỗ nào trong bài này?**
M3 mã hóa từng câu riêng thành vector rồi so sánh, không biết từ nào của câu này ứng với từ nào của câu kia. Transformer đọc cặp câu cùng lúc,
self-attention nối mọi từ của hai câu. Trên XNLI: M3 63,5% so với PhoBERT 76,6%.

**11. PhoBERT hay XLM-R tốt hơn, vì sao?**
PhoBERT tốt hơn hoặc ngang ở mọi kịch bản dù nhỏ bằng nửa (135 so với 278 triệu tham số): học trước trên 20 GB tiếng Việt, đầu vào đã tách từ.
XLM-R S2 không ổn định: F1 contradiction trên ViANLI trung bình 3 seed chỉ 8,8, có seed không đoán contradiction câu nào.

## Kết quả

**12. Vì sao học trên XNLI lại dưới mức ngẫu nhiên trên ViANLI?**
Mô hình học mẹo "hai câu trùng nhiều từ → suy ra được" từ XNLI; ViANLI được viết để đánh vào đúng mẹo này. PhoBERT S1 chỉ đúng 21,3% ở nhóm câu trùng nhiều từ
của ViANLI, đoán suy ra cho 147–160/333 câu neutral và 136–148/333 câu contradiction. Cùng mô hình đó vẫn đạt 71,2% trên ViNLI: khó là do đối kháng, không phải tiếng Việt gốc.

**13. M1 đạt 45,1% trên ViANLI, ngang PhoBERT. Vậy mô hình đơn giản là đủ?**
Không. Sang ViNLI, M1 chỉ còn 27,9% (dưới mức ngẫu nhiên), PhoBERT S2 54,4%. M1 học quy luật riêng của ViANLI (nhóm câu trùng ít từ → suy ra), không học suy luận.
Accuracy cao trên một bộ dữ liệu chưa chứng minh mô hình hiểu ngôn ngữ.

**14. S3 (học XNLI rồi học ViANLI) có tốt hơn S2 không?**
Tổng điểm ViANLI gần bằng (44,6 so với 44,4), nhưng S3 tốt hơn ở câu trùng nhiều từ (49,9 so với 44,3) và câu có phủ định trong hypothesis (43,3 so với 36,4),
và giữ được ViNLI (69,9 so với 54,4). Học trước giúp bớt phụ thuộc mẹo của ViANLI và không quên kiến thức chung.

**15. Kết quả có đáng tin không, có khớp bài báo không?**
Khớp trong khoảng 1–2 điểm: PhoBERT S2 44,4 ± 1,6 (bài ViANLI 44,3), XLM-R S2 43,1 ± 0,4 (44,8), PhoBERT S1 XNLI 76,6 (bài PhoBERT 78,5).
Mọi mô hình nơron chạy 3 seed; chênh lệch được kiểm định thêm bằng bootstrap trên từng câu test (`docs/kiem_dinh.md`): dưới khoảng 3 điểm trên ViANLI là chưa kết luận được; mọi số có file kết quả và file dự đoán; chạy lại M0, M1 trên máy khác ra đúng kết quả cũ.

**16. M6 có "ăn gian" không vì dùng dữ liệu ngoài?**
Không giấu: M6 đã học khoảng 2,7 triệu cặp NLI nhiều ngôn ngữ trước khi fine-tune, nhóm báo cáo đây là so sánh cách tiếp cận chứ không phải so kiến trúc.
Tập test của nhóm không nằm trong dữ liệu đó. Kết quả: 47,7 ± 0,9% trên ViANLI, hơn PhoBERT 3,3 điểm (kiểm định t trên 3 seed: p = 0,049).

**17. LLM (M7) có tốt hơn mô hình fine-tune không?**
Zero-shot thì không (XNLI 63,0%, ViANLI 42,7%). Với 6 ví dụ trong prompt: ViANLI 45,9% (ngang PhoBERT, p = 0,25), ViNLI 72,7% (cao nhất trong các mô hình có dùng dữ liệu ViANLI; M6 chưa fine-tune đạt 74,1%),
không cần huấn luyện. Đổi lại dự đoán chậm hơn PhoBERT khoảng 150 lần, và vẫn ít đoán contradiction.

**18. Ensemble có giúp không?**
Gần như không trên ViANLI (E3 48,5%, E4 46,3% so với M6 47,7 ± 0,9%: chênh trong mức dao động seed): khi một mô hình mạnh hơn hẳn, hai mô hình yếu thường cùng sai và bỏ phiếu thắng nó.

**19. Hạn chế và hướng phát triển?**
Hạn chế: 100.000/392.702 cặp XNLI; 3 seed nên kiểm định yếu; nhóm câu ở phân tích lỗi gắn bằng luật; lỗ hổng chia dữ liệu ViANLI; khử mẹo chỉ sửa được một phần.
Hướng: khử mẹo mạnh hơn và kết hợp với S3, thêm dữ liệu đối kháng tiếng Việt, fine-tune LLM bằng LoRA, xử lý câu cần tính toán (53 câu mọi mô hình đều sai ở mọi seed).

**20. Nếu mô hình học mẹo trùng từ, có cách nào bắt nó bỏ mẹo không?**
Có thử (W7-01): product of experts. Huấn luyện trước một mô hình mẹo chỉ dùng 5 đặc trưng bề mặt (trùng từ, phủ định, độ dài, số mới; một mình đạt 53,5% trên XNLI).
Khi fine-tune PhoBERT, cộng log-xác suất của mô hình mẹo vào trước khi tính loss: câu nào mẹo đã đoán đúng thì PhoBERT học ít từ câu đó. Lúc dự đoán bỏ mô hình mẹo.
Kết quả 3 seed: ViANLI macro-F1 27,6 → 32,1 (p = 0,004), câu trùng nhiều từ 21,3 → 27,2%; XNLI giảm 0,7 điểm, ViNLI không đổi.
Kết luận: mẹo trùng từ đúng là một nguyên nhân, nhưng khử mẹo vẫn chưa vượt mức ngẫu nhiên, cần dữ liệu đối kháng (S2, S3) hoặc kiến thức NLI có sẵn (M6).
Kết hợp với S3 (khử mẹo ở cả hai giai đoạn): ViANLI không tăng (43,1 so với 44,6) nhưng ViNLI tăng lên 72,3% (+2,5 điểm), chủ yếu ở câu trùng nhiều từ: bỏ mẹo của ViANLI giúp tổng quát tốt hơn.

**21. Vì sao ở S2, Naive Bayes chỉ đạt macro-F1 0,08–0,13 trên dev, trong khi Logistic Regression đạt 0,387?**
Do lỗ hổng chia tập của ViANLI: 963/1.000 premise của dev đã có trong train, nhưng gần như luôn mang nhãn khác (nhãn "còn lại").
Naive Bayes cộng log P(từ | nhãn) của mọi từ; premise dài và chiếm phần lớn số từ, nên dự đoán bị chi phối bởi việc premise đó từng đi với nhãn nào trong train,
tức là bị đảo ngược một cách có hệ thống trên dev. Logistic Regression với điều chuẩn mạnh (C = 0,01) giữ trọng số các từ của premise nhỏ,
và dựa nhiều hơn vào các đặc trưng so sánh hai câu (tỉ lệ trùng từ, phủ định), vốn không phụ thuộc premise cụ thể. Bằng chứng: bỏ TF-IDF của premise còn làm M1 tốt lên một chút (ablation),
và heuristic "đoán nhãn chưa gặp" đúng 96,3%.

**22. M6 đã học 2,7 triệu cặp NLI (có cả bản dịch ANLI đối kháng). So M6 với PhoBERT có công bằng không?**
Không công bằng nếu coi là so sánh kiến trúc, và nhóm nói rõ điều đó: M6 là so sánh *cách tiếp cận* (dùng kiến thức NLI có sẵn) chứ không phải "mô hình tốt hơn".
Những gì nhóm kiểm soát được: tập test ViANLI, ViNLI và XNLI test không nằm trong dữ liệu huấn luyện của M6 (theo model card); M6 được fine-tune với đúng cấu hình,
cùng dev, cùng 3 seed như PhoBERT. So sánh công bằng hơn là M6 chưa fine-tune (38,7% ViANLI) với PhoBERT S1 (28,0%): cả hai đều chưa thấy ViANLI.
Kết luận rút ra là về giá trị của dữ liệu NLI lớn và đa dạng, không phải về kiến trúc DeBERTa. Ngoài ra chênh lệch trên ViANLI (3,3 điểm) chỉ vừa đủ ý nghĩa thống kê.

**23. Product of Experts giảm phụ thuộc vào đặc trưng bề mặt như thế nào về mặt toán học? Vì sao ViANLI tăng mà vẫn dưới 33,3%?**
Phân phối kết hợp khi huấn luyện: p(y) ∝ p_PhoBERT(y) · p_thiên lệch(y), tức softmax(z + log p_thiên lệch), với z là logits của PhoBERT và mô hình thiên lệch cố định.
Loss = −log p(y*). Đạo hàm theo logits của PhoBERT: ∂L/∂z_k = p(k) − 1[k = y*]. Nếu mô hình thiên lệch đã gán xác suất cao cho nhãn đúng
(mẫu "giải được bằng trùng từ"), p(y*) đã gần 1 nên gradient vào PhoBERT rất nhỏ; nếu mô hình thiên lệch sai, gradient lớn. PhoBERT vì vậy học chủ yếu từ các mẫu không giải được bằng đặc trưng bề mặt.
Khi dự đoán chỉ dùng PhoBERT. Vẫn dưới 33,3% vì: (1) mô hình thiên lệch chỉ có 5 đặc trưng, nên chỉ khử được phần thiên lệch nó mô tả được, các tương quan bề mặt khác (từ vựng, độ dài, cấu trúc câu dịch) vẫn còn;
(2) khử thiên lệch chỉ bớt đi một nguồn sai, không bổ sung kiến thức mà XNLI không có, trong khi ViANLI được viết để đánh bại cả mô hình mạnh và đòi hỏi tính toán, kiến thức nền, đổi vai;
(3) ViANLI có tương quan ngược với XNLI, nên phần thiên lệch còn sót lại vẫn kéo dự đoán về phía sai. Kết quả này cho thấy khử thiên lệch hữu ích nhưng không thay được dữ liệu đối kháng (S2, S3) hay kiến thức NLI có sẵn (M6).

**24. Sao phải huấn luyện mô hình, trong khi có thể đưa prompt cho một LLM trên cloud phân tích trong vài phút?**
Nhóm đã thử hướng này ở M7 (Qwen2.5-7B, chỉ dùng prompt, không huấn luyện); số liệu ở câu 17. Tóm lại: zero-shot thua PhoBERT 13,6 điểm trên XNLI (63,0% so với 76,6%) và lệch về neutral;
6 ví dụ thì ngang PhoBERT trên ViANLI (45,9% so với 44,4%, p = 0,25) nhưng dự đoán chậm hơn khoảng 150 lần (262 giây so với 1,8 giây cho 1.000 cặp); M6 nhỏ hơn khoảng 27 lần lại cao nhất (47,7%).
Ngoài độ chính xác còn bốn lý do: (1) chi phí và tốc độ khi chạy số lượng lớn (NLI thường là một bước trong hệ thống kiểm chứng tin, kiểm tra câu trả lời của chatbot);
(2) dữ liệu không phải gửi ra ngoài; (3) tái lập được: mô hình cố định seed và trọng số, còn mô hình cloud có thể đổi phiên bản bất kỳ lúc nào;
(4) XNLI, ViANLI công khai trên mạng nên LLM có thể đã thấy tập kiểm tra khi huấn luyện, khó biết điểm cao là do suy luận hay do nhớ. Mục tiêu đồ án là tìm hiểu mô hình học được gì từ dữ liệu (dịch máy, đối kháng, thiên lệch), điều mà một LLM dùng prompt không trả lời được.
Hạn chế cần nói thẳng: nhóm mới thử LLM 7 tỷ tham số chạy được trên Colab, chưa thử các mô hình cloud lớn hơn; chúng có thể làm tốt hơn trên ViANLI, đây là hướng phát triển.

**25. Mỗi người làm phần nào?**
Theo bảng phân công trong báo cáo và sheet kế hoạch. Mỗi người chuẩn bị trả lời được cả phần của người kia ở mức ý chính.

# Ghi chú tiến độ dự án

## Giai đoạn hiện tại
Dự án đang ở giai đoạn khởi tạo:
- xây dựng cấu trúc thư mục
- tạo README
- lập danh sách task
- khảo sát môi trường chạy

---

## Ghi chú hiện tại
- Đã tạo các thư mục chính của dự án
- Đã tạo file README.md mô tả dự án
- Đã thêm các task ban đầu vào Google Sheet
- Đã thử AI Notebook trên FPT AI Factory với CPU Free
- Python chạy bình thường
- Môi trường mặc định chưa có sẵn `torch` và `transformers`
- Thử cài đặt stack ML nhưng tiến trình bị dừng khi cài `torch`
- Kết luận tạm thời: dùng Colab cho baseline đầu tiên, giữ credit FPT AI Factory cho giai đoạn cần compute hoặc triển khai

---

## Quyết định hiện tại
- Ưu tiên làm text moderation trước
- Chưa làm image moderation ngay
- Chưa dùng GPU trả phí ở giai đoạn đầu
- Chưa cần dùng GPU Container hoặc GPU VM

---

## Việc cần làm tiếp theo
- Tìm hiểu text classification cho toxic comment
- Chọn baseline model đầu tiên cho text
- Chuẩn bị dataset text
- Tạo notebook baseline đầu tiên trên Colab

---

## Ghi chú tổ chức công việc
- Cập nhật tiến độ hằng ngày trong Google Sheet
- Report sẽ được viết theo cụm công việc lớn, không viết riêng từng ngày
- Ưu tiên hoàn thành MVP trước, sau đó mới mở rộng thêm tính năng

## Ghi chú cần tìm hiểu thêm
- TF-IDF là gì
- Vì sao TF-IDF có thể biến văn bản thành vector số
- Vì sao TF-IDF phù hợp cho baseline text classification
- Hạn chế của TF-IDF so với embedding/transformer
## Kết quả baseline text moderation
- Đã sử dụng dataset ViCTSD cho bài toán phát hiện bình luận độc hại tiếng Việt
- Chọn bài toán binary classification: safe vs toxic
- Baseline sử dụng TF-IDF + Logistic Regression với class_weight="balanced"
- Kết quả trên test:
  - precision lớp toxic: 0.33
  - recall lớp toxic: 0.65
  - f1 lớp toxic: 0.44
- Kết luận:
  - mô hình có khả năng phát hiện một phần đáng kể bình luận toxic
  - tuy nhiên precision còn thấp, nên chưa phù hợp để tự động block
  - phù hợp hơn cho vai trò gắn cờ và chuyển sang review
## Cập nhật về moderation policy
- Đã sử dụng `predict_proba()` để lấy toxic score từ mô hình Logistic Regression.
- Đã thử chuyển output của model từ nhãn cứng sang cơ chế policy gồm 3 mức:
  - `allow`
  - `review`
  - `block`
- Policy thử nghiệm ban đầu:
  - `score >= 0.8` -> `block`
  - `score >= 0.4` -> `review`
  - còn lại -> `allow`

### Quan sát ban đầu
- Với policy ban đầu, số lượng action trên tập test:
  - `block`: 42
  - `review`: 264
  - `allow`: 694
- Khi đọc mẫu các comment ở nhóm `review`, nhận thấy nhiều trường hợp chỉ mang sắc thái tiêu cực nhẹ hoặc đánh giá cảm tính, chưa đủ nghiêm trọng để moderator cần xử lý.

### Quyết định hiện tại
- Điều chỉnh policy theo hướng:
  - `score >= 0.9` -> `block`
  - `score >= 0.6` -> `review`
  - còn lại -> `allow`
- Lý do:
  - giảm block oan
  - thu gọn hàng chờ review
  - chỉ giữ lại các trường hợp gần mức block để moderator xử lý
  - chấp nhận cho qua các trường hợp toxic nhẹ hoặc mức độ không nghiêm trọng

### Ghi chú
- Moderation policy là tầng quyết định sản phẩm, tách biệt với mô hình dự đoán.
- Ngưỡng hiện tại vẫn là ngưỡng thử nghiệm và có thể tiếp tục điều chỉnh sau khi có thêm error analysis.
## Cập nhật về image moderation baseline
- Đã sử dụng model `Falconsai/nsfw_image_detection` để xây dựng baseline image moderation.
- Model trả về 2 nhãn:
  - `normal`
  - `nsfw`
- Đã thử với 1 ảnh vi phạm và 1 ảnh không vi phạm.
- Kết quả:
  - ảnh vi phạm cho score `nsfw` rất cao, gần 1.0
  - ảnh không vi phạm cho score `normal` rất cao, gần 1.0
- Nhận xét ban đầu:
  - mô hình phân biệt khá rõ với các trường hợp minh họa rõ ràng
  - cần thử thêm nhiều ảnh hơn để đánh giá độ ổn định
- Bước tiếp theo:
  - trích xuất `nsfw_score`
  - thiết kế policy `allow / review / block` cho ảnh
## Cập nhật về policy tổng hợp
- Đã xây dựng policy tổng hợp cho comment có cả văn bản và hình ảnh.
- Nguyên tắc:
  - nếu một trong hai nhánh trả về `block` thì kết quả cuối là `block`
  - nếu không có `block` nhưng có ít nhất một nhánh trả về `review` thì kết quả cuối là `review`
  - chỉ khi cả hai nhánh đều an toàn mới trả về `allow`
- Cách kết hợp này giúp ưu tiên xử lý theo mức độ rủi ro cao hơn.
## Cập nhật về pipeline moderation tổng hợp
- Đã kết hợp hai nhánh text moderation và image moderation vào một decision layer chung.
- Mỗi nhánh trả về một action trong ba mức:
  - allow
  - review
  - block
- Action cuối cùng được xác định theo nguyên tắc ưu tiên mức độ nghiêm trọng cao hơn:
  - nếu có bất kỳ nhánh nào trả về `block` thì kết quả cuối là `block`
  - nếu không có `block` nhưng có ít nhất một nhánh trả về `review` thì kết quả cuối là `review`
  - chỉ khi cả text và image đều an toàn mới trả về `allow`
- Đã kiểm tra logic bằng các case giả lập end-to-end.
## Kiểm tra text moderation service sau khi đóng gói
- Đã load thành công text vectorizer và text model từ file `.joblib`
- Hàm `predict_text_score()` đã chạy đúng và trả về `BranchResult`
- Khi thử với các câu tiếng Việt ngắn:
  - câu an toàn cho score thấp
  - một số câu toxic rõ cho score cao hơn
- Tuy nhiên, baseline hiện tại vẫn còn hạn chế:
  - chưa nhạy với một số câu toxic ngắn, khẩu ngữ đời thường
  - có trường hợp label dự đoán là toxic nhưng action vẫn chỉ ở mức allow do score chưa vượt ngưỡng review
- Kết luận:
  - text service đã chạy đúng về mặt kỹ thuật
  - nhưng chất lượng mô hình hiện vẫn ở mức baseline, phù hợp hơn cho hỗ trợ review hơn là auto-block mạnh
## Kiểm tra end-to-end moderation service
- Đã test thành công hàm `moderate_comment()` với 3 trường hợp:
  - text an toàn, không có ảnh -> `allow`
  - không có text, ảnh vi phạm -> `block`
  - text toxic ở mức review + ảnh vi phạm ở mức block -> `block`
- Kết luận:
  - moderation service đã hoạt động đúng theo flow end-to-end
  - output trả về đủ thông tin để backend tích hợp
  - policy gộp giữa text và image đang hoạt động đúng
## Hoàn thành gói AI handoff cho backend
- Đã đóng gói logic moderation vào `ml/moderation_service.py`
- Đã xây dựng file demo `ml/demo_moderation.py`
- Đã lưu text model và vectorizer vào thư mục `models/`
- Đã test end-to-end với các case:
  - text an toàn
  - ảnh vi phạm
  - text toxic + ảnh vi phạm
- Kết quả:
  - service hoạt động đúng theo policy hiện tại
  - output đủ để backend tích hợp
- Lưu ý:
  - text branch hiện vẫn là baseline, phù hợp hơn cho review hơn là auto-block mạnh
  - image branch hiện cho kết quả ổn hơn text branch
## Cập nhật hardening cho moderation service
- Đã cập nhật `ml/moderation_service.py` theo hướng ổn định hơn cho tích hợp backend
- Đã thêm trường `status` vào output:
  - `ok`
  - `error`
- Đã thêm validate cho trường hợp request rỗng
- Đã thêm `try/except` trong hàm `moderate_comment()`
- Đã chuyển image model sang lazy loading để tránh load ngay khi import file
- Đã đổi xử lý `image_path` sai từ fail im lặng sang báo lỗi rõ ràng

## Kết quả test service sau khi harden
Đã test pass các case:
- empty request -> `status = error`
- blank text và blank image path -> `status = error`
- invalid image path -> `status = error`
- safe text only -> `status = ok`
- demo end-to-end:
  - text an toàn, không ảnh -> `allow`
  - không text, ảnh vi phạm -> `block`
  - text toxic + ảnh vi phạm -> `block`

## Cập nhật quản lý mã nguồn
- Đã tạo branch `ai-service`
- Đã push thành công branch `ai-service` lên GitHub
- Đã thêm `.gitignore` để bỏ `.idea/`, `__pycache__/`, `*.pyc`, `.ipynb_checkpoints/`
## Cập nhật cải thiện text moderation model

### Mục tiêu
Cải thiện baseline text moderation theo hướng:
- giảm false positive
- tăng độ tin cậy cho lớp toxic
- vẫn giữ recall ở mức chấp nhận được

### Các thí nghiệm đã chạy
1. **Exp 1**: TF-IDF word unigram + bigram + Logistic Regression
2. **Exp 2**: TF-IDF char n-gram (3,5) + Logistic Regression
3. **Exp 3**: TF-IDF word unigram + bigram + LinearSVC

### Kết quả trên validation
- Exp 1:
  - toxic_precision: 0.4073
  - toxic_recall: 0.5302
  - toxic_f1: 0.4607
- Exp 2:
  - toxic_precision: 0.4034
  - toxic_recall: 0.5129
  - toxic_f1: 0.4516
- Exp 3:
  - toxic_precision: 0.5211
  - toxic_recall: 0.4267
  - toxic_f1: 0.4692

### Kết quả trên test
- Exp 1:
  - toxic_precision: 0.4024
  - toxic_recall: 0.6000
  - toxic_f1: 0.4818
- Exp 3:
  - toxic_precision: 0.4706
  - toxic_recall: 0.4364
  - toxic_f1: 0.4528

### Kết luận
- Exp 1 cho kết quả cân bằng hơn trên test set
- Exp 3 có precision cao hơn nhưng recall giảm đáng kể
- Chọn **TF-IDF word unigram + bigram + Logistic Regression** làm ứng viên tốt nhất hiện tại cho text branch

### Retrain model cuối
Đã retrain model tốt nhất trên tập `train + val` rồi đánh giá trên test:
- toxic_precision: 0.3989
- toxic_recall: 0.6091
- toxic_f1: 0.4820

### Artifact mới
Đã lưu:
- `models/text_vectorizer_v2.joblib`
- `models/text_model_v2.joblib`
## Cập nhật thử nghiệm pretrain cho text moderation
- Đã thử fine-tune `vinai/phobert-base` cho bài toán text moderation binary classification
- Kết quả trên validation cho toxic precision cao hơn, nhưng recall thấp
- Kết quả trên test:
  - toxic_precision: 0.5811
  - toxic_recall: 0.3909
  - toxic_f1: 0.4674
- So với `tfidf_lr_v2`:
  - `tfidf_lr_v2`: precision 0.3989 / recall 0.6091 / f1 0.4820
- Kết luận:
  - PhoBERT chưa vượt model hiện tại trên test set
  - tạm thời chưa chọn pretrain làm model chính
## Cập nhật text moderation model lên version v3

Đã hoàn thành một vòng cải thiện mới cho text moderation model theo hướng hybrid feature.

### Cấu hình v3
- TF-IDF word n-gram `(1,2)`
- TF-IDF char n-gram `(3,5)`
- Logistic Regression với `class_weight="balanced"`

### Kết quả test của v3
- toxic_precision: 0.4397
- toxic_recall: 0.5636
- toxic_f1: 0.4940

### So với v2
- v2:
  - toxic_precision: 0.3989
  - toxic_recall: 0.6091
  - toxic_f1: 0.4820
- v3:
  - toxic_precision: 0.4397
  - toxic_recall: 0.5636
  - toxic_f1: 0.4940

Kết luận:
- v3 tốt hơn tổng thể trên test set
- precision tăng rõ
- recall giảm nhẹ nhưng vẫn giữ được ở mức chấp nhận được
- chọn v3 làm model chính mới cho text branch

### Kết quả manual evaluation
Đã đánh giá thêm bằng manual eval set cho nhóm:
- safe
- negative_but_not_toxic
- short_toxic
- slang_toxic

Kết luận:
- v3 cải thiện nhẹ so với v2 trên manual eval
- nhưng vẫn còn bỏ sót một số toxic ngắn / khẩu ngữ như:
  - đồ ngu
  - im mồm đi
  - cút đi
  - nói chuyện như thằng điên
- vẫn còn false positive ở nhóm negative_but_not_toxic như:
  - bài này dở thật

### Các hướng đã thử thêm nhưng chưa vượt v3
1. PhoBERT
   - precision cao hơn
   - recall thấp hơn nhiều
   - toxic_f1 trên test thấp hơn v3
   - chưa chọn làm model chính

2. Hybrid v4 với char n-gram `(2,4)`
   - không vượt v3 trên validation
   - không cải thiện manual eval
   - loại

3. Hybrid v5 với augment data nhỏ cho toxic ngắn
   - tốt hơn trên validation
   - nhưng không vượt v3 trên test
   - không chọn làm model chính

### Artifact chính hiện tại
- `models/text_word_vectorizer_v3.joblib`
- `models/text_char_vectorizer_v3.joblib`
- `models/text_model_v3.joblib`

### Tích hợp
- Đã thay text branch trong `ml/moderation_service.py` sang v3
- Đã test lại `demo_moderation.py`
- Moderation service vẫn chạy đúng flow hiện tại
## Cập nhật text moderation với short-toxic review rule

Sau khi chọn hybrid v3 làm model chính cho text branch, đã bổ sung thêm một lớp rule nhẹ để hỗ trợ phát hiện toxic ngắn / khẩu ngữ.

### Cách hoạt động
- chỉ áp dụng cho text branch
- chỉ áp dụng khi model đang trả về `allow`
- nếu text khớp một số pattern toxic ngắn rõ ràng thì nâng `action` từ `allow` lên `review`
- không dùng rule để `block`

### Mục tiêu
- giảm false negative ở nhóm toxic ngắn / slang
- không làm thay đổi threshold hiện tại
- không phá flow moderation hiện tại

### Một số pattern đang hỗ trợ
- đồ ngu
- ngu thế
- vô học
- cút đi
- im mồm
- thằng điên
- bị điên à
- nói chuyện như thằng điên

### Kết quả kiểm tra nhanh
Các câu toxic ngắn trước đó bị lọt như:
- mày ngu thế
- mày là đồ ngu
- đồ ngu
- im mồm đi
- cút đi
- nói chuyện như thằng điên

hiện đã được đẩy lên `review`.

Các câu an toàn như:
- bài viết rất hay
- mình đồng ý với quan điểm này

vẫn giữ `allow`.

### Kết luận
- giữ hybrid v3 làm model chính
- giữ short-toxic review rule như lớp hỗ trợ cho text branch
- chưa thay đổi `TEXT_REVIEW_THRESHOLD` và `TEXT_BLOCK_THRESHOLD`
## Chốt trạng thái hiện tại của text branch và OCR branch

### Text branch
- Giữ `hybrid v3` làm model chính hiện tại cho text moderation
- Tiếp tục giữ:
  - short-toxic review rule
  - hard-negative downgrade rule
- Text branch hiện đủ dùng cho prototype / handoff ở vai trò hỗ trợ moderation
- Tuy nhiên vẫn còn hạn chế ở:
  - short_toxic
  - indirect_toxic
  - hard_negative / negative_but_not_toxic

### OCR branch
- Đã xây dựng baseline OCR bằng EasyOCR cho ảnh có chữ
- OCR phát hiện đúng ảnh có / không có chữ trên bộ eval hiện tại
- OCR có thể trích được một phần toxic text từ ảnh
- Tuy nhiên khi đưa text OCR qua text moderation hiện tại, hiệu quả phát hiện toxic còn thấp
- Nguyên nhân chính là text OCR thường ngắn, nhiễu, thiếu ngữ cảnh, trong khi text branch hiện tại còn yếu với toxic ngắn

### Kết luận
- Chưa tích hợp OCR vào `moderation_service.py` ở thời điểm hiện tại
- OCR branch hiện mới dừng ở mức baseline nghiên cứu
- Ưu tiên tiếp theo vẫn là tiếp tục cải thiện text branch
## Thử nghiệm PhoBERT weighted v2 trên ViCTSD

Trong vòng nghiên cứu tiếp theo, đã tiếp tục thử một nhánh transformer dựa trên `vinai/phobert-base` cho bài toán text moderation trên cùng split ViCTSD hiện tại.

### Cấu hình thử nghiệm
- Backbone: `vinai/phobert-base`
- Bài toán: binary classification
- Train trên cùng split:
  - train: 7000
  - validation: 2000
  - test: 1000
- Có bổ sung weighted loss để xử lý mất cân bằng nhãn
- Tăng số epoch từ 2 lên 3

### Kết quả test
- toxic_precision: 0.4769
- toxic_recall: 0.5636
- toxic_f1: 0.5167

### So với hybrid v3
- hybrid v3:
  - toxic_precision: 0.4397
  - toxic_recall: 0.5636
  - toxic_f1: 0.4940
- phobert_weighted_v2:
  - toxic_precision: 0.4769
  - toxic_recall: 0.5636
  - toxic_f1: 0.5167

Kết luận ở mức benchmark test:
- PhoBERT weighted v2 tốt hơn hybrid v3
- precision tăng
- recall giữ nguyên
- toxic_f1 tăng

### Kết quả manual evaluation
Khi chạy trên manual eval set, PhoBERT weighted v2 bộc lộ nhược điểm lớn:
- overfire mạnh ở nhóm criticism / hard-negative
- nhiều câu không toxic bị đẩy lên score rất cao, thậm chí block

Ví dụ:
- bài này xàm thật nhưng không tới mức xúc phạm
- đúng là điên rồ thật
- phim này ngu thật mà vẫn nổi tiếng
- tôi thấy phát biểu này hơi vô lý
- bài viết này nhạt nhẽo

Ngoài ra, model vẫn còn bỏ lọt một số câu short/slang toxic như:
- im mồm đi
- cút đi
- ngậm mồm lại
- cút mẹ đi

### Thử hiệu chỉnh threshold
Đã thử recalibrate policy action cho PhoBERT với nhiều cấu hình threshold khác nhau.

Cấu hình ít nguy hiểm nhất trong các cấu hình đã thử là:
- review_threshold = 0.85
- block_threshold = 0.99

Kết quả:
- giảm được block oan rõ rệt
- nhưng vẫn còn review oan khá nhiều ở nhóm criticism / hard-negative
- chưa đủ sạch để thay thế hybrid v3 trong service hiện tại

### Kết luận
- PhoBERT weighted v2 là một research candidate có kết quả benchmark tốt
- tuy nhiên hành vi trên manual eval vẫn chưa đủ ổn định cho moderation service thực tế
- tạm thời chưa nâng PhoBERT lên làm model chính
- tiếp tục giữ hybrid v3 + rule làm baseline service hiện tại
## Chốt line text moderation mới

Đã chuyển trọng tâm khỏi semantic toxic rộng của ViCTSD sang semantic production mới:
- toxic phải mang tính công kích, xúc phạm, hạ nhục hoặc xua đuổi rõ
- các câu chê, phê bình, tiêu cực nhẹ được tách sang negative_not_toxic

### Dữ liệu
Đã xây được seed dataset mới từ VOZ:
- abusive_toxic seed
- negative_not_toxic seed
- file tổng hợp: `voz_seed_dataset_v4.csv`

Phân bố hiện tại:
- label 1 (abusive_toxic): 504
- label 0 (negative_not_toxic): 371

### Model
Đã fine-tune PhoBERT trên `voz_seed_dataset_v4` và lưu checkpoint:
- `phobert_voz_seed_v4_best`

### Manual probe
Model được kiểm tra trên `manual_probe_v1` với 4 nhóm:
- abusive_toxic
- negative_not_toxic
- borderline
- ocr_like_short_text

Kết quả:
- abusive_toxic: 10/10 đúng
- negative_not_toxic: 10/10 đúng
- borderline: 9 đúng, 1 false positive
- ocr_like_short_text: 9 đúng, 1 false positive

### Kết luận
Model hiện tại học đúng boundary production mong muốn:
- phê bình / tiêu cực nhẹ không bị đẩy thành toxic
- toxic ngắn và insult rõ được bắt đúng

Tạm chốt đây là line text moderation chính mới.
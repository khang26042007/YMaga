# Text Model Improvement Plan

## Mục tiêu
Cải thiện nhánh text moderation hiện tại theo hướng:
- giảm false positive
- tăng độ tin cậy cho action review
- vẫn giữ khả năng phát hiện toxic ở mức chấp nhận được

## Baseline cũ
- Dataset: ViCTSD
- Bài toán: binary classification (safe / toxic)
- Model: TF-IDF + Logistic Regression
- class_weight="balanced"

## Các thử nghiệm đã chạy
1. TF-IDF word unigram + bigram + Logistic Regression
2. TF-IDF char n-gram (3,5) + Logistic Regression
3. TF-IDF word unigram + bigram + LinearSVC

## Kết quả
### Validation
- Exp 1: precision 0.4073 / recall 0.5302 / f1 0.4607
- Exp 2: precision 0.4034 / recall 0.5129 / f1 0.4516
- Exp 3: precision 0.5211 / recall 0.4267 / f1 0.4692

### Test
- Exp 1: precision 0.4024 / recall 0.6000 / f1 0.4818
- Exp 3: precision 0.4706 / recall 0.4364 / f1 0.4528

## Candidate được chọn
Chọn:
- **TF-IDF word unigram + bigram + Logistic Regression**

Lý do:
- cho kết quả cân bằng hơn trên test set
- recall tốt hơn rõ rệt so với LinearSVC
- phù hợp hơn với vai trò hỗ trợ review trong moderation pipeline

## Retrain cuối
Đã retrain trên `train + val`:
- toxic_precision: 0.3989
- toxic_recall: 0.6091
- toxic_f1: 0.4820

## Artifact
- `models/text_vectorizer_v2.joblib`
- `models/text_model_v2.joblib`

## Bước tiếp theo
- thử thay text artifact trong `moderation_service.py` bằng bản `v2`
- test lại end-to-end moderation service
- so sánh hành vi text branch cũ và mới trên một số comment mẫu
## Candidate chính hiện tại
Chọn:
- Hybrid TF-IDF word `(1,2)` + char `(3,5)` + Logistic Regression

## Lý do chọn
- tốt hơn `v2` trên test set
- cải thiện precision mà vẫn giữ recall ở mức chấp nhận được
- tốt hơn trên manual eval set

## Hạn chế còn lại
- vẫn còn bỏ sót một số toxic ngắn / khẩu ngữ như:
  - đồ ngu
  - im mồm đi
  - cút đi

## Candidate chính hiện tại
Chọn:
- Hybrid TF-IDF word `(1,2)` + char `(3,5)` + Logistic Regression

## Lý do chọn
- tốt hơn v2 trên test set
- cải thiện precision mà không làm recall giảm quá mạnh
- toxic_f1 tốt hơn v2
- cải thiện nhẹ trên manual eval set

## Kết quả chính
### v3
- toxic_precision: 0.4397
- toxic_recall: 0.5636
- toxic_f1: 0.4940

### v2
- toxic_precision: 0.3989
- toxic_recall: 0.6091
- toxic_f1: 0.4820

## Các hướng đã thử thêm
### PhoBERT
- precision cao hơn
- recall thấp
- toxic_f1 trên test thấp hơn v3
- chưa chọn

### Hybrid char `(2,4)`
- không vượt v3

### Augment nhỏ cho toxic ngắn
- có tín hiệu trên validation
- nhưng không vượt v3 trên test

## Hạn chế còn lại của v3
- vẫn còn bỏ sót một số toxic ngắn / slang
- vẫn có thể nhầm một số câu tiêu cực nhưng chưa toxic

## Hướng tiếp theo nếu còn thời gian
- tối ưu riêng cho nhóm toxic ngắn / slang
- cân nhắc rule nhẹ để đẩy review cho insult ngắn rõ ràng
- tiếp tục mở rộng manual eval set
## Cập nhật định hướng sau vòng OCR baseline

### Trạng thái hiện tại
- `hybrid v3` vẫn là model chính hiện tại cho text branch
- Chưa thay đổi model chính sau vòng thử OCR

### Nhận định từ OCR baseline
- OCR có thể trích được text từ ảnh ở mức dùng được cho prototype nghiên cứu
- Tuy nhiên khi text OCR được đưa qua text moderation hiện tại, tỷ lệ bắt toxic còn thấp
- Điều này cho thấy text branch hiện tại vẫn còn yếu với:
  - toxic cực ngắn
  - text nhiễu
  - text thiếu ngữ cảnh

### Kết luận
- Chưa tích hợp OCR vào service chính
- OCR branch chỉ giữ ở mức baseline experiment
- Hướng ưu tiên tiếp theo vẫn là cải thiện text branch trước khi xem xét tích hợp OCR
## Cập nhật sau nhánh thử nghiệm PhoBERT

### Trạng thái thử nghiệm
Đã thử thêm một nhánh transformer với `vinai/phobert-base` trên cùng split ViCTSD hiện tại.

Bản tốt nhất trong nhánh này là:
- `phobert_weighted_v2`

### Kết quả chính
- test toxic_precision: 0.4769
- test toxic_recall: 0.5636
- test toxic_f1: 0.5167

So với `hybrid_v3`:
- `hybrid_v3`: 0.4397 / 0.5636 / 0.4940
- `phobert_weighted_v2`: 0.4769 / 0.5636 / 0.5167

### Nhận định
- PhoBERT weighted v2 vượt hybrid v3 trên benchmark test
- Tuy nhiên khi kiểm tra trên manual eval set, model bị overfire mạnh ở nhóm criticism / hard-negative
- Đồng thời vẫn còn bỏ lọt một số short/slang toxic

### Threshold recalibration
Đã thử nhiều policy threshold cho PhoBERT.
Cấu hình ít nguy hiểm nhất trong các cấu hình đã thử:
- review = 0.85
- block = 0.99

Dù vậy:
- false_positive_block giảm
- nhưng false_positive_review vẫn còn khá cao
- chưa đủ ổn định để thay thế hybrid v3 trong service chính

### Kết luận hiện tại
- chưa thay hybrid v3 bằng PhoBERT
- tiếp tục giữ `hybrid_v3 + rule` làm baseline service
- PhoBERT weighted v2 chỉ giữ ở mức research candidate
## Trạng thái hiện tại của nhánh text

### Semantic mới
Task text moderation đã được định nghĩa lại:
- abusive_toxic: comment mang tính công kích, xúc phạm, hạ nhục, chửi rủa hoặc xua đuổi trực diện
- negative_not_toxic: comment tiêu cực, chê bai, phản đối hoặc phê bình nhưng chưa tới mức toxic

### Dataset dùng để train line mới
- `voz_seed_dataset_v4.csv`

### Backbone chính
- `vinai/phobert-base`
- checkpoint hiện tại: `phobert_voz_seed_v4_best`

### Decision
- không quay lại line `hybrid_v3`
- không dùng semantic toxic rộng của ViCTSD làm line chính
- tiếp tục phát triển trên line PhoBERT + VOZ semantic mới
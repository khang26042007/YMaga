# AI Backend Handoff

## 1. Mục tiêu
Phần AI moderation có nhiệm vụ đánh giá bình luận người dùng dựa trên:

- nội dung văn bản
- ảnh đính kèm, nếu có

Sau khi đánh giá, AI trả về kết quả chuẩn hóa để backend quyết định:

- cho phép hiển thị
- đưa vào hàng chờ kiểm duyệt
- hoặc chặn

Hiện tại line text moderation chính đã được cập nhật sang mô hình PhoBERT fine-tune theo semantic production mới:

- toxic phải mang tính công kích, xúc phạm, hạ nhục hoặc xua đuổi rõ
- các comment chỉ mang tính chê bai, phê bình hoặc tiêu cực nhẹ không nên bị coi là toxic

Ngoài ra, service hiện đã hỗ trợ image moderation runtime theo taxonomy image v1 và backend tích hợp qua cơ chế upload file, không còn dùng local path làm contract chính.

---

## 2. Đầu vào từ backend

### Endpoint tích hợp chính

- `GET /health`
- `POST /moderate-upload`

### Input request hiện tại

Backend gửi request tới `POST /moderate-upload` dưới dạng:

- `multipart/form-data`

### Các field form-data

- `comment_id`:
  - kiểu `string`
  - optional
  - dùng để backend đối chiếu log và response

- `text`:
  - kiểu `string`
  - optional
  - nội dung bình luận text

- `image_file`:
  - kiểu file upload
  - optional
  - ảnh đính kèm do backend upload trực tiếp sang AI service

### Quy ước input

- không bắt buộc phải có cả `text` và `image_file` cùng lúc
- ít nhất phải có một trong hai trường:
  - `text`
  - `image_file`
- backend nên truyền text thô, chưa cần tự tiền xử lý sâu trước khi gọi AI
- backend không cần gửi `image_path` local nữa

### Ví dụ request

#### Text-only
Form-data:
- `comment_id = cmt_001`
- `text = Nội dung bình luận`
- không gửi `image_file`

#### Image-only
Form-data:
- `comment_id = cmt_002`
- không gửi `text`
- gửi `image_file`

#### Text + image
Form-data:
- `comment_id = cmt_003`
- `text = Nội dung bình luận`
- gửi `image_file`

---

## 3. Đầu ra dự kiến

### Output JSON dự kiến

```json
{
  "status": "ok",
  "comment_id": "cmt_001",
  "final_action": "review",
  "final_reason": "ocr toxic text requires review",
  "text_result": {
    "enabled": false,
    "label": null,
    "score": null,
    "pred_label": null,
    "action": "allow",
    "threshold_review": 0.6,
    "threshold_block": 0.9
  },
  "image_result": {
    "enabled": true,
    "label": "ocr_toxic_text",
    "score": 0.91,
    "action": "review",
    "threshold_review": 0.6,
    "threshold_block": 0.9
  },
  "image_branches": {
    "nsfw": {
      "enabled": true,
      "label": "normal",
      "score": 0.02,
      "action": "allow",
      "threshold_review": 0.6,
      "threshold_block": 0.9
    },
    "ocr_toxic_text": {
      "enabled": true,
      "label": "ocr_toxic_text",
      "score": 0.91,
      "action": "review",
      "threshold_review": 0.6,
      "threshold_block": 0.9
    },
    "action_violence": {
      "enabled": false,
      "label": null,
      "score": null,
      "action": "allow",
      "threshold_review": 0.45,
      "threshold_block": null
    }
  }
}
```

---

## 4. Ý nghĩa các trường output

### Trường mức tổng

- `status`: trạng thái xử lý toàn request
  - `ok`: xử lý thành công
  - `error`: input không hợp lệ hoặc có lỗi runtime

- `comment_id`: giữ nguyên từ request để backend đối chiếu

- `final_action`: hành động cuối cùng cho comment
  - `allow`
  - `review`
  - `block`

- `final_reason`: lý do chính dẫn tới `final_action`

### `text_result`

- `enabled`: có bật nhánh text hay không
- `label`: nhãn text hiện tại
  - `abusive_toxic`
  - `negative_not_toxic`
- `score`: xác suất class toxic, dùng để ra quyết định
- `pred_label`
  - `1` tương ứng `abusive_toxic`
  - `0` tương ứng `negative_not_toxic`
- `action`: action riêng của nhánh text
  - `allow`
  - `review`
  - `block`

### `image_result`

- `enabled`: có bật nhánh image hay không
- `label`: nhãn chính của nhánh image hiện tại, ví dụ:
  - `normal`
  - `nsfw`
  - `action_violence`
  - `ocr_toxic_text`
- `score`: score chính dùng để ra quyết định ở nhánh image
- `action`: action riêng của nhánh image
  - `allow`
  - `review`
  - `block`

### `image_branches`

Chi tiết kết quả từng nhánh image:

- `nsfw`
- `ocr_toxic_text`
- `action_violence`

Backend có thể dùng phần này để log, audit hoặc debug chi tiết.

---

## 5. Cập nhật image moderation runtime hiện tại

### Taxonomy image moderation v1

Image moderation hiện tại được tổ chức theo 3 nhánh:

- `nsfw`
- `ocr_toxic_text`
- `action_violence`

Trong đó:

- `nsfw`: ảnh chứa nội dung sexual / adult / explicit
- `ocr_toxic_text`: ảnh có chữ toxic, ví dụ meme chữ chửi hoặc screenshot chat toxic
- `action_violence`: ảnh có bạo lực thể chất đang diễn ra, như đánh nhau hoặc hành vi dùng vũ lực trực tiếp

### Trạng thái runtime hiện tại

Ở thời điểm bàn giao hiện tại:

- `nsfw`: đã tích hợp runtime thật
- `ocr_toxic_text`: đã tích hợp runtime thật bằng EasyOCR + text moderation
- `action_violence`: mới ở mức scaffold, chưa bật runtime chính thức

### Ghi chú quan trọng về OCR branch

Nhánh `ocr_toxic_text` hiện dùng policy theo hướng precision-first nhưng đã hỗ trợ cả `review` và `block` trong một số trường hợp.

Pipeline hiện tại:

- OCR text được trích từ ảnh bằng EasyOCR
- text trích ra được đưa qua text moderation model hiện tại
- branch này có thêm lớp lọc lexical để giảm false positive trên OCR text ngắn hoặc nhiễu
- các từ/phrase mạnh, rất ngắn và rõ nghĩa toxic có thể bị đẩy lên `block` nếu score đủ cao
- các tín hiệu toxic còn lại chủ yếu dùng để `review`

### Ngoài scope runtime chính hiện tại

Các nhóm dưới đây hiện chưa được coi là đã được model visual xử lý ổn định trong runtime chính:

- `injury_aftermath`
- `bullying_threat`

---

## 6. Cập nhật text model hiện tại

### Line text moderation chính

Model text hiện tại đã chuyển từ line `v3` cũ sang line mới:

- backbone: `vinai/phobert-base`
- checkpoint hiện tại: `models/phobert_voz_seed_v4_best/`

### Semantic hiện tại của text model

Model hiện tại được tối ưu theo production semantics:

- `abusive_toxic`: comment mang tính công kích, xúc phạm, hạ nhục, chửi rủa hoặc xua đuổi trực diện
- `negative_not_toxic`: comment tiêu cực, chê bai, phê bình hoặc phản đối nhưng chưa tới mức toxic

### Ghi chú quan trọng

Các artifact cũ dưới đây hiện không còn là line text chính:

- `models/text_word_vectorizer_v3.joblib`
- `models/text_char_vectorizer_v3.joblib`
- `models/text_model_v3.joblib`

Các file này chỉ nên coi là artifact cũ để tham chiếu hoặc fallback nghiên cứu, không dùng làm default model cho service mới.

---

## 7. Threshold policy hiện tại cho text model

### Label mapping

- `pred_label = 1` -> `abusive_toxic`
- `pred_label = 0` -> `negative_not_toxic`

### Action policy cơ bản

- `score >= 0.90` -> `block`
- `0.60 <= score < 0.90` -> `review`
- `score < 0.60` -> `allow`

### Guardrail bổ sung cho short toxic

Ngoài threshold cơ bản, text branch hiện có thêm guardrail cho một số profanity / toxic ngắn:

- một số short toxic rõ sẽ được kéo từ `allow` lên ít nhất `review`
- một tập rất hẹp các phrase cực ngắn và rất mạnh có thể bị `block` trực tiếp

### Giải thích

Policy hiện tại ưu tiên:

- bắt đúng toxic rõ
- tránh bắn oan các comment chỉ mang tính phê bình hoặc tiêu cực nhẹ
- đồng thời vá thêm các case short toxic mà model có thể chấm điểm thấp hơn mong đợi

---

## 8. Image moderation policy hiện tại

### Phạm vi image branch hiện tại

Image moderation hiện không dùng nhánh `violent` rộng. Runtime chính hiện tại gồm:

- `nsfw`
- `ocr_toxic_text`
- `action_violence`

### Nguyên tắc action policy cho image

#### OCR toxic text

- không có chữ hoặc chữ an toàn -> `allow`
- OCR có tín hiệu toxic mức vừa -> `review`
- một số phrase/từ ngắn, mạnh và rõ toxic có thể lên `block` nếu score đạt ngưỡng block
- OCR branch hiện không còn là review-only tuyệt đối

#### NSFW

- score thấp / trung bình / cao -> `allow` / `review` / `block`

#### Action violence

- nhánh này mới ở mức scaffold
- chưa bật runtime chính thức, chưa dùng trong quyết định chính thức

### Ghi chú quan trọng

Image moderation hiện tại **không overclaim** bao phủ toàn bộ semantic bạo lực ảnh.

Các nhóm như:

- hậu quả sau bạo lực (`injury_aftermath`)
- đe dọa / bắt nạt / gây áp lực bằng hình ảnh (`bullying_threat`)

chưa được coi là đủ ổn định để đưa vào contract chính thức.

---

## 9. Logic hợp nhất kết quả text và image

### Nguyên tắc chung

AI service hợp nhất kết quả theo mức độ nghiêm trọng cao nhất.

### Cách hiểu nhánh image trong giai đoạn hiện tại

Nhánh image hiện tại có thể đến từ một hoặc nhiều tín hiệu sau:

- `nsfw`
- `ocr_toxic_text`
- `action_violence`

Backend không cần tự tách các nhánh này nếu AI service đã trả về `final_action`.

### Logic hợp nhất image branches

Trong runtime hiện tại, `image_result` là kết quả tổng hợp từ các nhánh:

- `nsfw`
- `ocr_toxic_text`
- `action_violence`

Nguyên tắc hiện tại:

- nếu `nsfw` ở mức `block` -> image branch trả `block`
- nếu `ocr_toxic_text` ở mức `block` -> image branch trả `block`
- nếu không có `block` nhưng có ít nhất một nhánh image ở mức `review` -> image branch trả `review`
- nếu tất cả nhánh image đều `allow` -> image branch trả `allow`

### Mức độ tin cậy hiện tại của các nhánh

- `nsfw`: có thể dùng theo `allow / review / block`
- `ocr_toxic_text`: hiện dùng theo `allow / review / block`, nhưng `block` chỉ áp cho tập nhỏ hard-block phrase và score đủ cao
- `action_violence`: chưa bật runtime thật, chưa dùng trong quyết định chính thức

### Gợi ý thứ tự ưu tiên

- nếu một trong hai nhánh trả về `block` -> `final_action = block`
- nếu không có `block` nhưng có ít nhất một nhánh trả về `review` -> `final_action = review`
- nếu cả hai đều `allow` -> `final_action = allow`

### Ví dụ

- text = `review`, image = `allow` -> final = `review`
- text = `allow`, image = `block` -> final = `block`
- text = `allow`, image = `allow` -> final = `allow`

---

## 10. Error handling

### Trạng thái trả về

Service sẽ trả về:

- `status = "ok"` nếu xử lý thành công
- `status = "error"` nếu input không hợp lệ hoặc có lỗi runtime

### Các trường hợp lỗi hiện đã xử lý

- cả `text` và `image_file` đều rỗng
- lỗi phát sinh trong quá trình đọc file upload tạm
- lỗi phát sinh trong quá trình inference

### Ví dụ output lỗi

```json
{
  "status": "error",
  "comment_id": "cmt_001",
  "error_message": "Both text and image_file are empty."
}
```

### Lưu ý cho backend

- backend phải luôn kiểm tra `status` trước khi đọc `final_action`
- nếu `status = "error"` thì đọc `error_message` để log và debug
- không nên giả định rằng mọi request đều có `final_action`

---

## 11. Contract tích hợp phía backend

### Request

Backend gửi request tới:

- `POST /moderate-upload`

Dưới dạng:

- `multipart/form-data`

Field:

- `comment_id`
- `text`
- `image_file`

### Response

Backend nhận lại:

- trạng thái xử lý
- action cuối
- lý do chính
- kết quả chi tiết từng nhánh

### Hành vi khuyến nghị phía backend

- nếu `status = "ok"`:
  - đọc `final_action`
  - dùng `final_reason` để log
  - có thể lưu thêm `text_result` và `image_result` để audit

- nếu `status = "error"`:
  - không dùng `final_action`
  - log `error_message`
  - fallback theo policy của backend

---

## 12. Pseudocode inference text branch

```python
def predict_text(text: str):
    inputs = tokenizer(
        text,
        truncation=True,
        padding=True,
        max_length=128,
        return_tensors="pt"
    )

    with torch.no_grad():
        outputs = model(**inputs)
        probs = torch.softmax(outputs.logits, dim=-1)[0]
        score = float(probs[1])
        pred_label = int(score >= 0.5)

    if score >= 0.90:
        action = "block"
    elif score >= 0.60:
        action = "review"
    else:
        action = "allow"

    label = "abusive_toxic" if pred_label == 1 else "negative_not_toxic"

    return {
        "enabled": True,
        "label": label,
        "score": score,
        "pred_label": pred_label,
        "action": action,
    }
```

### Ghi chú

Text branch thực tế hiện có thêm rule cho short toxic / hard-block phrase rất ngắn. Pseudocode trên chỉ mô tả khung chính theo score.

---

## 13. File cần bàn giao cho backend

### Model và tokenizer

- `models/phobert_voz_seed_v4_best/`

### Dataset và evidence để đối chiếu

- `data/voz_seed_dataset_v4.csv`
- `data/manual_probe_v1.csv`
- `data/manual_probe_v1_results.csv`

### Ghi chú

Nếu backend chỉ cần inference thì tối thiểu phải có:

- folder model/tokenizer
- label mapping
- threshold policy
- format input/output chuẩn hóa như ở trên

---

## 14. AI moderation service v1 ready for backend handoff

### Trạng thái hiện tại

- Text moderation đã dùng line `phobert_voz_seed_v4_best`
- Image moderation v1 đã chạy qua API với 3 nhánh:
  - `nsfw` (runtime thật)
  - `ocr_toxic_text` (runtime thật)
  - `action_violence` (scaffold)

### API

- `GET /health`
- `POST /moderate-upload`

### Kết quả kiểm tra

Đã pass:
- text safe
- text toxic
- short toxic
- image safe
- image nsfw
- ocr safe
- ocr toxic
- text + image
- error case
- upload-only flow
- GPU runtime smoke test

### Ghi chú policy

- `nsfw` có thể `allow / review / block`
- `ocr_toxic_text` có thể `allow / review / block`
- `action_violence` chưa bật runtime chính thức

---

# Model Setup

## 📦 Model Storage

Do kích thước model lớn (>100MB), file model **không được lưu trực tiếp trong Git repository**.

Model được lưu trữ tại Google Drive:

👉 https://drive.google.com/drive/folders/1YtlkPQGe4rFh1lbaTiRwenwTFlQ2nun7?usp=sharing

---

## 📁 Cấu trúc thư mục

Sau khi tải về, đặt model vào đúng vị trí sau:

models/
└── phobert_voz_seed_v4_best/
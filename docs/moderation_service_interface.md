# Thiết kế Moderation Service Interface

## 1. Mục tiêu
Moderation service có nhiệm vụ nhận nội dung bình luận từ backend, phân tích phần văn bản và hình ảnh đính kèm, sau đó trả về kết quả kiểm duyệt chuẩn hóa để hệ thống quyết định cho phép, chờ duyệt hoặc chặn nội dung.

---

## 2. Phạm vi version đầu tiên
Version đầu tiên của moderation service hỗ trợ:
- 1 bình luận văn bản
- 0 hoặc 1 ảnh đính kèm
- Trả về 1 kết quả cuối cùng cho comment

Chưa hỗ trợ:
- nhiều ảnh trong một comment
- video
- batch moderation
- OCR hoặc phân tích nội dung ảnh có text phức tạp

---

## 3. Đầu vào dự kiến

```json
{
  "comment_id": "cmt_001",
  "user_id": "user_123",
  "post_id": "post_456",
  "text": "Nội dung bình luận",
  "image_path": "uploads/comment_001.jpg"
}

```
## Cập nhật service contract

### Trạng thái hiện tại
Moderation service hiện đã được cập nhật theo hướng ổn định hơn cho tích hợp backend.

### Điểm thay đổi
- Output hiện có thêm trường `status`
  - `ok`: xử lý thành công
  - `error`: có lỗi xảy ra trong quá trình xử lý hoặc input không hợp lệ
- Khi cả `text` và `image_path` đều rỗng, service trả về lỗi thay vì xử lý tiếp
- Khi `image_path` không tồn tại, service trả về lỗi rõ ràng
- Nhánh image moderation hiện dùng lazy loading để tránh load model ảnh ngay khi import file

### Ví dụ output thành công
```json
{
  "status": "ok",
  "comment_id": "cmt_001",
  "final_action": "review",
  "final_reason": "text score above review threshold",
  "text_result": {
    "enabled": true,
    "label": "toxic",
    "score": 0.72,
    "action": "review",
    "threshold_review": 0.6,
    "threshold_block": 0.9
  },
  "image_result": {
    "enabled": true,
    "label": "normal",
    "score": 0.12,
    "action": "allow",
    "threshold_review": 0.6,
    "threshold_block": 0.9
  }
}
```
### Ví dụ output lỗi
```json
{
  "status": "error",
  "comment_id": "cmt_003",
  "error_message": "Image file not found: uploads/not_found.jpg"
}
```
### Text branch hiện tại
Text branch hiện sử dụng:
- hybrid TF-IDF word `(1,2)` + char `(3,5)` + Logistic Regression
- thêm một lớp rule nhẹ cho toxic ngắn để hỗ trợ nâng `allow` lên `review` trong một số trường hợp rõ ràng

Rule này:
- chỉ áp dụng cho text ngắn
- chỉ dùng để hỗ trợ review
- không dùng để block
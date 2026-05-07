# Thiết kế API cho Moderation Service

## 1. Mục tiêu
Moderation API nhận nội dung comment từ backend, chạy kiểm duyệt văn bản và hình ảnh, sau đó trả về kết quả chuẩn hóa để hệ thống quyết định cho phép, chờ duyệt hoặc chặn.

---

## 2. Endpoint chính

### 2.1. Đánh giá comment mới
`POST /api/moderation/comments/evaluate`

### Request
```json
{
  "comment_id": "cmt_001",
  "user_id": "user_123",
  "post_id": "post_456",
  "text": "Nội dung bình luận",
  "image_path": "uploads/comment_001.jpg"
}
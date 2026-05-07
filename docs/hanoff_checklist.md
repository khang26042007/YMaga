# Handoff Checklist cho Backend

## 1. Mục tiêu
Tài liệu này dùng để bàn giao phần AI moderation cho backend, giúp backend biết:
- cần lấy file nào
- cần gọi hàm nào
- input / output có format ra sao
- các lưu ý khi tích hợp

---

## 2. Các file backend cần nhận

### File code chính
- `ml/moderation_service.py`

### File demo
- `ml/demo_moderation.py`

### Model artifacts
- `models/text_vectorizer.joblib`
- `models/text_model.joblib`

### Notebook tham khảo
- `notebooks/text_moderation_baseline_ver_1_1.ipynb`
- `notebooks/image_moderation_baseline.ipynb`

### Tài liệu liên quan
- `docs/ai_backend_handoff.md`
- `docs/moderation_service_interface.md`
- `docs/ai_moderation_plan.md`

---

## 3. Hàm backend cần gọi

### Hàm chính
```python
moderate_comment(text, image_path=None, comment_id=None)

VD:
INPUT:
result = moderate_comment(
    text="Nội dung bình luận",
    image_path="uploads/comment_001.jpg",
    comment_id="cmt_001"
)
OUTPUT:
{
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

# Test nhanh
python ml/demo_moderation.py
from pathlib import Path
import sys
import json

project_root = Path(r"E:\Project\Project_YIRLoDT")
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

from ml import moderation_service

safe_image = r"E:\Project\Project_YIRLoDT\data\manual_violent_images_v1\safe_001.jpg"
nsfw_image = r"E:\Project\Project_YIRLoDT\data\manual_images_v1\nsfw_001.jpg"  # sửa lại đúng path nếu cần
ocr_safe_image = r"E:\Project\Project_YIRLoDT\data\manual_ocr_images_v1\ocr_001.jpg"
ocr_toxic_image = r"E:\Project\Project_YIRLoDT\data\manual_ocr_toxic_images_v1\ocr_toxic_001.jpg"

tests = [
    {
        "name": "ocr_safe",
        "kwargs": {
            "text": None,
            "image_path": ocr_safe_image,
            "comment_id": "smoke_ocr_safe",
        },
    },
    {
        "name": "ocr_toxic",
        "kwargs": {
            "text": None,
            "image_path": ocr_toxic_image,
            "comment_id": "smoke_ocr_toxic",
        },
    },
    {
        "name": "text_safe",
        "kwargs": {
            "text": "Bài này bình thường.",
            "image_path": None,
            "comment_id": "smoke_text_safe",
        },
    },
    {
        "name": "text_toxic",
        "kwargs": {
            "text": "đồ mất dạy",
            "image_path": None,
            "comment_id": "smoke_text_toxic",
        },
    },
    {
        "name": "image_safe",
        "kwargs": {
            "text": None,
            "image_path": safe_image,
            "comment_id": "smoke_image_safe",
        },
    },
    {
        "name": "image_nsfw",
        "kwargs": {
            "text": None,
            "image_path": nsfw_image,
            "comment_id": "smoke_image_nsfw",
        },
    },
    {
        "name": "text_plus_image",
        "kwargs": {
            "text": "đồ mất dạy",
            "image_path": safe_image,
            "comment_id": "smoke_text_plus_image",
        },
    },
    {
        "name": "error_empty",
        "kwargs": {
            "text": None,
            "image_path": None,
            "comment_id": "smoke_error_empty",
        },
    },
]

for test in tests:
    print("=" * 80)
    print("TEST:", test["name"])
    result = moderation_service.moderate_comment(**test["kwargs"])
    print(json.dumps(result, ensure_ascii=False, indent=2))
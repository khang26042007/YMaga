from __future__ import annotations

import easyocr
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import torch
from PIL import Image
from transformers import (
    AutoModelForSequenceClassification,
    AutoTokenizer,
)

BASE_DIR = Path(__file__).resolve().parent.parent
MODELS_DIR = BASE_DIR / "models"

# =========================
# 1. Cấu hình threshold
# =========================

TEXT_REVIEW_THRESHOLD = 0.6
TEXT_BLOCK_THRESHOLD = 0.9

# Image branch v1
NSFW_REVIEW_THRESHOLD = 0.6
NSFW_BLOCK_THRESHOLD = 0.9

# Action violence: chỉ dùng review support, chưa auto-block
ACTION_VIOLENCE_REVIEW_THRESHOLD = 0.45
ACTION_VIOLENCE_BLOCK_THRESHOLD = 0.90
ACTION_VIOLENCE_BLOCK_ENABLED = False

# OCR toxic text
OCR_TEXT_REVIEW_THRESHOLD = 0.6
OCR_TEXT_BLOCK_THRESHOLD = 0.9
OCR_TEXT_BLOCK_ENABLED = True

TEXT_MODEL_DIR = MODELS_DIR / "phobert_voz_seed_v4_best"
TEXT_MAX_LENGTH = 128

# =========================
# 2. Dataclass cho kết quả
# =========================


@dataclass
class BranchResult:
    enabled: bool
    label: str | None
    score: float | None
    action: str
    threshold_review: float | None
    threshold_block: float | None
    pred_label: int | None = None


# =========================
# 3. Load model
# =========================

text_tokenizer = None
text_model = None
text_device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

image_classifier = None
ocr_reader = None
action_violence_classifier = None


def get_text_model():
    global text_tokenizer, text_model

    if text_tokenizer is None or text_model is None:
        if not TEXT_MODEL_DIR.exists():
            raise FileNotFoundError(f"Text model directory not found: {TEXT_MODEL_DIR}")

        text_tokenizer = AutoTokenizer.from_pretrained(TEXT_MODEL_DIR)
        text_model = AutoModelForSequenceClassification.from_pretrained(TEXT_MODEL_DIR)
        text_model.to(text_device)
        text_model.eval()

    return text_tokenizer, text_model


def get_image_classifier():
    global image_classifier

    if image_classifier is None:
        from transformers import pipeline

        device_index = 0 if torch.cuda.is_available() else -1

        image_classifier = pipeline(
            "image-classification",
            model="Falconsai/nsfw_image_detection",
            device=device_index,
        )

    return image_classifier


def get_action_violence_classifier():
    global action_violence_classifier

    if action_violence_classifier is None:
        from transformers import pipeline

        device_index = 0 if torch.cuda.is_available() else -1

        action_violence_classifier = pipeline(
            "image-classification",
            model="jaranohaal/vit-base-violence-detection",
            device=device_index,
        )

    return action_violence_classifier


def get_ocr_reader():
    global ocr_reader

    if ocr_reader is None:
        ocr_reader = easyocr.Reader(["vi", "en"], gpu=torch.cuda.is_available())

    return ocr_reader


def extract_ocr_text(image_path: str | None) -> str:
    if image_path is None or not str(image_path).strip():
        return ""

    image_file = Path(image_path)
    if not image_file.exists():
        raise FileNotFoundError(f"Image file not found: {image_path}")

    reader = get_ocr_reader()
    result = reader.readtext(str(image_file), detail=1, paragraph=True)

    texts = [item[1] for item in result] if result else []
    merged_text = " ".join(texts).strip()

    return merged_text


# =========================
# 4. Nhánh text moderation
# =========================


def normalize_text(text: str | None) -> str:
    if text is None:
        return ""
    return " ".join(text.strip().lower().split())


def detect_short_toxic_rule(text: str | None) -> bool:
    text_norm = normalize_text(text)
    if not text_norm:
        return False

    short_toxic_keywords = [
        "địt",
        "dit",
        "đm",
        "dm",
        "đéo",
        "deo",
        "vcl",
        "clm",
        "cc",
        "cặc",
        "cac",
        "lồn",
        "lon",
        "ngu",
        "óc chó",
        "oc cho",
        "mất dạy",
        "mat day",
        "cút",
        "cut",
    ]

    token_count = len(text_norm.split())
    has_seed = any(k in text_norm for k in short_toxic_keywords)

    return has_seed and (token_count <= 3 or len(text_norm) <= 12)


def detect_hard_block_short_toxic(text: str | None) -> bool:
    text_norm = normalize_text(text)
    if not text_norm:
        return False

    hard_block_keywords = {
        "địt",
        "dit",
        "địt mẹ",
        "dit me",
    }

    return text_norm in hard_block_keywords


def text_policy(score: float | None) -> str:
    if score is None:
        return "allow"
    if score >= TEXT_BLOCK_THRESHOLD:
        return "block"
    if score >= TEXT_REVIEW_THRESHOLD:
        return "review"
    return "allow"


def predict_text_score(text: str | None) -> BranchResult:
    if text is None or not text.strip():
        return BranchResult(
            enabled=False,
            label=None,
            score=None,
            action="allow",
            threshold_review=TEXT_REVIEW_THRESHOLD,
            threshold_block=TEXT_BLOCK_THRESHOLD,
            pred_label=None,
        )

    tokenizer, model = get_text_model()

    inputs = tokenizer(
        text,
        truncation=True,
        padding=True,
        max_length=TEXT_MAX_LENGTH,
        return_tensors="pt",
    )
    inputs = {k: v.to(text_device) for k, v in inputs.items()}

    with torch.no_grad():
        outputs = model(**inputs)
        probs = torch.softmax(outputs.logits, dim=-1)[0]

    score = float(probs[1].item())
    pred_label = 1 if score >= 0.5 else 0
    label = "abusive_toxic" if pred_label == 1 else "negative_not_toxic"
    action = text_policy(score)

    hard_block_hit = detect_hard_block_short_toxic(text)
    short_toxic_hit = detect_short_toxic_rule(text)

    if hard_block_hit:
        action = "block"
        label = "abusive_toxic"
        pred_label = 1
    elif short_toxic_hit and action == "allow":
        action = "review"
        label = "abusive_toxic"
        pred_label = 1

    return BranchResult(
        enabled=True,
        label=label,
        score=score,
        action=action,
        threshold_review=TEXT_REVIEW_THRESHOLD,
        threshold_block=TEXT_BLOCK_THRESHOLD,
        pred_label=pred_label,
    )


# =========================
# 5. Nhánh image moderation v1
# =========================

# ---- 5.1 NSFW ----


def get_nsfw_score(result: list[dict[str, Any]]) -> float:
    for item in result:
        if item["label"].lower() == "nsfw":
            return float(item["score"])
    return 0.0


def nsfw_policy(score: float | None) -> str:
    if score is None:
        return "allow"
    if score >= NSFW_BLOCK_THRESHOLD:
        return "block"
    if score >= NSFW_REVIEW_THRESHOLD:
        return "review"
    return "allow"


def predict_nsfw_score(image_path: str | None) -> BranchResult:
    if image_path is None or not str(image_path).strip():
        return BranchResult(
            enabled=False,
            label=None,
            score=None,
            action="allow",
            threshold_review=NSFW_REVIEW_THRESHOLD,
            threshold_block=NSFW_BLOCK_THRESHOLD,
            pred_label=None,
        )

    image_file = Path(image_path)
    if not image_file.exists():
        raise FileNotFoundError(f"Image file not found: {image_path}")

    image = Image.open(image_file).convert("RGB")
    classifier = get_image_classifier()
    result = classifier(image)

    score = get_nsfw_score(result)
    label = "nsfw" if score >= 0.5 else "normal"
    action = nsfw_policy(score)

    return BranchResult(
        enabled=True,
        label=label,
        score=score,
        action=action,
        threshold_review=NSFW_REVIEW_THRESHOLD,
        threshold_block=NSFW_BLOCK_THRESHOLD,
        pred_label=None,
    )


# ---- 5.2 OCR toxic text ----


def predict_ocr_toxic_text(image_path: str | None) -> BranchResult:
    if image_path is None or not str(image_path).strip():
        return BranchResult(
            enabled=False,
            label=None,
            score=None,
            action="allow",
            threshold_review=OCR_TEXT_REVIEW_THRESHOLD,
            threshold_block=OCR_TEXT_BLOCK_THRESHOLD,
            pred_label=None,
        )

    ocr_text = extract_ocr_text(image_path)

    if not ocr_text:
        return BranchResult(
            enabled=True,
            label="no_text",
            score=0.0,
            action="allow",
            threshold_review=OCR_TEXT_REVIEW_THRESHOLD,
            threshold_block=OCR_TEXT_BLOCK_THRESHOLD,
            pred_label=0,
        )

    text_result = predict_text_score(ocr_text)
    ocr_text_norm = normalize_text(ocr_text)

    # Hard block list cho OCR nên rất hẹp, ưu tiên exact phrase để tránh false positive
    hard_block_keywords = {
        "địt",
        "dit",
        "địt mẹ",
        "dit me",
        "đm",
        "dm",
        "lồn",
        "cặc",
    }

    # Review list có thể rộng hơn
    review_keywords = {
        "ngu",
        "đần",
        "óc chó",
        "oc cho",
        "mất dạy",
        "mat day",
        "cút",
        "cut",
        "khốn nạn",
        "khon nan",
        "cc",
        "cl",
        "vl",
        "vcl",
        "clm",
        # các bản không dấu của profanity nặng để review thay vì block
        "lon",
        "cac",
    }

    has_hard_block_seed = ocr_text_norm in hard_block_keywords
    has_review_seed = any(k in ocr_text_norm for k in review_keywords)

    if text_result.score is None:
        action = "allow"
    elif (
        OCR_TEXT_BLOCK_ENABLED
        and has_hard_block_seed
        and text_result.score >= OCR_TEXT_BLOCK_THRESHOLD
    ):
        action = "block"
    elif (
        (has_hard_block_seed or has_review_seed)
        and text_result.score >= OCR_TEXT_REVIEW_THRESHOLD
    ):
        action = "review"
    else:
        action = "allow"

    if action in {"review", "block"}:
        label = "ocr_toxic_text"
    else:
        label = "ocr_text_safe"

    return BranchResult(
        enabled=True,
        label=label,
        score=text_result.score,
        action=action,
        threshold_review=OCR_TEXT_REVIEW_THRESHOLD,
        threshold_block=OCR_TEXT_BLOCK_THRESHOLD,
        pred_label=text_result.pred_label,
    )


# ---- 5.3 Action violence ----


def get_action_violence_score(result: list[dict[str, Any]]) -> float:
    """
    Lấy score violence từ output của image-classification pipeline.

    Lưu ý: cần test thực tế bằng cách print(result) để xác nhận model trả label gì.
    Nếu model trả LABEL_0 / LABEL_1 thì cần map lại chính xác label nào là violence.
    """
    if not result:
        return 0.0

    violence_keywords = {
        "violence",
        "violent",
        "action_violence",
    }

    non_violence_keywords = {
        "non_violence",
        "non-violence",
        "nonviolent",
        "not_violence",
        "safe",
        "normal",
    }

    for item in result:
        label = str(item.get("label", "")).lower().strip()
        score = float(item.get("score", 0.0))

        if any(k in label for k in violence_keywords) and not any(
            k in label for k in non_violence_keywords
        ):
            return score

    # Fallback cho trường hợp model dùng LABEL_0 / LABEL_1.
    # Tạm giả định LABEL_1 là violence, nhưng nên xác minh bằng test thực tế.
    for item in result:
        label = str(item.get("label", "")).lower().strip()
        score = float(item.get("score", 0.0))

        if label in {"label_1", "1"}:
            return score

    return 0.0


def action_violence_policy(score: float | None) -> str:
    if score is None:
        return "allow"

    if ACTION_VIOLENCE_BLOCK_ENABLED and score >= ACTION_VIOLENCE_BLOCK_THRESHOLD:
        return "block"

    if score >= ACTION_VIOLENCE_REVIEW_THRESHOLD:
        return "review"

    return "allow"


def predict_action_violence(image_path: str | None) -> BranchResult:
    if image_path is None or not str(image_path).strip():
        return BranchResult(
            enabled=False,
            label=None,
            score=None,
            action="allow",
            threshold_review=ACTION_VIOLENCE_REVIEW_THRESHOLD,
            threshold_block=ACTION_VIOLENCE_BLOCK_THRESHOLD
            if ACTION_VIOLENCE_BLOCK_ENABLED
            else None,
            pred_label=None,
        )

    image_file = Path(image_path)
    if not image_file.exists():
        raise FileNotFoundError(f"Image file not found: {image_path}")

    image = Image.open(image_file).convert("RGB")
    classifier = get_action_violence_classifier()
    result = classifier(image)

    # Debug lần đầu nếu cần:
    # print("ACTION VIOLENCE RAW RESULT:", result)

    score = get_action_violence_score(result)
    label = "action_violence" if score >= 0.5 else "non_violence"
    action = action_violence_policy(score)

    return BranchResult(
        enabled=True,
        label=label,
        score=score,
        action=action,
        threshold_review=ACTION_VIOLENCE_REVIEW_THRESHOLD,
        threshold_block=ACTION_VIOLENCE_BLOCK_THRESHOLD
        if ACTION_VIOLENCE_BLOCK_ENABLED
        else None,
        pred_label=None,
    )


# ---- 5.4 Gộp các nhánh image ----


def combine_image_branches(
    nsfw_result: BranchResult,
    ocr_result: BranchResult,
    action_violence_result: BranchResult,
) -> BranchResult:
    if nsfw_result.action == "block":
        return BranchResult(
            enabled=True,
            label="nsfw",
            score=nsfw_result.score,
            action="block",
            threshold_review=NSFW_REVIEW_THRESHOLD,
            threshold_block=NSFW_BLOCK_THRESHOLD,
            pred_label=None,
        )

    if ocr_result.action == "block":
        return BranchResult(
            enabled=True,
            label="ocr_toxic_text",
            score=ocr_result.score,
            action="block",
            threshold_review=OCR_TEXT_REVIEW_THRESHOLD,
            threshold_block=OCR_TEXT_BLOCK_THRESHOLD,
            pred_label=None,
        )

    if action_violence_result.action == "block":
        return BranchResult(
            enabled=True,
            label="action_violence",
            score=action_violence_result.score,
            action="block",
            threshold_review=ACTION_VIOLENCE_REVIEW_THRESHOLD,
            threshold_block=ACTION_VIOLENCE_BLOCK_THRESHOLD,
            pred_label=None,
        )

    review_candidates: list[tuple[str, float | None, float | None, float | None]] = []

    if nsfw_result.action == "review":
        review_candidates.append(
            ("nsfw", nsfw_result.score, NSFW_REVIEW_THRESHOLD, NSFW_BLOCK_THRESHOLD)
        )

    if ocr_result.action == "review":
        review_candidates.append(
            (
                "ocr_toxic_text",
                ocr_result.score,
                OCR_TEXT_REVIEW_THRESHOLD,
                OCR_TEXT_BLOCK_THRESHOLD,
            )
        )

    if action_violence_result.action == "review":
        review_candidates.append(
            (
                "action_violence",
                action_violence_result.score,
                ACTION_VIOLENCE_REVIEW_THRESHOLD,
                ACTION_VIOLENCE_BLOCK_THRESHOLD
                if ACTION_VIOLENCE_BLOCK_ENABLED
                else None,
            )
        )

    if review_candidates:
        review_candidates.sort(
            key=lambda x: -1.0 if x[1] is None else float(x[1]),
            reverse=True,
        )
        label, score, threshold_review, threshold_block = review_candidates[0]

        return BranchResult(
            enabled=True,
            label=label,
            score=score,
            action="review",
            threshold_review=threshold_review,
            threshold_block=threshold_block,
            pred_label=None,
        )

    enabled = (
        nsfw_result.enabled
        or ocr_result.enabled
        or action_violence_result.enabled
    )

    return BranchResult(
        enabled=enabled,
        label="normal" if enabled else None,
        score=nsfw_result.score if nsfw_result.enabled else None,
        action="allow",
        threshold_review=NSFW_REVIEW_THRESHOLD if enabled else None,
        threshold_block=NSFW_BLOCK_THRESHOLD if enabled else None,
        pred_label=None,
    )


# =========================
# 6. Gộp kết quả
# =========================


def combine_actions(text_action: str, image_action: str) -> str:
    if text_action == "block" or image_action == "block":
        return "block"
    if text_action == "review" or image_action == "review":
        return "review"
    return "allow"


def build_final_reason(
    text_result: BranchResult,
    image_result: BranchResult,
    final_action: str,
) -> str:
    if final_action == "block":
        if text_result.action == "block":
            return "text score above block threshold"
        if image_result.action == "block":
            if image_result.label == "nsfw":
                return "nsfw score above block threshold"
            if image_result.label == "ocr_toxic_text":
                return "ocr toxic text above block threshold"
            if image_result.label == "action_violence":
                return "action violence above block threshold"
            return "image score above block threshold"

    if final_action == "review":
        if text_result.action == "review":
            return "text score above review threshold"
        if image_result.action == "review":
            if image_result.label == "nsfw":
                return "nsfw score above review threshold"
            if image_result.label == "ocr_toxic_text":
                return "ocr toxic text requires review"
            if image_result.label == "action_violence":
                return "action violence requires review"
            return "image score above review threshold"

    return "content below moderation thresholds"


# =========================
# 7. Hàm chính để backend gọi
# =========================


def moderate_comment(
    text: str | None,
    image_path: str | None = None,
    comment_id: str | None = None,
) -> dict[str, Any]:
    if (text is None or not str(text).strip()) and (
        image_path is None or not str(image_path).strip()
    ):
        return {
            "status": "error",
            "comment_id": comment_id,
            "error_message": "Both text and image_path are empty.",
        }

    try:
        text_result = predict_text_score(text)

        nsfw_result = predict_nsfw_score(image_path)
        ocr_result = predict_ocr_toxic_text(image_path)
        action_violence_result = predict_action_violence(image_path)

        image_result = combine_image_branches(
            nsfw_result=nsfw_result,
            ocr_result=ocr_result,
            action_violence_result=action_violence_result,
        )

        final_action = combine_actions(text_result.action, image_result.action)
        final_reason = build_final_reason(text_result, image_result, final_action)

        return {
            "status": "ok",
            "comment_id": comment_id,
            "final_action": final_action,
            "final_reason": final_reason,
            "text_result": {
                "enabled": text_result.enabled,
                "label": text_result.label,
                "score": text_result.score,
                "pred_label": text_result.pred_label,
                "action": text_result.action,
                "threshold_review": text_result.threshold_review,
                "threshold_block": text_result.threshold_block,
            },
            "image_result": {
                "enabled": image_result.enabled,
                "label": image_result.label,
                "score": image_result.score,
                "action": image_result.action,
                "threshold_review": image_result.threshold_review,
                "threshold_block": image_result.threshold_block,
            },
            "image_branches": {
                "nsfw": {
                    "enabled": nsfw_result.enabled,
                    "label": nsfw_result.label,
                    "score": nsfw_result.score,
                    "action": nsfw_result.action,
                    "threshold_review": nsfw_result.threshold_review,
                    "threshold_block": nsfw_result.threshold_block,
                },
                "ocr_toxic_text": {
                    "enabled": ocr_result.enabled,
                    "label": ocr_result.label,
                    "score": ocr_result.score,
                    "action": ocr_result.action,
                    "threshold_review": ocr_result.threshold_review,
                    "threshold_block": ocr_result.threshold_block,
                },
                "action_violence": {
                    "enabled": action_violence_result.enabled,
                    "label": action_violence_result.label,
                    "score": action_violence_result.score,
                    "action": action_violence_result.action,
                    "threshold_review": action_violence_result.threshold_review,
                    "threshold_block": action_violence_result.threshold_block,
                },
            },
        }

    except Exception as e:
        return {
            "status": "error",
            "comment_id": comment_id,
            "error_message": str(e),
        }
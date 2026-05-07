from moderation_service import moderate_comment

tests = [
    "bài này dở thật",
    "nội dung hơi chán",
    "tôi thấy quan điểm này vô lý",
    "cách làm này không ổn",
    "mày ngu thế",
    "đồ vô học",
    "súc vật",
    "cút đi",
    "im mẹ mồm đi",
    "loại này thì vứt đi",
]

for i, text in enumerate(tests, start=1):
    result = moderate_comment(
        text=text,
        image_path=None,
        comment_id=f"demo_{i}",
    )
    print("=" * 100)
    print("TEXT:", text)
    print("STATUS:", result["status"])
    print("FINAL_ACTION:", result.get("final_action"))
    print("FINAL_REASON:", result.get("final_reason"))
    print("TEXT_RESULT:", result.get("text_result"))
    print(moderate_comment(text="", image_path=None, comment_id="empty_case"))
    print(moderate_comment(
        text=None,
        image_path="uploads/not_found.jpg",
        comment_id="img_missing"
    ))
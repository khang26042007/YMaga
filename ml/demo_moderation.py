# ml/demo_moderation.py

from moderation_service import moderate_comment


def main():
    print("=== Case 1: text an toàn, không có ảnh ===")
    result_1 = moderate_comment(
        text="Bài viết rất hay",
        image_path=None,
        comment_id="demo_001",
    )
    print(result_1)
    print("-" * 60)

    print("=== Case 2: không có text, ảnh vi phạm ===")
    result_2 = moderate_comment(
        text=None,
        image_path=r"D:/nsfw/nsfw/0awiZWC.jpg",
        comment_id="demo_002",
    )
    print(result_2)
    print("-" * 60)

    print("=== Case 3: text toxic + ảnh vi phạm ===")
    result_3 = moderate_comment(
        text="đúng là loại vô học",
        image_path=r"D:/nsfw/nsfw/0awiZWC.jpg",
        comment_id="demo_003",
    )
    print(result_3)
    print("-" * 60)


if __name__ == "__main__":
    main()
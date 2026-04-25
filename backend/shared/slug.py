import re
import unicodedata

def slugify(text):
    text = unicodedata.normalize('NFD', text)
    text = ''.join(c for c in text if unicodedata.category(c) != 'Mn')

    # xử lý riêng đ
    text = text.replace('đ', 'd').replace('Đ', 'D')

    text = text.lower()
    text = re.sub(r'[^a-z0-9]+', '-', text)
    text = text.strip('-')

    return text
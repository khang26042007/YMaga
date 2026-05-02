import re
import unicodedata

def remove_accents(text):
    if not text:
        return None
    
    text = unicodedata.normalize('NFD', text)
    text = ''.join(c for c in text if unicodedata.category(c) != 'Mn')

    # xử lý riêng đ
    text = text.replace('đ', 'd').replace('Đ', 'D')
    return text

def slugify(text):
    if not text:
        return None
    
    text = remove_accents(text).lower()
    text = re.sub(r'[^a-z0-9]+', '-', text)
    text = text.strip('-')

    return text
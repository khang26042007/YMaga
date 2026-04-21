import re

def validate_username(username):
    pattern = r'^[a-z0-9]+$'
    return bool(
        re.fullmatch(
           pattern,
           username
        )
    )

def validate_password(pwd):
    return len(pwd) >= 8

def validate_rating(payload):
    if "rating" not in payload:
        return False
    rating = payload["rating"]
    return 0 <= int(rating) <= 5

def validate_comment(payload):
    return "content" in payload

def validate_comment_report(payload):
    return all(item in payload for item in ["comment_id", "reason"])

def validate_login_form(payload):
    return all(item in payload for item in ["username", "password", "remember"])

def validate_reg_form(payload):
    return all(item in payload for item in ["username", "password", "confirm_password"])

def validate_pwd_change_form(payload):
    return all(item in payload for item in ["old_password", "new_password", "confirm_new_password"])
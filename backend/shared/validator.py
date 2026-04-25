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
    return "content" in payload or "img_url" in payload

def validate_comment_report(payload):
    return all(item in payload for item in ["comment_id", "reason"])

def validate_login_form(payload):
    return all(item in payload for item in ["username", "password", "remember"])

def validate_reg_form(payload):
    return all(item in payload for item in ["username", "password", "confirm_password"])

def validate_pwd_change_form(payload):
    return all(item in payload for item in ["old_password", "new_password", "confirm_new_password"])

def validate_admin_login_form(payload):
    return all(item in payload for item in ["username", "password"])

def validate_admin_reg_form(payload):
    return all(item in payload for item in ["username", "password", "role"])

def validate_admin_edit_role(payload):
    return all(item in payload for item in ["username", "role"])

def validate_moderation(role):
    return role in ["admin", "mod"]

def validate_admin(role):
    return role == "admin"

def validate_new_topic(payload):
    return all(item in payload for item in ["title", "description", "cover"])

def validate_link_topic(payload):
    return all(item in payload for item in ["title", "url"])

def validate_new_post(payload):
    return all(item in payload for item in ["topic_id", "title", "subtitle", "body", "cover", "status"])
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

def validate_rating(rating):
    return type(rating) is int and 0 <= rating <= 5
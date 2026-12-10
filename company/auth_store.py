from django.contrib.auth.hashers import check_password, make_password

USERS_DB = {}


def register_user(username: str, email: str, password: str) -> dict:
    user = {
        "username": username,
        "email": email,
        "password_hash": make_password(password),
    }
    USERS_DB[username] = user
    return user


def authenticate_in_memory(username: str, password: str) -> dict | None:
    user = USERS_DB.get(username)
    if user and check_password(password, user["password_hash"]):
        return user
    return None


def get_logged_in_user(request) -> str | None:
    username = request.session.get("auth_username")
    if username and username in USERS_DB:
        return username
    return None
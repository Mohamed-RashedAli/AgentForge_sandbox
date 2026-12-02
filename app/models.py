from datetime import datetime
from typing import Optional

class User:
    def __init__(self, id: int, email: str, password_hash: str, created_at: datetime):
        self.id = id
        self.email = email
        self.password_hash = password_hash
        self.created_at = created_at

# simple in-memory store
_users: dict[int, User] = {}
_email_index: dict[str, int] = {}
_next_id = 1

def create_user(email: str, password_hash: str) -> User:
    global _next_id
    user = User(id=_next_id, email=email, password_hash=password_hash, created_at=datetime.utcnow())
    _users[_next_id] = user
    _email_index[email] = _next_id
    _next_id += 1
    return user

def get_user_by_email(email: str) -> Optional[User]:
    uid = _email_index.get(email)
    if uid:
        return _users[uid]
    return None

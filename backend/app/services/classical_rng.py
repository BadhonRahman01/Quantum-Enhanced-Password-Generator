import secrets
import string

def generate_password(length: int = 16, charset=None) -> str:
    if charset is None:
        charset = string.ascii_letters + string.digits + string.punctuation
    
    return ''.join(secrets.choice(charset) for _ in range(length))
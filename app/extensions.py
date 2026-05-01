from flask import session
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address


def session_or_ip_key():
    return session.get('user_name') or get_remote_address()


limiter = Limiter(key_func=get_remote_address)

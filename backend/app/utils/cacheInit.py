from flask import request
from flask_caching import Cache
from flask_jwt_extended import get_jwt_identity

cache = Cache()


def user_cache_key(*args, **kwargs):
    """Cache key scoped to the logged-in user, so one user's data is never served to another."""
    return f"view/{get_jwt_identity()}{request.full_path}"

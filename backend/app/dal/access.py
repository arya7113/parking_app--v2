from functools import wraps
from flask import jsonify
from flask_jwt_extended import JWTManager, current_user, jwt_required
from app.models.model import *

jwt = JWTManager()

@jwt.user_identity_loader
def load(user):
    return user.username

@jwt.user_lookup_loader
def user_lookup_callback(_jwt_header, jwt_data):
    identity = jwt_data["sub"]
    return db.session.query(User).filter_by(username=identity).one_or_none()

def role_required(role):
    def wrapper(fn):
        @wraps(fn)
        @jwt_required()
        def decorated(*args, **kwargs):
            user = current_user
            if not user or user.role != role:
                return jsonify({'error': 'Access forbidden: insufficient permissions'}), 403
            return fn(*args, **kwargs)
        return decorated
    return wrapper
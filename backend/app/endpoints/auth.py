from datetime import datetime
from flask import current_app as app, jsonify, request, abort
from app.models.model import *
from flask_jwt_extended import create_access_token
from app.dal.access import *
from app.utils.api_response import ApiResponse

@app.route('/api/register', methods=['POST'])
def register():
    if not request.is_json:
        return jsonify(ApiResponse.error('Request must be JSON', ApiResponse.STATUS_BAD_REQUEST).to_dict()), ApiResponse.STATUS_BAD_REQUEST
    
    data = request.get_json()
    required_fields = ['username', 'email', 'password', 'name', 'phone_number', 'address', 'pin_code']
    for field in required_fields:
        if field not in data:
            return jsonify(ApiResponse.error(f'Missing field: {field}', ApiResponse.STATUS_BAD_REQUEST).to_dict()), ApiResponse.STATUS_BAD_REQUEST
    
    if User.query.filter_by(username=data['username']).first():
        return jsonify(ApiResponse.error('Username already exists', ApiResponse.STATUS_CONFLICT).to_dict()), ApiResponse.STATUS_CONFLICT    
    if User.query.filter_by(email=data['email']).first():
        return jsonify(ApiResponse.error('Email already exists', ApiResponse.STATUS_CONFLICT).to_dict()), ApiResponse.STATUS_CONFLICT
    
    try:
        hashed_password = generate_password_hash(data['password'])

        user = User(
            username=data['username'],
            email=data['email'],
            password=hashed_password,
            name=data['name'],
            phone_number=data['phone_number'],
            address=data['address'],
            pin_code=data['pin_code'],
            role=data.get('role', 'user'),
            created_at=datetime.utcnow()
        )

        db.session.add(user)
        db.session.commit()

        return jsonify(ApiResponse.success(message='User registered successfully').to_dict()), ApiResponse.STATUS_SUCCESS

    except Exception as e:
        db.session.rollback()
        return jsonify(ApiResponse.error(f'Registration error: {str(e)}', ApiResponse.STATUS_SERVER_ERROR).to_dict()), ApiResponse.STATUS_SERVER_ERROR
    
@app.route('/api/login', methods=['POST'])
def login():
    if not request.is_json:
        return jsonify(ApiResponse.error('Expected JSON', ApiResponse.STATUS_BAD_REQUEST).to_dict()), ApiResponse.STATUS_BAD_REQUEST

    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify(ApiResponse.error('Username and password are required', ApiResponse.STATUS_BAD_REQUEST).to_dict()), ApiResponse.STATUS_BAD_REQUEST

    user = User.query.filter_by(username=username).first()

    if not user or not check_password_hash(user.password, password):
        return jsonify(ApiResponse.unauthorized('Invalid username or password').to_dict()), ApiResponse.STATUS_UNAUTHORIZED

    access_token = create_access_token(identity=user)

    return jsonify(
        ApiResponse.success(
            data={
                'token': access_token,
                'user': {
                    'username': user.username,
                    'role': user.role
                }
            },
            message='Login successful'
        ).to_dict()
    ), ApiResponse.STATUS_SUCCESS

@app.route('/api/logout', methods=['POST'])
def logout():
    return jsonify(ApiResponse.success(message='Successfully logged out').to_dict()), ApiResponse.STATUS_SUCCESS


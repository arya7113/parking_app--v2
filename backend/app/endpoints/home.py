from flask import current_app as app, jsonify, request, abort
from app.utils.api_response import *


@app.route('/', methods=['GET'])
def home():
    return jsonify({
        'message': 'Welcome to the ParkEasy'
    }), ApiResponse.STATUS_SUCCESS
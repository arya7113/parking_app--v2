from flask import current_app as app, jsonify
from app.utils.api_response import *


@app.route('/api', methods=['GET'])
@app.route('/api/health', methods=['GET'])
def home():
    return jsonify({
        'message': 'Welcome to the ParkEasy API'
    }), ApiResponse.STATUS_SUCCESS

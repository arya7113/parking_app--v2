from flask import current_app as app, jsonify, request, abort
from app.models.model import *
from app.utils.api_response import ApiResponse
from app.dal.access import *

@app.route('/api/admin/dashboard', methods=['POST'])
@role_required('admin')
def admin_dashboard():
    return jsonify(ApiResponse.success(message='Admin dashboard').to_dict()), ApiResponse.STATUS_SUCCESS
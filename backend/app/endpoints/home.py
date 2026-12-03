from flask import current_app as app, jsonify
from app.models.model import Parking_Lots
from app.utils.api_response import *
from app.utils.cacheInit import cache


@app.route('/api', methods=['GET'])
@app.route('/api/health', methods=['GET'])
def home():
    return jsonify({
        'message': 'Welcome to the ParkEasy API'
    }), ApiResponse.STATUS_SUCCESS


@app.route('/api/public/lots', methods=['GET'])
@cache.cached(timeout=60)
def public_lots():
    """Read-only lot occupancy for the landing page. No user data."""
    lots = Parking_Lots.query.filter_by(is_active=True).order_by(Parking_Lots.id).all()
    data = [{
        'id': lot.id,
        'location_name': lot.location_name,
        'address': lot.address,
        'total_spots': lot.total_spots,
        'available_spots': lot.available_spots,
        'price_per_hour': lot.price_per_hour,
        'spots': [spot.status for spot in sorted(lot.spots, key=lambda sp: sp.id)],
    } for lot in lots]
    return jsonify(ApiResponse.success(data=data).to_dict()), ApiResponse.STATUS_SUCCESS

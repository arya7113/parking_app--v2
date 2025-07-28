from datetime import datetime
from flask import current_app as app, jsonify, request, abort
from flask_jwt_extended import get_jwt_identity
from app.models.model import *
from app.utils.api_response import ApiResponse
from app.dal.access import *
from app.utils.cacheInit import *

@app.route('/api/user/get_lots', methods=['GET'])
@role_required('user')
@cache.cached(timeout=300)
def get_lots():
    lots = Parking_Lots.query.filter_by(is_active=True).all()
    data = [{
        'id': lot.id,
        'location_name': lot.location_name,
        'address': lot.address,
        'pin_code': lot.pin_code,
        'total_spots': lot.total_spots,
        'available_spots': lot.available_spots,
        'price_per_hour': lot.price_per_hour,
        'is_active': lot.is_active
    } for lot in lots]
    return jsonify(ApiResponse.success(data=data).to_dict()), ApiResponse.STATUS_SUCCESS


@app.route('/api/user/reservation', methods=['GET'])
@role_required('user')
@cache.cached(timeout=300)
def user_reservation():
    username= get_jwt_identity()
    user_id = User.query.filter_by(username=username).first().id
    reservation = (Reservation.query
                    .filter_by(user_id=user_id)
                    .order_by(Reservation.parking_in_time.desc())
                    .all())
    data = []
    for r in reservation:
        spot = r.spot
        lot = spot.parking_lot if spot else None
        data.append({
            'id': r.id,
            'vehicle_number': r.vehicle_number,
            'parking_in_time': r.parking_in_time.isoformat() if r.parking_in_time else None,
            'parking_out_time': r.parking_out_time.isoformat() if r.parking_out_time else None,
            'total_amount': r.total_amount,
            'status': r.status,
            'spot_number': spot.spot_number if spot else None,
            'lot_id': lot.id if lot else None,
            'lot_location': lot.location_name if lot else None
        })
    return jsonify(ApiResponse.success(data=data).to_dict()), ApiResponse.STATUS_SUCCESS


@app.route('/api/user/book_spot/<int:lot_id>', methods=['POST'])
@role_required('user')
def book_spot(lot_id):
    data = request.get_json()

    username = get_jwt_identity()
    user_id = User.query.filter_by(username=username).first().id

    vehicle_number = data.get('vehicle_number')
    if not vehicle_number:
        return jsonify(ApiResponse.error('Vehicle number is required', ApiResponse.STATUS_BAD_REQUEST).to_dict()), ApiResponse.STATUS_BAD_REQUEST

    lot = Parking_Lots.query.get_or_404(lot_id)
    spot = Parking_Spot.query.filter_by(lot_id=lot_id, status='available').first()

    if not spot:
        return jsonify(ApiResponse.error('No available spots', ApiResponse.STATUS_CONFLICT).to_dict()), ApiResponse.STATUS_CONFLICT

    reservation = Reservation(user_id=user_id,
                              spot_id=spot.id,
                              vehicle_number=vehicle_number,
                              parking_in_time=datetime.now(),
                              parking_out_time=None,
                              total_amount=0.0,
                              status='active'
                            )
    data = {"id": reservation.id,
    "user_id": reservation.user_id,
    "spot_id": reservation.spot_id,
    "vehicle_number": reservation.vehicle_number,
    "parking_in_time": reservation.parking_in_time.isoformat(),
    "status": reservation.status}


    spot.status = 'occupied'
    lot.available_spots -= 1

    db.session.add_all([reservation, spot, lot])
    db.session.commit()
    cache.clear()
    return jsonify(ApiResponse.success(data=data).to_dict()), ApiResponse.STATUS_SUCCESS

@app.route('/api/user/get_spots/<int:lot_id>', methods=['GET'])
@role_required('user')
@cache.cached(timeout=300)
def get_spots(lot_id):
    lot = Parking_Lots.query.get_or_404(lot_id)
    data = [{
        'id': spot.id,
        'spot_number': spot.spot_number,
        'status': spot.status
    } for spot in lot.spots]
    return jsonify(ApiResponse.success(data=data).to_dict()), ApiResponse.STATUS_SUCCESS

@app.route('/api/user/release_spot/<int:reservation_id>', methods=['GET'])
@role_required('user')
@cache.cached(timeout=300)
def get_release_spot_info(reservation_id):
    reservation = Reservation.query.get_or_404(reservation_id)

    if reservation.status == 'completed':
        return jsonify(ApiResponse.error('Spot already released', ApiResponse.STATUS_CONFLICT).to_dict()), ApiResponse.STATUS_CONFLICT
    
    reservation.parking_out_time = datetime.now()
    duration = (reservation.parking_out_time - reservation.parking_in_time).total_seconds() / 3600
    total_amount = round(duration * reservation.spot.parking_lot.price_per_hour, 2)

    data = {
        'spot_id': reservation.spot_id,
        'vehicle_number': reservation.vehicle_number,
        'parking_in_time': reservation.parking_in_time.strftime('%Y-%m-%d %H:%M:%S'),
        'parking_out_time': reservation.parking_out_time.strftime('%Y-%m-%d %H:%M:%S'),
        'total_amount': f"{total_amount:.2f}"
        
    }
    return jsonify(ApiResponse.success(data=data).to_dict()), ApiResponse.STATUS_SUCCESS


@app.route('/api/user/release_spot/<int:reservation_id>', methods=['POST'])
@role_required('user')
def confirm_release_spot(reservation_id):
    reservation = Reservation.query.get_or_404(reservation_id)

    if reservation.status == 'completed':
        return jsonify(ApiResponse.error('Spot already released', ApiResponse.STATUS_CONFLICT).to_dict()), ApiResponse.STATUS_CONFLICT
    
    reservation.status = 'completed'
    reservation.parking_out_time = datetime.now()
    duration = (reservation.parking_out_time - reservation.parking_in_time).total_seconds() / 3600
    reservation.total_amount = round(duration * reservation.spot.parking_lot.price_per_hour, 2)

    if reservation.spot:
        reservation.spot.status = 'available'
        lot = reservation.spot.parking_lot
        lot.available_spots += 1

    db.session.commit()
    cache.clear()
    return jsonify(ApiResponse.success(message="Spot released successfully!").to_dict()), ApiResponse.STATUS_SUCCESS    
    

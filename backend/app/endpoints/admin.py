from flask import current_app as app, jsonify, request, abort
from app.models.model import *
from app.utils.api_response import ApiResponse
from app.dal.access import *

@app.route('/api/admin/create_lot', methods=['POST'])
@role_required('admin')
def create_lot():
    if not request.is_json:
        return jsonify(ApiResponse.error('Request must be JSON', ApiResponse.STATUS_BAD_REQUEST).to_dict()), ApiResponse.STATUS_BAD_REQUEST
    
    data = request.get_json()
    location_name = data.get('location_name')
    address = data.get('address')
    pin_code = data.get('pin_code')
    total_spots = data.get('total_spots')
    price_per_hour = data.get('price_per_hour')

    if not all([location_name, address, pin_code, total_spots, price_per_hour]):
        return jsonify(ApiResponse.error('Missing required fields', ApiResponse.STATUS_BAD_REQUEST).to_dict()), ApiResponse.STATUS_BAD_REQUEST
    
    if Parking_Lots.query.filter_by(location_name=location_name).first():
        return jsonify(ApiResponse.error('Parking lot with this location name already exists', ApiResponse.STATUS_CONFLICT).to_dict()), ApiResponse.STATUS_CONFLICT
    
    try:
        new_lot = Parking_Lots(
            location_name=location_name,
            address=address,
            pin_code=pin_code,
            total_spots=total_spots,
            available_spots=total_spots,  # Initially all spots are available
            price_per_hour=price_per_hour
        )
        
        db.session.add(new_lot)
        db.session.commit()

        for i in range(1, total_spots + 1):
            spot = Parking_Spot(
                lot_id=new_lot.id,
                spot_number=f"{location_name[:3].upper()}-{i}",
                status='available'
            )
            db.session.add(spot)

        db.session.commit()

        return jsonify(ApiResponse.success(message='Parking lot created successfully').to_dict()), ApiResponse.STATUS_SUCCESS
    except Exception as e:
        db.session.rollback()
        return jsonify(ApiResponse.error(f'Error creating parking lot: {str(e)}', ApiResponse.STATUS_INTERNAL_ERROR).to_dict()), ApiResponse.STATUS_INTERNAL_ERROR
    

@app.route('/api/admin/lots', methods=['GET'])
@role_required('admin')
def get_all_lots():
    lots = Parking_Lots.query.all()
    result = []
    for lot in lots:
        occupied = sum(1 for spot in lot.spots if spot.status == 'occupied')
        result.append({
            'id': lot.id,
            'location_name': lot.location_name,
            'address': lot.address,
            'pin_code': lot.pin_code,
            'total_spots': lot.total_spots,
            'available_spots': lot.available_spots,
            'price_per_hour': lot.price_per_hour,
            'occupied_spots': occupied,
            'spots': [
                {
                    'id': spot.id,
                    'spot_number': spot.spot_number,
                    'status': spot.status
                } for spot in lot.spots
            ]
        })
    return jsonify({'success': True, 'data': result})


@app.route('/api/admin/edit_lot/<int:lot_id>', methods=['PUT'])
@role_required('admin')
def edit_lot(lot_id):
    lot = Parking_Lots.query.get_or_404(lot_id)
    data = request.get_json()
    
    try:
        old_total_spots = lot.total_spots
        new_total_spots = int(data['total_spots'])

        # Update basic fields
        lot.location_name = data['location_name']
        lot.address = data['address']
        lot.pin_code = data['pin_code']
        lot.total_spots = new_total_spots
        lot.price_per_hour = float(data['price_per_hour'])
        lot.is_active = data.get('is_active', True)

        if new_total_spots < old_total_spots:
            occupied_count = Parking_Spot.query.filter_by(lot_id=lot.id, status='occupied').count()
            if occupied_count > new_total_spots:
                return jsonify(ApiResponse.error("Cannot reduce total spots below number of occupied spots.").to_dict()), ApiResponse.STATUS_CONFLICT

            # Remove excess available spots
            excess = old_total_spots - new_total_spots
            available_spots = (
                Parking_Spot.query
                .filter_by(lot_id=lot.id, status='available')
                .order_by(Parking_Spot.spot_number.desc())
                .limit(excess)
                .all()
            )
            for spot in available_spots:
                db.session.delete(spot)
        elif new_total_spots > old_total_spots:
            # Add new spots
            current_spot_count = Parking_Spot.query.filter_by(lot_id=lot.id).count()
            for i in range(current_spot_count + 1, new_total_spots + 1):
                new_spot = Parking_Spot(
                    lot_id=lot.id,
                    spot_number=str(i),
                    status='available'
                )
                db.session.add(new_spot)

        # Recalculate available spots
        lot.available_spots = Parking_Spot.query.filter_by(lot_id=lot.id, status='available').count()

        db.session.commit()
        return jsonify(ApiResponse.success("Parking lot updated successfully.").to_dict()), ApiResponse.STATUS_SUCCESS

    except Exception as e:
        db.session.rollback()
        return jsonify(ApiResponse.error(f"Error while updating: {str(e)}").to_dict()), ApiResponse.STATUS_INTERNAL_ERROR
       

    
@app.route('/api/admin/get_lot/<int:lot_id>', methods=['GET'])
@role_required('admin')
def get_lot_by_id(lot_id):
    lot = Parking_Lots.query.get_or_404(lot_id)
    lot_data = {
        'id': lot.id,
        'location_name': lot.location_name,
        'address': lot.address,
        'pin_code': lot.pin_code,
        'total_spots': lot.total_spots,
        'available_spots': lot.available_spots,
        'price_per_hour': lot.price_per_hour,
        'is_active': True
    }
    return jsonify(ApiResponse.success(data={'lot': lot_data}).to_dict()), ApiResponse.STATUS_SUCCESS


@app.route('/api/admin/delete_lot/<int:lot_id>', methods=['DELETE'])
@role_required('admin')
def delete_lot(lot_id):
    lot = Parking_Lots.query.get_or_404(lot_id)
    occupied_spots = Parking_Spot.query.filter_by(lot_id=lot_id, status='occupied').count()
    if occupied_spots > 0:
        return jsonify(ApiResponse.error('Cannot delete lot with occupied spots', ApiResponse.STATUS_CONFLICT).to_dict()), ApiResponse.STATUS_CONFLICT
    
    Parking_Spot.query.filter_by(lot_id=lot_id).delete()
    db.session.delete(lot)
    db.session.commit()
    
    return jsonify(ApiResponse.success(message='Parking lot deleted successfully').to_dict()), ApiResponse.STATUS_SUCCESS


@app.route('/api/admin/view_spot/<int:spot_id>', methods=['GET'])
@role_required('admin')
def view_spot(spot_id):
    spot = Parking_Spot.query.get_or_404(spot_id)
    result = {
        'id': spot.id,
        'spot_number': spot.spot_number,
        'status': spot.status
    }

    if spot.status == 'occupied':
        reservation = Reservation.query.filter_by(spot_id=spot_id, status='active').first()
        
        if reservation:
            result['reservation'] = {
                'user_id': reservation.user_id,
                'vehicle_number': reservation.vehicle_number,
                'parking_in_time': reservation.parking_in_time.isoformat(),
                'parking_out_time': reservation.parking_out_time.isoformat() if reservation.parking_out_time else None,
                'total_amount': reservation.total_amount
            }

    return jsonify(ApiResponse.success(data=result).to_dict()), ApiResponse.STATUS_SUCCESS

@app.route('/api/admin/delete_spot/<int:spot_id>', methods=['DELETE'])
@role_required('admin')
def delete_spot(spot_id):
    spot = Parking_Spot.query.get_or_404(spot_id)
    if spot.status == 'available':
        reservations = Reservation.query.filter_by(spot_id=spot.id).all()
        for r in reservations:
            r.spot_id = None 

        lot = Parking_Lots.query.get(spot.lot_id)
        
        if lot.total_spots > 0:
            lot.total_spots -= 1
            lot.available_spots -= 1

        db.session.delete(spot)
        db.session.commit()
        return jsonify(ApiResponse.success(message='Spot deleted successfully').to_dict()), ApiResponse.STATUS_SUCCESS
    
    else:
        return jsonify(ApiResponse.error('Cannot delete occupied spot', ApiResponse.STATUS_CONFLICT).to_dict()), ApiResponse.STATUS_CONFLICT

@app.route('/api/admin/get_users', methods=['GET'])
@role_required('admin')
def get_users():
    users = User.query.filter_by(role='user').all()
    data = []

    for user in users:
        # Get current active reservation (if any)
        reservation = Reservation.query.filter_by(user_id=user.id, status='active').first()
        current_spots = []
        
        if reservation and reservation.spot:
            spot = reservation.spot
            current_spots.append(f"Lot ID:{spot.lot_id};Spot ID:{spot.id}")  # or use something more user-friendly like location name + spot id

        data.append({
            'id': user.id,
            'username': user.username,
            'email': user.email,
            'address': user.address,
            'pin_code': user.pin_code,
            'spots': current_spots
        })

    return jsonify(ApiResponse.success(data=data).to_dict()), ApiResponse.STATUS_SUCCESS

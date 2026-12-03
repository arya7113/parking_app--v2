import base64
import io
from flask import current_app as app, jsonify, request, abort
from matplotlib import pyplot as plt
from app.models.model import *
from app.utils.api_response import ApiResponse
from app.dal.access import *
from app.utils.cacheInit import *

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
    try:
        total_spots = int(total_spots)
        price_per_hour = float(price_per_hour)
    except (TypeError, ValueError):
        return jsonify(ApiResponse.error('Total spots and price must be numbers', ApiResponse.STATUS_BAD_REQUEST).to_dict()), ApiResponse.STATUS_BAD_REQUEST
    if total_spots <= 0 or price_per_hour < 0:
        return jsonify(ApiResponse.error('Total spots must be positive and price non-negative', ApiResponse.STATUS_BAD_REQUEST).to_dict()), ApiResponse.STATUS_BAD_REQUEST
    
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
        db.session.flush()

        for i in range(1, total_spots + 1):
            spot = Parking_Spot(
                lot_id=new_lot.id,
                spot_number=f"{location_name[:3].upper()}-{i}",
                status='available'
            )
            db.session.add(spot)

        db.session.commit()
        cache.clear()

        return jsonify(ApiResponse.success(message='Parking lot created successfully').to_dict()), ApiResponse.STATUS_SUCCESS
    except Exception as e:
        db.session.rollback()
        return jsonify(ApiResponse.error(f'Error creating parking lot: {str(e)}', ApiResponse.STATUS_INTERNAL_ERROR).to_dict()), ApiResponse.STATUS_INTERNAL_ERROR
    

@app.route('/api/admin/lots', methods=['GET'])
@role_required('admin')
@cache.cached(timeout=300)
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
        if new_total_spots <= 0:
            return jsonify(ApiResponse.error("Total spots must be positive.", ApiResponse.STATUS_BAD_REQUEST).to_dict()), ApiResponse.STATUS_BAD_REQUEST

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
                db.session.rollback()
                return jsonify(ApiResponse.error("Cannot reduce total spots below number of occupied spots.", ApiResponse.STATUS_CONFLICT).to_dict()), ApiResponse.STATUS_CONFLICT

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
            # Add new spots, numbered after the highest existing one
            existing = {s.spot_number for s in Parking_Spot.query.filter_by(lot_id=lot.id).all()}
            prefix = lot.location_name[:3].upper()
            n = 1
            for _ in range(new_total_spots - len(existing)):
                while f"{prefix}-{n}" in existing:
                    n += 1
                existing.add(f"{prefix}-{n}")
                new_spot = Parking_Spot(
                    lot_id=lot.id,
                    spot_number=f"{prefix}-{n}",
                    status='available'
                )
                db.session.add(new_spot)

        # Recalculate available spots
        lot.available_spots = Parking_Spot.query.filter_by(lot_id=lot.id, status='available').count()

        db.session.commit()
        cache.clear()
        return jsonify(ApiResponse.success(message="Parking lot updated successfully.").to_dict()), ApiResponse.STATUS_SUCCESS

    except Exception as e:
        db.session.rollback()
        return jsonify(ApiResponse.error(f"Error while updating: {str(e)}", ApiResponse.STATUS_INTERNAL_ERROR).to_dict()), ApiResponse.STATUS_INTERNAL_ERROR
       

    
@app.route('/api/admin/get_lot/<int:lot_id>', methods=['GET'])
@role_required('admin')
@cache.cached(timeout=300)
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
        'is_active': lot.is_active
    }
    return jsonify(ApiResponse.success(data={'lot': lot_data}).to_dict()), ApiResponse.STATUS_SUCCESS


@app.route('/api/admin/delete_lot/<int:lot_id>', methods=['DELETE'])
@role_required('admin')
def delete_lot(lot_id):
    lot = Parking_Lots.query.get_or_404(lot_id)
    occupied_spots = Parking_Spot.query.filter_by(lot_id=lot_id, status='occupied').count()
    if occupied_spots > 0:
        return jsonify(ApiResponse.error('Cannot delete lot with occupied spots', ApiResponse.STATUS_CONFLICT).to_dict()), ApiResponse.STATUS_CONFLICT
    
    spot_ids = [s.id for s in Parking_Spot.query.filter_by(lot_id=lot_id).all()]
    if spot_ids:
        # Keep the history but detach it from the spots being removed.
        Reservation.query.filter(Reservation.spot_id.in_(spot_ids)).update({Reservation.spot_id: None}, synchronize_session=False)
    Parking_Spot.query.filter_by(lot_id=lot_id).delete()
    db.session.delete(lot)
    db.session.commit()
    cache.clear()
    
    return jsonify(ApiResponse.success(message='Parking lot deleted successfully').to_dict()), ApiResponse.STATUS_SUCCESS


@app.route('/api/admin/view_spot/<int:spot_id>', methods=['GET'])
@role_required('admin')
@cache.cached(timeout=300)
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
        cache.clear()
        return jsonify(ApiResponse.success(message='Spot deleted successfully').to_dict()), ApiResponse.STATUS_SUCCESS
    
    else:
        return jsonify(ApiResponse.error('Cannot delete occupied spot', ApiResponse.STATUS_CONFLICT).to_dict()), ApiResponse.STATUS_CONFLICT

@app.route('/api/admin/get_users', methods=['GET'])
@role_required('admin')
@cache.cached(timeout=300)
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


@app.route('/api/admin/summary', methods=['GET'])
@role_required('admin')
@cache.cached(timeout=300)
def api_admin_summary():
    available = Parking_Spot.query.filter_by(status='available').count()
    occupied = Parking_Spot.query.filter_by(status='occupied').count()
    total = available + occupied

    bar_chart = None
    if total > 0:
        fig1, ax1 = plt.subplots()
        ax1.bar(['Available', 'Occupied'], [available, occupied], color=['green', 'red'])
        ax1.set_ylabel('Spots')
        io_bar = io.BytesIO()
        plt.savefig(io_bar, format='png')
        io_bar.seek(0)
        bar_chart = base64.b64encode(io_bar.read()).decode('utf8')
        plt.close(fig1)

    # Pie chart
    lots = Parking_Lots.query.all()
    revenue_data = {}
    for lot in lots:
        reservations = Reservation.query.join(Parking_Spot).filter(
            Parking_Spot.lot_id == lot.id,
            Reservation.status == 'completed'
        ).all()
        total_amount = sum(r.total_amount for r in reservations)
        if total_amount > 0:
            revenue_data[lot.location_name] = total_amount

    pie_chart = None
    if revenue_data:
        fig2, ax2 = plt.subplots()
        ax2.pie(revenue_data.values(), labels=revenue_data.keys(), autopct='%1.1f%%', startangle=90)
        ax2.axis('equal')
        io_pie = io.BytesIO()
        plt.savefig(io_pie, format='png')
        io_pie.seek(0)
        pie_chart = base64.b64encode(io_pie.read()).decode('utf8')
        plt.close(fig2)

    return jsonify({
        'success': True,
        'data': {
            'available': available,
            'occupied': occupied,
            'bar_chart': bar_chart,
            'pie_chart': pie_chart
        }
    })


@app.route('/api/admin/parking_records', methods=['GET'])
@role_required('admin')
@cache.cached(timeout=300)
def all_parking_records():
    reservations = Reservation.query.order_by(Reservation.parking_in_time.desc()).all()
    data = []

    for res in reservations:
        spot_number = 'Deleted Spot'
        lot_name = 'Deleted Lot'

        # Try to get the spot from the spot_id
        if res.spot_id:
            spot = Parking_Spot.query.get(res.spot_id)
            if spot:
                spot_number = spot.spot_number
                if spot.parking_lot:
                    lot_name = spot.parking_lot.location_name

        data.append({
            'id': res.id,
            'username': res.user.username if res.user else 'Unknown User',
            'vehicle_number': res.vehicle_number,
            'lot': lot_name,
            'spot_number': spot_number,
            'check_in': res.parking_in_time.strftime('%Y-%m-%d %H:%M'),
            'check_out': res.parking_out_time.strftime('%Y-%m-%d %H:%M') if res.parking_out_time else 'Ongoing',
            'amount': f"₹{res.total_amount:.2f}" if res.total_amount is not None else 'N/A'
        })

    return jsonify(ApiResponse.success(data=data).to_dict()), ApiResponse.STATUS_SUCCESS

#================================================CSV EXPORT=================================================
from app.endpoints.jobs.tasks import generate_csv
from celery.result import AsyncResult
from flask import send_file

@app.route('/api/admin/getUserInit', methods=['GET'])
@role_required('admin')
def get_user_init():
    task = generate_csv.delay()
    return jsonify({
        'taskId': task.id
    }), 202

@app.route('/api/admin/downloadUsers', methods=['GET'])
@role_required('admin')
def download_users_export():
    from app.endpoints.jobs.tasks import csv_folder_path, CSV_FILENAME
    import os
    if app.extensions['celery'].conf.task_always_eager:
        # No broker: the task already ran inline in getUserInit.
        filepath = os.path.join(csv_folder_path, CSV_FILENAME)
        if os.path.isfile(filepath):
            return send_file(filepath, as_attachment=True, download_name='users.csv')
        return jsonify({'error': 'File not found'}), 404

    task = AsyncResult(request.args.get('taskId'))
    if not task.ready():
        return jsonify({'status': 'pending'}), 202
    if task.successful() and task.result:
        return send_file(task.result, as_attachment=True, download_name='users.csv')
    return jsonify({'error': 'Export failed'}), 500


# ================================================JOB TASKS=================================================

#======================================= EOD
from .jobs.mailConfig import send_message
from celery import shared_task
from sqlalchemy import func, and_
from collections import Counter

@shared_task(ignore_result=False, bind=True)
def daily_reminder(self, *args, **kwargs):
    try:
        available_lots = (
            Parking_Lots.query
            .filter(
                Parking_Lots.available_spots > 0,
                Parking_Lots.is_active == True
            )
            .all()
        )
        if not available_lots:
            return {
                'success': True,
                'data': [],
                'message': 'No available parking spots found'
            }

        total_available_spots = sum(lot.available_spots for lot in available_lots)

        users_with_reservations = db.session.query(Reservation.user_id).distinct().subquery()

        users_without_reservations = (
            User.query
            .filter(User.role == 'user')
            .filter(~User.id.in_(users_with_reservations))
            .all()
        )

        users_data = []
        subject = "Daily Parking Reminder - Available Spots!"

        for user in users_without_reservations:
            data = {
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'name': user.name,
                'phone_number': user.phone_number,
                'address': user.address,
                'pin_code': user.pin_code
            }

            email_address = f'{name_to_email(user.name)}@parkeasy.com'
            content_body = f"""Hello {user.name}, this is your daily reminder to make a reservation.
            Current Available Parking:
            - Total Available Spots: {total_available_spots}
            - Number of Active Lots: {len(available_lots)}

            Available Locations:
            """

            for lot in available_lots:
                content_body += f"• {lot.location_name} ({lot.address}): {lot.available_spots} spots available at ₹{lot.price_per_hour}/hour\n"

            content_body += "\nBook your spot today to secure your parking!"

            send_message(
                to=email_address,
                subject=subject,
                content_body=content_body
            )
            users_data.append(data)

        return  None
    except Exception as e:
        return {
            'success': False,
            'error': f'Error getting users: {str(e)}',
            'data': []
        }

# ==================================================Monthly Performance Report======================================================================
@shared_task(ignore_result=False, bind=True)
def monthly_performance_report(self, subject):
    try:
        from datetime import datetime
        from collections import Counter

        now = datetime.now()
        month = now.month
        year = now.year

        users = User.query.filter(User.role == 'user').all()
        reports = []

        for user in users:
            # Get user's monthly reservations
            reservations = Reservation.query.filter(
                Reservation.user_id == user.id,
                db.extract('month', Reservation.parking_in_time) == month,
                db.extract('year', Reservation.parking_in_time) == year
            ).all()

            total_spots_booked = len(reservations)
            total_amount_spent = sum(res.total_amount for res in reservations) if reservations else 0.0

            # Calculate most used parking lot if any
            lot_usage = Counter()
            for res in reservations:
                if res.spot and res.spot.parking_lot:
                    lot_usage[res.spot.parking_lot.location_name] += 1

            most_used_lot = lot_usage.most_common(1)[0][0] if lot_usage else 'N/A'

            user_report = {
                'user_id': user.id,
                'username': user.username,
                'total_spots_booked': total_spots_booked,
                'total_amount_spent': round(total_amount_spent, 2),
                'most_used_parking_lot': most_used_lot
            }
            content_body = f"""
            <html>
            <body>
            <h2>Monthly Performance Report</h2>

            <p>Dear {user.name},</p>

            <p>Here's your monthly performance report:</p>
            <ul>
                <li>Total Spots Booked: {total_spots_booked}</li>
                <li>Total Amount Spent: ₹{round(total_amount_spent, 2)}</li>
                <li>Most Used Parking Lot: {most_used_lot}</li>
            </ul>
            <p>Thank you for using our service!</p>
            </body>
            </html>
            """

            email_address = f'{name_to_email(user.name)}@parkeasy.com'
            send_message(
                to=email_address,
                subject=subject,
                content_body=content_body
            )
            reports.append(user_report)

        return None

    except Exception as e:
        return {
            'success': False,
            'message': str(e)
        }

import re

def name_to_email(name):
    if not name:
        return ""
    return re.sub(r'[^a-z0-9]+', '.', name.lower().strip()).strip('.')
#=========================================================================


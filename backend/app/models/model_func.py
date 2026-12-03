import os
from app.models.model import *
from datetime import datetime


def create_Admin():
    user_instance = User(
        username='admin',
        email='admin@parkeasy.com',
        password=generate_password_hash(os.environ.get('ADMIN_PASSWORD', 'admin123')),
        name='Admin',
        phone_number=1234567890,
        address='Admin Address',
        pin_code='123456',
        role='admin',
        created_at=datetime.now()
    )
    db.session.add(user_instance)
    db.session.commit()


DEMO_LOTS = [
    ('City Center', '12 MG Road', '560001', 8, 40.0),
    ('Tech Park', '45 Outer Ring Road', '560103', 12, 30.0),
    ('Airport', 'Terminal 1 Arrivals', '560300', 6, 80.0),
]


def seed_demo_data():
    """Create a demo user and a few parking lots so a fresh deploy is usable."""
    if not User.query.filter_by(username='demo').first():
        db.session.add(User(
            username='demo',
            email='demo@parkeasy.com',
            password=generate_password_hash('demo123'),
            name='Demo User',
            phone_number=9876543210,
            address='Demo Address',
            pin_code='560001',
            role='user',
            created_at=datetime.now()
        ))

    if Parking_Lots.query.count() == 0:
        for name, address, pin, spots, price in DEMO_LOTS:
            lot = Parking_Lots(location_name=name, address=address, pin_code=pin,
                               total_spots=spots, available_spots=spots, price_per_hour=price)
            db.session.add(lot)
            db.session.flush()
            for i in range(1, spots + 1):
                db.session.add(Parking_Spot(lot_id=lot.id, spot_number=f"{name[:3].upper()}-{i}",
                                            status='available'))
    db.session.commit()

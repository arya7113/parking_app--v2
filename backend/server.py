from flask import Flask
from app.models.model import *
from app.dal.access import jwt
from app.models.model_func import create_Admin
from app.config import LocalDevlopmentConfig
from flask_cors import CORS
from app.utils.cacheInit import *
from app.endpoints.jobs.celeryInit import celery_init_app


app = None

def create_app():
    app = Flask(__name__)
    app.debug = True
    app.config.from_object(LocalDevlopmentConfig)
    db.init_app(app)
    jwt.init_app(app)
    CORS(app)
    cache.init_app(app)
    app.app_context().push()
    return app


app = create_app()
celery_app = celery_init_app(app)

def initialize_db():
    with app.app_context():
        db.create_all()
    db.session.commit()

from celery.schedules import crontab
@celery_app.on_after_configure.connect
def celery_periodic_tasks(sender, **kwargs):
    print("Setting up periodic tasks...")
    sender.add_periodic_task(
        crontab(hour=19, minute=52),
        daily_reminder.s('Daily Reminder Email')
    )

    sender.add_periodic_task(
        crontab(hour=19, minute=52,  day_of_month=28),
        monthly_performance_report.s('Monthly Usage Report')
    )


from app.endpoints.home import *
from app.endpoints.auth import *
from app.endpoints.admin import *
from app.endpoints.user import *    


if __name__ == '__main__':
    initialize_db()
    admin_exists = User.query.filter_by(role='admin').first()
    if not admin_exists:
        try:
            create_Admin()
            print("Admin created successfully!")
        except Exception as e:
            print(f"Error creating admin: {e}")
    app.run()
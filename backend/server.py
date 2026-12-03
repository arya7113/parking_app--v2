import os

import matplotlib
matplotlib.use('Agg')  # headless backend: charts are rendered server-side to PNG

from flask import Flask, jsonify, send_from_directory
from app.models.model import *
from app.dal.access import jwt
from app.models.model_func import create_Admin, seed_demo_data
from app.config import Config
from flask_cors import CORS
from app.utils.cacheInit import *
from app.endpoints.jobs.celeryInit import celery_init_app

# Built Vue app (frontend/dist). Served by Flask in production so the whole
# app runs as a single web service.
FRONTEND_DIST = os.environ.get(
    'FRONTEND_DIST',
    os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'frontend', 'dist'),
)


def create_app():
    app = Flask(__name__, static_folder=None)
    app.config.from_object(Config)
    db.init_app(app)
    jwt.init_app(app)
    CORS(app, resources={r"/api/*": {"origins": app.config['CORS_ORIGINS'].split(',')}})
    cache.init_app(app)
    app.app_context().push()
    return app


app = create_app()
celery_app = celery_init_app(app)


def initialize_db():
    with app.app_context():
        db.create_all()
        if not User.query.filter_by(role='admin').first():
            create_Admin()
            print("Admin created successfully!")
        if app.config['SEED_DEMO_DATA']:
            seed_demo_data()
        # Don't hand open DB connections to forked gunicorn workers.
        db.session.remove()
        db.engine.dispose()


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


@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def serve_frontend(path):
    # Anything that isn't an API route is handled by the Vue SPA.
    if path.startswith('api/'):
        return jsonify({'success': False, 'message': 'Not found'}), 404
    if not os.path.isdir(FRONTEND_DIST):
        return jsonify({'message': 'Welcome to the ParkEasy API'}), 200
    if path and os.path.isfile(os.path.join(FRONTEND_DIST, path)):
        return send_from_directory(FRONTEND_DIST, path)
    return send_from_directory(FRONTEND_DIST, 'index.html')


initialize_db()

if __name__ == '__main__':
    app.run(debug=app.config['DEBUG'])

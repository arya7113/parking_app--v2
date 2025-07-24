from flask import Flask
from app.models.model import *
from app.dal.access import jwt
from app.models.model_func import create_Admin
from app.config import LocalDevlopmentConfig
from flask_cors import CORS


app = None

def create_app():
    app = Flask(__name__)
    app.debug = True
    app.config.from_object(LocalDevlopmentConfig)
    db.init_app(app)
    jwt.init_app(app)
    CORS(app)
    app.app_context().push()
    return app


app = create_app()

def initialize_db():
    with app.app_context():
        db.create_all()
    db.session.commit()


from app.endpoints.home import *
from app.endpoints.auth import *
from app.endpoints.admin import *
# from app.endpoints.user import *    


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
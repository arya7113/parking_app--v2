# default config
class Config():
    DEBUG = False
    SQLALCHEMY_TRACK_MODIFICATIONS = False

# local development config
class LocalDevlopmentConfig(Config):
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///parkingapp2.sqlite3'
    JWT_SECRET_KEY = 'this-is-a-secret'  #internally uses a secret key for encoding and decoding JWT tokens
    JWT_ACCESS_TOKEN_EXPIRES = 3600  # 1 hour
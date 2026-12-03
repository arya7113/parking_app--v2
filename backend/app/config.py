import os


def _database_url():
    url = os.environ.get('DATABASE_URL', 'sqlite:///parkingapp2.sqlite3')
    # Some hosts hand out "postgres://", which SQLAlchemy no longer accepts.
    if url.startswith('postgres://'):
        url = url.replace('postgres://', 'postgresql://', 1)
    return url


# Redis is optional. When REDIS_URL is unset the app falls back to an
# in-memory cache and runs Celery tasks inline, so it works on a single
# free-tier web service without a Redis instance or a worker process.
REDIS_URL = os.environ.get('REDIS_URL')


class Config():
    DEBUG = os.environ.get('FLASK_DEBUG', '0') == '1'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_DATABASE_URI = _database_url()
    JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY', 'dev-only-insecure-secret-change-me')
    JWT_ACCESS_TOKEN_EXPIRES = 3600  # 1 hour
    CACHE_DEFAULT_TIMEOUT = 300
    if REDIS_URL:
        CACHE_TYPE = 'RedisCache'
        CACHE_REDIS_URL = REDIS_URL.rstrip('/') + '/3'
    else:
        # File-based so all gunicorn workers share it (and cache.clear() hits every worker).
        CACHE_TYPE = 'FileSystemCache'
        CACHE_DIR = os.environ.get('CACHE_DIR', '/tmp/parkeasy-cache')
    # Comma-separated list of allowed origins for the API; "*" in dev.
    CORS_ORIGINS = os.environ.get('CORS_ORIGINS', '*')
    SEED_DEMO_DATA = os.environ.get('SEED_DEMO_DATA', '1') == '1'


# Kept for backwards compatibility with the old import name.
LocalDevlopmentConfig = Config

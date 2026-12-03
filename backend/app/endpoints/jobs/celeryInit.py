from celery import Celery, Task
from flask import Flask
from app.config import REDIS_URL


class CeleryConfig():
    timezone = 'Asia/Kolkata'
    broker_connection_retry_on_startup = True
    if REDIS_URL:
        broker_url = REDIS_URL.rstrip('/') + '/1'
        result_backend = REDIS_URL.rstrip('/') + '/2'
    else:
        # No broker available: run tasks synchronously inside the web process.
        task_always_eager = True
        task_store_eager_result = False


def celery_init_app(app: Flask) -> Celery:
    class FlaskTask(Task):
        def __call__(self, *args: object, **kwargs: object) -> object:
            with app.app_context():
                return self.run(*args, **kwargs)
    celery_app = Celery(app.name, task_cls=FlaskTask)
    celery_app.config_from_object(CeleryConfig)
    celery_app.set_default()
    app.extensions["celery"] = celery_app
    return celery_app

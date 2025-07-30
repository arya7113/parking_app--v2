#!/bin/bash

echo "Starting Celery worker..."

cd backend || exit
source env/bin/activate
celery -A server:celery_app worker -l INFO

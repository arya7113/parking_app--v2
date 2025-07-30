#!/bin/bash

echo "Setting up backend..."

cd backend || exit
python3 -m venv env
source env/bin/activate
pip install -r requirements.txt
python3 server.py install
deactivate

echo "✅ Backend setup complete."

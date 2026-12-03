from celery import shared_task
import csv
import os

from app.models.model import *

# Resolve relative to this file so it works regardless of the working directory.
csv_folder_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'exports')
CSV_FILENAME = 'exported_users.csv'


@shared_task(ignore_result=False, bind=True)
def generate_csv(self):
    users = User.query.filter_by(role='user').all()
    os.makedirs(csv_folder_path, exist_ok=True)
    filepath = os.path.join(csv_folder_path, CSV_FILENAME)

    col_names = ['id', 'name', 'email', 'phone_number', 'address', 'pin_code', 'role']
    with open(filepath, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(col_names)
        for user in users:
            writer.writerow([
                user.id,
                user.name,
                user.email,
                user.phone_number,
                user.address,
                user.pin_code,
                user.role
            ])

    print(f"CSV file generated at: {filepath}")
    return filepath

from celery import shared_task
import csv
import os

from app.models.model import *

# Use absolute path or ensure relative path exists
csv_folder_path = os.path.abspath('app/endpoints/jobs/exports/')

@shared_task(ignore_result=False, bind=True)
def generate_csv(self):
    users = User.query.filter_by(role='user').all()
    if users:
        filename = 'exported_users.csv'
        filepath = os.path.join(csv_folder_path, filename)
        os.makedirs(os.path.dirname(filepath), exist_ok=True)

        # Define the columns to export
        col_names = ['id', 'name', 'email', 'phone_number', 'address', 'pin_code', 'role']

        try:
            with open(filepath, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.writer(csvfile)

                # Write header
                writer.writerow(col_names)

                # Write user data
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
        except Exception as e:
            print(f"Error writing CSV file: {e}")
            # Optionally, handle the error state
            return None
    else:
        # Handle case with no users
        filepath = os.path.join(csv_folder_path, filename.replace('.csv', '.txt'))
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, 'w') as file:
            file.write("No Users Found in the Database")
        return filepath


#!/bin/bash
set -e

# Wait for MariaDB
until nc -z maria_application_db 3306; do
    echo "Waiting for MariaDB..."
    sleep 2
done
echo "MariaDB is up."

# Apply database migrations
echo "Apply database migrations"
python /home/app/webapp/backend/manage.py makemigrations
python /home/app/webapp/backend/manage.py migrate

# Create superuser if it doesn't exist
if [ "$DJANGO_SUPERUSER_USERNAME" ] && [ "$DJANGO_SUPERUSER_PASSWORD" ]; then
    echo "Creating superuser if it doesn't exist"
    python /home/app/webapp/backend/manage.py createsuperuser \
        --noinput \
        --username "$DJANGO_SUPERUSER_USERNAME" \
        --email "$DJANGO_SUPERUSER_EMAIL" || true
fi

# Start server
echo "Starting server"
python /home/app/webapp/backend/manage.py runserver 0.0.0.0:8000

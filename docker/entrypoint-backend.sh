#!/usr/bin/env bash
set -euo pipefail

MAX_ATTEMPTS=30
until nc -z $DATABASE_HOST 3306 || [ $MAX_ATTEMPTS -eq 0 ]; do
    echo "Waiting for MariaDB… attempts left: $MAX_ATTEMPTS"
    MAX_ATTEMPTS=$((MAX_ATTEMPTS - 1))
    sleep 2
done

# Apply database migrations
echo "Applying migrations"
python backend/manage.py migrate --noinput

# Start server
echo "Starting server"
python /home/app/webapp/backend/manage.py runserver 0.0.0.0:8000

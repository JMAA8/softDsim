#!/bin/sh
set -e

# Wait for the backend to be up
until curl -s http://backend:8000/ >/dev/null; do
    echo "Waiting for backend at http://backend:8000..."
    sleep 2
done

echo "Backend is up. Starting Nginx..."
exec nginx -g 'daemon off;'

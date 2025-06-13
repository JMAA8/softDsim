#!/usr/bin/env bash
# makemigrations_local.sh
# ----------------------------------------------------------
# Tiny helper for generating Django DB migrations.
# If models have changed, this script will create new
# migration files in the migrations folder in
# /backend/app/migrations
# This script assumes you have a Django project set up
# This script is intended to be run from the scripts folder.
# Generates Django migrations and exits on any error.
# Usage:  ./makemigrations_local.sh
# ----------------------------------------------------------

set -euo pipefail

# Move to the folder that contains manage.py
cd "$(dirname "$0")/../backend"

echo "▶️  Running makemigrations ..."
python manage.py makemigrations "$@"
echo "✅  Done."

#!/usr/bin/env bash
# -----------------------------------------------------------------------------
# Tiny helper for generating Django DB migrations.
# If models have changed, this script will create new
# migration files in the migrations folder in
# /backend/app/migrations
#   • Works no matter what your current directory is when you call the script.
#   • Finds the project root automatically and jumps to the backend folder that
#     contains manage.py, then runs `python manage.py makemigrations`.
#   • Exits immediately on any error 
#
# Usage:  ./scripts/makemigrations_local.sh 
# -----------------------------------------------------------------------------

set -euo pipefail

# -------- Locate repo root & backend dir ------------------------------------
# `BASH_SOURCE[0]` gives the *real* path of this script no matter how it is
# invoked (relative path, absolute path, or via symlink).
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
BACKEND_DIR="${REPO_ROOT}/backend"

if [[ ! -f "${BACKEND_DIR}/manage.py" ]]; then
    echo "❌ manage.py not found at ${BACKEND_DIR}" >&2
    exit 1
fi

pushd "${BACKEND_DIR}" >/dev/null

echo "▶️  Running makemigrations …"
python manage.py makemigrations "$@"

EXIT_CODE=$?
popd >/dev/null

if [[ ${EXIT_CODE} -eq 0 ]]; then
    echo "✅  Done."
else
    echo "⚠️  makemigrations exited with code ${EXIT_CODE}." >&2
fi

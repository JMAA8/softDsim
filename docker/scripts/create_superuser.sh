#!/usr/bin/env bash
# -----------------------------------------------------------------------------
# One-off helper that creates a Django super-user inside the *running* `backend`
# Docker-Compose service.
#
# Key points
#   • Reads credentials from backend/.env
#   • Finds your Compose file automatically (root or docker/ sub-dir) and uses
#     that directory when calling `docker compose exec`.
# -----------------------------------------------------------------------------
set -euo pipefail

# -------- Locate repo root & env file ---------------------------------------
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/../.." && pwd)"
ENV_FILE="${REPO_ROOT}/backend/.env"

[[ -f "$ENV_FILE" ]] || {
    echo "Environment file not found at $ENV_FILE" >&2
    exit 1
}

# -------- Locate a Compose file ---------------------------------------------
for candidate in \
    "$REPO_ROOT/docker-compose.yml" \
    "$REPO_ROOT/compose.yml" \
    "$REPO_ROOT/docker/docker-compose.yml" \
    "$REPO_ROOT/docker/compose.yml"; do
    if [[ -f "$candidate" ]]; then
        COMPOSE_FILE="$candidate"
        COMPOSE_DIR="$(dirname "$candidate")"
        break
    fi
done

if [[ -z "${COMPOSE_FILE:-}" ]]; then
    echo "❌ Could not find a docker compose YAML file in expected locations." >&2
    echo "   Looked at: docker-compose.yml, compose.yml (root and docker/)" >&2
    exit 1
fi

# -------- Parse backend/.env safely -----------------------------------------
while IFS= read -r line || [[ -n "$line" ]]; do
    [[ "$line" =~ ^[[:space:]]*$ ]] && continue # blank
    [[ "$line" =~ ^[[:space:]]*# ]] && continue # comment
    if [[ $line =~ ^[[:space:]]*([A-Za-z_][A-Za-z0-9_]*)=(.*)$ ]]; then
        key="${BASH_REMATCH[1]}"
        value="${BASH_REMATCH[2]}"
        value="${value##[[:space:]]}"
        value="${value%%[[:space:]]}"
        if [[ "$value" =~ ^\"(.*)\"$ ]]; then
            value="${BASH_REMATCH[1]}"
        elif [[ "$value" =~ ^'(.*)'$ ]]; then value="${BASH_REMATCH[1]}"; fi
        export "$key=$value"
    fi
done <"$ENV_FILE"

# -------- Verify required vars ---------------------------------------------
for var in DJANGO_SUPERUSER_USERNAME DJANGO_SUPERUSER_PASSWORD DJANGO_SUPERUSER_EMAIL; do
    [[ -n "${!var:-}" ]] || {
        echo "Missing $var in $ENV_FILE" >&2
        exit 1
    }
done

# -------- Exec createsuperuser inside the running container ----------------
echo -e "\nCreating Django superuser \"${DJANGO_SUPERUSER_USERNAME}\" …"
printf '%0.s-' {1..60}
echo

pushd "$COMPOSE_DIR" >/dev/null

docker compose -f "$COMPOSE_FILE" exec -T \
    -e DJANGO_SUPERUSER_USERNAME="${DJANGO_SUPERUSER_USERNAME}" \
    -e DJANGO_SUPERUSER_PASSWORD="${DJANGO_SUPERUSER_PASSWORD}" \
    -e DJANGO_SUPERUSER_EMAIL="${DJANGO_SUPERUSER_EMAIL}" \
    backend \
    python backend/manage.py createsuperuser --noinput \
    --username "${DJANGO_SUPERUSER_USERNAME}" \
    --email "${DJANGO_SUPERUSER_EMAIL}"

EXIT_CODE=$?

popd >/dev/null

printf '%0.s-' {1..60}
echo
if [[ $EXIT_CODE -eq 0 ]]; then
    echo "✅  Superuser creation finished."
else
    echo "⚠️  Superuser creation command exited with code $EXIT_CODE." >&2
fi

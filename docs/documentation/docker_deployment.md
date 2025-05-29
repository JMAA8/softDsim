# Container Deployment Guide

This guide explains how to build and run the project using Docker Compose.

---

## 1 · Overview

The stack contains four services orchestrated by **Docker Compose**:

| Service | Image / Build Context | Purpose | Host Port |
|---------|----------------------|---------|-----------|
| `maria_application_db` | `mariadb` (official) | Relational database | **3306** |
| `mongo_template_db` | `mongo` (official) | Document store | **27017** |
| `backend` | `docker/Dockerfile.backend` | Django REST API | **8000** |
| `frontend` | `docker/Dockerfile.frontend` | Single‑page app via Nginx | **80** |

Data for MariaDB is persisted in the named volume **`maria_store`** so that it
survives container rebuilds.

---

## 2 · Prerequisites

* Docker Engine & Docker Compose v2  
  (`docker compose version` → v2.x)
* Git (to clone the repository)

---

## 3 · Quick Start

From the project root directory

```console
docker compose -f docker/docker-compose.yml up -d
```

* Backend API: <http://localhost:8000/>  
* Frontend UI: <http://localhost:80/>

Shut everything down (and delete the database volume) with:

```console
# Stop and remove containers, networks, and volumes
docker compose -f docker/docker-compose.yml down -v

# Remove dangling volumes (optional)
docker volume prune

# Only stop containers (keep volumes)
docker compose -f docker/docker-compose.yml down
```

If only the **backend** is needed, you can run:
```console
docker compose -f docker/docker-compose.yml up -d backend
```

If only the **database** is needed, you can run:
```console
docker compose -f docker/docker-compose.yml up -d maria_application_db mongo_template_db
```

---

## 4 · How It Works

### 4.1 `docker-compose.yml`

* The **backend** waits for MariaDB and MongoDB before applying migrations and
  starting the Django dev server
* The **frontend** waits until the backend answers before Nginx is started,
  preventing race conditions
* All credentials and connection strings are configured through environment
  variables in the compose file
* // TODO: Link to env files and check compose file if Environment Variables are used correctly

### 4.2 Environment Variables (Backend)

| Variable | Default | Description |
|----------|---------|-------------|
| `MONGO_URL` | `mongodb://demo:demo@mongo_template_db:27017/` | MongoDB DSN |
| `MARIADB_HOST` | `maria_application_db` | Hostname inside the network |
| `MARIADB_*` | `demo / demo / sim` | Credentials & DB name |
| `DJANGO_SUPERUSER_*` | `admin / admin@example.com / admin` | Auto‑created superuser |

> **Important :** These defaults are for **local development only**.  
> For production, inject secrets via an `.env` file or your CI/CD secret store.

---

## 5 · Troubleshooting

| Symptom | Likely Cause | Fix |
|---------|-------------|-----|
| Backend waits for MariaDB indefinitely | Port 3306 already occupied on host | Stop local MySQL or change port mapping |
| HTTP 502 from frontend | Backend unhealthy | Check logs: `docker compose logs backend` |
| Data lost after `down` | Used `docker compose down -v` | Remove the `-v` flag if you need to keep the volume |

---

## 6 · Clean‑Up

```console
docker compose down -v       # stop containers and delete maria_store
docker volume prune          # remove dangling volumes (optional)
```

---

## 7 · Further Reading

* Docker Compose docs – <https://docs.docker.com/compose/>
* Django deployment checklist – <https://docs.djangoproject.com/en/stable/howto/deployment/checklist/>

---

## 8 · Production Notes

* Replace the Django dev server with **Gunicorn** or **Uvicorn**.
* Add HTTPS termination (Traefik, Caddy, Nginx) in front of the stack.
* Mount an external volume or managed database for MariaDB instead of the local
  `maria_store`.
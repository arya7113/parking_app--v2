# ParkEasy — Parking Lot Management App

A full-stack vehicle parking app with separate **admin** and **user** roles.

- **Admins** create and edit parking lots, see spot occupancy, view users and parking history, see revenue charts, and export users to CSV.
- **Users** book the first free spot in a lot, release it later (cost is calculated by the hour), and see charts of their own spending.

**Stack:** Vue 3 + Vite · Flask · SQLAlchemy (SQLite) · JWT auth · Redis caching · Celery background jobs (CSV export, scheduled email reminders and monthly reports) · Matplotlib charts

**Demo logins** (created automatically on first start):

| Role  | Username | Password   |
|-------|----------|------------|
| Admin | `admin`  | `admin123` |
| User  | `demo`   | `demo123`  |

---

## Run locally

Requirements: Python 3.11+, Node 20+. Redis and MailHog are optional.

```bash
chmod +x Run_*.sh

# Terminal 1: backend on http://localhost:5000
./Run_backend.sh

# Terminal 2: frontend on http://localhost:5173 (proxies /api to the backend)
./Run_frontend.sh
```

This is enough to use the whole app. Without Redis, the app uses a file cache and runs background jobs inline.

### Optional: Redis, Celery and email

To run the real background-job setup, start Redis and set `REDIS_URL` before starting the backend:

```bash
docker run -d --name redis-parking -p 6379:6379 redis:7   # first time; then: docker start redis-parking
export REDIS_URL=redis://localhost:6379
./Run_backend.sh   # Terminal 1
./Run_worker.sh    # Terminal 3: Celery worker
./Run_beats.sh     # Terminal 4: Celery beat (scheduled emails)
./Run_mailhog.sh   # Terminal 5: MailHog SMTP on :1025, UI on :8025
```

## Configuration

All settings are environment variables:

| Variable          | Default                         | Purpose |
|-------------------|---------------------------------|---------|
| `JWT_SECRET_KEY`  | insecure dev value              | **Set this in production** |
| `DATABASE_URL`    | `sqlite:///parkingapp2.sqlite3` | Any SQLAlchemy URL |
| `REDIS_URL`       | unset                           | Turns on the Redis cache and the Celery broker |
| `ADMIN_PASSWORD`  | `admin123`                      | Password for the admin account created on first start |
| `SEED_DEMO_DATA`  | `1`                             | Creates the demo user and sample lots |
| `CORS_ORIGINS`    | `*`                             | Allowed API origins |
| `SMTP_HOST` / `SMTP_PORT` | `localhost` / `1025`    | Mail server for scheduled emails |

## Deploy (Render, free)

The `Dockerfile` builds the Vue app and serves it from Flask with gunicorn, so the whole app is one web service at one URL.

1. Push this repo to GitHub.
2. On [render.com](https://render.com), choose **New → Blueprint** and pick the repo. `render.yaml` sets up the service and generates a `JWT_SECRET_KEY`.
3. Open the `*.onrender.com` URL once the deploy finishes.

The same Docker image runs on Fly.io, Railway, Google Cloud Run, or any host that runs containers and sets `$PORT`.

**Free-tier limits:** the service sleeps after 15 minutes of no traffic, so the first visit after that takes about a minute. The SQLite database lives in the container, so it resets to the demo data on every redeploy or restart. To keep data, point `DATABASE_URL` at a hosted Postgres database (e.g. Neon) and add `psycopg2-binary` to `backend/requirements.txt`.

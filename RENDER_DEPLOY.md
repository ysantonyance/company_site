# Deploying on Render

1. Push this repository to GitHub and create a Render Blueprint from the repository. Render reads `render.yaml` to configure the web service.
2. Create a PostgreSQL database in Render. Set the web service's `DATABASE_URL` environment variable to that database's **Internal Database URL**. The Blueprint prompts for this value.
3. Keep the generated `SECRET_KEY`, `DEBUG=False`, and `ALLOWED_HOSTS=.onrender.com` values. If you use a custom domain, add it to `ALLOWED_HOSTS` and add its `https://` origin to `CSRF_TRUSTED_ORIGINS`.
4. Deploy. `build.sh` installs dependencies, collects static files, and runs migrations. Gunicorn serves the Django WSGI app.

## Uploaded images

Render's web service filesystem is ephemeral by default. User uploaded files under `media/` can disappear on a redeploy or instance replacement. Before relying on image uploads in production, configure persistent storage or move media to an object storage service. The included configuration makes static assets persistent only for the build artifact; it does not persist uploaded media.

## Existing data

The local SQLite database and SQL Server database are not copied to the Render PostgreSQL database. Back up and migrate any data that must be retained before switching production traffic.

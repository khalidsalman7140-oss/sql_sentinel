# SQL Sentinel 4 — Academic Security Monitoring

One Render Web Service hosts the dashboard, model, API, SQLite and Telegram worker. Deploy `render.yaml`, set `ADMIN_PASSWORD`, and keep `/var/data` persistent. Remote Linux agents remain on monitored hosts. For local operation run `sh run-local.sh` (Linux) or `run-local.cmd` (Windows) using Python 3.12. Open http://127.0.0.1:8000, sign in as `operator` with the password printed by the launcher. The launcher creates a private `.env`; never upload it. `--check` performs a real benign HTTP inference smoke test.

See `docs/QUICKSTART_AR.md`, `docs/OPERATIONS.md`, `docs/CHANGELOG.md` and `docs/NOTIFICATION_CHANNELS.md`. This is a detection-only research system, not a firewall or proof of compromise. The historical `app/` is not the production entrypoint. Training data and third-party notices are retained for reproducibility.

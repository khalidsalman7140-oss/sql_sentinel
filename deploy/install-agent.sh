#!/bin/sh
set -eu
[ "$(id -u)" = 0 ] || { echo 'Run with sudo on your Linux server'; exit 1; }
cd "$(dirname "$0")/.."
command -v python3 >/dev/null
id sql-sentinel >/dev/null 2>&1 || useradd --system --home /opt/sql-sentinel --shell /usr/sbin/nologin sql-sentinel
mkdir -p /opt/sql-sentinel /etc/sql-sentinel /var/lib/sql-sentinel
# tar explicit runtime list: no credentials, runtime DBs, datasets or historical reports.
tar cf - monitor/__init__.py monitor/agent.py monitor/common.py engine.py sqli_ml.py artifacts/model.joblib artifacts/metadata.json requirements.txt requirements-agent.txt deploy | (cd /opt/sql-sentinel && tar xf -)
python3 -m venv /opt/sql-sentinel/venv
/opt/sql-sentinel/venv/bin/pip install --no-input -r /opt/sql-sentinel/requirements-agent.txt
chown -R root:root /opt/sql-sentinel
chmod -R go-w /opt/sql-sentinel
chown sql-sentinel:sql-sentinel /var/lib/sql-sentinel
chmod 700 /var/lib/sql-sentinel
if [ ! -f /etc/sql-sentinel/agent.env ]; then
  install -m 600 deploy/agent.env.example /etc/sql-sentinel/agent.env
fi
install -m 644 deploy/sentinel-agent.service /etc/systemd/system/sentinel-agent.service
install -m 644 deploy/sentinel-agent@.service /etc/systemd/system/sentinel-agent@.service
systemctl daemon-reload
printf '
Installed but NOT activated. Configure /etc/sql-sentinel/agent.env; then systemctl enable --now sentinel-agent
'

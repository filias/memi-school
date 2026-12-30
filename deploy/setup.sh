#!/usr/bin/env bash
# Run once on the memi server (Caddy + uv + memi user already set up).
# Usage: WEBHOOK_SECRET=xxxx bash setup.sh
set -euo pipefail

: "${WEBHOOK_SECRET:?Set WEBHOOK_SECRET (the GitHub webhook secret) before running}"

REPO=https://github.com/filias/memi-school.git
APP_DIR=/opt/memi-school

git clone "$REPO" "$APP_DIR"
chown -R memi:memi "$APP_DIR"
cd "$APP_DIR"
sudo -u memi uv sync

cp deploy/memi-school.service /etc/systemd/system/memi-school.service
echo "WEBHOOK_SECRET=${WEBHOOK_SECRET}" > /etc/memi-school-webhook.env
chmod 600 /etc/memi-school-webhook.env
cp deploy/memi-school-webhook.service /etc/systemd/system/memi-school-webhook.service

systemctl daemon-reload
systemctl enable --now memi-school memi-school-webhook

# escola.memi.games is covered by the *.memi.games DNS record.
cat >> /etc/caddy/Caddyfile <<'CADDY'

escola.memi.games {
    encode zstd gzip
    handle /deploy {
        reverse_proxy localhost:9018
    }
    handle {
        reverse_proxy localhost:8094
    }
}
CADDY
systemctl reload caddy

echo "Done. Add the GitHub webhook: https://escola.memi.games/deploy, application/json, push, the secret."

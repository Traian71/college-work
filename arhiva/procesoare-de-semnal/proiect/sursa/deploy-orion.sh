set -e
export DEBIAN_FRONTEND=noninteractive
apt-get -qq update && apt-get -qq install -y python3-venv curl ca-certificates >/dev/null
mkdir -p /opt/vazduh && tar --no-same-owner -xzf /root/vazduh.tgz -C /opt/vazduh
cd /opt/vazduh && python3 -m venv .venv && .venv/bin/pip -q install -r requirements.txt
curl -fsSL -o /root/cloudflared.deb https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64.deb && dpkg -i /root/cloudflared.deb >/dev/null
cat > /etc/systemd/system/vazduh.service <<'U'
[Unit]
Description=Vazduh: server + simulator senzori
After=network-online.target
Wants=network-online.target
[Service]
WorkingDirectory=/opt/vazduh
Environment=PYTHONUNBUFFERED=1 PYTHONUTF8=1 VAZDUH_AI=0
ExecStart=/opt/vazduh/.venv/bin/python porneste.py --fara-browser --sursa auto
Restart=always
RestartSec=5
[Install]
WantedBy=multi-user.target
U
cat > /etc/systemd/system/vazduh-tunel.service <<'U'
[Unit]
Description=Cloudflare quick tunnel pentru Vazduh
After=network-online.target vazduh.service
Wants=network-online.target
[Service]
ExecStart=/usr/bin/cloudflared tunnel --no-autoupdate --url http://127.0.0.1:8050
Restart=always
RestartSec=5
[Install]
WantedBy=multi-user.target
U
systemctl daemon-reload && systemctl enable --now vazduh.service vazduh-tunel.service
echo SETUP-OK; python3 --version; cloudflared --version

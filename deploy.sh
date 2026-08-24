#!/usr/bin/env bash
# ==============================================================================
# DetRate Oracle — 1-Click Production VPS Deployer
# Engineered & Developed by Aryan (@thatonearyan)
# ==============================================================================

set -e

echo "🚀 Starting DetRate Oracle VPS Setup..."

# 1. Update system & install prerequisites
echo "📦 Installing system dependencies..."
sudo apt-get update -y
sudo apt-get install -y python3 python3-pip python3-venv git curl ufw libfontconfig1 libfreetype6

# 2. Setup project directory
APP_DIR="/root/DETRATEBTU"
if [ ! -d "$APP_DIR" ]; then
    echo "📁 Creating app directory at $APP_DIR..."
    mkdir -p "$APP_DIR"
fi

# 3. Create virtual environment & install requirements
echo "🐍 Setting up Python Virtual Environment..."
cd "$APP_DIR"
python3 -m venv venv
./venv/bin/pip install --upgrade pip setuptools wheel
./venv/bin/pip install -r requirements.txt

# 4. Configure systemd service
echo "⚙️ Configuring systemd service (/etc/systemd/system/detrate.service)..."
cat << 'EOF' | sudo tee /etc/systemd/system/detrate.service
[Unit]
Description=DetRate Oracle Financial Telemetry Bot
After=network.target

[Service]
Type=simple
User=root
WorkingDirectory=/root/DETRATEBTU
ExecStart=/root/DETRATEBTU/venv/bin/python3 bot.py
Restart=always
RestartSec=5
StandardOutput=journal
StandardError=journal
Environment=PYTHONUNBUFFERED=1

[Install]
WantedBy=multi-user.target
EOF

# 5. Reload & Start Service
echo "🔄 Reloading systemd & starting DetRate Oracle..."
sudo systemctl daemon-reload
sudo systemctl enable detrate.service
sudo systemctl restart detrate.service

# 6. Check Status
echo "✅ Deployment Complete! Checking service status:"
sudo systemctl status detrate.service --no-pager

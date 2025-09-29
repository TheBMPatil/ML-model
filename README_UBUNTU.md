# NEXUS AI Chatbot - Ubuntu Server Deployment

Deploy NEXUS AI chatbot on Ubuntu Server with WhatsApp-style interface.

## Prerequisites

- Ubuntu Server 18.04+ 
- Python 3.7+
- 2GB+ RAM
- Internet connection

## Quick Setup

### 1. Update System
```bash
sudo apt update && sudo apt upgrade -y
```

### 2. Install Python & Dependencies
```bash
sudo apt install python3 python3-pip python3-venv git -y
```

### 3. Clone/Upload Project
```bash
# Option A: Upload files via SCP
scp -r "ML model" user@server:/home/user/

# Option B: Create manually
mkdir -p /home/user/nexus-ai
cd /home/user/nexus-ai
```

### 4. Setup Virtual Environment
```bash
cd /home/user/nexus-ai
python3 -m venv venv
source venv/bin/activate
```

### 5. Install Dependencies
```bash
pip install flask scikit-learn joblib flask-cors
```

### 6. Train Model
```bash
python3 train_model.py
```

### 7. Run Server
```bash
# Development (local access only)
python3 app.py

# Production (external access)
python3 -c "
from app import app
app.run(host='0.0.0.0', port=5000, debug=False)
"
```

## Production Deployment

### Using Gunicorn (Recommended)
```bash
# Install Gunicorn
pip install gunicorn

# Run with Gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Using systemd Service
```bash
# Create service file
sudo nano /etc/systemd/system/nexus-ai.service
```

Add content:
```ini
[Unit]
Description=NEXUS AI Chatbot
After=network.target

[Service]
User=www-data
WorkingDirectory=/home/user/nexus-ai
Environment=PATH=/home/user/nexus-ai/venv/bin
ExecStart=/home/user/nexus-ai/venv/bin/gunicorn -w 4 -b 0.0.0.0:5000 app:app
Restart=always

[Install]
WantedBy=multi-user.target
```

Enable service:
```bash
sudo systemctl daemon-reload
sudo systemctl enable nexus-ai
sudo systemctl start nexus-ai
sudo systemctl status nexus-ai
```

### Nginx Reverse Proxy (Optional)
```bash
# Install Nginx
sudo apt install nginx -y

# Create config
sudo nano /etc/nginx/sites-available/nexus-ai
```

Add content:
```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

Enable site:
```bash
sudo ln -s /etc/nginx/sites-available/nexus-ai /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

## Firewall Setup
```bash
# Allow HTTP traffic
sudo ufw allow 5000
sudo ufw allow 'Nginx Full'  # If using Nginx
sudo ufw enable
```

## Access Application

- **Local**: http://localhost:5000
- **Server**: http://YOUR_SERVER_IP:5000
- **Domain**: http://your-domain.com (with Nginx)

## File Structure
```
nexus-ai/
├── app.py              # Flask backend
├── train_model.py      # ML training
├── requirements.txt    # Dependencies
├── templates/
│   └── index.html     # Frontend
├── chatbot_model.pkl  # Trained model
└── responses.pkl      # Response data
```

## Troubleshooting

### Port Issues
```bash
# Check if port is in use
sudo netstat -tlnp | grep :5000

# Kill process if needed
sudo kill -9 PID
```

### Permission Issues
```bash
# Fix file permissions
chmod +x app.py train_model.py
chown -R $USER:$USER /home/user/nexus-ai
```

### Service Logs
```bash
# Check service status
sudo systemctl status nexus-ai

# View logs
sudo journalctl -u nexus-ai -f
```

## Features

- ✅ WhatsApp-style chat interface
- ✅ Real-time system time/date
- ✅ Math calculations (+, -, *, /)
- ✅ App launching (Linux compatible)
- ✅ Session-based context memory
- ✅ Exception handling & FAQs

## System Requirements

- **CPU**: 1+ cores
- **RAM**: 2GB minimum, 4GB recommended  
- **Storage**: 1GB free space
- **Network**: Port 5000 open

## Security Notes

- Change default Flask secret key in production
- Use HTTPS with SSL certificates
- Configure proper firewall rules
- Regular security updates

## Support

For issues, check logs and ensure all dependencies are installed correctly.
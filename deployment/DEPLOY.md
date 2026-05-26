# Deployment Guide

## Architecture
Internet -> Nginx (port 80) -> Gunicorn (port 5000) -> Flask -> MongoDB Atlas
managed by systemd

## AWS EC2 Setup Steps

### 1. Launch EC2 Instance
- AMI: Ubuntu 24.04 LTS (or 26.04 LTS)
- Type: t2.micro or t3.micro (free tier)
- Storage: 8 GiB gp3
- Key pair: RSA, .pem format
- Security group inbound rules:
  - SSH (22) from My IP
  - HTTP (80) from Anywhere
  - Custom TCP (5000) from Anywhere (testing only, remove in production)

### 2. SSH into the Instance
```bash
chmod 400 survey-key.pem
ssh -i survey-key.pem ubuntu@<PUBLIC_IP>
```

### 3. Install Dependencies
```bash
sudo apt update && sudo apt upgrade -y
sudo apt install -y python3-pip python3-venv nginx git
```

### 4. Clone Repository
```bash
cd ~
git clone https://github.com/<username>/income-survey.git
cd income-survey
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 5. Configure Environment Variables
Create `.env` with MongoDB Atlas connection string:
```bash
nano .env
# MONGO_URI=mongodb+srv://user:pass@cluster.mongodb.net/
```

### 6. Configure Nginx
```bash
sudo cp deployment/nginx.conf /etc/nginx/sites-available/survey
sudo ln -s /etc/nginx/sites-available/survey /etc/nginx/sites-enabled/
sudo rm /etc/nginx/sites-enabled/default
sudo nginx -t
sudo systemctl reload nginx
```

### 7. Configure systemd Service
```bash
sudo cp deployment/survey.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable --now survey
sudo systemctl status survey
```

### 8. Verify
Visit `http://<PUBLIC_IP>` in a browser.

## Common Issues
- **SSH timeout**: My IP may have changed. Update SSH source in security group.
- **App can't reach Atlas**: Whitelist 0.0.0.0/0 in MongoDB Atlas Network Access.
- **502 Bad Gateway from Nginx**: Check `sude journalcti -u survey -f` for Flask errors.


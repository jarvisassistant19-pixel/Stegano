# AEON Deployment Guide

## Production Deployment

### Option 1: Using Gunicorn (Recommended)

1. Install Gunicorn:
```bash
pip install gunicorn
```

2. Run with Gunicorn:
```bash
cd /app/backend
gunicorn -w 4 -b 0.0.0.0:8001 app:app
```

### Option 2: Using uWSGI

1. Install uWSGI:
```bash
pip install uwsgi
```

2. Create `uwsgi.ini`:
```ini
[uwsgi]
module = app:app
master = true
processes = 4
socket = 0.0.0.0:8001
chmod-socket = 660
vacuum = true
die-on-term = true
```

3. Run:
```bash
uwsgi --ini uwsgi.ini
```

### Option 3: Docker Deployment

1. Create `Dockerfile`:
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt gunicorn

COPY . .

RUN mkdir -p uploads temp

EXPOSE 8001

CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:8001", "app:app"]
```

2. Build and run:
```bash
docker build -t aeon .
docker run -p 8001:8001 aeon
```

## Environment Variables

Create a `.env` file:
```bash
FLASK_ENV=production
MAX_CONTENT_LENGTH=16777216  # 16MB
AUTO_CLEANUP_MINUTES=5
```

## Nginx Configuration

```nginx
server {
    listen 80;
    server_name aeon.yourdomain.com;

    client_max_body_size 16M;

    location / {
        proxy_pass http://localhost:8001;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location /static/ {
        alias /app/backend/static/;
        expires 30d;
        add_header Cache-Control "public, immutable";
    }
}
```

## Security Checklist

- [ ] Change Flask secret key in production
- [ ] Enable HTTPS (Let's Encrypt)
- [ ] Set up rate limiting
- [ ] Configure CORS properly
- [ ] Enable security headers
- [ ] Set up monitoring and logging
- [ ] Configure file upload limits
- [ ] Set up automated backups (if needed)
- [ ] Use environment variables for sensitive config
- [ ] Enable firewall rules

## Performance Optimization

1. **Enable Compression**:
```python
from flask_compress import Compress
Compress(app)
```

2. **Add Caching Headers**:
```python
@app.after_request
def add_header(response):
    if 'static' in request.path:
        response.cache_control.max_age = 2592000  # 30 days
    return response
```

3. **Use CDN for Static Assets**:
- Host fonts on CDN
- Use CDN for CryptoJS
- Cache CSS/JS files

## Monitoring

### Health Check Endpoint
Add to `app.py`:
```python
@app.route('/health')
def health_check():
    return jsonify({'status': 'healthy', 'service': 'AEON'}), 200
```

### Logging Setup
```python
import logging
from logging.handlers import RotatingFileHandler

handler = RotatingFileHandler('aeon.log', maxBytes=10000000, backupCount=3)
handler.setLevel(logging.INFO)
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
handler.setFormatter(formatter)
app.logger.addHandler(handler)
```

## Maintenance

### Auto-Cleanup Verification
Check that cleanup is running:
```bash
ps aux | grep python
# Should show cleanup thread running
```

### Disk Space Monitoring
```bash
# Add to crontab
0 * * * * df -h /app/backend/temp | mail -s "AEON Disk Usage" admin@example.com
```

### Log Rotation
```bash
# Add to /etc/logrotate.d/aeon
/var/log/flask.log {
    daily
    rotate 7
    compress
    delaycompress
    notifempty
    create 0644 root root
}
```

## Troubleshooting

### Issue: Files not being cleaned up
Check cleanup thread:
```bash
tail -f /var/log/flask.log | grep "Cleaned up"
```

### Issue: Upload fails
Check permissions:
```bash
chmod 755 /app/backend/uploads
chmod 755 /app/backend/temp
```

### Issue: Out of memory
Reduce worker processes or increase server memory:
```bash
gunicorn -w 2 -b 0.0.0.0:8001 app:app
```

### Issue: Slow processing
Enable profiling:
```python
from werkzeug.middleware.profiler import ProfilerMiddleware
app.wsgi_app = ProfilerMiddleware(app.wsgi_app)
```

## Backup Strategy

Since AEON is stateless:
- No database backups needed
- Only backup source code
- Configuration files in version control
- Document deployment process

## Scaling

### Horizontal Scaling
- Deploy multiple instances behind load balancer
- Use shared storage for temp files (NFS, S3)
- Implement session affinity if needed

### Vertical Scaling
- Increase worker processes
- Add more RAM for image processing
- Use faster storage (SSD)

## Updates

1. Pull latest code
2. Install dependencies: `pip install -r requirements.txt`
3. Restart service: `systemctl restart aeon`
4. Verify: `curl http://localhost:8001/health`

---

**Remember**: AEON prioritizes privacy. All files auto-delete after 5 minutes. No persistent storage needed.

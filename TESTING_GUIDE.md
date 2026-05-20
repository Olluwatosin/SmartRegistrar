# Testing Guide for Smart Registrar

## Quick Test Commands

### 1. Check Container Status
```bash
docker compose -f docker-compose.dev.yml ps
```

**Expected:** All containers should show "Up" status with healthy indicators for db and redis.

---

### 2. Test Backend API

#### Check API Health
```bash
curl http://localhost:8000/health
```
**Expected:** `{"status":"healthy"}`

#### Check API Info
```bash
curl http://localhost:8000/
```
**Expected:** API name, version, and status

#### Open API Documentation in Browser
```bash
# Open in your browser
start http://localhost:8000/docs
```

---

### 3. Test Frontend

#### Check Web Server
```bash
curl http://localhost:5173
```
**Expected:** HTML content with React app

#### Open Frontend in Browser
```bash
# Open in your browser
start http://localhost:5173
```

---

### 4. View Logs

#### View All Logs
```bash
docker compose -f docker-compose.dev.yml logs -f
```
(Press Ctrl+C to exit)

#### View API Logs Only
```bash
docker compose -f docker-compose.dev.yml logs -f api
```

#### View Database Logs
```bash
docker compose -f docker-compose.dev.yml logs -f db
```

#### View Web Logs
```bash
docker compose -f docker-compose.dev.yml logs -f web
```

---

### 5. Access Container Shell

#### Access API Container
```bash
docker compose -f docker-compose.dev.yml exec api bash
```
Once inside, you can:
- Run Python commands
- Check database connections
- Run migrations manually

#### Access Database Container
```bash
docker compose -f docker-compose.dev.yml exec db psql -U user -d dros
```
Once inside:
```sql
\dt                    -- List all tables
SELECT * FROM users;   -- View users
\q                     -- Exit
```

---

### 6. Database Operations

#### Run Migrations
```bash
docker compose -f docker-compose.dev.yml exec api alembic upgrade head
```

#### Seed Database
```bash
docker compose -f docker-compose.dev.yml exec api python scripts/seed_data.py
```

#### Check Database Tables
```bash
docker compose -f docker-compose.dev.yml exec db psql -U user -d dros -c "\dt"
```

---

### 7. Restart Services

#### Restart Everything
```bash
docker compose -f docker-compose.dev.yml restart
```

#### Restart Specific Service
```bash
docker compose -f docker-compose.dev.yml restart api
docker compose -f docker-compose.dev.yml restart web
```

#### Stop All Services
```bash
docker compose -f docker-compose.dev.yml down
```

#### Start Services
```bash
docker compose -f docker-compose.dev.yml up -d
```

---

### 8. Test API Endpoints (Requires Authentication)

#### Login to get token
```bash
curl -X POST http://localhost:8000/api/auth/login -H "Content-Type: application/json" -d '{\"email\":\"registrar@jbu.edu.ng\",\"password\":\"Password123!\"}'
```

This will return a token. Save it and use it for other requests.

#### Test with Token (replace YOUR_TOKEN)
```bash
curl -H "Authorization: Bearer YOUR_TOKEN" http://localhost:8000/api/users/me
```

---

### 9. Monitor Resources

#### Check Container Resource Usage
```bash
docker stats
```

#### Check Disk Usage
```bash
docker system df
```

---

### 10. Troubleshooting

#### View Recent API Logs
```bash
docker logs dros-api --tail 50
```

#### View Recent Web Logs
```bash
docker logs dros-web --tail 50
```

#### Check Network Connectivity
```bash
docker compose -f docker-compose.dev.yml exec api ping db
```

#### Rebuild Containers
```bash
docker compose -f docker-compose.dev.yml build --no-cache
docker compose -f docker-compose.dev.yml up -d
```

---

## Access URLs

- **API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **Web**: http://localhost:5173
- **PostgreSQL**: localhost:5432
- **Redis**: localhost:6379

## Default Login Credentials

```
Email: registrar@jbu.edu.ng
Password: Password123!
```

## Quick Health Check Script

Run this to verify everything is working:

```powershell
Write-Host "Checking API..." -ForegroundColor Yellow
curl http://localhost:8000/health

Write-Host "`nChecking Web..." -ForegroundColor Yellow
curl http://localhost:5173 -UseBasicParsing | Select-Object -First 1

Write-Host "`nChecking Containers..." -ForegroundColor Yellow
docker compose -f docker-compose.dev.yml ps

Write-Host "`nAll checks complete!" -ForegroundColor Green
```


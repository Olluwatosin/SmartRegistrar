# DROS Quick Reference Card

## 🚀 Start Application
```bash
setup.bat
```

## 🌐 Access URLs
- **Web**: http://localhost:5173
- **API**: http://localhost:8000
- **Docs**: http://localhost:8000/docs

## 🔑 Login
- **Email**: registrar@jbu.edu.ng
- **Password**: Password123!

## 📊 What's Included
- 8 users (different roles)
- 10 sample students
- 5 sample staff
- All modules working

## 🛠️ Common Commands

### View Logs
```bash
docker-compose -f docker-compose.dev.yml logs -f
```

### Restart
```bash
docker-compose -f docker-compose.dev.yml restart
```

### Stop
```bash
docker-compose -f docker-compose.dev.yml down
```

### Clean Restart
```bash
docker-compose -f docker-compose.dev.yml down -v
setup.bat
```

## ✅ Test Checklist
- [ ] Login
- [ ] View dashboard
- [ ] Create student
- [ ] Create staff
- [ ] Create document
- [ ] Schedule meeting
- [ ] Request transcript

## 📁 Key Files
- `setup.bat` - Setup script
- `SETUP_COMPLETE.md` - Full guide
- `LEAD_DEVELOPER_SUMMARY.md` - Project status
- `docker-compose.dev.yml` - Docker config

## 🆘 Troubleshooting
1. Check logs: `docker-compose -f docker-compose.dev.yml logs -f`
2. Restart: `docker-compose -f docker-compose.dev.yml restart`
3. Clean: `docker-compose -f docker-compose.dev.yml down -v && setup.bat`

## 📈 Status
**80% Complete** - Ready for testing!

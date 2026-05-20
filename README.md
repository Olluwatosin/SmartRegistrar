# Digital Registrar Office System (DROS)

A comprehensive digital platform for Jimoh Babalola University's Office of the Registrar, developed by **SMAT Concept & Innovative Solutions Ltd**.

## 🎯 Overview

DROS streamlines and digitizes registrar operations including:
- Student & staff records management
- Document and memo automation with approval workflows
- Meeting management and minutes
- Transcript and certificate requests with QR verification
- Correspondence tracking
- Analytics and reporting
- Public verification portal

## 🏗️ Architecture

- **Backend**: FastAPI (Python) with SQLAlchemy ORM
- **Frontend**: React + Vite + TypeScript + TailwindCSS
- **Database**: PostgreSQL
- **Queue**: Redis + Celery for background jobs
- **Storage**: S3-compatible (DigitalOcean Spaces)
- **Auth**: JWT (access + refresh tokens)

## 📁 Project Structure

```
dros/
├── apps/
│   ├── api/          # FastAPI backend
│   └── web/          # React frontend
├── docker-compose.dev.yml
├── Makefile
└── README.md
```

## 🚀 Quick Start

### Prerequisites

- Docker & Docker Compose
- Make (optional but recommended)

### Development

```bash
# Start all services (API, web, worker, db, redis)
make dev

# Or manually:
make build
make up
make migrate
make seed
```

Access:
- **API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **Web**: http://localhost:5173

### Default Login Credentials

```
Registrar:
  Email: registrar@jbu.edu.ng
  Password: Password123!

Deputy Registrar:
  Email: deputy@jbu.edu.ng
  Password: Password123!

Secretary:
  Email: secretary@jbu.edu.ng
  Password: Password123!

See docs/ADMIN_GUIDE.md for all default accounts
```

## 🔧 Available Commands

```bash
make dev          # Start development environment
make build        # Build Docker images
make up           # Start services
make down         # Stop services
make migrate      # Run database migrations
make migrate-create  # Create new migration
make seed         # Seed sample data
make test         # Run tests
make lint         # Check code quality
make lint-fix     # Auto-fix linting issues
make logs         # View logs
make clean        # Clean up everything
```

## 👥 User Roles

- **REG** - Registrar (full control)
- **DREG** - Deputy Registrar
- **SEC** - Confidential Secretary
- **ADM** - Admissions Officer
- **EXR** - Exams & Records Officer
- **HR** - HR Officer
- **DPT** - Departmental Officer
- **ICT** - ICT Admin
- **STU** - Student
- **EXT** - External Verifier (public only)

## 🛠️ Features

### Document Automation
- Rich text memo composition
- Configurable approval workflows
- PDF generation with QR codes
- Public verification portal

### Meeting Management
- Schedule meetings with agenda
- Track attendance
- Record and approve minutes
- Generate PDF with QR

### Transcript & Certificate
- Student request portal
- Approval workflow
- PDF generation with tracking number
- Dispatch logging

### Analytics
- Document status reports
- Approval timing metrics
- Student/staff statistics
- Meeting summaries

## 📚 Documentation

- [README.md](README.md) - This file
- [docs/USER_GUIDE.md](docs/USER_GUIDE.md) - User manual
- [docs/ADMIN_GUIDE.md](docs/ADMIN_GUIDE.md) - Admin guide
- API documentation available at `/docs` route

## 🔐 Security

- JWT authentication with refresh tokens
- Role-based access control (RBAC)
- Input validation and sanitization
- Audit logging
- Secure file storage
- Rate limiting

## 🧪 Testing

```bash
# Run backend tests
docker-compose exec api pytest

# Run frontend tests
docker-compose exec web npm test

# Run specific test
docker-compose exec api pytest tests/test_auth.py -v
```

## 🚢 Deployment

See [docs/ADMIN_GUIDE.md](docs/ADMIN_GUIDE.md) for deployment instructions.

Production deployment files:
- `docker-compose.yml` - Production setup
- Templates for Render, Railway, DigitalOcean

## 📊 Tech Stack

**Backend**
- FastAPI + Pydantic v2
- SQLAlchemy + Alembic
- PostgreSQL
- Celery + Redis
- JWT (PyJWT)
- Bcrypt

**Frontend**
- React 18 + TypeScript
- Vite
- React Query
- TailwindCSS
- Zod validation
- React Router

**Infrastructure**
- Docker & Docker Compose
- Nginx
- Let's Encrypt

## 🤝 Contributing

1. Create feature branch
2. Make changes
3. Run tests and linters
4. Submit PR

## 📄 License

Proprietary - SMAT Concept & Innovative Solutions Ltd

## 👤 Support

For support, contact SMAT Concept & Innovative Solutions Ltd.

---

**Powered by SMAT Concept & Innovative Solutions Ltd** – "your fastest route to the digital world"

**Client**: Jimoh Babalola University – Office of the Registrar (DROS)


# Smart Pharmacy Management System with Prescription OCR 💊

[![CI](https://github.com/tahadeab/pharmacy-system/actions/workflows/ci.yml/badge.svg)](https://github.com/tahadeab/pharmacy-system/actions/workflows/ci.yml)
[![Docker Publish](https://github.com/tahadeab/pharmacy-system/actions/workflows/docker-publish.yml/badge.svg)](https://github.com/tahadeab/pharmacy-system/actions/workflows/docker-publish.yml)
[![CodeQL](https://github.com/tahadeab/pharmacy-system/actions/workflows/codeql.yml/badge.svg)](https://github.com/tahadeab/pharmacy-system/actions/workflows/codeql.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A Django REST pharmacy management system with **prescription OCR** (Tesseract + OpenCV + RapidFuzz), inventory & batch-expiry tracking, invoiced sales, role-based access control and audit logs.

> **In 30 seconds:** upload a prescription photo → OCR extracts the text → fuzzy matching maps it to drugs in your inventory → pharmacist reviews and creates an invoice. Everything is exposed through a documented DRF API and ships as a Docker image.

---

## Features

- **Inventory Management** — drugs, stock levels, batch numbers and expiration dates (`Drug`, `StockBatch`).
- **Sales & Invoicing** — invoices with unique tracking numbers and line items (`Invoice`, `InvoiceItem`).
- **Prescription OCR** — image preprocessing (grayscale, denoise, Otsu threshold) → Tesseract text → RapidFuzz drug matching (`ExtractedDrug`).
- **RBAC** — Admin, Pharmacist, Cashier and Viewer roles.
- **REST API** — Django REST Framework routers for users, drugs, batches, sales and prescriptions.
- **Audit Logs** — tracks system activity (`AuditLog`).
- **Dockerized** — `Dockerfile`, `docker-compose.yml` and a published GHCR image.

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Django 4.2+ · Django REST Framework |
| Database | PostgreSQL 15 |
| OCR | Tesseract OCR · OpenCV · RapidFuzz |
| Frontend | Django Templates + Bootstrap 5 |
| Auth / Security | Session + DRF auth, CSRF, PBKDF2 password hashing |
| Deployment | Docker · Docker Compose · GitHub Container Registry |

## Architecture

```mermaid
flowchart LR
    U[Staff browser] -->|HTTP| W[Django web + DRF API]
    W --> DB[(PostgreSQL 15)]
    W --> OCR[OCR Engine<br/>OpenCV → Tesseract → RapidFuzz]
    OCR --> DB
    W --> LOG[(AuditLog)]
    W -. GHCR image .-> C[Docker / Compose]
```

## Quick Start (Docker)

```bash
git clone https://github.com/tahadeab/pharmacy-system.git
cd pharmacy-system
cp .env.example .env      # then edit .env: set POSTGRES_PASSWORD and SECRET_KEY
docker compose up --build
```

Open `http://localhost:8000` and create an admin user:

```bash
docker compose exec web python manage.py createsuperuser
```

Migrations are applied automatically; to run them manually:

```bash
docker compose exec web python manage.py migrate
```

### Environment variables

| Variable | Required | Description |
|---|---|---|
| `POSTGRES_DB` | no (default `pharmacy_db`) | Database name |
| `POSTGRES_USER` | no (default `pharmacy_user`) | Database user |
| `POSTGRES_PASSWORD` | **yes** | Database password (no default in Compose) |
| `SECRET_KEY` | **yes** | Django secret key (no default in Compose) |
| `DEBUG` | no (default `1`) | Set to `0` in production |

> `.env` is git-ignored. Never commit real credentials — use `.env.example` as the template.

### Local (without Docker)

```bash
python -m venv .venv && . .venv/Scripts/activate   # Windows
pip install -r requirements.txt
set SECRET_KEY=dev-secret DATABASE_URL=sqlite:///db.sqlite3
python manage.py migrate
python manage.py test
python manage.py runserver
```

## OCR pipeline

1. `Prescription` is created with an uploaded image.
2. `POST /api/prescriptions/{id}/process/` triggers `OCREngine`:
   - `preprocess_image`: grayscale → `fastNlMeansDenoising` → Otsu threshold.
   - `extract_text`: Tesseract `image_to_string`.
   - `match_drug`: RapidFuzz `WRatio` against `Drug.name`.
3. Matched drugs are stored as `ExtractedDrug` rows for pharmacist review.

## API Endpoints

Base URL: `/api/` (DRF browsable API at `/api/` after login at `/api/auth/`).

| Resource | Endpoints |
|---|---|
| Auth | `/api/auth/` (DRF login/logout) |
| Users | `/api/users/` |
| Drugs | `/api/drugs/` |
| Batches | `/api/batches/` |
| Sales / invoices | `/api/sales/` |
| Prescriptions | `/api/prescriptions/` |
| OCR processing | `POST /api/prescriptions/{id}/process/` |

Example (authenticated session or token):

```bash
# List drugs
curl -s http://localhost:8000/api/drugs/ -H "Accept: application/json"

# Trigger OCR on a prescription
curl -s -X POST http://localhost:8000/api/prescriptions/1/process/ \
  -H "Accept: application/json"
```

## Data model (overview)

```mermaid
erDiagram
    Drug ||--o{ StockBatch : has
    Drug ||--o{ ExtractedDrug : matched_as
    Prescription ||--o{ ExtractedDrug : yields
    Invoice ||--o{ InvoiceItem : contains
    User ||--o{ AuditLog : performs
```

## Roles

| Role | Typical permissions |
|---|---|
| Admin | Full access, user management, audit logs |
| Pharmacist | Prescriptions, OCR review, inventory |
| Cashier | Sales / invoices, read-only catalog |
| Viewer | Read-only access |

## Testing

```bash
python manage.py check
python manage.py migrate
python manage.py test
```

CI runs Django system checks, migrations and the test suite on every push and pull request.

## Backup and Restore

A backup script is provided in `scripts/backup.sh` (to be used inside the container). Example:

```bash
docker compose exec web sh scripts/backup.sh
```

## Security Best Practices

- CSRF protection enabled on session-authenticated forms.
- Passwords hashed with Django's PBKDF2.
- RBAC checked at API/view level.
- Secrets and database credentials are supplied through environment variables.
- CodeQL scanning and Dependabot are enabled on the repository.

## License

MIT — see [LICENSE](LICENSE).

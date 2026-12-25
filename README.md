# Smart Pharmacy Management System with Prescription OCR

[![Release](https://img.shields.io/github/v/release/tahadeab/pharmacy-system?style=flat&logo=github)](https://github.com/tahadeab/pharmacy-system/releases/latest)

[![CI](https://github.com/tahadeab/pharmacy-system/actions/workflows/ci.yml/badge.svg)](https://github.com/tahadeab/pharmacy-system/actions/workflows/ci.yml)
[![Docker Publish](https://github.com/tahadeab/pharmacy-system/actions/workflows/docker-publish.yml/badge.svg)](https://github.com/tahadeab/pharmacy-system/actions/workflows/docker-publish.yml)
[![CodeQL](https://github.com/tahadeab/pharmacy-system/actions/workflows/codeql.yml/badge.svg)](https://github.com/tahadeab/pharmacy-system/actions/workflows/codeql.yml)

A production-ready Pharmacy Management System with integrated Optical Character Recognition (OCR) for medical prescriptions.

## Features

- **Inventory Management**: Track drugs, stock levels, and batch expiration dates.
- **Sales System**: Create invoices with unique tracking numbers.
- **Prescription OCR**: Upload prescription images to extract drug names using Tesseract OCR and RapidFuzz fuzzy matching.
- **RBAC**: Role-Based Access Control (Admin, Pharmacist, Cashier, Viewer).
- **REST API**: Full-featured API built with Django REST Framework.
- **Audit Logs**: Comprehensive tracking of system activities.
- **Dockerized**: Easy deployment with Docker and Docker Compose.

## Tech Stack

- **Backend**: Django 4.2+
- **Database**: PostgreSQL 15
- **OCR**: Tesseract OCR & OpenCV
- **Fuzzy Matching**: RapidFuzz
- **API**: Django REST Framework
- **Frontend**: Django Templates + Bootstrap 5
- **Deployment**: Docker & Docker Compose

## Installation & Setup

### 1. Prerequisites
- Docker & Docker Compose installed on your machine.
- Tesseract OCR (installed automatically inside the Docker container).

### 2. Run with Docker
```bash
cd pharmacy_system
docker-compose up --build
```
The application will be available at `http://localhost:8000`.

### 3. Create Superuser
```bash
docker-compose exec web python manage.py createsuperuser
```

### 4. Database Migrations
Migrations are handled automatically by the Docker setup, but can be run manually:
```bash
docker-compose exec web python manage.py migrate
```

## API Endpoints

- **Auth**: `/api/auth/`
- **Users**: `/api/users/`
- **Drugs**: `/api/drugs/`
- **Sales**: `/api/sales/`
- **Prescriptions**: `/api/prescriptions/`
- **OCR Process**: `POST /api/prescriptions/{id}/process/`

## Backup and Restore

A backup script is provided in `scripts/backup.sh` (to be used inside the container).

## Security Best Practices
- Implemented CSRF protection.
- Secure password hashing with Django's default PBKDF2.
- RBAC ensures users only access data relevant to their role.

# Detect Technologies - Asset Management Application

## Project Overview

This project is a simple Office Asset Management Application developed as part of the Detect Technologies App Challenge.

The application helps manage office assets assigned to employees.

Users can:

- View all assets
- Add a new asset
- Delete an asset

The project is built using:

- Django REST Framework (Backend)
- Angular (Frontend)
- SQLite (Database)

---

## Features

### Backend

REST API endpoints:

- GET /api/assets/
- POST /api/assets/
- GET /api/assets/<id>/
- PUT /api/assets/<id>/
- DELETE /api/assets/<id>/

### Frontend

Single page Angular application

Functions:

- Display asset list
- Add new asset
- Delete asset

---

## Technologies Used

Backend:

- Python
- Django
- Django REST Framework

Frontend:

- Angular
- TypeScript
- HTML
- CSS

Database:

- SQLite

---

## Project Structure

detect-assets/

backend/
- assets/
- backend/
- manage.py

frontend/
- src/
- public/

README.md

---

## Installation

### Backend Setup

Move to backend folder

```bash
cd backend
```

Install packages

```bash
pip install django djangorestframework django-cors-headers
```

Run migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

Run backend server

```bash
python manage.py runserver
```

Backend URL

```text
http://127.0.0.1:8000/api/assets/
```

---

### Frontend Setup

Move to frontend folder

```bash
cd frontend
```

Install dependencies

```bash
npm install
```

Run Angular server

```bash
ng serve
```

Frontend URL

```text
http://localhost:4200
```

---

## Example Asset Data

```json
{
    "asset_name": "Dell Laptop",
    "asset_type": "Laptop",
    "assigned_to": "Karthik",
    "status": "In Use"
}
```

---

## API Testing

Example GET request

```http
GET /api/assets/
```

Example POST request

```http
POST /api/assets/
```

---

## Author

Karthik

Project submitted for Detect Technologies App Challenge

# Django Learning Journey

A hands-on journey into Django web development, following the [W3Schools Django Tutorial](https://www.w3schools.com/django/). This repository documents my learning journey through practical implementations, code examples, and experiments while exploring Django and its ecosystem.

## Learning Progress

- [x] Django Introduction and Setup
- [x] Django Projects and Applications
- [x] Django Views and URL Routing
- [x] Django Templates
- [x] Django Models
- [x] Django QuerySets
- [x] Django Static Files
- [x] Django Database Integration
- [x] Django Forms
- [x] Django Admin
- [x] Django CRUD Operations
- [x] Django Authentication
- [x] Django Relationships and Advanced Concepts
- [ ] Django Bootstrap 5 *(Skipped due to compatibility concerns with the latest Django version)*

**Status:** Completed the W3Schools Django Tutorial, excluding Django Bootstrap 5.

## Tech Stack

- **Language:** Python
- **Framework:** Django
- **Database:** SQLite
- **Package Manager:** uv
- **Version Control:** Git & GitHub
- **Frontend:** HTML, CSS, JavaScript

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/learning_django.git
cd learning_django
```

### 2. Set Up the Environment

```bash
uv sync
```

### 3. Navigate to the Django Project

```bash
cd tennis_club
```

### 4. Run Database Migrations

```bash
uv run python manage.py migrate
```

### 5. Start the Development Server

```bash
uv run python manage.py runserver
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) in your browser.

## Project Structure

```text
learning_django/
│
├── .venv/
├── .vscode/
│
├── tennis_club/
│   │
│   ├── members/
│   │   ├── migrations/
│   │   ├── static/
│   │   ├── templates/
│   │   ├── __init__.py
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── models.py
│   │   ├── tests.py
│   │   ├── urls.py
│   │   └── views.py
│   │
│   ├── static/
│   ├── staticfiles/
│   │
│   ├── tennis_club/
│   │   ├── __init__.py
│   │   ├── asgi.py
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   │
│   ├── db.sqlite3
│   └── manage.py
│
├── .env
├── .gitignore
├── .prettierignore
├── pyproject.toml
├── README.md
└── uv.lock
```

## Learning Resource

- [W3Schools – Django Tutorial](https://www.w3schools.com/django/)

## Next Steps

With the Django fundamentals covered, the next goal is to apply these concepts in practical projects, explore Django REST Framework, and build more advanced web applications.

---

**Learning by building, one step at a time.**
# Django Learning Journey

A hands-on journey into Django web development, following the [W3Schools Django Tutorial](https://www.w3schools.com/django/). This repository contains my learning notes, code implementations, experiments, and practical exercises as I explore Django and its ecosystem.

## Learning Progress

- [x] Django Introduction and Setup
- [x] Django Projects and Applications
- [x] Django Views and URLs
- [x] Django Templates
- [x] Django Models
- [x] Django QuerySets
- [x] Django Static Files
- [ ] PostgreSQL Integration
- [ ] Django Forms
- [ ] Django Admin
- [ ] Django CRUD Operations
- [ ] Django Authentication
- [ ] Advanced Django Concepts

*Progress will be updated as I move forward.*

## Tech Stack

- **Language:** Python
- **Framework:** Django
- **Database:** PostgreSQL (upcoming)
- **Package Manager:** uv
- **Version Control:** Git & GitHub

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/django-learning-journey.git
cd django-learning-journey
```

### 2. Set Up the Environment

```bash
uv sync
```
### 3. Move into the Project Directory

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

Open http://127.0.0.1:8000/ in your browser.

## Project Structure

```text
django-learning-journey/
│
├── manage.py
├── requirements.txt / pyproject.toml
├── db.sqlite3
│
├── myworld/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── members/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── ...
│
└── README.md
```

*The structure will evolve as I explore more Django features and build additional applications.*

## Learning Resource

- [W3Schools – Django Tutorial](https://www.w3schools.com/django/)

## Goal

Build a solid understanding of Django by implementing concepts step by step and developing practical web applications along the way.

---

**Learning by building, one step at a time.**
# Project Portfolio API

A simple REST API for managing personal and professional projects.

## Stack

- Flask + Flask-SQLAlchemy
- SQLite (local) / PostgreSQL (Docker)
- Flasgger for Swagger UI

## Running locally

```bash
pip install -r requirements.txt
python run.py
```

API available at `http://localhost:5000`.
Swagger UI at `http://localhost:5000/docs`.

## Running with Docker

```bash
docker compose up --build
```

This starts a PostgreSQL database alongside the app.

## Running tests

```bash
pytest tests/
```

## Endpoints

**GET /api/projects/**
List all projects. Supports `search`, `technology`, `sort_by`, `sort_order`, `page`, `per_page` as query params.

**POST /api/projects/**
Create a project. Expects JSON with `name`, `description`, `technologies` (comma-separated), `start_date` (YYYY-MM-DD), and optionally `end_date`.

**GET /api/projects/\<id\>**
Get a single project by ID.

**DELETE /api/projects/\<id\>**
Delete a project by ID.

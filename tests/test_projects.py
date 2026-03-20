from datetime import date

import pytest

from app import create_app, db
from app.models.project import Project


@pytest.fixture
def app():
    app = create_app("config.TestingConfig")
    with app.app_context():
        db.create_all()
        _seed_projects()
        yield app
        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()


def _seed_projects():
    projects = [
        Project(
            name="Alpha",
            description="First project",
            technologies="Python,Flask",
            start_date=date(2024, 1, 1),
            end_date=date(2024, 6, 1),
        ),
        Project(
            name="Beta",
            description="Second project using React",
            technologies="JavaScript,React",
            start_date=date(2024, 3, 1),
            end_date=None,
        ),
        Project(
            name="Gamma",
            description="Third project",
            technologies="Python,Django",
            start_date=date(2023, 7, 1),
            end_date=date(2024, 1, 1),
        ),
    ]
    db.session.add_all(projects)
    db.session.commit()


def test_get_all_projects_returns_list(client):
    response = client.get("/api/projects/")
    assert response.status_code == 200
    data = response.get_json()
    assert data["total"] == 3
    assert len(data["items"]) == 3


def test_get_project_by_id(client):
    response = client.get("/api/projects/1")
    assert response.status_code == 200
    data = response.get_json()
    assert data["name"] == "Alpha"
    assert data["technologies"] == ["Python", "Flask"]


def test_get_project_not_found(client):
    response = client.get("/api/projects/999")
    assert response.status_code == 404


def test_create_project(client):
    payload = {
        "name": "Delta",
        "description": "New project",
        "technologies": "Go,PostgreSQL",
        "start_date": "2025-01-01",
    }
    response = client.post("/api/projects/", json=payload)
    assert response.status_code == 201
    data = response.get_json()
    assert data["name"] == "Delta"
    assert data["id"] is not None


def test_delete_project(client):
    response = client.delete("/api/projects/1")
    assert response.status_code == 204
    # confirm it got deleted
    response = client.get("/api/projects/1")
    assert response.status_code == 404


def test_filter_by_technology(client):
    response = client.get("/api/projects/?technology=Python")
    assert response.status_code == 200
    data = response.get_json()
    # alpha and gamma use python
    assert data["total"] == 2


def test_search_by_name_or_description(client):
    response = client.get("/api/projects/?search=React")
    assert response.status_code == 200
    data = response.get_json()
    assert data["total"] == 1
    assert data["items"][0]["name"] == "Beta"


def test_sort_by_start_date_desc(client):
    response = client.get("/api/projects/?sort_by=start_date&sort_order=desc")
    assert response.status_code == 200
    items = response.get_json()["items"]
    dates = [item["start_date"] for item in items]
    assert dates == sorted(dates, reverse=True)


def test_pagination(client):
    response = client.get("/api/projects/?page=1&per_page=2")
    assert response.status_code == 200
    data = response.get_json()
    assert len(data["items"]) == 2
    assert data["total"] == 3
    assert data["pages"] == 2

import os
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

def test_register_login_create_list_delete_vacancy():
    email = f"test_{os.urandom(6).hex()}@example.com"
    password = "secret123"

    # register
    r = client.post("/auth/register", json={"email": email, "password": password})
    assert r.status_code == 201, r.text

    # login
    r = client.post("/auth/login", json={"email": email, "password": password})
    assert r.status_code == 200, r.text
    token = r.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # create vacancy
    r = client.post(
        "/vacancies",
        json={
            "title": "Junior Python Backend",
            "description": "FastAPI + Postgres + Alembic",
            "city": "Moscow",
            "level": "junior",
            "salary_from": 120000,
            "salary_to": 180000,
            "is_active": True,
        },
        headers=headers,
    )
    assert r.status_code == 201, r.text
    vacancy_id = r.json()["id"]

    # list
    r = client.get("/vacancies")
    assert r.status_code == 200, r.text
    assert any(v["id"] == vacancy_id for v in r.json())

    # delete
    r = client.delete(f"/vacancies/{vacancy_id}", headers=headers)
    assert r.status_code == 204, r.text

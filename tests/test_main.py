"""Employee API tests."""

import json
from collections.abc import Iterator
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from src import main


@pytest.fixture
def client_and_store(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> Iterator[TestClient]:
    """Give each test an isolated employee JSON file."""
    store = tmp_path / "employees.json"
    store.write_text(
        json.dumps(
            [
                {"id": 1, "name": "Arun", "department": "Sales", "salary": 30000},
                {"id": 2, "name": "Priya", "department": "HR", "salary": 45000},
            ]
        ),
        encoding="utf-8",
    )
    monkeypatch.setattr(main, "EMPLOYEES_FILE", store)
    with TestClient(main.app) as test_client:
        yield test_client


def test_health(client_and_store: TestClient) -> None:
    response = client_and_store.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_list_employees(client_and_store: TestClient) -> None:
    response = client_and_store.get("/employees")
    assert response.status_code == 200
    assert [row["name"] for row in response.json()] == ["Arun", "Priya"]


def test_get_employee(client_and_store: TestClient) -> None:
    response = client_and_store.get("/employees/arun")
    assert response.status_code == 200
    assert response.json()["salary"] == 30000


def test_missing_employee_returns_404(client_and_store: TestClient) -> None:
    response = client_and_store.get("/employees/Ravi")
    assert response.status_code == 404


def test_create_employee_persists_record(client_and_store: TestClient) -> None:
    response = client_and_store.post(
        "/employees", json={"name": "Meena", "salary": 52000, "department": "Sales"}
    )
    assert response.status_code == 201
    assert response.json()["name"] == "Meena"
    assert client_and_store.get("/employees").json()[-1]["name"] == "Meena"


def test_invalid_salary_returns_422(client_and_store: TestClient) -> None:
    response = client_and_store.post("/employees", json={"name": "Ravi", "salary": -5})
    assert response.status_code == 422


def test_empty_name_returns_422(client_and_store: TestClient) -> None:
    response = client_and_store.post("/employees", json={"name": "   ", "salary": 1000})
    assert response.status_code == 422

"""FastAPI employee directory."""

import json
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field, field_validator

from config.settings import EMPLOYEES_FILE

app = FastAPI(title="Employee Service", version="1.0.0")


class EmployeeCreate(BaseModel):
    """Validated payload for creating an employee."""

    name: str = Field(min_length=1)
    salary: int = Field(gt=0)
    department: str | None = None
    city: str | None = None

    @field_validator("name")
    @classmethod
    def name_must_not_be_blank(cls, value: str) -> str:
        """Reject strings made only of whitespace and normalize surrounding spaces."""
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("name must not be empty")
        return cleaned


def read_employees() -> list[dict[str, Any]]:
    """Load the employee records from the JSON data file."""
    path: Path = EMPLOYEES_FILE
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8"))


def write_employees(employees: list[dict[str, Any]]) -> None:
    """Save employee records to the JSON data file."""
    Path(EMPLOYEES_FILE).write_text(
        json.dumps(employees, indent=2) + "\n", encoding="utf-8"
    )


@app.get("/health")
def health() -> dict[str, str]:
    """Return a simple health status."""
    return {"status": "ok"}


@app.get("/employees")
def list_employees() -> list[dict[str, Any]]:
    """Return all employee records."""
    return read_employees()


@app.get("/employees/{name}")
def get_employee(name: str) -> dict[str, Any]:
    """Find an employee by name or return HTTP 404."""
    target = name.casefold()
    for employee in read_employees():
        if employee.get("name", "").casefold() == target:
            return employee
    raise HTTPException(status_code=404, detail="Employee not found")


@app.post("/employees", status_code=status.HTTP_201_CREATED)
def create_employee(employee: EmployeeCreate) -> dict[str, Any]:
    """Append a validated employee to the JSON store."""
    employees = read_employees()
    record = employee.model_dump(exclude_none=True)
    employees.append(record)
    write_employees(employees)
    return record

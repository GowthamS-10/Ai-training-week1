# Employee Service

A small FastAPI service backed by `data/employees.json`.

## Setup

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn src.main:app --reload
```

The service runs at `http://127.0.0.1:8000`; interactive API docs are at `/docs`.
The source employee records are in `employees.csv`. Regenerate the JSON store with:

```powershell
.\.venv\Scripts\python.exe scripts/generate_employees_json.py
```

## Routes

- `GET /health` returns `{"status":"ok"}`.
- `GET /employees` lists employee records.
- `GET /employees/{name}` returns a case-insensitive name match or 404.
- `POST /employees` creates a record. `name` must contain non-whitespace text and
  `salary` must be greater than zero.

Example request body:

```json
{"name":"Ravi","salary":42000,"department":"Sales"}
```

## Verify

```powershell
.\.venv\Scripts\python.exe -m pytest --cov=src --cov-report=term-missing
pre-commit run --all-files
```

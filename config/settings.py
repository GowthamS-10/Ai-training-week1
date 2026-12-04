"""Runtime configuration for the employee service."""

from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
EMPLOYEES_FILE = ROOT_DIR / "data" / "employees.json"

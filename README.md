# QA API Automation Framework


## Overview
This is a Python-based API automation framework for a User Management API. It emphasizes:
- Clear layered structure (api/, testcases/, common/)
- Allure reports for visualization
- Multi-environment support via YAML config files
- Dynamic test data generation with isolation and best-effort cleanup


## Quickstart
1. Create virtual env: `python -m venv .venv && source .venv/bin/activate`
2. Install deps: `pip install -r requirements.txt`
3. Set environment (optional): `export ENV=dev` (defaults to `dev`)
4. Run tests: `pytest --alluredir=reports`
5. View Allure report: `allure serve reports` (or `allure open reports` depending on your Allure install)


## Design rationale
- **Separation of concerns**: `api/` encapsulates HTTP interactions; `testcases/` only contains test logic.
- **Scalability**: Add a new API
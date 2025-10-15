# =========================================================
# QA API Automation Framework - Makefile
# Simplify test runs, setup, and report generation
# =========================================================

# Default environment (can be overridden)
ENV ?= dev
PYTHON ?= python3
VENV ?= .venv

# Allure output directory
REPORT_DIR = reports

# ---------------------------------------------------------
# Setup
# ---------------------------------------------------------
.PHONY: install
install:
	@echo ">>> Setting up virtual environment and installing dependencies..."
	@$(PYTHON) -m venv $(VENV)
	@. $(VENV)/bin/activate && pip install --upgrade pip && pip install -r requirements.txt && pip install black
	@echo ">>> Setup complete."

# ---------------------------------------------------------
# Run Tests
# ---------------------------------------------------------
.PHONY: test
test:
	@echo ">>> Running tests in environment: $(ENV)"
	@. $(VENV)/bin/activate && ENV=$(ENV) pytest --alluredir=$(REPORT_DIR) -q

# Run tests with verbose output
.PHONY: testv
testv:
	@. $(VENV)/bin/activate && ENV=$(ENV) pytest --alluredir=$(REPORT_DIR) -vv

# Smoke tests only
.PHONY: smoke
smoke:
	@. $(VENV)/bin/activate && ENV=$(ENV) pytest -m smoke --alluredir=$(REPORT_DIR) -q

# ---------------------------------------------------------
# Allure Reporting
# ---------------------------------------------------------
.PHONY: report
report:
	@echo ">>> Generating Allure HTML report..."
	@allure serve $(REPORT_DIR)

# ---------------------------------------------------------
# Clean Up
# ---------------------------------------------------------
.PHONY: clean
clean:
	@echo ">>> Cleaning up reports, caches, and pyc files..."
	@rm -rf $(REPORT_DIR) .pytest_cache **/__pycache__ .coverage
	@echo ">>> Done."

# ---------------------------------------------------------
# Helpers
# ---------------------------------------------------------
.PHONY: run
run:
	@echo "Usage:"
	@echo "  make install           # Create venv and install dependencies"
	@echo "  make test ENV=dev      # Run all tests in dev environment"
	@echo "  make report            # Open Allure report"
	@echo "  make clean             # Clean temporary files"

# ---------------------------------------------------------
# Format Code
# ---------------------------------------------------------
.PHONY: format check-format

format:
	@echo ">>> Formatting all Python files with Black..."
	@. $(VENV)/bin/activate && black .

check-format:
	@echo ">>> Checking format (no changes will be made)..."
	@. $(VENV)/bin/activate && black --check .
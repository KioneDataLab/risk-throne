.PHONY: help install test lint format clean build release

help:
	@echo "Risk-Throne Framework Development Commands"
	@echo ""
	@echo "install     Install dependencies"
	@echo "test        Run all tests"
	@echo "test-fast   Run quick tests (skip slow ones)"
	@echo "test-cov    Run tests with coverage"
	@echo "lint        Run linters"
	@echo "format      Format code with black"
	@echo "clean       Clean build artifacts"
	@echo "build       Build package"
	@echo "release     Create release (tag required)"

install:
	pip install -r requirements.txt
	pip install -e .[dev]

test:
	pytest tests/ -v

test-fast:
	pytest tests/ -v -m "not slow"

test-cov:
	pytest tests/ -v --cov=instruments --cov=foundry --cov=core --cov-report=html --cov-report=xml

lint:
	flake8 .
	black --check --diff .
	bandit -r instruments/ foundry/ core/

format:
	black .

clean:
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info/
	rm -rf .pytest_cache/
	rm -rf .coverage
	rm -rf htmlcov/
	rm -rf coverage.xml
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

build: clean
	python -m build

release: test build
	@echo "Creating release..."
	@echo "Run: git tag vX.Y.Z && git push origin vX.Y.Z"
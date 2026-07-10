.PHONY: install migrate seed run test lint format check clean

install:
	python -m pip install -r requirements-dev.txt

migrate:
	python manage.py migrate

seed:
	python manage.py seed_demo

run:
	python manage.py runserver

test:
	python manage.py test

lint:
	ruff check .

format:
	ruff format .

check: lint
	ruff format --check .
	python manage.py check
	python manage.py test

clean:
	find . -type d -name __pycache__ -prune -exec rm -rf {} +
	find . -type f -name '*.py[co]' -delete

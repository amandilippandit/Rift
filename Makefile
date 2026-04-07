.PHONY: dev backend frontend install test clean

install:
	pip install -r requirements.txt
	cd frontend && npm install

dev:
	./run.sh

backend:
	uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload

frontend:
	cd frontend && npm run dev

test:
	python -m pytest test_*.py -v

clean:
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	rm -rf frontend/dist
	rm -rf .pytest_cache htmlcov .coverage

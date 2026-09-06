.PHONY: help
.PHONY: up down logs status test

help:
	@echo "Available commands:"
	@echo "  make up       Start platform"
	@echo "  make down     Stop platform"
	@echo "  make logs     Show Docker logs"
	@echo "  make status   Show Docker services"
	@echo "  make test     Run tests"

up:
	docker compose up -d

down:
	docker compose down

logs:
	docker compose logs -f

status:
	docker compose ps

test:
	pytest

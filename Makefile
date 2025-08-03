# AI Prompt Engineer Pro Makefile

.PHONY: help up down build logs ps shell-backend shell-frontend migrate test-backend test-frontend lint format clean

help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

up: ## Start all services
	docker-compose up -d

down: ## Stop all services
	docker-compose down

build: ## Build or rebuild services
	docker-compose build

logs: ## View logs from all services
	docker-compose logs -f

ps: ## List running services
	docker-compose ps

shell-backend: ## Open a shell in the backend container
	docker-compose exec backend bash

shell-frontend: ## Open a shell in the frontend container
	docker-compose exec frontend sh

migrate: ## Run database migrations
	docker-compose exec backend alembic upgrade head

migrate-create: ## Create a new migration (usage: make migrate-create message="description")
	docker-compose exec backend alembic revision --autogenerate -m "$(message)"

test-backend: ## Run backend tests
	docker-compose exec backend pytest

test-frontend: ## Run frontend tests
	docker-compose exec frontend npm test

lint: ## Run linters
	docker-compose exec backend black .
	docker-compose exec backend isort .
	docker-compose exec frontend npm run lint

format: ## Format code
	docker-compose exec backend black .
	docker-compose exec backend isort .
	docker-compose exec frontend npm run format

clean: ## Remove all containers, networks, and volumes
	docker-compose down -v
	rm -rf backend/__pycache__ backend/**/__pycache__
	rm -rf frontend/node_modules frontend/.next

.DEFAULT_GOAL := help
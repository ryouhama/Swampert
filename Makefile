.PHONY: install setup run eval clean help

help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-10s\033[0m %s\n", $$1, $$2}'

install: ## Install dependencies
	uv sync

setup: ## Create .env file from template
	cp .env.example .env
	@echo "Edit .env to set your ANTHROPIC_API_KEY"

run: ## Run interactive mode (usage: make run DOCS=./docs/)
	uv run python -m rag_system.main $(DOCS)

eval: ## Run RAG evaluation with RAGAS
	uv run python evaluation/run_evaluation.py

clean: ## Remove virtual environment and cache
	rm -rf .venv
	rm -rf __pycache__
	rm -rf .pytest_cache
	rm -rf chroma_db
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true

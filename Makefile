# ============================================
# Настройки проекта
# ============================================

# Какой интерпретатор Python использовать
PYTHON       := python

# Основные директории проекта
SRC_DIR      := src
TESTS_DIR    := tests
PACKAGE      := logtool

# Инструменты "гигиены"
BLACK        := black
RUFF         := ruff
PYTEST       := pytest

# Параметры для инструментов
BLACK_FLAGS  := $(SRC_DIR) $(TESTS_DIR)
RUFF_FLAGS   := check $(SRC_DIR) $(TESTS_DIR)
PYTEST_FLAGS := -v

# Цветной вывод (для красоты, не обязательно)
GREEN        := \033[0;32m
YELLOW       := \033[1;33m
RED          := \033[0;31m
NC           := \033[0m  # No Color

# Все цели, которые не являются файлами, помечаем как .PHONY
.PHONY: help format lint test check clean run run-sample


# ============================================
# Основные цели
# ============================================

## Показать список доступных команд
help:
	@echo ""
	@echo "$(YELLOW)Доступные команды Makefile:$(NC)"
	@echo "  $(GREEN)make format$(NC)   - отформатировать код (black)"
	@echo "  $(GREEN)make lint$(NC)     - запустить линтер (ruff)"
	@echo "  $(GREEN)make test$(NC)     - запустить тесты (pytest)"
	@echo "  $(GREEN)make check$(NC)    - формат + линт + тесты"
	@echo "  $(GREEN)make run$(NC)      - запустить CLI без аргументов"
	@echo "  $(GREEN)make run-sample$(NC) - пример запуска CLI c sample.log (позже добавим)"
	@echo "  $(GREEN)make clean$(NC)    - удалить временные файлы (.pyc, кэш pytest)"
	@echo ""

## Отформатировать код с помощью black
format:
	@echo "$(YELLOW)Запуск black...$(NC)"
	$(BLACK) $(BLACK_FLAGS)
	@echo "$(GREEN)Готово: black$(NC)"

## Запустить ruff (линтинг)
lint:
	@echo "$(YELLOW)Запуск ruff...$(NC)"
	$(RUFF) $(RUFF_FLAGS)
	@echo "$(GREEN)Готово: ruff$(NC)"

## Запустить тесты
test:
	@echo "$(YELLOW)Запуск pytest...$(NC)"
	$(PYTEST) $(PYTEST_FLAGS)
	@echo "$(GREEN)Готово: pytest$(NC)"

## Полная проверка: форматирование, линтинг, тесты
check: format lint test
	@echo "$(GREEN)Все проверки прошли успешно ✔$(NC)"


# ============================================
# Вспомогательные цели
# ============================================

## Запустить CLI "как есть"
run:
	@echo "$(YELLOW)Запуск CLI: python -m $(PACKAGE).cli$(NC)"
	PYTHONPATH=$(SRC_DIR) $(PYTHON) -m $(PACKAGE).cli

## Пример запуска CLI с тестовыми данными (добавим позже, когда появятся sample-файлы)
run-sample:
	@echo "$(RED)run-sample пока не настроен (нет sample.log).$(NC)"
	@echo "Добавим, когда появятся примерные данные в каталоге data/."

## Очистить временные файлы (кэш pytest, .pyc и т.п.)
clean:
	@echo "$(YELLOW)Очистка временных файлов...$(NC)"
	find . -name "__pycache__" -type d -exec rm -rf {} + || true
	find . -name ".pytest_cache" -type d -exec rm -rf {} + || true
	find . -name "*.pyc" -delete || true
	@echo "$(GREEN)Готово: clean$(NC)"

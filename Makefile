.PHONY: help up down restart logs build clean ps

help:
	@echo "Доступные команды:"
	@echo "  make up       - Запустить все контейнеры"
	@echo "  make down     - Остановить все контейнеры"
	@echo "  make restart  - Перезапустить все контейнеры"
	@echo "  make logs     - Показать логи"
	@echo "  make build    - Пересобрать образы"
	@echo "  make clean    - Остановить и удалить все (включая данные БД)"
	@echo "  make ps       - Показать статус контейнеров"

up:
	docker-compose up -d --build

down:
	docker-compose down

restart:
	docker-compose restart

logs:
	docker-compose logs -f

build:
	docker-compose build --no-cache

clean:
	docker-compose down -v

ps:
	docker-compose ps


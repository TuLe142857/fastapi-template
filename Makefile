# compose files & env files
DEV_COMPOSE_FILES = -f docker-compose.yml -f docker-compose-dev.yml
DEV_ENV_FILE = --env-file .env.dev

PROD_COMPOSE_FILES = -f docker-compose.yml -f docker-compose-prod.yml
PROD_ENV_FILE = --env-file .env.prod

# build target: dev or prod, default dev
TARGET_ENV ?= $(or $(target), dev)

# verify target
ifeq ($(filter dev prod, $(TARGET_ENV)), )
$(error Invalid target '$(TARGET_ENV)'. Run 'make help')
endif

# DC: docker compose ... command
# DC_EXEC: dokcker compose ... exec command
ifeq ($(TARGET_ENV), dev)
DC = docker compose $(DEV_COMPOSE_FILES) $(DEV_ENV_FILE)
else
DC = docker compose $(PROD_COMPOSE_FILES) $(PROD_ENV_FILE)
endif


DC_EXEC = $(DC) exec -it


# --------------------------------------------------------------
#				COMMAND
# --------------------------------------------------------------
build:
	$(DC) up -d --build

log:
	$(DC) logs $(service) $(if $(service), --no-log-prefix, ) --follow --tail $(if $(tail), $(tail), 100) --timestamps

	
watch:
	$(DC) watch

down:
	$(DC) down

clean:
	$(DC) down -v --rmi local

test:
	$(DC) exec -it backend pytest

enter:
	$(if $(service), , $(error no service provided. Run 'make help'))
	$(DC_EXEC) $(service) $(or  $(command), bash)

enter-backend:
	$(DC_EXEC) backend bash

enter-db:
	$(DC_EXEC) db sh -c 'mysql -u root -p$$MYSQL_ROOT_PASSWORD'

enter-redis:
	$(DC_EXEC) redis sh -c 'redis-cli -u redis://$$REDIS_USER:$$REDIS_PASSWORD@localhost:6379'


# --------------------------------------------------------------
#				HELP
# --------------------------------------------------------------
help:
	@echo "Usage:"
	@echo "  make <command> [options]"
	@echo ""
	@echo "Global options:"
	@echo "  [target=dev|prod]     Project environment (default: dev)"
	@echo ""
	@echo "Commands:"
	@echo "  build   [target=dev|prod]"
	@echo "  log     [target=dev|prod] [service=] [tail=]"
	@echo "  watch   [target=dev|prod]"
	@echo "  down    [target=dev|prod]"
	@echo "  clean   [target=dev|prod]"
	@echo "  test    [target=dev|prod]"
	@echo ""
	@echo "  enter         <service=name> [command=cmd] [target=dev|prod]"
	@echo "  enter-backend [target=dev|prod]"
	@echo "  enter-db      [target=dev|prod]"
	@echo "  enter-redis   [target=dev|prod]"
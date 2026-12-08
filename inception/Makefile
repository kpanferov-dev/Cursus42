LOGIN		= kpanfero
DATA_DIR	= /home/$(LOGIN)/data
COMPOSE		= docker compose -f srcs/docker-compose.yml

all: up

# Make sure the .env file and the secrets exist before starting
check:
	@test -f srcs/.env || (echo "Missing srcs/.env (see DEV_DOC.md)" && exit 1)
	@test -f secrets/db_password.txt || (echo "Missing secrets/db_password.txt" && exit 1)
	@test -f secrets/db_root_password.txt || (echo "Missing secrets/db_root_password.txt" && exit 1)
	@test -f secrets/credentials.txt || (echo "Missing secrets/credentials.txt" && exit 1)

up: check
	mkdir -p $(DATA_DIR)/mariadb $(DATA_DIR)/wordpress
	$(COMPOSE) up -d --build

down:
	$(COMPOSE) down

start:
	$(COMPOSE) start

stop:
	$(COMPOSE) stop

ps:
	$(COMPOSE) ps

logs:
	$(COMPOSE) logs -f

# Remove containers, images, network and docker volumes
clean:
	$(COMPOSE) down --rmi all -v

# Also remove the data stored on the host
fclean: clean
	sudo rm -rf $(DATA_DIR)/mariadb $(DATA_DIR)/wordpress
	docker system prune -af

re: fclean all

.PHONY: all check up down start stop ps logs clean fclean re

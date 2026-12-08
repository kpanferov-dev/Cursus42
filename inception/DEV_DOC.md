# Developer Documentation

This document explains how to set up, build and manage the project as a developer.

## 1. Set up the environment from scratch

### Prerequisites

- A Debian virtual machine (VirtualBox, 2 CPUs, 4 GB RAM, 30 GB disk)
- `sudo`, `git`, `make`, `curl`
- Docker Engine and the Docker Compose plugin
  (installed from the official Docker repository: https://docs.docker.com/engine/install/debian/)
- Your user in the `docker` group:
  ```bash
  sudo usermod -aG docker $USER   # then log out and log in again
  ```

### Domain name

Point the domain to the VM itself:

```bash
echo "127.0.0.1 kpanfero.42.fr" | sudo tee -a /etc/hosts
```

### Clone the repository

```bash
git clone <repository-url> ~/inception
cd ~/inception
```

### Configuration files (not in git)

`srcs/.env` and `secrets/` are listed in `.gitignore`, so they must be created by hand
after cloning.

**`srcs/.env`** (non-secret settings):

```
DOMAIN_NAME=kpanfero.42.fr

# MariaDB
MYSQL_DATABASE=wordpress
MYSQL_USER=wpuser

# WordPress
WP_TITLE=Inception
WP_ADMIN_USER=kpanfero
WP_ADMIN_EMAIL=kpanfero@student.42madrid.com
WP_USER=kpanfero_author
WP_USER_EMAIL=kpanfero_author@student.42madrid.com
```

The administrator name must not contain `admin` / `Admin` / `administrator`.

**`secrets/`** (passwords, one value per file):

```bash
mkdir -p secrets
echo "your_db_password"      > secrets/db_password.txt
echo "your_db_root_password" > secrets/db_root_password.txt
printf "WP_ADMIN_PASSWORD=your_admin_password\nWP_USER_PASSWORD=your_user_password\n" \
    > secrets/credentials.txt
```

Avoid spaces, quotes, `$` and `\` in passwords.

## 2. Build and launch

```bash
make
```

The `Makefile` checks that `.env` and the secrets exist, creates
`/home/kpanfero/data/mariadb` and `/home/kpanfero/data/wordpress`, then runs:

```bash
docker compose -f srcs/docker-compose.yml up -d --build
```

Docker Compose builds one image per service from `srcs/requirements/<service>/Dockerfile`
(image names: `mariadb:inception`, `wordpress:inception`, `nginx:inception`) and starts
them in order: mariadb → wordpress → nginx.

On first start:
1. **mariadb** (`tools/init.sh`) initializes the data directory, creates the database and
   the user, and sets the root password.
2. **wordpress** (`tools/setup.sh`) waits for MariaDB, downloads WordPress with WP-CLI,
   creates `wp-config.php`, installs the site and creates the two users.
3. **nginx** (`tools/start.sh`) generates the self-signed certificate and starts serving
   HTTPS on port 443.

## 3. Manage containers and volumes

### Makefile targets

| Target | Effect |
|---|---|
| `make` / `make up` | Build images and start containers |
| `make down` | Stop and remove containers and network |
| `make stop` / `make start` | Stop / restart existing containers |
| `make ps` | Container status |
| `make logs` | Follow logs of all services |
| `make clean` | `down` + remove images and Docker volumes |
| `make fclean` | `clean` + delete the data in `/home/kpanfero/data` + `docker system prune -af` |
| `make re` | `fclean` then `all` |

### Useful Docker commands

```bash
docker ps                                  # running containers
docker logs -f wordpress                   # logs of one container
docker exec -it wordpress bash             # shell inside a container
docker exec -it mariadb mysql -u root -p   # MariaDB client
docker network inspect inception           # network and container IPs
docker volume ls                           # volumes
docker volume inspect wordpress_data       # where the data is stored
docker compose -f srcs/docker-compose.yml build --no-cache nginx   # rebuild one image
```

## 4. Where data is stored and how it persists

| Volume | Mounted in container at | Stored on the host at |
|---|---|---|
| `mariadb_data` | `mariadb:/var/lib/mysql` | `/home/kpanfero/data/mariadb` |
| `wordpress_data` | `wordpress:/var/www/html` and `nginx:/var/www/html` | `/home/kpanfero/data/wordpress` |

Both are **named Docker volumes** (`local` driver with `driver_opts` pointing to the
host directory). Because the data lives on the host, it survives `make down`,
container crashes, image rebuilds and VM reboots.

The init scripts only run the setup when the volume is empty (no database folder /
no `wp-config.php`), so existing data is never overwritten.

To start again from a clean state:

```bash
make fclean
make
```

## 5. Project structure

```
.
├── Makefile
├── README.md / USER_DOC.md / DEV_DOC.md
├── secrets/                     # git-ignored
│   ├── credentials.txt
│   ├── db_password.txt
│   └── db_root_password.txt
└── srcs/
    ├── .env                     # git-ignored
    ├── docker-compose.yml
    └── requirements/
        ├── mariadb/   (Dockerfile, conf/50-server.cnf, tools/init.sh)
        ├── wordpress/ (Dockerfile, conf/www.conf,      tools/setup.sh)
        └── nginx/     (Dockerfile, conf/nginx.conf,    tools/start.sh)
```

# User Documentation

This document explains how to use the Inception stack as an end user or administrator.

## Services provided

| Service | Role | Reachable from outside? |
|---|---|---|
| **NGINX** | Web server, HTTPS only (TLSv1.2 / TLSv1.3), port 443 | Yes, the only entrypoint |
| **WordPress + php-fpm** | The website and its administration panel | No, only through NGINX |
| **MariaDB** | Database storing posts, users, settings | No, only from WordPress |

## Start and stop the project

All commands are run from the root of the repository (`~/inception`) inside the VM.

| Action | Command |
|---|---|
| Build and start everything | `make` |
| Stop the containers (keep them) | `make stop` |
| Start stopped containers again | `make start` |
| Stop and remove the containers (data is kept) | `make down` |
| Remove everything, **including all website data** | `make fclean` |

## Access the website

- Website: **https://kpanfero.42.fr**
- Administration panel: **https://kpanfero.42.fr/wp-admin**

The TLS certificate is self-signed, so the browser shows a security warning the first time.
Click **Advanced → Accept the Risk and Continue**.

> `kpanfero.42.fr` only works inside the VM, because it points to `127.0.0.1` in `/etc/hosts`.

## Credentials

| What | User name | Password |
|---|---|---|
| WordPress administrator | `WP_ADMIN_USER` in `srcs/.env` | `WP_ADMIN_PASSWORD` in `secrets/credentials.txt` |
| WordPress author (second user) | `WP_USER` in `srcs/.env` | `WP_USER_PASSWORD` in `secrets/credentials.txt` |
| Database user | `MYSQL_USER` in `srcs/.env` | `secrets/db_password.txt` |
| Database root | `root` | `secrets/db_root_password.txt` |

These files are **not stored in git**. Keep them private.

To change a password: edit the file, then reset the data with `make fclean` and `make`
(passwords are only applied when the database and WordPress are first created).
WordPress user passwords can also be changed from the admin panel (**Users → Profile**).

## Check that the services are running

```bash
make ps                          # all 3 containers should be "Up"
make logs                        # live logs of all services (Ctrl+C to quit)
docker logs mariadb              # logs of one service
curl -k https://kpanfero.42.fr     # should print the HTML of the website
curl http://kpanfero.42.fr         # should FAIL: port 80 is closed
```

Check the database from inside its container:

```bash
docker exec -it mariadb mysql -u root -p
# then, in the MariaDB prompt:
SHOW DATABASES;
SELECT user, host FROM mysql.user;
```

If a container shows `Restarting`, read its logs with `docker logs <name>`.

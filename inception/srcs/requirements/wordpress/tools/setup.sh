#!/bin/bash
set -e

# Passwords come from Docker secrets
DB_PASSWORD=$(cat /run/secrets/db_password)
. /run/secrets/credentials   # defines WP_ADMIN_PASSWORD and WP_USER_PASSWORD

cd /var/www/html

# No wait loop needed: docker-compose starts this container only
# once the mariadb healthcheck reports "healthy".

# First start only: the volume does not contain WordPress yet
if [ ! -f wp-config.php ]; then
    echo "[wordpress] First start: installing WordPress..."

    wp core download --allow-root

    wp config create --allow-root \
        --dbname="${MYSQL_DATABASE}" \
        --dbuser="${MYSQL_USER}" \
        --dbpass="${DB_PASSWORD}" \
        --dbhost="mariadb:3306"

    wp core install --allow-root \
        --url="https://${DOMAIN_NAME}" \
        --title="${WP_TITLE}" \
        --admin_user="${WP_ADMIN_USER}" \
        --admin_password="${WP_ADMIN_PASSWORD}" \
        --admin_email="${WP_ADMIN_EMAIL}" \
        --skip-email

    wp user create --allow-root \
        "${WP_USER}" "${WP_USER_EMAIL}" \
        --role=author \
        --user_pass="${WP_USER_PASSWORD}"

    chown -R www-data:www-data /var/www/html
    echo "[wordpress] Installation done."
fi

# exec: php-fpm replaces this script and becomes PID 1 (-F = foreground)
exec php-fpm8.2 -F

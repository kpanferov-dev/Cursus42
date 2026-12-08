#!/bin/bash
set -e

# Self-signed TLS certificate for our domain (created once)
if [ ! -f /etc/nginx/ssl/inception.crt ]; then
    openssl req -x509 -nodes -days 365 -newkey rsa:2048 \
        -keyout /etc/nginx/ssl/inception.key \
        -out /etc/nginx/ssl/inception.crt \
        -subj "/C=ES/L=Madrid/O=42/CN=${DOMAIN_NAME}"
fi

# Put the domain name from .env into the nginx config
sed -i "s/DOMAIN_NAME_PLACEHOLDER/${DOMAIN_NAME}/" /etc/nginx/conf.d/inception.conf

# exec + "daemon off": nginx stays in the foreground as PID 1
exec nginx -g "daemon off;"

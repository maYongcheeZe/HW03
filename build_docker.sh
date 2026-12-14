#!/bin/sh
app="docker.test"
docker rm -f ${app} 2>/dev/null || true
[ -e "$PWD"/.env.dev ] && . "$PWD"/.env.dev
# remove old container so rebuild never collides
docker build -t ${app} .
docker run -p 56733:8000 -d \
    --name=${app} \
    -e FLASK_DEBUG=${FLASK_DEBUG} \
    -v "$PWD":/flask_app ${app}

#!/bin/bash

cd docker/
case "$1" in
  dev)
    docker compose -f docker-compose.yml -f docker-compose.dev.yml up -d --build
    ;;
  run)
    docker compose up -d --build
    ;;
  down)
    docker compose down
    ;;
  logs)
    docker compose logs -f
    ;;
  status)
    docker compose ps
    ;;
  *)
    echo "Usage: $0 {dev|run|down|logs|status}"
    exit 1
esac

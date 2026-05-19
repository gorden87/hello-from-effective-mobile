# Простой HTTP-сервер с Nginx reverse proxy

Проект демонстрирует простой HTTP-сервер на Python, спрятанный за Nginx reverse proxy. Сервер отвечает на корневой путь текстом "Hello from Effective Mobile!". Архитектура построена с использованием Docker и Docker Compose.

## Архитектура

Система состоит из двух сервисов:

1. **Backend** – Python HTTP-сервер на базе `http.server`, слушающий порт 8080 внутри контейнера.
2. **Nginx** – reverse proxy, принимающий HTTP-запросы на порт 80 и проксирующий их на backend.

Сервисы общаются через внутреннюю docker-сеть `app-network`. Backend недоступен с хоста, доступен только через Nginx.

### Схема взаимодействия (текстовая)

```
Пользователь
    |
    v
[Порт 80 хоста] ← Nginx (контейнер nginx-reverse-proxy)
    |
    v
[Порт 8080 внутренней сети] ← Backend (контейнер python-http-server)
```

## Используемые технологии

- **Python 3.11** – язык реализации backend-сервера.
- **Nginx (Alpine)** – reverse proxy.
- **Docker** – контейнеризация.
- **Docker Compose** – оркестрация многоконтейнерного приложения.

## Требования

- Установленный Docker и Docker Compose (или Docker с поддержкой Compose V2).
- Доступ к интернету для загрузки образов.

## Пошаговая инструкция запуска

1. Клонируйте репозиторий (если нужно) и перейдите в директорию проекта.

2. Убедитесь, что файлы `docker-compose.yml`, `backend/Dockerfile`, `backend/app.py`, `nginx/nginx.conf` и `.env` присутствуют.

3. Запустите сборку и запуск контейнеров:
   
   docker compose up -d --build
   
4. Дождитесь завершения сборки и запуска контейнеров. Проверьте статус:
   
   docker compose ps
   
5. Приложение будет доступно по адресу [http://localhost](http://localhost).

## Проверка работоспособности

Выполните команду:

curl http://localhost/

Ожидаемый ответ:

Hello from Effective Mobile!

Также можно проверить статус проксирования несуществующего пути (должен вернуть 404):

curl -I http://localhost/notfound


## Остановка и очистка

Остановите и удалите контейнеры, сети:

docker compose down


Для полной очистки (удаление образов) используйте:

docker compose down --rmi all


## Конфигурация

### Переменные окружения

Настройки можно изменить в файле `.env`:

- `NGINX_HOST_PORT` – порт на хосте для Nginx (по умолчанию 80).
- `BACKEND_PORT` – внутренний порт backend (по умолчанию 8080).
- `NGINX_IMAGE` – образ Nginx (по умолчанию `nginx:alpine`).
- `PYTHON_IMAGE` – образ Python (по умолчанию `python:3.11-alpine`).
- `BACKEND_CONTAINER_NAME` – имя контейнера backend.
- `NGINX_CONTAINER_NAME` – имя контейнера nginx.
- `NETWORK_NAME` – имя docker-сети.

### Файлы

- `backend/app.py` – исходный код HTTP-сервера.
- `backend/Dockerfile` – инструкция сборки образа backend.
- `nginx/nginx.conf` – конфигурация Nginx.
- `docker-compose.yml` – описание сервисов и сети.

## Особенности реализации

- Backend запускается от непривилегированного пользователя `appuser`.
- Nginx скрывает свою версию (`server_tokens off`).
- Передаются стандартные заголовки проксирования (X-Real-IP, X-Forwarded-For и др.).
- Используется отдельная docker-сеть, backend недоступен с хоста.
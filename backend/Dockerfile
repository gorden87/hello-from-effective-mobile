# Используем официальный образ Python Alpine как базовый (минимальный размер)
ARG PYTHON_IMAGE=python:3.11-alpine
FROM ${PYTHON_IMAGE}

# Устанавливаем рабочую директорию
WORKDIR /app

# Копируем исходный код
COPY app.py .

# Создаём непривилегированного пользователя
RUN addgroup -S appgroup && adduser -S appuser -G appgroup

# Меняем владельца файлов
RUN chown -R appuser:appgroup /app

# Переключаемся на непривилегированного пользователя
USER appuser

# Порт, который использует приложение
EXPOSE 8080

# Запускаем приложение
CMD ["python", "app.py"]
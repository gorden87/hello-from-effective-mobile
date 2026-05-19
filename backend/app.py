#!/usr/bin/env python3
"""
Простой HTTP-сервер, который отвечает на путь / текстом "Hello from Effective Mobile!".
Слушает порт 8080.
"""

import http.server
import socketserver
import sys

PORT = 8080

def handle_request(self):
    """Обрабатывает GET-запросы."""
    if self.path == '/':
        self.send_response(200)
        self.send_header('Content-Type', 'text/plain; charset=utf-8')
        self.send_header('Cache-Control', 'no-cache')
        self.end_headers()
        self.wfile.write(b"Hello from Effective Mobile!")
    else:
        self.send_response(404)
        self.send_header('Content-Type', 'text/plain; charset=utf-8')
        self.end_headers()
        self.wfile.write(b"Not Found")

# Создаём класс-обработчик, подменяя его метод do_GET
class Handler(http.server.BaseHTTPRequestHandler):
    do_GET = handle_request

def run_server():
    """Запускает HTTP-сервер."""
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print(f"Сервер запущен на порту {PORT}")
        print(f"Доступен по адресу http://localhost:{PORT}/")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nСервер остановлен.")
            httpd.server_close()
            sys.exit(0)

if __name__ == "__main__":
    run_server()
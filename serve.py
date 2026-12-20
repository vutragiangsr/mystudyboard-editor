#!/usr/bin/env python3
"""Chạy trình soạn ghi chú: python serve.py
- Không cho trình duyệt nhớ (cache) trang cũ, nên cập nhật bản mới là thấy ngay.
- Nếu cổng 8765 đang bị một server cũ chiếm thì tự dùng cổng khác.
"""
import functools
import http.server
import socket
import webbrowser
from pathlib import Path

EDITOR = Path(__file__).resolve().parent


class NoCacheHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store, must-revalidate")
        self.send_header("Expires", "0")
        super().end_headers()

    def log_message(self, *args):
        pass  # bớt chữ trong cửa sổ dòng lệnh


def free_port(start=8765):
    for p in range(start, start + 50):
        with socket.socket() as s:
            if s.connect_ex(("127.0.0.1", p)) != 0:
                return p
    raise SystemExit("Không tìm được cổng trống.")


def main():
    port = free_port()
    handler = functools.partial(NoCacheHandler, directory=str(EDITOR))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", port), handler)
    url = f"http://localhost:{port}/index.html"
    print(f"Trình soạn đang chạy tại {url}")
    print(f"Đang phục vụ thư mục: {EDITOR}")
    print("Giữ cửa sổ này mở trong lúc học. Nhấn Ctrl+C để tắt.")
    webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()

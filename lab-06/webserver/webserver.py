from http.server import BaseHTTPRequestHandler, HTTPServer
from os import getenv

congWeb = int(getenv("LAB6_PORT", "8080"))


class XuLyWeb(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            noiDungChu, maTrangThai = "Hello, this is a simple web server!", 200
        elif self.path == "/admin":
            noiDungChu, maTrangThai = "Welcome to the admin page!", 200
        else:
            noiDungChu, maTrangThai = "Page not found", 404
        duLieuByte = noiDungChu.encode("utf-8")
        self.send_response(maTrangThai)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(duLieuByte)))
        self.end_headers()
        self.wfile.write(duLieuByte)


with HTTPServer(("127.0.0.1", congWeb), XuLyWeb) as mayChu:
    print(f"Server listening: http://127.0.0.1:{congWeb}", flush=True)
    try:
        mayChu.serve_forever()
    except KeyboardInterrupt:
        print("Server stopped.")

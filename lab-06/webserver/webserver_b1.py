from http.server import BaseHTTPRequestHandler, HTTPServer
from os import getenv

congWeb = int(getenv("LAB6_PORT", "8080"))


class XuLyWeb(BaseHTTPRequestHandler):
    def do_GET(self):
        noiDung = b"Hello, this is a simple web server!"
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write(noiDung)


with HTTPServer(("127.0.0.1", congWeb), XuLyWeb) as mayChu:
    print(f"Server listening: http://127.0.0.1:{congWeb}", flush=True)
    try:
        mayChu.serve_forever()
    except KeyboardInterrupt:
        print("Server stopped.")

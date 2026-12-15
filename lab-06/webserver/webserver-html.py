from http.server import BaseHTTPRequestHandler, HTTPServer
from os import getenv
from pathlib import Path

congWeb = int(getenv("LAB6_PORT", "8080"))
thuMucWeb = Path(__file__).resolve().parent
dsTrang = {"/": "index.html", "/admin": "admin.html"}


class XuLyWeb(BaseHTTPRequestHandler):
    def do_GET(self):
        tenTapTin = dsTrang.get(self.path)
        if tenTapTin is None:
            duLieuByte = b"Page not found"
            maTrangThai = 404
            kieuNoiDung = "text/plain; charset=utf-8"
        else:
            duLieuByte = (thuMucWeb / tenTapTin).read_bytes()
            maTrangThai = 200
            kieuNoiDung = "text/html; charset=utf-8"
        self.send_response(maTrangThai)
        self.send_header("Content-Type", kieuNoiDung)
        self.send_header("Content-Length", str(len(duLieuByte)))
        self.end_headers()
        self.wfile.write(duLieuByte)


with HTTPServer(("127.0.0.1", congWeb), XuLyWeb) as mayChu:
    print(f"Server listening: http://127.0.0.1:{congWeb}", flush=True)
    try:
        mayChu.serve_forever()
    except KeyboardInterrupt:
        print("Server stopped.")

import socket
from os import getenv

diaChiDich = "127.0.0.1"
congWeb = int(getenv("LAB6_PORT", "8080"))
dsCong = [80, 443, congWeb]

for soCong in dsCong:
    try:
        with socket.create_connection((diaChiDich, soCong), timeout=3):
            print(f"{diaChiDich}:{soCong} OPEN")
    except ConnectionRefusedError:
        print(f"{diaChiDich}:{soCong} CLOSED (refused)")
    except OSError as loiKetNoi:
        print(f"{diaChiDich}:{soCong} UNKNOWN ({loiKetNoi})")

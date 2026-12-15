from pathlib import Path
import os
import sys

print("Python:", sys.version.split()[0])
print("Dang dung:", sys.executable)

try:
    import psutil
    import requests
    import scapy
    import telegram
except ModuleNotFoundError as loiThieu:
    print("[LOI] Thieu thu vien:", loiThieu.name)
    print("Quay lai Muc 1.3, Buoc 2.")
    raise SystemExit(1)

print("[OK] Thu vien: scapy", scapy.__version__)
print("[OK] requests:", requests.__version__)
print("[OK] psutil:", psutil.__version__)
print("[OK] telegram:", telegram.__version__)

if sys.platform == "win32":
    thuMucGoc = Path(os.environ.get("SystemRoot", r"C:\Windows"))
    if (thuMucGoc / "System32" / "Npcap").is_dir():
        print("[OK] Da cai Npcap")
    else:
        print("[LOI] Chua thay Npcap. Xem Muc 1.2, Buoc 4.")

from scapy.all import conf

cardLoopback = None
for cardMang in conf.ifaces.values():
    if "npf_loopback" in cardMang.network_name.lower() or cardMang.name == "lo":
        cardLoopback = cardMang
        break

if cardLoopback is not None:
    print("[OK] Card Loopback:", cardLoopback.name)
else:
    print("[LOI] Khong thay Loopback. Xem Muc 1.2.")

try:
    giaoDien, ipMay, congGateway = conf.route.route("0.0.0.0")
    cardChinh = conf.ifaces.dev_from_networkname(giaoDien)
    print("[i] Card dang vao mang:", cardChinh.name)
    print("[i] IP may nay:", ipMay, "| Gateway:", congGateway)
except (ValueError, OSError, KeyError):
    print("[i] Chua xac dinh card mang. Kiem tra ket noi.")

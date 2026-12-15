from os import getenv
from scapy.all import IP, TCP, conf, sniff

congWeb = int(getenv("LAB6_PORT", "8080"))

cardLoopback = None
for cardMang in conf.ifaces.values():
    if "npf_loopback" in cardMang.network_name.lower() or cardMang.name == "lo":
        cardLoopback = cardMang
        break

if cardLoopback is None:
    raise SystemExit("Khong thay Loopback. Kiem tra Npcap.")


def hienThiGoi(goiTin):
    if IP in goiTin and TCP in goiTin:
        lopIp, lopTcp = goiTin[IP], goiTin[TCP]
        print(f"{lopIp.src}:{lopTcp.sport} -> {lopIp.dst}:{lopTcp.dport} "
              f"Flags={lopTcp.flags} Len={len(goiTin)}", flush=True)


print("Dang nghe tren card:", cardLoopback.name)
boLocBpf = f"tcp and port {congWeb} and host 127.0.0.1"
sniff(iface=cardLoopback, filter=boLocBpf, prn=hienThiGoi,
      timeout=30, count=20, store=False,
      started_callback=lambda: print(
          f"Listening for local TCP {congWeb} (30 seconds)...", flush=True))
print("Capture finished.")

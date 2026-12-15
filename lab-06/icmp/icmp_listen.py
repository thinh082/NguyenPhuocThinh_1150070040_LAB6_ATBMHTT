from pathlib import Path
from scapy.all import ICMP, IP, conf, sniff, wrpcap

tapTinGoc = Path(__file__).with_name("icmp_original.pcap")
tapTinGoc.unlink(missing_ok=True)

cardLoopback = None
for cardMang in conf.ifaces.values():
    if "npf_loopback" in cardMang.network_name.lower() or cardMang.name == "lo":
        cardLoopback = cardMang
        break

if cardLoopback is None:
    raise SystemExit("Khong thay Loopback. Kiem tra Npcap.")


def hienThiGoi(goiTin):
    if IP in goiTin and ICMP in goiTin:
        lopIp, lopIcmp = goiTin[IP], goiTin[ICMP]
        print(f"{lopIp.src} -> {lopIp.dst} | Type={lopIcmp.type} "
              f"Code={lopIcmp.code} ID={lopIcmp.id} Seq={lopIcmp.seq}", flush=True)


print("Dang nghe tren card:", cardLoopback.name)
dsGoi = sniff(iface=cardLoopback, filter="icmp and host 127.0.0.1",
              prn=hienThiGoi, timeout=30, count=6,
              started_callback=lambda: print(
                  "Waiting for local ping (30 seconds)...", flush=True))

dsYeuCau = [g for g in dsGoi if IP in g and ICMP in g and g[ICMP].type == 8]
if dsYeuCau:
    wrpcap(str(tapTinGoc), [dsYeuCau[0][IP]])
    print("Saved:", tapTinGoc.name)
else:
    print("No echo request captured.")

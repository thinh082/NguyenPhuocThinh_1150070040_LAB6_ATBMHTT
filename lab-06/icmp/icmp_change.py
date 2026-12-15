from pathlib import Path
from scapy.all import ICMP, IP, Raw, rdpcap, wrpcap

thuMucIcmp = Path(__file__).resolve().parent
tapTinGoc = thuMucIcmp / "icmp_original.pcap"
tapTinDaSua = thuMucIcmp / "icmp_modified.pcap"
tapTinDaSua.unlink(missing_ok=True)

if tapTinGoc.exists():
    dsGoi = rdpcap(str(tapTinGoc))
    if not dsGoi or IP not in dsGoi[0]:
        raise SystemExit("Tep pcap khong hop le. Bat lai ping.")
    goiGoc = dsGoi[0][IP]
    if ICMP not in goiGoc or goiGoc[ICMP].type != 8:
        raise SystemExit("Can goi Echo Request. Bat lai ping.")
    if goiGoc.src != "127.0.0.1" or goiGoc.dst != "127.0.0.1":
        raise SystemExit("Chi dung goi ping loopback cua Lab 6.")
    print("Source: captured local echo request")
else:
    # Goi tao trong RAM, khong gui len mang
    goiGoc = IP(src="127.0.0.1", dst="127.0.0.1") / ICMP() / Raw(b"LAB6")
    print("Source: offline practice packet")

goiDaSua = goiGoc.copy()
goiDaSua[ICMP].remove_payload()
goiDaSua[ICMP].add_payload(Raw(load=b"LAB6_MODIFIED"))
del goiDaSua[IP].len
del goiDaSua[IP].chksum
del goiDaSua[ICMP].chksum
goiDaSua = IP(bytes(goiDaSua))

print("Original payload:", bytes(goiGoc[ICMP].payload))
print("Modified payload:", bytes(goiDaSua[ICMP].payload))
print("Source and destination remain unchanged.")
goiDaSua.show()
wrpcap(str(tapTinDaSua), [goiDaSua])
print("Saved: icmp_modified.pcap (not transmitted)")

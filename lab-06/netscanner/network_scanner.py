from scapy.all import ARP, Ether, conf, srp
import requests

try:
    giaoDien, ipMay, congGateway = conf.route.route("0.0.0.0")
    cardMang = conf.ifaces.dev_from_networkname(giaoDien)
except (ValueError, OSError, KeyError):
    raise SystemExit("Khong tim thay card mang.")

print("Card mang dang dung:", cardMang.name)
print("IP cua may nay     :", ipMay)
print("Gateway (dich)     :", congGateway)
if congGateway == "0.0.0.0":
    raise SystemExit("Hay ket noi hotspot dien thoai.")

xacNhanMang = input("Mang rieng cua ban (hotspot/Wi-Fi nha)? (y/N): ")
if xacNhanMang.strip().lower() != "y":
    raise SystemExit("Dung lai. Chi chay tren mang cua minh.")

traCuuHang = input("Tra cuu hang qua Internet? (y/N): ")

# Chi hoi MAC cua dung gateway da xac nhan
goiHoiArp = Ether(dst="ff:ff:ff:ff:ff:ff") / ARP(pdst=congGateway)
dsTraLoi, _ = srp(goiHoiArp, iface=giaoDien, timeout=3, verbose=False)

print("Devices on the local network:")
if not dsTraLoi:
    print("No ARP reply")

for _, goiTraLoi in dsTraLoi:
    tenHang = "Skipped"
    if traCuuHang.strip().lower() == "y":
        tenHang = "Unknown"
        try:
            ketQuaHttp = requests.get("https://api.macvendors.com/" + goiTraLoi.hwsrc, timeout=5)
            if ketQuaHttp.status_code == 200:
                tenHang = ketQuaHttp.text.strip()
        except requests.RequestException:
            pass
    print(f"IP: {goiTraLoi.psrc}, MAC: {goiTraLoi.hwsrc}, Vendor: {tenHang}")

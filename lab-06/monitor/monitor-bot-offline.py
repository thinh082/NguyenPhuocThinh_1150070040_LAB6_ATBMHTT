import time
import psutil

# Kiem tra noi dung ban tin tai may, khong gui Telegram
for luotDo in range(3):
    mucCpu = psutil.cpu_percent(interval=1)
    mucRam = psutil.virtual_memory().percent
    noiDungTin = f"Lab 6 | Sample {luotDo + 1}\nCPU: {mucCpu:.1f}%\nRAM: {mucRam:.1f}%"
    print("Local:", noiDungTin.replace("\n", " | "), flush=True)
    if luotDo < 2:
        time.sleep(60)

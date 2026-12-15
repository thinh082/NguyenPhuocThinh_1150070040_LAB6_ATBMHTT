import psutil

phanTramCpu = psutil.cpu_percent(interval=1)
phanTramRam = psutil.virtual_memory().percent
print("CPU:", phanTramCpu, "%")
print("RAM:", phanTramRam, "%")

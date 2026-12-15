import logging
import platform
import time
from pathlib import Path
import psutil

tapTinLog = Path(__file__).with_name("system_monitor.log")
logging.basicConfig(filename=tapTinLog, level=logging.INFO,
                    filemode="w",
                    format="%(asctime)s %(message)s", encoding="utf-8")

try:
    for luotDo in range(3):
        dsDong = [
            f"--- Sample {luotDo + 1} ---",
            f"CPU: {psutil.cpu_percent(interval=1):.1f}%",
            f"Memory: {psutil.virtual_memory().percent:.1f}%",
            f"OS: {platform.system()} {platform.release()}",
            f"Python: {platform.python_version()}",
            f"Disk: {psutil.disk_usage(Path.home().anchor).percent:.1f}%",
        ]
        mangIo = psutil.net_io_counters()
        if mangIo is not None:
            dsDong.append(f"Network: sent={mangIo.bytes_sent}, recv={mangIo.bytes_recv}")
        else:
            dsDong.append("Network: unavailable")
        dsDong.append("Processes (up to 5):")
        for tienTrinh in list(psutil.process_iter(["pid", "name"]))[:5]:
            dsDong.append(f"  PID={tienTrinh.info['pid']} Name={tienTrinh.info['name']}")

        for dong in dsDong:
            print(dong, flush=True)
            logging.info(dong)

        if luotDo < 2:
            time.sleep(10)
    print("Saved:", tapTinLog.name)
except KeyboardInterrupt:
    print("Stopped by user.")

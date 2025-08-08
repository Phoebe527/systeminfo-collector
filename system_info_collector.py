import platform
import psutil
import socket
import json
from datetime import datetime

def get_os_info():
    return {
        "System": platform.system(),
        "Node Name": platform.node(),
        "Release": platform.release(),
        "Version": platform.version(),
        "Machine": platform.machine(),
        "Processor": platform.processor()
    }

def get_cpu_info():
    return {
        "Physical cores": psutil.cpu_count(logical=False),
        "Total cores": psutil.cpu_count(logical=True),
        "Max Frequency": f"{psutil.cpu_freq().max:.2f} Mhz",
        "Current Usage": f"{psutil.cpu_percent()}%"
    }

def get_memory_info():
    mem = psutil.virtual_memory()
    return {
        "Total": f"{mem.total / (1024 ** 3):.2f} GB",
        "Used": f"{mem.used / (1024 ** 3):.2f} GB",
        "Available": f"{mem.available / (1024 ** 3):.2f} GB",
        "Usage": f"{mem.percent}%"
    }

def get_disk_info():
    disk_info = []
    partitions = psutil.disk_partitions()
    for p in partitions:
        try:
            usage = psutil.disk_usage(p.mountpoint)
            disk_info.append({
                "Device": p.device,
                "Mountpoint": p.mountpoint,
                "Filesystem": p.fstype,
                "Total": f"{usage.total / (1024 ** 3):.2f} GB",
                "Used": f"{usage.used / (1024 ** 3):.2f} GB",
                "Free": f"{usage.free / (1024 ** 3):.2f} GB",
                "Usage": f"{usage.percent}%"
            })
        except PermissionError:
            continue
    return disk_info

def get_user_sessions():
    return [u.name for u in psutil.users()]

def get_open_ports():
    ports = []
    conns = psutil.net_connections()
    for c in conns:
        if c.status == "LISTEN":
            try:
                ports.append({
                    "Port": c.laddr.port,
                    "Protocol": "TCP" if c.type == socket.SOCK_STREAM else "UDP",
                    "PID": c.pid
                })
            except Exception:
                continue
    return ports

def collect_all_info():
    return {
        "Scan Time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "OS Info": get_os_info(),
        "CPU Info": get_cpu_info(),
        "Memory Info": get_memory_info(),
        "Disk Info": get_disk_info(),
        "Logged-in Users": get_user_sessions(),
        "Open Ports": get_open_ports()
    }

if __name__ == "__main__":
    info = collect_all_info()
    filename = f"sysinfo_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(filename, 'w') as f:
        json.dump(info, f, indent=4)
    print(f"\n[✓] System information saved to: {filename}")

import socket
import subprocess
import platform
from datetime import datetime

# Ping function
def ping(ip):
    param = "-n" if platform.system().lower() == "windows" else "-c"
    command = ["ping", param, "1", ip]

    result = subprocess.run(command, stdout=subprocess.DEVNULL)
    return result.returncode == 0

# Get hostname
def get_hostname(ip):
    try:
        return socket.gethostbyaddr(ip)[0]
    except:
        return "Unknown"

# Scan network
def scan_network(base_ip):
    active_devices = []

    print("\nScanning network...\n")

    for i in range(1, 255):
        ip = f"{base_ip}.{i}"

        if ping(ip):
            hostname = get_hostname(ip)
            print(f"[ACTIVE] {ip} - {hostname}")
            active_devices.append((ip, hostname))

    return active_devices

# Save results
def save_results(devices):
    filename = "scan_report.txt"

    with open(filename, "w") as f:
        f.write("Network Scan Report\n")
        f.write(str(datetime.now()) + "\n\n")

        for ip, host in devices:
            f.write(f"{ip} - {host}\n")

    print(f"\nResults saved in {filename}")

# Main
if __name__ == "__main__":
    print("=== LAN Network Scanner ===")
    print("Example IP Range: 192.168.1")

    base_ip = input("Enter first 3 parts of IP: ")

    devices = scan_network(base_ip)

    if devices:
        save_results(devices)
    else:
        print("No active devices found.")
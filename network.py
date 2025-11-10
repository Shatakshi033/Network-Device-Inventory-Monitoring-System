import os
import platform
import subprocess
from datetime import datetime

# Function to ping a host
def ping_host(ip):
    param = '-n' if platform.system().lower() == 'windows' else '-c'
    command = ['ping', param, '1', ip]
    result = subprocess.call(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return result == 0

# Function to scan a range of IPs
def scan_network(start_ip, end_ip):
    start = int(start_ip.split('.')[-1])
    end = int(end_ip.split('.')[-1])
    base_ip = '.'.join(start_ip.split('.')[:-1]) + '.'

    active_devices = []
    print("\n🔍 Scanning network, please wait...\n")

    for i in range(start, end + 1):
        ip = base_ip + str(i)
        if ping_host(ip):
            print(f"[+] Device Active: {ip}")
            active_devices.append(ip)
        else:
            print(f"[-] No Response: {ip}")

    return active_devices

# Function to log results in a file
def save_results(devices):
    filename = "network_inventory_log.txt"
    with open(filename, "a") as f:
        f.write(f"\n--- Scan Report: {datetime.now()} ---\n")
        for device in devices:
            f.write(f"Active Device: {device}\n")
    print(f"\n📁 Results saved in {filename}")

# Main function
def main():
    print("=== Network Device Inventory & Monitoring System ===")
    start_ip = input("Enter Start IP (e.g. 192.168.1.1): ")
    end_ip = input("Enter End IP (e.g. 192.168.1.10): ")

    devices = scan_network(start_ip, end_ip)
    print(f"\n✅ Active Devices Found: {len(devices)}")
    save_results(devices)

if __name__ == "__main__":
    main()

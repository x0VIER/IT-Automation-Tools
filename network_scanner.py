#!/usr/bin/env python3

import socket
import subprocess
import sys
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")


def get_local_ip():
    """Attempts to get the local IP address of the machine."""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80)) # Connect to a public DNS server
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1" # Fallback to localhost

def scan_network(ip_prefix):
    """Pings all possible hosts in a given IP range (e.g., 192.168.1)."""
    logging.info(f"Scanning network for active hosts in {ip_prefix}.0/24...")
    active_hosts = []
    for i in range(1, 255):
        ip = f"{ip_prefix}.{i}"
        try:
            # Use subprocess to run the ping command
            # -c 1 for Linux/macOS, -n 1 for Windows
            param = "-c" if sys.platform != "win32" else "-n"
            command = ["ping", param, "1", ip]
            response = subprocess.run(command, capture_output=True, timeout=1, check=False)
            
            if response.returncode == 0:
                logging.info(f"Host {ip} is UP")
                active_hosts.append(ip)
            else:
                print(f"Host {ip} is DOWN", end='\r')
        except subprocess.TimeoutExpired:
            print(f"Host {ip} is DOWN (timeout)", end='\r')
        except Exception as e:
            print(f"Error scanning {ip}: {e}", end='\r')
    logging.info("\nNetwork scan complete.")
    return active_hosts

def scan_ports(host, ports):
    """Scans specified ports on a given host."""
    logging.info(f"Scanning ports on {host}...")
    open_ports = []
    for port in ports:
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)
            result = sock.connect_ex((host, port))
            if result == 0:
                logging.info(f"Port {port} is OPEN on {host}")
                open_ports.append(port)
            else:
                print(f"Port {port} is CLOSED on {host}", end='\r')
            sock.close()
        except socket.error as e:
            print(f"Could not connect to server {host} on port {port}: {e}", end='\r')
        except Exception as e:
            print(f"An unexpected error occurred while scanning port {port} on {host}: {e}", end='\r')
    logging.info("\nPort scan complete.")
    return open_ports

def main():
    local_ip = get_local_ip()
    logging.info(f"Your local IP address is: {local_ip}")
    ip_prefix = ".".join(local_ip.split('.')[:-1])

    active_hosts = scan_network(ip_prefix)
    logging.info("\nActive hosts found:")
    for host in active_hosts:
        logging.info(f"- {host}")
    
    if active_hosts:
        logging.info("\nWould you like to perform a port scan on any of these hosts? (y/n)")
        choice = input().lower()
        if choice == 'y':
            target_host = input("Enter the IP address of the host to scan ports on: ")
            if target_host in active_hosts:
                common_ports = [21, 22, 23, 25, 53, 80, 110, 135, 139, 143, 443, 445, 3389, 8080]
                open_ports = scan_ports(target_host, common_ports)
                if open_ports:
                    logging.info(f"\nOpen ports on {target_host}: {open_ports}")
                else:
                    logging.info(f"No common open ports found on {target_host}.")
            else:
                logging.info("Host not found in active hosts list or invalid IP.")
    else:
        logging.info("No active hosts found to perform port scanning.")

    logging.info("\nConsider installing Nmap for more advanced network scanning capabilities: https://nmap.org/")

if __name__ == "__main__":
    main()


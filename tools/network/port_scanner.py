import socket
import sys
from datetime import datetime

def scan_ports(target, port_range):
    """
    Scans a range of ports on a target host.
    """
    print("-" * 50)
    print(f"Scanning Target: {target}")
    print(f"Scanning started at: {str(datetime.now())}")
    print("-" * 50)

    try:
        # Resolve target to IP if it's a hostname
        target_ip = socket.gethostbyname(target)
        print(f"Resolved {target} to {target_ip}")
    except socket.gaierror:
        print("\nHostname Could Not Be Resolved.")
        sys.exit()

    for port in port_range:
        # Create a socket object
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        # Set a timeout for the connection attempt
        s.settimeout(0.5)
        
        # Attempt to connect to the port
        result = s.connect_ex((target_ip, port))
        
        if result == 0:
            # Try to grab the banner (basic service identification)
            try:
                s.send(b'Hello\r\n')
                banner = s.recv(1024).decode().strip()
                service_info = f" - Service: {banner}" if banner else " - Service: Unknown"
            except:
                service_info = " - Service: Unknown"
            
            print(f"Port {port}: OPEN{service_info}")
        
        s.close()

    print("-" * 50)
    print(f"Scanning finished at: {str(datetime.now())}")

if __name__ == "__main__":
    # Default target: localhost for safety during development
    target_host = "127.0.0.1"
    # Common ports to scan
    common_ports = [21, 22, 23, 25, 53, 80, 110, 143, 443, 3306, 8080]
    
    if len(sys.argv) > 1:
        target_host = sys.argv[1]
    
    scan_ports(target_host, common_ports)

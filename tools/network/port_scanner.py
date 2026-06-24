import socket
import sys
from datetime import datetime


def scan_ports(target, port_range):
    """
    Scans a range of ports on a target host.
    """
    print("-" * 50)
    print(f"Scanning Target: {target}")
    print(f"Scanning started at: {datetime.now()}")
    print("-" * 50)

    try:
        target_ip = socket.gethostbyname(target)
        print(f"Resolved {target} to {target_ip}")
    except socket.gaierror:
        print("\nHostname Could Not Be Resolved.")
        return []

    open_ports = []

    for port in port_range:
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.settimeout(0.5)
                result = s.connect_ex((target_ip, port))

                if result == 0:
                    service_info = " - Service: Unknown"
                    try:
                        s.send(b"Hello\r\n")
                        banner = s.recv(1024).decode(errors="ignore").strip()
                        if banner:
                            service_info = f" - Service: {banner}"
                    except OSError:
                        pass

                    print(f"Port {port}: OPEN{service_info}")
                    open_ports.append(port)
        except OSError as exc:
            print(f"Port {port}: skipped ({exc})")

    print("-" * 50)
    print(f"Scanning finished at: {datetime.now()}")
    return open_ports


if __name__ == "__main__":
    target_host = "127.0.0.1"
    common_ports = [21, 22, 23, 25, 53, 80, 110, 143, 443, 3306, 8080]

    if len(sys.argv) > 1:
        target_host = sys.argv[1]

    scan_ports(target_host, common_ports)

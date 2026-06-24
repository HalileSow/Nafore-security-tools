import socket
import sys

def start_sniffer():
    """
    A basic packet sniffer that captures and prints raw IP packets.
    Note: This requires root privileges (sudo) to run.
    """
    print("-" * 50)
    print("Starting Simple Packet Sniffer...")
    print("Note: This tool must be run as root (sudo).")
    print("-" * 50)

    try:
        # Create a raw socket to capture all IP traffic
        # AF_INET = IPv4, SOCK_RAW = raw socket, IPPROTO_TCP = TCP protocol
        sniffer = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_TCP)
        
        # Bind to the local interface (0.0.0.0 captures everything)
        sniffer.bind(("0.0.0.0", 0))
        
        # Include IP headers in the capture
        sniffer.setsockopt(socket.IPPROTO_IP, socket.IP_HDRINCL, 1)
        
        print("[+] Sniffer active. Capturing TCP packets... (Press Ctrl+C to stop)")
        
        while True:
            # Receive a packet
            raw_data, addr = sniffer.recvfrom(65535)
            
            # Basic IP Header Parsing (First 20 bytes)
            ip_header = raw_data[0:20]
            # Extract source and destination IP
            src_ip = socket.inet_ntoa(ip_header[12:16])
            dest_ip = socket.inet_ntoa(ip_header[16:20])
            
            print(f"TCP Packet: {src_ip} -> {dest_ip} | Length: {len(raw_data)} bytes")

    except PermissionError:
        print("\n[!] Error: Permission Denied. Please run this script with 'sudo'.")
        sys.exit(1)
    except socket.error as e:
        print(f"\n[!] Socket Error: {e}")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n[+] Stopping sniffer. Goodbye!")
        sys.exit(0)

if __name__ == "__main__":
    start_sniffer()

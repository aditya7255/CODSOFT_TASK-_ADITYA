"""Capture and inspect network packets using Scapy."""

import argparse
from datetime import datetime

from scapy.all import ICMP, IP, TCP, UDP, sniff


def protocol_name(packet: IP) -> str:
    """Return the transport protocol name for an IPv4 packet."""
    if packet.haslayer(TCP):
        return "TCP"
    if packet.haslayer(UDP):
        return "UDP"
    if packet.haslayer(ICMP):
        return "ICMP"
    return str(packet.proto)


def packet_details(packet) -> dict:
    """Extract useful details from a captured packet."""
    details = {
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3],
        "source_ip": "-",
        "destination_ip": "-",
        "protocol": "-",
        "source_port": "-",
        "destination_port": "-",
        "length": len(packet),
        "data": "-",
    }

    if packet.haslayer(IP):
        ip = packet[IP]
        details["source_ip"] = ip.src
        details["destination_ip"] = ip.dst
        details["protocol"] = protocol_name(ip)

        if packet.haslayer(TCP):
            transport = packet[TCP]
            details["source_port"] = transport.sport
            details["destination_port"] = transport.dport
        elif packet.haslayer(UDP):
            transport = packet[UDP]
            details["source_port"] = transport.sport
            details["destination_port"] = transport.dport

        payload = bytes(ip.payload)
        if payload:
            details["data"] = payload.hex()

    return details


def display_packet(details: dict, number: int) -> None:
    """Print packet details in a readable format."""
    print(f"\n[{number}] {details['time']}")
    print(f"  Source      : {details['source_ip']}:{details['source_port']}")
    print(f"  Destination : {details['destination_ip']}:{details['destination_port']}")
    print(f"  Protocol    : {details['protocol']}")
    print(f"  Length      : {details['length']} bytes")
    print(f"  Data (hex)  : {details['data']}")


def capture_packets(interface: str | None, count: int, filter_expr: str | None) -> None:
    """Capture packets and print their details."""
    print("Starting packet capture...")
    print("Press Ctrl+C to stop.")

    captured = 0

    def process_packet(packet) -> None:
        nonlocal captured
        captured += 1
        display_packet(packet_details(packet), captured)

    try:
        sniff(
            iface=interface,
            filter=filter_expr,
            prn=process_packet,
            store=False,
            count=count,
        )
    except PermissionError:
        print("Permission denied. Run this program with administrator/root privileges.")
    except KeyboardInterrupt:
        print("\nCapture stopped by user.")
    finally:
        print(f"\nCapture complete: {captured} packet(s) displayed.")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Capture and inspect IPv4 network packets using Scapy."
    )
    parser.add_argument("-i", "--interface", help="Network interface to capture from")
    parser.add_argument(
        "-c", "--count", type=int, default=0, help="Packets to capture (0 = unlimited)"
    )
    parser.add_argument(
        "-f", "--filter", help="BPF filter, for example: 'tcp port 80'"
    )
    args = parser.parse_args()

    if args.count < 0:
        parser.error("--count cannot be negative")

    capture_packets(args.interface, args.count, args.filter)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Capture and display packets transmitted over a network."""

import argparse
import signal
import sys
from datetime import datetime
from pathlib import Path

try:
    from scapy.all import AsyncSniffer, IP, IPv6, TCP, UDP, ICMP, Raw, wrpcap
except ImportError:
    print("Error: Scapy is required. Install it with 'pip install scapy'.", file=sys.stderr)
    sys.exit(1)


class PacketCapture:
    def __init__(self, interface=None, packet_filter=None, count=0, output=None):
        self.interface = interface
        self.packet_filter = packet_filter
        self.count = count
        self.output = Path(output) if output else None
        self.packets = []
        self.sniffer = None

    def packet_summary(self, packet):
        """Return a concise, human-readable description of one packet."""
        timestamp = datetime.fromtimestamp(float(packet.time)).strftime("%H:%M:%S.%f")
        src = dst = "-"
        protocol = packet.lastlayer().name

        if IP in packet:
            src, dst = packet[IP].src, packet[IP].dst
            protocol = packet[IP].payload.name
        elif IPv6 in packet:
            src, dst = packet[IPv6].src, packet[IPv6].dst
            protocol = packet[IPv6].payload.name

        detail = ""
        if TCP in packet:
            detail = f" {packet[TCP].sport}->{packet[TCP].dport}"
        elif UDP in packet:
            detail = f" {packet[UDP].sport}->{packet[UDP].dport}"
        elif ICMP in packet:
            detail = f" type={packet[ICMP].type}"

        return f"{timestamp}  {src:<15} -> {dst:<15}  {protocol}{detail}"

    def on_packet(self, packet):
        self.packets.append(packet)
        print(self.packet_summary(packet))

    def start(self):
        print("Starting packet capture...")
        if self.interface:
            print(f"Interface: {self.interface}")
        if self.packet_filter:
            print(f"Filter: {self.packet_filter}")
        print("Press Ctrl+C to stop.\n")

        self.sniffer = AsyncSniffer(
            iface=self.interface,
            filter=self.packet_filter,
            prn=self.on_packet,
            store=False,
            count=self.count,
        )
        self.sniffer.start()

        try:
            self.sniffer.join()
        except KeyboardInterrupt:
            self.stop()

    def stop(self):
        if self.sniffer and self.sniffer.running:
            self.sniffer.stop()
        self.save()

    def save(self):
        if self.output and self.packets:
            self.output.parent.mkdir(parents=True, exist_ok=True)
            wrpcap(str(self.output), self.packets)
            print(f"\nSaved {len(self.packets)} packets to {self.output}")


def parse_args():
    parser = argparse.ArgumentParser(
        description="Capture packets transmitted over a network using Scapy."
    )
    parser.add_argument("-i", "--interface", help="network interface to capture from")
    parser.add_argument(
        "-f", "--filter", dest="packet_filter",
        help="BPF filter (for example: 'tcp port 80' or 'host 192.0.2.1')",
    )
    parser.add_argument("-c", "--count", type=int, default=0,
                        help="number of packets to capture (0 = unlimited)")
    parser.add_argument("-o", "--output", help="save captured packets to a .pcap file")
    args = parser.parse_args()
    if args.count < 0:
        parser.error("--count must be zero or a positive integer")
    return args


def main():
    args = parse_args()
    capture = PacketCapture(args.interface, args.packet_filter, args.count, args.output)

    def handle_signal(signum, frame):
        capture.stop()
        sys.exit(0)

    signal.signal(signal.SIGINT, handle_signal)
    signal.signal(signal.SIGTERM, handle_signal)
    capture.start()


if __name__ == "__main__":
    main()

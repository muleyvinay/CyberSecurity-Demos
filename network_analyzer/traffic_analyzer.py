#!/usr/bin/env python33
import argparse
import csv
from collections import defaultdict
import sys

try:
    from scapy.all import sniff, IP, TCP, UDP, DNS, Raw
except ImportError:
    print("Error: 'scapy' library is required. Please install it using: pip install scapy")
    sys.exit(1)

# Statistics dictionaries
protocol_stats = defaultdict(int)
ip_traffic = defaultdict(int)
bandwidth_usage = defaultdict(int)

def analyze_packet(packet):
    """Analyze each captured packet"""
    global protocol_stats, ip_traffic, bandwidth_usage
    
    packet_size = len(packet)
    
    # Protocol detection
    if packet.haslayer(TCP):
        protocol_stats['TCP'] += 1
        if packet.haslayer(Raw):
            bandwidth_usage['TCP'] += packet_size
    if packet.haslayer(UDP):
        protocol_stats['UDP'] += 1
        bandwidth_usage['UDP'] += packet_size
    if packet.haslayer(DNS):
        protocol_stats['DNS'] += 1
        bandwidth_usage['DNS'] += packet_size
    if packet.haslayer(IP):
        protocol_stats['IP'] += 1
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        ip_traffic[src_ip] += packet_size
        ip_traffic[dst_ip] += packet_size

def display_statistics(packet_count):
    """Display captured traffic statistics"""
    print("\n" + "="*60)
    print(f"Network Traffic Analysis - {packet_count} packets captured")
    print("="*60)
    
    # Protocol Distribution
    print("\n📊 Protocol Distribution:")
    print("-" * 40)
    for protocol, count in sorted(protocol_stats.items(), key=lambda x: x[1], reverse=True):
        percentage = (count / packet_count) * 100 if packet_count > 0 else 0
        bar = "█" * int(percentage / 2)
        print(f"{protocol:<10} | {count:>6} | {percentage:>5.1f}% {bar}")
    
    # Top Talkers (Top 5 IPs by traffic)
    print("\n👥 Top Talkers (by bandwidth):")
    print("-" * 40)
    sorted_ips = sorted(ip_traffic.items(), key=lambda x: x[1], reverse=True)[:5]
    for ip, bytes_count in sorted_ips:
        kb = bytes_count / 1024
        print(f"{ip:<20} | {kb:>10.2f} KB")
    
    # Bandwidth by Protocol
    print("\n📈 Bandwidth Usage by Protocol:")
    print("-" * 40)
    for protocol, bytes_count in sorted(bandwidth_usage.items(), key=lambda x: x[1], reverse=True):
        kb = bytes_count / 1024
        print(f"{protocol:<10} | {kb:>10.2f} KB")

def export_to_csv(filename):
    """Export statistics to CSV file"""
    with open(filename, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(['Category', 'Item', 'Value'])
        
        # Write protocol stats
        for protocol, count in protocol_stats.items():
            writer.writerow(['Protocol', protocol, count])
        
        # Write IP traffic
        for ip, bytes_count in ip_traffic.items():
            writer.writerow(['IP Traffic', ip, bytes_count])
        
        # Write bandwidth
        for protocol, bytes_count in bandwidth_usage.items():
            writer.writerow(['Bandwidth', protocol, bytes_count])
    
    print(f"\n✅ Statistics exported to {filename}")

def main():
    parser = argparse.ArgumentParser(description="Network Traffic Analyzer")
    parser.add_argument("-c", "--count", type=int, default=100, help="Number of packets to capture (default: 100)")
    parser.add_argument("-i", "--interface", help="Network interface to sniff on (default: all)")
    parser.add_argument("-f", "--filter", help="BPF filter (e.g., 'tcp port 80')")
    parser.add_argument("-o", "--output", help="Export results to CSV file")
    
    args = parser.parse_args()
    
    print(f"🔍 Starting packet capture... (capturing {args.count} packets)")
    print("⚠️  Note: This may require sudo/admin privileges")
    
    try:
        packets = sniff(
            count=args.count,
            iface=args.interface,
            filter=args.filter,
            prn=analyze_packet
        )
        
        display_statistics(len(packets))
        
        if args.output:
            export_to_csv(args.output)
            
    except PermissionError:
        print("\n❌ Permission denied. Try running with sudo:")
        print(f"   sudo python3 {sys.argv[0]}")
    except Exception as e:
        print(f"\n❌ Error: {e}")

if __name__ == "__main__":
    main()

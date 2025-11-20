import argparse
import socket
import sys

try:
    import dns.resolver
    import dns.reversename
except ImportError:
    print("Error: 'dnspython' library is required. Please install it using: pip install dnspython")
    sys.exit(1)

def get_dns_records(domain, record_type):
    try:
        answers = dns.resolver.resolve(domain, record_type)
        return [str(rdata) for rdata in answers]
    except (dns.resolver.NoAnswer, dns.resolver.NXDOMAIN, dns.resolver.NoNameservers):
        return []
    except Exception as e:
        return [f"Error: {e}"]

def reverse_dns_lookup(ip_address):
    try:
        addr = dns.reversename.from_address(ip_address)
        return str(dns.resolver.resolve(addr, "PTR")[0])
    except Exception as e:
        return f"Error: {e}"

def print_table(headers, rows):
    # Calculate column widths
    col_widths = [len(h) for h in headers]
    for row in rows:
        for i, cell in enumerate(row):
            col_widths[i] = max(col_widths[i], len(str(cell)))
    
    # Print Header
    header_str = " | ".join(f"{headers[i]:<{col_widths[i]}}" for i in range(len(headers)))
    print("-" * len(header_str))
    print(header_str)
    print("-" * len(header_str))
    
    # Print Rows
    for row in rows:
        print(" | ".join(f"{str(row[i]):<{col_widths[i]}}" for i in range(len(row))))

def main():
    parser = argparse.ArgumentParser(description="DNS Lookup Tool")
    parser.add_argument("target", help="Domain name or IP address (for reverse lookup)")
    parser.add_argument("-r", "--reverse", action="store_true", help="Perform reverse DNS lookup")
    
    args = parser.parse_args()

    if args.reverse:
        print(f"Reverse DNS Lookup for {args.target}:")
        result = reverse_dns_lookup(args.target)
        print(f"PTR Record: {result}")
        return

    print(f"DNS Records for {args.target}:\n")
    
    record_types = ['A', 'AAAA', 'MX', 'TXT', 'NS', 'CNAME']
    rows = []

    for r_type in record_types:
        results = get_dns_records(args.target, r_type)
        if results:
            for res in results:
                rows.append([r_type, res])
        else:
             rows.append([r_type, "No records found"])

    print_table(["Type", "Value"], rows)

if __name__ == "__main__":
    main()

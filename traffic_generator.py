import os
import time
from datetime import datetime

targets = ["google.com", "github.com", "cloudflare.com"]

print("=" * 50)
print(" DevPro Playground Traffic Generator ")
print("=" * 50)

print(f"\nStart Time: {datetime.now()}")

# ICMP Traffic
print("\n[+] Generating ICMP Traffic...\n")

for target in targets:
    print(f"[ICMP] Pinging {target}")
    os.system(f"ping -c 4 {target}")
    time.sleep(2)

# DNS Traffic
print("\n[+] Generating DNS Traffic...\n")

for target in targets:
    print(f"[DNS] Looking up {target}")
    os.system(f"nslookup {target}")
    time.sleep(2)

# HTTPS / TLS Traffic
print("\n[+] Generating HTTPS/TLS Traffic...\n")

for target in targets:
    print(f"[HTTPS] Connecting to https://{target}")
    os.system(f"curl -I https://{target}")
    time.sleep(2)

# Traceroute Traffic
print("\n[+] Generating Traceroute Traffic...\n")

for target in targets:
    print(f"[TRACE] Tracing route to {target}")
    os.system(f"traceroute {target}")
    time.sleep(2)

print("\n" + "=" * 50)
print(" Traffic Generation Complete ")
print("=" * 50)

print("\nSuggested Wireshark Filters:")
print("  icmp")
print("  dns")
print("  tls")
print("  tcp")
print("  udp")
print("  quic")
print("  tcp.flags.syn == 1 && tcp.flags.ack == 0")

print(f"\nEnd Time: {datetime.now()}")

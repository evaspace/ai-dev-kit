#!/usr/bin/env python3
"""Create or update an A record in the OVH zone, then refresh the zone.

Credentials come from ~/.ovh.conf (read by python-ovh), never from this repo.
Usage: ovh_dns.py SUBDOMAIN IP [ZONE]   (idempotent)
"""
import sys

import ovh


def main() -> int:
    if len(sys.argv) not in (3, 4):
        print(__doc__)
        return 2
    sub, ip = sys.argv[1], sys.argv[2]
    zone = sys.argv[3] if len(sys.argv) == 4 else "pierref.eu"
    client = ovh.Client()  # endpoint and keys from ~/.ovh.conf
    base = f"/domain/zone/{zone}"
    ids = client.get(f"{base}/record", fieldType="A", subDomain=sub)
    if ids:
        rec = client.get(f"{base}/record/{ids[0]}")
        if rec["target"] == ip:
            print(f"{sub}.{zone} A {ip}: already set")
            return 0
        client.put(f"{base}/record/{ids[0]}", target=ip, ttl=0)
        print(f"{sub}.{zone} A {rec['target']} -> {ip}: updated")
    else:
        client.post(f"{base}/record", fieldType="A", subDomain=sub, target=ip, ttl=0)
        print(f"{sub}.{zone} A {ip}: created")
    client.post(f"{base}/refresh")
    return 0


if __name__ == "__main__":
    sys.exit(main())

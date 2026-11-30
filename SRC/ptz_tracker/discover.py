"""Read-only network checks; this module never sends PTZ movement commands."""

import argparse
import ipaddress
import re
import socket
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


def validate_host(value: str) -> str:
    """Accept a plain IP address or DNS hostname, never a URL or credentials."""
    candidate = value.strip()
    if not candidate or any(char in candidate for char in "/\\@?#"):
        raise argparse.ArgumentTypeError("host must be an IP address or DNS name, not a URL")
    try:
        address = ipaddress.ip_address(candidate)
        return address.compressed
    except ValueError:
        if len(candidate) > 253 or not re.fullmatch(r"[A-Za-z0-9.-]+", candidate):
            raise argparse.ArgumentTypeError("host must be a valid IP address or DNS name")
        labels = candidate.rstrip(".").split(".")
        if not all(label and len(label) <= 63 and not label.startswith("-") and not label.endswith("-")
                   for label in labels):
            raise argparse.ArgumentTypeError("host must be a valid IP address or DNS name")
        return candidate


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", required=True, type=validate_host,
                        help="camera IP address or DNS hostname; no URL or credentials")
    args = parser.parse_args()
    host = args.host

    for scheme, port in (("http", 80), ("https", 443)):
        url_host = f"[{host}]" if ":" in host else host
        request = Request(f"{scheme}://{url_host}/", headers={"User-Agent": "ptz-tracker-discovery/1.0"})
        try:
            with urlopen(request, timeout=3) as response:
                print(f"{scheme.upper()} {port}: responded (HTTP {response.status})")
        except HTTPError as exc:
            print(f"{scheme.upper()} {port}: responded (HTTP {exc.code}; authentication may be required)")
        except (URLError, TimeoutError, OSError) as exc:
            print(f"{scheme.upper()} {port}: no HTTP response ({exc})")

    for port in (80, 443, 5678):
        try:
            with socket.create_connection((host, port), timeout=1.5):
                print(f"TCP {port}: connection accepted (service not identified)")
        except OSError as exc:
            print(f"TCP {port}: not reachable ({exc})")

    # UDP is connectionless; a route check does not identify an open service.
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        sock.connect((host, 1259))
        print("UDP 1259: local route exists; service not verified (no datagram sent)")
    except OSError as exc:
        print(f"UDP 1259: route check failed ({exc})")
    finally:
        sock.close()

    print("Probe complete. No credentials or movement commands were sent.")


if __name__ == "__main__":
    main()


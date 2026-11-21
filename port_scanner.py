"""Limited educational TCP scanner: localhost and scanme.nmap.org only."""

import argparse
import socket
import time
from datetime import datetime

ALLOWED_HOSTS = {"127.0.0.1", "localhost", "scanme.nmap.org"}


def port_number(value):
    number = int(value)
    if not 1 <= number <= 65535:
        raise argparse.ArgumentTypeError("ports must be between 1 and 65535")
    return number


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("host", help="127.0.0.1, localhost, or scanme.nmap.org")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--ports", nargs="+", type=port_number, help="individual port numbers")
    group.add_argument("--range", nargs=2, type=port_number, metavar=("START", "END"))
    args = parser.parse_args()

    if args.host.lower() not in ALLOWED_HOSTS:
        parser.error("host not authorized; use only localhost or scanme.nmap.org")
    if args.range and args.range[0] > args.range[1]:
        parser.error("range START must be less than or equal to END")
    ports = sorted(set(args.ports if args.ports else range(args.range[0], args.range[1] + 1)))
    if len(ports) > 100:
        parser.error("limit scans to 100 ports per run")

    now = datetime.now().astimezone().isoformat(timespec="seconds")
    print(f"Scan started: {now} | Target: {args.host} | Ports: {len(ports)}", flush=True)
    try:
        address = "127.0.0.1" if args.host == "localhost" else socket.gethostbyname(args.host)
    except socket.gaierror as error:
        print(f"Host could not be resolved: {error}")
        return

    started = time.monotonic()
    for port in ports:
        try:
            # create_connection works consistently with socket timeouts on Windows.
            with socket.create_connection((address, port), timeout=1.5):
                status = "OPEN"
        except ConnectionRefusedError:
            status = "CLOSED"
        except (socket.timeout, TimeoutError):
            status = "FILTERED/TIMED OUT"
        except OSError as error:
            # An unexpected socket error is not proof that a port is closed.
            status = f"ERROR ({error})"
        print(f"Port {port:5}: {status}", flush=True)
        time.sleep(0.1)  # Be polite; avoid rapid scan attempts.
    print(f"Scan finished: {datetime.now().astimezone().isoformat(timespec='seconds')}")
    print(f"Elapsed time: {time.monotonic() - started:.2f} seconds")


if __name__ == "__main__":
    main()

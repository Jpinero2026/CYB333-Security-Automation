"""Interactive local TCP client for CYB333 socket demonstration."""

import socket
from datetime import datetime

HOST = "127.0.0.1"
PORT = 5050


def stamp(message):
    print(f"[{datetime.now().astimezone().isoformat(timespec='seconds')}] {message}")


def main():
    try:
        with socket.create_connection((HOST, PORT), timeout=5) as client:
            client.settimeout(10)
            stamp(f"Connected to server at {HOST}:{PORT}")
            while True:
                message = input("Enter a message (or 'quit' to disconnect): ").strip()
                if not message:
                    print("Please enter a message.")
                    continue
                client.sendall(message.encode("utf-8"))
                stamp(f"Sent to server: {message}")
                response = client.recv(1024)
                if not response:
                    stamp("Server closed the connection.")
                    break
                stamp(f"Received from server: {response.decode('utf-8', errors='replace')}")
                if message.lower() == "quit":
                    stamp("Disconnected cleanly.")
                    break
    except (ConnectionRefusedError, TimeoutError, socket.timeout) as error:
        stamp(f"Connection failed or timed out: {error}")
    except (ConnectionError, OSError) as error:
        stamp(f"Network error: {error}")
    except (KeyboardInterrupt, EOFError):
        stamp("Client stopped by user.")


if __name__ == "__main__":
    main()

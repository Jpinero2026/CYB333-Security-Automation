"""Small local TCP echo server for CYB333 socket demonstration."""

import socket
from datetime import datetime

HOST = "127.0.0.1"  # Local computer only
PORT = 5050


def stamp(message):
    print(f"[{datetime.now().astimezone().isoformat(timespec='seconds')}] {message}", flush=True)


def main():
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
            server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            server.bind((HOST, PORT))
            server.listen(1)
            stamp(f"Server listening on {HOST}:{PORT}")
            stamp("Waiting for a client. Press Ctrl+C to stop.")

            while True:
                connection, address = server.accept()
                with connection:
                    connection.settimeout(30)
                    stamp(f"Client connected from {address[0]}:{address[1]}")
                    try:
                        while True:
                            data = connection.recv(1024)
                            if not data:
                                stamp("Client disconnected cleanly.")
                                break
                            message = data.decode("utf-8", errors="replace").strip()
                            stamp(f"Received from client: {message}")
                            if message.lower() == "quit":
                                response = "Goodbye! Closing this connection."
                                connection.sendall(response.encode("utf-8"))
                                stamp(f"Sent to client: {response}")
                                break
                            response = f"Server received: {message}"
                            connection.sendall(response.encode("utf-8"))
                            stamp(f"Sent to client: {response}")
                    except (ConnectionError, socket.timeout) as error:
                        stamp(f"Connection ended: {error}")
                    stamp("Connection closed; server ready for another client.")
    except KeyboardInterrupt:
        stamp("Server stopped by user. Goodbye!")
    except OSError as error:
        stamp(f"Server error: {error}")


if __name__ == "__main__":
    main()

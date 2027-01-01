"""Compare two TCP ports on the local lab host."""
import socket

for port in [22, 22222]:
    try:
        with socket.create_connection(("127.0.0.1", port), timeout=3):
            print(f"Port {port}: Connection successful")
    except OSError as e:
        print(f"Port {port}: {e}")

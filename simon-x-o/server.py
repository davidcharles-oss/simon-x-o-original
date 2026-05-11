import http.server
import socketserver
import os
import socket

PORT = 8000
DIRECTORY = os.path.dirname(os.path.abspath(__file__))

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

def get_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        # doesn't even have to be reachable
        s.connect(('10.255.255.255', 1))
        IP = s.getsockname()[0]
    except Exception:
        IP = '127.0.0.1'
    finally:
        s.close()
    return IP

if __name__ == "__main__":
    local_ip = get_ip()
    # Binding to "" (empty string) allows access from other devices on the network
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print(f"\n[SIMON X AND O - NETWORK ACCESS]")
        print(f"Local Access: http://localhost:{PORT}")
        print(f"Network Access (Phone/Tablet): http://{local_ip}:{PORT}")
        print("\nEnsure your devices are on the same Wi-Fi network.")
        print("Press Ctrl+C to stop the server.")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nShutting down server.")
            httpd.server_close()

#!/usr/bin/env python3
"""Serve the current folder on the LAN and generate a QR code (qr.png)
Usage: python3 scripts/serve_and_qr.py [port]

This script:
 - finds a LAN IP address
 - generates qr.png which points to http://<lan-ip>:<port>
 - prints a simple ASCII QR to the terminal
 - starts a basic HTTP server bound to 0.0.0.0 for LAN access
"""
import os
import socket
import sys
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler

try:
    import qrcode
except Exception:
    print("Missing dependency 'qrcode'. Install with: pip install qrcode[pil]")
    sys.exit(1)

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8000

# get local LAN IP (works without network calls that rely on netifaces)
def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        # doesn't have to be reachable - this chooses correct outbound interface
        s.connect(('8.8.8.8', 80))
        ip = s.getsockname()[0]
    except Exception:
        ip = '127.0.0.1'
    finally:
        s.close()
    return ip

local_ip = get_local_ip()
url = f'http://{local_ip}:{PORT}/'
print(f"Serving files from: {os.getcwd()}")
print(f"Open in browser at: {url}")

# make QR
qr_img_path = os.path.join(os.getcwd(), 'qr.png')
qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_Q, border=2)
qr.add_data(url)
qr.make(fit=True)
img = qr.make_image(fill_color="#2f0f1a", back_color="#ffffff")
img.save(qr_img_path)
print(f"Saved QR image to: {qr_img_path}")

# print ASCII QR to terminal
matrix = qr.get_matrix()
print('\nScan this ASCII QR from another device (or open qr.png):\n')
# map to block characters
for row in matrix:
    line = ''.join('██' if c else '  ' for c in row)
    print(line)

# start server
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/../')
class _Handler(SimpleHTTPRequestHandler):
    # show small helpful message on GET /
    def log_message(self, format, *args):
        pass

server = ThreadingHTTPServer(('0.0.0.0', PORT), _Handler)
try:
    print(f"\nPress Ctrl+C to stop. Serving on 0.0.0.0:{PORT} (accessible at {url} on devices in the same network)")
    server.serve_forever()
except KeyboardInterrupt:
    print('\nShutting down server...')
    server.server_close()

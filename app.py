import os
import signal
import sys
import http.server
import socketserver

PORT = int(os.environ.get("PORT", "8000"))

class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(b"ok from ai-backend\n")

    def log_message(self, fmt, *args):
        pass

def handle_sigterm(signum, frame):
    print("SIGTERM received, shutting down", flush=True)
    sys.exit(0)

signal.signal(signal.SIGTERM, handle_sigterm)

with socketserver.TCPServer(("0.0.0.0", PORT), Handler) as httpd:
    print(f"listening on 0.0.0.0:{PORT}", flush=True)
    httpd.serve_forever()
# one-shot receiver: accepts a single POST of JSON and writes it to the given path, then exits
import sys, http.server
out = sys.argv[1]
class H(http.server.BaseHTTPRequestHandler):
    def _cors(self):
        self.send_header('Access-Control-Allow-Origin', '*'); self.send_header('Access-Control-Allow-Headers', '*')
        self.send_header('Access-Control-Allow-Private-Network', 'true')
    def do_OPTIONS(self):
        self.send_response(204); self._cors(); self.end_headers()
    def do_POST(self):
        b = self.rfile.read(int(self.headers['Content-Length']))
        if b.startswith(b'd='):
            import urllib.parse; b=urllib.parse.parse_qs(b.decode())['d'][0].encode('utf-8')
        open(out, 'wb').write(b)
        self.send_response(200); self._cors(); self.end_headers(); self.wfile.write(b'ok')
import os
srv=http.server.HTTPServer(('127.0.0.1', 8765), H)
while not os.path.exists(out): srv.handle_request()

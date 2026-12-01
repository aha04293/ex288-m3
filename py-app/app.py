import json
import os
import time
from http.server import BaseHTTPRequestHandler, HTTPServer

START = time.time()
PORT = int(os.environ.get("PORT", "8080"))


class Handler(BaseHTTPRequestHandler):
    def send(self, code, body, ctype="text/plain"):
        data = body.encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/healthz":
            self.send(200, "ok\n")
        elif self.path == "/readyz":
            ready = time.time() - START > 10
            self.send(200 if ready else 503, "ready\n" if ready else "starting\n")
        elif self.path == "/config":
            try:
                with open("/etc/app/settings.json") as f:
                    self.send(200, json.dumps(json.load(f)) + "\n", "application/json")
            except FileNotFoundError:
                self.send(404, "no config\n")
        else:
            greeting = os.environ.get("GREETING", "hi")
            color = os.environ.get("COLOR", "none")
            api_key = "set" if os.environ.get("API_KEY") else "unset"
            self.send(200, f"{greeting} color={color} api_key={api_key}\n")

    def log_message(self, fmt, *args):
        print("%s - %s" % (self.address_string(), fmt % args), flush=True)


if __name__ == "__main__":
    print(f"serving on {PORT}", flush=True)
    HTTPServer(("0.0.0.0", PORT), Handler).serve_forever()

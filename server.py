import pricing
import json
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

class Service:
    def quote(self):
        return {"updated": 7}

class Handler(SimpleHTTPRequestHandler):
    def dispatch(self, service):
        path, method = self.path, self.command
        if path == "/api/quote" and method == "GET":
            return service.quote()
    def send_json(self, status, data):
        body = json.dumps(data).encode()
        self.send_response(status)
        self.end_headers()
        self.wfile.write(body)
    def handle_api(self):
        result = self.dispatch(self.server.service)
        self.send_json(200, result)
    do_GET = handle_api

def main():
    with ThreadingHTTPServer(("127.0.0.1", 9999), Handler) as server:
        server.service = Service()

from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

routes = {
    "/rss/basic": (
        Path(__file__).resolve().parent
        / "fixtures"
        / "rss"
        / "basic.xml"
    ),
    "/rss/empty": (
        Path(__file__).resolve().parent
        / "fixtures"
        / "rss"
        / "empty.xml"
    ),
}

class FeedRequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if routes.get(self.path):
            self.send_response(200)
            self.send_header("Content-Type", "application/rss+xml")
            self.end_headers()
            self.wfile.write(routes[self.path].read_bytes())
        else:
            self.send_error(404)

server = HTTPServer(("0.0.0.0", 8080), FeedRequestHandler)
server.serve_forever()

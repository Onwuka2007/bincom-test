from http.server import BaseHTTPRequestHandler, HTTPServer
import os
from q1 import page_q1
from q2 import page_q2
from q3 import page_q3, save_q3

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.startswith("/lga"):
            lga_id = ""
            if "lga=" in self.path:
                lga_id = self.path.split("lga=")[1]
            page = page_q2(lga_id)
        elif self.path.startswith("/new"):
            page = page_q3("")
        else:
            unit_id = ""
            if "unit=" in self.path:
                unit_id = self.path.split("unit=")[1]
            page = page_q1(unit_id)

        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(page.encode('utf-8'))
        
    def do_POST(self):
        if self.path.startswith("/new"):
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length).decode('utf-8')
            data = {}
            for pair in post_data.split('&'):
                key, value = pair.split('=')
                data[key] = [value]
            message = save_q3(data)
            page = page_q3(message)
        else:
            page = "<h1>404 Not Found</h1>"

        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(page.encode('utf-8'))
        
port = int(os.getenv("PORT", 8000))
server = HTTPServer(("0.0.0.0", port), Handler)

print("Running on port", port)
server.serve_forever()
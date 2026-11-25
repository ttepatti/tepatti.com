import http.server
import socketserver

PORT = 8000

class MyHttpRequestHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # Explicitly set MIME types for CSS and image formats
        if self.path.endswith('.css'):
            self.send_header('Content-type', 'text/css')
        elif self.path.endswith('.jpg') or self.path.endswith('.jpeg'):
            self.send_header('Content-type', 'image/jpeg')
        elif self.path.endswith('.png'):
            self.send_header('Content-type', 'image/png')
        elif self.path.endswith('.svg'):
            self.send_header('Content-type', 'image/svg+xml')
        
        http.server.SimpleHTTPRequestHandler.end_headers(self)

handler = MyHttpRequestHandler

with socketserver.TCPServer(("", PORT), handler) as httpd:
    print("Serving at port", PORT)
    httpd.serve_forever()
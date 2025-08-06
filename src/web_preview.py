from http.server import SimpleHTTPRequestHandler, HTTPServer

class PreviewHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        self.wfile.write(b"""
        <html>
        <head><title>Prompt-eng Preview</title></head>
        <body>
            <h1>Prompt-eng Application</h1>
            <p>This is a simple web preview of your application.</p>
        </body>
        </html>
        """)

def run(server_class=HTTPServer, handler_class=PreviewHandler):
    server_address = ('0.0.0.0', 8000)
    httpd = server_class(server_address, handler_class)
    print("Serving HTTP on port 8000...")
    httpd.serve_forever()

if __name__ == "__main__":
    run()

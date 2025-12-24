#!/usr/bin/env python3
"""
Simple HTTP server for the Modern Pendulum Simulator
Run this script and open http://localhost:8000 in your browser
"""

import http.server
import socketserver
import os
import webbrowser
from urllib.parse import urlparse

class CustomHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        # Serve index.html for root requests
        if self.path == '/' or self.path == '':
            self.path = '/index.html'

        # Set proper MIME types
        if self.path.endswith('.html'):
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
        elif self.path.endswith('.css'):
            self.send_response(200)
            self.send_header('Content-type', 'text/css')
            self.end_headers()
        elif self.path.endswith('.js'):
            self.send_response(200)
            self.send_header('Content-type', 'application/javascript')
            self.end_headers()
        else:
            self.send_response(200)
            self.send_header('Content-type', 'text/plain')
            self.end_headers()

        # Call parent method to serve the file
        return super().do_GET()

    def log_message(self, format, *args):
        # Suppress default logging for cleaner output
        pass

def main():
    # Change to the directory containing this script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)

    # Set up server
    port = 8000
    handler = CustomHTTPRequestHandler

    print("🚀 Modern Pendulum Simulator Server")
    print("=" * 40)
    print(f"📁 Serving from: {script_dir}")
    print(f"🌐 Server URL: http://localhost:{port}")
    print("📱 Open the URL above in your browser")
    print("🛑 Press Ctrl+C to stop the server")
    print()

    try:
        with socketserver.TCPServer(("", port), handler) as httpd:
            print("✅ Server started successfully!")
            print("🎯 Try the double pendulum - it's mesmerizing!")
            print()

            # Auto-open browser
            try:
                webbrowser.open(f"http://localhost:{port}")
            except:
                pass  # Silently fail if browser can't be opened

            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n👋 Server stopped. Thanks for using the Modern Pendulum Simulator!")
    except OSError as e:
        if e.errno == 48:  # Address already in use
            print(f"❌ Port {port} is already in use. Try a different port or close other servers.")
        else:
            print(f"❌ Error starting server: {e}")

if __name__ == "__main__":
    main()
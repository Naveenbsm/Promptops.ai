#!/usr/bin/env python3
"""Simple HTTP server for serving the PromptOps AI prototype."""

import http.server
import socketserver
import os
import webbrowser
from pathlib import Path

PORT = 3000
HANDLER = http.server.SimpleHTTPRequestHandler

def run_server():
    """Start the HTTP server."""
    os.chdir(Path(__file__).parent)
    
    with socketserver.TCPServer(("", PORT), HANDLER) as httpd:
        url = f"http://localhost:{PORT}"
        print(f"✓ Server running at {url}")
        print(f"✓ Press Ctrl+C to stop the server")
        
        # Try to open browser automatically
        try:
            webbrowser.open(url)
            print(f"✓ Opening browser...")
        except Exception as e:
            print(f"⚠ Could not open browser automatically: {e}")
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n✓ Server stopped")

if __name__ == "__main__":
    run_server()

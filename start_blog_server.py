#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
שרת בלוג לימור שקד
Blog Server for Limor Shaked
"""

import http.server
import socketserver
import webbrowser
import os
import sys
import threading
import time
from pathlib import Path

class BlogHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    """Custom handler for the blog server"""
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=os.path.join(os.path.dirname(__file__), 'dist'), **kwargs)
    
    def end_headers(self):
        # Add CORS headers for local development
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        super().end_headers()
    
    def log_message(self, format, *args):
        """Custom log format"""
        print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] {format % args}")

def start_server(port=8000):
    """Start the blog server"""
    try:
        # Change to dist directory (main website)
        dist_dir = os.path.join(os.path.dirname(__file__), 'dist')
        if not os.path.exists(dist_dir):
            print(f"❌ Error: Dist directory not found: {dist_dir}")
            return False
        
        os.chdir(dist_dir)
        
        # Create server
        with socketserver.TCPServer(("", port), BlogHTTPRequestHandler) as httpd:
            print(f"🌟 אתר לימור שקד - שרת פעיל")
            print(f"🌐 Server running at: http://localhost:{port}")
            print(f"📁 Serving from: {os.getcwd()}")
            print(f"⏰ Started at: {time.strftime('%Y-%m-%d %H:%M:%S')}")
            print(f"🛑 Press Ctrl+C to stop the server")
            print("-" * 50)
            
            # Open browser automatically
            def open_browser():
                time.sleep(1)
                webbrowser.open(f'http://localhost:{port}/he/index.html')
            
            browser_thread = threading.Thread(target=open_browser)
            browser_thread.daemon = True
            browser_thread.start()
            
            # Start serving
            httpd.serve_forever()
            
    except OSError as e:
        if e.errno == 10048:  # Port already in use
            print(f"❌ Error: Port {port} is already in use. Trying port {port + 1}...")
            return start_server(port + 1)
        else:
            print(f"❌ Error starting server: {e}")
            return False
    except KeyboardInterrupt:
        print(f"\n🛑 Server stopped by user")
        return True
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

def check_requirements():
    """Check if all requirements are met"""
    dist_dir = os.path.join(os.path.dirname(__file__), 'dist')
    he_dir = os.path.join(dist_dir, 'he')
    
    if not os.path.exists(dist_dir):
        print(f"❌ Dist directory not found: {dist_dir}")
        return False
    
    if not os.path.exists(he_dir):
        print(f"❌ Hebrew directory not found: {he_dir}")
        return False
    
    if not os.path.exists(os.path.join(he_dir, 'index.html')):
        print(f"❌ index.html not found in Hebrew directory")
        return False
    
    # Check if blog exists
    blog_dir = os.path.join(os.path.dirname(__file__), 'blog')
    if not os.path.exists(blog_dir):
        print(f"⚠️  Warning: Blog directory not found. Run facebook_blog_system.py first")
    elif not os.path.exists(os.path.join(blog_dir, 'index.html')):
        print(f"⚠️  Warning: Blog index.html not found. Run facebook_blog_system.py first")
    
    return True

def main():
    """Main function"""
    # Check for test mode
    test_mode = '--test-mode' in sys.argv
    
    if test_mode:
        print("🧪 Running in test mode...")
        # In test mode, just check requirements and return
        if check_requirements():
            print("✅ Test mode: All requirements met")
            return True
        else:
            print("❌ Test mode: Requirements check failed")
            return False
    
    print("🌟 אתר לימור שקד - הפעלת שרת")
    print("=" * 40)
    
    # Check requirements
    if not check_requirements():
        print("❌ Requirements check failed. Please fix the issues above.")
        input("Press Enter to exit...")
        return
    
    # Get port from command line or use default
    port = 8000
    if len(sys.argv) > 1 and not test_mode:
        try:
            port = int(sys.argv[1])
        except ValueError:
            print(f"❌ Invalid port number: {sys.argv[1]}. Using default port 8000.")
    
    # Start server
    success = start_server(port)
    
    if not success:
        input("Press Enter to exit...")

if __name__ == "__main__":
    main()

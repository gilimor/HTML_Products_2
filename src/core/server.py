#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Core Server Module
==================

Refactored server functionality for the Limor Shaked blog system.
"""

import http.server
import socketserver
import webbrowser
import os
import sys
import threading
import time
from pathlib import Path
from typing import Optional, Callable
from core.config import ConfigManager
from utils.logger import Logger


class BlogHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    """Custom handler for the blog server with enhanced logging and CORS support"""
    
    def __init__(self, *args, **kwargs):
        self.logger = Logger.get_logger(__name__)
        super().__init__(*args, directory=os.path.join(os.path.dirname(__file__), '..', '..', 'dist'), **kwargs)
    
    def end_headers(self):
        """Add CORS headers for local development"""
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        super().end_headers()
    
    def log_message(self, format, *args):
        """Enhanced log format with timestamp and level"""
        message = format % args
        self.logger.info(f"HTTP: {message}")
    
    def do_GET(self):
        """Handle GET requests with logging"""
        self.logger.debug(f"GET request: {self.path}")
        super().do_GET()
    
    def do_POST(self):
        """Handle POST requests with logging"""
        self.logger.debug(f"POST request: {self.path}")
        super().do_POST()


class BlogServer:
    """Main blog server class with enhanced functionality"""
    
    def __init__(self, config_manager: Optional[ConfigManager] = None):
        self.config = config_manager or ConfigManager()
        self.logger = Logger.get_logger(__name__)
        self.server = None
        self.port = self.config.get('server.port', 8000)
        self.host = self.config.get('server.host', '')
        self.dist_dir = self.config.get('server.dist_dir', 'dist')
        
    def start(self, port: Optional[int] = None, test_mode: bool = False) -> bool:
        """
        Start the blog server
        
        Args:
            port: Port to run on (overrides config)
            test_mode: If True, only check requirements without starting server
            
        Returns:
            bool: True if successful, False otherwise
        """
        if port:
            self.port = port
            
        if test_mode:
            return self._check_requirements()
            
        try:
            return self._start_server()
        except Exception as e:
            self.logger.error(f"Failed to start server: {e}")
            return False
    
    def stop(self):
        """Stop the server gracefully"""
        if self.server:
            self.logger.info("Stopping server...")
            self.server.shutdown()
            self.server.server_close()
            self.logger.info("Server stopped")
    
    def _check_requirements(self) -> bool:
        """Check if all requirements are met for server startup"""
        self.logger.info("Checking server requirements...")
        
        # Check dist directory
        if not os.path.exists(self.dist_dir):
            self.logger.error(f"Dist directory not found: {self.dist_dir}")
            return False
        
        # Check Hebrew directory
        he_dir = os.path.join(self.dist_dir, 'he')
        if not os.path.exists(he_dir):
            self.logger.error(f"Hebrew directory not found: {he_dir}")
            return False
        
        # Check main index file
        index_file = os.path.join(he_dir, 'index.html')
        if not os.path.exists(index_file):
            self.logger.error(f"index.html not found in Hebrew directory: {index_file}")
            return False
        
        # Check blog directory (optional)
        blog_dir = os.path.join(self.dist_dir, 'blog')
        if not os.path.exists(blog_dir):
            self.logger.warning(f"Blog directory not found: {blog_dir}")
        elif not os.path.exists(os.path.join(blog_dir, 'index.html')):
            self.logger.warning(f"Blog index.html not found: {blog_dir}")
        
        self.logger.info("All requirements met")
        return True
    
    def _start_server(self) -> bool:
        """Start the actual server"""
        try:
            # Change to dist directory
            original_dir = os.getcwd()
            os.chdir(self.dist_dir)
            
            # Create server
            self.server = socketserver.TCPServer((self.host, self.port), BlogHTTPRequestHandler)
            
            self.logger.info("🌟 אתר לימור שקד - שרת פעיל")
            self.logger.info(f"🌐 Server running at: http://localhost:{self.port}")
            self.logger.info(f"📁 Serving from: {os.getcwd()}")
            self.logger.info(f"⏰ Started at: {time.strftime('%Y-%m-%d %H:%M:%S')}")
            self.logger.info("🛑 Press Ctrl+C to stop the server")
            self.logger.info("-" * 50)
            
            # Open browser automatically (only in non-test mode)
            if not self.config.get('server.test_mode', False):
                self._open_browser()
            
            # Start serving
            self.server.serve_forever()
            
            # Restore original directory
            os.chdir(original_dir)
            return True
            
        except OSError as e:
            if e.errno == 10048:  # Port already in use
                self.logger.warning(f"Port {self.port} is already in use. Trying port {self.port + 1}...")
                self.port += 1
                return self._start_server()
            else:
                self.logger.error(f"Error starting server: {e}")
                return False
        except KeyboardInterrupt:
            self.logger.info("🛑 Server stopped by user")
            return True
        except Exception as e:
            self.logger.error(f"Unexpected error: {e}")
            return False
        finally:
            # Restore original directory
            if 'original_dir' in locals():
                os.chdir(original_dir)
    
    def _open_browser(self):
        """Open browser automatically"""
        def open_browser():
            time.sleep(1)
            webbrowser.open(f'http://localhost:{self.port}/he/index.html')
        
        browser_thread = threading.Thread(target=open_browser)
        browser_thread.daemon = True
        browser_thread.start()


def main():
    """Main function for command line usage"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Limor Shaked Blog Server')
    parser.add_argument('--port', type=int, default=8000, help='Port to run on')
    parser.add_argument('--test-mode', action='store_true', help='Run in test mode')
    parser.add_argument('--config', type=str, help='Config file path')
    
    args = parser.parse_args()
    
    # Initialize config
    config = ConfigManager()
    if args.config:
        config.load_from_file(args.config)
    
    # Create and start server
    server = BlogServer(config)
    success = server.start(port=args.port, test_mode=args.test_mode)
    
    if not success:
        sys.exit(1)


if __name__ == "__main__":
    main()

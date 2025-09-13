#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Logging Module
==============

Centralized logging system for the Limor Shaked project.
"""

import logging
import logging.handlers
import os
import sys
from pathlib import Path
from typing import Optional, Dict, Any
from datetime import datetime


class Logger:
    """Centralized logging system with multiple handlers"""
    
    _loggers: Dict[str, logging.Logger] = {}
    _configured = False
    
    @classmethod
    def get_logger(cls, name: str) -> logging.Logger:
        """
        Get logger instance for the given name
        
        Args:
            name: Logger name (usually __name__)
            
        Returns:
            Configured logger instance
        """
        if not cls._configured:
            cls._configure()
        
        if name not in cls._loggers:
            cls._loggers[name] = logging.getLogger(name)
        
        return cls._loggers[name]
    
    @classmethod
    def _configure(cls):
        """Configure logging system"""
        if cls._configured:
            return
        
        # Create logs directory
        logs_dir = Path('logs')
        logs_dir.mkdir(exist_ok=True)
        
        # Configure root logger
        root_logger = logging.getLogger()
        root_logger.setLevel(logging.DEBUG)
        
        # Clear existing handlers
        root_logger.handlers.clear()
        
        # Console handler
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.INFO)
        console_format = logging.Formatter(
            '%(asctime)s | %(levelname)-8s | %(name)s | %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        console_handler.setFormatter(console_format)
        root_logger.addHandler(console_handler)
        
        # File handler for all logs
        file_handler = logging.handlers.RotatingFileHandler(
            logs_dir / 'app.log',
            maxBytes=10*1024*1024,  # 10MB
            backupCount=5,
            encoding='utf-8'
        )
        file_handler.setLevel(logging.DEBUG)
        file_format = logging.Formatter(
            '%(asctime)s | %(levelname)-8s | %(name)s | %(filename)s:%(lineno)d | %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        file_handler.setFormatter(file_format)
        root_logger.addHandler(file_handler)
        
        # Error file handler
        error_handler = logging.handlers.RotatingFileHandler(
            logs_dir / 'error.log',
            maxBytes=5*1024*1024,  # 5MB
            backupCount=3,
            encoding='utf-8'
        )
        error_handler.setLevel(logging.ERROR)
        error_handler.setFormatter(file_format)
        root_logger.addHandler(error_handler)
        
        # Performance file handler
        perf_handler = logging.handlers.RotatingFileHandler(
            logs_dir / 'performance.log',
            maxBytes=5*1024*1024,  # 5MB
            backupCount=3,
            encoding='utf-8'
        )
        perf_handler.setLevel(logging.INFO)
        perf_handler.addFilter(lambda record: 'PERF' in record.getMessage())
        perf_handler.setFormatter(file_format)
        root_logger.addHandler(perf_handler)
        
        cls._configured = True
    
    @classmethod
    def set_level(cls, level: str):
        """
        Set logging level for all handlers
        
        Args:
            level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        """
        numeric_level = getattr(logging, level.upper(), logging.INFO)
        
        # Update console handler
        for handler in logging.getLogger().handlers:
            if isinstance(handler, logging.StreamHandler) and handler.stream == sys.stdout:
                handler.setLevel(numeric_level)
                break
    
    @classmethod
    def add_file_handler(cls, filename: str, level: str = 'INFO', 
                        max_bytes: int = 10*1024*1024, backup_count: int = 5):
        """
        Add additional file handler
        
        Args:
            filename: Log file name
            level: Logging level
            max_bytes: Maximum file size before rotation
            backup_count: Number of backup files to keep
        """
        logs_dir = Path('logs')
        logs_dir.mkdir(exist_ok=True)
        
        handler = logging.handlers.RotatingFileHandler(
            logs_dir / filename,
            maxBytes=max_bytes,
            backupCount=backup_count,
            encoding='utf-8'
        )
        handler.setLevel(getattr(logging, level.upper(), logging.INFO))
        
        formatter = logging.Formatter(
            '%(asctime)s | %(levelname)-8s | %(name)s | %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        handler.setFormatter(formatter)
        
        logging.getLogger().addHandler(handler)
    
    @classmethod
    def log_performance(cls, operation: str, duration: float, **kwargs):
        """
        Log performance metrics
        
        Args:
            operation: Operation name
            duration: Duration in seconds
            **kwargs: Additional metrics
        """
        logger = cls.get_logger('performance')
        metrics = {
            'operation': operation,
            'duration': f"{duration:.3f}s",
            **kwargs
        }
        logger.info(f"PERF: {operation} completed in {duration:.3f}s | {metrics}")
    
    @classmethod
    def log_database_operation(cls, operation: str, table: str, 
                              rows_affected: int, duration: float):
        """
        Log database operations
        
        Args:
            operation: Database operation (SELECT, INSERT, UPDATE, DELETE)
            table: Table name
            rows_affected: Number of rows affected
            duration: Operation duration in seconds
        """
        logger = cls.get_logger('database')
        logger.info(f"DB: {operation} on {table} | {rows_affected} rows | {duration:.3f}s")
    
    @classmethod
    def log_http_request(cls, method: str, path: str, status_code: int, 
                        duration: float, user_agent: str = None):
        """
        Log HTTP requests
        
        Args:
            method: HTTP method
            path: Request path
            status_code: Response status code
            duration: Request duration in seconds
            user_agent: User agent string
        """
        logger = cls.get_logger('http')
        log_data = {
            'method': method,
            'path': path,
            'status': status_code,
            'duration': f"{duration:.3f}s"
        }
        if user_agent:
            log_data['user_agent'] = user_agent
        
        logger.info(f"HTTP: {method} {path} | {status_code} | {duration:.3f}s")
    
    @classmethod
    def log_security_event(cls, event_type: str, details: str, ip_address: str = None):
        """
        Log security events
        
        Args:
            event_type: Type of security event
            details: Event details
            ip_address: IP address if available
        """
        logger = cls.get_logger('security')
        log_data = {
            'event': event_type,
            'details': details
        }
        if ip_address:
            log_data['ip'] = ip_address
        
        logger.warning(f"SECURITY: {event_type} | {details} | IP: {ip_address or 'unknown'}")


class PerformanceLogger:
    """Context manager for performance logging"""
    
    def __init__(self, operation: str, logger_name: str = 'performance'):
        self.operation = operation
        self.logger = Logger.get_logger(logger_name)
        self.start_time = None
    
    def __enter__(self):
        self.start_time = datetime.now()
        self.logger.debug(f"Starting {self.operation}")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.start_time:
            duration = (datetime.now() - self.start_time).total_seconds()
            if exc_type:
                self.logger.error(f"PERF: {self.operation} failed after {duration:.3f}s | Error: {exc_val}")
            else:
                self.logger.info(f"PERF: {self.operation} completed in {duration:.3f}s")


def main():
    """Test logging functionality"""
    # Test basic logging
    logger = Logger.get_logger(__name__)
    logger.debug("This is a debug message")
    logger.info("This is an info message")
    logger.warning("This is a warning message")
    logger.error("This is an error message")
    logger.critical("This is a critical message")
    
    # Test performance logging
    Logger.log_performance("test_operation", 1.234, rows=100, cache_hit=True)
    
    # Test database logging
    Logger.log_database_operation("SELECT", "posts", 50, 0.123)
    
    # Test HTTP logging
    Logger.log_http_request("GET", "/api/posts", 200, 0.456, "Mozilla/5.0")
    
    # Test security logging
    Logger.log_security_event("failed_login", "Invalid credentials", "192.168.1.1")
    
    # Test performance context manager
    with PerformanceLogger("test_context_operation"):
        import time
        time.sleep(0.1)
    
    print("Logging test completed. Check logs/ directory for output files.")


if __name__ == "__main__":
    main()

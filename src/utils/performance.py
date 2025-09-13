#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Performance Optimization Module
===============================

Performance monitoring and optimization utilities.
"""

import time
import functools
import threading
from typing import Any, Callable, Dict, List, Optional, Tuple, TypeVar
from contextlib import contextmanager
from collections import defaultdict, deque
from utils.logger import Logger
from utils.types import Result

T = TypeVar('T')


class PerformanceMonitor:
    """Performance monitoring and profiling utilities"""
    
    def __init__(self):
        self.logger = Logger.get_logger(__name__)
        self.metrics = defaultdict(list)
        self.active_timers = {}
        self.lock = threading.Lock()
    
    def start_timer(self, name: str) -> None:
        """Start a performance timer"""
        with self.lock:
            self.active_timers[name] = time.time()
    
    def end_timer(self, name: str) -> float:
        """End a performance timer and return duration"""
        with self.lock:
            if name not in self.active_timers:
                self.logger.warning(f"Timer '{name}' was not started")
                return 0.0
            
            duration = time.time() - self.active_timers[name]
            del self.active_timers[name]
            
            # Store metric
            self.metrics[name].append(duration)
            
            return duration
    
    @contextmanager
    def timer(self, name: str):
        """Context manager for timing code blocks"""
        self.start_timer(name)
        try:
            yield
        finally:
            duration = self.end_timer(name)
            self.logger.debug(f"Timer '{name}': {duration:.4f}s")
    
    def get_metrics(self, name: Optional[str] = None) -> Dict[str, List[float]]:
        """Get performance metrics"""
        with self.lock:
            if name:
                return {name: self.metrics.get(name, [])}
            return dict(self.metrics)
    
    def get_average_time(self, name: str) -> float:
        """Get average time for a metric"""
        times = self.metrics.get(name, [])
        return sum(times) / len(times) if times else 0.0
    
    def get_total_time(self, name: str) -> float:
        """Get total time for a metric"""
        return sum(self.metrics.get(name, []))
    
    def clear_metrics(self, name: Optional[str] = None) -> None:
        """Clear performance metrics"""
        with self.lock:
            if name:
                self.metrics[name] = []
            else:
                self.metrics.clear()
    
    def get_slowest_operations(self, limit: int = 10) -> List[Tuple[str, float]]:
        """Get slowest operations by average time"""
        operation_times = []
        for name, times in self.metrics.items():
            if times:
                avg_time = sum(times) / len(times)
                operation_times.append((name, avg_time))
        
        return sorted(operation_times, key=lambda x: x[1], reverse=True)[:limit]


def time_function(name: Optional[str] = None):
    """Decorator to time function execution"""
    def decorator(func: Callable[..., T]) -> Callable[..., T]:
        timer_name = name or f"{func.__module__}.{func.__name__}"
        
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> T:
            monitor = PerformanceMonitor()
            with monitor.timer(timer_name):
                return func(*args, **kwargs)
        
        return wrapper
    return decorator


def profile_memory(func: Callable[..., T]) -> Callable[..., T]:
    """Decorator to profile memory usage"""
    @functools.wraps(func)
    def wrapper(*args, **kwargs) -> T:
        import psutil
        import os
        
        process = psutil.Process(os.getpid())
        memory_before = process.memory_info().rss / 1024 / 1024  # MB
        
        result = func(*args, **kwargs)
        
        memory_after = process.memory_info().rss / 1024 / 1024  # MB
        memory_used = memory_after - memory_before
        
        Logger.get_logger(__name__).debug(
            f"Memory usage for {func.__name__}: {memory_used:.2f} MB"
        )
        
        return result
    
    return wrapper


class Cache:
    """Simple in-memory cache with TTL support"""
    
    def __init__(self, max_size: int = 1000, default_ttl: float = 3600):
        self.max_size = max_size
        self.default_ttl = default_ttl
        self.cache = {}
        self.timestamps = {}
        self.access_times = {}
        self.lock = threading.Lock()
    
    def get(self, key: str) -> Optional[Any]:
        """Get value from cache"""
        with self.lock:
            if key not in self.cache:
                return None
            
            # Check TTL
            if time.time() - self.timestamps[key] > self.default_ttl:
                self._remove_key(key)
                return None
            
            # Update access time
            self.access_times[key] = time.time()
            return self.cache[key]
    
    def set(self, key: str, value: Any, ttl: Optional[float] = None) -> None:
        """Set value in cache"""
        with self.lock:
            # Remove oldest items if cache is full
            if len(self.cache) >= self.max_size and key not in self.cache:
                self._evict_oldest()
            
            self.cache[key] = value
            self.timestamps[key] = time.time()
            self.access_times[key] = time.time()
    
    def _remove_key(self, key: str) -> None:
        """Remove key from cache"""
        if key in self.cache:
            del self.cache[key]
            del self.timestamps[key]
            del self.access_times[key]
    
    def _evict_oldest(self) -> None:
        """Remove oldest accessed item"""
        if not self.access_times:
            return
        
        oldest_key = min(self.access_times.keys(), key=lambda k: self.access_times[k])
        self._remove_key(oldest_key)
    
    def clear(self) -> None:
        """Clear all cache entries"""
        with self.lock:
            self.cache.clear()
            self.timestamps.clear()
            self.access_times.clear()
    
    def size(self) -> int:
        """Get cache size"""
        return len(self.cache)
    
    def hit_rate(self) -> float:
        """Calculate cache hit rate (simplified)"""
        # This is a simplified implementation
        # In a real system, you'd track hits and misses
        return 0.0


def cached(ttl: float = 3600, max_size: int = 1000):
    """Decorator to cache function results"""
    def decorator(func: Callable[..., T]) -> Callable[..., T]:
        cache = Cache(max_size=max_size, default_ttl=ttl)
        
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> T:
            # Create cache key from arguments
            key = f"{func.__name__}:{hash(str(args) + str(kwargs))}"
            
            # Try to get from cache
            result = cache.get(key)
            if result is not None:
                return result
            
            # Compute and cache result
            result = func(*args, **kwargs)
            cache.set(key, result, ttl)
            return result
        
        return wrapper
    return decorator


class ConnectionPool:
    """Simple connection pool for database connections"""
    
    def __init__(self, factory: Callable[[], Any], max_size: int = 10):
        self.factory = factory
        self.max_size = max_size
        self.pool = deque()
        self.active_connections = set()
        self.lock = threading.Lock()
    
    def get_connection(self) -> Any:
        """Get a connection from the pool"""
        with self.lock:
            if self.pool:
                conn = self.pool.popleft()
                self.active_connections.add(conn)
                return conn
            
            if len(self.active_connections) < self.max_size:
                conn = self.factory()
                self.active_connections.add(conn)
                return conn
            
            # Pool is full, wait for a connection to be returned
            # This is a simplified implementation
            return None
    
    def return_connection(self, conn: Any) -> None:
        """Return a connection to the pool"""
        with self.lock:
            if conn in self.active_connections:
                self.active_connections.remove(conn)
                self.pool.append(conn)
    
    def close_all(self) -> None:
        """Close all connections in the pool"""
        with self.lock:
            for conn in list(self.pool) + list(self.active_connections):
                try:
                    if hasattr(conn, 'close'):
                        conn.close()
                except Exception:
                    pass
            
            self.pool.clear()
            self.active_connections.clear()


class BatchProcessor:
    """Process items in batches for better performance"""
    
    def __init__(self, batch_size: int = 100, delay: float = 0.1):
        self.batch_size = batch_size
        self.delay = delay
        self.batch = []
        self.lock = threading.Lock()
        self.logger = Logger.get_logger(__name__)
    
    def add_item(self, item: Any) -> None:
        """Add item to current batch"""
        with self.lock:
            self.batch.append(item)
            
            if len(self.batch) >= self.batch_size:
                self._process_batch()
    
    def _process_batch(self) -> None:
        """Process current batch"""
        if not self.batch:
            return
        
        batch_to_process = self.batch.copy()
        self.batch.clear()
        
        # Process batch in a separate thread to avoid blocking
        threading.Thread(
            target=self._process_batch_async,
            args=(batch_to_process,),
            daemon=True
        ).start()
    
    def _process_batch_async(self, batch: List[Any]) -> None:
        """Process batch asynchronously"""
        try:
            self.logger.debug(f"Processing batch of {len(batch)} items")
            # Override this method in subclasses
            self.process_batch(batch)
        except Exception as e:
            self.logger.error(f"Error processing batch: {e}")
    
    def process_batch(self, batch: List[Any]) -> None:
        """Process a batch of items (override in subclasses)"""
        pass
    
    def flush(self) -> None:
        """Process remaining items in batch"""
        with self.lock:
            if self.batch:
                self._process_batch()


class RateLimiter:
    """Rate limiter to control request frequency"""
    
    def __init__(self, max_requests: int, time_window: float):
        self.max_requests = max_requests
        self.time_window = time_window
        self.requests = deque()
        self.lock = threading.Lock()
    
    def is_allowed(self) -> bool:
        """Check if request is allowed"""
        with self.lock:
            now = time.time()
            
            # Remove old requests
            while self.requests and self.requests[0] <= now - self.time_window:
                self.requests.popleft()
            
            # Check if we can make a new request
            if len(self.requests) < self.max_requests:
                self.requests.append(now)
                return True
            
            return False
    
    def wait_time(self) -> float:
        """Get time to wait before next request is allowed"""
        with self.lock:
            if not self.requests:
                return 0.0
            
            oldest_request = self.requests[0]
            return max(0.0, oldest_request + self.time_window - time.time())


def optimize_database_queries(func: Callable[..., T]) -> Callable[..., T]:
    """Decorator to optimize database queries"""
    @functools.wraps(func)
    def wrapper(*args, **kwargs) -> T:
        # Add query optimization logic here
        # For example, enable query caching, use prepared statements, etc.
        return func(*args, **kwargs)
    
    return wrapper


def optimize_file_operations(func: Callable[..., T]) -> Callable[..., T]:
    """Decorator to optimize file operations"""
    @functools.wraps(func)
    def wrapper(*args, **kwargs) -> T:
        # Add file operation optimization logic here
        # For example, use buffered I/O, async operations, etc.
        return func(*args, **kwargs)
    
    return wrapper


def optimize_memory_usage(func: Callable[..., T]) -> Callable[..., T]:
    """Decorator to optimize memory usage"""
    @functools.wraps(func)
    def wrapper(*args, **kwargs) -> T:
        # Add memory optimization logic here
        # For example, use generators, delete large objects, etc.
        return func(*args, **kwargs)
    
    return wrapper


# Global performance monitor instance
performance_monitor = PerformanceMonitor()


def get_performance_stats() -> Dict[str, Any]:
    """Get overall performance statistics"""
    metrics = performance_monitor.get_metrics()
    
    stats = {
        'total_operations': sum(len(times) for times in metrics.values()),
        'unique_operations': len(metrics),
        'slowest_operations': performance_monitor.get_slowest_operations(5)
    }
    
    return stats


def log_performance_summary() -> None:
    """Log performance summary"""
    stats = get_performance_stats()
    logger = Logger.get_logger(__name__)
    
    logger.info(f"Performance Summary:")
    logger.info(f"  Total operations: {stats['total_operations']}")
    logger.info(f"  Unique operations: {stats['unique_operations']}")
    
    if stats['slowest_operations']:
        logger.info("  Slowest operations:")
        for name, avg_time in stats['slowest_operations']:
            logger.info(f"    {name}: {avg_time:.4f}s average")


def main():
    """Test performance utilities"""
    monitor = PerformanceMonitor()
    
    # Test timing
    with monitor.timer("test_operation"):
        time.sleep(0.1)
    
    # Test decorators
    @time_function("test_function")
    def test_func():
        time.sleep(0.05)
        return "test"
    
    result = test_func()
    print(f"Function result: {result}")
    
    # Test cache
    cache = Cache(max_size=10, default_ttl=1.0)
    cache.set("test_key", "test_value")
    print(f"Cache get: {cache.get('test_key')}")
    
    # Test rate limiter
    limiter = RateLimiter(max_requests=5, time_window=1.0)
    for i in range(7):
        allowed = limiter.is_allowed()
        print(f"Request {i}: {'allowed' if allowed else 'blocked'}")
    
    # Print performance stats
    log_performance_summary()


if __name__ == "__main__":
    main()

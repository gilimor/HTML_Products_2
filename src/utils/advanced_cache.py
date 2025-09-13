#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Advanced Caching System
=======================

High-performance caching system with multiple backends and intelligent eviction policies.
"""

import time
import threading
import hashlib
import pickle
import json
from typing import Any, Dict, List, Optional, Union, Callable, Tuple
from collections import OrderedDict, defaultdict
from dataclasses import dataclass
from enum import Enum
from pathlib import Path
import sqlite3
import mmap
import os

from utils.logger import Logger


class CacheBackend(Enum):
    """Available cache backends."""
    MEMORY = "memory"
    DISK = "disk"
    REDIS = "redis"
    HYBRID = "hybrid"


class EvictionPolicy(Enum):
    """Cache eviction policies."""
    LRU = "lru"  # Least Recently Used
    LFU = "lfu"  # Least Frequently Used
    TTL = "ttl"  # Time To Live
    SIZE = "size"  # Size-based


@dataclass
class CacheConfig:
    """Cache configuration."""
    backend: CacheBackend = CacheBackend.MEMORY
    max_size: int = 1000
    max_memory_mb: int = 100
    ttl_seconds: int = 3600
    eviction_policy: EvictionPolicy = EvictionPolicy.LRU
    disk_path: Optional[str] = None
    compression: bool = True
    serialization: str = "pickle"  # pickle, json, msgpack
    enable_metrics: bool = True


@dataclass
class CacheEntry:
    """Cache entry with metadata."""
    key: str
    value: Any
    created_at: float
    last_accessed: float
    access_count: int = 0
    size_bytes: int = 0
    ttl: Optional[float] = None
    
    def is_expired(self) -> bool:
        """Check if entry is expired."""
        if self.ttl is None:
            return False
        return time.time() - self.created_at > self.ttl
    
    def update_access(self):
        """Update access statistics."""
        self.last_accessed = time.time()
        self.access_count += 1


class MemoryCache:
    """High-performance in-memory cache."""
    
    def __init__(self, config: CacheConfig):
        self.config = config
        self.logger = Logger.get_logger(__name__)
        self._cache: OrderedDict[str, CacheEntry] = OrderedDict()
        self._lock = threading.RLock()
        self._metrics = {
            'hits': 0,
            'misses': 0,
            'evictions': 0,
            'size_bytes': 0
        }
    
    def get(self, key: str) -> Optional[Any]:
        """Get value from cache."""
        with self._lock:
            if key not in self._cache:
                self._metrics['misses'] += 1
                return None
            
            entry = self._cache[key]
            
            # Check if expired
            if entry.is_expired():
                del self._cache[key]
                self._metrics['misses'] += 1
                return None
            
            # Update access stats
            entry.update_access()
            
            # Move to end (LRU)
            self._cache.move_to_end(key)
            
            self._metrics['hits'] += 1
            return entry.value
    
    def set(self, key: str, value: Any, ttl: Optional[float] = None) -> bool:
        """Set value in cache."""
        with self._lock:
            # Calculate size
            size_bytes = self._calculate_size(value)
            
            # Check if we need to evict
            if self._should_evict(size_bytes):
                self._evict_entries(size_bytes)
            
            # Create entry
            entry = CacheEntry(
                key=key,
                value=value,
                created_at=time.time(),
                last_accessed=time.time(),
                size_bytes=size_bytes,
                ttl=ttl or self.config.ttl_seconds
            )
            
            # Store entry
            self._cache[key] = entry
            self._metrics['size_bytes'] += size_bytes
            
            return True
    
    def delete(self, key: str) -> bool:
        """Delete key from cache."""
        with self._lock:
            if key in self._cache:
                entry = self._cache[key]
                self._metrics['size_bytes'] -= entry.size_bytes
                del self._cache[key]
                return True
            return False
    
    def clear(self):
        """Clear all entries."""
        with self._lock:
            self._cache.clear()
            self._metrics['size_bytes'] = 0
    
    def _calculate_size(self, value: Any) -> int:
        """Calculate size of value in bytes."""
        try:
            if self.config.serialization == "pickle":
                return len(pickle.dumps(value))
            elif self.config.serialization == "json":
                return len(json.dumps(value).encode('utf-8'))
            else:
                return len(str(value).encode('utf-8'))
        except Exception:
            return 1000  # Default size
    
    def _should_evict(self, new_size: int) -> bool:
        """Check if we need to evict entries."""
        if len(self._cache) >= self.config.max_size:
            return True
        
        if self._metrics['size_bytes'] + new_size > self.config.max_memory_mb * 1024 * 1024:
            return True
        
        return False
    
    def _evict_entries(self, required_space: int):
        """Evict entries based on policy."""
        if self.config.eviction_policy == EvictionPolicy.LRU:
            self._evict_lru(required_space)
        elif self.config.eviction_policy == EvictionPolicy.LFU:
            self._evict_lfu(required_space)
        elif self.config.eviction_policy == EvictionPolicy.TTL:
            self._evict_ttl(required_space)
        elif self.config.eviction_policy == EvictionPolicy.SIZE:
            self._evict_size(required_space)
    
    def _evict_lru(self, required_space: int):
        """Evict least recently used entries."""
        freed_space = 0
        while self._cache and freed_space < required_space:
            key, entry = self._cache.popitem(last=False)
            freed_space += entry.size_bytes
            self._metrics['evictions'] += 1
            self._metrics['size_bytes'] -= entry.size_bytes
    
    def _evict_lfu(self, required_space: int):
        """Evict least frequently used entries."""
        # Sort by access count
        sorted_entries = sorted(
            self._cache.items(),
            key=lambda x: x[1].access_count
        )
        
        freed_space = 0
        for key, entry in sorted_entries:
            if freed_space >= required_space:
                break
            
            del self._cache[key]
            freed_space += entry.size_bytes
            self._metrics['evictions'] += 1
            self._metrics['size_bytes'] -= entry.size_bytes
    
    def _evict_ttl(self, required_space: int):
        """Evict expired entries first, then by TTL."""
        current_time = time.time()
        
        # First, remove expired entries
        expired_keys = [
            key for key, entry in self._cache.items()
            if entry.is_expired()
        ]
        
        for key in expired_keys:
            entry = self._cache[key]
            del self._cache[key]
            self._metrics['evictions'] += 1
            self._metrics['size_bytes'] -= entry.size_bytes
        
        # If still need space, evict by TTL
        if self._should_evict(required_space):
            sorted_entries = sorted(
                self._cache.items(),
                key=lambda x: x[1].created_at
            )
            
            freed_space = 0
            for key, entry in sorted_entries:
                if freed_space >= required_space:
                    break
                
                del self._cache[key]
                freed_space += entry.size_bytes
                self._metrics['evictions'] += 1
                self._metrics['size_bytes'] -= entry.size_bytes
    
    def _evict_size(self, required_space: int):
        """Evict largest entries first."""
        sorted_entries = sorted(
            self._cache.items(),
            key=lambda x: x[1].size_bytes,
            reverse=True
        )
        
        freed_space = 0
        for key, entry in sorted_entries:
            if freed_space >= required_space:
                break
            
            del self._cache[key]
            freed_space += entry.size_bytes
            self._metrics['evictions'] += 1
            self._metrics['size_bytes'] -= entry.size_bytes
    
    def get_metrics(self) -> Dict[str, Any]:
        """Get cache metrics."""
        with self._lock:
            total_requests = self._metrics['hits'] + self._metrics['misses']
            hit_rate = self._metrics['hits'] / total_requests if total_requests > 0 else 0
            
            return {
                'hits': self._metrics['hits'],
                'misses': self._metrics['misses'],
                'hit_rate': hit_rate,
                'evictions': self._metrics['evictions'],
                'size_bytes': self._metrics['size_bytes'],
                'entries': len(self._cache),
                'max_size': self.config.max_size
            }


class DiskCache:
    """Disk-based cache with SQLite backend."""
    
    def __init__(self, config: CacheConfig):
        self.config = config
        self.logger = Logger.get_logger(__name__)
        self.db_path = config.disk_path or "cache.db"
        self._init_database()
        self._metrics = {
            'hits': 0,
            'misses': 0,
            'evictions': 0
        }
    
    def _init_database(self):
        """Initialize SQLite database."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS cache_entries (
                key TEXT PRIMARY KEY,
                value BLOB,
                created_at REAL,
                last_accessed REAL,
                access_count INTEGER,
                size_bytes INTEGER,
                ttl REAL
            )
        """)
        
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_created_at ON cache_entries(created_at)
        """)
        
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_last_accessed ON cache_entries(last_accessed)
        """)
        
        conn.commit()
        conn.close()
    
    def get(self, key: str) -> Optional[Any]:
        """Get value from disk cache."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT value, created_at, ttl FROM cache_entries
            WHERE key = ?
        """, (key,))
        
        result = cursor.fetchone()
        conn.close()
        
        if not result:
            self._metrics['misses'] += 1
            return None
        
        value, created_at, ttl = result
        
        # Check if expired
        if ttl and time.time() - created_at > ttl:
            self.delete(key)
            self._metrics['misses'] += 1
            return None
        
        # Update access stats
        self._update_access(key)
        
        # Deserialize value
        try:
            if self.config.serialization == "pickle":
                return pickle.loads(value)
            elif self.config.serialization == "json":
                return json.loads(value.decode('utf-8'))
            else:
                return value.decode('utf-8')
        except Exception as e:
            self.logger.error(f"Failed to deserialize cache value: {e}")
            self._metrics['misses'] += 1
            return None
    
    def set(self, key: str, value: Any, ttl: Optional[float] = None) -> bool:
        """Set value in disk cache."""
        try:
            # Serialize value
            if self.config.serialization == "pickle":
                serialized = pickle.dumps(value)
            elif self.config.serialization == "json":
                serialized = json.dumps(value).encode('utf-8')
            else:
                serialized = str(value).encode('utf-8')
            
            size_bytes = len(serialized)
            created_at = time.time()
            ttl_value = ttl or self.config.ttl_seconds
            
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute("""
                INSERT OR REPLACE INTO cache_entries
                (key, value, created_at, last_accessed, access_count, size_bytes, ttl)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (key, serialized, created_at, created_at, 0, size_bytes, ttl_value))
            
            conn.commit()
            conn.close()
            
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to set cache value: {e}")
            return False
    
    def delete(self, key: str) -> bool:
        """Delete key from disk cache."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("DELETE FROM cache_entries WHERE key = ?", (key,))
        deleted = cursor.rowcount > 0
        
        conn.commit()
        conn.close()
        
        return deleted
    
    def clear(self):
        """Clear all entries."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("DELETE FROM cache_entries")
        
        conn.commit()
        conn.close()
    
    def _update_access(self, key: str):
        """Update access statistics."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
            UPDATE cache_entries
            SET last_accessed = ?, access_count = access_count + 1
            WHERE key = ?
        """, (time.time(), key))
        
        conn.commit()
        conn.close()
    
    def get_metrics(self) -> Dict[str, Any]:
        """Get cache metrics."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("SELECT COUNT(*) FROM cache_entries")
        entries = cursor.fetchone()[0]
        
        cursor.execute("SELECT SUM(size_bytes) FROM cache_entries")
        size_bytes = cursor.fetchone()[0] or 0
        
        conn.close()
        
        total_requests = self._metrics['hits'] + self._metrics['misses']
        hit_rate = self._metrics['hits'] / total_requests if total_requests > 0 else 0
        
        return {
            'hits': self._metrics['hits'],
            'misses': self._metrics['misses'],
            'hit_rate': hit_rate,
            'evictions': self._metrics['evictions'],
            'size_bytes': size_bytes,
            'entries': entries
        }


class AdvancedCache:
    """Advanced caching system with multiple backends."""
    
    def __init__(self, config: CacheConfig):
        self.config = config
        self.logger = Logger.get_logger(__name__)
        
        # Initialize backends
        if config.backend == CacheBackend.MEMORY:
            self._cache = MemoryCache(config)
        elif config.backend == CacheBackend.DISK:
            self._cache = DiskCache(config)
        elif config.backend == CacheBackend.HYBRID:
            self._cache = HybridCache(config)
        else:
            raise ValueError(f"Unsupported cache backend: {config.backend}")
    
    def get(self, key: str) -> Optional[Any]:
        """Get value from cache."""
        return self._cache.get(key)
    
    def set(self, key: str, value: Any, ttl: Optional[float] = None) -> bool:
        """Set value in cache."""
        return self._cache.set(key, value, ttl)
    
    def delete(self, key: str) -> bool:
        """Delete key from cache."""
        return self._cache.delete(key)
    
    def clear(self):
        """Clear all entries."""
        self._cache.clear()
    
    def get_metrics(self) -> Dict[str, Any]:
        """Get cache metrics."""
        return self._cache.get_metrics()
    
    def cached(self, ttl: Optional[float] = None, key_func: Optional[Callable] = None):
        """Decorator for caching function results."""
        def decorator(func: Callable) -> Callable:
            def wrapper(*args, **kwargs):
                # Generate cache key
                if key_func:
                    cache_key = key_func(*args, **kwargs)
                else:
                    cache_key = self._generate_key(func.__name__, args, kwargs)
                
                # Try to get from cache
                result = self.get(cache_key)
                if result is not None:
                    return result
                
                # Execute function and cache result
                result = func(*args, **kwargs)
                self.set(cache_key, result, ttl)
                
                return result
            
            return wrapper
        return decorator
    
    def _generate_key(self, func_name: str, args: tuple, kwargs: dict) -> str:
        """Generate cache key from function name and arguments."""
        key_data = {
            'func': func_name,
            'args': args,
            'kwargs': sorted(kwargs.items())
        }
        
        key_string = json.dumps(key_data, sort_keys=True)
        return hashlib.md5(key_string.encode()).hexdigest()


class HybridCache:
    """Hybrid cache with memory and disk backends."""
    
    def __init__(self, config: CacheConfig):
        self.config = config
        self.logger = Logger.get_logger(__name__)
        
        # Memory cache for hot data
        memory_config = CacheConfig(
            backend=CacheBackend.MEMORY,
            max_size=config.max_size // 2,
            max_memory_mb=config.max_memory_mb // 2,
            ttl_seconds=config.ttl_seconds,
            eviction_policy=config.eviction_policy
        )
        self._memory_cache = MemoryCache(memory_config)
        
        # Disk cache for cold data
        disk_config = CacheConfig(
            backend=CacheBackend.DISK,
            max_size=config.max_size,
            ttl_seconds=config.ttl_seconds,
            disk_path=config.disk_path
        )
        self._disk_cache = DiskCache(disk_config)
    
    def get(self, key: str) -> Optional[Any]:
        """Get value from hybrid cache."""
        # Try memory first
        result = self._memory_cache.get(key)
        if result is not None:
            return result
        
        # Try disk
        result = self._disk_cache.get(key)
        if result is not None:
            # Promote to memory
            self._memory_cache.set(key, result)
            return result
        
        return None
    
    def set(self, key: str, value: Any, ttl: Optional[float] = None) -> bool:
        """Set value in hybrid cache."""
        # Set in both caches
        memory_success = self._memory_cache.set(key, value, ttl)
        disk_success = self._disk_cache.set(key, value, ttl)
        
        return memory_success and disk_success
    
    def delete(self, key: str) -> bool:
        """Delete key from hybrid cache."""
        memory_success = self._memory_cache.delete(key)
        disk_success = self._disk_cache.delete(key)
        
        return memory_success or disk_success
    
    def clear(self):
        """Clear all entries."""
        self._memory_cache.clear()
        self._disk_cache.clear()
    
    def get_metrics(self) -> Dict[str, Any]:
        """Get hybrid cache metrics."""
        memory_metrics = self._memory_cache.get_metrics()
        disk_metrics = self._disk_cache.get_metrics()
        
        return {
            'memory': memory_metrics,
            'disk': disk_metrics,
            'total_hits': memory_metrics['hits'] + disk_metrics['hits'],
            'total_misses': memory_metrics['misses'] + disk_metrics['misses'],
            'total_entries': memory_metrics['entries'] + disk_metrics['entries']
        }


# Global cache instance
_cache_instance: Optional[AdvancedCache] = None


def get_cache(config: Optional[CacheConfig] = None) -> AdvancedCache:
    """Get global cache instance."""
    global _cache_instance
    
    if _cache_instance is None:
        if config is None:
            config = CacheConfig()
        _cache_instance = AdvancedCache(config)
    
    return _cache_instance


def clear_cache():
    """Clear global cache."""
    global _cache_instance
    if _cache_instance:
        _cache_instance.clear()


def get_cache_metrics() -> Dict[str, Any]:
    """Get global cache metrics."""
    global _cache_instance
    if _cache_instance:
        return _cache_instance.get_metrics()
    return {}

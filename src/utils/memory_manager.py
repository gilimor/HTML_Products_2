#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Advanced Memory Management System
=================================

Comprehensive memory management with garbage collection, memory pools, and leak detection.
"""

import gc
import sys
import threading
import time
import weakref
import psutil
from typing import Any, Dict, List, Optional, Callable, Set, Tuple
from dataclasses import dataclass
from collections import defaultdict, deque
from enum import Enum
import tracemalloc
import objgraph

from utils.logger import Logger


class MemoryPoolType(Enum):
    """Memory pool types."""
    SMALL = "small"      # < 1KB
    MEDIUM = "medium"    # 1KB - 1MB
    LARGE = "large"      # > 1MB


@dataclass
class MemoryBlock:
    """Memory block in pool."""
    id: str
    size: int
    pool_type: MemoryPoolType
    created_at: float
    last_accessed: float
    data: Any
    ref_count: int = 1


@dataclass
class MemoryStats:
    """Memory statistics."""
    total_memory: int
    available_memory: int
    used_memory: int
    memory_percent: float
    process_memory: int
    python_objects: int
    gc_objects: int
    memory_pools: Dict[str, int]


class MemoryPool:
    """Memory pool for efficient allocation."""
    
    def __init__(self, pool_type: MemoryPoolType, max_size: int = 1000):
        self.pool_type = pool_type
        self.max_size = max_size
        self.blocks: Dict[str, MemoryBlock] = {}
        self.free_blocks: deque = deque()
        self.used_blocks: Set[str] = set()
        self._lock = threading.RLock()
        self._block_counter = 0
    
    def allocate(self, size: int, data: Any = None) -> str:
        """Allocate memory block."""
        with self._lock:
            # Check if we can reuse a free block
            if self.free_blocks:
                block_id = self.free_blocks.popleft()
                block = self.blocks[block_id]
                block.size = size
                block.data = data
                block.last_accessed = time.time()
                block.ref_count = 1
                self.used_blocks.add(block_id)
                return block_id
            
            # Create new block
            block_id = f"{self.pool_type.value}_{self._block_counter}"
            self._block_counter += 1
            
            block = MemoryBlock(
                id=block_id,
                size=size,
                pool_type=self.pool_type,
                created_at=time.time(),
                last_accessed=time.time(),
                data=data
            )
            
            self.blocks[block_id] = block
            self.used_blocks.add(block_id)
            
            return block_id
    
    def deallocate(self, block_id: str) -> bool:
        """Deallocate memory block."""
        with self._lock:
            if block_id not in self.blocks:
                return False
            
            block = self.blocks[block_id]
            block.ref_count -= 1
            
            if block.ref_count <= 0:
                self.used_blocks.discard(block_id)
                
                # Add to free blocks for reuse
                if len(self.free_blocks) < self.max_size:
                    self.free_blocks.append(block_id)
                else:
                    # Remove oldest free block
                    old_block_id = self.free_blocks.popleft()
                    del self.blocks[old_block_id]
                    self.free_blocks.append(block_id)
            
            return True
    
    def get_block(self, block_id: str) -> Optional[MemoryBlock]:
        """Get memory block by ID."""
        with self._lock:
            if block_id in self.blocks:
                block = self.blocks[block_id]
                block.last_accessed = time.time()
                return block
            return None
    
    def get_stats(self) -> Dict[str, Any]:
        """Get pool statistics."""
        with self._lock:
            total_size = sum(block.size for block in self.blocks.values())
            used_size = sum(block.size for block_id, block in self.blocks.items() 
                          if block_id in self.used_blocks)
            
            return {
                'pool_type': self.pool_type.value,
                'total_blocks': len(self.blocks),
                'used_blocks': len(self.used_blocks),
                'free_blocks': len(self.free_blocks),
                'total_size': total_size,
                'used_size': used_size,
                'free_size': total_size - used_size
            }


class GarbageCollector:
    """Advanced garbage collection manager."""
    
    def __init__(self):
        self.logger = Logger.get_logger(__name__)
        self.gc_stats = {
            'collections': 0,
            'collected_objects': 0,
            'uncollectable': 0,
            'last_collection': 0
        }
        self._lock = threading.Lock()
    
    def collect(self, generation: Optional[int] = None) -> Dict[str, Any]:
        """Perform garbage collection."""
        with self._lock:
            start_time = time.time()
            
            if generation is not None:
                collected = gc.collect(generation)
            else:
                collected = gc.collect()
            
            end_time = time.time()
            
            # Update stats
            self.gc_stats['collections'] += 1
            self.gc_stats['collected_objects'] += collected
            self.gc_stats['last_collection'] = end_time
            
            # Get uncollectable objects
            uncollectable = len(gc.garbage)
            self.gc_stats['uncollectable'] = uncollectable
            
            self.logger.debug(f"Garbage collection: {collected} objects collected in {end_time - start_time:.3f}s")
            
            return {
                'collected': collected,
                'duration': end_time - start_time,
                'uncollectable': uncollectable,
                'generation': generation
            }
    
    def get_gc_stats(self) -> Dict[str, Any]:
        """Get garbage collection statistics."""
        with self._lock:
            return dict(self.gc_stats)
    
    def get_generation_counts(self) -> List[int]:
        """Get object counts by generation."""
        return gc.get_count()
    
    def get_generation_thresholds(self) -> List[int]:
        """Get collection thresholds by generation."""
        return gc.get_threshold()
    
    def set_threshold(self, generation: int, threshold: int):
        """Set collection threshold for generation."""
        gc.set_threshold(threshold)
        self.logger.info(f"Set GC threshold for generation {generation} to {threshold}")


class MemoryLeakDetector:
    """Memory leak detection system."""
    
    def __init__(self):
        self.logger = Logger.get_logger(__name__)
        self.snapshots: List[Tuple[float, tracemalloc.Snapshot]] = []
        self.object_counts: Dict[str, List[Tuple[float, int]]] = defaultdict(list)
        self._lock = threading.Lock()
        self._monitoring = False
        self._monitor_thread = None
    
    def start_monitoring(self, interval: float = 30.0):
        """Start memory leak monitoring."""
        if self._monitoring:
            return
        
        tracemalloc.start()
        self._monitoring = True
        self._monitor_thread = threading.Thread(
            target=self._monitor_loop,
            args=(interval,),
            daemon=True
        )
        self._monitor_thread.start()
        self.logger.info("Memory leak monitoring started")
    
    def stop_monitoring(self):
        """Stop memory leak monitoring."""
        self._monitoring = False
        if self._monitor_thread:
            self._monitor_thread.join()
        tracemalloc.stop()
        self.logger.info("Memory leak monitoring stopped")
    
    def _monitor_loop(self, interval: float):
        """Main monitoring loop."""
        while self._monitoring:
            try:
                self._take_snapshot()
                self._check_for_leaks()
                time.sleep(interval)
            except Exception as e:
                self.logger.error(f"Error in memory leak monitoring: {e}")
    
    def _take_snapshot(self):
        """Take memory snapshot."""
        snapshot = tracemalloc.take_snapshot()
        timestamp = time.time()
        
        with self._lock:
            self.snapshots.append((timestamp, snapshot))
            
            # Keep only last 100 snapshots
            if len(self.snapshots) > 100:
                self.snapshots.pop(0)
    
    def _check_for_leaks(self):
        """Check for potential memory leaks."""
        if len(self.snapshots) < 2:
            return
        
        with self._lock:
            current_snapshot = self.snapshots[-1][1]
            previous_snapshot = self.snapshots[-2][1]
        
        # Compare snapshots
        top_stats = current_snapshot.compare_to(previous_snapshot, 'lineno')
        
        # Check for significant memory growth
        for stat in top_stats[:10]:
            if stat.size_diff > 1024 * 1024:  # 1MB growth
                self.logger.warning(f"Potential memory leak detected: {stat.traceback.format()}")
    
    def get_leak_report(self) -> Dict[str, Any]:
        """Generate memory leak report."""
        with self._lock:
            if len(self.snapshots) < 2:
                return {}
            
            current_snapshot = self.snapshots[-1][1]
            previous_snapshot = self.snapshots[-2][1]
        
        # Compare snapshots
        top_stats = current_snapshot.compare_to(previous_snapshot, 'lineno')
        
        leaks = []
        for stat in top_stats[:20]:
            if stat.size_diff > 0:
                leaks.append({
                    'size_diff': stat.size_diff,
                    'traceback': stat.traceback.format(),
                    'count_diff': stat.count_diff
                })
        
        return {
            'leaks_detected': len(leaks),
            'top_leaks': leaks[:10],
            'total_snapshots': len(self.snapshots)
        }


class MemoryProfiler:
    """Memory profiling utilities."""
    
    def __init__(self):
        self.logger = Logger.get_logger(__name__)
        self.profiles: Dict[str, Dict] = {}
        self._lock = threading.Lock()
    
    def profile_function(self, func_name: str):
        """Decorator to profile function memory usage."""
        def decorator(func: Callable) -> Callable:
            def wrapper(*args, **kwargs):
                # Get initial memory
                initial_memory = self._get_memory_usage()
                
                try:
                    result = func(*args, **kwargs)
                    return result
                finally:
                    # Get final memory
                    final_memory = self._get_memory_usage()
                    memory_delta = final_memory - initial_memory
                    
                    # Update profile
                    self._update_profile(func_name, memory_delta)
            
            return wrapper
        return decorator
    
    def _get_memory_usage(self) -> int:
        """Get current memory usage."""
        process = psutil.Process()
        return process.memory_info().rss
    
    def _update_profile(self, func_name: str, memory_delta: int):
        """Update function memory profile."""
        with self._lock:
            if func_name not in self.profiles:
                self.profiles[func_name] = {
                    'call_count': 0,
                    'total_memory': 0,
                    'max_memory': 0,
                    'min_memory': float('inf'),
                    'avg_memory': 0
                }
            
            profile = self.profiles[func_name]
            profile['call_count'] += 1
            profile['total_memory'] += memory_delta
            profile['max_memory'] = max(profile['max_memory'], memory_delta)
            profile['min_memory'] = min(profile['min_memory'], memory_delta)
            profile['avg_memory'] = profile['total_memory'] / profile['call_count']
    
    def get_profile_stats(self, func_name: Optional[str] = None) -> Dict[str, Any]:
        """Get memory profile statistics."""
        with self._lock:
            if func_name:
                return self.profiles.get(func_name, {})
            else:
                return dict(self.profiles)
    
    def get_memory_usage_by_type(self) -> Dict[str, int]:
        """Get memory usage by object type."""
        try:
            # Get object counts by type
            type_counts = objgraph.most_common_types()
            
            # Estimate memory usage (rough approximation)
            memory_by_type = {}
            for obj_type, count in type_counts:
                # Rough estimate: 100 bytes per object
                memory_by_type[obj_type] = count * 100
            
            return memory_by_type
        except Exception as e:
            self.logger.error(f"Error getting memory usage by type: {e}")
            return {}


class MemoryManager:
    """Main memory management system."""
    
    def __init__(self):
        self.logger = Logger.get_logger(__name__)
        
        # Initialize components
        self.small_pool = MemoryPool(MemoryPoolType.SMALL)
        self.medium_pool = MemoryPool(MemoryPoolType.MEDIUM)
        self.large_pool = MemoryPool(MemoryPoolType.LARGE)
        
        self.gc = GarbageCollector()
        self.leak_detector = MemoryLeakDetector()
        self.profiler = MemoryProfiler()
        
        # Memory tracking
        self.allocations: Dict[str, str] = {}  # object_id -> pool_id
        self._lock = threading.Lock()
    
    def allocate(self, size: int, data: Any = None) -> str:
        """Allocate memory with appropriate pool."""
        if size < 1024:  # < 1KB
            pool = self.small_pool
        elif size < 1024 * 1024:  # < 1MB
            pool = self.medium_pool
        else:  # >= 1MB
            pool = self.large_pool
        
        block_id = pool.allocate(size, data)
        
        with self._lock:
            self.allocations[id(data)] = block_id
        
        return block_id
    
    def deallocate(self, data: Any) -> bool:
        """Deallocate memory."""
        with self._lock:
            object_id = id(data)
            if object_id not in self.allocations:
                return False
            
            block_id = self.allocations[object_id]
            del self.allocations[object_id]
        
        # Determine which pool to use
        if block_id.startswith('small_'):
            return self.small_pool.deallocate(block_id)
        elif block_id.startswith('medium_'):
            return self.medium_pool.deallocate(block_id)
        elif block_id.startswith('large_'):
            return self.large_pool.deallocate(block_id)
        
        return False
    
    def get_memory_stats(self) -> MemoryStats:
        """Get comprehensive memory statistics."""
        # System memory
        memory = psutil.virtual_memory()
        
        # Process memory
        process = psutil.Process()
        process_memory = process.memory_info().rss
        
        # Python objects
        python_objects = len(gc.get_objects())
        
        # GC objects
        gc_objects = sum(gc.get_count())
        
        # Memory pools
        pool_stats = {
            'small': self.small_pool.get_stats()['total_size'],
            'medium': self.medium_pool.get_stats()['total_size'],
            'large': self.large_pool.get_stats()['total_size']
        }
        
        return MemoryStats(
            total_memory=memory.total,
            available_memory=memory.available,
            used_memory=memory.used,
            memory_percent=memory.percent,
            process_memory=process_memory,
            python_objects=python_objects,
            gc_objects=gc_objects,
            memory_pools=pool_stats
        )
    
    def optimize_memory(self) -> Dict[str, Any]:
        """Perform memory optimization."""
        self.logger.info("Starting memory optimization...")
        
        # Get initial stats
        initial_stats = self.get_memory_stats()
        
        # Run garbage collection
        gc_result = self.gc.collect()
        
        # Get final stats
        final_stats = self.get_memory_stats()
        
        # Calculate improvement
        memory_freed = initial_stats.process_memory - final_stats.process_memory
        
        return {
            'initial_memory': initial_stats.process_memory,
            'final_memory': final_stats.process_memory,
            'memory_freed': memory_freed,
            'gc_result': gc_result,
            'optimization_successful': memory_freed > 0
        }
    
    def start_monitoring(self):
        """Start memory monitoring."""
        self.leak_detector.start_monitoring()
        self.logger.info("Memory monitoring started")
    
    def stop_monitoring(self):
        """Stop memory monitoring."""
        self.leak_detector.stop_monitoring()
        self.logger.info("Memory monitoring stopped")
    
    def get_optimization_report(self) -> Dict[str, Any]:
        """Generate memory optimization report."""
        stats = self.get_memory_stats()
        gc_stats = self.gc.get_gc_stats()
        leak_report = self.leak_detector.get_leak_report()
        profile_stats = self.profiler.get_profile_stats()
        
        return {
            'memory_stats': {
                'total_memory_mb': stats.total_memory / (1024 * 1024),
                'used_memory_mb': stats.used_memory / (1024 * 1024),
                'process_memory_mb': stats.process_memory / (1024 * 1024),
                'memory_percent': stats.memory_percent,
                'python_objects': stats.python_objects
            },
            'gc_stats': gc_stats,
            'leak_report': leak_report,
            'profile_stats': profile_stats,
            'pool_stats': {
                'small': self.small_pool.get_stats(),
                'medium': self.medium_pool.get_stats(),
                'large': self.large_pool.get_stats()
            }
        }


# Global memory manager instance
_memory_manager: Optional[MemoryManager] = None


def get_memory_manager() -> MemoryManager:
    """Get global memory manager instance."""
    global _memory_manager
    
    if _memory_manager is None:
        _memory_manager = MemoryManager()
    
    return _memory_manager


def allocate_memory(size: int, data: Any = None) -> str:
    """Allocate memory using global manager."""
    manager = get_memory_manager()
    return manager.allocate(size, data)


def deallocate_memory(data: Any) -> bool:
    """Deallocate memory using global manager."""
    manager = get_memory_manager()
    return manager.deallocate(data)


def profile_memory(func_name: str):
    """Profile function memory usage."""
    manager = get_memory_manager()
    return manager.profiler.profile_function(func_name)


def optimize_memory() -> Dict[str, Any]:
    """Optimize memory using global manager."""
    manager = get_memory_manager()
    return manager.optimize_memory()

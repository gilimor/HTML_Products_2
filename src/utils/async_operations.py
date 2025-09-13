#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Asynchronous Operations System
==============================

High-performance asynchronous operations with thread pools and async/await support.
"""

import asyncio
import threading
import time
import queue
from typing import Any, Callable, Dict, List, Optional, Union, Coroutine, Awaitable
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor, Future
from dataclasses import dataclass
from enum import Enum
import functools
import weakref

from utils.logger import Logger


class TaskPriority(Enum):
    """Task priority levels."""
    LOW = 1
    NORMAL = 2
    HIGH = 3
    CRITICAL = 4


@dataclass
class AsyncTask:
    """Asynchronous task definition."""
    id: str
    func: Callable
    args: tuple
    kwargs: dict
    priority: TaskPriority = TaskPriority.NORMAL
    timeout: Optional[float] = None
    retries: int = 0
    created_at: float = None
    started_at: Optional[float] = None
    completed_at: Optional[float] = None
    result: Any = None
    error: Optional[Exception] = None
    
    def __post_init__(self):
        if self.created_at is None:
            self.created_at = time.time()


class AsyncTaskManager:
    """Asynchronous task manager with priority queue."""
    
    def __init__(self, max_workers: int = 4, max_priority_workers: int = 2):
        self.max_workers = max_workers
        self.max_priority_workers = max_priority_workers
        self.logger = Logger.get_logger(__name__)
        
        # Task queues by priority
        self.task_queues = {
            TaskPriority.LOW: queue.PriorityQueue(),
            TaskPriority.NORMAL: queue.PriorityQueue(),
            TaskPriority.HIGH: queue.PriorityQueue(),
            TaskPriority.CRITICAL: queue.PriorityQueue()
        }
        
        # Thread pools
        self.normal_pool = ThreadPoolExecutor(max_workers=max_workers)
        self.priority_pool = ThreadPoolExecutor(max_workers=max_priority_workers)
        
        # Task tracking
        self.active_tasks: Dict[str, Future] = {}
        self.completed_tasks: Dict[str, AsyncTask] = {}
        self.task_counter = 0
        self._lock = threading.Lock()
        
        # Start worker threads
        self._start_workers()
    
    def _start_workers(self):
        """Start worker threads for each priority level."""
        # Normal priority workers
        for i in range(self.max_workers):
            thread = threading.Thread(
                target=self._worker_loop,
                args=(TaskPriority.NORMAL,),
                daemon=True
            )
            thread.start()
        
        # High priority workers
        for i in range(self.max_priority_workers):
            thread = threading.Thread(
                target=self._worker_loop,
                args=(TaskPriority.HIGH,),
                daemon=True
            )
            thread.start()
        
        # Critical priority workers
        thread = threading.Thread(
            target=self._worker_loop,
            args=(TaskPriority.CRITICAL,),
            daemon=True
        )
        thread.start()
    
    def _worker_loop(self, priority: TaskPriority):
        """Worker loop for processing tasks."""
        while True:
            try:
                # Get task from queue
                if priority == TaskPriority.CRITICAL:
                    # Critical tasks are processed immediately
                    try:
                        task = self.task_queues[priority].get_nowait()
                    except queue.Empty:
                        time.sleep(0.01)
                        continue
                else:
                    # Other priorities wait for tasks
                    task = self.task_queues[priority].get()
                
                # Process task
                self._process_task(task)
                
            except Exception as e:
                self.logger.error(f"Error in worker loop: {e}")
    
    def _process_task(self, task: AsyncTask):
        """Process a single task."""
        task.started_at = time.time()
        
        try:
            # Execute task
            if task.timeout:
                future = self.normal_pool.submit(task.func, *task.args, **task.kwargs)
                result = future.result(timeout=task.timeout)
            else:
                result = task.func(*task.args, **task.kwargs)
            
            task.result = result
            task.completed_at = time.time()
            
            self.logger.debug(f"Task {task.id} completed successfully")
            
        except Exception as e:
            task.error = e
            task.completed_at = time.time()
            
            self.logger.error(f"Task {task.id} failed: {e}")
            
            # Retry if configured
            if task.retries > 0:
                task.retries -= 1
                task.started_at = None
                task.error = None
                self.submit_task(task)
                return
        
        # Store completed task
        with self._lock:
            self.completed_tasks[task.id] = task
            if task.id in self.active_tasks:
                del self.active_tasks[task.id]
    
    def submit_task(self, task: AsyncTask) -> str:
        """Submit a task for execution."""
        with self._lock:
            task.id = f"task_{self.task_counter}"
            self.task_counter += 1
        
        # Add to appropriate queue
        self.task_queues[task.priority].put(task)
        
        # Track active task
        with self._lock:
            self.active_tasks[task.id] = Future()
        
        self.logger.debug(f"Task {task.id} submitted with priority {task.priority.name}")
        return task.id
    
    def submit(self, func: Callable, *args, priority: TaskPriority = TaskPriority.NORMAL,
               timeout: Optional[float] = None, retries: int = 0, **kwargs) -> str:
        """Submit a function for asynchronous execution."""
        task = AsyncTask(
            func=func,
            args=args,
            kwargs=kwargs,
            priority=priority,
            timeout=timeout,
            retries=retries
        )
        return self.submit_task(task)
    
    def get_task_status(self, task_id: str) -> Optional[Dict[str, Any]]:
        """Get task status."""
        with self._lock:
            if task_id in self.active_tasks:
                return {
                    'status': 'running',
                    'created_at': self.completed_tasks.get(task_id, {}).get('created_at'),
                    'started_at': self.completed_tasks.get(task_id, {}).get('started_at')
                }
            elif task_id in self.completed_tasks:
                task = self.completed_tasks[task_id]
                return {
                    'status': 'completed' if task.error is None else 'failed',
                    'created_at': task.created_at,
                    'started_at': task.started_at,
                    'completed_at': task.completed_at,
                    'duration': task.completed_at - task.created_at if task.completed_at else None,
                    'error': str(task.error) if task.error else None
                }
            else:
                return None
    
    def get_task_result(self, task_id: str) -> Any:
        """Get task result."""
        with self._lock:
            if task_id in self.completed_tasks:
                task = self.completed_tasks[task_id]
                if task.error:
                    raise task.error
                return task.result
            else:
                return None
    
    def wait_for_task(self, task_id: str, timeout: Optional[float] = None) -> Any:
        """Wait for task completion and return result."""
        start_time = time.time()
        
        while True:
            status = self.get_task_status(task_id)
            if not status:
                raise ValueError(f"Task {task_id} not found")
            
            if status['status'] in ['completed', 'failed']:
                return self.get_task_result(task_id)
            
            if timeout and time.time() - start_time > timeout:
                raise TimeoutError(f"Task {task_id} timed out")
            
            time.sleep(0.01)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get task manager statistics."""
        with self._lock:
            active_count = len(self.active_tasks)
            completed_count = len(self.completed_tasks)
            
            # Calculate success rate
            successful = sum(1 for task in self.completed_tasks.values() if task.error is None)
            success_rate = successful / completed_count if completed_count > 0 else 0
            
            # Calculate average duration
            durations = [
                task.completed_at - task.created_at
                for task in self.completed_tasks.values()
                if task.completed_at
            ]
            avg_duration = sum(durations) / len(durations) if durations else 0
            
            return {
                'active_tasks': active_count,
                'completed_tasks': completed_count,
                'success_rate': success_rate,
                'average_duration': avg_duration,
                'queue_sizes': {
                    priority.name: queue.qsize()
                    for priority, queue in self.task_queues.items()
                }
            }
    
    def shutdown(self, wait: bool = True):
        """Shutdown task manager."""
        self.normal_pool.shutdown(wait=wait)
        self.priority_pool.shutdown(wait=wait)


class AsyncDatabase:
    """Asynchronous database operations."""
    
    def __init__(self, task_manager: AsyncTaskManager):
        self.task_manager = task_manager
        self.logger = Logger.get_logger(__name__)
    
    def async_query(self, query: str, params: tuple = (), priority: TaskPriority = TaskPriority.NORMAL) -> str:
        """Execute database query asynchronously."""
        def execute_query():
            # This would be implemented with actual database connection
            import sqlite3
            conn = sqlite3.connect(":memory:")
            cursor = conn.cursor()
            cursor.execute(query, params)
            result = cursor.fetchall()
            conn.close()
            return result
        
        return self.task_manager.submit(execute_query, priority=priority)
    
    def async_insert(self, table: str, data: Dict[str, Any], priority: TaskPriority = TaskPriority.NORMAL) -> str:
        """Insert data asynchronously."""
        def execute_insert():
            # This would be implemented with actual database connection
            import sqlite3
            conn = sqlite3.connect(":memory:")
            cursor = conn.cursor()
            
            columns = list(data.keys())
            values = list(data.values())
            placeholders = ', '.join('?' * len(values))
            
            query = f"INSERT INTO {table} ({', '.join(columns)}) VALUES ({placeholders})"
            cursor.execute(query, values)
            conn.commit()
            conn.close()
            
            return cursor.lastrowid
        
        return self.task_manager.submit(execute_insert, priority=priority)
    
    def async_update(self, table: str, data: Dict[str, Any], where: str, params: tuple = (),
                    priority: TaskPriority = TaskPriority.NORMAL) -> str:
        """Update data asynchronously."""
        def execute_update():
            # This would be implemented with actual database connection
            import sqlite3
            conn = sqlite3.connect(":memory:")
            cursor = conn.cursor()
            
            set_clause = ', '.join(f"{key} = ?" for key in data.keys())
            query = f"UPDATE {table} SET {set_clause} WHERE {where}"
            cursor.execute(query, list(data.values()) + list(params))
            conn.commit()
            conn.close()
            
            return cursor.rowcount
        
        return self.task_manager.submit(execute_update, priority=priority)


class AsyncHTTP:
    """Asynchronous HTTP operations."""
    
    def __init__(self, task_manager: AsyncTaskManager):
        self.task_manager = task_manager
        self.logger = Logger.get_logger(__name__)
    
    def async_get(self, url: str, headers: Optional[Dict[str, str]] = None,
                 priority: TaskPriority = TaskPriority.NORMAL) -> str:
        """Make asynchronous GET request."""
        def execute_get():
            import urllib.request
            import urllib.parse
            
            req = urllib.request.Request(url)
            if headers:
                for key, value in headers.items():
                    req.add_header(key, value)
            
            with urllib.request.urlopen(req) as response:
                return response.read().decode('utf-8')
        
        return self.task_manager.submit(execute_get, priority=priority)
    
    def async_post(self, url: str, data: Dict[str, Any], headers: Optional[Dict[str, str]] = None,
                  priority: TaskPriority = TaskPriority.NORMAL) -> str:
        """Make asynchronous POST request."""
        def execute_post():
            import urllib.request
            import urllib.parse
            import json
            
            data_json = json.dumps(data).encode('utf-8')
            
            req = urllib.request.Request(url, data=data_json)
            req.add_header('Content-Type', 'application/json')
            
            if headers:
                for key, value in headers.items():
                    req.add_header(key, value)
            
            with urllib.request.urlopen(req) as response:
                return response.read().decode('utf-8')
        
        return self.task_manager.submit(execute_post, priority=priority)


class AsyncFileOperations:
    """Asynchronous file operations."""
    
    def __init__(self, task_manager: AsyncTaskManager):
        self.task_manager = task_manager
        self.logger = Logger.get_logger(__name__)
    
    def async_read_file(self, file_path: str, priority: TaskPriority = TaskPriority.NORMAL) -> str:
        """Read file asynchronously."""
        def execute_read():
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
        
        return self.task_manager.submit(execute_read, priority=priority)
    
    def async_write_file(self, file_path: str, content: str, priority: TaskPriority = TaskPriority.NORMAL) -> str:
        """Write file asynchronously."""
        def execute_write():
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            return len(content)
        
        return self.task_manager.submit(execute_write, priority=priority)
    
    def async_copy_file(self, src_path: str, dst_path: str, priority: TaskPriority = TaskPriority.NORMAL) -> str:
        """Copy file asynchronously."""
        def execute_copy():
            import shutil
            shutil.copy2(src_path, dst_path)
            return dst_path
        
        return self.task_manager.submit(execute_copy, priority=priority)


class AsyncBatchProcessor:
    """Batch processor for handling multiple async operations."""
    
    def __init__(self, task_manager: AsyncTaskManager):
        self.task_manager = task_manager
        self.logger = Logger.get_logger(__name__)
    
    def process_batch(self, operations: List[Callable], priority: TaskPriority = TaskPriority.NORMAL,
                     max_concurrent: int = 10) -> List[str]:
        """Process a batch of operations."""
        task_ids = []
        
        # Submit all operations
        for operation in operations:
            if callable(operation):
                task_id = self.task_manager.submit(operation, priority=priority)
                task_ids.append(task_id)
            else:
                self.logger.warning(f"Invalid operation: {operation}")
        
        return task_ids
    
    def wait_for_batch(self, task_ids: List[str], timeout: Optional[float] = None) -> List[Any]:
        """Wait for all tasks in batch to complete."""
        results = []
        
        for task_id in task_ids:
            try:
                result = self.task_manager.wait_for_task(task_id, timeout)
                results.append(result)
            except Exception as e:
                self.logger.error(f"Task {task_id} failed: {e}")
                results.append(None)
        
        return results
    
    def process_with_callback(self, operations: List[Callable], callback: Callable,
                            priority: TaskPriority = TaskPriority.NORMAL) -> List[str]:
        """Process operations with callback for each completion."""
        task_ids = []
        
        for operation in operations:
            def wrapped_operation(op=operation):
                result = op()
                callback(result)
                return result
            
            task_id = self.task_manager.submit(wrapped_operation, priority=priority)
            task_ids.append(task_id)
        
        return task_ids


# Global async operations instance
_async_instance: Optional[Dict[str, Any]] = None


def get_async_operations() -> Dict[str, Any]:
    """Get global async operations instance."""
    global _async_instance
    
    if _async_instance is None:
        task_manager = AsyncTaskManager()
        database = AsyncDatabase(task_manager)
        http = AsyncHTTP(task_manager)
        file_ops = AsyncFileOperations(task_manager)
        batch_processor = AsyncBatchProcessor(task_manager)
        
        _async_instance = {
            'task_manager': task_manager,
            'database': database,
            'http': http,
            'file_ops': file_ops,
            'batch_processor': batch_processor
        }
    
    return _async_instance


def async_task(priority: TaskPriority = TaskPriority.NORMAL, timeout: Optional[float] = None):
    """Decorator for making functions asynchronous."""
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            async_ops = get_async_operations()
            return async_ops['task_manager'].submit(
                func, *args, priority=priority, timeout=timeout, **kwargs
            )
        return wrapper
    return decorator


def shutdown_async_operations():
    """Shutdown async operations."""
    global _async_instance
    if _async_instance:
        _async_instance['task_manager'].shutdown()
        _async_instance = None

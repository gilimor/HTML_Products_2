#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Advanced Monitoring System
==========================

Comprehensive monitoring and metrics collection system.
"""

import time
import threading
import psutil
import json
import sqlite3
from typing import Any, Dict, List, Optional, Callable, Union
from dataclasses import dataclass, asdict
from datetime import datetime, timedelta
from collections import defaultdict, deque
from pathlib import Path
import logging

from utils.logger import Logger


@dataclass
class MetricData:
    """Metric data structure."""
    name: str
    value: Union[int, float, str]
    timestamp: float
    tags: Dict[str, str] = None
    metadata: Dict[str, Any] = None
    
    def __post_init__(self):
        if self.tags is None:
            self.tags = {}
        if self.metadata is None:
            self.metadata = {}


@dataclass
class AlertRule:
    """Alert rule configuration."""
    name: str
    metric_name: str
    condition: str  # ">", "<", ">=", "<=", "==", "!="
    threshold: float
    duration_seconds: int = 0
    enabled: bool = True
    action: Optional[Callable] = None
    message: str = ""


class MetricsCollector:
    """Metrics collection and storage."""
    
    def __init__(self, db_path: str = "metrics.db"):
        self.db_path = db_path
        self.logger = Logger.get_logger(__name__)
        self._metrics_buffer: deque = deque(maxlen=10000)
        self._lock = threading.Lock()
        self._init_database()
        self._start_collection()
    
    def _init_database(self):
        """Initialize metrics database."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS metrics (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                value REAL NOT NULL,
                timestamp REAL NOT NULL,
                tags TEXT,
                metadata TEXT
            )
        """)
        
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_name_timestamp ON metrics(name, timestamp)
        """)
        
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_timestamp ON metrics(timestamp)
        """)
        
        conn.commit()
        conn.close()
    
    def record_metric(self, metric: MetricData):
        """Record a metric."""
        with self._lock:
            self._metrics_buffer.append(metric)
    
    def record(self, name: str, value: Union[int, float, str], 
               tags: Optional[Dict[str, str]] = None,
               metadata: Optional[Dict[str, Any]] = None):
        """Record a metric with current timestamp."""
        metric = MetricData(
            name=name,
            value=value,
            timestamp=time.time(),
            tags=tags or {},
            metadata=metadata or {}
        )
        self.record_metric(metric)
    
    def _start_collection(self):
        """Start background metrics collection."""
        def collect_loop():
            while True:
                try:
                    self._flush_metrics()
                    time.sleep(5)  # Flush every 5 seconds
                except Exception as e:
                    self.logger.error(f"Error in metrics collection: {e}")
        
        thread = threading.Thread(target=collect_loop, daemon=True)
        thread.start()
    
    def _flush_metrics(self):
        """Flush metrics buffer to database."""
        if not self._metrics_buffer:
            return
        
        with self._lock:
            metrics_to_flush = list(self._metrics_buffer)
            self._metrics_buffer.clear()
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        for metric in metrics_to_flush:
            cursor.execute("""
                INSERT INTO metrics (name, value, timestamp, tags, metadata)
                VALUES (?, ?, ?, ?, ?)
            """, (
                metric.name,
                metric.value,
                metric.timestamp,
                json.dumps(metric.tags),
                json.dumps(metric.metadata)
            ))
        
        conn.commit()
        conn.close()
    
    def get_metrics(self, name: str, start_time: Optional[float] = None,
                   end_time: Optional[float] = None,
                   limit: int = 1000) -> List[MetricData]:
        """Get metrics by name and time range."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        query = "SELECT name, value, timestamp, tags, metadata FROM metrics WHERE name = ?"
        params = [name]
        
        if start_time:
            query += " AND timestamp >= ?"
            params.append(start_time)
        
        if end_time:
            query += " AND timestamp <= ?"
            params.append(end_time)
        
        query += " ORDER BY timestamp DESC LIMIT ?"
        params.append(limit)
        
        cursor.execute(query, params)
        results = cursor.fetchall()
        conn.close()
        
        metrics = []
        for row in results:
            name, value, timestamp, tags_json, metadata_json = row
            metric = MetricData(
                name=name,
                value=value,
                timestamp=timestamp,
                tags=json.loads(tags_json) if tags_json else {},
                metadata=json.loads(metadata_json) if metadata_json else {}
            )
            metrics.append(metric)
        
        return metrics
    
    def get_latest_metric(self, name: str) -> Optional[MetricData]:
        """Get latest metric by name."""
        metrics = self.get_metrics(name, limit=1)
        return metrics[0] if metrics else None
    
    def get_metric_stats(self, name: str, start_time: Optional[float] = None,
                        end_time: Optional[float] = None) -> Dict[str, Any]:
        """Get statistics for a metric."""
        metrics = self.get_metrics(name, start_time, end_time)
        
        if not metrics:
            return {}
        
        values = [m.value for m in metrics if isinstance(m.value, (int, float))]
        
        if not values:
            return {}
        
        return {
            'count': len(values),
            'min': min(values),
            'max': max(values),
            'avg': sum(values) / len(values),
            'latest': values[0] if values else None
        }


class SystemMonitor:
    """System resource monitoring."""
    
    def __init__(self, collector: MetricsCollector):
        self.collector = collector
        self.logger = Logger.get_logger(__name__)
        self._monitoring = False
        self._monitor_thread = None
    
    def start_monitoring(self, interval: float = 1.0):
        """Start system monitoring."""
        if self._monitoring:
            return
        
        self._monitoring = True
        self._monitor_thread = threading.Thread(
            target=self._monitor_loop,
            args=(interval,),
            daemon=True
        )
        self._monitor_thread.start()
        self.logger.info("System monitoring started")
    
    def stop_monitoring(self):
        """Stop system monitoring."""
        self._monitoring = False
        if self._monitor_thread:
            self._monitor_thread.join()
        self.logger.info("System monitoring stopped")
    
    def _monitor_loop(self, interval: float):
        """Main monitoring loop."""
        while self._monitoring:
            try:
                self._collect_system_metrics()
                time.sleep(interval)
            except Exception as e:
                self.logger.error(f"Error in system monitoring: {e}")
    
    def _collect_system_metrics(self):
        """Collect system metrics."""
        # CPU metrics
        cpu_percent = psutil.cpu_percent(interval=0.1)
        self.collector.record("system.cpu.percent", cpu_percent)
        
        # Memory metrics
        memory = psutil.virtual_memory()
        self.collector.record("system.memory.percent", memory.percent)
        self.collector.record("system.memory.used_mb", memory.used / 1024 / 1024)
        self.collector.record("system.memory.available_mb", memory.available / 1024 / 1024)
        
        # Disk metrics
        disk = psutil.disk_usage('/')
        self.collector.record("system.disk.percent", disk.percent)
        self.collector.record("system.disk.used_gb", disk.used / 1024 / 1024 / 1024)
        self.collector.record("system.disk.free_gb", disk.free / 1024 / 1024 / 1024)
        
        # Network metrics
        network = psutil.net_io_counters()
        self.collector.record("system.network.bytes_sent", network.bytes_sent)
        self.collector.record("system.network.bytes_recv", network.bytes_recv)
        
        # Process metrics
        process = psutil.Process()
        self.collector.record("system.process.cpu_percent", process.cpu_percent())
        self.collector.record("system.process.memory_mb", process.memory_info().rss / 1024 / 1024)
        self.collector.record("system.process.threads", process.num_threads())


class AlertManager:
    """Alert management system."""
    
    def __init__(self, collector: MetricsCollector):
        self.collector = collector
        self.logger = Logger.get_logger(__name__)
        self.rules: Dict[str, AlertRule] = {}
        self.active_alerts: Dict[str, float] = {}  # rule_name -> first_triggered
        self._lock = threading.Lock()
        self._check_interval = 10.0
        self._checking = False
        self._check_thread = None
    
    def add_rule(self, rule: AlertRule):
        """Add an alert rule."""
        with self._lock:
            self.rules[rule.name] = rule
    
    def remove_rule(self, rule_name: str):
        """Remove an alert rule."""
        with self._lock:
            if rule_name in self.rules:
                del self.rules[rule_name]
            if rule_name in self.active_alerts:
                del self.active_alerts[rule_name]
    
    def start_checking(self):
        """Start alert checking."""
        if self._checking:
            return
        
        self._checking = True
        self._check_thread = threading.Thread(
            target=self._check_loop,
            daemon=True
        )
        self._check_thread.start()
        self.logger.info("Alert checking started")
    
    def stop_checking(self):
        """Stop alert checking."""
        self._checking = False
        if self._check_thread:
            self._check_thread.join()
        self.logger.info("Alert checking stopped")
    
    def _check_loop(self):
        """Main alert checking loop."""
        while self._checking:
            try:
                self._check_alerts()
                time.sleep(self._check_interval)
            except Exception as e:
                self.logger.error(f"Error in alert checking: {e}")
    
    def _check_alerts(self):
        """Check all alert rules."""
        with self._lock:
            rules_to_check = list(self.rules.values())
        
        for rule in rules_to_check:
            if not rule.enabled:
                continue
            
            self._check_rule(rule)
    
    def _check_rule(self, rule: AlertRule):
        """Check a single alert rule."""
        try:
            # Get latest metric value
            metric = self.collector.get_latest_metric(rule.metric_name)
            if not metric:
                return
            
            if not isinstance(metric.value, (int, float)):
                return
            
            # Check condition
            triggered = self._evaluate_condition(
                metric.value, rule.condition, rule.threshold
            )
            
            if triggered:
                self._handle_alert(rule, metric)
            else:
                self._clear_alert(rule)
                
        except Exception as e:
            self.logger.error(f"Error checking rule {rule.name}: {e}")
    
    def _evaluate_condition(self, value: float, condition: str, threshold: float) -> bool:
        """Evaluate alert condition."""
        if condition == ">":
            return value > threshold
        elif condition == "<":
            return value < threshold
        elif condition == ">=":
            return value >= threshold
        elif condition == "<=":
            return value <= threshold
        elif condition == "==":
            return value == threshold
        elif condition == "!=":
            return value != threshold
        else:
            return False
    
    def _handle_alert(self, rule: AlertRule, metric: MetricData):
        """Handle triggered alert."""
        current_time = time.time()
        
        with self._lock:
            if rule.name in self.active_alerts:
                # Check if duration requirement is met
                first_triggered = self.active_alerts[rule.name]
                if current_time - first_triggered >= rule.duration_seconds:
                    # Alert is active and duration met
                    return
            else:
                # New alert
                self.active_alerts[rule.name] = current_time
                if rule.duration_seconds > 0:
                    return  # Wait for duration
        
        # Trigger alert
        self.logger.warning(f"ALERT: {rule.name} - {rule.message}")
        
        if rule.action:
            try:
                rule.action(rule, metric)
            except Exception as e:
                self.logger.error(f"Error in alert action: {e}")
    
    def _clear_alert(self, rule: AlertRule):
        """Clear alert if condition is no longer met."""
        with self._lock:
            if rule.name in self.active_alerts:
                del self.active_alerts[rule.name]
                self.logger.info(f"Alert cleared: {rule.name}")


class PerformanceProfiler:
    """Performance profiling utilities."""
    
    def __init__(self, collector: MetricsCollector):
        self.collector = collector
        self.logger = Logger.get_logger(__name__)
        self._profiles: Dict[str, Dict] = {}
        self._lock = threading.Lock()
    
    def profile_function(self, func_name: str):
        """Decorator to profile function execution."""
        def decorator(func: Callable) -> Callable:
            def wrapper(*args, **kwargs):
                start_time = time.perf_counter()
                start_memory = psutil.Process().memory_info().rss
                
                try:
                    result = func(*args, **kwargs)
                    return result
                finally:
                    end_time = time.perf_counter()
                    end_memory = psutil.Process().memory_info().rss
                    
                    duration = (end_time - start_time) * 1000  # milliseconds
                    memory_delta = end_memory - start_memory
                    
                    # Record metrics
                    self.collector.record(
                        f"profile.{func_name}.duration_ms",
                        duration,
                        tags={"function": func_name}
                    )
                    
                    self.collector.record(
                        f"profile.{func_name}.memory_delta_bytes",
                        memory_delta,
                        tags={"function": func_name}
                    )
                    
                    # Update profile stats
                    self._update_profile_stats(func_name, duration, memory_delta)
            
            return wrapper
        return decorator
    
    def _update_profile_stats(self, func_name: str, duration: float, memory_delta: int):
        """Update profile statistics."""
        with self._lock:
            if func_name not in self._profiles:
                self._profiles[func_name] = {
                    'call_count': 0,
                    'total_duration': 0.0,
                    'min_duration': float('inf'),
                    'max_duration': 0.0,
                    'total_memory_delta': 0,
                    'min_memory_delta': float('inf'),
                    'max_memory_delta': 0
                }
            
            stats = self._profiles[func_name]
            stats['call_count'] += 1
            stats['total_duration'] += duration
            stats['min_duration'] = min(stats['min_duration'], duration)
            stats['max_duration'] = max(stats['max_duration'], duration)
            stats['total_memory_delta'] += memory_delta
            stats['min_memory_delta'] = min(stats['min_memory_delta'], memory_delta)
            stats['max_memory_delta'] = max(stats['max_memory_delta'], memory_delta)
    
    def get_profile_stats(self, func_name: Optional[str] = None) -> Dict[str, Any]:
        """Get profile statistics."""
        with self._lock:
            if func_name:
                return self._profiles.get(func_name, {})
            else:
                return dict(self._profiles)


class MonitoringDashboard:
    """Monitoring dashboard and reporting."""
    
    def __init__(self, collector: MetricsCollector):
        self.collector = collector
        self.logger = Logger.get_logger(__name__)
    
    def generate_report(self, start_time: Optional[float] = None,
                       end_time: Optional[float] = None) -> Dict[str, Any]:
        """Generate monitoring report."""
        if not start_time:
            start_time = time.time() - 3600  # Last hour
        if not end_time:
            end_time = time.time()
        
        report = {
            'timestamp': time.time(),
            'period': {
                'start': start_time,
                'end': end_time,
                'duration_seconds': end_time - start_time
            },
            'system_metrics': {},
            'application_metrics': {},
            'alerts': []
        }
        
        # System metrics
        system_metrics = [
            'system.cpu.percent',
            'system.memory.percent',
            'system.disk.percent',
            'system.network.bytes_sent',
            'system.network.bytes_recv'
        ]
        
        for metric_name in system_metrics:
            stats = self.collector.get_metric_stats(metric_name, start_time, end_time)
            if stats:
                report['system_metrics'][metric_name] = stats
        
        # Application metrics
        app_metrics = [
            'profile',
            'cache',
            'database',
            'http'
        ]
        
        for metric_prefix in app_metrics:
            # This would need to be implemented based on actual metric names
            pass
        
        return report
    
    def export_metrics(self, file_path: str, start_time: Optional[float] = None,
                      end_time: Optional[float] = None):
        """Export metrics to file."""
        if not start_time:
            start_time = time.time() - 3600
        if not end_time:
            end_time = time.time()
        
        # Get all metrics in time range
        conn = sqlite3.connect(self.collector.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT name, value, timestamp, tags, metadata
            FROM metrics
            WHERE timestamp >= ? AND timestamp <= ?
            ORDER BY timestamp
        """, (start_time, end_time))
        
        results = cursor.fetchall()
        conn.close()
        
        # Export to JSON
        metrics_data = []
        for row in results:
            name, value, timestamp, tags_json, metadata_json = row
            metrics_data.append({
                'name': name,
                'value': value,
                'timestamp': timestamp,
                'tags': json.loads(tags_json) if tags_json else {},
                'metadata': json.loads(metadata_json) if metadata_json else {}
            })
        
        with open(file_path, 'w') as f:
            json.dump(metrics_data, f, indent=2)
        
        self.logger.info(f"Exported {len(metrics_data)} metrics to {file_path}")


# Global monitoring instance
_monitoring_instance: Optional[Dict[str, Any]] = None


def get_monitoring() -> Dict[str, Any]:
    """Get global monitoring instance."""
    global _monitoring_instance
    
    if _monitoring_instance is None:
        collector = MetricsCollector()
        system_monitor = SystemMonitor(collector)
        alert_manager = AlertManager(collector)
        profiler = PerformanceProfiler(collector)
        dashboard = MonitoringDashboard(collector)
        
        _monitoring_instance = {
            'collector': collector,
            'system_monitor': system_monitor,
            'alert_manager': alert_manager,
            'profiler': profiler,
            'dashboard': dashboard
        }
    
    return _monitoring_instance


def start_monitoring():
    """Start global monitoring."""
    monitoring = get_monitoring()
    monitoring['system_monitor'].start_monitoring()
    monitoring['alert_manager'].start_checking()


def stop_monitoring():
    """Stop global monitoring."""
    monitoring = get_monitoring()
    monitoring['system_monitor'].stop_monitoring()
    monitoring['alert_manager'].stop_checking()


def record_metric(name: str, value: Union[int, float, str], 
                 tags: Optional[Dict[str, str]] = None,
                 metadata: Optional[Dict[str, Any]] = None):
    """Record a metric."""
    monitoring = get_monitoring()
    monitoring['collector'].record(name, value, tags, metadata)


def profile_function(func_name: str):
    """Profile a function."""
    monitoring = get_monitoring()
    return monitoring['profiler'].profile_function(func_name)

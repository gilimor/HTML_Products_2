#!/usr/bin/env python3
"""
Performance Monitor Script
==========================

Real-time performance monitoring and alerting system.
"""

import sys
import os
import time
import json
import argparse
import signal
import threading
from pathlib import Path
from typing import Dict, Any, Optional, List
from datetime import datetime, timedelta

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from utils.monitoring import get_monitoring, start_monitoring, stop_monitoring
from utils.advanced_cache import get_cache, CacheConfig, CacheBackend, EvictionPolicy
from utils.memory_manager import get_memory_manager
from utils.logger import Logger


class PerformanceMonitor:
    """Real-time performance monitoring system."""
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        self.logger = Logger.get_logger(__name__)
        self.config = config or {}
        self.running = False
        self.monitoring_thread = None
        self.alert_thread = None
        self.metrics_history = []
        self.alerts = []
        
        # Setup signal handlers
        signal.signal(signal.SIGINT, self._signal_handler)
        signal.signal(signal.SIGTERM, self._signal_handler)
    
    def start(self):
        """Start performance monitoring."""
        self.logger.info("🚀 Starting performance monitoring...")
        
        # Start monitoring system
        start_monitoring()
        
        # Start monitoring thread
        self.running = True
        self.monitoring_thread = threading.Thread(target=self._monitoring_loop, daemon=True)
        self.monitoring_thread.start()
        
        # Start alert thread
        self.alert_thread = threading.Thread(target=self._alert_loop, daemon=True)
        self.alert_thread.start()
        
        self.logger.info("✅ Performance monitoring started")
        
        # Keep main thread alive
        try:
            while self.running:
                time.sleep(1)
        except KeyboardInterrupt:
            self.stop()
    
    def stop(self):
        """Stop performance monitoring."""
        self.logger.info("🛑 Stopping performance monitoring...")
        
        self.running = False
        
        # Wait for threads to finish
        if self.monitoring_thread and self.monitoring_thread.is_alive():
            self.monitoring_thread.join(timeout=5)
        
        if self.alert_thread and self.alert_thread.is_alive():
            self.alert_thread.join(timeout=5)
        
        # Stop monitoring system
        stop_monitoring()
        
        self.logger.info("✅ Performance monitoring stopped")
    
    def _signal_handler(self, signum, frame):
        """Handle shutdown signals."""
        self.logger.info(f"Received signal {signum}, shutting down...")
        self.stop()
        sys.exit(0)
    
    def _monitoring_loop(self):
        """Main monitoring loop."""
        while self.running:
            try:
                # Collect metrics
                metrics = self._collect_metrics()
                
                # Store in history
                self.metrics_history.append({
                    'timestamp': datetime.now().isoformat(),
                    'metrics': metrics
                })
                
                # Keep only last 1000 entries
                if len(self.metrics_history) > 1000:
                    self.metrics_history = self.metrics_history[-1000:]
                
                # Log metrics if verbose
                if self.config.get('verbose', False):
                    self._log_metrics(metrics)
                
                # Sleep for monitoring interval
                time.sleep(self.config.get('interval', 1.0))
                
            except Exception as e:
                self.logger.error(f"Error in monitoring loop: {e}")
                time.sleep(1)
    
    def _alert_loop(self):
        """Alert checking loop."""
        while self.running:
            try:
                # Check for alerts
                self._check_alerts()
                
                # Sleep for alert check interval
                time.sleep(self.config.get('alert_interval', 5.0))
                
            except Exception as e:
                self.logger.error(f"Error in alert loop: {e}")
                time.sleep(1)
    
    def _collect_metrics(self) -> Dict[str, Any]:
        """Collect system metrics."""
        metrics = {}
        
        try:
            # Get monitoring instance
            monitoring = get_monitoring()
            
            # System metrics
            metrics['system'] = {
                'cpu_percent': monitoring['system_monitor'].get_cpu_percent(),
                'memory_percent': monitoring['system_monitor'].get_memory_percent(),
                'disk_percent': monitoring['system_monitor'].get_disk_percent(),
                'load_average': monitoring['system_monitor'].get_load_average()
            }
            
            # Process metrics
            metrics['process'] = {
                'cpu_percent': monitoring['process_monitor'].get_cpu_percent(),
                'memory_percent': monitoring['process_monitor'].get_memory_percent(),
                'thread_count': monitoring['process_monitor'].get_thread_count(),
                'file_descriptors': monitoring['process_monitor'].get_file_descriptors()
            }
            
            # Cache metrics
            if 'cache' in monitoring:
                cache_metrics = monitoring['cache'].get_metrics()
                metrics['cache'] = {
                    'hit_rate': cache_metrics.get('hit_rate', 0),
                    'miss_rate': cache_metrics.get('miss_rate', 0),
                    'entries': cache_metrics.get('entries', 0),
                    'memory_usage': cache_metrics.get('memory_usage', 0)
                }
            
            # Database metrics
            if 'database' in monitoring:
                db_metrics = monitoring['database'].get_metrics()
                metrics['database'] = {
                    'connections': db_metrics.get('connections', 0),
                    'queries_per_second': db_metrics.get('queries_per_second', 0),
                    'average_query_time': db_metrics.get('average_query_time', 0),
                    'slow_queries': db_metrics.get('slow_queries', 0)
                }
            
            # Memory metrics
            memory_manager = get_memory_manager()
            memory_stats = memory_manager.get_memory_stats()
            metrics['memory'] = {
                'total_memory_mb': memory_stats.total_memory / (1024 * 1024),
                'used_memory_mb': memory_stats.used_memory / (1024 * 1024),
                'process_memory_mb': memory_stats.process_memory / (1024 * 1024),
                'memory_percent': memory_stats.memory_percent
            }
            
        except Exception as e:
            self.logger.error(f"Error collecting metrics: {e}")
            metrics['error'] = str(e)
        
        return metrics
    
    def _log_metrics(self, metrics: Dict[str, Any]):
        """Log metrics to console."""
        timestamp = datetime.now().strftime('%H:%M:%S')
        
        # System metrics
        if 'system' in metrics:
            sys_metrics = metrics['system']
            self.logger.info(f"[{timestamp}] System - CPU: {sys_metrics.get('cpu_percent', 0):.1f}%, "
                           f"Memory: {sys_metrics.get('memory_percent', 0):.1f}%, "
                           f"Disk: {sys_metrics.get('disk_percent', 0):.1f}%")
        
        # Process metrics
        if 'process' in metrics:
            proc_metrics = metrics['process']
            self.logger.info(f"[{timestamp}] Process - CPU: {proc_metrics.get('cpu_percent', 0):.1f}%, "
                           f"Memory: {proc_metrics.get('memory_percent', 0):.1f}%, "
                           f"Threads: {proc_metrics.get('thread_count', 0)}")
        
        # Cache metrics
        if 'cache' in metrics:
            cache_metrics = metrics['cache']
            self.logger.info(f"[{timestamp}] Cache - Hit Rate: {cache_metrics.get('hit_rate', 0):.2f}, "
                           f"Entries: {cache_metrics.get('entries', 0)}")
        
        # Database metrics
        if 'database' in metrics:
            db_metrics = metrics['database']
            self.logger.info(f"[{timestamp}] Database - Connections: {db_metrics.get('connections', 0)}, "
                           f"QPS: {db_metrics.get('queries_per_second', 0):.1f}")
    
    def _check_alerts(self):
        """Check for alert conditions."""
        if not self.metrics_history:
            return
        
        # Get latest metrics
        latest_metrics = self.metrics_history[-1]['metrics']
        
        # Check system alerts
        if 'system' in latest_metrics:
            sys_metrics = latest_metrics['system']
            
            # High CPU usage
            if sys_metrics.get('cpu_percent', 0) > self.config.get('cpu_threshold', 80):
                self._trigger_alert('high_cpu_usage', {
                    'metric': 'cpu_percent',
                    'value': sys_metrics.get('cpu_percent', 0),
                    'threshold': self.config.get('cpu_threshold', 80)
                })
            
            # High memory usage
            if sys_metrics.get('memory_percent', 0) > self.config.get('memory_threshold', 85):
                self._trigger_alert('high_memory_usage', {
                    'metric': 'memory_percent',
                    'value': sys_metrics.get('memory_percent', 0),
                    'threshold': self.config.get('memory_threshold', 85)
                })
            
            # High disk usage
            if sys_metrics.get('disk_percent', 0) > self.config.get('disk_threshold', 90):
                self._trigger_alert('high_disk_usage', {
                    'metric': 'disk_percent',
                    'value': sys_metrics.get('disk_percent', 0),
                    'threshold': self.config.get('disk_threshold', 90)
                })
        
        # Check process alerts
        if 'process' in latest_metrics:
            proc_metrics = latest_metrics['process']
            
            # High process CPU usage
            if proc_metrics.get('cpu_percent', 0) > self.config.get('process_cpu_threshold', 70):
                self._trigger_alert('high_process_cpu_usage', {
                    'metric': 'process_cpu_percent',
                    'value': proc_metrics.get('cpu_percent', 0),
                    'threshold': self.config.get('process_cpu_threshold', 70)
                })
            
            # High process memory usage
            if proc_metrics.get('memory_percent', 0) > self.config.get('process_memory_threshold', 80):
                self._trigger_alert('high_process_memory_usage', {
                    'metric': 'process_memory_percent',
                    'value': proc_metrics.get('memory_percent', 0),
                    'threshold': self.config.get('process_memory_threshold', 80)
                })
        
        # Check cache alerts
        if 'cache' in latest_metrics:
            cache_metrics = latest_metrics['cache']
            
            # Low cache hit rate
            if cache_metrics.get('hit_rate', 0) < self.config.get('cache_hit_rate_threshold', 0.8):
                self._trigger_alert('low_cache_hit_rate', {
                    'metric': 'cache_hit_rate',
                    'value': cache_metrics.get('hit_rate', 0),
                    'threshold': self.config.get('cache_hit_rate_threshold', 0.8)
                })
        
        # Check database alerts
        if 'database' in latest_metrics:
            db_metrics = latest_metrics['database']
            
            # High query time
            if db_metrics.get('average_query_time', 0) > self.config.get('db_query_time_threshold', 1.0):
                self._trigger_alert('high_database_query_time', {
                    'metric': 'average_query_time',
                    'value': db_metrics.get('average_query_time', 0),
                    'threshold': self.config.get('db_query_time_threshold', 1.0)
                })
            
            # Many slow queries
            if db_metrics.get('slow_queries', 0) > self.config.get('db_slow_queries_threshold', 10):
                self._trigger_alert('many_slow_queries', {
                    'metric': 'slow_queries',
                    'value': db_metrics.get('slow_queries', 0),
                    'threshold': self.config.get('db_slow_queries_threshold', 10)
                })
    
    def _trigger_alert(self, alert_type: str, details: Dict[str, Any]):
        """Trigger an alert."""
        alert = {
            'timestamp': datetime.now().isoformat(),
            'type': alert_type,
            'details': details,
            'message': self._generate_alert_message(alert_type, details)
        }
        
        self.alerts.append(alert)
        
        # Log alert
        self.logger.warning(f"🚨 ALERT: {alert['message']}")
        
        # Send alert if configured
        if self.config.get('send_alerts', False):
            self._send_alert(alert)
    
    def _generate_alert_message(self, alert_type: str, details: Dict[str, Any]) -> str:
        """Generate alert message."""
        metric = details.get('metric', 'unknown')
        value = details.get('value', 0)
        threshold = details.get('threshold', 0)
        
        messages = {
            'high_cpu_usage': f"High CPU usage: {value:.1f}% (threshold: {threshold}%)",
            'high_memory_usage': f"High memory usage: {value:.1f}% (threshold: {threshold}%)",
            'high_disk_usage': f"High disk usage: {value:.1f}% (threshold: {threshold}%)",
            'high_process_cpu_usage': f"High process CPU usage: {value:.1f}% (threshold: {threshold}%)",
            'high_process_memory_usage': f"High process memory usage: {value:.1f}% (threshold: {threshold}%)",
            'low_cache_hit_rate': f"Low cache hit rate: {value:.2f} (threshold: {threshold})",
            'high_database_query_time': f"High database query time: {value:.2f}s (threshold: {threshold}s)",
            'many_slow_queries': f"Many slow queries: {value} (threshold: {threshold})"
        }
        
        return messages.get(alert_type, f"Alert: {alert_type} - {metric}: {value}")
    
    def _send_alert(self, alert: Dict[str, Any]):
        """Send alert notification."""
        # This is a placeholder for actual alert sending
        # In a real implementation, you might send emails, Slack messages, etc.
        self.logger.info(f"📧 Sending alert: {alert['message']}")
    
    def get_metrics_summary(self) -> Dict[str, Any]:
        """Get metrics summary."""
        if not self.metrics_history:
            return {}
        
        # Get latest metrics
        latest_metrics = self.metrics_history[-1]['metrics']
        
        # Calculate averages over last 10 minutes
        ten_minutes_ago = datetime.now() - timedelta(minutes=10)
        recent_metrics = [
            entry['metrics'] for entry in self.metrics_history
            if datetime.fromisoformat(entry['timestamp']) > ten_minutes_ago
        ]
        
        summary = {
            'current_metrics': latest_metrics,
            'recent_averages': self._calculate_averages(recent_metrics),
            'total_alerts': len(self.alerts),
            'recent_alerts': len([a for a in self.alerts if datetime.fromisoformat(a['timestamp']) > ten_minutes_ago])
        }
        
        return summary
    
    def _calculate_averages(self, metrics_list: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Calculate averages from metrics list."""
        if not metrics_list:
            return {}
        
        averages = {}
        
        # System metrics
        cpu_values = [m.get('system', {}).get('cpu_percent', 0) for m in metrics_list if 'system' in m]
        memory_values = [m.get('system', {}).get('memory_percent', 0) for m in metrics_list if 'system' in m]
        disk_values = [m.get('system', {}).get('disk_percent', 0) for m in metrics_list if 'system' in m]
        
        if cpu_values:
            averages['system'] = {
                'cpu_percent': sum(cpu_values) / len(cpu_values),
                'memory_percent': sum(memory_values) / len(memory_values),
                'disk_percent': sum(disk_values) / len(disk_values)
            }
        
        # Process metrics
        proc_cpu_values = [m.get('process', {}).get('cpu_percent', 0) for m in metrics_list if 'process' in m]
        proc_memory_values = [m.get('process', {}).get('memory_percent', 0) for m in metrics_list if 'process' in m]
        
        if proc_cpu_values:
            averages['process'] = {
                'cpu_percent': sum(proc_cpu_values) / len(proc_cpu_values),
                'memory_percent': sum(proc_memory_values) / len(proc_memory_values)
            }
        
        # Cache metrics
        hit_rate_values = [m.get('cache', {}).get('hit_rate', 0) for m in metrics_list if 'cache' in m]
        
        if hit_rate_values:
            averages['cache'] = {
                'hit_rate': sum(hit_rate_values) / len(hit_rate_values)
            }
        
        return averages
    
    def export_metrics(self, output_file: str):
        """Export metrics to file."""
        try:
            with open(output_file, 'w') as f:
                json.dump({
                    'metrics_history': self.metrics_history,
                    'alerts': self.alerts,
                    'summary': self.get_metrics_summary()
                }, f, indent=2)
            
            self.logger.info(f"Metrics exported to: {output_file}")
            
        except Exception as e:
            self.logger.error(f"Failed to export metrics: {e}")


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(description="Performance Monitor Script")
    parser.add_argument("--config", type=str, help="Configuration file path")
    parser.add_argument("--interval", type=float, default=1.0, help="Monitoring interval in seconds")
    parser.add_argument("--alert-interval", type=float, default=5.0, help="Alert check interval in seconds")
    parser.add_argument("--cpu-threshold", type=float, default=80.0, help="CPU usage threshold")
    parser.add_argument("--memory-threshold", type=float, default=85.0, help="Memory usage threshold")
    parser.add_argument("--disk-threshold", type=float, default=90.0, help="Disk usage threshold")
    parser.add_argument("--process-cpu-threshold", type=float, default=70.0, help="Process CPU threshold")
    parser.add_argument("--process-memory-threshold", type=float, default=80.0, help="Process memory threshold")
    parser.add_argument("--cache-hit-rate-threshold", type=float, default=0.8, help="Cache hit rate threshold")
    parser.add_argument("--db-query-time-threshold", type=float, default=1.0, help="Database query time threshold")
    parser.add_argument("--db-slow-queries-threshold", type=int, default=10, help="Database slow queries threshold")
    parser.add_argument("--send-alerts", action="store_true", help="Enable alert sending")
    parser.add_argument("--verbose", "-v", action="store_true", help="Verbose output")
    parser.add_argument("--export", type=str, help="Export metrics to file")
    
    args = parser.parse_args()
    
    # Load configuration
    config = {
        'interval': args.interval,
        'alert_interval': args.alert_interval,
        'cpu_threshold': args.cpu_threshold,
        'memory_threshold': args.memory_threshold,
        'disk_threshold': args.disk_threshold,
        'process_cpu_threshold': args.process_cpu_threshold,
        'process_memory_threshold': args.process_memory_threshold,
        'cache_hit_rate_threshold': args.cache_hit_rate_threshold,
        'db_query_time_threshold': args.db_query_time_threshold,
        'db_slow_queries_threshold': args.db_slow_queries_threshold,
        'send_alerts': args.send_alerts,
        'verbose': args.verbose
    }
    
    if args.config:
        try:
            with open(args.config, 'r') as f:
                file_config = json.load(f)
                config.update(file_config)
        except Exception as e:
            print(f"Error loading config file: {e}")
            return 1
    
    # Create monitor
    monitor = PerformanceMonitor(config)
    
    # Export metrics if requested
    if args.export:
        monitor.export_metrics(args.export)
        return 0
    
    # Start monitoring
    try:
        monitor.start()
        return 0
        
    except Exception as e:
        print(f"Monitoring failed: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())

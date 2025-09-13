#!/usr/bin/env python3
"""
Advanced Optimization Script
============================

Comprehensive optimization script for performance, memory, and database tuning.
"""

import sys
import os
import time
import json
import argparse
from pathlib import Path
from typing import Dict, Any, List, Optional

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from utils.advanced_cache import get_cache, CacheConfig, CacheBackend, EvictionPolicy
from utils.monitoring import get_monitoring, start_monitoring, stop_monitoring
from utils.async_operations import get_async_operations, shutdown_async_operations
from utils.database_optimizer import DatabaseOptimizer
from utils.memory_manager import get_memory_manager, optimize_memory
from utils.logger import Logger


class AdvancedOptimizer:
    """Advanced optimization system."""
    
    def __init__(self):
        self.logger = Logger.get_logger(__name__)
        self.optimization_results = {}
    
    def optimize_all(self, config: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Perform comprehensive optimization."""
        self.logger.info("🚀 Starting advanced optimization...")
        
        start_time = time.time()
        
        # Default configuration
        if config is None:
            config = {
                'cache': {
                    'backend': 'hybrid',
                    'max_size': 10000,
                    'max_memory_mb': 500,
                    'ttl_seconds': 3600,
                    'eviction_policy': 'lru'
                },
                'monitoring': {
                    'enabled': True,
                    'interval': 1.0
                },
                'database': {
                    'path': 'dist/blog/posts.db',
                    'optimize': True
                },
                'memory': {
                    'optimize': True,
                    'monitor': True
                },
                'async': {
                    'max_workers': 8,
                    'max_priority_workers': 4
                }
            }
        
        # Run optimizations
        results = {
            'cache_optimization': self._optimize_cache(config.get('cache', {})),
            'monitoring_setup': self._setup_monitoring(config.get('monitoring', {})),
            'database_optimization': self._optimize_database(config.get('database', {})),
            'memory_optimization': self._optimize_memory(config.get('memory', {})),
            'async_optimization': self._optimize_async(config.get('async', {}))
        }
        
        # Calculate total time
        total_time = time.time() - start_time
        results['total_time'] = total_time
        
        # Generate summary
        results['summary'] = self._generate_summary(results)
        
        self.optimization_results = results
        self.logger.info(f"✅ Optimization completed in {total_time:.2f} seconds")
        
        return results
    
    def _optimize_cache(self, config: Dict[str, Any]) -> Dict[str, Any]:
        """Optimize caching system."""
        self.logger.info("📦 Optimizing cache system...")
        
        try:
            # Configure cache
            cache_config = CacheConfig(
                backend=CacheBackend.HYBRID if config.get('backend') == 'hybrid' else CacheBackend.MEMORY,
                max_size=config.get('max_size', 10000),
                max_memory_mb=config.get('max_memory_mb', 500),
                ttl_seconds=config.get('ttl_seconds', 3600),
                eviction_policy=EvictionPolicy.LRU if config.get('eviction_policy') == 'lru' else EvictionPolicy.LFU
            )
            
            # Get cache instance
            cache = get_cache(cache_config)
            
            # Test cache performance
            test_results = self._test_cache_performance(cache)
            
            return {
                'status': 'success',
                'config': {
                    'backend': cache_config.backend.value,
                    'max_size': cache_config.max_size,
                    'max_memory_mb': cache_config.max_memory_mb,
                    'ttl_seconds': cache_config.ttl_seconds,
                    'eviction_policy': cache_config.eviction_policy.value
                },
                'test_results': test_results
            }
            
        except Exception as e:
            self.logger.error(f"Cache optimization failed: {e}")
            return {
                'status': 'failed',
                'error': str(e)
            }
    
    def _test_cache_performance(self, cache) -> Dict[str, Any]:
        """Test cache performance."""
        import random
        import string
        
        # Generate test data
        test_data = {}
        for i in range(1000):
            key = f"test_key_{i}"
            value = ''.join(random.choices(string.ascii_letters + string.digits, k=100))
            test_data[key] = value
        
        # Test write performance
        start_time = time.time()
        for key, value in test_data.items():
            cache.set(key, value)
        write_time = time.time() - start_time
        
        # Test read performance
        start_time = time.time()
        for key in test_data.keys():
            cache.get(key)
        read_time = time.time() - start_time
        
        # Get cache metrics
        metrics = cache.get_metrics()
        
        return {
            'write_time': write_time,
            'read_time': read_time,
            'write_rate': len(test_data) / write_time,
            'read_rate': len(test_data) / read_time,
            'hit_rate': metrics.get('hit_rate', 0),
            'total_entries': metrics.get('entries', 0)
        }
    
    def _setup_monitoring(self, config: Dict[str, Any]) -> Dict[str, Any]:
        """Setup monitoring system."""
        self.logger.info("📊 Setting up monitoring system...")
        
        try:
            if config.get('enabled', True):
                # Start monitoring
                start_monitoring()
                
                # Get monitoring instance
                monitoring = get_monitoring()
                
                # Setup alerts
                self._setup_alerts(monitoring)
                
                return {
                    'status': 'success',
                    'monitoring_enabled': True,
                    'alerts_configured': True
                }
            else:
                return {
                    'status': 'skipped',
                    'monitoring_enabled': False
                }
                
        except Exception as e:
            self.logger.error(f"Monitoring setup failed: {e}")
            return {
                'status': 'failed',
                'error': str(e)
            }
    
    def _setup_alerts(self, monitoring: Dict[str, Any]):
        """Setup monitoring alerts."""
        alert_manager = monitoring['alert_manager']
        
        # High CPU usage alert
        alert_manager.add_rule({
            'name': 'high_cpu_usage',
            'metric_name': 'system.cpu.percent',
            'condition': '>',
            'threshold': 80.0,
            'duration_seconds': 60,
            'message': 'High CPU usage detected'
        })
        
        # High memory usage alert
        alert_manager.add_rule({
            'name': 'high_memory_usage',
            'metric_name': 'system.memory.percent',
            'condition': '>',
            'threshold': 85.0,
            'duration_seconds': 60,
            'message': 'High memory usage detected'
        })
        
        # Low disk space alert
        alert_manager.add_rule({
            'name': 'low_disk_space',
            'metric_name': 'system.disk.percent',
            'condition': '>',
            'threshold': 90.0,
            'duration_seconds': 0,
            'message': 'Low disk space detected'
        })
    
    def _optimize_database(self, config: Dict[str, Any]) -> Dict[str, Any]:
        """Optimize database."""
        self.logger.info("🗄️ Optimizing database...")
        
        try:
            db_path = config.get('path', 'dist/blog/posts.db')
            
            if not os.path.exists(db_path):
                self.logger.warning(f"Database file not found: {db_path}")
                return {
                    'status': 'skipped',
                    'reason': 'Database file not found'
                }
            
            # Create optimizer
            optimizer = DatabaseOptimizer(db_path)
            
            # Run optimization
            optimization_result = optimizer.optimize_database()
            
            # Generate report
            report = optimizer.get_optimization_report()
            
            return {
                'status': 'success',
                'optimization_result': optimization_result,
                'report': report
            }
            
        except Exception as e:
            self.logger.error(f"Database optimization failed: {e}")
            return {
                'status': 'failed',
                'error': str(e)
            }
    
    def _optimize_memory(self, config: Dict[str, Any]) -> Dict[str, Any]:
        """Optimize memory usage."""
        self.logger.info("🧠 Optimizing memory usage...")
        
        try:
            # Get memory manager
            memory_manager = get_memory_manager()
            
            # Start monitoring if enabled
            if config.get('monitor', True):
                memory_manager.start_monitoring()
            
            # Run optimization
            optimization_result = memory_manager.optimize_memory()
            
            # Get memory stats
            stats = memory_manager.get_memory_stats()
            
            # Generate report
            report = memory_manager.get_optimization_report()
            
            return {
                'status': 'success',
                'optimization_result': optimization_result,
                'memory_stats': {
                    'total_memory_mb': stats.total_memory / (1024 * 1024),
                    'used_memory_mb': stats.used_memory / (1024 * 1024),
                    'process_memory_mb': stats.process_memory / (1024 * 1024),
                    'memory_percent': stats.memory_percent
                },
                'report': report
            }
            
        except Exception as e:
            self.logger.error(f"Memory optimization failed: {e}")
            return {
                'status': 'failed',
                'error': str(e)
            }
    
    def _optimize_async(self, config: Dict[str, Any]) -> Dict[str, Any]:
        """Optimize async operations."""
        self.logger.info("⚡ Optimizing async operations...")
        
        try:
            # Get async operations
            async_ops = get_async_operations()
            
            # Test async performance
            test_results = self._test_async_performance(async_ops)
            
            return {
                'status': 'success',
                'config': {
                    'max_workers': config.get('max_workers', 8),
                    'max_priority_workers': config.get('max_priority_workers', 4)
                },
                'test_results': test_results
            }
            
        except Exception as e:
            self.logger.error(f"Async optimization failed: {e}")
            return {
                'status': 'failed',
                'error': str(e)
            }
    
    def _test_async_performance(self, async_ops: Dict[str, Any]) -> Dict[str, Any]:
        """Test async operations performance."""
        import random
        import time as time_module
        
        # Test function
        def test_function(duration: float) -> str:
            time_module.sleep(duration)
            return f"Completed in {duration}s"
        
        # Submit multiple tasks
        task_ids = []
        start_time = time.time()
        
        for i in range(100):
            duration = random.uniform(0.01, 0.1)  # 10-100ms
            task_id = async_ops['task_manager'].submit(test_function, duration)
            task_ids.append(task_id)
        
        # Wait for completion
        results = []
        for task_id in task_ids:
            result = async_ops['task_manager'].wait_for_task(task_id, timeout=5.0)
            results.append(result)
        
        total_time = time.time() - start_time
        
        # Get statistics
        stats = async_ops['task_manager'].get_statistics()
        
        return {
            'total_tasks': len(task_ids),
            'total_time': total_time,
            'tasks_per_second': len(task_ids) / total_time,
            'success_rate': stats.get('success_rate', 0),
            'average_duration': stats.get('average_duration', 0)
        }
    
    def _generate_summary(self, results: Dict[str, Any]) -> Dict[str, Any]:
        """Generate optimization summary."""
        summary = {
            'total_time': results.get('total_time', 0),
            'successful_optimizations': 0,
            'failed_optimizations': 0,
            'skipped_optimizations': 0,
            'recommendations': []
        }
        
        for optimization_name, result in results.items():
            if optimization_name == 'total_time' or optimization_name == 'summary':
                continue
            
            status = result.get('status', 'unknown')
            
            if status == 'success':
                summary['successful_optimizations'] += 1
            elif status == 'failed':
                summary['failed_optimizations'] += 1
            elif status == 'skipped':
                summary['skipped_optimizations'] += 1
        
        # Generate recommendations
        if results.get('memory_optimization', {}).get('status') == 'success':
            memory_stats = results['memory_optimization'].get('memory_stats', {})
            if memory_stats.get('memory_percent', 0) > 80:
                summary['recommendations'].append("Consider increasing available memory or optimizing memory usage")
        
        if results.get('database_optimization', {}).get('status') == 'success':
            db_report = results['database_optimization'].get('report', {})
            if db_report.get('slow_queries', 0) > 0:
                summary['recommendations'].append("Consider optimizing slow database queries")
        
        return summary
    
    def generate_report(self, output_file: Optional[str] = None) -> str:
        """Generate optimization report."""
        if not self.optimization_results:
            self.logger.warning("No optimization results available")
            return ""
        
        # Generate report content
        report = f"""
# 🚀 Advanced Optimization Report

**Generated:** {time.strftime('%Y-%m-%d %H:%M:%S')}
**Total Time:** {self.optimization_results.get('total_time', 0):.2f} seconds

## 📊 Summary

{self._format_summary(self.optimization_results.get('summary', {}))}

## 🔧 Optimization Results

### Cache Optimization
{self._format_optimization_result(self.optimization_results.get('cache_optimization', {}))}

### Monitoring Setup
{self._format_optimization_result(self.optimization_results.get('monitoring_setup', {}))}

### Database Optimization
{self._format_optimization_result(self.optimization_results.get('database_optimization', {}))}

### Memory Optimization
{self._format_optimization_result(self.optimization_results.get('memory_optimization', {}))}

### Async Operations
{self._format_optimization_result(self.optimization_results.get('async_optimization', {}))}

## 💡 Recommendations

{self._format_recommendations(self.optimization_results.get('summary', {}).get('recommendations', []))}

---
*Report generated by Advanced Optimization Script*
"""
        
        # Save to file if specified
        if output_file:
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(report)
            self.logger.info(f"Report saved to: {output_file}")
        
        return report
    
    def _format_summary(self, summary: Dict[str, Any]) -> str:
        """Format summary section."""
        return f"""
- **Successful Optimizations:** {summary.get('successful_optimizations', 0)}
- **Failed Optimizations:** {summary.get('failed_optimizations', 0)}
- **Skipped Optimizations:** {summary.get('skipped_optimizations', 0)}
- **Total Time:** {summary.get('total_time', 0):.2f} seconds
"""
    
    def _format_optimization_result(self, result: Dict[str, Any]) -> str:
        """Format optimization result."""
        status = result.get('status', 'unknown')
        
        if status == 'success':
            return f"✅ **Status:** Success\n{self._format_success_details(result)}"
        elif status == 'failed':
            return f"❌ **Status:** Failed\n**Error:** {result.get('error', 'Unknown error')}"
        elif status == 'skipped':
            return f"⏭️ **Status:** Skipped\n**Reason:** {result.get('reason', 'Unknown reason')}"
        else:
            return f"❓ **Status:** {status}"
    
    def _format_success_details(self, result: Dict[str, Any]) -> str:
        """Format success details."""
        details = []
        
        if 'config' in result:
            config = result['config']
            details.append(f"- **Configuration:** {config}")
        
        if 'test_results' in result:
            test_results = result['test_results']
            details.append(f"- **Test Results:** {test_results}")
        
        if 'optimization_result' in result:
            opt_result = result['optimization_result']
            details.append(f"- **Optimization Result:** {opt_result}")
        
        return '\n'.join(details) if details else ""
    
    def _format_recommendations(self, recommendations: List[str]) -> str:
        """Format recommendations."""
        if not recommendations:
            return "No specific recommendations at this time."
        
        return '\n'.join(f"- {rec}" for rec in recommendations)


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(description="Advanced Optimization Script")
    parser.add_argument("--config", type=str, help="Configuration file path")
    parser.add_argument("--output", type=str, help="Output report file path")
    parser.add_argument("--cache-only", action="store_true", help="Optimize cache only")
    parser.add_argument("--database-only", action="store_true", help="Optimize database only")
    parser.add_argument("--memory-only", action="store_true", help="Optimize memory only")
    parser.add_argument("--verbose", "-v", action="store_true", help="Verbose output")
    
    args = parser.parse_args()
    
    # Load configuration
    config = None
    if args.config:
        try:
            with open(args.config, 'r') as f:
                config = json.load(f)
        except Exception as e:
            print(f"Error loading config file: {e}")
            return 1
    
    # Create optimizer
    optimizer = AdvancedOptimizer()
    
    # Run optimization
    try:
        results = optimizer.optimize_all(config)
        
        # Generate report
        report = optimizer.generate_report(args.output)
        
        if args.verbose:
            print(report)
        
        return 0
        
    except Exception as e:
        print(f"Optimization failed: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())

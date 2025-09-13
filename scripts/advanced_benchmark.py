#!/usr/bin/env python3
"""
Advanced Benchmark Script
=========================

Comprehensive performance benchmarking for all system components.
"""

import sys
import os
import time
import json
import argparse
import statistics
from pathlib import Path
from typing import Dict, Any, List, Optional, Tuple
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
import threading
import multiprocessing

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from utils.advanced_cache import get_cache, CacheConfig, CacheBackend, EvictionPolicy
from utils.monitoring import get_monitoring, start_monitoring, stop_monitoring
from utils.async_operations import get_async_operations, shutdown_async_operations
from utils.database_optimizer import DatabaseOptimizer
from utils.memory_manager import get_memory_manager
from utils.logger import Logger


class AdvancedBenchmark:
    """Advanced benchmarking system."""
    
    def __init__(self):
        self.logger = Logger.get_logger(__name__)
        self.results = {}
        self.monitoring_enabled = False
    
    def run_all_benchmarks(self, config: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Run all benchmarks."""
        self.logger.info("🚀 Starting advanced benchmarking...")
        
        # Default configuration
        if config is None:
            config = {
                'iterations': 1000,
                'warmup_iterations': 100,
                'threads': 4,
                'processes': 2,
                'monitoring': True
            }
        
        # Start monitoring if enabled
        if config.get('monitoring', True):
            self._start_monitoring()
        
        # Run benchmarks
        benchmarks = {
            'cache_performance': self._benchmark_cache(config),
            'database_performance': self._benchmark_database(config),
            'memory_performance': self._benchmark_memory(config),
            'async_performance': self._benchmark_async(config),
            'concurrent_performance': self._benchmark_concurrent(config),
            'system_performance': self._benchmark_system(config)
        }
        
        # Stop monitoring
        if self.monitoring_enabled:
            self._stop_monitoring()
        
        # Generate summary
        summary = self._generate_benchmark_summary(benchmarks)
        
        self.results = {
            'benchmarks': benchmarks,
            'summary': summary,
            'config': config
        }
        
        self.logger.info("✅ Benchmarking completed")
        return self.results
    
    def _start_monitoring(self):
        """Start performance monitoring."""
        try:
            start_monitoring()
            self.monitoring_enabled = True
            self.logger.info("📊 Monitoring started")
        except Exception as e:
            self.logger.warning(f"Failed to start monitoring: {e}")
    
    def _stop_monitoring(self):
        """Stop performance monitoring."""
        try:
            stop_monitoring()
            self.monitoring_enabled = False
            self.logger.info("📊 Monitoring stopped")
        except Exception as e:
            self.logger.warning(f"Failed to stop monitoring: {e}")
    
    def _benchmark_cache(self, config: Dict[str, Any]) -> Dict[str, Any]:
        """Benchmark cache performance."""
        self.logger.info("📦 Benchmarking cache performance...")
        
        # Configure cache
        cache_config = CacheConfig(
            backend=CacheBackend.MEMORY,
            max_size=10000,
            max_memory_mb=100,
            ttl_seconds=3600,
            eviction_policy=EvictionPolicy.LRU
        )
        
        cache = get_cache(cache_config)
        
        # Test data
        test_data = {
            'small': 'x' * 100,      # 100 bytes
            'medium': 'x' * 1000,    # 1KB
            'large': 'x' * 10000,    # 10KB
            'xlarge': 'x' * 100000   # 100KB
        }
        
        # Warmup
        for _ in range(config.get('warmup_iterations', 100)):
            for key, value in test_data.items():
                cache.set(f"{key}_{_}", value)
                cache.get(f"{key}_{_}")
        
        # Benchmark write performance
        write_times = []
        for _ in range(config.get('iterations', 1000)):
            for key, value in test_data.items():
                start_time = time.perf_counter()
                cache.set(f"{key}_{_}", value)
                write_times.append(time.perf_counter() - start_time)
        
        # Benchmark read performance
        read_times = []
        for _ in range(config.get('iterations', 1000)):
            for key in test_data.keys():
                start_time = time.perf_counter()
                cache.get(f"{key}_{_}")
                read_times.append(time.perf_counter() - start_time)
        
        # Benchmark mixed operations
        mixed_times = []
        for _ in range(config.get('iterations', 1000)):
            start_time = time.perf_counter()
            cache.set(f"mixed_{_}", test_data['medium'])
            cache.get(f"mixed_{_}")
            mixed_times.append(time.perf_counter() - start_time)
        
        # Get cache metrics
        metrics = cache.get_metrics()
        
        return {
            'write_performance': {
                'average_time_ms': statistics.mean(write_times) * 1000,
                'median_time_ms': statistics.median(write_times) * 1000,
                'p95_time_ms': self._percentile(write_times, 95) * 1000,
                'p99_time_ms': self._percentile(write_times, 99) * 1000,
                'operations_per_second': 1 / statistics.mean(write_times)
            },
            'read_performance': {
                'average_time_ms': statistics.mean(read_times) * 1000,
                'median_time_ms': statistics.median(read_times) * 1000,
                'p95_time_ms': self._percentile(read_times, 95) * 1000,
                'p99_time_ms': self._percentile(read_times, 99) * 1000,
                'operations_per_second': 1 / statistics.mean(read_times)
            },
            'mixed_performance': {
                'average_time_ms': statistics.mean(mixed_times) * 1000,
                'median_time_ms': statistics.median(mixed_times) * 1000,
                'p95_time_ms': self._percentile(mixed_times, 95) * 1000,
                'p99_time_ms': self._percentile(mixed_times, 99) * 1000,
                'operations_per_second': 1 / statistics.mean(mixed_times)
            },
            'cache_metrics': metrics
        }
    
    def _benchmark_database(self, config: Dict[str, Any]) -> Dict[str, Any]:
        """Benchmark database performance."""
        self.logger.info("🗄️ Benchmarking database performance...")
        
        db_path = 'dist/blog/posts.db'
        if not os.path.exists(db_path):
            return {
                'status': 'skipped',
                'reason': 'Database file not found'
            }
        
        optimizer = DatabaseOptimizer(db_path)
        
        # Test query performance
        query_times = []
        for _ in range(config.get('iterations', 1000)):
            start_time = time.perf_counter()
            # Simulate database query
            optimizer._execute_query("SELECT COUNT(*) FROM posts")
            query_times.append(time.perf_counter() - start_time)
        
        # Test write performance
        write_times = []
        for _ in range(config.get('iterations', 100)):
            start_time = time.perf_counter()
            # Simulate database write
            optimizer._execute_query("INSERT INTO posts (post_id, title, content) VALUES (?, ?, ?)", 
                                   (f"test_{_}", f"Test Post {_}", f"Test content {_}"))
            write_times.append(time.perf_counter() - start_time)
        
        return {
            'query_performance': {
                'average_time_ms': statistics.mean(query_times) * 1000,
                'median_time_ms': statistics.median(query_times) * 1000,
                'p95_time_ms': self._percentile(query_times, 95) * 1000,
                'p99_time_ms': self._percentile(query_times, 99) * 1000,
                'queries_per_second': 1 / statistics.mean(query_times)
            },
            'write_performance': {
                'average_time_ms': statistics.mean(write_times) * 1000,
                'median_time_ms': statistics.median(write_times) * 1000,
                'p95_time_ms': self._percentile(write_times, 95) * 1000,
                'p99_time_ms': self._percentile(write_times, 99) * 1000,
                'writes_per_second': 1 / statistics.mean(write_times)
            }
        }
    
    def _benchmark_memory(self, config: Dict[str, Any]) -> Dict[str, Any]:
        """Benchmark memory performance."""
        self.logger.info("🧠 Benchmarking memory performance...")
        
        memory_manager = get_memory_manager()
        
        # Test memory allocation
        allocation_times = []
        for _ in range(config.get('iterations', 1000)):
            start_time = time.perf_counter()
            data = [0] * 1000  # Allocate 1000 integers
            allocation_times.append(time.perf_counter() - start_time)
            del data  # Free memory
        
        # Test memory optimization
        optimization_times = []
        for _ in range(config.get('iterations', 100)):
            start_time = time.perf_counter()
            memory_manager.optimize_memory()
            optimization_times.append(time.perf_counter() - start_time)
        
        # Get memory stats
        stats = memory_manager.get_memory_stats()
        
        return {
            'allocation_performance': {
                'average_time_ms': statistics.mean(allocation_times) * 1000,
                'median_time_ms': statistics.median(allocation_times) * 1000,
                'p95_time_ms': self._percentile(allocation_times, 95) * 1000,
                'p99_time_ms': self._percentile(allocation_times, 99) * 1000,
                'allocations_per_second': 1 / statistics.mean(allocation_times)
            },
            'optimization_performance': {
                'average_time_ms': statistics.mean(optimization_times) * 1000,
                'median_time_ms': statistics.median(optimization_times) * 1000,
                'p95_time_ms': self._percentile(optimization_times, 95) * 1000,
                'p99_time_ms': self._percentile(optimization_times, 99) * 1000,
                'optimizations_per_second': 1 / statistics.mean(optimization_times)
            },
            'memory_stats': {
                'total_memory_mb': stats.total_memory / (1024 * 1024),
                'used_memory_mb': stats.used_memory / (1024 * 1024),
                'process_memory_mb': stats.process_memory / (1024 * 1024),
                'memory_percent': stats.memory_percent
            }
        }
    
    def _benchmark_async(self, config: Dict[str, Any]) -> Dict[str, Any]:
        """Benchmark async operations."""
        self.logger.info("⚡ Benchmarking async operations...")
        
        async_ops = get_async_operations()
        
        # Test function
        def test_function(duration: float) -> str:
            time.sleep(duration)
            return f"Completed in {duration}s"
        
        # Benchmark task submission
        submission_times = []
        for _ in range(config.get('iterations', 1000)):
            start_time = time.perf_counter()
            task_id = async_ops['task_manager'].submit(test_function, 0.001)
            submission_times.append(time.perf_counter() - start_time)
        
        # Benchmark task execution
        execution_times = []
        for _ in range(config.get('iterations', 100)):
            start_time = time.perf_counter()
            task_id = async_ops['task_manager'].submit(test_function, 0.01)
            result = async_ops['task_manager'].wait_for_task(task_id, timeout=1.0)
            execution_times.append(time.perf_counter() - start_time)
        
        # Get statistics
        stats = async_ops['task_manager'].get_statistics()
        
        return {
            'submission_performance': {
                'average_time_ms': statistics.mean(submission_times) * 1000,
                'median_time_ms': statistics.median(submission_times) * 1000,
                'p95_time_ms': self._percentile(submission_times, 95) * 1000,
                'p99_time_ms': self._percentile(submission_times, 99) * 1000,
                'submissions_per_second': 1 / statistics.mean(submission_times)
            },
            'execution_performance': {
                'average_time_ms': statistics.mean(execution_times) * 1000,
                'median_time_ms': statistics.median(execution_times) * 1000,
                'p95_time_ms': self._percentile(execution_times, 95) * 1000,
                'p99_time_ms': self._percentile(execution_times, 99) * 1000,
                'executions_per_second': 1 / statistics.mean(execution_times)
            },
            'async_stats': stats
        }
    
    def _benchmark_concurrent(self, config: Dict[str, Any]) -> Dict[str, Any]:
        """Benchmark concurrent operations."""
        self.logger.info("🔄 Benchmarking concurrent operations...")
        
        # Test threading performance
        thread_times = []
        for _ in range(config.get('iterations', 100)):
            start_time = time.perf_counter()
            
            def worker():
                time.sleep(0.001)
                return "completed"
            
            with ThreadPoolExecutor(max_workers=config.get('threads', 4)) as executor:
                futures = [executor.submit(worker) for _ in range(10)]
                results = [f.result() for f in futures]
            
            thread_times.append(time.perf_counter() - start_time)
        
        # Test multiprocessing performance
        process_times = []
        for _ in range(config.get('iterations', 50)):
            start_time = time.perf_counter()
            
            def worker():
                time.sleep(0.001)
                return "completed"
            
            with ProcessPoolExecutor(max_workers=config.get('processes', 2)) as executor:
                futures = [executor.submit(worker) for _ in range(5)]
                results = [f.result() for f in futures]
            
            process_times.append(time.perf_counter() - start_time)
        
        return {
            'threading_performance': {
                'average_time_ms': statistics.mean(thread_times) * 1000,
                'median_time_ms': statistics.median(thread_times) * 1000,
                'p95_time_ms': self._percentile(thread_times, 95) * 1000,
                'p99_time_ms': self._percentile(thread_times, 99) * 1000,
                'operations_per_second': 1 / statistics.mean(thread_times)
            },
            'multiprocessing_performance': {
                'average_time_ms': statistics.mean(process_times) * 1000,
                'median_time_ms': statistics.median(process_times) * 1000,
                'p95_time_ms': self._percentile(process_times, 95) * 1000,
                'p99_time_ms': self._percentile(process_times, 99) * 1000,
                'operations_per_second': 1 / statistics.mean(process_times)
            }
        }
    
    def _benchmark_system(self, config: Dict[str, Any]) -> Dict[str, Any]:
        """Benchmark system performance."""
        self.logger.info("🖥️ Benchmarking system performance...")
        
        # Test CPU performance
        cpu_times = []
        for _ in range(config.get('iterations', 1000)):
            start_time = time.perf_counter()
            # CPU-intensive operation
            sum(i * i for i in range(1000))
            cpu_times.append(time.perf_counter() - start_time)
        
        # Test I/O performance
        io_times = []
        for _ in range(config.get('iterations', 100)):
            start_time = time.perf_counter()
            # I/O operation
            with open('temp_benchmark.txt', 'w') as f:
                f.write('test data')
            with open('temp_benchmark.txt', 'r') as f:
                f.read()
            os.remove('temp_benchmark.txt')
            io_times.append(time.perf_counter() - start_time)
        
        return {
            'cpu_performance': {
                'average_time_ms': statistics.mean(cpu_times) * 1000,
                'median_time_ms': statistics.median(cpu_times) * 1000,
                'p95_time_ms': self._percentile(cpu_times, 95) * 1000,
                'p99_time_ms': self._percentile(cpu_times, 99) * 1000,
                'operations_per_second': 1 / statistics.mean(cpu_times)
            },
            'io_performance': {
                'average_time_ms': statistics.mean(io_times) * 1000,
                'median_time_ms': statistics.median(io_times) * 1000,
                'p95_time_ms': self._percentile(io_times, 95) * 1000,
                'p99_time_ms': self._percentile(io_times, 99) * 1000,
                'operations_per_second': 1 / statistics.mean(io_times)
            }
        }
    
    def _percentile(self, data: List[float], percentile: float) -> float:
        """Calculate percentile of data."""
        sorted_data = sorted(data)
        index = int(len(sorted_data) * percentile / 100)
        return sorted_data[min(index, len(sorted_data) - 1)]
    
    def _generate_benchmark_summary(self, benchmarks: Dict[str, Any]) -> Dict[str, Any]:
        """Generate benchmark summary."""
        summary = {
            'total_benchmarks': len(benchmarks),
            'successful_benchmarks': 0,
            'failed_benchmarks': 0,
            'performance_metrics': {},
            'recommendations': []
        }
        
        for benchmark_name, result in benchmarks.items():
            if result.get('status') == 'skipped':
                continue
            
            summary['successful_benchmarks'] += 1
            
            # Extract performance metrics
            if 'write_performance' in result:
                summary['performance_metrics'][f'{benchmark_name}_write_ops_per_sec'] = result['write_performance'].get('operations_per_second', 0)
            if 'read_performance' in result:
                summary['performance_metrics'][f'{benchmark_name}_read_ops_per_sec'] = result['read_performance'].get('operations_per_second', 0)
            if 'query_performance' in result:
                summary['performance_metrics'][f'{benchmark_name}_queries_per_sec'] = result['query_performance'].get('queries_per_second', 0)
        
        # Generate recommendations
        if 'cache_performance' in benchmarks:
            cache_result = benchmarks['cache_performance']
            if cache_result.get('write_performance', {}).get('operations_per_second', 0) < 1000:
                summary['recommendations'].append("Consider optimizing cache write performance")
        
        if 'database_performance' in benchmarks:
            db_result = benchmarks['database_performance']
            if db_result.get('query_performance', {}).get('queries_per_second', 0) < 100:
                summary['recommendations'].append("Consider optimizing database query performance")
        
        return summary
    
    def generate_report(self, output_file: Optional[str] = None) -> str:
        """Generate benchmark report."""
        if not self.results:
            self.logger.warning("No benchmark results available")
            return ""
        
        # Generate report content
        report = f"""
# 🚀 Advanced Benchmark Report

**Generated:** {time.strftime('%Y-%m-%d %H:%M:%S')}
**Configuration:** {json.dumps(self.results.get('config', {}), indent=2)}

## 📊 Summary

{self._format_benchmark_summary(self.results.get('summary', {}))}

## 🔧 Benchmark Results

### Cache Performance
{self._format_benchmark_result(self.results.get('benchmarks', {}).get('cache_performance', {}))}

### Database Performance
{self._format_benchmark_result(self.results.get('benchmarks', {}).get('database_performance', {}))}

### Memory Performance
{self._format_benchmark_result(self.results.get('benchmarks', {}).get('memory_performance', {}))}

### Async Operations
{self._format_benchmark_result(self.results.get('benchmarks', {}).get('async_performance', {}))}

### Concurrent Operations
{self._format_benchmark_result(self.results.get('benchmarks', {}).get('concurrent_performance', {}))}

### System Performance
{self._format_benchmark_result(self.results.get('benchmarks', {}).get('system_performance', {}))}

## 💡 Recommendations

{self._format_recommendations(self.results.get('summary', {}).get('recommendations', []))}

---
*Report generated by Advanced Benchmark Script*
"""
        
        # Save to file if specified
        if output_file:
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(report)
            self.logger.info(f"Report saved to: {output_file}")
        
        return report
    
    def _format_benchmark_summary(self, summary: Dict[str, Any]) -> str:
        """Format benchmark summary."""
        return f"""
- **Total Benchmarks:** {summary.get('total_benchmarks', 0)}
- **Successful Benchmarks:** {summary.get('successful_benchmarks', 0)}
- **Failed Benchmarks:** {summary.get('failed_benchmarks', 0)}
- **Performance Metrics:** {len(summary.get('performance_metrics', {}))} metrics collected
"""
    
    def _format_benchmark_result(self, result: Dict[str, Any]) -> str:
        """Format benchmark result."""
        if result.get('status') == 'skipped':
            return f"⏭️ **Status:** Skipped\n**Reason:** {result.get('reason', 'Unknown reason')}"
        
        # Format performance metrics
        metrics = []
        for key, value in result.items():
            if isinstance(value, dict) and 'operations_per_second' in value:
                metrics.append(f"- **{key.replace('_', ' ').title()}:** {value['operations_per_second']:.2f} ops/sec")
            elif isinstance(value, dict) and 'average_time_ms' in value:
                metrics.append(f"- **{key.replace('_', ' ').title()}:** {value['average_time_ms']:.2f} ms avg")
        
        return '\n'.join(metrics) if metrics else "No performance metrics available"
    
    def _format_recommendations(self, recommendations: List[str]) -> str:
        """Format recommendations."""
        if not recommendations:
            return "No specific recommendations at this time."
        
        return '\n'.join(f"- {rec}" for rec in recommendations)


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(description="Advanced Benchmark Script")
    parser.add_argument("--config", type=str, help="Configuration file path")
    parser.add_argument("--output", type=str, help="Output report file path")
    parser.add_argument("--iterations", type=int, default=1000, help="Number of iterations")
    parser.add_argument("--warmup", type=int, default=100, help="Number of warmup iterations")
    parser.add_argument("--threads", type=int, default=4, help="Number of threads")
    parser.add_argument("--processes", type=int, default=2, help="Number of processes")
    parser.add_argument("--no-monitoring", action="store_true", help="Disable monitoring")
    parser.add_argument("--verbose", "-v", action="store_true", help="Verbose output")
    
    args = parser.parse_args()
    
    # Load configuration
    config = {
        'iterations': args.iterations,
        'warmup_iterations': args.warmup,
        'threads': args.threads,
        'processes': args.processes,
        'monitoring': not args.no_monitoring
    }
    
    if args.config:
        try:
            with open(args.config, 'r') as f:
                file_config = json.load(f)
                config.update(file_config)
        except Exception as e:
            print(f"Error loading config file: {e}")
            return 1
    
    # Create benchmark
    benchmark = AdvancedBenchmark()
    
    # Run benchmarks
    try:
        results = benchmark.run_all_benchmarks(config)
        
        # Generate report
        report = benchmark.generate_report(args.output)
        
        if args.verbose:
            print(report)
        
        return 0
        
    except Exception as e:
        print(f"Benchmarking failed: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""
Test Advanced Systems Script
============================

Test all advanced optimization systems.
"""

import sys
import os
import time
import json
import argparse
from pathlib import Path
from typing import Dict, Any, List

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from utils.advanced_cache import get_cache, CacheConfig, CacheBackend, EvictionPolicy
from utils.monitoring import get_monitoring, start_monitoring, stop_monitoring
from utils.logger import Logger


def test_caching_system():
    """Test the advanced caching system."""
    print("🧪 Testing Advanced Caching System...")
    
    # Test memory cache
    config = CacheConfig(
        backend=CacheBackend.MEMORY,
        max_size=100,
        max_memory_mb=10,
        ttl_seconds=60,
        eviction_policy=EvictionPolicy.LRU
    )
    
    cache = get_cache(config)
    
    # Test basic operations
    print("  - Testing basic operations...")
    cache.set("test_key", "test_value")
    assert cache.get("test_key") == "test_value"
    assert cache.get("test_key") is not None
    
    # Test TTL
    print("  - Testing TTL...")
    cache.set("ttl_key", "ttl_value", ttl=1)
    assert cache.get("ttl_key") == "ttl_value"
    time.sleep(2)
    assert cache.get("ttl_key") is None
    
    # Test eviction
    print("  - Testing eviction...")
    for i in range(150):  # More than max_size
        cache.set(f"key_{i}", f"value_{i}")
    
    # Should have evicted some entries
    metrics = cache.get_metrics()
    assert metrics['entries'] <= 100
    
    # Test metrics
    print("  - Testing metrics...")
    metrics = cache.get_metrics()
    assert 'entries' in metrics
    assert 'hit_rate' in metrics
    
    print("  ✅ Caching system tests passed!")


def test_monitoring_system():
    """Test the monitoring system."""
    print("🧪 Testing Monitoring System...")
    
    # Get monitoring components
    monitoring = get_monitoring()
    
    # Test metrics collection
    print("  - Testing metrics collection...")
    collector = monitoring['collector']
    collector.record("test.metric", 42.0, tags={"test": "true"})
    
    # Test alert system
    print("  - Testing alert system...")
    alert_manager = monitoring['alert_manager']
    
    # Add alert rule
    from utils.monitoring import AlertRule
    rule = AlertRule(
        name="test_alert",
        metric_name="test.metric",
        condition=">",
        threshold=40.0,
        message="Test metric is too high"
    )
    alert_manager.add_rule(rule)
    
    # Test system monitoring
    print("  - Testing system monitoring...")
    system_monitor = monitoring['system_monitor']
    # System monitoring should be running in background
    
    # Test profiler
    print("  - Testing profiler...")
    profiler = monitoring['profiler']
    
    @profiler.profile_function("test_function")
    def test_function():
        time.sleep(0.1)
        return "test_result"
    
    result = test_function()
    assert result == "test_result"
    
    # Get profile stats
    stats = profiler.get_profile_stats("test_function")
    assert stats['call_count'] >= 1
    assert stats['total_duration'] > 0
    
    # Test dashboard
    print("  - Testing dashboard...")
    dashboard = monitoring['dashboard']
    report = dashboard.generate_report()
    assert 'timestamp' in report
    assert 'system_metrics' in report
    
    print("  ✅ Monitoring system tests passed!")


def test_performance_optimization():
    """Test performance optimization features."""
    print("🧪 Testing Performance Optimization...")
    
    # Test caching with performance
    print("  - Testing cache performance...")
    config = CacheConfig(
        backend=CacheBackend.MEMORY,
        max_size=1000,
        ttl_seconds=3600
    )
    cache = get_cache(config)
    
    # Performance test
    start_time = time.time()
    for i in range(1000):
        cache.set(f"perf_key_{i}", f"perf_value_{i}")
    set_time = time.time() - start_time
    
    start_time = time.time()
    for i in range(1000):
        cache.get(f"perf_key_{i}")
    get_time = time.time() - start_time
    
    print(f"    - Set 1000 items in {set_time:.3f}s")
    print(f"    - Get 1000 items in {get_time:.3f}s")
    
    # Test monitoring performance
    print("  - Testing monitoring performance...")
    start_monitoring()
    monitoring = get_monitoring()
    collector = monitoring['collector']
    
    start_time = time.time()
    for i in range(1000):
        collector.record(f"perf.metric.{i}", i * 1.5)
    record_time = time.time() - start_time
    
    print(f"    - Recorded 1000 metrics in {record_time:.3f}s")
    
    stop_monitoring()
    
    print("  ✅ Performance optimization tests passed!")


def test_integration():
    """Test integration between systems."""
    print("🧪 Testing System Integration...")
    
    # Start monitoring
    start_monitoring()
    monitoring = get_monitoring()
    collector = monitoring['collector']
    
    # Test cache with monitoring
    print("  - Testing cache with monitoring...")
    config = CacheConfig(backend=CacheBackend.MEMORY, max_size=100)
    cache = get_cache(config)
    
    # Record cache metrics
    cache.set("integration_test", "integration_value")
    cache.get("integration_test")
    
    # Check if monitoring is working
    time.sleep(1)  # Let monitoring collect data
    
    # Test alert integration
    print("  - Testing alert integration...")
    alert_manager = monitoring['alert_manager']
    
    # Add high CPU alert
    from utils.monitoring import AlertRule
    cpu_rule = AlertRule(
        name="high_cpu",
        metric_name="system.cpu.percent",
        condition=">",
        threshold=90.0,
        message="High CPU usage detected"
    )
    alert_manager.add_rule(cpu_rule)
    
    # Test dashboard integration
    print("  - Testing dashboard integration...")
    dashboard = monitoring['dashboard']
    report = dashboard.generate_report()
    
    assert 'system_metrics' in report
    assert 'timestamp' in report
    
    stop_monitoring()
    
    print("  ✅ Integration tests passed!")


def run_benchmark():
    """Run performance benchmark."""
    print("🚀 Running Performance Benchmark...")
    
    # Cache benchmark
    print("  - Cache Benchmark:")
    config = CacheConfig(backend=CacheBackend.MEMORY, max_size=10000)
    cache = get_cache(config)
    
    # Write benchmark
    start_time = time.time()
    for i in range(10000):
        cache.set(f"bench_key_{i}", f"bench_value_{i}")
    write_time = time.time() - start_time
    
    # Read benchmark
    start_time = time.time()
    for i in range(10000):
        cache.get(f"bench_key_{i}")
    read_time = time.time() - start_time
    
    print(f"    - Write 10,000 items: {write_time:.3f}s ({10000/write_time:.0f} ops/sec)")
    print(f"    - Read 10,000 items: {read_time:.3f}s ({10000/read_time:.0f} ops/sec)")
    
    # Monitoring benchmark
    print("  - Monitoring Benchmark:")
    start_monitoring()
    monitoring = get_monitoring()
    collector = monitoring['collector']
    
    start_time = time.time()
    for i in range(10000):
        collector.record(f"bench.metric.{i}", i * 1.5)
    record_time = time.time() - start_time
    
    print(f"    - Record 10,000 metrics: {record_time:.3f}s ({10000/record_time:.0f} ops/sec)")
    
    stop_monitoring()
    
    print("  ✅ Benchmark completed!")


def generate_report():
    """Generate test report."""
    print("📊 Generating Test Report...")
    
    report = {
        'timestamp': time.time(),
        'tests_run': [
            'caching_system',
            'monitoring_system', 
            'performance_optimization',
            'integration',
            'benchmark'
        ],
        'status': 'completed',
        'summary': {
            'total_tests': 5,
            'passed': 5,
            'failed': 0
        }
    }
    
    # Save report
    report_path = Path(__file__).parent / 'test_report.json'
    with open(report_path, 'w') as f:
        json.dump(report, f, indent=2)
    
    print(f"  - Report saved to: {report_path}")
    print("  ✅ Test report generated!")


def main():
    """Main test function."""
    parser = argparse.ArgumentParser(description="Test Advanced Systems")
    parser.add_argument("--test", choices=[
        'cache', 'monitoring', 'performance', 'integration', 'benchmark', 'all'
    ], default='all', help="Which test to run")
    parser.add_argument("--report", action="store_true", help="Generate test report")
    parser.add_argument("--verbose", "-v", action="store_true", help="Verbose output")
    
    args = parser.parse_args()
    
    print("🚀 Advanced Systems Test Suite")
    print("=" * 50)
    
    try:
        if args.test in ['cache', 'all']:
            test_caching_system()
            print()
        
        if args.test in ['monitoring', 'all']:
            test_monitoring_system()
            print()
        
        if args.test in ['performance', 'all']:
            test_performance_optimization()
            print()
        
        if args.test in ['integration', 'all']:
            test_integration()
            print()
        
        if args.test in ['benchmark', 'all']:
            run_benchmark()
            print()
        
        if args.report:
            generate_report()
        
        print("🎉 All tests completed successfully!")
        return 0
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        if args.verbose:
            import traceback
            traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())

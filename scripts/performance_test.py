#!/usr/bin/env python3
"""
Performance testing script for Limor Shaked Products project.

This script provides comprehensive performance testing including:
- Load testing
- Memory profiling
- Database performance
- API response times
- Resource usage monitoring
"""

import sys
import os
import time
import psutil
import threading
import json
from pathlib import Path
from typing import Dict, List, Any, Optional
from datetime import datetime
import argparse
import statistics

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from core.config import ConfigManager
from core.database import DatabaseManager
from blog.facebook_importer import FacebookImporter
from blog.post_manager import PostManager
from blog.html_generator import HTMLGenerator
from utils.logger import Logger


class PerformanceMonitor:
    """Monitor system performance during tests."""
    
    def __init__(self):
        self.metrics = {
            "cpu_percent": [],
            "memory_percent": [],
            "memory_mb": [],
            "disk_io": [],
            "network_io": []
        }
        self.monitoring = False
        self.monitor_thread = None
    
    def start_monitoring(self):
        """Start performance monitoring."""
        self.monitoring = True
        self.monitor_thread = threading.Thread(target=self._monitor_loop)
        self.monitor_thread.daemon = True
        self.monitor_thread.start()
    
    def stop_monitoring(self):
        """Stop performance monitoring."""
        self.monitoring = False
        if self.monitor_thread:
            self.monitor_thread.join()
    
    def _monitor_loop(self):
        """Main monitoring loop."""
        while self.monitoring:
            try:
                # CPU usage
                cpu_percent = psutil.cpu_percent(interval=0.1)
                self.metrics["cpu_percent"].append(cpu_percent)
                
                # Memory usage
                memory = psutil.virtual_memory()
                self.metrics["memory_percent"].append(memory.percent)
                self.metrics["memory_mb"].append(memory.used / 1024 / 1024)
                
                # Disk I/O
                disk_io = psutil.disk_io_counters()
                if disk_io:
                    self.metrics["disk_io"].append({
                        "read_bytes": disk_io.read_bytes,
                        "write_bytes": disk_io.write_bytes
                    })
                
                # Network I/O
                network_io = psutil.net_io_counters()
                if network_io:
                    self.metrics["network_io"].append({
                        "bytes_sent": network_io.bytes_sent,
                        "bytes_recv": network_io.bytes_recv
                    })
                
                time.sleep(0.5)  # Monitor every 500ms
                
            except Exception as e:
                print(f"Monitoring error: {e}")
                break
    
    def get_summary(self) -> Dict[str, Any]:
        """Get performance summary."""
        summary = {}
        
        for metric, values in self.metrics.items():
            if values:
                if metric in ["cpu_percent", "memory_percent"]:
                    summary[metric] = {
                        "avg": statistics.mean(values),
                        "max": max(values),
                        "min": min(values),
                        "std": statistics.stdev(values) if len(values) > 1 else 0
                    }
                elif metric == "memory_mb":
                    summary[metric] = {
                        "avg": statistics.mean(values),
                        "max": max(values),
                        "min": min(values),
                        "peak": max(values)
                    }
                else:
                    summary[metric] = {
                        "count": len(values),
                        "latest": values[-1] if values else None
                    }
        
        return summary


class PerformanceTester:
    """Main performance testing class."""
    
    def __init__(self):
        self.logger = Logger.get_logger(__name__)
        self.project_root = Path(__file__).parent.parent
        self.reports_dir = self.project_root / "reports"
        self.reports_dir.mkdir(exist_ok=True)
        
        # Test results
        self.results = {
            "database_tests": {},
            "import_tests": {},
            "html_generation_tests": {},
            "memory_tests": {},
            "concurrent_tests": {},
            "system_metrics": {}
        }
    
    def test_database_performance(self, config_manager: ConfigManager) -> Dict[str, Any]:
        """Test database performance."""
        self.logger.info("🗄️ Testing database performance...")
        
        db_manager = DatabaseManager(config_manager)
        db_manager.create_tables()
        
        # Test data
        test_posts = []
        for i in range(1000):
            test_posts.append({
                "post_id": f"perf_test_{i}",
                "title": f"Performance Test Post {i}",
                "content": f"This is performance test content for post {i}. " * 10,
                "timestamp": 1640995200 + i,
                "media_files": [f"image_{i}.jpg"] if i % 2 == 0 else [],
                "published_on_site": True,
                "tags": [f"tag_{i % 10}"],
                "category": f"category_{i % 5}",
                "year": 2022,
                "month": 1,
                "day": 1 + (i // 24)
            })
        
        # Test insert performance
        start_time = time.time()
        for post in test_posts:
            db_manager.insert_post(post)
        insert_time = time.time() - start_time
        
        # Test select performance
        start_time = time.time()
        posts = db_manager.get_posts(limit=100)
        select_time = time.time() - start_time
        
        # Test search performance
        start_time = time.time()
        search_results = db_manager.search_posts("Performance")
        search_time = time.time() - start_time
        
        # Test update performance
        start_time = time.time()
        for i in range(100):
            post_data = test_posts[i].copy()
            post_data["title"] = f"Updated Post {i}"
            db_manager.update_post(f"perf_test_{i}", post_data)
        update_time = time.time() - start_time
        
        # Test delete performance
        start_time = time.time()
        for i in range(100):
            db_manager.delete_post(f"perf_test_{i}")
        delete_time = time.time() - start_time
        
        results = {
            "insert_time": insert_time,
            "insert_rate": len(test_posts) / insert_time,
            "select_time": select_time,
            "select_rate": 100 / select_time,
            "search_time": search_time,
            "search_rate": len(search_results) / search_time,
            "update_time": update_time,
            "update_rate": 100 / update_time,
            "delete_time": delete_time,
            "delete_rate": 100 / delete_time,
            "total_posts": len(test_posts)
        }
        
        self.results["database_tests"] = results
        self.logger.info(f"  ✅ Database tests completed in {insert_time + select_time + search_time + update_time + delete_time:.2f}s")
        
        return results
    
    def test_import_performance(self, config_manager: ConfigManager, database_manager: DatabaseManager) -> Dict[str, Any]:
        """Test Facebook import performance."""
        self.logger.info("📥 Testing import performance...")
        
        # Create test data
        test_data = {
            "posts": []
        }
        
        for i in range(100):
            test_data["posts"].append({
                "timestamp": 1640995200 + i,
                "data": [
                    {
                        "post": {
                            "title": f"Import Test Post {i}",
                            "text": f"Import test content {i} with link https://example.com/{i}"
                        }
                    }
                ],
                "attachments": [
                    {
                        "data": [
                            {
                                "media": {
                                    "uri": f"photos/test_image_{i}.jpg"
                                }
                            }
                        ]
                    }
                ]
            })
        
        # Save test data
        import json
        test_file = self.reports_dir / "test_import_data.json"
        with open(test_file, 'w', encoding='utf-8') as f:
            json.dump(test_data, f, indent=2)
        
        # Create test media folder
        media_folder = self.reports_dir / "test_media"
        media_folder.mkdir(exist_ok=True)
        (media_folder / "photos").mkdir(exist_ok=True)
        
        for i in range(100):
            with open(media_folder / "photos" / f"test_image_{i}.jpg", 'w') as f:
                f.write(f"mock image content {i}")
        
        # Test import
        importer = FacebookImporter(config_manager, database_manager)
        
        start_time = time.time()
        result = importer.import_posts_from_file(str(test_file), str(media_folder))
        import_time = time.time() - start_time
        
        # Verify import
        posts = database_manager.get_posts()
        imported_count = len([p for p in posts if p["post_id"].startswith("import_")])
        
        results = {
            "import_time": import_time,
            "import_rate": len(test_data["posts"]) / import_time,
            "imported_posts": imported_count,
            "success": result
        }
        
        self.results["import_tests"] = results
        self.logger.info(f"  ✅ Import tests completed in {import_time:.2f}s")
        
        return results
    
    def test_html_generation_performance(self, config_manager: ConfigManager, database_manager: DatabaseManager) -> Dict[str, Any]:
        """Test HTML generation performance."""
        self.logger.info("🎨 Testing HTML generation performance...")
        
        html_generator = HTMLGenerator(config_manager)
        
        # Test with different page sizes
        page_sizes = [10, 50, 100, 200]
        results = {}
        
        for page_size in page_sizes:
            # Set page size in config
            config_manager.set("blog.posts_per_page", page_size)
            
            # Test main page generation
            start_time = time.time()
            html_content = html_generator.generate_main_blog_page(database_manager)
            generation_time = time.time() - start_time
            
            results[f"page_size_{page_size}"] = {
                "generation_time": generation_time,
                "generation_rate": page_size / generation_time,
                "html_size": len(html_content) if html_content else 0
            }
        
        # Test individual post generation
        posts = database_manager.get_posts(limit=10)
        if posts:
            start_time = time.time()
            for post in posts:
                post_html = html_generator.generate_post_page(post)
            post_generation_time = time.time() - start_time
            
            results["individual_posts"] = {
                "generation_time": post_generation_time,
                "generation_rate": len(posts) / post_generation_time,
                "posts_count": len(posts)
            }
        
        self.results["html_generation_tests"] = results
        self.logger.info(f"  ✅ HTML generation tests completed")
        
        return results
    
    def test_memory_usage(self, config_manager: ConfigManager, database_manager: DatabaseManager) -> Dict[str, Any]:
        """Test memory usage patterns."""
        self.logger.info("🧠 Testing memory usage...")
        
        # Get baseline memory
        process = psutil.Process()
        baseline_memory = process.memory_info().rss / 1024 / 1024  # MB
        
        # Test with large dataset
        large_posts = []
        for i in range(1000):
            large_posts.append({
                "post_id": f"memory_test_{i}",
                "title": f"Memory Test Post {i}",
                "content": "Large content " * 1000,  # Large content
                "timestamp": 1640995200 + i,
                "media_files": [f"large_image_{i}.jpg"] * 10,  # Multiple media files
                "published_on_site": True,
                "tags": [f"tag_{j}" for j in range(20)],  # Many tags
                "category": f"category_{i % 10}",
                "year": 2022,
                "month": 1,
                "day": 1 + (i // 24)
            })
        
        # Insert large dataset
        peak_memory = baseline_memory
        for i, post in enumerate(large_posts):
            database_manager.insert_post(post)
            
            # Check memory every 100 inserts
            if i % 100 == 0:
                current_memory = process.memory_info().rss / 1024 / 1024
                peak_memory = max(peak_memory, current_memory)
        
        # Test HTML generation with large dataset
        html_generator = HTMLGenerator(config_manager)
        start_time = time.time()
        html_content = html_generator.generate_main_blog_page(database_manager)
        html_generation_time = time.time() - start_time
        
        final_memory = process.memory_info().rss / 1024 / 1024
        
        results = {
            "baseline_memory_mb": baseline_memory,
            "peak_memory_mb": peak_memory,
            "final_memory_mb": final_memory,
            "memory_increase_mb": final_memory - baseline_memory,
            "memory_increase_percent": ((final_memory - baseline_memory) / baseline_memory) * 100,
            "html_generation_time": html_generation_time,
            "html_size_mb": len(html_content) / 1024 / 1024 if html_content else 0
        }
        
        self.results["memory_tests"] = results
        self.logger.info(f"  ✅ Memory tests completed - Peak: {peak_memory:.1f}MB")
        
        return results
    
    def test_concurrent_operations(self, config_manager: ConfigManager, database_manager: DatabaseManager) -> Dict[str, Any]:
        """Test concurrent operations."""
        self.logger.info("🔄 Testing concurrent operations...")
        
        def concurrent_insert(thread_id: int, num_posts: int):
            """Insert posts concurrently."""
            for i in range(num_posts):
                post_data = {
                    "post_id": f"concurrent_{thread_id}_{i}",
                    "title": f"Concurrent Post {thread_id}-{i}",
                    "content": f"Concurrent content {thread_id}-{i}",
                    "timestamp": 1640995200 + (thread_id * 1000) + i,
                    "media_files": [],
                    "published_on_site": True,
                    "tags": [f"concurrent_{thread_id}"],
                    "category": "concurrent",
                    "year": 2022,
                    "month": 1,
                    "day": 1
                }
                database_manager.insert_post(post_data)
        
        # Test concurrent inserts
        num_threads = 5
        posts_per_thread = 20
        
        start_time = time.time()
        threads = []
        for i in range(num_threads):
            thread = threading.Thread(target=concurrent_insert, args=(i, posts_per_thread))
            threads.append(thread)
            thread.start()
        
        for thread in threads:
            thread.join()
        
        concurrent_time = time.time() - start_time
        
        # Verify all posts were inserted
        posts = database_manager.get_posts()
        concurrent_posts = [p for p in posts if p["post_id"].startswith("concurrent_")]
        
        results = {
            "concurrent_time": concurrent_time,
            "total_posts": len(concurrent_posts),
            "expected_posts": num_threads * posts_per_thread,
            "success_rate": len(concurrent_posts) / (num_threads * posts_per_thread),
            "posts_per_second": len(concurrent_posts) / concurrent_time
        }
        
        self.results["concurrent_tests"] = results
        self.logger.info(f"  ✅ Concurrent tests completed - {len(concurrent_posts)} posts in {concurrent_time:.2f}s")
        
        return results
    
    def run_all_tests(self) -> Dict[str, Any]:
        """Run all performance tests."""
        self.logger.info("🚀 Starting performance test suite...")
        
        # Setup
        config_manager = ConfigManager()
        database_manager = DatabaseManager(config_manager)
        database_manager.create_tables()
        
        # Start monitoring
        monitor = PerformanceMonitor()
        monitor.start_monitoring()
        
        try:
            # Run tests
            self.test_database_performance(config_manager)
            self.test_import_performance(config_manager, database_manager)
            self.test_html_generation_performance(config_manager, database_manager)
            self.test_memory_usage(config_manager, database_manager)
            self.test_concurrent_operations(config_manager, database_manager)
            
        finally:
            # Stop monitoring
            monitor.stop_monitoring()
            self.results["system_metrics"] = monitor.get_summary()
        
        # Generate report
        self.generate_report()
        
        return self.results
    
    def generate_report(self) -> str:
        """Generate performance report."""
        self.logger.info("📊 Generating performance report...")
        
        report = f"""
# ⚡ Performance Test Report - Limor Shaked Products

**Generated:** {datetime.now().isoformat()}

## 📊 Summary

### Database Performance
- Insert Rate: {self.results['database_tests'].get('insert_rate', 0):.2f} posts/sec
- Select Rate: {self.results['database_tests'].get('select_rate', 0):.2f} queries/sec
- Search Rate: {self.results['database_tests'].get('search_rate', 0):.2f} searches/sec
- Update Rate: {self.results['database_tests'].get('update_rate', 0):.2f} updates/sec
- Delete Rate: {self.results['database_tests'].get('delete_rate', 0):.2f} deletes/sec

### Import Performance
- Import Rate: {self.results['import_tests'].get('import_rate', 0):.2f} posts/sec
- Imported Posts: {self.results['import_tests'].get('imported_posts', 0)}
- Success: {self.results['import_tests'].get('success', False)}

### HTML Generation Performance
"""
        
        for test_name, results in self.results['html_generation_tests'].items():
            report += f"- {test_name}: {results.get('generation_rate', 0):.2f} pages/sec\n"
        
        report += f"""
### Memory Usage
- Baseline Memory: {self.results['memory_tests'].get('baseline_memory_mb', 0):.1f} MB
- Peak Memory: {self.results['memory_tests'].get('peak_memory_mb', 0):.1f} MB
- Memory Increase: {self.results['memory_tests'].get('memory_increase_mb', 0):.1f} MB
- Memory Increase: {self.results['memory_tests'].get('memory_increase_percent', 0):.1f}%

### Concurrent Operations
- Concurrent Posts: {self.results['concurrent_tests'].get('total_posts', 0)}
- Success Rate: {self.results['concurrent_tests'].get('success_rate', 0):.1%}
- Posts per Second: {self.results['concurrent_tests'].get('posts_per_second', 0):.2f}

### System Metrics
"""
        
        if 'system_metrics' in self.results:
            metrics = self.results['system_metrics']
            if 'cpu_percent' in metrics:
                report += f"- Average CPU: {metrics['cpu_percent']['avg']:.1f}%\n"
                report += f"- Peak CPU: {metrics['cpu_percent']['max']:.1f}%\n"
            if 'memory_percent' in metrics:
                report += f"- Average Memory: {metrics['memory_percent']['avg']:.1f}%\n"
                report += f"- Peak Memory: {metrics['memory_percent']['max']:.1f}%\n"
        
        report += """
## 🎯 Recommendations

1. **Database Optimization**: Consider indexing frequently queried fields
2. **Memory Management**: Monitor memory usage with large datasets
3. **Concurrent Operations**: Ensure thread safety in database operations
4. **Caching**: Implement caching for frequently accessed data
5. **Resource Monitoring**: Set up alerts for high resource usage

## 📁 Reports

- Performance Report: `reports/performance_report.md`
- JSON Results: `reports/performance_results.json`
"""
        
        # Save report
        report_file = self.reports_dir / "performance_report.md"
        with open(report_file, 'w', encoding='utf-8') as f:
            f.write(report)
        
        # Save JSON results
        json_file = self.reports_dir / "performance_results.json"
        with open(json_file, 'w', encoding='utf-8') as f:
            json.dump(self.results, f, indent=2)
        
        self.logger.info(f"  📄 Report saved to: {report_file}")
        self.logger.info(f"  📊 JSON results saved to: {json_file}")
        
        return str(report_file)


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(description="Performance testing for Limor Shaked Products")
    parser.add_argument("--database", action="store_true", help="Test database performance")
    parser.add_argument("--import", action="store_true", help="Test import performance")
    parser.add_argument("--html", action="store_true", help="Test HTML generation performance")
    parser.add_argument("--memory", action="store_true", help="Test memory usage")
    parser.add_argument("--concurrent", action="store_true", help="Test concurrent operations")
    parser.add_argument("--all", action="store_true", help="Run all performance tests")
    parser.add_argument("--report", action="store_true", help="Generate performance report")
    
    args = parser.parse_args()
    
    tester = PerformanceTester()
    
    if args.all or not any([args.database, args.import, args.html, args.memory, args.concurrent]):
        # Run all tests
        results = tester.run_all_tests()
        print("\n🎉 Performance tests completed!")
        print(f"📊 Results saved to reports/")
    else:
        # Run specific tests
        config_manager = ConfigManager()
        database_manager = DatabaseManager(config_manager)
        database_manager.create_tables()
        
        if args.database:
            tester.test_database_performance(config_manager)
        if args.import:
            tester.test_import_performance(config_manager, database_manager)
        if args.html:
            tester.test_html_generation_performance(config_manager, database_manager)
        if args.memory:
            tester.test_memory_usage(config_manager, database_manager)
        if args.concurrent:
            tester.test_concurrent_operations(config_manager, database_manager)
        
        if args.report:
            tester.generate_report()


if __name__ == "__main__":
    main()

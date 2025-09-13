#!/usr/bin/env python3
"""
Advanced Performance Analysis Script
====================================

Comprehensive performance analysis and optimization recommendations.
"""

import sys
import os
import json
import argparse
import time
import psutil
import threading
import subprocess
from pathlib import Path
from typing import Dict, Any, List, Optional, Tuple
from collections import defaultdict
import statistics

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from utils.logger import Logger


class PerformanceAnalyzer:
    """Advanced performance analyzer."""
    
    def __init__(self, project_root: str):
        self.project_root = Path(project_root)
        self.logger = Logger.get_logger(__name__)
        self.performance_data = {}
        self.bottlenecks = []
        self.optimization_suggestions = []
    
    def analyze_all(self) -> Dict[str, Any]:
        """Run comprehensive performance analysis."""
        self.logger.info("⚡ Starting comprehensive performance analysis...")
        
        start_time = time.time()
        
        # Run all analyses
        results = {
            'system_analysis': self._analyze_system_performance(),
            'code_analysis': self._analyze_code_performance(),
            'database_analysis': self._analyze_database_performance(),
            'memory_analysis': self._analyze_memory_performance(),
            'io_analysis': self._analyze_io_performance(),
            'network_analysis': self._analyze_network_performance(),
            'concurrency_analysis': self._analyze_concurrency_performance(),
            'algorithm_analysis': self._analyze_algorithm_performance(),
            'bottleneck_analysis': self._analyze_bottlenecks(),
            'optimization_analysis': self._analyze_optimization_opportunities()
        }
        
        # Calculate total time
        total_time = time.time() - start_time
        
        # Generate summary
        summary = self._generate_performance_summary(results)
        
        # Generate recommendations
        recommendations = self._generate_performance_recommendations(results)
        
        return {
            'results': results,
            'summary': summary,
            'recommendations': recommendations,
            'total_time': total_time
        }
    
    def _analyze_system_performance(self) -> Dict[str, Any]:
        """Analyze system performance."""
        self.logger.info("🖥️ Analyzing system performance...")
        
        system_metrics = {
            'cpu_percent': psutil.cpu_percent(interval=1),
            'memory_percent': psutil.virtual_memory().percent,
            'disk_percent': psutil.disk_usage('/').percent,
            'load_average': psutil.getloadavg() if hasattr(psutil, 'getloadavg') else [0, 0, 0],
            'cpu_count': psutil.cpu_count(),
            'memory_total': psutil.virtual_memory().total,
            'memory_available': psutil.virtual_memory().available,
            'disk_total': psutil.disk_usage('/').total,
            'disk_free': psutil.disk_usage('/').free
        }
        
        # Check for system bottlenecks
        bottlenecks = []
        
        if system_metrics['cpu_percent'] > 80:
            bottlenecks.append({
                'type': 'high_cpu_usage',
                'value': system_metrics['cpu_percent'],
                'severity': 'high',
                'description': 'High CPU usage detected'
            })
        
        if system_metrics['memory_percent'] > 85:
            bottlenecks.append({
                'type': 'high_memory_usage',
                'value': system_metrics['memory_percent'],
                'severity': 'high',
                'description': 'High memory usage detected'
            })
        
        if system_metrics['disk_percent'] > 90:
            bottlenecks.append({
                'type': 'high_disk_usage',
                'value': system_metrics['disk_percent'],
                'severity': 'high',
                'description': 'High disk usage detected'
            })
        
        return {
            'metrics': system_metrics,
            'bottlenecks': bottlenecks
        }
    
    def _analyze_code_performance(self) -> Dict[str, Any]:
        """Analyze code performance patterns."""
        self.logger.info("📝 Analyzing code performance...")
        
        performance_issues = []
        
        # Find Python files
        python_files = list(self.project_root.rglob("*.py"))
        
        for file_path in python_files:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Check for performance anti-patterns
                issues = self._check_performance_patterns(content, file_path)
                performance_issues.extend(issues)
                
            except Exception as e:
                self.logger.warning(f"Error analyzing code performance in {file_path}: {e}")
        
        return {
            'issues': performance_issues,
            'files_analyzed': len(python_files)
        }
    
    def _check_performance_patterns(self, content: str, file_path: Path) -> List[Dict[str, Any]]:
        """Check for performance anti-patterns."""
        issues = []
        
        # Performance anti-patterns
        patterns = {
            'inefficient_loops': [
                (r'for\s+\w+\s+in\s+range\s*\(\s*len\s*\(', 'Use enumerate() instead of range(len())'),
                (r'while\s+True:', 'Consider using for loops with proper termination conditions'),
                (r'for\s+\w+\s+in\s+\w+\.keys\s*\(', 'Iterate directly over dictionary instead of .keys()'),
                (r'for\s+\w+\s+in\s+\w+\.values\s*\(', 'Use .items() if you need both key and value')
            ],
            'inefficient_string_operations': [
                (r'\+.*\+.*\+', 'Use .join() for multiple string concatenations'),
                (r'\.join\s*\(\s*\[.*for.*in.*\]\s*\)', 'Use generator expression instead of list comprehension'),
                (r'str\s*\(\s*\w+\s*\)\s*\+', 'Use f-strings or .format() for string formatting')
            ],
            'inefficient_list_operations': [
                (r'\.append\s*\(\s*\[.*\]\s*\)', 'Use .extend() for adding multiple items'),
                (r'list\s*\(\s*\[.*for.*in.*\]\s*\)', 'Use generator expression if possible'),
                (r'\.insert\s*\(\s*0\s*,', 'Use collections.deque for frequent insertions at beginning')
            ],
            'inefficient_dict_operations': [
                (r'\.get\s*\(\s*[^,)]+\s*,\s*\{\}\s*\)', 'Use defaultdict for default values'),
                (r'\.keys\s*\(\s*\)\s*in\s*\w+', 'Use "in dict" instead of "in dict.keys()"'),
                (r'\.items\s*\(\s*\)\s*in\s*\w+', 'Use "in dict" instead of "in dict.items()"')
            ],
            'inefficient_imports': [
                (r'import\s+\*', 'Avoid wildcard imports for better performance'),
                (r'from\s+\w+\s+import\s+\*', 'Avoid wildcard imports for better performance')
            ],
            'inefficient_exceptions': [
                (r'except\s+Exception:', 'Catch specific exceptions instead of generic Exception'),
                (r'try:\s*pass\s*except:', 'Avoid bare except clauses')
            ]
        }
        
        for category, pattern_list in patterns.items():
            for pattern, suggestion in pattern_list:
                matches = re.finditer(pattern, content, re.IGNORECASE | re.MULTILINE)
                for match in matches:
                    line_num = content[:match.start()].count('\n') + 1
                    issues.append({
                        'type': category,
                        'file': str(file_path),
                        'line': line_num,
                        'pattern': pattern,
                        'suggestion': suggestion,
                        'severity': 'medium'
                    })
        
        return issues
    
    def _analyze_database_performance(self) -> Dict[str, Any]:
        """Analyze database performance."""
        self.logger.info("🗄️ Analyzing database performance...")
        
        db_issues = []
        
        # Check for database files
        db_files = list(self.project_root.rglob("*.db"))
        db_files.extend(list(self.project_root.rglob("*.sqlite")))
        db_files.extend(list(self.project_root.rglob("*.sqlite3")))
        
        if not db_files:
            return {
                'issues': [],
                'files_analyzed': 0,
                'status': 'no_database_files'
            }
        
        # Analyze database files
        for db_file in db_files:
            try:
                # Check file size
                file_size = db_file.stat().st_size
                
                if file_size > 100 * 1024 * 1024:  # 100MB
                    db_issues.append({
                        'type': 'large_database_file',
                        'file': str(db_file),
                        'size_mb': file_size / (1024 * 1024),
                        'severity': 'medium',
                        'description': 'Large database file detected'
                    })
                
                # Check for database optimization opportunities
                db_issues.extend(self._check_database_optimization(db_file))
                
            except Exception as e:
                self.logger.warning(f"Error analyzing database file {db_file}: {e}")
        
        return {
            'issues': db_issues,
            'files_analyzed': len(db_files)
        }
    
    def _check_database_optimization(self, db_file: Path) -> List[Dict[str, Any]]:
        """Check database optimization opportunities."""
        issues = []
        
        # This is a simplified check
        # In a real implementation, you would connect to the database and analyze queries
        
        # Check for common database optimization issues
        if db_file.name.endswith('.db') or db_file.name.endswith('.sqlite'):
            issues.append({
                'type': 'database_optimization',
                'file': str(db_file),
                'severity': 'info',
                'description': 'Consider running VACUUM and ANALYZE for SQLite optimization'
            })
        
        return issues
    
    def _analyze_memory_performance(self) -> Dict[str, Any]:
        """Analyze memory performance."""
        self.logger.info("🧠 Analyzing memory performance...")
        
        memory_issues = []
        
        # Get memory information
        memory_info = psutil.virtual_memory()
        swap_info = psutil.swap_memory()
        
        memory_metrics = {
            'total_memory_gb': memory_info.total / (1024**3),
            'available_memory_gb': memory_info.available / (1024**3),
            'used_memory_gb': memory_info.used / (1024**3),
            'memory_percent': memory_info.percent,
            'swap_total_gb': swap_info.total / (1024**3),
            'swap_used_gb': swap_info.used / (1024**3),
            'swap_percent': swap_info.percent
        }
        
        # Check for memory issues
        if memory_metrics['memory_percent'] > 85:
            memory_issues.append({
                'type': 'high_memory_usage',
                'value': memory_metrics['memory_percent'],
                'severity': 'high',
                'description': 'High memory usage detected'
            })
        
        if memory_metrics['swap_percent'] > 50:
            memory_issues.append({
                'type': 'high_swap_usage',
                'value': memory_metrics['swap_percent'],
                'severity': 'medium',
                'description': 'High swap usage detected'
            })
        
        if memory_metrics['available_memory_gb'] < 1:
            memory_issues.append({
                'type': 'low_available_memory',
                'value': memory_metrics['available_memory_gb'],
                'severity': 'high',
                'description': 'Low available memory detected'
            })
        
        return {
            'metrics': memory_metrics,
            'issues': memory_issues
        }
    
    def _analyze_io_performance(self) -> Dict[str, Any]:
        """Analyze I/O performance."""
        self.logger.info("💾 Analyzing I/O performance...")
        
        io_issues = []
        
        # Check disk I/O
        disk_io = psutil.disk_io_counters()
        if disk_io:
            io_metrics = {
                'read_bytes': disk_io.read_bytes,
                'write_bytes': disk_io.write_bytes,
                'read_count': disk_io.read_count,
                'write_count': disk_io.write_count,
                'read_time': disk_io.read_time,
                'write_time': disk_io.write_time
            }
            
            # Calculate I/O efficiency
            if io_metrics['read_count'] > 0:
                avg_read_size = io_metrics['read_bytes'] / io_metrics['read_count']
                if avg_read_size < 4096:  # 4KB
                    io_issues.append({
                        'type': 'small_read_size',
                        'value': avg_read_size,
                        'severity': 'medium',
                        'description': 'Small average read size detected'
                    })
            
            if io_metrics['write_count'] > 0:
                avg_write_size = io_metrics['write_bytes'] / io_metrics['write_count']
                if avg_write_size < 4096:  # 4KB
                    io_issues.append({
                        'type': 'small_write_size',
                        'value': avg_write_size,
                        'severity': 'medium',
                        'description': 'Small average write size detected'
                    })
        else:
            io_metrics = {}
        
        return {
            'metrics': io_metrics,
            'issues': io_issues
        }
    
    def _analyze_network_performance(self) -> Dict[str, Any]:
        """Analyze network performance."""
        self.logger.info("🌐 Analyzing network performance...")
        
        network_issues = []
        
        # Check network I/O
        net_io = psutil.net_io_counters()
        if net_io:
            network_metrics = {
                'bytes_sent': net_io.bytes_sent,
                'bytes_recv': net_io.bytes_recv,
                'packets_sent': net_io.packets_sent,
                'packets_recv': net_io.packets_recv,
                'errin': net_io.errin,
                'errout': net_io.errout,
                'dropin': net_io.dropin,
                'dropout': net_io.dropout
            }
            
            # Check for network errors
            if network_metrics['errin'] > 0 or network_metrics['errout'] > 0:
                network_issues.append({
                    'type': 'network_errors',
                    'errin': network_metrics['errin'],
                    'errout': network_metrics['errout'],
                    'severity': 'medium',
                    'description': 'Network errors detected'
                })
            
            if network_metrics['dropin'] > 0 or network_metrics['dropout'] > 0:
                network_issues.append({
                    'type': 'network_drops',
                    'dropin': network_metrics['dropin'],
                    'dropout': network_metrics['dropout'],
                    'severity': 'medium',
                    'description': 'Network packet drops detected'
                })
        else:
            network_metrics = {}
        
        return {
            'metrics': network_metrics,
            'issues': network_issues
        }
    
    def _analyze_concurrency_performance(self) -> Dict[str, Any]:
        """Analyze concurrency performance."""
        self.logger.info("🔄 Analyzing concurrency performance...")
        
        concurrency_issues = []
        
        # Check for threading patterns
        python_files = list(self.project_root.rglob("*.py"))
        
        for file_path in python_files:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Check for threading anti-patterns
                threading_patterns = [
                    (r'threading\.Thread\s*\(', 'Consider using ThreadPoolExecutor for better resource management'),
                    (r'threading\.Lock\s*\(', 'Consider using context managers for lock management'),
                    (r'threading\.RLock\s*\(', 'Consider using context managers for lock management'),
                    (r'threading\.Semaphore\s*\(', 'Consider using context managers for semaphore management')
                ]
                
                for pattern, suggestion in threading_patterns:
                    matches = re.finditer(pattern, content, re.IGNORECASE)
                    for match in matches:
                        line_num = content[:match.start()].count('\n') + 1
                        concurrency_issues.append({
                            'type': 'threading_anti_pattern',
                            'file': str(file_path),
                            'line': line_num,
                            'pattern': pattern,
                            'suggestion': suggestion,
                            'severity': 'medium'
                        })
                
            except Exception as e:
                self.logger.warning(f"Error analyzing concurrency in {file_path}: {e}")
        
        return {
            'issues': concurrency_issues,
            'files_analyzed': len(python_files)
        }
    
    def _analyze_algorithm_performance(self) -> Dict[str, Any]:
        """Analyze algorithm performance."""
        self.logger.info("🔢 Analyzing algorithm performance...")
        
        algorithm_issues = []
        
        # Check for inefficient algorithms
        python_files = list(self.project_root.rglob("*.py"))
        
        for file_path in python_files:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Check for algorithm anti-patterns
                algorithm_patterns = [
                    (r'\.sort\s*\(\s*\)\s*\.sort\s*\(\s*\)', 'Avoid multiple sorts, use key parameter'),
                    (r'\.index\s*\(\s*[^)]+\s*\)\s*in\s*\w+', 'Use "in" operator instead of .index()'),
                    (r'\.count\s*\(\s*[^)]+\s*\)\s*>\s*0', 'Use "in" operator instead of .count() > 0'),
                    (r'\.find\s*\(\s*[^)]+\s*\)\s*!=\s*-1', 'Use "in" operator instead of .find() != -1'),
                    (r'\.startswith\s*\(\s*[^)]+\s*\)\s*or\s*\.startswith', 'Use tuple with startswith for multiple prefixes'),
                    (r'\.endswith\s*\(\s*[^)]+\s*\)\s*or\s*\.endswith', 'Use tuple with endswith for multiple suffixes')
                ]
                
                for pattern, suggestion in algorithm_patterns:
                    matches = re.finditer(pattern, content, re.IGNORECASE)
                    for match in matches:
                        line_num = content[:match.start()].count('\n') + 1
                        algorithm_issues.append({
                            'type': 'algorithm_anti_pattern',
                            'file': str(file_path),
                            'line': line_num,
                            'pattern': pattern,
                            'suggestion': suggestion,
                            'severity': 'medium'
                        })
                
            except Exception as e:
                self.logger.warning(f"Error analyzing algorithms in {file_path}: {e}")
        
        return {
            'issues': algorithm_issues,
            'files_analyzed': len(python_files)
        }
    
    def _analyze_bottlenecks(self) -> Dict[str, Any]:
        """Analyze performance bottlenecks."""
        self.logger.info("🔍 Analyzing performance bottlenecks...")
        
        bottlenecks = []
        
        # Check for common bottleneck patterns
        python_files = list(self.project_root.rglob("*.py"))
        
        for file_path in python_files:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Check for bottleneck patterns
                bottleneck_patterns = [
                    (r'for\s+\w+\s+in\s+\w+:\s*\n\s*for\s+\w+\s+in\s+\w+:', 'Nested loops detected - consider optimization'),
                    (r'\.append\s*\(\s*\[.*\]\s*\)', 'List comprehension might be more efficient'),
                    (r'\.extend\s*\(\s*\[.*for.*in.*\]\s*\)', 'Use generator expression instead of list comprehension'),
                    (r'\.join\s*\(\s*\[.*for.*in.*\]\s*\)', 'Use generator expression instead of list comprehension'),
                    (r'\.keys\s*\(\s*\)\s*in\s*\w+', 'Use "in dict" instead of "in dict.keys()"'),
                    (r'\.values\s*\(\s*\)\s*in\s*\w+', 'Use "in dict" instead of "in dict.values()"')
                ]
                
                for pattern, suggestion in bottleneck_patterns:
                    matches = re.finditer(pattern, content, re.IGNORECASE | re.MULTILINE)
                    for match in matches:
                        line_num = content[:match.start()].count('\n') + 1
                        bottlenecks.append({
                            'type': 'bottleneck_pattern',
                            'file': str(file_path),
                            'line': line_num,
                            'pattern': pattern,
                            'suggestion': suggestion,
                            'severity': 'medium'
                        })
                
            except Exception as e:
                self.logger.warning(f"Error analyzing bottlenecks in {file_path}: {e}")
        
        return {
            'bottlenecks': bottlenecks,
            'files_analyzed': len(python_files)
        }
    
    def _analyze_optimization_opportunities(self) -> Dict[str, Any]:
        """Analyze optimization opportunities."""
        self.logger.info("🚀 Analyzing optimization opportunities...")
        
        opportunities = []
        
        # Check for optimization opportunities
        python_files = list(self.project_root.rglob("*.py"))
        
        for file_path in python_files:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Check for optimization patterns
                optimization_patterns = [
                    (r'if\s+\w+\s+in\s+\[.*\]', 'Use set for faster membership testing'),
                    (r'if\s+\w+\s+in\s+\(.*\)', 'Use set for faster membership testing'),
                    (r'\.strip\s*\(\s*\)\s*\.strip\s*\(\s*\)', 'Chain strip operations'),
                    (r'\.lower\s*\(\s*\)\s*\.upper\s*\(\s*\)', 'Avoid chaining case conversions'),
                    (r'\.replace\s*\(\s*[^,)]+\s*,\s*[^,)]+\s*\)\s*\.replace', 'Consider using multiple replacements in one call')
                ]
                
                for pattern, suggestion in optimization_patterns:
                    matches = re.finditer(pattern, content, re.IGNORECASE)
                    for match in matches:
                        line_num = content[:match.start()].count('\n') + 1
                        opportunities.append({
                            'type': 'optimization_opportunity',
                            'file': str(file_path),
                            'line': line_num,
                            'pattern': pattern,
                            'suggestion': suggestion,
                            'severity': 'low'
                        })
                
            except Exception as e:
                self.logger.warning(f"Error analyzing optimization opportunities in {file_path}: {e}")
        
        return {
            'opportunities': opportunities,
            'files_analyzed': len(python_files)
        }
    
    def _generate_performance_summary(self, results: Dict[str, Any]) -> Dict[str, Any]:
        """Generate performance summary."""
        summary = {
            'total_issues': 0,
            'issues_by_severity': {'high': 0, 'medium': 0, 'low': 0},
            'bottlenecks_found': 0,
            'optimization_opportunities': 0,
            'performance_score': 0
        }
        
        for analysis_name, result in results.items():
            if 'issues' in result:
                issues = result['issues']
                summary['total_issues'] += len(issues)
                
                for issue in issues:
                    severity = issue.get('severity', 'medium')
                    summary['issues_by_severity'][severity] += 1
            
            if 'bottlenecks' in result:
                bottlenecks = result['bottlenecks']
                summary['bottlenecks_found'] += len(bottlenecks)
            
            if 'opportunities' in result:
                opportunities = result['opportunities']
                summary['optimization_opportunities'] += len(opportunities)
        
        # Calculate performance score (0-100)
        total_issues = summary['total_issues']
        if total_issues == 0:
            summary['performance_score'] = 100
        else:
            # Penalize high severity issues more
            high_penalty = summary['issues_by_severity']['high'] * 20
            medium_penalty = summary['issues_by_severity']['medium'] * 10
            low_penalty = summary['issues_by_severity']['low'] * 5
            
            total_penalty = high_penalty + medium_penalty + low_penalty
            summary['performance_score'] = max(0, 100 - total_penalty)
        
        return summary
    
    def _generate_performance_recommendations(self, results: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate performance recommendations."""
        recommendations = []
        
        # System recommendations
        if 'system_analysis' in results:
            system_result = results['system_analysis']
            if system_result['bottlenecks']:
                recommendations.append({
                    'category': 'system',
                    'priority': 'high',
                    'title': 'Address system bottlenecks',
                    'description': 'Fix system performance bottlenecks',
                    'action': 'Review and optimize system resource usage'
                })
        
        # Code recommendations
        if 'code_analysis' in results:
            code_result = results['code_analysis']
            if code_result['issues']:
                recommendations.append({
                    'category': 'code',
                    'priority': 'medium',
                    'title': 'Optimize code performance',
                    'description': 'Fix code performance anti-patterns',
                    'action': 'Review and refactor inefficient code patterns'
                })
        
        # Memory recommendations
        if 'memory_analysis' in results:
            memory_result = results['memory_analysis']
            if memory_result['issues']:
                recommendations.append({
                    'category': 'memory',
                    'priority': 'high',
                    'title': 'Optimize memory usage',
                    'description': 'Fix memory performance issues',
                    'action': 'Review and optimize memory usage patterns'
                })
        
        # Database recommendations
        if 'database_analysis' in results:
            db_result = results['database_analysis']
            if db_result['issues']:
                recommendations.append({
                    'category': 'database',
                    'priority': 'medium',
                    'title': 'Optimize database performance',
                    'description': 'Fix database performance issues',
                    'action': 'Review and optimize database operations'
                })
        
        return recommendations
    
    def generate_report(self, output_file: Optional[str] = None) -> str:
        """Generate performance report."""
        if not self.performance_data and not self.bottlenecks:
            self.logger.warning("No performance analysis results available")
            return ""
        
        # Run analysis if not already done
        if not self.performance_data and not self.bottlenecks:
            results = self.analyze_all()
        else:
            results = {
                'performance_data': self.performance_data,
                'bottlenecks': self.bottlenecks,
                'optimization_suggestions': self.optimization_suggestions
            }
        
        # Generate report content
        report = f"""
# ⚡ Performance Analysis Report

**Generated:** {time.strftime('%Y-%m-%d %H:%M:%S')}
**Project Root:** {self.project_root}

## 📊 Summary

{self._format_performance_summary(results.get('summary', {}))}

## 🔧 Analysis Results

### System Performance
{self._format_analysis_result(results.get('results', {}).get('system_analysis', {}))}

### Code Performance
{self._format_analysis_result(results.get('results', {}).get('code_analysis', {}))}

### Database Performance
{self._format_analysis_result(results.get('results', {}).get('database_analysis', {}))}

### Memory Performance
{self._format_analysis_result(results.get('results', {}).get('memory_analysis', {}))}

### I/O Performance
{self._format_analysis_result(results.get('results', {}).get('io_analysis', {}))}

### Network Performance
{self._format_analysis_result(results.get('results', {}).get('network_analysis', {}))}

### Concurrency Performance
{self._format_analysis_result(results.get('results', {}).get('concurrency_analysis', {}))}

### Algorithm Performance
{self._format_analysis_result(results.get('results', {}).get('algorithm_analysis', {}))}

### Bottleneck Analysis
{self._format_analysis_result(results.get('results', {}).get('bottleneck_analysis', {}))}

### Optimization Opportunities
{self._format_analysis_result(results.get('results', {}).get('optimization_analysis', {}))}

## 💡 Recommendations

{self._format_recommendations(results.get('recommendations', []))}

---
*Report generated by Advanced Performance Analysis Script*
"""
        
        # Save to file if specified
        if output_file:
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(report)
            self.logger.info(f"Report saved to: {output_file}")
        
        return report
    
    def _format_performance_summary(self, summary: Dict[str, Any]) -> str:
        """Format performance summary."""
        return f"""
- **Total Issues:** {summary.get('total_issues', 0)}
- **High Severity:** {summary.get('issues_by_severity', {}).get('high', 0)}
- **Medium Severity:** {summary.get('issues_by_severity', {}).get('medium', 0)}
- **Low Severity:** {summary.get('issues_by_severity', {}).get('low', 0)}
- **Bottlenecks Found:** {summary.get('bottlenecks_found', 0)}
- **Optimization Opportunities:** {summary.get('optimization_opportunities', 0)}
- **Performance Score:** {summary.get('performance_score', 0)}/100
"""
    
    def _format_analysis_result(self, result: Dict[str, Any]) -> str:
        """Format analysis result."""
        if not result:
            return "No analysis results available"
        
        # Format issues
        issues = result.get('issues', []) or result.get('bottlenecks', []) or result.get('opportunities', [])
        if issues:
            issue_summary = f"**Issues Found:** {len(issues)}\n"
            for issue in issues[:5]:  # Show first 5 issues
                issue_summary += f"- {issue.get('type', 'unknown')} in {issue.get('file', 'unknown')} line {issue.get('line', 'unknown')}\n"
            if len(issues) > 5:
                issue_summary += f"- ... and {len(issues) - 5} more issues\n"
        else:
            issue_summary = "**Issues Found:** 0\n"
        
        # Format metrics
        metrics = result.get('metrics', {})
        if metrics:
            metrics_summary = "**Metrics:**\n"
            for key, value in metrics.items():
                if isinstance(value, (int, float)):
                    metrics_summary += f"- {key.replace('_', ' ').title()}: {value}\n"
        else:
            metrics_summary = ""
        
        return issue_summary + metrics_summary
    
    def _format_recommendations(self, recommendations: List[Dict[str, Any]]) -> str:
        """Format recommendations."""
        if not recommendations:
            return "No specific recommendations at this time."
        
        formatted = []
        for rec in recommendations:
            priority_emoji = {
                'high': '🔴',
                'medium': '🟡',
                'low': '🟢'
            }.get(rec.get('priority', 'medium'), '🟡')
            
            formatted.append(f"{priority_emoji} **{rec.get('title', 'Unknown')}**")
            formatted.append(f"   {rec.get('description', 'No description')}")
            formatted.append(f"   *Action: {rec.get('action', 'No action specified')}*")
            formatted.append("")
        
        return '\n'.join(formatted)


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(description="Advanced Performance Analysis Script")
    parser.add_argument("--project-root", type=str, default=".", help="Project root directory")
    parser.add_argument("--output", type=str, help="Output report file path")
    parser.add_argument("--verbose", "-v", action="store_true", help="Verbose output")
    
    args = parser.parse_args()
    
    # Create analyzer
    analyzer = PerformanceAnalyzer(args.project_root)
    
    # Run analysis
    try:
        results = analyzer.analyze_all()
        
        # Generate report
        report = analyzer.generate_report(args.output)
        
        if args.verbose:
            print(report)
        
        return 0
        
    except Exception as e:
        print(f"Performance analysis failed: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())

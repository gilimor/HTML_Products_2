#!/usr/bin/env python3
"""
Advanced Code Quality Script
============================

Comprehensive code quality analysis and improvement suggestions.
"""

import sys
import os
import json
import argparse
import subprocess
import ast
import re
from pathlib import Path
from typing import Dict, Any, List, Optional, Tuple
from collections import defaultdict, Counter
import time

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from utils.logger import Logger


class CodeQualityAnalyzer:
    """Advanced code quality analyzer."""
    
    def __init__(self, project_root: str):
        self.project_root = Path(project_root)
        self.logger = Logger.get_logger(__name__)
        self.issues = []
        self.metrics = {}
        self.suggestions = []
    
    def analyze_all(self) -> Dict[str, Any]:
        """Run comprehensive code quality analysis."""
        self.logger.info("🔍 Starting comprehensive code quality analysis...")
        
        start_time = time.time()
        
        # Run all analyses
        results = {
            'complexity_analysis': self._analyze_complexity(),
            'style_analysis': self._analyze_style(),
            'security_analysis': self._analyze_security(),
            'performance_analysis': self._analyze_performance(),
            'maintainability_analysis': self._analyze_maintainability(),
            'documentation_analysis': self._analyze_documentation(),
            'test_coverage_analysis': self._analyze_test_coverage(),
            'dependency_analysis': self._analyze_dependencies(),
            'architecture_analysis': self._analyze_architecture()
        }
        
        # Calculate total time
        total_time = time.time() - start_time
        
        # Generate summary
        summary = self._generate_quality_summary(results)
        
        # Generate recommendations
        recommendations = self._generate_recommendations(results)
        
        return {
            'results': results,
            'summary': summary,
            'recommendations': recommendations,
            'total_time': total_time,
            'issues_count': len(self.issues),
            'suggestions_count': len(self.suggestions)
        }
    
    def _analyze_complexity(self) -> Dict[str, Any]:
        """Analyze code complexity."""
        self.logger.info("📊 Analyzing code complexity...")
        
        complexity_issues = []
        complexity_metrics = {
            'cyclomatic_complexity': 0,
            'cognitive_complexity': 0,
            'max_function_length': 0,
            'max_class_length': 0,
            'nested_depth': 0
        }
        
        # Find Python files
        python_files = list(self.project_root.rglob("*.py"))
        
        for file_path in python_files:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                tree = ast.parse(content)
                
                # Analyze file
                file_analysis = self._analyze_file_complexity(tree, file_path)
                
                # Update metrics
                complexity_metrics['cyclomatic_complexity'] += file_analysis['cyclomatic_complexity']
                complexity_metrics['cognitive_complexity'] += file_analysis['cognitive_complexity']
                complexity_metrics['max_function_length'] = max(
                    complexity_metrics['max_function_length'],
                    file_analysis['max_function_length']
                )
                complexity_metrics['max_class_length'] = max(
                    complexity_metrics['max_class_length'],
                    file_analysis['max_class_length']
                )
                complexity_metrics['nested_depth'] = max(
                    complexity_metrics['nested_depth'],
                    file_analysis['nested_depth']
                )
                
                # Add issues
                complexity_issues.extend(file_analysis['issues'])
                
            except Exception as e:
                self.logger.warning(f"Error analyzing {file_path}: {e}")
        
        return {
            'metrics': complexity_metrics,
            'issues': complexity_issues,
            'files_analyzed': len(python_files)
        }
    
    def _analyze_file_complexity(self, tree: ast.AST, file_path: Path) -> Dict[str, Any]:
        """Analyze complexity of a single file."""
        issues = []
        cyclomatic_complexity = 0
        cognitive_complexity = 0
        max_function_length = 0
        max_class_length = 0
        max_nested_depth = 0
        
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                # Function complexity
                func_complexity = self._calculate_cyclomatic_complexity(node)
                cyclomatic_complexity += func_complexity
                
                # Function length
                func_length = len(node.body)
                max_function_length = max(max_function_length, func_length)
                
                # Check for long functions
                if func_length > 50:
                    issues.append({
                        'type': 'long_function',
                        'file': str(file_path),
                        'line': node.lineno,
                        'function': node.name,
                        'length': func_length,
                        'severity': 'warning'
                    })
                
                # Check for high complexity
                if func_complexity > 10:
                    issues.append({
                        'type': 'high_complexity',
                        'file': str(file_path),
                        'line': node.lineno,
                        'function': node.name,
                        'complexity': func_complexity,
                        'severity': 'error'
                    })
                
                # Nested depth
                nested_depth = self._calculate_nested_depth(node)
                max_nested_depth = max(max_nested_depth, nested_depth)
                
                if nested_depth > 4:
                    issues.append({
                        'type': 'high_nesting',
                        'file': str(file_path),
                        'line': node.lineno,
                        'function': node.name,
                        'depth': nested_depth,
                        'severity': 'warning'
                    })
            
            elif isinstance(node, ast.ClassDef):
                # Class length
                class_length = len(node.body)
                max_class_length = max(max_class_length, class_length)
                
                if class_length > 200:
                    issues.append({
                        'type': 'long_class',
                        'file': str(file_path),
                        'line': node.lineno,
                        'class': node.name,
                        'length': class_length,
                        'severity': 'warning'
                    })
        
        return {
            'cyclomatic_complexity': cyclomatic_complexity,
            'cognitive_complexity': cognitive_complexity,
            'max_function_length': max_function_length,
            'max_class_length': max_class_length,
            'nested_depth': max_nested_depth,
            'issues': issues
        }
    
    def _calculate_cyclomatic_complexity(self, node: ast.AST) -> int:
        """Calculate cyclomatic complexity of a node."""
        complexity = 1  # Base complexity
        
        for child in ast.walk(node):
            if isinstance(child, (ast.If, ast.While, ast.For, ast.AsyncFor)):
                complexity += 1
            elif isinstance(child, ast.ExceptHandler):
                complexity += 1
            elif isinstance(child, (ast.And, ast.Or)):
                complexity += 1
        
        return complexity
    
    def _calculate_nested_depth(self, node: ast.AST, current_depth: int = 0) -> int:
        """Calculate maximum nesting depth."""
        max_depth = current_depth
        
        for child in ast.walk(node):
            if isinstance(child, (ast.If, ast.While, ast.For, ast.AsyncFor, ast.Try)):
                child_depth = self._calculate_nested_depth(child, current_depth + 1)
                max_depth = max(max_depth, child_depth)
        
        return max_depth
    
    def _analyze_style(self) -> Dict[str, Any]:
        """Analyze code style."""
        self.logger.info("🎨 Analyzing code style...")
        
        style_issues = []
        
        # Check for common style issues
        python_files = list(self.project_root.rglob("*.py"))
        
        for file_path in python_files:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    lines = f.readlines()
                
                for i, line in enumerate(lines, 1):
                    # Check line length
                    if len(line.rstrip()) > 120:
                        style_issues.append({
                            'type': 'line_too_long',
                            'file': str(file_path),
                            'line': i,
                            'length': len(line.rstrip()),
                            'severity': 'warning'
                        })
                    
                    # Check for trailing whitespace
                    if line.rstrip() != line.rstrip(' \t'):
                        style_issues.append({
                            'type': 'trailing_whitespace',
                            'file': str(file_path),
                            'line': i,
                            'severity': 'info'
                        })
                    
                    # Check for mixed tabs and spaces
                    if '\t' in line and '    ' in line:
                        style_issues.append({
                            'type': 'mixed_tabs_spaces',
                            'file': str(file_path),
                            'line': i,
                            'severity': 'error'
                        })
                    
                    # Check for missing docstrings
                    if i == 1 and not line.strip().startswith('#'):
                        # Check if this is a module without docstring
                        if not any(line.strip().startswith('"""') or line.strip().startswith("'''") 
                                 for line in lines[:10]):
                            style_issues.append({
                                'type': 'missing_module_docstring',
                                'file': str(file_path),
                                'line': 1,
                                'severity': 'info'
                            })
                
            except Exception as e:
                self.logger.warning(f"Error analyzing style in {file_path}: {e}")
        
        return {
            'issues': style_issues,
            'files_analyzed': len(python_files)
        }
    
    def _analyze_security(self) -> Dict[str, Any]:
        """Analyze security issues."""
        self.logger.info("🔒 Analyzing security issues...")
        
        security_issues = []
        
        # Common security patterns to check
        security_patterns = {
            'sql_injection': [
                r'execute\s*\(\s*["\'].*%s.*["\']',
                r'execute\s*\(\s*f["\'].*\{.*\}.*["\']',
                r'execute\s*\(\s*["\'].*\+.*["\']'
            ],
            'hardcoded_secrets': [
                r'password\s*=\s*["\'][^"\']+["\']',
                r'api_key\s*=\s*["\'][^"\']+["\']',
                r'secret\s*=\s*["\'][^"\']+["\']'
            ],
            'unsafe_eval': [
                r'eval\s*\(',
                r'exec\s*\(',
                r'__import__\s*\('
            ],
            'path_traversal': [
                r'open\s*\(\s*[^)]*\+',
                r'file\s*\(\s*[^)]*\+'
            ]
        }
        
        python_files = list(self.project_root.rglob("*.py"))
        
        for file_path in python_files:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                for issue_type, patterns in security_patterns.items():
                    for pattern in patterns:
                        matches = re.finditer(pattern, content, re.IGNORECASE)
                        for match in matches:
                            line_num = content[:match.start()].count('\n') + 1
                            security_issues.append({
                                'type': issue_type,
                                'file': str(file_path),
                                'line': line_num,
                                'pattern': pattern,
                                'severity': 'error'
                            })
                
            except Exception as e:
                self.logger.warning(f"Error analyzing security in {file_path}: {e}")
        
        return {
            'issues': security_issues,
            'files_analyzed': len(python_files)
        }
    
    def _analyze_performance(self) -> Dict[str, Any]:
        """Analyze performance issues."""
        self.logger.info("⚡ Analyzing performance issues...")
        
        performance_issues = []
        
        # Performance anti-patterns
        performance_patterns = {
            'inefficient_loops': [
                r'for\s+\w+\s+in\s+range\s*\(\s*len\s*\(',
                r'while\s+True:',
                r'for\s+\w+\s+in\s+\w+\.keys\s*\('
            ],
            'unnecessary_comprehensions': [
                r'list\s*\(\s*\[.*for.*in.*\]\s*\)',
                r'dict\s*\(\s*\{.*for.*in.*\}\s*\)'
            ],
            'inefficient_string_operations': [
                r'\+.*\+.*\+',
                r'\.join\s*\(\s*\[.*\]\s*\)'
            ]
        }
        
        python_files = list(self.project_root.rglob("*.py"))
        
        for file_path in python_files:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                for issue_type, patterns in performance_patterns.items():
                    for pattern in patterns:
                        matches = re.finditer(pattern, content, re.IGNORECASE)
                        for match in matches:
                            line_num = content[:match.start()].count('\n') + 1
                            performance_issues.append({
                                'type': issue_type,
                                'file': str(file_path),
                                'line': line_num,
                                'pattern': pattern,
                                'severity': 'warning'
                            })
                
            except Exception as e:
                self.logger.warning(f"Error analyzing performance in {file_path}: {e}")
        
        return {
            'issues': performance_issues,
            'files_analyzed': len(python_files)
        }
    
    def _analyze_maintainability(self) -> Dict[str, Any]:
        """Analyze maintainability issues."""
        self.logger.info("🔧 Analyzing maintainability...")
        
        maintainability_issues = []
        
        # Maintainability patterns
        maintainability_patterns = {
            'magic_numbers': [
                r'\b\d{3,}\b',
                r'\b0x[0-9a-fA-F]{3,}\b'
            ],
            'duplicate_code': [
                r'def\s+(\w+).*?\n.*?def\s+\1',
                r'class\s+(\w+).*?\n.*?class\s+\1'
            ],
            'long_parameter_lists': [
                r'def\s+\w+\s*\([^)]{50,}\)'
            ]
        }
        
        python_files = list(self.project_root.rglob("*.py"))
        
        for file_path in python_files:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                for issue_type, patterns in maintainability_patterns.items():
                    for pattern in patterns:
                        matches = re.finditer(pattern, content, re.IGNORECASE | re.MULTILINE)
                        for match in matches:
                            line_num = content[:match.start()].count('\n') + 1
                            maintainability_issues.append({
                                'type': issue_type,
                                'file': str(file_path),
                                'line': line_num,
                                'pattern': pattern,
                                'severity': 'warning'
                            })
                
            except Exception as e:
                self.logger.warning(f"Error analyzing maintainability in {file_path}: {e}")
        
        return {
            'issues': maintainability_issues,
            'files_analyzed': len(python_files)
        }
    
    def _analyze_documentation(self) -> Dict[str, Any]:
        """Analyze documentation coverage."""
        self.logger.info("📚 Analyzing documentation...")
        
        doc_issues = []
        doc_metrics = {
            'functions_with_docstrings': 0,
            'functions_without_docstrings': 0,
            'classes_with_docstrings': 0,
            'classes_without_docstrings': 0,
            'modules_with_docstrings': 0,
            'modules_without_docstrings': 0
        }
        
        python_files = list(self.project_root.rglob("*.py"))
        
        for file_path in python_files:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                tree = ast.parse(content)
                
                # Check module docstring
                if (tree.body and isinstance(tree.body[0], ast.Expr) and 
                    isinstance(tree.body[0].value, ast.Constant) and
                    isinstance(tree.body[0].value.value, str)):
                    doc_metrics['modules_with_docstrings'] += 1
                else:
                    doc_metrics['modules_without_docstrings'] += 1
                    doc_issues.append({
                        'type': 'missing_module_docstring',
                        'file': str(file_path),
                        'line': 1,
                        'severity': 'info'
                    })
                
                # Check function and class docstrings
                for node in ast.walk(tree):
                    if isinstance(node, ast.FunctionDef):
                        if (node.body and isinstance(node.body[0], ast.Expr) and
                            isinstance(node.body[0].value, ast.Constant) and
                            isinstance(node.body[0].value.value, str)):
                            doc_metrics['functions_with_docstrings'] += 1
                        else:
                            doc_metrics['functions_without_docstrings'] += 1
                            doc_issues.append({
                                'type': 'missing_function_docstring',
                                'file': str(file_path),
                                'line': node.lineno,
                                'function': node.name,
                                'severity': 'info'
                            })
                    
                    elif isinstance(node, ast.ClassDef):
                        if (node.body and isinstance(node.body[0], ast.Expr) and
                            isinstance(node.body[0].value, ast.Constant) and
                            isinstance(node.body[0].value.value, str)):
                            doc_metrics['classes_with_docstrings'] += 1
                        else:
                            doc_metrics['classes_without_docstrings'] += 1
                            doc_issues.append({
                                'type': 'missing_class_docstring',
                                'file': str(file_path),
                                'line': node.lineno,
                                'class': node.name,
                                'severity': 'info'
                            })
                
            except Exception as e:
                self.logger.warning(f"Error analyzing documentation in {file_path}: {e}")
        
        return {
            'issues': doc_issues,
            'metrics': doc_metrics,
            'files_analyzed': len(python_files)
        }
    
    def _analyze_test_coverage(self) -> Dict[str, Any]:
        """Analyze test coverage."""
        self.logger.info("🧪 Analyzing test coverage...")
        
        # This is a simplified analysis
        # In a real implementation, you would use coverage.py or similar
        
        test_files = list(self.project_root.rglob("test_*.py"))
        test_dirs = [d for d in self.project_root.rglob("tests") if d.is_dir()]
        
        return {
            'test_files_found': len(test_files),
            'test_directories_found': len(test_dirs),
            'coverage_available': False,  # Would be True if coverage.py is used
            'files_analyzed': len(test_files)
        }
    
    def _analyze_dependencies(self) -> Dict[str, Any]:
        """Analyze dependencies."""
        self.logger.info("📦 Analyzing dependencies...")
        
        dependency_issues = []
        
        # Check for requirements files
        requirements_files = [
            'requirements.txt',
            'requirements-dev.txt',
            'requirements-test.txt',
            'pyproject.toml',
            'setup.py'
        ]
        
        found_requirements = []
        for req_file in requirements_files:
            if (self.project_root / req_file).exists():
                found_requirements.append(req_file)
        
        if not found_requirements:
            dependency_issues.append({
                'type': 'no_requirements_file',
                'severity': 'warning',
                'message': 'No requirements file found'
            })
        
        return {
            'issues': dependency_issues,
            'requirements_files_found': found_requirements
        }
    
    def _analyze_architecture(self) -> Dict[str, Any]:
        """Analyze architecture patterns."""
        self.logger.info("🏗️ Analyzing architecture...")
        
        architecture_issues = []
        
        # Check for common architectural patterns
        python_files = list(self.project_root.rglob("*.py"))
        
        # Check for circular imports
        import_graph = defaultdict(set)
        for file_path in python_files:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                tree = ast.parse(content)
                
                for node in ast.walk(tree):
                    if isinstance(node, ast.Import):
                        for alias in node.names:
                            import_graph[str(file_path)].add(alias.name)
                    elif isinstance(node, ast.ImportFrom):
                        if node.module:
                            import_graph[str(file_path)].add(node.module)
                
            except Exception as e:
                self.logger.warning(f"Error analyzing imports in {file_path}: {e}")
        
        # Check for circular dependencies
        for file_path, imports in import_graph.items():
            for imp in imports:
                if imp in str(file_path):
                    architecture_issues.append({
                        'type': 'circular_import',
                        'file': file_path,
                        'import': imp,
                        'severity': 'error'
                    })
        
        return {
            'issues': architecture_issues,
            'files_analyzed': len(python_files)
        }
    
    def _generate_quality_summary(self, results: Dict[str, Any]) -> Dict[str, Any]:
        """Generate quality summary."""
        summary = {
            'total_issues': 0,
            'issues_by_severity': {'error': 0, 'warning': 0, 'info': 0},
            'files_analyzed': 0,
            'quality_score': 0
        }
        
        for analysis_name, result in results.items():
            if 'issues' in result:
                issues = result['issues']
                summary['total_issues'] += len(issues)
                
                for issue in issues:
                    severity = issue.get('severity', 'info')
                    summary['issues_by_severity'][severity] += 1
            
            if 'files_analyzed' in result:
                summary['files_analyzed'] = max(summary['files_analyzed'], result['files_analyzed'])
        
        # Calculate quality score (0-100)
        total_issues = summary['total_issues']
        if total_issues == 0:
            summary['quality_score'] = 100
        else:
            # Penalize errors more than warnings
            error_penalty = summary['issues_by_severity']['error'] * 10
            warning_penalty = summary['issues_by_severity']['warning'] * 5
            info_penalty = summary['issues_by_severity']['info'] * 1
            
            total_penalty = error_penalty + warning_penalty + info_penalty
            summary['quality_score'] = max(0, 100 - total_penalty)
        
        return summary
    
    def _generate_recommendations(self, results: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate improvement recommendations."""
        recommendations = []
        
        # Complexity recommendations
        if 'complexity_analysis' in results:
            complexity_result = results['complexity_analysis']
            if complexity_result['metrics']['cyclomatic_complexity'] > 50:
                recommendations.append({
                    'category': 'complexity',
                    'priority': 'high',
                    'title': 'Reduce cyclomatic complexity',
                    'description': 'Consider breaking down complex functions into smaller, more manageable pieces',
                    'action': 'Refactor functions with complexity > 10'
                })
        
        # Style recommendations
        if 'style_analysis' in results:
            style_result = results['style_analysis']
            if len(style_result['issues']) > 0:
                recommendations.append({
                    'category': 'style',
                    'priority': 'medium',
                    'title': 'Improve code style',
                    'description': 'Fix style issues to improve code readability',
                    'action': 'Run a code formatter like black or autopep8'
                })
        
        # Security recommendations
        if 'security_analysis' in results:
            security_result = results['security_analysis']
            if len(security_result['issues']) > 0:
                recommendations.append({
                    'category': 'security',
                    'priority': 'high',
                    'title': 'Fix security issues',
                    'description': 'Address security vulnerabilities in the code',
                    'action': 'Review and fix security issues immediately'
                })
        
        # Documentation recommendations
        if 'documentation_analysis' in results:
            doc_result = results['documentation_analysis']
            if doc_result['metrics']['functions_without_docstrings'] > 0:
                recommendations.append({
                    'category': 'documentation',
                    'priority': 'medium',
                    'title': 'Improve documentation',
                    'description': 'Add docstrings to functions and classes',
                    'action': 'Add comprehensive docstrings to all public functions and classes'
                })
        
        return recommendations
    
    def generate_report(self, output_file: Optional[str] = None) -> str:
        """Generate quality report."""
        if not self.issues and not self.metrics:
            self.logger.warning("No quality analysis results available")
            return ""
        
        # Run analysis if not already done
        if not self.issues and not self.metrics:
            results = self.analyze_all()
        else:
            results = {
                'issues': self.issues,
                'metrics': self.metrics,
                'suggestions': self.suggestions
            }
        
        # Generate report content
        report = f"""
# 🔍 Code Quality Report

**Generated:** {time.strftime('%Y-%m-%d %H:%M:%S')}
**Project Root:** {self.project_root}

## 📊 Summary

{self._format_quality_summary(results.get('summary', {}))}

## 🔧 Analysis Results

### Complexity Analysis
{self._format_analysis_result(results.get('results', {}).get('complexity_analysis', {}))}

### Style Analysis
{self._format_analysis_result(results.get('results', {}).get('style_analysis', {}))}

### Security Analysis
{self._format_analysis_result(results.get('results', {}).get('security_analysis', {}))}

### Performance Analysis
{self._format_analysis_result(results.get('results', {}).get('performance_analysis', {}))}

### Maintainability Analysis
{self._format_analysis_result(results.get('results', {}).get('maintainability_analysis', {}))}

### Documentation Analysis
{self._format_analysis_result(results.get('results', {}).get('documentation_analysis', {}))}

### Test Coverage Analysis
{self._format_analysis_result(results.get('results', {}).get('test_coverage_analysis', {}))}

### Dependency Analysis
{self._format_analysis_result(results.get('results', {}).get('dependency_analysis', {}))}

### Architecture Analysis
{self._format_analysis_result(results.get('results', {}).get('architecture_analysis', {}))}

## 💡 Recommendations

{self._format_recommendations(results.get('recommendations', []))}

---
*Report generated by Advanced Code Quality Script*
"""
        
        # Save to file if specified
        if output_file:
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(report)
            self.logger.info(f"Report saved to: {output_file}")
        
        return report
    
    def _format_quality_summary(self, summary: Dict[str, Any]) -> str:
        """Format quality summary."""
        return f"""
- **Total Issues:** {summary.get('total_issues', 0)}
- **Errors:** {summary.get('issues_by_severity', {}).get('error', 0)}
- **Warnings:** {summary.get('issues_by_severity', {}).get('warning', 0)}
- **Info:** {summary.get('issues_by_severity', {}).get('info', 0)}
- **Files Analyzed:** {summary.get('files_analyzed', 0)}
- **Quality Score:** {summary.get('quality_score', 0)}/100
"""
    
    def _format_analysis_result(self, result: Dict[str, Any]) -> str:
        """Format analysis result."""
        if not result:
            return "No analysis results available"
        
        # Format issues
        issues = result.get('issues', [])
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
    parser = argparse.ArgumentParser(description="Advanced Code Quality Script")
    parser.add_argument("--project-root", type=str, default=".", help="Project root directory")
    parser.add_argument("--output", type=str, help="Output report file path")
    parser.add_argument("--verbose", "-v", action="store_true", help="Verbose output")
    
    args = parser.parse_args()
    
    # Create analyzer
    analyzer = CodeQualityAnalyzer(args.project_root)
    
    # Run analysis
    try:
        results = analyzer.analyze_all()
        
        # Generate report
        report = analyzer.generate_report(args.output)
        
        if args.verbose:
            print(report)
        
        return 0
        
    except Exception as e:
        print(f"Quality analysis failed: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
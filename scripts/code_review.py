#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Code Review Script
==================

Comprehensive code review and quality analysis for the Limor Shaked system.
"""

import os
import ast
import sys
from pathlib import Path
from typing import Dict, List, Any, Tuple
from collections import defaultdict
import re

# Add src to Python path
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))


class CodeReviewer:
    """Comprehensive code review and quality analysis"""
    
    def __init__(self):
        self.issues = defaultdict(list)
        self.metrics = {}
        self.src_dir = Path(__file__).parent.parent / 'src'
        
    def review_all(self) -> Dict[str, Any]:
        """Perform comprehensive code review"""
        print("🔍 Starting comprehensive code review...")
        
        # Review each module
        modules = ['core', 'blog', 'website', 'media', 'utils']
        
        for module in modules:
            module_path = self.src_dir / module
            if module_path.exists():
                print(f"\n📁 Reviewing {module} module...")
                self._review_module(module, module_path)
        
        # Generate summary
        summary = self._generate_summary()
        
        return {
            'issues': dict(self.issues),
            'metrics': self.metrics,
            'summary': summary
        }
    
    def _review_module(self, module_name: str, module_path: Path):
        """Review a specific module"""
        python_files = list(module_path.rglob('*.py'))
        
        for file_path in python_files:
            if file_path.name == '__init__.py':
                continue
                
            print(f"  📄 Reviewing {file_path.relative_to(self.src_dir)}...")
            self._review_file(file_path)
    
    def _review_file(self, file_path: Path):
        """Review a specific Python file"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Parse AST
            tree = ast.parse(content)
            
            # Perform various checks
            self._check_imports(tree, file_path)
            self._check_functions(tree, file_path)
            self._check_classes(tree, file_path)
            self._check_complexity(tree, file_path)
            self._check_documentation(tree, file_path)
            self._check_naming_conventions(tree, file_path)
            self._check_error_handling(tree, file_path)
            self._check_performance(tree, file_path)
            
        except Exception as e:
            self.issues['parsing_errors'].append({
                'file': str(file_path),
                'error': str(e)
            })
    
    def _check_imports(self, tree: ast.AST, file_path: Path):
        """Check import statements"""
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    if alias.name.startswith('src.'):
                        self.issues['imports'].append({
                            'file': str(file_path),
                            'line': node.lineno,
                            'issue': f"Absolute import should be relative: {alias.name}",
                            'severity': 'warning'
                        })
            
            elif isinstance(node, ast.ImportFrom):
                if node.module and node.module.startswith('src.'):
                    self.issues['imports'].append({
                        'file': str(file_path),
                        'line': node.lineno,
                        'issue': f"Absolute import should be relative: {node.module}",
                        'severity': 'warning'
                    })
    
    def _check_functions(self, tree: ast.AST, file_path: Path):
        """Check function definitions"""
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                # Check function length
                if hasattr(node, 'end_lineno') and node.end_lineno:
                    length = node.end_lineno - node.lineno
                    if length > 50:
                        self.issues['functions'].append({
                            'file': str(file_path),
                            'line': node.lineno,
                            'issue': f"Function '{node.name}' is too long ({length} lines)",
                            'severity': 'warning'
                        })
                
                # Check for type hints
                if not node.returns and not any(isinstance(arg, ast.AnnAssign) for arg in node.args.args):
                    self.issues['functions'].append({
                        'file': str(file_path),
                        'line': node.lineno,
                        'issue': f"Function '{node.name}' missing type hints",
                        'severity': 'info'
                    })
                
                # Check for docstrings
                if not ast.get_docstring(node):
                    self.issues['functions'].append({
                        'file': str(file_path),
                        'line': node.lineno,
                        'issue': f"Function '{node.name}' missing docstring",
                        'severity': 'info'
                    })
    
    def _check_classes(self, tree: ast.AST, file_path: Path):
        """Check class definitions"""
        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef):
                # Check for docstrings
                if not ast.get_docstring(node):
                    self.issues['classes'].append({
                        'file': str(file_path),
                        'line': node.lineno,
                        'issue': f"Class '{node.name}' missing docstring",
                        'severity': 'info'
                    })
                
                # Check method count
                methods = [n for n in node.body if isinstance(n, ast.FunctionDef)]
                if len(methods) > 20:
                    self.issues['classes'].append({
                        'file': str(file_path),
                        'line': node.lineno,
                        'issue': f"Class '{node.name}' has too many methods ({len(methods)})",
                        'severity': 'warning'
                    })
    
    def _check_complexity(self, tree: ast.AST, file_path: Path):
        """Check code complexity"""
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                complexity = self._calculate_complexity(node)
                if complexity > 10:
                    self.issues['complexity'].append({
                        'file': str(file_path),
                        'line': node.lineno,
                        'issue': f"Function '{node.name}' has high complexity ({complexity})",
                        'severity': 'warning'
                    })
    
    def _calculate_complexity(self, node: ast.AST) -> int:
        """Calculate cyclomatic complexity"""
        complexity = 1  # Base complexity
        
        for child in ast.walk(node):
            if isinstance(child, (ast.If, ast.While, ast.For, ast.AsyncFor, ast.ExceptHandler)):
                complexity += 1
            elif isinstance(child, ast.BoolOp):
                complexity += len(child.values) - 1
        
        return complexity
    
    def _check_documentation(self, tree: ast.AST, file_path: Path):
        """Check documentation quality"""
        # Check module docstring
        if not ast.get_docstring(tree):
            self.issues['documentation'].append({
                'file': str(file_path),
                'line': 1,
                'issue': "Module missing docstring",
                'severity': 'info'
            })
        
        # Check for TODO comments
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
            
        todo_pattern = r'#\s*TODO|#\s*FIXME|#\s*HACK'
        matches = re.finditer(todo_pattern, content, re.IGNORECASE)
        
        for match in matches:
            line_num = content[:match.start()].count('\n') + 1
            self.issues['documentation'].append({
                'file': str(file_path),
                'line': line_num,
                'issue': f"TODO/FIXME comment found: {match.group()}",
                'severity': 'info'
            })
    
    def _check_naming_conventions(self, tree: ast.AST, file_path: Path):
        """Check naming conventions"""
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                if not node.name.islower() or '_' not in node.name:
                    if not node.name.startswith('_'):
                        self.issues['naming'].append({
                            'file': str(file_path),
                            'line': node.lineno,
                            'issue': f"Function '{node.name}' should use snake_case",
                            'severity': 'info'
                        })
            
            elif isinstance(node, ast.ClassDef):
                if not node.name[0].isupper():
                    self.issues['naming'].append({
                        'file': str(file_path),
                        'line': node.lineno,
                        'issue': f"Class '{node.name}' should use PascalCase",
                        'severity': 'info'
                    })
    
    def _check_error_handling(self, tree: ast.AST, file_path: Path):
        """Check error handling patterns"""
        for node in ast.walk(tree):
            if isinstance(node, ast.Try):
                # Check if except clauses are specific
                for handler in node.handlers:
                    if handler.type is None:
                        self.issues['error_handling'].append({
                            'file': str(file_path),
                            'line': handler.lineno,
                            'issue': "Bare except clause found",
                            'severity': 'warning'
                        })
    
    def _check_performance(self, tree: ast.AST, file_path: Path):
        """Check performance-related issues"""
        for node in ast.walk(tree):
            if isinstance(node, ast.For):
                # Check for nested loops
                for child in ast.walk(node):
                    if isinstance(child, ast.For) and child != node:
                        self.issues['performance'].append({
                            'file': str(file_path),
                            'line': node.lineno,
                            'issue': "Nested loops detected - consider optimization",
                            'severity': 'info'
                        })
    
    def _generate_summary(self) -> Dict[str, Any]:
        """Generate review summary"""
        total_issues = sum(len(issues) for issues in self.issues.values())
        
        severity_counts = defaultdict(int)
        for category, issues in self.issues.items():
            for issue in issues:
                severity_counts[issue.get('severity', 'unknown')] += 1
        
        return {
            'total_issues': total_issues,
            'severity_breakdown': dict(severity_counts),
            'categories': list(self.issues.keys()),
            'files_reviewed': len(set(issue['file'] for issues in self.issues.values() for issue in issues))
        }
    
    def print_report(self, review_results: Dict[str, Any]):
        """Print detailed review report"""
        print("\n" + "="*80)
        print("📊 CODE REVIEW REPORT")
        print("="*80)
        
        summary = review_results['summary']
        print(f"\n📈 SUMMARY:")
        print(f"  Total Issues: {summary['total_issues']}")
        print(f"  Files Reviewed: {summary['files_reviewed']}")
        print(f"  Categories: {', '.join(summary['categories'])}")
        
        print(f"\n🎯 SEVERITY BREAKDOWN:")
        for severity, count in summary['severity_breakdown'].items():
            print(f"  {severity.upper()}: {count}")
        
        print(f"\n📋 DETAILED ISSUES:")
        for category, issues in review_results['issues'].items():
            if issues:
                print(f"\n  {category.upper()}:")
                for issue in issues[:10]:  # Show first 10 issues
                    print(f"    {issue['file']}:{issue['line']} - {issue['issue']}")
                if len(issues) > 10:
                    print(f"    ... and {len(issues) - 10} more issues")
        
        # Recommendations
        print(f"\n💡 RECOMMENDATIONS:")
        if summary['total_issues'] == 0:
            print("  ✅ No issues found! Code quality is excellent.")
        else:
            if 'functions' in review_results['issues']:
                print("  🔧 Add type hints and docstrings to functions")
            if 'classes' in review_results['issues']:
                print("  📚 Add docstrings to classes")
            if 'complexity' in review_results['issues']:
                print("  🧩 Refactor complex functions")
            if 'error_handling' in review_results['issues']:
                print("  ⚠️  Improve error handling specificity")
            if 'performance' in review_results['issues']:
                print("  ⚡ Optimize performance-critical code")
        
        print("\n" + "="*80)


def main():
    """Main function"""
    print("🔍 Limor Shaked Code Review Tool")
    print("="*50)
    
    reviewer = CodeReviewer()
    results = reviewer.review_all()
    reviewer.print_report(results)
    
    # Return exit code based on issues
    total_issues = results['summary']['total_issues']
    if total_issues == 0:
        print("\n🎉 All checks passed!")
        return 0
    else:
        print(f"\n⚠️  Found {total_issues} issues to address.")
        return 1


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""
Advanced Security Scan Script
=============================

Comprehensive security analysis and vulnerability detection.
"""

import sys
import os
import json
import argparse
import subprocess
import re
import hashlib
import base64
from pathlib import Path
from typing import Dict, Any, List, Optional, Tuple
from collections import defaultdict
import time

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from utils.logger import Logger


class SecurityScanner:
    """Advanced security scanner."""
    
    def __init__(self, project_root: str):
        self.project_root = Path(project_root)
        self.logger = Logger.get_logger(__name__)
        self.vulnerabilities = []
        self.security_issues = []
        self.recommendations = []
    
    def scan_all(self) -> Dict[str, Any]:
        """Run comprehensive security scan."""
        self.logger.info("🔒 Starting comprehensive security scan...")
        
        start_time = time.time()
        
        # Run all security scans
        results = {
            'vulnerability_scan': self._scan_vulnerabilities(),
            'secrets_scan': self._scan_secrets(),
            'dependency_scan': self._scan_dependencies(),
            'code_analysis': self._scan_code_security(),
            'configuration_scan': self._scan_configuration(),
            'permission_scan': self._scan_permissions(),
            'network_scan': self._scan_network_security(),
            'encryption_scan': self._scan_encryption(),
            'authentication_scan': self._scan_authentication(),
            'authorization_scan': self._scan_authorization()
        }
        
        # Calculate total time
        total_time = time.time() - start_time
        
        # Generate summary
        summary = self._generate_security_summary(results)
        
        # Generate recommendations
        recommendations = self._generate_security_recommendations(results)
        
        return {
            'results': results,
            'summary': summary,
            'recommendations': recommendations,
            'total_time': total_time,
            'vulnerabilities_count': len(self.vulnerabilities),
            'security_issues_count': len(self.security_issues)
        }
    
    def _scan_vulnerabilities(self) -> Dict[str, Any]:
        """Scan for known vulnerabilities."""
        self.logger.info("🔍 Scanning for vulnerabilities...")
        
        vulnerabilities = []
        
        # Check for common vulnerability patterns
        vulnerability_patterns = {
            'sql_injection': [
                r'execute\s*\(\s*["\'].*%s.*["\']',
                r'execute\s*\(\s*f["\'].*\{.*\}.*["\']',
                r'execute\s*\(\s*["\'].*\+.*["\']',
                r'query\s*\(\s*["\'].*%s.*["\']'
            ],
            'xss': [
                r'innerHTML\s*=',
                r'document\.write\s*\(',
                r'eval\s*\(',
                r'setTimeout\s*\(\s*["\']',
                r'setInterval\s*\(\s*["\']'
            ],
            'command_injection': [
                r'os\.system\s*\(',
                r'subprocess\.call\s*\(',
                r'subprocess\.run\s*\(',
                r'os\.popen\s*\(',
                r'exec\s*\('
            ],
            'path_traversal': [
                r'open\s*\(\s*[^)]*\+',
                r'file\s*\(\s*[^)]*\+',
                r'os\.path\.join\s*\(\s*[^)]*\+',
                r'Path\s*\(\s*[^)]*\+'
            ],
            'deserialization': [
                r'pickle\.loads\s*\(',
                r'pickle\.load\s*\(',
                r'marshal\.loads\s*\(',
                r'marshal\.load\s*\(',
                r'yaml\.load\s*\('
            ]
        }
        
        python_files = list(self.project_root.rglob("*.py"))
        
        for file_path in python_files:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                for vuln_type, patterns in vulnerability_patterns.items():
                    for pattern in patterns:
                        matches = re.finditer(pattern, content, re.IGNORECASE | re.MULTILINE)
                        for match in matches:
                            line_num = content[:match.start()].count('\n') + 1
                            vulnerabilities.append({
                                'type': vuln_type,
                                'file': str(file_path),
                                'line': line_num,
                                'pattern': pattern,
                                'severity': 'high',
                                'description': self._get_vulnerability_description(vuln_type)
                            })
                
            except Exception as e:
                self.logger.warning(f"Error scanning vulnerabilities in {file_path}: {e}")
        
        return {
            'vulnerabilities': vulnerabilities,
            'files_analyzed': len(python_files)
        }
    
    def _get_vulnerability_description(self, vuln_type: str) -> str:
        """Get vulnerability description."""
        descriptions = {
            'sql_injection': 'SQL injection vulnerability detected. Use parameterized queries.',
            'xss': 'Cross-site scripting (XSS) vulnerability detected. Sanitize user input.',
            'command_injection': 'Command injection vulnerability detected. Avoid executing user input.',
            'path_traversal': 'Path traversal vulnerability detected. Validate file paths.',
            'deserialization': 'Unsafe deserialization detected. Avoid deserializing untrusted data.'
        }
        return descriptions.get(vuln_type, 'Security vulnerability detected.')
    
    def _scan_secrets(self) -> Dict[str, Any]:
        """Scan for hardcoded secrets."""
        self.logger.info("🔑 Scanning for hardcoded secrets...")
        
        secrets = []
        
        # Common secret patterns
        secret_patterns = {
            'api_keys': [
                r'api[_-]?key\s*=\s*["\'][^"\']{20,}["\']',
                r'apikey\s*=\s*["\'][^"\']{20,}["\']',
                r'API[_-]?KEY\s*=\s*["\'][^"\']{20,}["\']'
            ],
            'passwords': [
                r'password\s*=\s*["\'][^"\']{8,}["\']',
                r'passwd\s*=\s*["\'][^"\']{8,}["\']',
                r'pwd\s*=\s*["\'][^"\']{8,}["\']'
            ],
            'tokens': [
                r'token\s*=\s*["\'][^"\']{20,}["\']',
                r'access[_-]?token\s*=\s*["\'][^"\']{20,}["\']',
                r'bearer[_-]?token\s*=\s*["\'][^"\']{20,}["\']'
            ],
            'secrets': [
                r'secret\s*=\s*["\'][^"\']{10,}["\']',
                r'private[_-]?key\s*=\s*["\'][^"\']{20,}["\']',
                r'secret[_-]?key\s*=\s*["\'][^"\']{20,}["\']'
            ],
            'database_credentials': [
                r'db[_-]?password\s*=\s*["\'][^"\']{8,}["\']',
                r'database[_-]?password\s*=\s*["\'][^"\']{8,}["\']',
                r'mysql[_-]?password\s*=\s*["\'][^"\']{8,}["\']'
            ]
        }
        
        # Files to scan
        files_to_scan = list(self.project_root.rglob("*.py"))
        files_to_scan.extend(list(self.project_root.rglob("*.json")))
        files_to_scan.extend(list(self.project_root.rglob("*.yaml")))
        files_to_scan.extend(list(self.project_root.rglob("*.yml")))
        files_to_scan.extend(list(self.project_root.rglob("*.env")))
        files_to_scan.extend(list(self.project_root.rglob("*.ini")))
        files_to_scan.extend(list(self.project_root.rglob("*.cfg")))
        
        for file_path in files_to_scan:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                for secret_type, patterns in secret_patterns.items():
                    for pattern in patterns:
                        matches = re.finditer(pattern, content, re.IGNORECASE)
                        for match in matches:
                            line_num = content[:match.start()].count('\n') + 1
                            secret_value = match.group(0)
                            
                            # Check if it's not a placeholder
                            if not any(placeholder in secret_value.lower() for placeholder in 
                                     ['your_', 'placeholder', 'example', 'test_', 'dummy']):
                                secrets.append({
                                    'type': secret_type,
                                    'file': str(file_path),
                                    'line': line_num,
                                    'pattern': pattern,
                                    'severity': 'high',
                                    'description': f'Hardcoded {secret_type} detected'
                                })
                
            except Exception as e:
                self.logger.warning(f"Error scanning secrets in {file_path}: {e}")
        
        return {
            'secrets': secrets,
            'files_analyzed': len(files_to_scan)
        }
    
    def _scan_dependencies(self) -> Dict[str, Any]:
        """Scan dependencies for vulnerabilities."""
        self.logger.info("📦 Scanning dependencies for vulnerabilities...")
        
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
            req_path = self.project_root / req_file
            if req_path.exists():
                found_requirements.append(str(req_path))
        
        if not found_requirements:
            dependency_issues.append({
                'type': 'no_requirements_file',
                'severity': 'medium',
                'description': 'No requirements file found. Dependencies cannot be tracked for vulnerabilities.'
            })
        else:
            # Check for pinned versions
            for req_file in found_requirements:
                try:
                    with open(req_file, 'r') as f:
                        content = f.read()
                    
                    # Check for unpinned versions
                    unpinned_patterns = [
                        r'^[^=]+$',  # No version specified
                        r'^[^=]+==$',  # Empty version
                        r'^[^=]+>=',  # Minimum version only
                        r'^[^=]+~=',  # Compatible release
                        r'^[^=]+\*'   # Wildcard version
                    ]
                    
                    for line in content.split('\n'):
                        line = line.strip()
                        if line and not line.startswith('#'):
                            for pattern in unpinned_patterns:
                                if re.match(pattern, line):
                                    dependency_issues.append({
                                        'type': 'unpinned_dependency',
                                        'file': req_file,
                                        'line': line,
                                        'severity': 'medium',
                                        'description': 'Unpinned dependency version detected'
                                    })
                                    break
                
                except Exception as e:
                    self.logger.warning(f"Error scanning dependencies in {req_file}: {e}")
        
        return {
            'issues': dependency_issues,
            'requirements_files_found': found_requirements
        }
    
    def _scan_code_security(self) -> Dict[str, Any]:
        """Scan code for security issues."""
        self.logger.info("🔍 Scanning code for security issues...")
        
        security_issues = []
        
        # Security anti-patterns
        security_patterns = {
            'unsafe_eval': [
                r'eval\s*\(',
                r'exec\s*\(',
                r'__import__\s*\(',
                r'compile\s*\('
            ],
            'unsafe_random': [
                r'random\.random\s*\(',
                r'random\.randint\s*\(',
                r'random\.choice\s*\(',
                r'random\.sample\s*\('
            ],
            'unsafe_file_operations': [
                r'open\s*\(\s*[^)]*\+',
                r'file\s*\(\s*[^)]*\+',
                r'os\.remove\s*\(',
                r'os\.unlink\s*\('
            ],
            'unsafe_network': [
                r'urllib\.urlopen\s*\(',
                r'urllib2\.urlopen\s*\(',
                r'requests\.get\s*\(\s*[^)]*\+',
                r'requests\.post\s*\(\s*[^)]*\+'
            ],
            'unsafe_serialization': [
                r'pickle\.loads\s*\(',
                r'pickle\.load\s*\(',
                r'marshal\.loads\s*\(',
                r'marshal\.load\s*\('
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
                                'severity': 'medium',
                                'description': self._get_security_issue_description(issue_type)
                            })
                
            except Exception as e:
                self.logger.warning(f"Error scanning code security in {file_path}: {e}")
        
        return {
            'issues': security_issues,
            'files_analyzed': len(python_files)
        }
    
    def _get_security_issue_description(self, issue_type: str) -> str:
        """Get security issue description."""
        descriptions = {
            'unsafe_eval': 'Unsafe use of eval/exec detected. Avoid executing user input.',
            'unsafe_random': 'Unsafe random number generation detected. Use cryptographically secure random.',
            'unsafe_file_operations': 'Unsafe file operations detected. Validate file paths.',
            'unsafe_network': 'Unsafe network operations detected. Validate URLs and use HTTPS.',
            'unsafe_serialization': 'Unsafe deserialization detected. Avoid deserializing untrusted data.'
        }
        return descriptions.get(issue_type, 'Security issue detected.')
    
    def _scan_configuration(self) -> Dict[str, Any]:
        """Scan configuration files for security issues."""
        self.logger.info("⚙️ Scanning configuration files...")
        
        config_issues = []
        
        # Configuration files to check
        config_files = [
            'config.json',
            'settings.json',
            'config.yaml',
            'config.yml',
            '.env',
            'docker-compose.yml',
            'Dockerfile'
        ]
        
        for config_file in config_files:
            config_path = self.project_root / config_file
            if config_path.exists():
                try:
                    with open(config_path, 'r') as f:
                        content = f.read()
                    
                    # Check for common configuration issues
                    if 'debug' in content.lower() and 'true' in content.lower():
                        config_issues.append({
                            'type': 'debug_enabled',
                            'file': str(config_path),
                            'severity': 'medium',
                            'description': 'Debug mode enabled in production configuration'
                        })
                    
                    if 'password' in content.lower() and 'plain' in content.lower():
                        config_issues.append({
                            'type': 'plaintext_password',
                            'file': str(config_path),
                            'severity': 'high',
                            'description': 'Plaintext password detected in configuration'
                        })
                    
                    if 'http://' in content and 'https://' not in content:
                        config_issues.append({
                            'type': 'insecure_protocol',
                            'file': str(config_path),
                            'severity': 'medium',
                            'description': 'Insecure HTTP protocol detected'
                        })
                
                except Exception as e:
                    self.logger.warning(f"Error scanning configuration file {config_path}: {e}")
        
        return {
            'issues': config_issues,
            'files_analyzed': len([f for f in config_files if (self.project_root / f).exists()])
        }
    
    def _scan_permissions(self) -> Dict[str, Any]:
        """Scan file permissions."""
        self.logger.info("🔐 Scanning file permissions...")
        
        permission_issues = []
        
        # Check for files with sensitive permissions
        sensitive_files = [
            '*.key',
            '*.pem',
            '*.p12',
            '*.pfx',
            '*.jks',
            '*.keystore',
            '*.env',
            '*.secret'
        ]
        
        for pattern in sensitive_files:
            for file_path in self.project_root.rglob(pattern):
                try:
                    # Check if file is readable by others
                    stat = file_path.stat()
                    if stat.st_mode & 0o044:  # Readable by group or others
                        permission_issues.append({
                            'type': 'sensitive_file_permissions',
                            'file': str(file_path),
                            'severity': 'high',
                            'description': 'Sensitive file has overly permissive permissions'
                        })
                
                except Exception as e:
                    self.logger.warning(f"Error checking permissions for {file_path}: {e}")
        
        return {
            'issues': permission_issues,
            'files_checked': len(list(self.project_root.rglob('*')))
        }
    
    def _scan_network_security(self) -> Dict[str, Any]:
        """Scan network security configurations."""
        self.logger.info("🌐 Scanning network security...")
        
        network_issues = []
        
        # Check for network-related files
        network_files = [
            'docker-compose.yml',
            'Dockerfile',
            'nginx.conf',
            'apache.conf',
            '*.conf'
        ]
        
        for pattern in network_files:
            for file_path in self.project_root.rglob(pattern):
                try:
                    with open(file_path, 'r') as f:
                        content = f.read()
                    
                    # Check for exposed ports
                    if 'EXPOSE' in content or 'ports:' in content:
                        if '0.0.0.0' in content or '0.0.0.0:' in content:
                            network_issues.append({
                                'type': 'exposed_ports',
                                'file': str(file_path),
                                'severity': 'medium',
                                'description': 'Ports exposed to all interfaces'
                            })
                    
                    # Check for HTTP instead of HTTPS
                    if 'http://' in content and 'https://' not in content:
                        network_issues.append({
                            'type': 'insecure_protocol',
                            'file': str(file_path),
                            'severity': 'medium',
                            'description': 'Insecure HTTP protocol detected'
                        })
                
                except Exception as e:
                    self.logger.warning(f"Error scanning network security in {file_path}: {e}")
        
        return {
            'issues': network_issues,
            'files_analyzed': len(list(self.project_root.rglob('*')))
        }
    
    def _scan_encryption(self) -> Dict[str, Any]:
        """Scan encryption usage."""
        self.logger.info("🔐 Scanning encryption usage...")
        
        encryption_issues = []
        
        python_files = list(self.project_root.rglob("*.py"))
        
        for file_path in python_files:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Check for weak encryption
                weak_encryption_patterns = [
                    r'MD5\s*\(',
                    r'md5\s*\(',
                    r'SHA1\s*\(',
                    r'sha1\s*\(',
                    r'DES\s*\(',
                    r'des\s*\(',
                    r'RC4\s*\(',
                    r'rc4\s*\('
                ]
                
                for pattern in weak_encryption_patterns:
                    matches = re.finditer(pattern, content, re.IGNORECASE)
                    for match in matches:
                        line_num = content[:match.start()].count('\n') + 1
                        encryption_issues.append({
                            'type': 'weak_encryption',
                            'file': str(file_path),
                            'line': line_num,
                            'pattern': pattern,
                            'severity': 'medium',
                            'description': 'Weak encryption algorithm detected'
                        })
                
                # Check for hardcoded encryption keys
                key_patterns = [
                    r'key\s*=\s*["\'][^"\']{16,}["\']',
                    r'secret\s*=\s*["\'][^"\']{16,}["\']',
                    r'iv\s*=\s*["\'][^"\']{16,}["\']'
                ]
                
                for pattern in key_patterns:
                    matches = re.finditer(pattern, content, re.IGNORECASE)
                    for match in matches:
                        line_num = content[:match.start()].count('\n') + 1
                        encryption_issues.append({
                            'type': 'hardcoded_encryption_key',
                            'file': str(file_path),
                            'line': line_num,
                            'pattern': pattern,
                            'severity': 'high',
                            'description': 'Hardcoded encryption key detected'
                        })
                
            except Exception as e:
                self.logger.warning(f"Error scanning encryption in {file_path}: {e}")
        
        return {
            'issues': encryption_issues,
            'files_analyzed': len(python_files)
        }
    
    def _scan_authentication(self) -> Dict[str, Any]:
        """Scan authentication mechanisms."""
        self.logger.info("🔑 Scanning authentication mechanisms...")
        
        auth_issues = []
        
        python_files = list(self.project_root.rglob("*.py"))
        
        for file_path in python_files:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Check for weak authentication
                weak_auth_patterns = [
                    r'password\s*==\s*["\'][^"\']+["\']',
                    r'if\s+password\s*==',
                    r'if\s+user\s*==\s*["\'][^"\']+["\']'
                ]
                
                for pattern in weak_auth_patterns:
                    matches = re.finditer(pattern, content, re.IGNORECASE)
                    for match in matches:
                        line_num = content[:match.start()].count('\n') + 1
                        auth_issues.append({
                            'type': 'weak_authentication',
                            'file': str(file_path),
                            'line': line_num,
                            'pattern': pattern,
                            'severity': 'high',
                            'description': 'Weak authentication mechanism detected'
                        })
                
                # Check for missing password hashing
                if 'password' in content.lower() and 'hash' not in content.lower():
                    auth_issues.append({
                        'type': 'missing_password_hashing',
                        'file': str(file_path),
                        'severity': 'high',
                        'description': 'Password handling without hashing detected'
                    })
                
            except Exception as e:
                self.logger.warning(f"Error scanning authentication in {file_path}: {e}")
        
        return {
            'issues': auth_issues,
            'files_analyzed': len(python_files)
        }
    
    def _scan_authorization(self) -> Dict[str, Any]:
        """Scan authorization mechanisms."""
        self.logger.info("🛡️ Scanning authorization mechanisms...")
        
        authz_issues = []
        
        python_files = list(self.project_root.rglob("*.py"))
        
        for file_path in python_files:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Check for missing authorization checks
                sensitive_operations = [
                    'delete',
                    'remove',
                    'update',
                    'modify',
                    'admin',
                    'root',
                    'sudo'
                ]
                
                for operation in sensitive_operations:
                    if operation in content.lower():
                        # Check if there's an authorization check nearby
                        lines = content.split('\n')
                        for i, line in enumerate(lines):
                            if operation in line.lower():
                                # Look for authorization patterns in nearby lines
                                auth_patterns = [
                                    'if user.is_admin',
                                    'if user.has_permission',
                                    'if user.role',
                                    'if user.is_authenticated',
                                    'if user.is_authorized'
                                ]
                                
                                found_auth = False
                                for j in range(max(0, i-5), min(len(lines), i+5)):
                                    if any(pattern in lines[j].lower() for pattern in auth_patterns):
                                        found_auth = True
                                        break
                                
                                if not found_auth:
                                    authz_issues.append({
                                        'type': 'missing_authorization',
                                        'file': str(file_path),
                                        'line': i + 1,
                                        'operation': operation,
                                        'severity': 'high',
                                        'description': f'Missing authorization check for {operation} operation'
                                    })
                
            except Exception as e:
                self.logger.warning(f"Error scanning authorization in {file_path}: {e}")
        
        return {
            'issues': authz_issues,
            'files_analyzed': len(python_files)
        }
    
    def _generate_security_summary(self, results: Dict[str, Any]) -> Dict[str, Any]:
        """Generate security summary."""
        summary = {
            'total_vulnerabilities': 0,
            'total_security_issues': 0,
            'issues_by_severity': {'high': 0, 'medium': 0, 'low': 0},
            'security_score': 0
        }
        
        for analysis_name, result in results.items():
            if 'vulnerabilities' in result:
                vulnerabilities = result['vulnerabilities']
                summary['total_vulnerabilities'] += len(vulnerabilities)
                
                for vuln in vulnerabilities:
                    severity = vuln.get('severity', 'medium')
                    summary['issues_by_severity'][severity] += 1
            
            if 'issues' in result:
                issues = result['issues']
                summary['total_security_issues'] += len(issues)
                
                for issue in issues:
                    severity = issue.get('severity', 'medium')
                    summary['issues_by_severity'][severity] += 1
        
        # Calculate security score (0-100)
        total_issues = summary['total_vulnerabilities'] + summary['total_security_issues']
        if total_issues == 0:
            summary['security_score'] = 100
        else:
            # Penalize high severity issues more
            high_penalty = summary['issues_by_severity']['high'] * 20
            medium_penalty = summary['issues_by_severity']['medium'] * 10
            low_penalty = summary['issues_by_severity']['low'] * 5
            
            total_penalty = high_penalty + medium_penalty + low_penalty
            summary['security_score'] = max(0, 100 - total_penalty)
        
        return summary
    
    def _generate_security_recommendations(self, results: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate security recommendations."""
        recommendations = []
        
        # Vulnerability recommendations
        if 'vulnerability_scan' in results:
            vuln_result = results['vulnerability_scan']
            if vuln_result['vulnerabilities']:
                recommendations.append({
                    'category': 'vulnerabilities',
                    'priority': 'high',
                    'title': 'Fix security vulnerabilities',
                    'description': 'Address all detected security vulnerabilities immediately',
                    'action': 'Review and fix all high-severity vulnerabilities'
                })
        
        # Secrets recommendations
        if 'secrets_scan' in results:
            secrets_result = results['secrets_scan']
            if secrets_result['secrets']:
                recommendations.append({
                    'category': 'secrets',
                    'priority': 'high',
                    'title': 'Remove hardcoded secrets',
                    'description': 'Replace hardcoded secrets with environment variables or secure storage',
                    'action': 'Move all secrets to environment variables or secure key management'
                })
        
        # Dependencies recommendations
        if 'dependency_scan' in results:
            dep_result = results['dependency_scan']
            if dep_result['issues']:
                recommendations.append({
                    'category': 'dependencies',
                    'priority': 'medium',
                    'title': 'Improve dependency management',
                    'description': 'Pin dependency versions and regularly update for security patches',
                    'action': 'Pin all dependency versions and set up automated security scanning'
                })
        
        # Authentication recommendations
        if 'authentication_scan' in results:
            auth_result = results['authentication_scan']
            if auth_result['issues']:
                recommendations.append({
                    'category': 'authentication',
                    'priority': 'high',
                    'title': 'Improve authentication security',
                    'description': 'Implement secure authentication mechanisms',
                    'action': 'Use proper password hashing and secure authentication libraries'
                })
        
        return recommendations
    
    def generate_report(self, output_file: Optional[str] = None) -> str:
        """Generate security report."""
        if not self.vulnerabilities and not self.security_issues:
            self.logger.warning("No security scan results available")
            return ""
        
        # Run scan if not already done
        if not self.vulnerabilities and not self.security_issues:
            results = self.scan_all()
        else:
            results = {
                'vulnerabilities': self.vulnerabilities,
                'security_issues': self.security_issues,
                'recommendations': self.recommendations
            }
        
        # Generate report content
        report = f"""
# 🔒 Security Scan Report

**Generated:** {time.strftime('%Y-%m-%d %H:%M:%S')}
**Project Root:** {self.project_root}

## 📊 Summary

{self._format_security_summary(results.get('summary', {}))}

## 🔍 Scan Results

### Vulnerability Scan
{self._format_scan_result(results.get('results', {}).get('vulnerability_scan', {}))}

### Secrets Scan
{self._format_scan_result(results.get('results', {}).get('secrets_scan', {}))}

### Dependency Scan
{self._format_scan_result(results.get('results', {}).get('dependency_scan', {}))}

### Code Security Analysis
{self._format_scan_result(results.get('results', {}).get('code_analysis', {}))}

### Configuration Scan
{self._format_scan_result(results.get('results', {}).get('configuration_scan', {}))}

### Permission Scan
{self._format_scan_result(results.get('results', {}).get('permission_scan', {}))}

### Network Security Scan
{self._format_scan_result(results.get('results', {}).get('network_scan', {}))}

### Encryption Scan
{self._format_scan_result(results.get('results', {}).get('encryption_scan', {}))}

### Authentication Scan
{self._format_scan_result(results.get('results', {}).get('authentication_scan', {}))}

### Authorization Scan
{self._format_scan_result(results.get('results', {}).get('authorization_scan', {}))}

## 💡 Recommendations

{self._format_recommendations(results.get('recommendations', []))}

---
*Report generated by Advanced Security Scan Script*
"""
        
        # Save to file if specified
        if output_file:
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(report)
            self.logger.info(f"Report saved to: {output_file}")
        
        return report
    
    def _format_security_summary(self, summary: Dict[str, Any]) -> str:
        """Format security summary."""
        return f"""
- **Total Vulnerabilities:** {summary.get('total_vulnerabilities', 0)}
- **Total Security Issues:** {summary.get('total_security_issues', 0)}
- **High Severity:** {summary.get('issues_by_severity', {}).get('high', 0)}
- **Medium Severity:** {summary.get('issues_by_severity', {}).get('medium', 0)}
- **Low Severity:** {summary.get('issues_by_severity', {}).get('low', 0)}
- **Security Score:** {summary.get('security_score', 0)}/100
"""
    
    def _format_scan_result(self, result: Dict[str, Any]) -> str:
        """Format scan result."""
        if not result:
            return "No scan results available"
        
        # Format issues
        issues = result.get('issues', []) or result.get('vulnerabilities', []) or result.get('secrets', [])
        if issues:
            issue_summary = f"**Issues Found:** {len(issues)}\n"
            for issue in issues[:5]:  # Show first 5 issues
                issue_summary += f"- {issue.get('type', 'unknown')} in {issue.get('file', 'unknown')} line {issue.get('line', 'unknown')}\n"
            if len(issues) > 5:
                issue_summary += f"- ... and {len(issues) - 5} more issues\n"
        else:
            issue_summary = "**Issues Found:** 0\n"
        
        # Format other metrics
        other_metrics = []
        for key, value in result.items():
            if key not in ['issues', 'vulnerabilities', 'secrets'] and isinstance(value, (int, str)):
                other_metrics.append(f"- {key.replace('_', ' ').title()}: {value}")
        
        if other_metrics:
            issue_summary += "**Other Metrics:**\n" + '\n'.join(other_metrics) + "\n"
        
        return issue_summary
    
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
    parser = argparse.ArgumentParser(description="Advanced Security Scan Script")
    parser.add_argument("--project-root", type=str, default=".", help="Project root directory")
    parser.add_argument("--output", type=str, help="Output report file path")
    parser.add_argument("--verbose", "-v", action="store_true", help="Verbose output")
    
    args = parser.parse_args()
    
    # Create scanner
    scanner = SecurityScanner(args.project_root)
    
    # Run scan
    try:
        results = scanner.scan_all()
        
        # Generate report
        report = scanner.generate_report(args.output)
        
        if args.verbose:
            print(report)
        
        return 0
        
    except Exception as e:
        print(f"Security scan failed: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())

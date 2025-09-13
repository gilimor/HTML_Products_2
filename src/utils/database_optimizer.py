#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Advanced Database Optimization
==============================

Comprehensive database optimization with query analysis, indexing, and performance tuning.
"""

import sqlite3
import time
import json
import threading
from typing import Any, Dict, List, Optional, Tuple, Union
from dataclasses import dataclass
from collections import defaultdict, Counter
import re
import statistics

from utils.logger import Logger


@dataclass
class QueryStats:
    """Query execution statistics."""
    query: str
    execution_time: float
    rows_returned: int
    timestamp: float
    parameters: Optional[tuple] = None
    explain_plan: Optional[List[Dict]] = None


@dataclass
class IndexRecommendation:
    """Index recommendation."""
    table: str
    columns: List[str]
    type: str  # "single", "composite", "unique"
    priority: int  # 1-10, higher is more important
    estimated_impact: float
    reason: str


@dataclass
class DatabaseStats:
    """Database statistics."""
    total_size: int
    table_count: int
    index_count: int
    page_count: int
    page_size: int
    cache_size: int
    journal_mode: str
    synchronous: int
    temp_store: int


class QueryAnalyzer:
    """Query performance analyzer."""
    
    def __init__(self, db_path: str):
        self.db_path = db_path
        self.logger = Logger.get_logger(__name__)
        self.query_stats: List[QueryStats] = []
        self._lock = threading.Lock()
    
    def analyze_query(self, query: str, params: Optional[tuple] = None) -> QueryStats:
        """Analyze a single query."""
        start_time = time.perf_counter()
        
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Execute query
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            
            rows = cursor.fetchall()
            rows_returned = len(rows)
            
            # Get execution time
            execution_time = (time.perf_counter() - start_time) * 1000  # milliseconds
            
            # Get explain plan
            explain_plan = self._get_explain_plan(query, params, conn)
            
            # Create stats
            stats = QueryStats(
                query=query,
                execution_time=execution_time,
                rows_returned=rows_returned,
                timestamp=time.time(),
                parameters=params,
                explain_plan=explain_plan
            )
            
            # Store stats
            with self._lock:
                self.query_stats.append(stats)
            
            conn.close()
            return stats
            
        except Exception as e:
            self.logger.error(f"Error analyzing query: {e}")
            raise
    
    def _get_explain_plan(self, query: str, params: Optional[tuple], conn: sqlite3.Connection) -> List[Dict]:
        """Get query execution plan."""
        try:
            cursor = conn.cursor()
            cursor.execute(f"EXPLAIN QUERY PLAN {query}", params or ())
            plan_rows = cursor.fetchall()
            
            plan = []
            for row in plan_rows:
                plan.append({
                    'selectid': row[0],
                    'order': row[1],
                    'from': row[2],
                    'detail': row[3]
                })
            
            return plan
        except Exception as e:
            self.logger.error(f"Error getting explain plan: {e}")
            return []
    
    def get_slow_queries(self, threshold_ms: float = 100.0) -> List[QueryStats]:
        """Get queries slower than threshold."""
        with self._lock:
            return [
                stats for stats in self.query_stats
                if stats.execution_time > threshold_ms
            ]
    
    def get_query_frequency(self) -> Dict[str, int]:
        """Get query frequency analysis."""
        with self._lock:
            query_counts = Counter()
            for stats in self.query_stats:
                # Normalize query for counting
                normalized = self._normalize_query(stats.query)
                query_counts[normalized] += 1
            
            return dict(query_counts)
    
    def _normalize_query(self, query: str) -> str:
        """Normalize query for frequency analysis."""
        # Remove whitespace and convert to lowercase
        normalized = re.sub(r'\s+', ' ', query.strip().lower())
        
        # Remove parameter placeholders
        normalized = re.sub(r'\?', '?', normalized)
        
        return normalized
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get query performance summary."""
        with self._lock:
            if not self.query_stats:
                return {}
            
            execution_times = [stats.execution_time for stats in self.query_stats]
            
            return {
                'total_queries': len(self.query_stats),
                'avg_execution_time': statistics.mean(execution_times),
                'min_execution_time': min(execution_times),
                'max_execution_time': max(execution_times),
                'median_execution_time': statistics.median(execution_times),
                'slow_queries': len(self.get_slow_queries()),
                'total_rows_returned': sum(stats.rows_returned for stats in self.query_stats)
            }


class IndexAnalyzer:
    """Database index analyzer and recommender."""
    
    def __init__(self, db_path: str):
        self.db_path = db_path
        self.logger = Logger.get_logger(__name__)
    
    def analyze_indexes(self) -> List[Dict[str, Any]]:
        """Analyze existing indexes."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Get index information
        cursor.execute("""
            SELECT name, tbl_name, sql, 
                   (SELECT COUNT(*) FROM sqlite_master WHERE type='index' AND tbl_name=m.tbl_name) as index_count
            FROM sqlite_master m
            WHERE type='index' AND name NOT LIKE 'sqlite_%'
        """)
        
        indexes = []
        for row in cursor.fetchall():
            indexes.append({
                'name': row[0],
                'table': row[1],
                'sql': row[2],
                'index_count': row[3]
            })
        
        conn.close()
        return indexes
    
    def recommend_indexes(self, query_stats: List[QueryStats]) -> List[IndexRecommendation]:
        """Recommend indexes based on query analysis."""
        recommendations = []
        
        # Analyze WHERE clauses
        where_columns = self._extract_where_columns(query_stats)
        
        # Analyze JOIN conditions
        join_columns = self._extract_join_columns(query_stats)
        
        # Analyze ORDER BY clauses
        order_columns = self._extract_order_columns(query_stats)
        
        # Generate recommendations
        for table, columns in where_columns.items():
            if len(columns) == 1:
                recommendations.append(IndexRecommendation(
                    table=table,
                    columns=columns,
                    type="single",
                    priority=8,
                    estimated_impact=0.7,
                    reason="Frequently used in WHERE clauses"
                ))
            else:
                recommendations.append(IndexRecommendation(
                    table=table,
                    columns=columns,
                    type="composite",
                    priority=9,
                    estimated_impact=0.8,
                    reason="Multiple columns used in WHERE clauses"
                ))
        
        for table, columns in join_columns.items():
            recommendations.append(IndexRecommendation(
                table=table,
                columns=columns,
                type="single",
                priority=7,
                estimated_impact=0.6,
                reason="Used in JOIN conditions"
            ))
        
        for table, columns in order_columns.items():
            recommendations.append(IndexRecommendation(
                table=table,
                columns=columns,
                type="single",
                priority=6,
                estimated_impact=0.5,
                reason="Used in ORDER BY clauses"
            ))
        
        # Remove duplicates and sort by priority
        unique_recommendations = self._deduplicate_recommendations(recommendations)
        return sorted(unique_recommendations, key=lambda x: x.priority, reverse=True)
    
    def _extract_where_columns(self, query_stats: List[QueryStats]) -> Dict[str, List[str]]:
        """Extract columns used in WHERE clauses."""
        where_columns = defaultdict(set)
        
        for stats in query_stats:
            query = stats.query.lower()
            
            # Simple WHERE clause extraction
            where_match = re.search(r'where\s+(.+)', query)
            if where_match:
                where_clause = where_match.group(1)
                
                # Extract column names (simple pattern)
                column_matches = re.findall(r'(\w+)\s*[=<>!]', where_clause)
                
                # Extract table name
                table_match = re.search(r'from\s+(\w+)', query)
                if table_match:
                    table = table_match.group(1)
                    for column in column_matches:
                        where_columns[table].add(column)
        
        return {table: list(columns) for table, columns in where_columns.items()}
    
    def _extract_join_columns(self, query_stats: List[QueryStats]) -> Dict[str, List[str]]:
        """Extract columns used in JOIN conditions."""
        join_columns = defaultdict(set)
        
        for stats in query_stats:
            query = stats.query.lower()
            
            # Extract JOIN conditions
            join_matches = re.findall(r'join\s+\w+\s+on\s+(\w+)\.(\w+)\s*=\s*(\w+)\.(\w+)', query)
            
            for match in join_matches:
                table1, column1, table2, column2 = match
                join_columns[table1].add(column1)
                join_columns[table2].add(column2)
        
        return {table: list(columns) for table, columns in join_columns.items()}
    
    def _extract_order_columns(self, query_stats: List[QueryStats]) -> Dict[str, List[str]]:
        """Extract columns used in ORDER BY clauses."""
        order_columns = defaultdict(set)
        
        for stats in query_stats:
            query = stats.query.lower()
            
            # Extract ORDER BY clauses
            order_match = re.search(r'order\s+by\s+(.+)', query)
            if order_match:
                order_clause = order_match.group(1)
                
                # Extract column names
                column_matches = re.findall(r'(\w+)', order_clause)
                
                # Extract table name
                table_match = re.search(r'from\s+(\w+)', query)
                if table_match:
                    table = table_match.group(1)
                    for column in column_matches:
                        order_columns[table].add(column)
        
        return {table: list(columns) for table, columns in order_columns.items()}
    
    def _deduplicate_recommendations(self, recommendations: List[IndexRecommendation]) -> List[IndexRecommendation]:
        """Remove duplicate recommendations."""
        seen = set()
        unique = []
        
        for rec in recommendations:
            key = (rec.table, tuple(rec.columns), rec.type)
            if key not in seen:
                seen.add(key)
                unique.append(rec)
        
        return unique


class DatabaseOptimizer:
    """Main database optimizer."""
    
    def __init__(self, db_path: str):
        self.db_path = db_path
        self.logger = Logger.get_logger(__name__)
        self.query_analyzer = QueryAnalyzer(db_path)
        self.index_analyzer = IndexAnalyzer(db_path)
    
    def optimize_database(self) -> Dict[str, Any]:
        """Perform comprehensive database optimization."""
        self.logger.info("Starting database optimization...")
        
        # Get current database stats
        current_stats = self.get_database_stats()
        
        # Analyze queries
        query_summary = self.query_analyzer.get_performance_summary()
        
        # Get index recommendations
        recommendations = self.index_analyzer.recommend_indexes(self.query_analyzer.query_stats)
        
        # Apply optimizations
        applied_optimizations = self._apply_optimizations(recommendations)
        
        # Get optimized database stats
        optimized_stats = self.get_database_stats()
        
        return {
            'before': current_stats,
            'after': optimized_stats,
            'query_summary': query_summary,
            'recommendations': [self._recommendation_to_dict(rec) for rec in recommendations],
            'applied_optimizations': applied_optimizations
        }
    
    def get_database_stats(self) -> DatabaseStats:
        """Get current database statistics."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Get database size
        cursor.execute("PRAGMA page_count")
        page_count = cursor.fetchone()[0]
        
        cursor.execute("PRAGMA page_size")
        page_size = cursor.fetchone()[0]
        
        cursor.execute("PRAGMA cache_size")
        cache_size = cursor.fetchone()[0]
        
        cursor.execute("PRAGMA journal_mode")
        journal_mode = cursor.fetchone()[0]
        
        cursor.execute("PRAGMA synchronous")
        synchronous = cursor.fetchone()[0]
        
        cursor.execute("PRAGMA temp_store")
        temp_store = cursor.fetchone()[0]
        
        # Get table count
        cursor.execute("SELECT COUNT(*) FROM sqlite_master WHERE type='table'")
        table_count = cursor.fetchone()[0]
        
        # Get index count
        cursor.execute("SELECT COUNT(*) FROM sqlite_master WHERE type='index'")
        index_count = cursor.fetchone()[0]
        
        conn.close()
        
        return DatabaseStats(
            total_size=page_count * page_size,
            table_count=table_count,
            index_count=index_count,
            page_count=page_count,
            page_size=page_size,
            cache_size=cache_size,
            journal_mode=journal_mode,
            synchronous=synchronous,
            temp_store=temp_store
        )
    
    def _apply_optimizations(self, recommendations: List[IndexRecommendation]) -> List[Dict[str, Any]]:
        """Apply recommended optimizations."""
        applied = []
        
        for rec in recommendations[:5]:  # Apply top 5 recommendations
            try:
                if self._create_index(rec):
                    applied.append({
                        'type': 'index',
                        'table': rec.table,
                        'columns': rec.columns,
                        'reason': rec.reason
                    })
            except Exception as e:
                self.logger.error(f"Failed to apply optimization: {e}")
        
        return applied
    
    def _create_index(self, recommendation: IndexRecommendation) -> bool:
        """Create an index based on recommendation."""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Generate index name
            index_name = f"idx_{recommendation.table}_{'_'.join(recommendation.columns)}"
            
            # Create index
            columns_str = ', '.join(recommendation.columns)
            create_sql = f"CREATE INDEX IF NOT EXISTS {index_name} ON {recommendation.table} ({columns_str})"
            
            cursor.execute(create_sql)
            conn.commit()
            conn.close()
            
            self.logger.info(f"Created index: {index_name}")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to create index: {e}")
            return False
    
    def _recommendation_to_dict(self, rec: IndexRecommendation) -> Dict[str, Any]:
        """Convert recommendation to dictionary."""
        return {
            'table': rec.table,
            'columns': rec.columns,
            'type': rec.type,
            'priority': rec.priority,
            'estimated_impact': rec.estimated_impact,
            'reason': rec.reason
        }
    
    def analyze_query_performance(self, query: str, params: Optional[tuple] = None) -> Dict[str, Any]:
        """Analyze performance of a specific query."""
        stats = self.query_analyzer.analyze_query(query, params)
        
        # Analyze explain plan
        plan_analysis = self._analyze_explain_plan(stats.explain_plan)
        
        return {
            'execution_time': stats.execution_time,
            'rows_returned': stats.rows_returned,
            'explain_plan': stats.explain_plan,
            'plan_analysis': plan_analysis,
            'recommendations': self._get_query_recommendations(stats)
        }
    
    def _analyze_explain_plan(self, plan: List[Dict]) -> Dict[str, Any]:
        """Analyze query execution plan."""
        if not plan:
            return {}
        
        # Check for table scans
        table_scans = []
        index_usage = []
        
        for step in plan:
            detail = step['detail'].lower()
            if 'scan' in detail and 'table' in detail:
                table_scans.append(step)
            elif 'index' in detail:
                index_usage.append(step)
        
        return {
            'table_scans': len(table_scans),
            'index_usage': len(index_usage),
            'efficiency_score': self._calculate_efficiency_score(plan),
            'recommendations': self._get_plan_recommendations(plan)
        }
    
    def _calculate_efficiency_score(self, plan: List[Dict]) -> float:
        """Calculate query efficiency score (0-100)."""
        if not plan:
            return 0.0
        
        score = 100.0
        
        for step in plan:
            detail = step['detail'].lower()
            
            # Penalize table scans
            if 'scan' in detail and 'table' in detail:
                score -= 20
            
            # Penalize temporary tables
            if 'temp' in detail:
                score -= 10
            
            # Reward index usage
            if 'index' in detail:
                score += 5
        
        return max(0.0, min(100.0, score))
    
    def _get_plan_recommendations(self, plan: List[Dict]) -> List[str]:
        """Get recommendations based on execution plan."""
        recommendations = []
        
        for step in plan:
            detail = step['detail'].lower()
            
            if 'scan' in detail and 'table' in detail:
                recommendations.append("Consider adding an index to avoid table scan")
            
            if 'temp' in detail:
                recommendations.append("Consider optimizing query to avoid temporary tables")
            
            if 'sort' in detail:
                recommendations.append("Consider adding index for ORDER BY clause")
        
        return recommendations
    
    def _get_query_recommendations(self, stats: QueryStats) -> List[str]:
        """Get recommendations for a specific query."""
        recommendations = []
        
        if stats.execution_time > 100:  # More than 100ms
            recommendations.append("Query execution time is high, consider optimization")
        
        if stats.rows_returned > 1000:
            recommendations.append("Query returns many rows, consider adding LIMIT clause")
        
        if 'order by' in stats.query.lower() and 'index' not in str(stats.explain_plan).lower():
            recommendations.append("Consider adding index for ORDER BY columns")
        
        if 'where' in stats.query.lower() and 'index' not in str(stats.explain_plan).lower():
            recommendations.append("Consider adding index for WHERE clause columns")
        
        return recommendations
    
    def get_optimization_report(self) -> Dict[str, Any]:
        """Generate comprehensive optimization report."""
        stats = self.get_database_stats()
        query_summary = self.query_analyzer.get_performance_summary()
        slow_queries = self.query_analyzer.get_slow_queries()
        recommendations = self.index_analyzer.recommend_indexes(self.query_analyzer.query_stats)
        
        return {
            'database_stats': {
                'total_size_mb': stats.total_size / (1024 * 1024),
                'table_count': stats.table_count,
                'index_count': stats.index_count,
                'journal_mode': stats.journal_mode,
                'synchronous': stats.synchronous
            },
            'query_performance': query_summary,
            'slow_queries': len(slow_queries),
            'recommendations': [self._recommendation_to_dict(rec) for rec in recommendations],
            'optimization_score': self._calculate_optimization_score(stats, query_summary)
        }
    
    def _calculate_optimization_score(self, stats: DatabaseStats, query_summary: Dict[str, Any]) -> float:
        """Calculate overall optimization score."""
        score = 100.0
        
        # Penalize for slow queries
        if query_summary.get('slow_queries', 0) > 0:
            score -= min(30, query_summary['slow_queries'] * 5)
        
        # Penalize for high average execution time
        avg_time = query_summary.get('avg_execution_time', 0)
        if avg_time > 50:
            score -= min(20, (avg_time - 50) / 10)
        
        # Reward for good journal mode
        if stats.journal_mode == 'WAL':
            score += 5
        
        # Reward for appropriate synchronous mode
        if stats.synchronous == 1:  # NORMAL
            score += 5
        
        return max(0.0, min(100.0, score))

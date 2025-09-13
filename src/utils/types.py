#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Type Definitions Module
=======================

Advanced type definitions for the Limor Shaked system.
"""

from typing import Dict, List, Optional, Union, Any, Tuple, Callable, TypeVar, Generic, Protocol, Literal
from datetime import datetime
from pathlib import Path
from enum import Enum

# Type aliases for common types
PostID = str
Timestamp = Union[int, float]
FilePath = Union[str, Path]
Language = Literal['he', 'en']
MediaType = Literal['image', 'video', 'document']
Category = Literal['טיפוח', 'מוצרים', 'טיפים', 'חיים', 'כללי']
Quality = Literal['low', 'medium', 'high']
LogLevel = Literal['DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL']

# Generic type variables
T = TypeVar('T')
K = TypeVar('K')
V = TypeVar('V')

# Base data structures
class PostData(Dict[str, Any]):
    """Type for blog post data"""
    post_id: PostID
    timestamp: Timestamp
    title: str
    content: str
    media_files: List[FilePath]
    published_on_site: bool
    tags: List[str]
    category: Category
    year: int
    month: int
    day: int

class ProductData(Dict[str, Any]):
    """Type for product data"""
    id: str
    name: str
    description: str
    price: float
    category: str
    featured: bool
    created_at: str
    updated_at: str

class MediaFileData(Dict[str, Any]):
    """Type for media file data"""
    filename: str
    file_path: str
    file_size: int
    file_type: str
    created_at: str
    modified_at: str
    file_hash: str

class ConfigData(Dict[str, Any]):
    """Type for configuration data"""
    server: Dict[str, Any]
    database: Dict[str, Any]
    logging: Dict[str, Any]
    blog: Dict[str, Any]
    website: Dict[str, Any]
    media: Dict[str, Any]

# Protocol definitions
class DatabaseProtocol(Protocol):
    """Protocol for database operations"""
    def insert_post(self, post_data: PostData) -> bool: ...
    def get_post(self, post_id: PostID) -> Optional[PostData]: ...
    def get_posts(self, limit: int = 20, offset: int = 0) -> List[PostData]: ...
    def update_post(self, post_id: PostID, updates: Dict[str, Any]) -> bool: ...
    def delete_post(self, post_id: PostID) -> bool: ...

class LoggerProtocol(Protocol):
    """Protocol for logger operations"""
    def debug(self, message: str) -> None: ...
    def info(self, message: str) -> None: ...
    def warning(self, message: str) -> None: ...
    def error(self, message: str) -> None: ...
    def critical(self, message: str) -> None: ...

class ConfigProtocol(Protocol):
    """Protocol for configuration operations"""
    def get(self, key: str, default: Any = None) -> Any: ...
    def set(self, key: str, value: Any) -> None: ...
    def load(self) -> None: ...
    def save(self) -> None: ...

# Generic container types
class Result(Generic[T]):
    """Generic result container for operations that can succeed or fail"""
    def __init__(self, success: bool, data: Optional[T] = None, error: Optional[str] = None):
        self.success = success
        self.data = data
        self.error = error
    
    @classmethod
    def success(cls, data: T) -> 'Result[T]':
        """Create a successful result"""
        return cls(True, data=data)
    
    @classmethod
    def failure(cls, error: str) -> 'Result[T]':
        """Create a failed result"""
        return cls(False, error=error)
    
    def is_success(self) -> bool:
        """Check if result is successful"""
        return self.success
    
    def is_failure(self) -> bool:
        """Check if result is a failure"""
        return not self.success

class PaginatedResult(Generic[T]):
    """Generic paginated result container"""
    def __init__(self, items: List[T], total: int, page: int, per_page: int):
        self.items = items
        self.total = total
        self.page = page
        self.per_page = per_page
        self.total_pages = (total + per_page - 1) // per_page
    
    def has_next(self) -> bool:
        """Check if there's a next page"""
        return self.page < self.total_pages
    
    def has_prev(self) -> bool:
        """Check if there's a previous page"""
        return self.page > 1
    
    def next_page(self) -> Optional[int]:
        """Get next page number"""
        return self.page + 1 if self.has_next() else None
    
    def prev_page(self) -> Optional[int]:
        """Get previous page number"""
        return self.page - 1 if self.has_prev() else None

# Function type definitions
PostProcessor = Callable[[PostData], PostData]
MediaProcessor = Callable[[MediaFileData], MediaFileData]
Validator = Callable[[Any], bool]
Transformer = Callable[[T], T]
Filter = Callable[[T], bool]
Mapper = Callable[[T], K]

# Event types
class EventType(Enum):
    """Event types for the system"""
    POST_CREATED = "post_created"
    POST_UPDATED = "post_updated"
    POST_DELETED = "post_deleted"
    MEDIA_UPLOADED = "media_uploaded"
    MEDIA_PROCESSED = "media_processed"
    CONFIG_CHANGED = "config_changed"
    ERROR_OCCURRED = "error_occurred"

class Event(Dict[str, Any]):
    """Type for system events"""
    event_type: EventType
    timestamp: datetime
    data: Dict[str, Any]
    source: str

# Callback types
EventHandler = Callable[[Event], None]
ErrorHandler = Callable[[Exception, str], None]
ProgressCallback = Callable[[int, int], None]  # (current, total)

# API response types
class APIResponse(Generic[T]):
    """Generic API response container"""
    def __init__(self, success: bool, data: Optional[T] = None, 
                 error: Optional[str] = None, status_code: int = 200):
        self.success = success
        self.data = data
        self.error = error
        self.status_code = status_code
        self.timestamp = datetime.now()
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return {
            'success': self.success,
            'data': self.data,
            'error': self.error,
            'status_code': self.status_code,
            'timestamp': self.timestamp.isoformat()
        }

# Database query types
class QueryFilter(Dict[str, Any]):
    """Type for database query filters"""
    field: str
    operator: Literal['eq', 'ne', 'gt', 'gte', 'lt', 'lte', 'in', 'not_in', 'like', 'ilike']
    value: Any

class SortOrder(Enum):
    """Sort order enumeration"""
    ASC = "asc"
    DESC = "desc"

class SortField(Dict[str, Any]):
    """Type for sort field specification"""
    field: str
    order: SortOrder

class QueryOptions(Dict[str, Any]):
    """Type for query options"""
    limit: Optional[int] = None
    offset: Optional[int] = None
    filters: List[QueryFilter] = []
    sort: List[SortField] = []
    fields: Optional[List[str]] = None

# Media processing types
class ImageInfo(Dict[str, Any]):
    """Type for image information"""
    filename: str
    file_path: str
    file_size: int
    width: int
    height: int
    mode: str
    format: str
    has_transparency: bool
    aspect_ratio: float

class VideoInfo(Dict[str, Any]):
    """Type for video information"""
    filename: str
    file_path: str
    file_size: int
    duration: float
    width: int
    height: int
    fps: float
    codec: str
    bitrate: int
    has_audio: bool
    audio_codec: Optional[str]
    aspect_ratio: float

class ProcessingResult(Dict[str, Any]):
    """Type for media processing results"""
    success: bool
    input_path: str
    output_path: Optional[str]
    message: str
    processing_time: float
    file_size_before: int
    file_size_after: int
    compression_ratio: float

# SEO types
class MetaTags(Dict[str, str]):
    """Type for meta tags"""
    title: str
    description: str
    keywords: str
    language: str
    robots: str
    viewport: str
    charset: str

class StructuredData(Dict[str, Any]):
    """Type for structured data (JSON-LD)"""
    context: str
    type: str
    name: str
    description: str
    url: str
    inLanguage: str

class SEOScore(Dict[str, Any]):
    """Type for SEO score results"""
    score: int
    max_score: int
    percentage: float
    recommendations: List[str]

# Statistics types
class PostStats(Dict[str, Any]):
    """Type for post statistics"""
    total_posts: int
    published_posts: int
    draft_posts: int
    posts_by_category: Dict[Category, int]
    posts_by_year: Dict[int, int]
    posts_by_month: Dict[int, int]
    total_media_files: int
    average_content_length: float

class MediaStats(Dict[str, Any]):
    """Type for media statistics"""
    total_files: int
    total_size: int
    by_category: Dict[str, Dict[str, int]]
    by_type: Dict[str, Dict[str, int]]
    largest_file: Optional[MediaFileData]
    newest_file: Optional[MediaFileData]

class SystemStats(Dict[str, Any]):
    """Type for system statistics"""
    uptime: float
    memory_usage: float
    cpu_usage: float
    disk_usage: float
    active_connections: int
    error_count: int
    request_count: int

# Utility type functions
def is_post_data(data: Any) -> bool:
    """Check if data is valid PostData"""
    if not isinstance(data, dict):
        return False
    
    required_fields = ['post_id', 'timestamp', 'content']
    return all(field in data for field in required_fields)

def is_product_data(data: Any) -> bool:
    """Check if data is valid ProductData"""
    if not isinstance(data, dict):
        return False
    
    required_fields = ['id', 'name', 'description', 'price']
    return all(field in data for field in required_fields)

def is_media_file_data(data: Any) -> bool:
    """Check if data is valid MediaFileData"""
    if not isinstance(data, dict):
        return False
    
    required_fields = ['filename', 'file_path', 'file_size', 'file_type']
    return all(field in data for field in required_fields)

# Type conversion utilities
def to_post_data(data: Dict[str, Any]) -> PostData:
    """Convert dictionary to PostData"""
    return PostData(data)

def to_product_data(data: Dict[str, Any]) -> ProductData:
    """Convert dictionary to ProductData"""
    return ProductData(data)

def to_media_file_data(data: Dict[str, Any]) -> MediaFileData:
    """Convert dictionary to MediaFileData"""
    return MediaFileData(data)

# Generic utility functions
def safe_get(data: Dict[str, Any], key: str, default: T = None) -> Union[Any, T]:
    """Safely get value from dictionary with type hint"""
    return data.get(key, default)

def safe_cast(value: Any, target_type: type) -> Optional[T]:
    """Safely cast value to target type"""
    try:
        return target_type(value)
    except (ValueError, TypeError):
        return None

def ensure_list(value: Any) -> List[Any]:
    """Ensure value is a list"""
    if isinstance(value, list):
        return value
    elif value is None:
        return []
    else:
        return [value]

def ensure_dict(value: Any) -> Dict[str, Any]:
    """Ensure value is a dictionary"""
    if isinstance(value, dict):
        return value
    else:
        return {}

# Type checking decorators
def type_check(func: Callable) -> Callable:
    """Decorator to add runtime type checking"""
    def wrapper(*args, **kwargs):
        # This would implement runtime type checking
        # For now, just call the function
        return func(*args, **kwargs)
    return wrapper

def validate_types(**type_hints) -> Callable:
    """Decorator to validate function argument types"""
    def decorator(func: Callable) -> Callable:
        def wrapper(*args, **kwargs):
            # This would implement argument type validation
            # For now, just call the function
            return func(*args, **kwargs)
        return wrapper
    return decorator

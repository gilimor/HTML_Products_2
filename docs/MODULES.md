# Modules Documentation

## Overview

This document provides detailed documentation for all modules in the Limor Shaked Products System. Each module is designed to be self-contained with clear interfaces and responsibilities.

## Core Module

### `core.server`

The HTTP server module provides a robust web server with CORS support and Hebrew content handling.

#### Classes

##### `BlogHTTPRequestHandler`

Custom HTTP request handler that extends `http.server.SimpleHTTPRequestHandler`.

**Methods:**
- `do_GET()`: Handle GET requests
- `do_POST()`: Handle POST requests
- `end_headers()`: Add CORS headers
- `log_message()`: Custom logging

**Features:**
- CORS support for cross-origin requests
- Hebrew content encoding
- Custom error handling
- Request logging

##### `BlogServer`

Main server class that manages the HTTP server.

**Methods:**
- `start()`: Start the server
- `stop()`: Stop the server
- `is_running()`: Check if server is running
- `get_stats()`: Get server statistics

**Configuration:**
```python
server = BlogServer(
    host='localhost',
    port=8000,
    cors_enabled=True
)
```

### `core.database`

Database management module with connection pooling and query optimization.

#### Classes

##### `DatabaseManager`

Centralized database management with advanced features.

**Methods:**
- `insert_post(post_data)`: Insert a new post
- `get_post(post_id)`: Get post by ID
- `get_posts(limit, offset, category, published_only)`: Get posts with filtering
- `update_post(post_id, updates)`: Update post
- `delete_post(post_id)`: Delete post
- `get_posts_count()`: Get total post count
- `get_posts_by_category(category)`: Get posts by category
- `get_posts_by_year(year)`: Get posts by year
- `get_posts_by_month(year, month)`: Get posts by month
- `search_posts(query)`: Search posts
- `get_posts_stats()`: Get post statistics

**Features:**
- Connection pooling for better performance
- Query caching with TTL
- Transaction support
- Performance monitoring
- Error handling

**Configuration:**
```python
db = DatabaseManager(
    db_path='dist/blog/posts.db',
    config_manager=config
)
```

### `core.config`

Configuration management module for centralized settings.

#### Classes

##### `ConfigManager`

Manages application configuration from JSON files.

**Methods:**
- `get(key, default=None)`: Get configuration value
- `set(key, value)`: Set configuration value
- `load()`: Load configuration from file
- `save()`: Save configuration to file
- `reload()`: Reload configuration

**Configuration Files:**
- `config/development.json`: Development settings
- `config/production.json`: Production settings

**Example:**
```python
config = ConfigManager()
port = config.get('server.port', 8000)
db_path = config.get('database.path', 'posts.db')
```

## Blog Module

### `blog.facebook_importer`

Facebook data import module for converting Facebook posts to blog format.

#### Classes

##### `FacebookImporter`

Imports and processes Facebook post data.

**Methods:**
- `find_facebook_data_files()`: Find Facebook JSON files
- `import_posts_from_file(json_file)`: Import posts from single file
- `import_all_posts()`: Import all Facebook posts
- `extract_post_data(post_data, facebook_folder)`: Extract post data
- `decode_unicode_escape(text)`: Decode Unicode sequences
- `extract_media_paths(post_data, facebook_folder)`: Extract media files
- `copy_media_files(media_files, post_id)`: Copy media to blog directory
- `clean_content(content)`: Clean post content
- `extract_tags(content)`: Extract tags from content
- `determine_category(content, tags)`: Determine post category

**Features:**
- Unicode escape sequence decoding
- Media file handling
- Content cleaning and normalization
- Automatic categorization
- Tag extraction
- Error handling and logging

**Usage:**
```python
importer = FacebookImporter()
result = importer.import_all_posts()
print(f"Imported {result['imported']} posts")
```

### `blog.post_manager`

Post management module with CRUD operations and caching.

#### Classes

##### `PostManager`

Manages blog posts with advanced features.

**Methods:**
- `get_post(post_id)`: Get single post
- `get_posts(limit, offset, category, published_only)`: Get posts with filtering
- `create_post(post_data)`: Create new post
- `update_post(post_id, updates)`: Update post
- `delete_post(post_id)`: Delete post
- `publish_post(post_id)`: Publish post
- `unpublish_post(post_id)`: Unpublish post
- `get_posts_by_category(category)`: Get posts by category
- `get_posts_by_year(year)`: Get posts by year
- `search_posts(query)`: Search posts
- `get_posts_stats()`: Get post statistics

**Features:**
- In-memory caching with TTL
- Pagination support
- Search functionality
- Statistics generation
- Error handling

**Usage:**
```python
manager = PostManager()
posts = manager.get_posts(limit=10, category='טיפוח')
stats = manager.get_posts_stats()
```

### `blog.html_generator`

HTML generation module for creating blog pages.

#### Classes

##### `HTMLGenerator`

Generates HTML pages for the blog.

**Methods:**
- `generate_blog_index(page, posts_per_page)`: Generate main blog page
- `generate_post_page(post)`: Generate individual post page
- `generate_category_page(category, page, posts_per_page)`: Generate category page
- `generate_archive_page(year, month, page, posts_per_page)`: Generate archive page
- `generate_search_results(query, results, page, posts_per_page)`: Generate search results
- `generate_rss_feed()`: Generate RSS feed
- `generate_sitemap()`: Generate sitemap

**Features:**
- Responsive design
- Hebrew and English support
- SEO optimization
- Pagination
- Media integration
- Tag support

**Usage:**
```python
generator = HTMLGenerator()
html = generator.generate_blog_index(page=1)
generator.save_blog_index(html, page=1)
```

## Website Module

### `website.product_manager`

Product management module for e-commerce functionality.

#### Classes

##### `ProductManager`

Manages website products and product information.

**Methods:**
- `get_product(product_id)`: Get single product
- `get_all_products()`: Get all products
- `get_products_by_category(category)`: Get products by category
- `get_featured_products(limit)`: Get featured products
- `search_products(query)`: Search products
- `add_product(product_data)`: Add new product
- `update_product(product_id, updates)`: Update product
- `delete_product(product_id)`: Delete product
- `get_categories()`: Get all categories
- `get_products_stats()`: Get product statistics
- `export_products(file_path)`: Export products to JSON
- `import_products(file_path)`: Import products from JSON

**Features:**
- Product CRUD operations
- Category management
- Search functionality
- Statistics generation
- Import/Export support
- Error handling

**Usage:**
```python
manager = ProductManager()
products = manager.get_products_by_category('קוסמטיקה')
stats = manager.get_products_stats()
```

### `website.page_generator`

Page generation module for creating website pages.

#### Classes

##### `PageGenerator`

Generates HTML pages for the website.

**Methods:**
- `generate_home_page(language)`: Generate home page
- `generate_products_page(products, language)`: Generate products page
- `generate_about_page(language)`: Generate about page
- `save_home_page(language)`: Save home page to file

**Features:**
- Multilingual support (Hebrew/English)
- Responsive design
- SEO optimization
- Product integration
- Contact forms
- Social media integration

**Usage:**
```python
generator = PageGenerator()
he_html = generator.generate_home_page('he')
en_html = generator.generate_home_page('en')
```

### `website.seo_optimizer`

SEO optimization module for search engine optimization.

#### Classes

##### `SEOOptimizer`

Optimizes website content for search engines.

**Methods:**
- `optimize_title(title, max_length)`: Optimize page title
- `optimize_description(description, max_length)`: Optimize meta description
- `generate_meta_tags(page_data)`: Generate meta tags
- `generate_structured_data(page_data)`: Generate structured data
- `generate_sitemap(pages)`: Generate XML sitemap
- `generate_robots_txt(base_url)`: Generate robots.txt
- `analyze_keywords(text, min_length)`: Analyze keyword frequency
- `suggest_keywords(content, title, description)`: Suggest keywords
- `check_seo_score(page_data)`: Check SEO score

**Features:**
- Title and description optimization
- Meta tag generation
- Structured data (JSON-LD)
- Sitemap generation
- Keyword analysis
- SEO scoring
- Open Graph tags
- Twitter Card tags

**Usage:**
```python
optimizer = SEOOptimizer()
meta_tags = optimizer.generate_meta_tags({
    'title': 'Page Title',
    'description': 'Page description...',
    'keywords': ['keyword1', 'keyword2']
})
```

## Media Module

### `media.file_manager`

File management module for media files.

#### Classes

##### `FileManager`

Manages media files and file operations.

**Methods:**
- `upload_file(file_path, category, custom_name)`: Upload file
- `delete_file(file_path)`: Delete file
- `get_file_info(file_path)`: Get file information
- `list_files(category, file_type)`: List files with filtering
- `search_files(query)`: Search files by name
- `get_file_stats()`: Get file statistics
- `cleanup_temp_files()`: Clean up temporary files
- `backup_media(backup_path)`: Backup media directory
- `restore_media(backup_path)`: Restore from backup

**Features:**
- File upload with validation
- File categorization
- Search functionality
- Statistics generation
- Backup and restore
- Temporary file cleanup
- Error handling

**Usage:**
```python
manager = FileManager()
success, message, file_info = manager.upload_file(
    'image.jpg', 'images', 'my-image'
)
```

### `media.image_processor`

Image processing module using PIL.

#### Classes

##### `ImageProcessor`

Processes and manipulates images.

**Methods:**
- `resize_image(image_path, width, height, output_path)`: Resize image
- `compress_image(image_path, quality, output_path)`: Compress image
- `create_thumbnail(image_path, size, output_path)`: Create thumbnail
- `get_image_info(image_path)`: Get image information
- `batch_process_images(image_paths, operation, **kwargs)`: Process multiple images
- `optimize_image(image_path, max_width, max_height, quality)`: Optimize image

**Features:**
- Image resizing
- Compression with quality control
- Thumbnail generation
- Batch processing
- Image optimization
- Format support (JPEG, PNG, GIF)
- Error handling

**Usage:**
```python
processor = ImageProcessor()
success, message, output_path = processor.resize_image(
    'input.jpg', 800, 600
)
```

### `media.video_processor`

Video processing module using FFmpeg.

#### Classes

##### `VideoProcessor`

Processes and manipulates videos.

**Methods:**
- `get_video_info(video_path)`: Get video information
- `compress_video(video_path, output_path, quality)`: Compress video
- `resize_video(video_path, width, height, output_path)`: Resize video
- `create_thumbnail(video_path, time_offset, output_path)`: Create thumbnail
- `convert_format(video_path, output_format, output_path)`: Convert format
- `optimize_video(video_path, max_width, max_height, max_bitrate)`: Optimize video
- `batch_process_videos(video_paths, operation, **kwargs)`: Process multiple videos

**Features:**
- Video compression
- Resizing
- Thumbnail generation
- Format conversion
- Optimization
- Batch processing
- FFmpeg integration
- Error handling

**Usage:**
```python
processor = VideoProcessor()
success, message, output_path = processor.compress_video(
    'input.mp4', quality='medium'
)
```

## Utils Module

### `utils.logger`

Advanced logging system with multiple levels and handlers.

#### Classes

##### `Logger`

Centralized logging system.

**Methods:**
- `debug(message)`: Log debug message
- `info(message)`: Log info message
- `warning(message)`: Log warning message
- `error(message)`: Log error message
- `critical(message)`: Log critical message

**Features:**
- Multiple log levels
- File and console output
- Timestamp formatting
- Module-specific logging
- Error tracking

**Usage:**
```python
logger = Logger.get_logger(__name__)
logger.info("Application started")
```

### `utils.validators`

Data validation module with comprehensive validation functions.

#### Classes

##### `Validators`

Collection of validation utility functions.

**Methods:**
- `is_valid_email(email)`: Validate email address
- `is_valid_url(url)`: Validate URL
- `is_valid_hebrew_text(text)`: Validate Hebrew text
- `is_valid_post_id(post_id)`: Validate post ID
- `is_valid_timestamp(timestamp)`: Validate timestamp
- `is_valid_file_path(file_path)`: Validate file path
- `is_valid_tag(tag)`: Validate tag
- `is_valid_category(category)`: Validate category
- `validate_post_data(post_data)`: Validate complete post data
- `validate_config_data(config_data)`: Validate configuration data

**Features:**
- Email validation
- URL validation
- Hebrew text validation
- File path validation
- Data structure validation
- Error reporting

**Usage:**
```python
validator = Validators()
is_valid = validator.is_valid_email('test@example.com')
```

### `utils.helpers`

Common utility functions and helpers.

#### Classes

##### `Helpers`

Collection of helper utility functions.

**Methods:**
- `ensure_directory(path)`: Ensure directory exists
- `safe_json_load(file_path, default)`: Safely load JSON file
- `safe_json_save(data, file_path, indent)`: Safely save JSON file
- `format_file_size(size_bytes)`: Format file size
- `get_file_extension(file_path)`: Get file extension
- `clean_filename(filename)`: Clean filename
- `get_file_hash(file_path)`: Get file hash
- `is_image_file(file_path)`: Check if file is image
- `is_video_file(file_path)`: Check if file is video
- `truncate_text(text, max_length)`: Truncate text
- `format_datetime(dt, format_str)`: Format datetime
- `timestamp_to_datetime(timestamp)`: Convert timestamp to datetime

**Features:**
- File operations
- Data formatting
- Text manipulation
- Date/time handling
- File type detection
- Error handling

**Usage:**
```python
helpers = Helpers()
file_size = helpers.format_file_size(1024000)  # "1.0 MB"
```

### `utils.exceptions`

Custom exception classes and error handling utilities.

#### Classes

##### `LimorShakedError`

Base exception class for the system.

##### `ValidationError`

Data validation errors.

##### `DatabaseError`

Database operation errors.

##### `FileOperationError`

File operation errors.

##### `MediaProcessingError`

Media processing errors.

##### `NetworkError`

Network operation errors.

##### `ErrorHandler`

Centralized error handling utility.

**Methods:**
- `handle_exception(exception, context)`: Handle any exception
- `log_error(exception, logger, context)`: Log exception

**Features:**
- Custom exception types
- Structured error information
- Error logging
- Context information
- Error recovery

**Usage:**
```python
from utils.exceptions import ValidationError, ErrorHandler

try:
    # Your code here
    pass
except ValidationError as e:
    ErrorHandler.log_error(e, logger, "validation context")
```

### `utils.types`

Advanced type definitions and type checking utilities.

#### Classes

##### `Result[T]`

Generic result container for operations that can succeed or fail.

**Methods:**
- `success(data)`: Create successful result
- `failure(error)`: Create failed result
- `is_success()`: Check if successful
- `is_failure()`: Check if failed

##### `PaginatedResult[T]`

Generic paginated result container.

**Methods:**
- `has_next()`: Check if there's a next page
- `has_prev()`: Check if there's a previous page
- `next_page()`: Get next page number
- `prev_page()`: Get previous page number

**Features:**
- Type aliases for common types
- Generic containers
- Protocol definitions
- Type checking utilities
- Type conversion functions

**Usage:**
```python
from utils.types import PostData, Result, is_post_data

result = Result.success(PostData(post_data))
if result.is_success():
    post = result.data
```

### `utils.performance`

Performance monitoring and optimization utilities.

#### Classes

##### `PerformanceMonitor`

Performance monitoring and profiling utilities.

**Methods:**
- `start_timer(name)`: Start performance timer
- `end_timer(name)`: End performance timer
- `timer(name)`: Context manager for timing
- `get_metrics(name)`: Get performance metrics
- `get_average_time(name)`: Get average time
- `get_total_time(name)`: Get total time
- `clear_metrics(name)`: Clear metrics
- `get_slowest_operations(limit)`: Get slowest operations

##### `Cache`

Simple in-memory cache with TTL support.

**Methods:**
- `get(key)`: Get value from cache
- `set(key, value, ttl)`: Set value in cache
- `clear()`: Clear all cache entries
- `size()`: Get cache size

##### `ConnectionPool`

Simple connection pool for database connections.

**Methods:**
- `get_connection()`: Get connection from pool
- `return_connection(conn)`: Return connection to pool
- `close_all()`: Close all connections

**Features:**
- Performance monitoring
- Caching system
- Connection pooling
- Batch processing
- Rate limiting
- Memory profiling
- Query optimization

**Usage:**
```python
from utils.performance import time_function, cached, performance_monitor

@time_function("my_function")
@cached(ttl=3600)
def my_function():
    # Your code here
    pass

with performance_monitor.timer("operation"):
    # Your code here
    pass
```

## Module Dependencies

### Core Dependencies
- `core.server` → `core.config`, `utils.logger`
- `core.database` → `core.config`, `utils.logger`, `utils.performance`
- `core.config` → `utils.logger`

### Blog Dependencies
- `blog.facebook_importer` → `core.database`, `core.config`, `utils.logger`, `utils.validators`
- `blog.post_manager` → `core.database`, `core.config`, `utils.logger`, `utils.validators`
- `blog.html_generator` → `core.config`, `utils.logger`, `utils.helpers`

### Website Dependencies
- `website.product_manager` → `core.config`, `utils.logger`, `utils.validators`, `utils.helpers`
- `website.page_generator` → `core.config`, `utils.logger`, `utils.helpers`
- `website.seo_optimizer` → `core.config`, `utils.logger`, `utils.helpers`

### Media Dependencies
- `media.file_manager` → `core.config`, `utils.logger`, `utils.helpers`
- `media.image_processor` → `core.config`, `utils.logger`, `utils.helpers`
- `media.video_processor` → `core.config`, `utils.logger`, `utils.helpers`

### Utils Dependencies
- `utils.logger` → (no dependencies)
- `utils.validators` → `utils.logger`, `utils.exceptions`, `utils.types`
- `utils.helpers` → `utils.logger`
- `utils.exceptions` → (no dependencies)
- `utils.types` → (no dependencies)
- `utils.performance` → `utils.logger`

## Best Practices

### Module Design
1. **Single Responsibility**: Each module has a clear, single purpose
2. **Loose Coupling**: Modules depend on interfaces, not implementations
3. **High Cohesion**: Related functionality is grouped together
4. **Clear Interfaces**: Public methods are well-defined and documented

### Error Handling
1. **Use Custom Exceptions**: Use specific exception types for different error conditions
2. **Log Errors**: Always log errors with context information
3. **Graceful Degradation**: Handle errors gracefully without crashing
4. **Error Recovery**: Implement retry mechanisms where appropriate

### Performance
1. **Use Caching**: Cache expensive operations and database queries
2. **Batch Operations**: Process multiple items together when possible
3. **Connection Pooling**: Use connection pools for database operations
4. **Monitor Performance**: Use performance monitoring tools

### Testing
1. **Unit Tests**: Write unit tests for each module
2. **Integration Tests**: Test module interactions
3. **Mock Dependencies**: Mock external dependencies in tests
4. **Test Coverage**: Aim for high test coverage

### Documentation
1. **Docstrings**: Document all public methods and classes
2. **Type Hints**: Use type hints for better code clarity
3. **Examples**: Provide usage examples in documentation
4. **API Documentation**: Document all public APIs

## Troubleshooting

### Common Issues

#### Import Errors
- Check that all dependencies are installed
- Verify Python path configuration
- Ensure all `__init__.py` files are present

#### Database Errors
- Check database file permissions
- Verify database schema is up to date
- Check connection pool configuration

#### Media Processing Errors
- Ensure FFmpeg is installed for video processing
- Check PIL/Pillow installation for image processing
- Verify file permissions and paths

#### Performance Issues
- Enable performance monitoring
- Check cache configuration
- Monitor database query performance
- Review connection pool settings

### Debug Mode

Enable debug mode for detailed logging:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Performance Profiling

Use the built-in performance monitoring:

```python
from utils.performance import performance_monitor, log_performance_summary

# Your code here

# Log performance summary
log_performance_summary()
```

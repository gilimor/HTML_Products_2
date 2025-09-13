# Limor Shaked Products System

## Overview

The Limor Shaked Products System is a comprehensive web application for managing a cosmetics blog and e-commerce website. The system is built with a modular architecture that supports both Hebrew and English content, advanced media processing, and SEO optimization.

## Architecture

### Modular Structure

```
src/
├── core/           # Core system functionality
│   ├── server.py   # HTTP server with CORS support
│   ├── database.py # Database management with connection pooling
│   └── config.py   # Configuration management
├── blog/           # Blog management and Facebook integration
│   ├── facebook_importer.py  # Import Facebook posts
│   ├── post_manager.py       # CRUD operations for posts
│   └── html_generator.py     # Generate HTML pages
├── website/        # Website and product management
│   ├── product_manager.py    # Manage products
│   ├── page_generator.py     # Generate website pages
│   └── seo_optimizer.py      # SEO optimization
├── media/          # Media file management and processing
│   ├── file_manager.py       # File operations
│   ├── image_processor.py    # Image processing (PIL)
│   └── video_processor.py    # Video processing (FFmpeg)
└── utils/          # Utility functions and helpers
    ├── logger.py      # Advanced logging system
    ├── validators.py  # Data validation
    ├── helpers.py     # Common utilities
    ├── exceptions.py  # Custom exceptions
    ├── types.py       # Type definitions
    └── performance.py # Performance monitoring
```

## Features

### Core Features
- **Multilingual Support**: Full Hebrew and English support
- **Database Management**: SQLite with connection pooling
- **Configuration Management**: JSON-based configuration
- **Advanced Logging**: Structured logging with multiple levels
- **Error Handling**: Comprehensive error management

### Advanced Performance Systems (Phase 5)
- **Advanced Caching**: Multi-backend caching system (Memory, Disk, Hybrid)
- **Real-time Monitoring**: Comprehensive system and application monitoring
- **Performance Optimization**: Advanced optimization tools and analysis
- **Code Quality Analysis**: Automated code quality and security scanning
- **Memory Management**: Advanced memory optimization and monitoring
- **Performance Benchmarking**: Comprehensive performance testing suite
- **Security Scanning**: Automated security vulnerability detection
- **Alert System**: Real-time alerting with customizable rules

### Blog Features
- **Facebook Integration**: Import posts from Facebook data
- **Post Management**: Full CRUD operations
- **HTML Generation**: Dynamic HTML page generation
- **Media Support**: Image and video handling
- **Categorization**: Automatic post categorization
- **Tagging System**: Flexible tagging system

### Website Features
- **Product Management**: E-commerce product catalog
- **Page Generation**: Dynamic page creation
- **SEO Optimization**: Advanced SEO features
- **Responsive Design**: Mobile-friendly layouts
- **Search Functionality**: Product and content search

### Media Features
- **File Management**: Organized media file handling
- **Image Processing**: Resize, compress, and optimize images
- **Video Processing**: Convert and optimize videos
- **Batch Processing**: Process multiple files efficiently
- **Format Support**: Multiple image and video formats

### Performance Features
- **Advanced Caching System**: Multi-backend caching (Memory, Disk, Hybrid) with LRU/LFU eviction
- **Real-time Monitoring**: Comprehensive system and application monitoring with alerting
- **Performance Optimization**: Advanced optimization tools and analysis
- **Connection Pooling**: Database connection optimization
- **Batch Processing**: Efficient bulk operations
- **Rate Limiting**: API call throttling
- **Performance Monitoring**: Real-time performance metrics
- **Code Quality Analysis**: Automated code quality and security scanning
- **Memory Management**: Advanced memory optimization and monitoring

## Installation

### Prerequisites
- Python 3.8+
- SQLite 3
- FFmpeg (for video processing)
- PIL/Pillow (for image processing)

### Setup
1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Configure the system:
   ```bash
   cp config/development.json config/production.json
   # Edit production.json with your settings
   ```
4. Run the application:
   ```bash
   python start_blog_server.py
   ```

## Configuration

### Database Configuration
```json
{
  "database": {
    "path": "dist/blog/posts.db",
    "max_connections": 10
  }
}
```

### Server Configuration
```json
{
  "server": {
    "host": "localhost",
    "port": 8000,
    "cors_enabled": true
  }
}
```

### Media Configuration
```json
{
  "media": {
    "max_file_size": 52428800,
    "allowed_formats": ["jpg", "jpeg", "png", "gif", "mp4", "webm"],
    "compression_enabled": true
  }
}
```

## API Reference

### Blog API

#### Get Posts
```http
GET /api/posts?limit=20&offset=0&category=טיפוח
```

#### Get Post by ID
```http
GET /api/posts/{post_id}
```

#### Create Post
```http
POST /api/posts
Content-Type: application/json

{
  "title": "Post Title",
  "content": "Post content...",
  "category": "טיפוח",
  "tags": ["tag1", "tag2"]
}
```

#### Update Post
```http
PUT /api/posts/{post_id}
Content-Type: application/json

{
  "title": "Updated Title",
  "content": "Updated content..."
}
```

#### Delete Post
```http
DELETE /api/posts/{post_id}
```

### Website API

#### Get Products
```http
GET /api/products?limit=20&offset=0&category=קוסמטיקה
```

#### Get Product by ID
```http
GET /api/products/{product_id}
```

#### Create Product
```http
POST /api/products
Content-Type: application/json

{
  "name": "Product Name",
  "description": "Product description...",
  "price": 99.90,
  "category": "קוסמטיקה",
  "featured": true
}
```

### Media API

#### Upload File
```http
POST /api/media/upload
Content-Type: multipart/form-data

file: [file data]
category: images
```

#### Get Media Files
```http
GET /api/media?category=images&type=jpg
```

#### Process Media
```http
POST /api/media/process
Content-Type: application/json

{
  "file_path": "path/to/file.jpg",
  "operation": "resize",
  "width": 800,
  "height": 600
}
```

## Usage Examples

### Import Facebook Posts
```python
from src.blog.facebook_importer import FacebookImporter

importer = FacebookImporter()
result = importer.import_all_posts()
print(f"Imported {result['imported']} posts")
```

### Generate Blog HTML
```python
from src.blog.html_generator import HTMLGenerator

generator = HTMLGenerator()
html = generator.generate_blog_index(page=1)
```

### Process Images
```python
from src.media.image_processor import ImageProcessor

processor = ImageProcessor()
success, message, output_path = processor.resize_image(
    "input.jpg", 800, 600
)
```

### Optimize SEO
```python
from src.website.seo_optimizer import SEOOptimizer

optimizer = SEOOptimizer()
meta_tags = optimizer.generate_meta_tags({
    'title': 'Page Title',
    'description': 'Page description...',
    'keywords': ['keyword1', 'keyword2']
})
```

## Advanced Performance Systems

### Advanced Caching System
```python
from src.utils.advanced_cache import get_cache, CacheConfig, CacheBackend, EvictionPolicy

# Configure advanced cache
config = CacheConfig(
    backend=CacheBackend.HYBRID,
    max_size=10000,
    max_memory_mb=500,
    ttl_seconds=3600,
    eviction_policy=EvictionPolicy.LRU
)

cache = get_cache(config)

# Use cache
cache.set("key", "value", ttl=1800)
value = cache.get("key")

# Get metrics
metrics = cache.get_metrics()
print(f"Hit rate: {metrics['hit_rate']:.2%}")
```

### Real-time Monitoring
```python
from src.utils.monitoring import start_monitoring, get_monitoring, record_metric

# Start monitoring
start_monitoring()

# Record custom metrics
record_metric("custom.metric", 42.0, tags={"component": "api"})

# Get monitoring components
monitoring = get_monitoring()
collector = monitoring['collector']
alert_manager = monitoring['alert_manager']

# Add alert rule
from src.utils.monitoring import AlertRule
rule = AlertRule(
    name="high_cpu",
    metric_name="system.cpu.percent",
    condition=">",
    threshold=80.0,
    message="High CPU usage detected"
)
alert_manager.add_rule(rule)
```

### Performance Optimization
```python
# Run comprehensive optimization
python scripts/advanced_optimization.py --config config/optimization.json

# Run performance benchmark
python scripts/advanced_benchmark.py --iterations 10000

# Monitor performance in real-time
python scripts/performance_monitor.py --verbose

# Analyze code quality
python scripts/advanced_code_quality.py --output quality_report.md

# Security scan
python scripts/advanced_security_scan.py --output security_report.md
```

### Performance Monitoring
```python
from src.utils.performance import performance_monitor

# Monitor a function
@performance_monitor.timer("my_function")
def my_function():
    # Your code here
    pass

# Get performance stats
stats = performance_monitor.get_metrics()
print(f"Average time: {performance_monitor.get_average_time('my_function')}")
```

### Caching
```python
from src.utils.performance import cached

@cached(ttl=3600)  # Cache for 1 hour
def expensive_operation():
    # Your expensive operation here
    return result
```

## Error Handling

### Custom Exceptions
```python
from src.utils.exceptions import ValidationError, DatabaseError

try:
    # Your code here
    pass
except ValidationError as e:
    print(f"Validation error: {e.message}")
    print(f"Field: {e.field}")
except DatabaseError as e:
    print(f"Database error: {e.message}")
```

### Error Handling Utilities
```python
from src.utils.exceptions import ErrorHandler, safe_execute

# Safe execution
result, error = safe_execute(my_function, arg1, arg2)
if error:
    print(f"Error: {error['message']}")

# Error handling
ErrorHandler.log_error(exception, logger, "context")
```

## Testing

### Run All Tests
```bash
# Basic module tests
python scripts/test_new_structure.py
python scripts/test_blog_module.py
python scripts/test_website_module.py
python scripts/test_media_module.py

# Advanced systems tests
python scripts/test_advanced_systems.py --test all --verbose
```

### Advanced Testing
```bash
# Test specific systems
python scripts/test_advanced_systems.py --test cache
python scripts/test_advanced_systems.py --test monitoring
python scripts/test_advanced_systems.py --test performance

# Run benchmarks
python scripts/advanced_benchmark.py --iterations 10000

# Performance analysis
python scripts/advanced_performance_analysis.py --output performance_report.md

# Code quality analysis
python scripts/advanced_code_quality.py --output quality_report.md

# Security scan
python scripts/advanced_security_scan.py --output security_report.md
```

### Test Individual Modules
```bash
# Test blog module
python -m src.blog.facebook_importer

# Test website module
python -m src.website.seo_optimizer

# Test media module
python -m src.media.image_processor

# Test advanced systems
python scripts/test_advanced_systems.py --test cache --verbose
```

## Development

### Code Style
- Follow PEP 8 guidelines
- Use type hints for all functions
- Document all public functions
- Write comprehensive tests

### Adding New Features
1. Create feature branch
2. Implement feature with tests
3. Update documentation
4. Run all tests
5. Submit pull request

### Performance Considerations
- Use caching for expensive operations
- Implement batch processing for bulk operations
- Monitor performance metrics
- Optimize database queries

## Deployment

### Production Setup
1. Configure production settings
2. Set up reverse proxy (nginx)
3. Configure SSL certificates
4. Set up monitoring
5. Deploy with CI/CD pipeline

### Environment Variables
```bash
export FLASK_ENV=production
export DATABASE_URL=sqlite:///production.db
export LOG_LEVEL=INFO
```

## Contributing

1. Fork the repository
2. Create feature branch
3. Make changes
4. Add tests
5. Submit pull request

## License

This project is licensed under the MIT License.

## Support

For support and questions:
- Create an issue on GitHub
- Contact the development team
- Check the documentation

## Changelog

### Version 2.0.0
- Complete modular architecture refactoring
- Advanced performance optimizations
- Comprehensive error handling
- Type safety improvements
- Enhanced documentation

### Version 1.0.0
- Initial release
- Basic blog functionality
- Facebook integration
- Media processing

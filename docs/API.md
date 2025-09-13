# API Documentation

## Overview

The Limor Shaked Products System provides a comprehensive REST API for managing blog posts, products, and media files. The API supports both Hebrew and English content and provides advanced features like SEO optimization and media processing.

## Base URL

```
http://localhost:8000/api
```

## Authentication

Currently, the API does not require authentication. In production, implement proper authentication mechanisms.

## Response Format

All API responses follow this format:

```json
{
  "success": true,
  "data": { ... },
  "error": null,
  "status_code": 200,
  "timestamp": "2025-09-13T15:00:00Z"
}
```

## Error Handling

### Error Response Format

```json
{
  "success": false,
  "data": null,
  "error": "Error message",
  "status_code": 400,
  "timestamp": "2025-09-13T15:00:00Z"
}
```

### HTTP Status Codes

- `200` - Success
- `201` - Created
- `400` - Bad Request
- `404` - Not Found
- `500` - Internal Server Error

## Blog API

### Get Posts

Retrieve a list of blog posts with pagination and filtering.

```http
GET /api/posts
```

#### Query Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `limit` | integer | 20 | Number of posts to return |
| `offset` | integer | 0 | Number of posts to skip |
| `category` | string | null | Filter by category |
| `published_only` | boolean | false | Only published posts |
| `year` | integer | null | Filter by year |
| `month` | integer | null | Filter by month |

#### Example Request

```http
GET /api/posts?limit=10&offset=0&category=טיפוח&published_only=true
```

#### Example Response

```json
{
  "success": true,
  "data": {
    "posts": [
      {
        "post_id": "1234567890",
        "title": "טיפים לעור בריא",
        "content": "תוכן הפוסט...",
        "category": "טיפוח",
        "tags": ["עור", "טיפוח", "יופי"],
        "media_files": ["media/image1.jpg"],
        "published_on_site": true,
        "timestamp": 1234567890,
        "year": 2025,
        "month": 9,
        "day": 13
      }
    ],
    "total": 100,
    "page": 1,
    "per_page": 10
  },
  "error": null,
  "status_code": 200,
  "timestamp": "2025-09-13T15:00:00Z"
}
```

### Get Post by ID

Retrieve a specific blog post by its ID.

```http
GET /api/posts/{post_id}
```

#### Path Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `post_id` | string | Unique post identifier |

#### Example Request

```http
GET /api/posts/1234567890
```

#### Example Response

```json
{
  "success": true,
  "data": {
    "post_id": "1234567890",
    "title": "טיפים לעור בריא",
    "content": "תוכן הפוסט המלא...",
    "category": "טיפוח",
    "tags": ["עור", "טיפוח", "יופי"],
    "media_files": ["media/image1.jpg", "media/image2.jpg"],
    "published_on_site": true,
    "timestamp": 1234567890,
    "year": 2025,
    "month": 9,
    "day": 13
  },
  "error": null,
  "status_code": 200,
  "timestamp": "2025-09-13T15:00:00Z"
}
```

### Create Post

Create a new blog post.

```http
POST /api/posts
Content-Type: application/json
```

#### Request Body

```json
{
  "title": "כותרת הפוסט",
  "content": "תוכן הפוסט...",
  "category": "טיפוח",
  "tags": ["עור", "טיפוח", "יופי"],
  "media_files": ["media/image1.jpg"],
  "published_on_site": true
}
```

#### Example Response

```json
{
  "success": true,
  "data": {
    "post_id": "1234567890",
    "message": "Post created successfully"
  },
  "error": null,
  "status_code": 201,
  "timestamp": "2025-09-13T15:00:00Z"
}
```

### Update Post

Update an existing blog post.

```http
PUT /api/posts/{post_id}
Content-Type: application/json
```

#### Path Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `post_id` | string | Unique post identifier |

#### Request Body

```json
{
  "title": "כותרת מעודכנת",
  "content": "תוכן מעודכן...",
  "category": "מוצרים",
  "tags": ["מוצר", "קוסמטיקה"]
}
```

#### Example Response

```json
{
  "success": true,
  "data": {
    "post_id": "1234567890",
    "message": "Post updated successfully"
  },
  "error": null,
  "status_code": 200,
  "timestamp": "2025-09-13T15:00:00Z"
}
```

### Delete Post

Delete a blog post.

```http
DELETE /api/posts/{post_id}
```

#### Path Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `post_id` | string | Unique post identifier |

#### Example Response

```json
{
  "success": true,
  "data": {
    "message": "Post deleted successfully"
  },
  "error": null,
  "status_code": 200,
  "timestamp": "2025-09-13T15:00:00Z"
}
```

## Website API

### Get Products

Retrieve a list of products with pagination and filtering.

```http
GET /api/products
```

#### Query Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `limit` | integer | 20 | Number of products to return |
| `offset` | integer | 0 | Number of products to skip |
| `category` | string | null | Filter by category |
| `featured` | boolean | null | Filter by featured status |
| `search` | string | null | Search in name and description |

#### Example Request

```http
GET /api/products?limit=10&category=קוסמטיקה&featured=true
```

#### Example Response

```json
{
  "success": true,
  "data": {
    "products": [
      {
        "id": "product-123",
        "name": "קרם לחות מתקדם",
        "description": "קרם לחות מתקדם לעור הפנים",
        "price": 89.90,
        "category": "קוסמטיקה",
        "featured": true,
        "created_at": "2025-09-13T15:00:00Z",
        "updated_at": "2025-09-13T15:00:00Z"
      }
    ],
    "total": 50,
    "page": 1,
    "per_page": 10
  },
  "error": null,
  "status_code": 200,
  "timestamp": "2025-09-13T15:00:00Z"
}
```

### Get Product by ID

Retrieve a specific product by its ID.

```http
GET /api/products/{product_id}
```

#### Path Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `product_id` | string | Unique product identifier |

#### Example Request

```http
GET /api/products/product-123
```

#### Example Response

```json
{
  "success": true,
  "data": {
    "id": "product-123",
    "name": "קרם לחות מתקדם",
    "description": "קרם לחות מתקדם לעור הפנים",
    "price": 89.90,
    "category": "קוסמטיקה",
    "featured": true,
    "created_at": "2025-09-13T15:00:00Z",
    "updated_at": "2025-09-13T15:00:00Z"
  },
  "error": null,
  "status_code": 200,
  "timestamp": "2025-09-13T15:00:00Z"
}
```

### Create Product

Create a new product.

```http
POST /api/products
Content-Type: application/json
```

#### Request Body

```json
{
  "name": "שם המוצר",
  "description": "תיאור המוצר...",
  "price": 99.90,
  "category": "קוסמטיקה",
  "featured": true
}
```

#### Example Response

```json
{
  "success": true,
  "data": {
    "id": "product-123",
    "message": "Product created successfully"
  },
  "error": null,
  "status_code": 201,
  "timestamp": "2025-09-13T15:00:00Z"
}
```

### Update Product

Update an existing product.

```http
PUT /api/products/{product_id}
Content-Type: application/json
```

#### Path Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `product_id` | string | Unique product identifier |

#### Request Body

```json
{
  "name": "שם מעודכן",
  "description": "תיאור מעודכן...",
  "price": 109.90,
  "category": "מוצרים"
}
```

#### Example Response

```json
{
  "success": true,
  "data": {
    "id": "product-123",
    "message": "Product updated successfully"
  },
  "error": null,
  "status_code": 200,
  "timestamp": "2025-09-13T15:00:00Z"
}
```

### Delete Product

Delete a product.

```http
DELETE /api/products/{product_id}
```

#### Path Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `product_id` | string | Unique product identifier |

#### Example Response

```json
{
  "success": true,
  "data": {
    "message": "Product deleted successfully"
  },
  "error": null,
  "status_code": 200,
  "timestamp": "2025-09-13T15:00:00Z"
}
```

## Media API

### Upload File

Upload a media file.

```http
POST /api/media/upload
Content-Type: multipart/form-data
```

#### Form Data

| Field | Type | Description |
|-------|------|-------------|
| `file` | file | File to upload |
| `category` | string | File category (images, videos, documents) |
| `custom_name` | string | Custom filename (optional) |

#### Example Request

```http
POST /api/media/upload
Content-Type: multipart/form-data

file: [file data]
category: images
custom_name: my-image
```

#### Example Response

```json
{
  "success": true,
  "data": {
    "filename": "my-image.jpg",
    "file_path": "media/images/my-image.jpg",
    "file_size": 1024000,
    "file_type": "jpg",
    "category": "images",
    "uploaded_at": "2025-09-13T15:00:00Z",
    "file_hash": "abc123def456"
  },
  "error": null,
  "status_code": 201,
  "timestamp": "2025-09-13T15:00:00Z"
}
```

### Get Media Files

Retrieve a list of media files with filtering.

```http
GET /api/media
```

#### Query Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `category` | string | null | Filter by category |
| `file_type` | string | null | Filter by file type |
| `search` | string | null | Search in filename |

#### Example Request

```http
GET /api/media?category=images&file_type=jpg
```

#### Example Response

```json
{
  "success": true,
  "data": {
    "files": [
      {
        "filename": "image1.jpg",
        "file_path": "media/images/image1.jpg",
        "file_size": 1024000,
        "file_type": "jpg",
        "created_at": "2025-09-13T15:00:00Z",
        "modified_at": "2025-09-13T15:00:00Z",
        "file_hash": "abc123def456"
      }
    ],
    "total": 25
  },
  "error": null,
  "status_code": 200,
  "timestamp": "2025-09-13T15:00:00Z"
}
```

### Process Media

Process a media file (resize, compress, etc.).

```http
POST /api/media/process
Content-Type: application/json
```

#### Request Body

```json
{
  "file_path": "media/images/image1.jpg",
  "operation": "resize",
  "width": 800,
  "height": 600,
  "quality": 85
}
```

#### Supported Operations

| Operation | Description | Parameters |
|-----------|-------------|------------|
| `resize` | Resize image | `width`, `height` |
| `compress` | Compress image | `quality` |
| `thumbnail` | Create thumbnail | `size` |
| `optimize` | Optimize image | `max_width`, `max_height`, `quality` |

#### Example Response

```json
{
  "success": true,
  "data": {
    "input_path": "media/images/image1.jpg",
    "output_path": "media/processed/resized_image1.jpg",
    "message": "Image resized successfully",
    "processing_time": 0.5,
    "file_size_before": 1024000,
    "file_size_after": 512000,
    "compression_ratio": 0.5
  },
  "error": null,
  "status_code": 200,
  "timestamp": "2025-09-13T15:00:00Z"
}
```

### Delete Media File

Delete a media file.

```http
DELETE /api/media/{file_path}
```

#### Path Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `file_path` | string | Path to file to delete |

#### Example Request

```http
DELETE /api/media/media/images/image1.jpg
```

#### Example Response

```json
{
  "success": true,
  "data": {
    "message": "File deleted successfully"
  },
  "error": null,
  "status_code": 200,
  "timestamp": "2025-09-13T15:00:00Z"
}
```

## SEO API

### Generate Meta Tags

Generate optimized meta tags for a page.

```http
POST /api/seo/meta-tags
Content-Type: application/json
```

#### Request Body

```json
{
  "title": "כותרת הדף",
  "description": "תיאור הדף...",
  "keywords": ["מילת מפתח 1", "מילת מפתח 2"],
  "language": "he"
}
```

#### Example Response

```json
{
  "success": true,
  "data": {
    "title": "כותרת הדף",
    "description": "תיאור הדף...",
    "keywords": "מילת מפתח 1, מילת מפתח 2",
    "language": "he",
    "robots": "index, follow",
    "viewport": "width=device-width, initial-scale=1.0",
    "charset": "UTF-8",
    "og:title": "כותרת הדף",
    "og:description": "תיאור הדף...",
    "og:type": "website",
    "og:locale": "he_IL",
    "twitter:card": "summary_large_image",
    "twitter:title": "כותרת הדף",
    "twitter:description": "תיאור הדף..."
  },
  "error": null,
  "status_code": 200,
  "timestamp": "2025-09-13T15:00:00Z"
}
```

### Check SEO Score

Check SEO score for a page.

```http
POST /api/seo/score
Content-Type: application/json
```

#### Request Body

```json
{
  "title": "כותרת הדף",
  "description": "תיאור הדף...",
  "keywords": ["מילת מפתח 1", "מילת מפתח 2"],
  "content": "תוכן הדף..."
}
```

#### Example Response

```json
{
  "success": true,
  "data": {
    "score": 85,
    "max_score": 100,
    "percentage": 85.0,
    "recommendations": [
      "Add more internal links",
      "Include more images"
    ]
  },
  "error": null,
  "status_code": 200,
  "timestamp": "2025-09-13T15:00:00Z"
}
```

## Statistics API

### Get Blog Statistics

Get blog statistics and metrics.

```http
GET /api/stats/blog
```

#### Example Response

```json
{
  "success": true,
  "data": {
    "total_posts": 100,
    "published_posts": 85,
    "draft_posts": 15,
    "posts_by_category": {
      "טיפוח": 30,
      "מוצרים": 25,
      "טיפים": 20,
      "חיים": 15
    },
    "posts_by_year": {
      "2025": 50,
      "2024": 30,
      "2023": 20
    },
    "total_media_files": 200,
    "average_content_length": 500
  },
  "error": null,
  "status_code": 200,
  "timestamp": "2025-09-13T15:00:00Z"
}
```

### Get Media Statistics

Get media statistics and metrics.

```http
GET /api/stats/media
```

#### Example Response

```json
{
  "success": true,
  "data": {
    "total_files": 200,
    "total_size": 1048576000,
    "by_category": {
      "images": {
        "count": 150,
        "size": 524288000
      },
      "videos": {
        "count": 30,
        "size": 314572800
      },
      "documents": {
        "count": 20,
        "size": 209715200
      }
    },
    "by_type": {
      "jpg": {
        "count": 100,
        "size": 262144000
      },
      "png": {
        "count": 50,
        "size": 262144000
      }
    }
  },
  "error": null,
  "status_code": 200,
  "timestamp": "2025-09-13T15:00:00Z"
}
```

## Rate Limiting

The API implements rate limiting to prevent abuse. The default limits are:

- 100 requests per minute per IP
- 1000 requests per hour per IP

When rate limits are exceeded, the API returns a `429 Too Many Requests` status code.

## Caching

The API uses caching to improve performance:

- Blog posts are cached for 5 minutes
- Product lists are cached for 1 minute
- Media file information is cached for 10 minutes

Cache can be bypassed by adding `?cache=false` to the request URL.

## Error Codes

| Code | Description |
|------|-------------|
| `VALIDATION_ERROR` | Data validation failed |
| `FILE_OPERATION_ERROR` | File operation failed |
| `MEDIA_PROCESSING_ERROR` | Media processing failed |
| `DATABASE_ERROR` | Database operation failed |
| `NETWORK_ERROR` | Network operation failed |
| `RATE_LIMIT_ERROR` | Rate limit exceeded |
| `UNKNOWN_ERROR` | Unknown error occurred |

## SDK Examples

### Python SDK

```python
import requests

# Get posts
response = requests.get('http://localhost:8000/api/posts')
posts = response.json()['data']['posts']

# Create post
new_post = {
    'title': 'New Post',
    'content': 'Post content...',
    'category': 'טיפוח'
}
response = requests.post('http://localhost:8000/api/posts', json=new_post)

# Upload file
with open('image.jpg', 'rb') as f:
    files = {'file': f}
    data = {'category': 'images'}
    response = requests.post('http://localhost:8000/api/media/upload', 
                           files=files, data=data)
```

### JavaScript SDK

```javascript
// Get posts
fetch('http://localhost:8000/api/posts')
  .then(response => response.json())
  .then(data => console.log(data.data.posts));

// Create post
const newPost = {
  title: 'New Post',
  content: 'Post content...',
  category: 'טיפוח'
};

fetch('http://localhost:8000/api/posts', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json'
  },
  body: JSON.stringify(newPost)
})
.then(response => response.json())
.then(data => console.log(data));
```

## Testing

### Test Endpoints

The API includes test endpoints for development:

```http
GET /api/test/health
GET /api/test/performance
GET /api/test/database
```

### Load Testing

Use tools like Apache Bench or curl for load testing:

```bash
# Test with 100 requests, 10 concurrent
ab -n 100 -c 10 http://localhost:8000/api/posts

# Test with curl
curl -X GET "http://localhost:8000/api/posts?limit=10"
```

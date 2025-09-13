# Technical Issues - Quick Fix Guide

## 🚨 Critical Issues
### 1. Duplicate Posts (Req 14)
- **Problem**: 659 content duplicates, 996 title duplicates
- **Impact**: High - affects content quality and SEO
- **Solution**: 
  ```bash
  # Run duplicate detection
  python -c "from src.core.database import DatabaseManager; db = DatabaseManager(); print('Duplicates:', db.execute_query('SELECT content, COUNT(*) FROM posts GROUP BY content HAVING COUNT(*) > 1'))"
  
  # Remove duplicates
  python -c "from src.core.database import DatabaseManager; db = DatabaseManager(); db.execute_update('DELETE FROM posts WHERE id NOT IN (SELECT MIN(id) FROM posts GROUP BY content)')"
  ```

### 2. Media Display Issues
- **Problem**: Some media files not displaying
- **Impact**: Medium - affects user experience
- **Solution**:
  ```bash
  # Check media files
  python -c "from src.media.file_manager import FileManager; fm = FileManager(); print('Media Stats:', fm.get_media_stats())"
  
  # Fix media paths
  python -c "from src.media.file_manager import FileManager; fm = FileManager(); fm.verify_media_files()"
  ```

## ⚠️ Medium Issues
### 3. Performance Optimization
- **Problem**: Large datasets causing slowdowns
- **Impact**: Medium - affects user experience
- **Solution**:
  ```bash
  # Enable caching
  python -c "from src.utils.advanced_cache import get_cache; cache = get_cache()"
  
  # Optimize database
  python -c "from src.core.database import DatabaseManager; db = DatabaseManager(); db.execute_update('VACUUM')"
  ```

### 4. Missing HTML Files
- **Problem**: Some posts lack HTML files
- **Impact**: Low - affects specific posts
- **Solution**:
  ```bash
  # Generate missing HTML
  python src/blog/html_generator.py --missing
  ```

## 🔧 Minor Issues
### 5. Navigation Menu
- **Problem**: Some pages missing navigation
- **Impact**: Low - affects user navigation
- **Solution**: Template updates (already fixed)

## ✅ Recently Fixed Issues
### 6. Post Pages Navigation
- **Problem**: Navigation menu at bottom of page with black text
- **Impact**: High - affects user experience
- **Solution**: Moved navigation to top with proper styling
- **Files Fixed**: 19,151 post pages (17,384 + 1,767 structure fixes)
- **Scripts**: `fix_post_navigation.py`, `fix_navigation_structure.py`

### 6. Content Validation
- **Problem**: Some content not properly validated
- **Impact**: Low - affects data quality
- **Solution**:
  ```bash
  # Validate content
  python -c "from src.utils.validators import Validators; v = Validators(); print('Validation:', v.validate_post_data(post_data))"
  ```

## 🛠️ Quick Fix Commands
```bash
# Fix all issues at once
python -c "
from src.core.database import DatabaseManager
from src.media.file_manager import FileManager
from src.utils.advanced_cache import get_cache

# Fix duplicates
db = DatabaseManager()
db.execute_update('DELETE FROM posts WHERE id NOT IN (SELECT MIN(id) FROM posts GROUP BY content)')

# Fix media
fm = FileManager()
fm.verify_media_files()

# Enable caching
cache = get_cache()
print('All fixes applied!')
"
```

## 📊 Issue Priority
1. **High**: Duplicate posts cleanup
2. **Medium**: Media display verification
3. **Low**: Performance optimization
4. **Low**: Content validation

## 🔍 Monitoring
```bash
# Check system health
python -c "from src.utils.monitoring import get_monitoring; print('Health:', get_monitoring())"

# Check performance
python -c "from src.utils.performance import get_performance_stats; print('Performance:', get_performance_stats())"
```

---
**Status**: Ready to fix
**Priority**: High
**Timeline**: 1-2 days

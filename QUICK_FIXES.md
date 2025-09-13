# Quick Fixes - One-Click Solutions

## 🚀 Start System
```bash
# Start server
python src/core/server.py

# Start with monitoring
python src/core/server.py --monitor
```

## 🔧 Fix Duplicate Posts
```bash
# Quick fix for duplicates
python -c "
from src.core.database import DatabaseManager
db = DatabaseManager()
print('Before:', db.execute_query('SELECT COUNT(*) FROM posts')[0][0])
db.execute_update('DELETE FROM posts WHERE id NOT IN (SELECT MIN(id) FROM posts GROUP BY content)')
print('After:', db.execute_query('SELECT COUNT(*) FROM posts')[0][0])
print('Duplicates removed!')
"
```

## 🎨 Fix Media Display
```bash
# Quick fix for media
python -c "
from src.media.file_manager import FileManager
fm = FileManager()
print('Before:', fm.get_media_stats())
fm.verify_media_files()
print('After:', fm.get_media_stats())
print('Media fixed!')
"
```

## ⚡ Optimize Performance
```bash
# Quick performance boost
python -c "
from src.utils.advanced_cache import get_cache
from src.core.database import DatabaseManager

# Enable caching
cache = get_cache()
print('Cache enabled:', cache is not None)

# Optimize database
db = DatabaseManager()
db.execute_update('VACUUM')
print('Database optimized!')
"
```

## 📊 Check System Health
```bash
# Quick health check
python -c "
from src.core.database import DatabaseManager
from src.utils.monitoring import get_monitoring
from src.utils.performance import get_performance_stats

db = DatabaseManager()
print('Database:', db.get_stats())
print('Monitoring:', get_monitoring())
print('Performance:', get_performance_stats())
"
```

## 🎯 Generate Missing Content
```bash
# Generate missing HTML
python src/blog/html_generator.py --missing

# Generate product pages
python src/website/page_generator.py --all
```

## 🔍 Debug Issues
```bash
# Check logs
tail -f logs/general.log

# Check errors
tail -f logs/error.log

# Check performance
tail -f logs/performance.log
```

## 🚨 Emergency Fixes
```bash
# Reset everything
python -c "
from src.core.database import DatabaseManager
from src.utils.advanced_cache import clear_cache

# Clear cache
clear_cache()
print('Cache cleared!')

# Reset database
db = DatabaseManager()
db.execute_update('DELETE FROM posts')
print('Database reset!')
"

# Rebuild everything
python src/blog/facebook_importer.py
python src/blog/html_generator.py
python src/website/page_generator.py
```

## 📋 Complete System Check
```bash
# Full system check
python -c "
import sys
sys.path.append('src')

from core.database import DatabaseManager
from media.file_manager import FileManager
from utils.monitoring import get_monitoring
from utils.performance import get_performance_stats

print('=== SYSTEM HEALTH CHECK ===')
print('Database:', DatabaseManager().get_stats())
print('Media:', FileManager().get_media_stats())
print('Monitoring:', get_monitoring())
print('Performance:', get_performance_stats())
print('=== CHECK COMPLETE ===')
"
```

---
**Note**: All commands run from project root directory
**Status**: Ready to use
**Last Updated**: 2024-12-19

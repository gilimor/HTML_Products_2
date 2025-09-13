# Quick Commands - Limor Shaked System

## 🚀 Start System
```bash
# Start the main server
python src/core/server.py

# Start with specific port
python src/core/server.py --port 8080

# Start in test mode
python src/core/server.py --test
```

## 📊 Data Management
```bash
# Import Facebook data
python src/blog/facebook_importer.py

# Generate all HTML pages
python src/blog/html_generator.py

# Generate product pages
python src/website/page_generator.py

# Check database status
python -c "from src.core.database import DatabaseManager; db = DatabaseManager(); print(db.get_stats())"
```

## 🔧 System Maintenance
```bash
# Check system health
python src/utils/monitoring.py

# Clear cache
python -c "from src.utils.advanced_cache import clear_cache; clear_cache()"

# Backup database
python -c "from src.core.database import DatabaseManager; db = DatabaseManager(); db.backup('backup.db')"
```

## 📁 File Operations
```bash
# List all media files
python -c "from src.media.file_manager import FileManager; fm = FileManager(); print(fm.get_media_stats())"

# Process images
python src/media/image_processor.py

# Process videos
python src/media/video_processor.py
```

## 🎯 Content Generation
```bash
# Generate blog index
python src/blog/html_generator.py --index

# Generate specific post
python src/blog/html_generator.py --post-id "123456"

# Generate product catalog
python src/website/page_generator.py --all
```

## 📊 Monitoring & Performance
```bash
# View performance metrics
python -c "from src.utils.performance import get_performance_stats; print(get_performance_stats())"

# Start monitoring
python -c "from src.utils.monitoring import start_monitoring; start_monitoring()"

# Generate performance report
python -c "from src.utils.monitoring import MonitoringDashboard; md = MonitoringDashboard(); print(md.generate_report())"
```

## 🔍 Debugging
```bash
# Check logs
tail -f logs/general.log

# Check error logs
tail -f logs/error.log

# Check performance logs
tail -f logs/performance.log
```

## 📋 Quick Status Check
```bash
# Check all systems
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

---
**Note**: All commands should be run from the project root directory!

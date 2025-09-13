# Quick Reference - Limor Shaked Products System

## 🎯 Project Overview
**Goal**: Build a complete bilingual (Hebrew/English) product catalog website for Limor Shaked's advanced cosmetics brand.

**Current Status**: Phase 5 completed - Advanced Performance Systems implemented

## 📁 Project Structure
```
src/
├── core/           # Core system (server, database, config)
├── blog/           # Blog functionality (Facebook import, HTML generation)
├── website/        # Website pages (products, SEO)
├── media/          # Media processing (images, videos)
└── utils/          # Utilities (performance, monitoring, types)
```

## 🚀 Quick Start
```bash
# Start the system
python src/core/server.py

# Or use the quick start script
python quick_start.py
```

## 📊 Current Data
- **Blog Posts**: 15,857 posts in database
- **HTML Files**: 4,811 generated
- **Media Files**: 15,634 files
- **Products**: 11 products catalog
- **Languages**: Hebrew (RTL) + English (LTR)

## 🔧 Key Features
- **Static Site Generation**: HTML pages for blog and products
- **Bilingual Support**: Full Hebrew/English content
- **Facebook Integration**: Import posts from JSON exports
- **Media Management**: Images, videos, automatic processing
- **SEO Optimization**: Meta tags, sitemaps, structured data
- **Performance Systems**: Caching, monitoring, optimization

## 📋 Main Requirements Status
- ✅ **Req 1-11**: Core system, blog, website, media
- ✅ **Req 12-25**: Advanced features, performance, monitoring
- ✅ **Req 26-32**: Content management, navigation, fixes
- 🔄 **Req 14**: Duplicate posts cleanup (in progress)

## 🛠️ Key Commands
```bash
# Start server
python src/core/server.py

# Import Facebook data
python src/blog/facebook_importer.py

# Generate HTML pages
python src/blog/html_generator.py

# Check system status
python src/utils/monitoring.py
```

## 📍 Important Files
- `PROJECT_REQUIREMENTS.md` - Full requirements list
- `MASTER_PROMPT.md` - Next phase instructions
- `quick_start_guide.md` - Setup and usage guide
- `src/core/server.py` - Main server
- `src/core/database.py` - Database management

## 🎯 Next Steps
1. **Phase 6**: Product catalog generation (waiting for "המשך")
2. **Req 14**: Complete duplicate posts cleanup
3. **Content Review**: Marketing content optimization

## ⚠️ Known Issues
- Duplicate posts: 659 content duplicates, 996 title duplicates
- Some media files may not display correctly
- Performance optimization needed for large datasets

## ✅ Recently Fixed
- **Post Navigation**: Fixed navigation menu in post pages - moved to top with proper styling (Req 33)

## 📞 Support
- Check logs in `logs/` directory
- Use monitoring dashboard for system health
- Review `PROGRESS.md` for current status

---
**Last Updated**: 2024-12-19
**Version**: Phase 5 Complete

# Quick Start - Limor Shaked Project

## 🎯 Goal
Bilingual product catalog website for Limor Shaked cosmetics.

## 📊 Status
- **Phase 5 Complete**: Performance systems done
- **Data**: 15,857 posts, 4,811 HTML files, 15,634 media files
- **Products**: 11 products catalog
- **Languages**: Hebrew + English

## 🚀 Start
```bash
python src/core/server.py
```

## 🔧 Main Commands
```bash
python src/core/server.py                    # Start server
python src/blog/facebook_importer.py         # Import data
python src/blog/html_generator.py            # Generate HTML
```

## ⚠️ Issues
- **Duplicates**: 659 content, 996 title (Req 14)
- **Media**: Some files not displaying
- **Performance**: Large datasets slow

## 🎯 Next
1. Fix duplicates (Req 14)
2. Wait for "המשך" for Phase 6
3. Generate product catalog

## 📁 Key Files
- `src/core/server.py` - Main server
- `src/core/database.py` - Database
- `dist/blog/posts.db` - SQLite database
- `PROJECT_REQUIREMENTS.md` - Full requirements

---
**Status**: Phase 5 Complete, Ready for Phase 6
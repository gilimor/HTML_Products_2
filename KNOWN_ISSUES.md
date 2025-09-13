# Known Issues - Quick Reference

## 🚨 Critical Issues
- **Duplicate Posts**: 659 content duplicates, 996 title duplicates
  - **Status**: 🔄 In Progress (Req 14)
  - **Impact**: High - affects content quality
  - **Solution**: Database cleanup scripts needed

## ⚠️ Medium Issues
- **Media Display**: Some media files not displaying correctly
  - **Status**: 🔄 Partially Fixed
  - **Impact**: Medium - affects user experience
  - **Solution**: Media path verification needed

- **Performance**: Large datasets causing slowdowns
  - **Status**: 🔄 Optimizing
  - **Impact**: Medium - affects user experience
  - **Solution**: Caching and optimization improvements

## 🔧 Minor Issues
- **Missing HTML Files**: Some posts lack HTML files
  - **Status**: ✅ Mostly Fixed
  - **Impact**: Low - affects specific posts
  - **Solution**: HTML generation scripts

- **Navigation Menu**: Some pages missing navigation
  - **Status**: ✅ Fixed
  - **Impact**: Low - affects user navigation
  - **Solution**: Template updates

## ✅ Recently Fixed Issues
- **Post Pages Navigation**: Navigation menu was at bottom of page with black text
  - **Status**: ✅ Fixed (Req 33)
  - **Solution**: Moved navigation to top with proper styling
  - **Files Fixed**: 19,151 post pages (17,384 + 1,767 structure fixes)

## 📊 Data Issues
- **Content Duplicates**: Posts with identical content but different IDs
  - **Status**: 🔄 In Progress
  - **Impact**: Medium - affects content quality
  - **Solution**: Content hash comparison

- **Missing Media**: Some posts reference non-existent media files
  - **Status**: 🔄 Partially Fixed
  - **Impact**: Medium - affects visual content
  - **Solution**: Media file verification

## 🎯 Next Fixes Priority
1. **High Priority**: Complete duplicate posts cleanup
2. **Medium Priority**: Media display verification
3. **Low Priority**: Performance optimization
4. **Low Priority**: Content quality review

## 🔍 How to Check Issues
```bash
# Check duplicate posts
python -c "from src.core.database import DatabaseManager; db = DatabaseManager(); print('Duplicates:', db.execute_query('SELECT COUNT(*) FROM posts WHERE content IN (SELECT content FROM posts GROUP BY content HAVING COUNT(*) > 1)'))"

# Check media issues
python -c "from src.media.file_manager import FileManager; fm = FileManager(); print('Media Stats:', fm.get_media_stats())"

# Check performance
python -c "from src.utils.performance import get_performance_stats; print('Performance:', get_performance_stats())"
```

## 📋 Issue Tracking
- **Total Issues**: 6
- **Critical**: 1
- **Medium**: 3
- **Minor**: 2
- **Fixed**: 2
- **In Progress**: 4

---
**Last Updated**: 2024-12-19
**Next Review**: After Req 14 completion

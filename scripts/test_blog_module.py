#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test Blog Module Script
=======================

Test script to verify the blog module works correctly.
"""

import sys
from pathlib import Path

# Add src to Python path
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

def test_blog_imports():
    """Test that blog modules can be imported"""
    print("Testing blog module imports...")
    
    try:
        from blog.facebook_importer import FacebookImporter
        from blog.post_manager import PostManager
        from blog.html_generator import HTMLGenerator
        print("✅ Blog modules imported successfully")
        
        # Test individual modules
        from blog.facebook_importer import FacebookImporter as ImporterClass
        from blog.post_manager import PostManager as ManagerClass
        from blog.html_generator import HTMLGenerator as GeneratorClass
        print("✅ Individual blog modules imported successfully")
        
        return True
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

def test_blog_functionality():
    """Test blog functionality"""
    print("\nTesting blog functionality...")
    
    try:
        from blog.post_manager import PostManager
        from blog.html_generator import HTMLGenerator
        from core.config import ConfigManager
        
        # Test post manager
        config = ConfigManager()
        manager = PostManager(config)
        print("✅ Post manager created successfully")
        
        # Test getting posts
        posts = manager.get_posts(limit=5)
        print(f"✅ Found {len(posts)} posts")
        
        # Test getting stats
        stats = manager.get_stats()
        print(f"✅ Blog stats: {stats['total_posts']} total posts")
        
        # Test HTML generator
        generator = HTMLGenerator(config)
        print("✅ HTML generator created successfully")
        
        # Test generating HTML for a post
        if posts:
            test_post = posts[0]
            html = generator.generate_post_html(test_post)
            print(f"✅ Generated HTML for post: {len(html)} characters")
        
        return True
        
    except Exception as e:
        print(f"❌ Blog functionality error: {e}")
        return False

def test_facebook_importer():
    """Test Facebook importer"""
    print("\nTesting Facebook importer...")
    
    try:
        from blog.facebook_importer import FacebookImporter
        from core.config import ConfigManager
        
        # Test importer creation
        config = ConfigManager()
        importer = FacebookImporter(config)
        print("✅ Facebook importer created successfully")
        
        # Test finding files
        files = importer.find_facebook_data_files()
        print(f"✅ Found {len(files)} Facebook data files")
        
        # Test getting stats
        stats = importer.get_import_stats()
        print(f"✅ Import stats: {stats['total_posts']} total posts")
        
        return True
        
    except Exception as e:
        print(f"❌ Facebook importer error: {e}")
        return False

def main():
    """Main test function"""
    print("🧪 Testing Blog Module")
    print("=" * 50)
    
    tests = [
        ("Import Test", test_blog_imports),
        ("Blog Functionality", test_blog_functionality),
        ("Facebook Importer", test_facebook_importer)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n🔍 Running {test_name}...")
        if test_func():
            passed += 1
            print(f"✅ {test_name} PASSED")
        else:
            print(f"❌ {test_name} FAILED")
    
    print("\n" + "=" * 50)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All blog module tests passed!")
        return 0
    else:
        print("⚠️  Some blog module tests failed.")
        return 1

if __name__ == "__main__":
    sys.exit(main())

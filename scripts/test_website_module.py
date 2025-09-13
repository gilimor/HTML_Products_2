#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test Website Module Script
==========================

Test script to verify the website module works correctly.
"""

import sys
from pathlib import Path

# Add src to Python path
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

def test_website_imports():
    """Test that website modules can be imported"""
    print("Testing website module imports...")
    
    try:
        from website.product_manager import ProductManager
        from website.page_generator import PageGenerator
        from website.seo_optimizer import SEOOptimizer
        print("✅ Website modules imported successfully")
        
        # Test individual modules
        from website.product_manager import ProductManager as ManagerClass
        from website.page_generator import PageGenerator as GeneratorClass
        from website.seo_optimizer import SEOOptimizer as OptimizerClass
        print("✅ Individual website modules imported successfully")
        
        return True
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

def test_website_functionality():
    """Test website functionality"""
    print("\nTesting website functionality...")
    
    try:
        from website.product_manager import ProductManager
        from website.page_generator import PageGenerator
        from website.seo_optimizer import SEOOptimizer
        from core.config import ConfigManager
        
        # Test product manager
        config = ConfigManager()
        manager = ProductManager(config)
        print("✅ Product manager created successfully")
        
        # Test adding a product
        test_product = {
            'name': 'קרם לחות מתקדם',
            'description': 'קרם לחות מתקדם לעור הפנים',
            'price': 89.90,
            'category': 'קוסמטיקה',
            'featured': True
        }
        
        success, errors = manager.add_product(test_product)
        print(f"✅ Added product: {success}, Errors: {errors}")
        
        # Test getting products
        products = manager.get_all_products()
        print(f"✅ Found {len(products)} products")
        
        # Test page generator
        generator = PageGenerator(config)
        print("✅ Page generator created successfully")
        
        # Test generating Hebrew home page
        he_html = generator.generate_home_page('he')
        print(f"✅ Generated Hebrew home page: {len(he_html)} characters")
        
        # Test generating English home page
        en_html = generator.generate_home_page('en')
        print(f"✅ Generated English home page: {len(en_html)} characters")
        
        # Test SEO optimizer
        optimizer = SEOOptimizer(config)
        print("✅ SEO optimizer created successfully")
        
        # Test title optimization
        title = "לימור שקד - קוסמטיקה מתקדמת וטיפוח עור הפנים והגוף"
        optimized_title = optimizer.optimize_title(title)
        print(f"✅ Title optimization: {len(optimized_title)} characters")
        
        # Test description optimization
        description = "לימור שקד מביאה לכם את המוצרים הטובים ביותר לטיפוח העור והפנים"
        optimized_description = optimizer.optimize_description(description)
        print(f"✅ Description optimization: {len(optimized_description)} characters")
        
        return True
        
    except Exception as e:
        print(f"❌ Website functionality error: {e}")
        return False

def test_seo_functionality():
    """Test SEO functionality"""
    print("\nTesting SEO functionality...")
    
    try:
        from website.seo_optimizer import SEOOptimizer
        from core.config import ConfigManager
        
        config = ConfigManager()
        optimizer = SEOOptimizer(config)
        
        # Test meta tags generation
        page_data = {
            'title': 'לימור שקד - קוסמטיקה מתקדמת',
            'description': 'לימור שקד מביאה לכם את המוצרים הטובים ביותר לטיפוח העור והפנים',
            'keywords': ['קוסמטיקה', 'יופי', 'טיפוח', 'עור'],
            'language': 'he'
        }
        
        meta_tags = optimizer.generate_meta_tags(page_data)
        print(f"✅ Generated meta tags: {len(meta_tags)} tags")
        
        # Test structured data generation
        structured_data = optimizer.generate_structured_data(page_data)
        print(f"✅ Generated structured data: {structured_data['@type']}")
        
        # Test SEO score
        seo_score = optimizer.check_seo_score(page_data)
        print(f"✅ SEO score: {seo_score['percentage']}%")
        
        # Test keyword analysis
        text = "קוסמטיקה מתקדמת טיפוח עור יופי מוצרים איכותיים"
        keywords = optimizer.analyze_keywords(text)
        print(f"✅ Keyword analysis: {len(keywords)} keywords found")
        
        return True
        
    except Exception as e:
        print(f"❌ SEO functionality error: {e}")
        return False

def main():
    """Main test function"""
    print("🧪 Testing Website Module")
    print("=" * 50)
    
    tests = [
        ("Import Test", test_website_imports),
        ("Website Functionality", test_website_functionality),
        ("SEO Functionality", test_seo_functionality)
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
        print("🎉 All website module tests passed!")
        return 0
    else:
        print("⚠️  Some website module tests failed.")
        return 1

if __name__ == "__main__":
    sys.exit(main())

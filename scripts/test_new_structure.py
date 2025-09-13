#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test New Structure Script
=========================

Test script to verify the new modular structure works correctly.
"""

import sys
import os
from pathlib import Path

# Add src to Python path
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

def test_imports():
    """Test that all modules can be imported"""
    print("Testing imports...")
    
    try:
        # Test core modules
        from core import BlogServer, DatabaseManager, ConfigManager
        print("✅ Core modules imported successfully")
        
        # Test utils modules
        from utils import Logger, Validators, Helpers
        print("✅ Utils modules imported successfully")
        
        # Test individual modules
        from core.server import BlogServer as ServerClass
        from core.database import DatabaseManager as DBClass
        from core.config import ConfigManager as ConfigClass
        from utils.logger import Logger as LoggerClass
        from utils.validators import Validators as ValidatorsClass
        from utils.helpers import Helpers as HelpersClass
        print("✅ Individual modules imported successfully")
        
        return True
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

def test_core_functionality():
    """Test core functionality"""
    print("\nTesting core functionality...")
    
    try:
        from core.config import ConfigManager
        from core.database import DatabaseManager
        from core.server import BlogServer
        from utils.logger import Logger
        
        # Test config manager
        config = ConfigManager()
        port = config.get('server.port')
        print(f"✅ Config manager: server port = {port}")
        
        # Test logger
        logger = Logger.get_logger(__name__)
        logger.info("Test log message")
        print("✅ Logger working")
        
        # Test database manager (with test database)
        db = DatabaseManager('test.db')
        stats = db.get_stats()
        print(f"✅ Database manager: {stats['total_posts']} posts")
        db.close()
        
        # Clean up test database
        if os.path.exists('test.db'):
            os.remove('test.db')
        
        return True
        
    except Exception as e:
        print(f"❌ Core functionality error: {e}")
        return False

def test_utils_functionality():
    """Test utils functionality"""
    print("\nTesting utils functionality...")
    
    try:
        from utils.validators import Validators
        from utils.helpers import Helpers
        
        # Test validators
        validator = Validators()
        is_valid_email = validator.is_valid_email('test@example.com')
        print(f"✅ Email validation: {is_valid_email}")
        
        # Test helpers
        helpers = Helpers()
        file_size = helpers.format_file_size(1024)
        print(f"✅ File size formatting: {file_size}")
        
        return True
        
    except Exception as e:
        print(f"❌ Utils functionality error: {e}")
        return False

def test_server_functionality():
    """Test server functionality"""
    print("\nTesting server functionality...")
    
    try:
        from core.server import BlogServer
        from core.config import ConfigManager
        
        # Test server creation
        config = ConfigManager()
        server = BlogServer(config)
        print("✅ Server created successfully")
        
        # Test requirements check
        requirements_met = server._check_requirements()
        print(f"✅ Requirements check: {requirements_met}")
        
        return True
        
    except Exception as e:
        print(f"❌ Server functionality error: {e}")
        return False

def main():
    """Main test function"""
    print("🧪 Testing New Modular Structure")
    print("=" * 50)
    
    tests = [
        ("Import Test", test_imports),
        ("Core Functionality", test_core_functionality),
        ("Utils Functionality", test_utils_functionality),
        ("Server Functionality", test_server_functionality)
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
        print("🎉 All tests passed! New structure is working correctly.")
        return 0
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())

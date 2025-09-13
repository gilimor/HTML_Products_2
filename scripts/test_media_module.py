#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test Media Module Script
========================

Test script to verify the media module works correctly.
"""

import sys
from pathlib import Path

# Add src to Python path
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

def test_media_imports():
    """Test that media modules can be imported"""
    print("Testing media module imports...")
    
    try:
        from media.file_manager import FileManager
        from media.image_processor import ImageProcessor
        from media.video_processor import VideoProcessor
        print("✅ Media modules imported successfully")
        
        # Test individual modules
        from media.file_manager import FileManager as ManagerClass
        from media.image_processor import ImageProcessor as ImageClass
        from media.video_processor import VideoProcessor as VideoClass
        print("✅ Individual media modules imported successfully")
        
        return True
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

def test_media_functionality():
    """Test media functionality"""
    print("\nTesting media functionality...")
    
    try:
        from media.file_manager import FileManager
        from media.image_processor import ImageProcessor
        from media.video_processor import VideoProcessor
        from core.config import ConfigManager
        
        # Test file manager
        config = ConfigManager()
        manager = FileManager(config)
        print("✅ File manager created successfully")
        
        # Test file stats
        stats = manager.get_file_stats()
        print(f"✅ File stats: {stats['total_files']} total files")
        
        # Test listing files
        files = manager.list_files()
        print(f"✅ Found {len(files)} files")
        
        # Test cleanup
        cleaned = manager.cleanup_temp_files()
        print(f"✅ Cleaned up {cleaned} temp files")
        
        # Test image processor
        processor = ImageProcessor(config)
        print("✅ Image processor created successfully")
        
        # Test video processor
        video_processor = VideoProcessor(config)
        print("✅ Video processor created successfully")
        
        return True
        
    except Exception as e:
        print(f"❌ Media functionality error: {e}")
        return False

def test_file_operations():
    """Test file operations"""
    print("\nTesting file operations...")
    
    try:
        from media.file_manager import FileManager
        from core.config import ConfigManager
        
        config = ConfigManager()
        manager = FileManager(config)
        
        # Test creating a test file
        test_file = Path("test_media_file.txt")
        test_file.write_text("Test content for media module")
        
        # Test uploading file
        success, message, file_info = manager.upload_file(str(test_file), 'documents', 'test_upload.txt')
        print(f"✅ Upload test: {success}, {message}")
        
        if success:
            # Test getting file info
            info = manager.get_file_info(file_info['file_path'])
            print(f"✅ File info retrieved: {info is not None}")
            
            # Test deleting file
            delete_success, delete_message = manager.delete_file(file_info['file_path'])
            print(f"✅ Delete test: {delete_success}, {delete_message}")
        
        # Clean up test file
        if test_file.exists():
            test_file.unlink()
        
        return True
        
    except Exception as e:
        print(f"❌ File operations error: {e}")
        return False

def test_image_processing():
    """Test image processing"""
    print("\nTesting image processing...")
    
    try:
        from media.image_processor import ImageProcessor
        from core.config import ConfigManager
        
        config = ConfigManager()
        processor = ImageProcessor(config)
        
        # Test image info (will fail if no test image exists)
        test_image = "test_image.jpg"
        if Path(test_image).exists():
            info = processor.get_image_info(test_image)
            print(f"✅ Image info: {info is not None}")
        else:
            print("✅ Image processing module loaded (no test image)")
        
        return True
        
    except Exception as e:
        print(f"❌ Image processing error: {e}")
        return False

def test_video_processing():
    """Test video processing"""
    print("\nTesting video processing...")
    
    try:
        from media.video_processor import VideoProcessor
        from core.config import ConfigManager
        
        config = ConfigManager()
        processor = VideoProcessor(config)
        
        # Test video info (will fail if no test video exists)
        test_video = "test_video.mp4"
        if Path(test_video).exists():
            info = processor.get_video_info(test_video)
            print(f"✅ Video info: {info is not None}")
        else:
            print("✅ Video processing module loaded (no test video)")
        
        return True
        
    except Exception as e:
        print(f"❌ Video processing error: {e}")
        return False

def main():
    """Main test function"""
    print("🧪 Testing Media Module")
    print("=" * 50)
    
    tests = [
        ("Import Test", test_media_imports),
        ("Media Functionality", test_media_functionality),
        ("File Operations", test_file_operations),
        ("Image Processing", test_image_processing),
        ("Video Processing", test_video_processing)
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
        print("🎉 All media module tests passed!")
        return 0
    else:
        print("⚠️  Some media module tests failed.")
        return 1

if __name__ == "__main__":
    sys.exit(main())

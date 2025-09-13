"""
Pytest configuration and shared fixtures for the test suite.
"""

import pytest
import tempfile
import os
import shutil
from pathlib import Path
import sys
from unittest.mock import Mock, patch

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from core.config import ConfigManager
from core.database import DatabaseManager
from utils.logger import Logger


@pytest.fixture(scope="session")
def test_config():
    """Create a test configuration."""
    return {
        "server": {
            "port": 8001,
            "host": "localhost"
        },
        "database": {
            "path": ":memory:",
            "backup_path": "./test_backup.db"
        },
        "blog": {
            "posts_per_page": 5,
            "enable_pagination": True
        },
        "media": {
            "max_file_size": 10485760,
            "allowed_extensions": [".jpg", ".png", ".gif", ".mp4"]
        },
        "logging": {
            "level": "DEBUG",
            "file": "./test.log"
        }
    }


@pytest.fixture
def temp_dir():
    """Create a temporary directory for tests."""
    temp_path = tempfile.mkdtemp()
    yield temp_path
    shutil.rmtree(temp_path)


@pytest.fixture
def config_manager(temp_dir, test_config):
    """Create a ConfigManager instance for testing."""
    config_file = os.path.join(temp_dir, "test_config.json")
    with open(config_file, 'w', encoding='utf-8') as f:
        import json
        json.dump(test_config, f, indent=2)
    
    return ConfigManager(config_file)


@pytest.fixture
def database_manager(config_manager):
    """Create a DatabaseManager instance for testing."""
    return DatabaseManager(config_manager)


@pytest.fixture
def mock_logger():
    """Create a mock logger for testing."""
    with patch('utils.logger.Logger') as mock:
        mock_instance = Mock()
        mock.get_logger.return_value = mock_instance
        yield mock_instance


@pytest.fixture
def sample_post_data():
    """Sample post data for testing."""
    return {
        "post_id": "test_post_123",
        "timestamp": 1640995200,
        "title": "Test Post",
        "content": "This is a test post content.",
        "media_files": ["image1.jpg", "video1.mp4"],
        "published_on_site": True,
        "tags": ["test", "example"],
        "category": "general",
        "year": 2022,
        "month": 1,
        "day": 1
    }


@pytest.fixture
def sample_product_data():
    """Sample product data for testing."""
    return {
        "product_id": "prod_123",
        "name": "Test Product",
        "description": "A test product description",
        "price": 99.99,
        "image": "product.jpg",
        "category": "electronics",
        "sku": "TEST-123"
    }


@pytest.fixture
def sample_media_data():
    """Sample media file data for testing."""
    return {
        "file_id": "file_123",
        "filename": "test_file.jpg",
        "file_path": "/path/to/test_file.jpg",
        "file_type": "image",
        "file_size": 1024000,
        "upload_date": 1640995200,
        "associated_post_id": "test_post_123"
    }


@pytest.fixture(autouse=True)
def setup_test_environment():
    """Setup test environment before each test."""
    # Set test environment variables
    os.environ['TESTING'] = 'true'
    os.environ['LOG_LEVEL'] = 'DEBUG'
    
    yield
    
    # Cleanup after test
    if 'TESTING' in os.environ:
        del os.environ['TESTING']
    if 'LOG_LEVEL' in os.environ:
        del os.environ['LOG_LEVEL']


@pytest.fixture
def mock_file_system(temp_dir):
    """Mock file system operations."""
    original_cwd = os.getcwd()
    os.chdir(temp_dir)
    
    yield temp_dir
    
    os.chdir(original_cwd)


class MockHTTPRequest:
    """Mock HTTP request for testing."""
    
    def __init__(self, method="GET", path="/", headers=None, data=None):
        self.method = method
        self.path = path
        self.headers = headers or {}
        self.data = data or b""
        self.client_address = ("127.0.0.1", 12345)
    
    def makefile(self, mode, bufsize=None):
        """Mock makefile method."""
        if mode == 'rb':
            return MockFile(self.data)
        elif mode == 'wb':
            return MockFile(b"")
        else:
            return MockFile(b"")


class MockFile:
    """Mock file object for testing."""
    
    def __init__(self, data):
        self.data = data
        self.position = 0
    
    def read(self, size=-1):
        if size == -1:
            result = self.data[self.position:]
            self.position = len(self.data)
        else:
            result = self.data[self.position:self.position + size]
            self.position += len(result)
        return result
    
    def readline(self, size=-1):
        if size == -1:
            newline_pos = self.data.find(b'\n', self.position)
            if newline_pos == -1:
                result = self.data[self.position:]
                self.position = len(self.data)
            else:
                result = self.data[self.position:newline_pos + 1]
                self.position = newline_pos + 1
        else:
            result = self.data[self.position:self.position + size]
            self.position += len(result)
        return result
    
    def write(self, data):
        self.data += data
    
    def flush(self):
        pass
    
    def close(self):
        pass


@pytest.fixture
def mock_request():
    """Create a mock HTTP request."""
    return MockHTTPRequest()


@pytest.fixture
def mock_response():
    """Create a mock HTTP response."""
    response = Mock()
    response.status = 200
    response.headers = {}
    response.data = b""
    return response

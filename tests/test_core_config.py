"""
Unit tests for core.config module.
"""

import pytest
import json
import os
from pathlib import Path
from core.config import ConfigManager


class TestConfigManager:
    """Test cases for ConfigManager class."""
    
    def test_init_with_valid_config(self, config_manager, test_config):
        """Test ConfigManager initialization with valid config."""
        # ConfigManager merges test config with defaults, so we check key values
        assert config_manager.get("server.port") == test_config["server"]["port"]
        assert config_manager.get("database.path") == test_config["database"]["path"]
        assert config_manager.get("blog.posts_per_page") == test_config["blog"]["posts_per_page"]
        assert config_manager.config_file is not None
    
    def test_init_with_nonexistent_file(self, temp_dir):
        """Test ConfigManager initialization with nonexistent file."""
        nonexistent_file = os.path.join(temp_dir, "nonexistent.json")
        config_manager = ConfigManager(nonexistent_file)
        # ConfigManager loads default config when file doesn't exist
        assert config_manager.config is not None
        assert config_manager.config_file == nonexistent_file
    
    def test_get_existing_key(self, config_manager):
        """Test getting an existing configuration key."""
        assert config_manager.get("server.port") == 8001
        assert config_manager.get("database.path") == ":memory:"
    
    def test_get_nonexistent_key(self, config_manager):
        """Test getting a nonexistent configuration key."""
        assert config_manager.get("nonexistent.key") is None
        assert config_manager.get("nonexistent.key", "default") == "default"
    
    def test_get_nested_key(self, config_manager):
        """Test getting nested configuration keys."""
        assert config_manager.get("server.host") == "localhost"
        assert config_manager.get("blog.posts_per_page") == 5
    
    def test_set_existing_key(self, config_manager):
        """Test setting an existing configuration key."""
        config_manager.set("server.port", 9000)
        assert config_manager.get("server.port") == 9000
    
    def test_set_nested_key(self, config_manager):
        """Test setting a nested configuration key."""
        config_manager.set("new.nested.key", "value")
        assert config_manager.get("new.nested.key") == "value"
    
    def test_update_config(self, config_manager):
        """Test updating configuration with new values."""
        new_config = {
            "server": {"port": 9000},
            "new_section": {"key": "value"}
        }
        config_manager.update(new_config)
        
        assert config_manager.get("server.port") == 9000
        assert config_manager.get("new_section.key") == "value"
        # Original values should still exist
        assert config_manager.get("database.path") == ":memory:"
    
    def test_save_config(self, config_manager, temp_dir):
        """Test saving configuration to file."""
        config_manager.set("test.key", "test_value")
        config_manager.save()
        
        # Verify file was saved
        with open(config_manager.config_file, 'r', encoding='utf-8') as f:
            saved_config = json.load(f)
        
        assert saved_config["test"]["key"] == "test_value"
    
    def test_load_from_file(self, config_manager, temp_dir):
        """Test loading configuration from file."""
        # Create a new config file
        new_config_file = os.path.join(temp_dir, "new_config.json")
        new_config = {"test": {"key": "new_value"}}
        
        with open(new_config_file, 'w', encoding='utf-8') as f:
            json.dump(new_config, f, indent=2)
        
        # Load the new config
        config_manager.load_from_file(new_config_file)
        assert config_manager.get("test.key") == "new_value"
    
    def test_validate_config(self, config_manager):
        """Test configuration validation."""
        # Valid config should pass
        assert config_manager.validate() is True
        
        # Test with invalid config
        config_manager.set("server.port", "invalid_port")
        assert config_manager.validate() is False
    
    def test_create_development_config(self, temp_dir):
        """Test creating development configuration."""
        from core.config import create_development_config
        
        # Change to temp directory
        original_cwd = os.getcwd()
        os.chdir(temp_dir)
        
        try:
            create_development_config()
            
            # Check if config was created in the expected location
            # The function creates the file in the project root
            # We need to go up from tests/ to the project root
            project_root = Path(__file__).parent.parent  # Go up from tests/ to project root
            config_file = project_root / "config" / "development.json"
            
            assert os.path.exists(config_file)
            
            with open(config_file, 'r', encoding='utf-8') as f:
                config = json.load(f)
            
            assert config["server"]["port"] == 8000
            assert "database" in config
        finally:
            os.chdir(original_cwd)
    
    def test_create_production_config(self, temp_dir):
        """Test creating production configuration."""
        from core.config import create_production_config
        
        # Change to temp directory
        original_cwd = os.getcwd()
        os.chdir(temp_dir)
        
        try:
            create_production_config()
            
            # Check if config was created in the expected location
            # We need to go up from tests/ to the project root
            project_root = Path(__file__).parent.parent  # Go up from tests/ to project root
            config_file = project_root / "config" / "production.json"
            
            assert os.path.exists(config_file)
            
            with open(config_file, 'r', encoding='utf-8') as f:
                config = json.load(f)
            
            assert config["server"]["port"] == 80
            assert "database" in config
        finally:
            os.chdir(original_cwd)
    
    def test_get_with_default_values(self, config_manager):
        """Test getting values with default fallbacks."""
        # Test with existing key
        assert config_manager.get("server.port", 9999) == 8001
        
        # Test with nonexistent key
        assert config_manager.get("nonexistent.key", "default_value") == "default_value"
    
    def test_set_multiple_keys(self, config_manager):
        """Test setting multiple configuration keys."""
        config_manager.set("key1", "value1")
        config_manager.set("key2.nested", "value2")
        config_manager.set("key3.deeply.nested", "value3")
        
        assert config_manager.get("key1") == "value1"
        assert config_manager.get("key2.nested") == "value2"
        assert config_manager.get("key3.deeply.nested") == "value3"
    
    def test_config_persistence(self, config_manager, temp_dir):
        """Test that configuration changes persist across instances."""
        # Modify config
        config_manager.set("persistent.key", "persistent_value")
        config_manager.save()
        
        # Create new instance with same file
        new_config_manager = ConfigManager(config_manager.config_file)
        assert new_config_manager.get("persistent.key") == "persistent_value"
    
    def test_merge_config_preserves_existing(self, config_manager):
        """Test that merging config preserves existing values."""
        original_port = config_manager.get("server.port")
        
        # Merge with partial config
        partial_config = {"server": {"host": "newhost"}}
        config_manager.update(partial_config)
        
        # Original port should be preserved
        assert config_manager.get("server.port") == original_port
        # New host should be set
        assert config_manager.get("server.host") == "newhost"

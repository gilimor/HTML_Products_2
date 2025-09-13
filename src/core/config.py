#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Configuration Management Module
==============================

Centralized configuration management for the Limor Shaked system.
"""

import json
import os
from pathlib import Path
from typing import Any, Dict, Optional, Union
from utils.logger import Logger


class ConfigManager:
    """Centralized configuration management"""
    
    def __init__(self, config_file: Optional[str] = None):
        self.logger = Logger.get_logger(__name__)
        self.config_file = config_file or self._get_default_config_path()
        self.config = self._load_default_config()
        self._load_from_file()
    
    def _get_default_config_path(self) -> str:
        """Get default config file path"""
        return os.path.join(os.path.dirname(__file__), '..', '..', 'config', 'development.json')
    
    def _load_default_config(self) -> Dict[str, Any]:
        """Load default configuration"""
        return {
            'server': {
                'host': '',
                'port': 8000,
                'dist_dir': 'dist',
                'test_mode': False,
                'cors_enabled': True
            },
            'database': {
                'path': 'dist/blog/posts.db',
                'backup_enabled': True,
                'backup_interval': 3600  # 1 hour
            },
            'logging': {
                'level': 'INFO',
                'file': 'logs/app.log',
                'max_size': 10485760,  # 10MB
                'backup_count': 5
            },
            'blog': {
                'posts_per_page': 20,
                'cache_enabled': True,
                'cache_ttl': 3600  # 1 hour
            },
            'media': {
                'max_file_size': 52428800,  # 50MB
                'allowed_formats': ['jpg', 'jpeg', 'png', 'gif', 'mp4', 'webm'],
                'compression_enabled': True
            },
            'seo': {
                'meta_description_length': 160,
                'meta_title_length': 60,
                'sitemap_enabled': True
            }
        }
    
    def _load_from_file(self):
        """Load configuration from file"""
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    file_config = json.load(f)
                    self._merge_config(self.config, file_config)
                    self.logger.info(f"Loaded config from {self.config_file}")
            except Exception as e:
                self.logger.warning(f"Failed to load config from {self.config_file}: {e}")
        else:
            self.logger.info(f"Config file not found: {self.config_file}, using defaults")
    
    def _merge_config(self, base: Dict[str, Any], override: Dict[str, Any]):
        """Recursively merge configuration dictionaries"""
        for key, value in override.items():
            if key in base and isinstance(base[key], dict) and isinstance(value, dict):
                self._merge_config(base[key], value)
            else:
                base[key] = value
    
    def get(self, key: str, default: Any = None) -> Any:
        """
        Get configuration value by dot-separated key
        
        Args:
            key: Dot-separated key (e.g., 'server.port')
            default: Default value if key not found
            
        Returns:
            Configuration value or default
        """
        keys = key.split('.')
        value = self.config
        
        try:
            for k in keys:
                value = value[k]
            return value
        except (KeyError, TypeError):
            return default
    
    def set(self, key: str, value: Any):
        """
        Set configuration value by dot-separated key
        
        Args:
            key: Dot-separated key (e.g., 'server.port')
            value: Value to set
        """
        keys = key.split('.')
        config = self.config
        
        # Navigate to the parent of the target key
        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]
        
        # Set the value
        config[keys[-1]] = value
        self.logger.debug(f"Set config {key} = {value}")
    
    def save(self, file_path: Optional[str] = None):
        """
        Save configuration to file
        
        Args:
            file_path: Optional file path to save to
        """
        save_path = file_path or self.config_file
        
        # Ensure directory exists
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        
        try:
            with open(save_path, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=2, ensure_ascii=False)
            self.logger.info(f"Saved config to {save_path}")
        except Exception as e:
            self.logger.error(f"Failed to save config to {save_path}: {e}")
    
    def load_from_file(self, file_path: str):
        """
        Load configuration from specific file
        
        Args:
            file_path: Path to configuration file
        """
        self.config_file = file_path
        self._load_from_file()
    
    def get_all(self) -> Dict[str, Any]:
        """Get entire configuration dictionary"""
        return self.config.copy()
    
    def update(self, updates: Dict[str, Any]):
        """
        Update configuration with dictionary of updates
        
        Args:
            updates: Dictionary of configuration updates
        """
        self._merge_config(self.config, updates)
        self.logger.info("Updated configuration")
    
    def validate(self) -> bool:
        """
        Validate current configuration
        
        Returns:
            bool: True if valid, False otherwise
        """
        try:
            # Validate server config
            port = self.get('server.port')
            if not isinstance(port, int) or port < 1 or port > 65535:
                self.logger.error("Invalid server port")
                return False
            
            # Validate database config
            db_path = self.get('database.path')
            if not db_path:
                self.logger.error("Database path not configured")
                return False
            
            # Validate logging config
            log_level = self.get('logging.level')
            valid_levels = ['DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL']
            if log_level not in valid_levels:
                self.logger.error(f"Invalid log level: {log_level}")
                return False
            
            self.logger.info("Configuration validation passed")
            return True
            
        except Exception as e:
            self.logger.error(f"Configuration validation failed: {e}")
            return False


def create_development_config():
    """Create development configuration file"""
    config = ConfigManager()
    config.save()
    print(f"Created development config at {config.config_file}")


def create_production_config():
    """Create production configuration file"""
    config = ConfigManager()
    
    # Update for production
    config.set('server.port', 80)
    config.set('logging.level', 'WARNING')
    config.set('blog.cache_enabled', True)
    config.set('media.compression_enabled', True)
    
    prod_file = os.path.join(os.path.dirname(__file__), '..', '..', 'config', 'production.json')
    config.save(prod_file)
    print(f"Created production config at {prod_file}")


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        if sys.argv[1] == 'dev':
            create_development_config()
        elif sys.argv[1] == 'prod':
            create_production_config()
        else:
            print("Usage: python config.py [dev|prod]")
    else:
        # Test configuration
        config = ConfigManager()
        print("Current configuration:")
        print(json.dumps(config.get_all(), indent=2))

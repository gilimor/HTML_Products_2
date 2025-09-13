#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Product Manager Module
======================

Manage website products and product information.
"""

import json
import os
from pathlib import Path
from typing import Dict, List, Optional, Any, Tuple
from datetime import datetime
from core.config import ConfigManager
from utils.logger import Logger
from utils.validators import Validators
from utils.helpers import Helpers


class ProductManager:
    """Manage website products and product information"""
    
    def __init__(self, config_manager: Optional[ConfigManager] = None):
        self.config = config_manager or ConfigManager()
        self.logger = Logger.get_logger(__name__)
        self.validator = Validators()
        self.helpers = Helpers()
        
        # Set up paths
        self.base_dir = Path(self.config.get('website.base_dir', '.'))
        self.products_dir = self.base_dir / "dist" / "products"
        self.products_data_file = self.products_dir / "products.json"
        
        # Ensure directories exist
        self.products_dir.mkdir(parents=True, exist_ok=True)
        
        # Load products data
        self.products = self._load_products()
    
    def _load_products(self) -> Dict[str, Any]:
        """Load products data from file"""
        if self.products_data_file.exists():
            return self.helpers.safe_json_load(self.products_data_file, {})
        return {}
    
    def _save_products(self) -> bool:
        """Save products data to file"""
        return self.helpers.safe_json_save(self.products, self.products_data_file)
    
    def get_product(self, product_id: str) -> Optional[Dict[str, Any]]:
        """
        Get a single product by ID
        
        Args:
            product_id: Product ID
            
        Returns:
            Product data or None if not found
        """
        return self.products.get(product_id)
    
    def get_all_products(self) -> Dict[str, Any]:
        """
        Get all products
        
        Returns:
            Dictionary of all products
        """
        return self.products.copy()
    
    def get_products_by_category(self, category: str) -> List[Dict[str, Any]]:
        """
        Get products by category
        
        Args:
            category: Category name
            
        Returns:
            List of products in the category
        """
        products = []
        for product_id, product_data in self.products.items():
            if product_data.get('category') == category:
                products.append({**product_data, 'id': product_id})
        return products
    
    def get_featured_products(self, limit: int = 6) -> List[Dict[str, Any]]:
        """
        Get featured products
        
        Args:
            limit: Maximum number of products to return
            
        Returns:
            List of featured products
        """
        featured = []
        for product_id, product_data in self.products.items():
            if product_data.get('featured', False):
                featured.append({**product_data, 'id': product_id})
                if len(featured) >= limit:
                    break
        return featured
    
    def search_products(self, query: str) -> List[Dict[str, Any]]:
        """
        Search products by name or description
        
        Args:
            query: Search query
            
        Returns:
            List of matching products
        """
        results = []
        query_lower = query.lower()
        
        for product_id, product_data in self.products.items():
            name = product_data.get('name', '').lower()
            description = product_data.get('description', '').lower()
            
            if query_lower in name or query_lower in description:
                results.append({**product_data, 'id': product_id})
        
        return results
    
    def add_product(self, product_data: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """
        Add a new product
        
        Args:
            product_data: Product data dictionary
            
        Returns:
            Tuple of (success, errors)
        """
        # Validate required fields
        required_fields = ['name', 'description', 'price']
        errors = []
        
        for field in required_fields:
            if field not in product_data or not product_data[field]:
                errors.append(f"Missing required field: {field}")
        
        if errors:
            return False, errors
        
        # Generate product ID if not provided
        if 'id' not in product_data:
            product_data['id'] = self._generate_product_id(product_data['name'])
        
        product_id = product_data['id']
        
        # Check if product already exists
        if product_id in self.products:
            return False, [f"Product with ID {product_id} already exists"]
        
        # Add timestamps
        now = datetime.now().isoformat()
        product_data['created_at'] = now
        product_data['updated_at'] = now
        
        # Add to products
        self.products[product_id] = product_data
        
        # Save to file
        if self._save_products():
            self.logger.info(f"Added product: {product_id}")
            return True, []
        else:
            return False, ["Failed to save products data"]
    
    def update_product(self, product_id: str, updates: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """
        Update an existing product
        
        Args:
            product_id: Product ID to update
            updates: Dictionary of fields to update
            
        Returns:
            Tuple of (success, errors)
        """
        if product_id not in self.products:
            return False, [f"Product {product_id} not found"]
        
        # Update fields
        for key, value in updates.items():
            if key != 'id':  # Don't allow changing ID
                self.products[product_id][key] = value
        
        # Update timestamp
        self.products[product_id]['updated_at'] = datetime.now().isoformat()
        
        # Save to file
        if self._save_products():
            self.logger.info(f"Updated product: {product_id}")
            return True, []
        else:
            return False, ["Failed to save products data"]
    
    def delete_product(self, product_id: str) -> bool:
        """
        Delete a product
        
        Args:
            product_id: Product ID to delete
            
        Returns:
            bool: True if successful, False otherwise
        """
        if product_id not in self.products:
            self.logger.warning(f"Product {product_id} not found for deletion")
            return False
        
        del self.products[product_id]
        
        if self._save_products():
            self.logger.info(f"Deleted product: {product_id}")
            return True
        else:
            return False
    
    def _generate_product_id(self, name: str) -> str:
        """Generate a product ID from name"""
        # Clean name and convert to ID
        clean_name = name.lower().replace(' ', '-').replace('_', '-')
        # Remove special characters
        import re
        clean_name = re.sub(r'[^a-z0-9\-]', '', clean_name)
        # Add timestamp to ensure uniqueness
        timestamp = int(datetime.now().timestamp())
        return f"{clean_name}-{timestamp}"
    
    def get_categories(self) -> List[str]:
        """
        Get all product categories
        
        Returns:
            List of category names
        """
        categories = set()
        for product_data in self.products.values():
            category = product_data.get('category')
            if category:
                categories.add(category)
        return sorted(list(categories))
    
    def get_products_stats(self) -> Dict[str, Any]:
        """
        Get products statistics
        
        Returns:
            Dictionary with product statistics
        """
        total_products = len(self.products)
        categories = self.get_categories()
        featured_count = sum(1 for p in self.products.values() if p.get('featured', False))
        
        # Price statistics
        prices = [float(p.get('price', 0)) for p in self.products.values() if p.get('price')]
        avg_price = sum(prices) / len(prices) if prices else 0
        
        return {
            'total_products': total_products,
            'categories_count': len(categories),
            'featured_products': featured_count,
            'average_price': round(avg_price, 2),
            'categories': categories
        }
    
    def export_products(self, file_path: str) -> bool:
        """
        Export products to JSON file
        
        Args:
            file_path: Path to save export file
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(self.products, f, indent=2, ensure_ascii=False)
            self.logger.info(f"Exported products to {file_path}")
            return True
        except Exception as e:
            self.logger.error(f"Failed to export products: {e}")
            return False
    
    def import_products(self, file_path: str) -> Tuple[bool, int]:
        """
        Import products from JSON file
        
        Args:
            file_path: Path to import file
            
        Returns:
            Tuple of (success, imported_count)
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                imported_products = json.load(f)
            
            imported_count = 0
            for product_id, product_data in imported_products.items():
                if product_id not in self.products:
                    self.products[product_id] = product_data
                    imported_count += 1
            
            if self._save_products():
                self.logger.info(f"Imported {imported_count} products from {file_path}")
                return True, imported_count
            else:
                return False, 0
                
        except Exception as e:
            self.logger.error(f"Failed to import products: {e}")
            return False, 0


def main():
    """Test product manager"""
    manager = ProductManager()
    
    # Test adding a product
    test_product = {
        'name': 'קרם לחות מתקדם',
        'description': 'קרם לחות מתקדם לעור הפנים',
        'price': 89.90,
        'category': 'קוסמטיקה',
        'featured': True
    }
    
    success, errors = manager.add_product(test_product)
    print(f"Added product: {success}, Errors: {errors}")
    
    # Test getting products
    products = manager.get_all_products()
    print(f"Total products: {len(products)}")
    
    # Test getting stats
    stats = manager.get_products_stats()
    print(f"Products stats: {stats}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Image Processor Module
======================

Process and manipulate images.
"""

import os
from pathlib import Path
from typing import Dict, List, Optional, Any, Tuple
from datetime import datetime
from core.config import ConfigManager
from utils.logger import Logger
from utils.helpers import Helpers


class ImageProcessor:
    """Process and manipulate images"""
    
    def __init__(self, config_manager: Optional[ConfigManager] = None):
        self.config = config_manager or ConfigManager()
        self.logger = Logger.get_logger(__name__)
        self.helpers = Helpers()
        
        # Set up paths
        self.base_dir = Path(self.config.get('media.base_dir', '.'))
        self.media_dir = self.base_dir / "dist" / "media"
        self.images_dir = self.media_dir / "images"
        self.processed_dir = self.media_dir / "processed"
        
        # Ensure directories exist
        self.processed_dir.mkdir(parents=True, exist_ok=True)
        
        # Configuration
        self.compression_enabled = self.config.get('media.compression_enabled', True)
        self.quality = self.config.get('media.image_quality', 85)
        self.max_width = self.config.get('media.max_image_width', 1920)
        self.max_height = self.config.get('media.max_image_height', 1080)
    
    def resize_image(self, image_path: str, width: int, height: int, 
                    output_path: Optional[str] = None) -> Tuple[bool, str, str]:
        """
        Resize an image
        
        Args:
            image_path: Path to the input image
            width: Target width
            height: Target height
            output_path: Output path (optional)
            
        Returns:
            Tuple of (success, message, output_path)
        """
        try:
            from PIL import Image
            
            input_path = Path(image_path)
            if not input_path.exists():
                return False, "Image file not found", ""
            
            # Open image
            with Image.open(input_path) as img:
                # Convert to RGB if necessary
                if img.mode in ('RGBA', 'LA', 'P'):
                    img = img.convert('RGB')
                
                # Resize image
                resized_img = img.resize((width, height), Image.Resampling.LANCZOS)
                
                # Determine output path
                if output_path:
                    output_file = Path(output_path)
                else:
                    output_file = self.processed_dir / f"resized_{width}x{height}_{input_path.name}"
                
                # Save image
                resized_img.save(output_file, 'JPEG', quality=self.quality, optimize=True)
                
                self.logger.info(f"Resized image: {input_path.name} -> {output_file.name}")
                return True, "Image resized successfully", str(output_file)
                
        except ImportError:
            return False, "PIL (Pillow) library not installed", ""
        except Exception as e:
            self.logger.error(f"Failed to resize image {image_path}: {e}")
            return False, f"Resize failed: {str(e)}", ""
    
    def compress_image(self, image_path: str, quality: Optional[int] = None,
                     output_path: Optional[str] = None) -> Tuple[bool, str, str]:
        """
        Compress an image
        
        Args:
            image_path: Path to the input image
            quality: Compression quality (1-100)
            output_path: Output path (optional)
            
        Returns:
            Tuple of (success, message, output_path)
        """
        try:
            from PIL import Image
            
            input_path = Path(image_path)
            if not input_path.exists():
                return False, "Image file not found", ""
            
            quality = quality or self.quality
            
            # Open image
            with Image.open(input_path) as img:
                # Convert to RGB if necessary
                if img.mode in ('RGBA', 'LA', 'P'):
                    img = img.convert('RGB')
                
                # Determine output path
                if output_path:
                    output_file = Path(output_path)
                else:
                    output_file = self.processed_dir / f"compressed_{input_path.name}"
                
                # Save with compression
                img.save(output_file, 'JPEG', quality=quality, optimize=True)
                
                # Get file sizes
                original_size = input_path.stat().st_size
                compressed_size = output_file.stat().st_size
                compression_ratio = (1 - compressed_size / original_size) * 100
                
                self.logger.info(f"Compressed image: {input_path.name} ({compression_ratio:.1f}% reduction)")
                return True, f"Image compressed successfully ({compression_ratio:.1f}% reduction)", str(output_file)
                
        except ImportError:
            return False, "PIL (Pillow) library not installed", ""
        except Exception as e:
            self.logger.error(f"Failed to compress image {image_path}: {e}")
            return False, f"Compression failed: {str(e)}", ""
    
    def create_thumbnail(self, image_path: str, size: int = 150,
                        output_path: Optional[str] = None) -> Tuple[bool, str, str]:
        """
        Create a thumbnail of an image
        
        Args:
            image_path: Path to the input image
            size: Thumbnail size (square)
            output_path: Output path (optional)
            
        Returns:
            Tuple of (success, message, output_path)
        """
        try:
            from PIL import Image
            
            input_path = Path(image_path)
            if not input_path.exists():
                return False, "Image file not found", ""
            
            # Open image
            with Image.open(input_path) as img:
                # Convert to RGB if necessary
                if img.mode in ('RGBA', 'LA', 'P'):
                    img = img.convert('RGB')
                
                # Create thumbnail
                img.thumbnail((size, size), Image.Resampling.LANCZOS)
                
                # Determine output path
                if output_path:
                    output_file = Path(output_path)
                else:
                    output_file = self.processed_dir / f"thumb_{size}_{input_path.name}"
                
                # Save thumbnail
                img.save(output_file, 'JPEG', quality=self.quality, optimize=True)
                
                self.logger.info(f"Created thumbnail: {input_path.name} -> {output_file.name}")
                return True, "Thumbnail created successfully", str(output_file)
                
        except ImportError:
            return False, "PIL (Pillow) library not installed", ""
        except Exception as e:
            self.logger.error(f"Failed to create thumbnail {image_path}: {e}")
            return False, f"Thumbnail creation failed: {str(e)}", ""
    
    def get_image_info(self, image_path: str) -> Optional[Dict[str, Any]]:
        """
        Get information about an image
        
        Args:
            image_path: Path to the image file
            
        Returns:
            Image information dictionary or None if not found
        """
        try:
            from PIL import Image
            
            input_path = Path(image_path)
            if not input_path.exists():
                return None
            
            with Image.open(input_path) as img:
                return {
                    'filename': input_path.name,
                    'file_path': str(input_path),
                    'file_size': input_path.stat().st_size,
                    'width': img.width,
                    'height': img.height,
                    'mode': img.mode,
                    'format': img.format,
                    'has_transparency': img.mode in ('RGBA', 'LA', 'P'),
                    'aspect_ratio': img.width / img.height if img.height > 0 else 0
                }
                
        except ImportError:
            self.logger.error("PIL (Pillow) library not installed")
            return None
        except Exception as e:
            self.logger.error(f"Failed to get image info for {image_path}: {e}")
            return None
    
    def batch_process_images(self, image_paths: List[str], 
                           operation: str = 'compress',
                           **kwargs) -> Dict[str, Any]:
        """
        Process multiple images in batch
        
        Args:
            image_paths: List of image paths
            operation: Operation to perform (compress, resize, thumbnail)
            **kwargs: Additional parameters for the operation
            
        Returns:
            Dictionary with processing results
        """
        results = {
            'total': len(image_paths),
            'successful': 0,
            'failed': 0,
            'results': []
        }
        
        for image_path in image_paths:
            try:
                if operation == 'compress':
                    success, message, output_path = self.compress_image(image_path, **kwargs)
                elif operation == 'resize':
                    success, message, output_path = self.resize_image(image_path, **kwargs)
                elif operation == 'thumbnail':
                    success, message, output_path = self.create_thumbnail(image_path, **kwargs)
                else:
                    success, message, output_path = False, f"Unknown operation: {operation}", ""
                
                results['results'].append({
                    'input_path': image_path,
                    'success': success,
                    'message': message,
                    'output_path': output_path
                })
                
                if success:
                    results['successful'] += 1
                else:
                    results['failed'] += 1
                    
            except Exception as e:
                results['results'].append({
                    'input_path': image_path,
                    'success': False,
                    'message': f"Processing error: {str(e)}",
                    'output_path': ""
                })
                results['failed'] += 1
        
        self.logger.info(f"Batch processing completed: {results['successful']}/{results['total']} successful")
        return results
    
    def optimize_image(self, image_path: str, 
                      max_width: Optional[int] = None,
                      max_height: Optional[int] = None,
                      quality: Optional[int] = None) -> Tuple[bool, str, str]:
        """
        Optimize an image (resize and compress)
        
        Args:
            image_path: Path to the input image
            max_width: Maximum width
            max_height: Maximum height
            quality: Compression quality
            
        Returns:
            Tuple of (success, message, output_path)
        """
        try:
            from PIL import Image
            
            input_path = Path(image_path)
            if not input_path.exists():
                return False, "Image file not found", ""
            
            max_width = max_width or self.max_width
            max_height = max_height or self.max_height
            quality = quality or self.quality
            
            # Open image
            with Image.open(input_path) as img:
                # Convert to RGB if necessary
                if img.mode in ('RGBA', 'LA', 'P'):
                    img = img.convert('RGB')
                
                # Calculate new dimensions
                original_width, original_height = img.size
                
                if original_width <= max_width and original_height <= max_height:
                    # No resizing needed
                    new_width, new_height = original_width, original_height
                else:
                    # Calculate aspect ratio preserving dimensions
                    ratio = min(max_width / original_width, max_height / original_height)
                    new_width = int(original_width * ratio)
                    new_height = int(original_height * ratio)
                
                # Resize if needed
                if new_width != original_width or new_height != original_height:
                    img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
                
                # Determine output path
                output_file = self.processed_dir / f"optimized_{input_path.name}"
                
                # Save optimized image
                img.save(output_file, 'JPEG', quality=quality, optimize=True)
                
                # Get file sizes
                original_size = input_path.stat().st_size
                optimized_size = output_file.stat().st_size
                reduction = (1 - optimized_size / original_size) * 100
                
                self.logger.info(f"Optimized image: {input_path.name} ({reduction:.1f}% reduction)")
                return True, f"Image optimized successfully ({reduction:.1f}% reduction)", str(output_file)
                
        except ImportError:
            return False, "PIL (Pillow) library not installed", ""
        except Exception as e:
            self.logger.error(f"Failed to optimize image {image_path}: {e}")
            return False, f"Optimization failed: {str(e)}", ""


def main():
    """Test image processor"""
    processor = ImageProcessor()
    
    # Test image info
    test_image = "test_image.jpg"
    if os.path.exists(test_image):
        info = processor.get_image_info(test_image)
        print(f"Image info: {info}")
    
    print("Image processor test completed")


if __name__ == "__main__":
    main()

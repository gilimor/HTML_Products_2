#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Video Processor Module
======================

Process and manipulate videos.
"""

import os
import subprocess
from pathlib import Path
from typing import Dict, List, Optional, Any, Tuple
from datetime import datetime
from core.config import ConfigManager
from utils.logger import Logger
from utils.helpers import Helpers


class VideoProcessor:
    """Process and manipulate videos"""
    
    def __init__(self, config_manager: Optional[ConfigManager] = None):
        self.config = config_manager or ConfigManager()
        self.logger = Logger.get_logger(__name__)
        self.helpers = Helpers()
        
        # Set up paths
        self.base_dir = Path(self.config.get('media.base_dir', '.'))
        self.media_dir = self.base_dir / "dist" / "media"
        self.videos_dir = self.media_dir / "videos"
        self.processed_dir = self.media_dir / "processed"
        
        # Ensure directories exist
        self.processed_dir.mkdir(parents=True, exist_ok=True)
        
        # Configuration
        self.compression_enabled = self.config.get('media.compression_enabled', True)
        self.max_width = self.config.get('media.max_video_width', 1920)
        self.max_height = self.config.get('media.max_video_height', 1080)
        self.max_bitrate = self.config.get('media.max_video_bitrate', '2000k')
    
    def get_video_info(self, video_path: str) -> Optional[Dict[str, Any]]:
        """
        Get information about a video
        
        Args:
            video_path: Path to the video file
            
        Returns:
            Video information dictionary or None if not found
        """
        try:
            input_path = Path(video_path)
            if not input_path.exists():
                return None
            
            # Use ffprobe to get video information
            cmd = [
                'ffprobe',
                '-v', 'quiet',
                '-print_format', 'json',
                '-show_format',
                '-show_streams',
                str(input_path)
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
            
            if result.returncode != 0:
                self.logger.error(f"ffprobe failed: {result.stderr}")
                return None
            
            import json
            data = json.loads(result.stdout)
            
            # Extract video stream information
            video_stream = None
            for stream in data.get('streams', []):
                if stream.get('codec_type') == 'video':
                    video_stream = stream
                    break
            
            if not video_stream:
                return None
            
            # Extract audio stream information
            audio_stream = None
            for stream in data.get('streams', []):
                if stream.get('codec_type') == 'audio':
                    audio_stream = stream
                    break
            
            format_info = data.get('format', {})
            
            return {
                'filename': input_path.name,
                'file_path': str(input_path),
                'file_size': input_path.stat().st_size,
                'duration': float(format_info.get('duration', 0)),
                'width': int(video_stream.get('width', 0)),
                'height': int(video_stream.get('height', 0)),
                'fps': eval(video_stream.get('r_frame_rate', '0/1')),
                'codec': video_stream.get('codec_name', ''),
                'bitrate': int(format_info.get('bit_rate', 0)),
                'has_audio': audio_stream is not None,
                'audio_codec': audio_stream.get('codec_name', '') if audio_stream else None,
                'aspect_ratio': int(video_stream.get('width', 0)) / int(video_stream.get('height', 0)) if video_stream.get('height', 0) > 0 else 0
            }
            
        except subprocess.TimeoutExpired:
            self.logger.error(f"ffprobe timeout for {video_path}")
            return None
        except Exception as e:
            self.logger.error(f"Failed to get video info for {video_path}: {e}")
            return None
    
    def compress_video(self, video_path: str, 
                      output_path: Optional[str] = None,
                      quality: str = 'medium') -> Tuple[bool, str, str]:
        """
        Compress a video
        
        Args:
            video_path: Path to the input video
            output_path: Output path (optional)
            quality: Compression quality (low, medium, high)
            
        Returns:
            Tuple of (success, message, output_path)
        """
        try:
            input_path = Path(video_path)
            if not input_path.exists():
                return False, "Video file not found", ""
            
            # Determine output path
            if output_path:
                output_file = Path(output_path)
            else:
                output_file = self.processed_dir / f"compressed_{input_path.name}"
            
            # Quality settings
            quality_settings = {
                'low': {'crf': '28', 'preset': 'fast'},
                'medium': {'crf': '23', 'preset': 'medium'},
                'high': {'crf': '18', 'preset': 'slow'}
            }
            
            settings = quality_settings.get(quality, quality_settings['medium'])
            
            # Build ffmpeg command
            cmd = [
                'ffmpeg',
                '-i', str(input_path),
                '-c:v', 'libx264',
                '-crf', settings['crf'],
                '-preset', settings['preset'],
                '-c:a', 'aac',
                '-b:a', '128k',
                '-movflags', '+faststart',
                '-y',  # Overwrite output file
                str(output_file)
            ]
            
            # Run ffmpeg
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
            
            if result.returncode != 0:
                return False, f"Compression failed: {result.stderr}", ""
            
            # Get file sizes
            original_size = input_path.stat().st_size
            compressed_size = output_file.stat().st_size
            reduction = (1 - compressed_size / original_size) * 100
            
            self.logger.info(f"Compressed video: {input_path.name} ({reduction:.1f}% reduction)")
            return True, f"Video compressed successfully ({reduction:.1f}% reduction)", str(output_file)
            
        except subprocess.TimeoutExpired:
            return False, "Compression timeout", ""
        except Exception as e:
            self.logger.error(f"Failed to compress video {video_path}: {e}")
            return False, f"Compression failed: {str(e)}", ""
    
    def resize_video(self, video_path: str, width: int, height: int,
                    output_path: Optional[str] = None) -> Tuple[bool, str, str]:
        """
        Resize a video
        
        Args:
            video_path: Path to the input video
            width: Target width
            height: Target height
            output_path: Output path (optional)
            
        Returns:
            Tuple of (success, message, output_path)
        """
        try:
            input_path = Path(video_path)
            if not input_path.exists():
                return False, "Video file not found", ""
            
            # Determine output path
            if output_path:
                output_file = Path(output_path)
            else:
                output_file = self.processed_dir / f"resized_{width}x{height}_{input_path.name}"
            
            # Build ffmpeg command
            cmd = [
                'ffmpeg',
                '-i', str(input_path),
                '-vf', f'scale={width}:{height}',
                '-c:v', 'libx264',
                '-preset', 'medium',
                '-c:a', 'aac',
                '-y',  # Overwrite output file
                str(output_file)
            ]
            
            # Run ffmpeg
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
            
            if result.returncode != 0:
                return False, f"Resize failed: {result.stderr}", ""
            
            self.logger.info(f"Resized video: {input_path.name} -> {width}x{height}")
            return True, "Video resized successfully", str(output_file)
            
        except subprocess.TimeoutExpired:
            return False, "Resize timeout", ""
        except Exception as e:
            self.logger.error(f"Failed to resize video {video_path}: {e}")
            return False, f"Resize failed: {str(e)}", ""
    
    def create_thumbnail(self, video_path: str, time_offset: str = '00:00:01',
                        output_path: Optional[str] = None) -> Tuple[bool, str, str]:
        """
        Create a thumbnail from a video
        
        Args:
            video_path: Path to the input video
            time_offset: Time offset for thumbnail (HH:MM:SS)
            output_path: Output path (optional)
            
        Returns:
            Tuple of (success, message, output_path)
        """
        try:
            input_path = Path(video_path)
            if not input_path.exists():
                return False, "Video file not found", ""
            
            # Determine output path
            if output_path:
                output_file = Path(output_path)
            else:
                output_file = self.processed_dir / f"thumb_{input_path.stem}.jpg"
            
            # Build ffmpeg command
            cmd = [
                'ffmpeg',
                '-i', str(input_path),
                '-ss', time_offset,
                '-vframes', '1',
                '-q:v', '2',
                '-y',  # Overwrite output file
                str(output_file)
            ]
            
            # Run ffmpeg
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
            
            if result.returncode != 0:
                return False, f"Thumbnail creation failed: {result.stderr}", ""
            
            self.logger.info(f"Created thumbnail: {input_path.name} -> {output_file.name}")
            return True, "Thumbnail created successfully", str(output_file)
            
        except subprocess.TimeoutExpired:
            return False, "Thumbnail creation timeout", ""
        except Exception as e:
            self.logger.error(f"Failed to create thumbnail {video_path}: {e}")
            return False, f"Thumbnail creation failed: {str(e)}", ""
    
    def convert_format(self, video_path: str, output_format: str = 'mp4',
                      output_path: Optional[str] = None) -> Tuple[bool, str, str]:
        """
        Convert video to different format
        
        Args:
            video_path: Path to the input video
            output_format: Target format (mp4, webm, avi, etc.)
            output_path: Output path (optional)
            
        Returns:
            Tuple of (success, message, output_path)
        """
        try:
            input_path = Path(video_path)
            if not input_path.exists():
                return False, "Video file not found", ""
            
            # Determine output path
            if output_path:
                output_file = Path(output_path)
            else:
                output_file = self.processed_dir / f"{input_path.stem}.{output_format}"
            
            # Build ffmpeg command
            cmd = [
                'ffmpeg',
                '-i', str(input_path),
                '-c:v', 'libx264',
                '-c:a', 'aac',
                '-y',  # Overwrite output file
                str(output_file)
            ]
            
            # Run ffmpeg
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
            
            if result.returncode != 0:
                return False, f"Conversion failed: {result.stderr}", ""
            
            self.logger.info(f"Converted video: {input_path.name} -> {output_file.name}")
            return True, "Video converted successfully", str(output_file)
            
        except subprocess.TimeoutExpired:
            return False, "Conversion timeout", ""
        except Exception as e:
            self.logger.error(f"Failed to convert video {video_path}: {e}")
            return False, f"Conversion failed: {str(e)}", ""
    
    def optimize_video(self, video_path: str,
                      max_width: Optional[int] = None,
                      max_height: Optional[int] = None,
                      max_bitrate: Optional[str] = None) -> Tuple[bool, str, str]:
        """
        Optimize a video (resize and compress)
        
        Args:
            video_path: Path to the input video
            max_width: Maximum width
            max_height: Maximum height
            max_bitrate: Maximum bitrate
            
        Returns:
            Tuple of (success, message, output_path)
        """
        try:
            input_path = Path(video_path)
            if not input_path.exists():
                return False, "Video file not found", ""
            
            max_width = max_width or self.max_width
            max_height = max_height or self.max_height
            max_bitrate = max_bitrate or self.max_bitrate
            
            # Get video info
            video_info = self.get_video_info(video_path)
            if not video_info:
                return False, "Could not get video information", ""
            
            # Calculate new dimensions
            original_width = video_info['width']
            original_height = video_info['height']
            
            if original_width <= max_width and original_height <= max_height:
                # No resizing needed
                scale_filter = ""
            else:
                # Calculate aspect ratio preserving dimensions
                ratio = min(max_width / original_width, max_height / original_height)
                new_width = int(original_width * ratio)
                new_height = int(original_height * ratio)
                scale_filter = f"scale={new_width}:{new_height}"
            
            # Determine output path
            output_file = self.processed_dir / f"optimized_{input_path.name}"
            
            # Build ffmpeg command
            cmd = [
                'ffmpeg',
                '-i', str(input_path),
                '-c:v', 'libx264',
                '-preset', 'medium',
                '-crf', '23',
                '-maxrate', max_bitrate,
                '-bufsize', f"{int(max_bitrate[:-1]) * 2}k",
                '-c:a', 'aac',
                '-b:a', '128k',
                '-movflags', '+faststart',
                '-y'  # Overwrite output file
            ]
            
            if scale_filter:
                cmd.insert(-1, '-vf')
                cmd.insert(-1, scale_filter)
            
            cmd.append(str(output_file))
            
            # Run ffmpeg
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
            
            if result.returncode != 0:
                return False, f"Optimization failed: {result.stderr}", ""
            
            # Get file sizes
            original_size = input_path.stat().st_size
            optimized_size = output_file.stat().st_size
            reduction = (1 - optimized_size / original_size) * 100
            
            self.logger.info(f"Optimized video: {input_path.name} ({reduction:.1f}% reduction)")
            return True, f"Video optimized successfully ({reduction:.1f}% reduction)", str(output_file)
            
        except subprocess.TimeoutExpired:
            return False, "Optimization timeout", ""
        except Exception as e:
            self.logger.error(f"Failed to optimize video {video_path}: {e}")
            return False, f"Optimization failed: {str(e)}", ""
    
    def batch_process_videos(self, video_paths: List[str], 
                           operation: str = 'compress',
                           **kwargs) -> Dict[str, Any]:
        """
        Process multiple videos in batch
        
        Args:
            video_paths: List of video paths
            operation: Operation to perform (compress, resize, convert, optimize)
            **kwargs: Additional parameters for the operation
            
        Returns:
            Dictionary with processing results
        """
        results = {
            'total': len(video_paths),
            'successful': 0,
            'failed': 0,
            'results': []
        }
        
        for video_path in video_paths:
            try:
                if operation == 'compress':
                    success, message, output_path = self.compress_video(video_path, **kwargs)
                elif operation == 'resize':
                    success, message, output_path = self.resize_video(video_path, **kwargs)
                elif operation == 'convert':
                    success, message, output_path = self.convert_format(video_path, **kwargs)
                elif operation == 'optimize':
                    success, message, output_path = self.optimize_video(video_path, **kwargs)
                else:
                    success, message, output_path = False, f"Unknown operation: {operation}", ""
                
                results['results'].append({
                    'input_path': video_path,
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
                    'input_path': video_path,
                    'success': False,
                    'message': f"Processing error: {str(e)}",
                    'output_path': ""
                })
                results['failed'] += 1
        
        self.logger.info(f"Batch processing completed: {results['successful']}/{results['total']} successful")
        return results


def main():
    """Test video processor"""
    processor = VideoProcessor()
    
    # Test video info
    test_video = "test_video.mp4"
    if os.path.exists(test_video):
        info = processor.get_video_info(test_video)
        print(f"Video info: {info}")
    
    print("Video processor test completed")


if __name__ == "__main__":
    main()

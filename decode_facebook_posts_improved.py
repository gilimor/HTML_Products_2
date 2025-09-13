#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Facebook Posts Decoder and Analyzer - Improved Version
Properly decodes Hebrew text from Facebook posts JSON export
"""

import json
import urllib.parse
from datetime import datetime
import re

def decode_hebrew_text(encoded_text):
    """Decode URL-encoded Hebrew text properly"""
    try:
        # The text appears to be UTF-8 encoded bytes represented as Unicode escape sequences
        # First, try to decode the Unicode escape sequences
        if '\\u' in encoded_text:
            # Handle Unicode escape sequences
            decoded = encoded_text.encode().decode('unicode_escape')
        else:
            decoded = encoded_text
        
        # Then try URL decoding
        decoded = urllib.parse.unquote(decoded)
        
        return decoded
    except Exception as e:
        print(f"Error decoding text: {e}")
        return encoded_text

def analyze_facebook_posts(json_file_path):
    """Analyze Facebook posts from JSON file"""
    print(f"Analyzing Facebook posts from: {json_file_path}")
    print("=" * 60)
    
    try:
        with open(json_file_path, 'r', encoding='utf-8') as f:
            posts = json.load(f)
        
        print(f"Total posts found: {len(posts)}")
        print()
        
        # Analyze first 10 posts in detail
        for i, post in enumerate(posts[:10]):
            print(f"--- Post {i+1} ---")
            
            # Decode timestamp
            timestamp = post.get('timestamp', 0)
            if timestamp:
                date_str = datetime.fromtimestamp(timestamp).strftime('%Y-%m-%d %H:%M:%S')
                print(f"Date: {date_str}")
            
            # Decode title
            title = post.get('title', '')
            if title:
                decoded_title = decode_hebrew_text(title)
                print(f"Title: {decoded_title}")
            
            # Check attachments
            attachments = post.get('attachments', [])
            if attachments:
                print("Attachments:")
                for att in attachments:
                    data = att.get('data', [])
                    for item in data:
                        external_context = item.get('external_context', {})
                        url = external_context.get('url', '')
                        if url:
                            print(f"  URL: {url}")
            
            # Check for post content
            data = post.get('data', [])
            for item in data:
                if isinstance(item, dict):
                    for key, value in item.items():
                        if key != 'update_timestamp' and value:
                            print(f"{key}: {value}")
            
            print()
        
        # Count posts by year
        year_counts = {}
        for post in posts:
            timestamp = post.get('timestamp', 0)
            if timestamp:
                year = datetime.fromtimestamp(timestamp).year
                year_counts[year] = year_counts.get(year, 0) + 1
        
        print("Posts by year:")
        for year in sorted(year_counts.keys()):
            print(f"  {year}: {year_counts[year]} posts")
        
        # Look for posts with actual content (not just external links)
        content_posts = []
        for post in posts:
            data = post.get('data', [])
            for item in data:
                if isinstance(item, dict) and any(key for key in item.keys() if key not in ['update_timestamp']):
                    content_posts.append(post)
                    break
        
        print(f"\nPosts with actual content: {len(content_posts)}")
        
        # Show some content posts with better decoding
        print("\nSample content posts (with better Hebrew decoding):")
        for i, post in enumerate(content_posts[:5]):
            print(f"--- Content Post {i+1} ---")
            timestamp = post.get('timestamp', 0)
            if timestamp:
                date_str = datetime.fromtimestamp(timestamp).strftime('%Y-%m-%d %H:%M:%S')
                print(f"Date: {date_str}")
            
            title = post.get('title', '')
            if title:
                decoded_title = decode_hebrew_text(title)
                print(f"Title: {decoded_title}")
            
            data = post.get('data', [])
            for item in data:
                if isinstance(item, dict):
                    for key, value in item.items():
                        if key != 'update_timestamp' and value:
                            if isinstance(value, str) and ('\\u' in value or '%' in value):
                                decoded_value = decode_hebrew_text(value)
                                print(f"{key}: {decoded_value}")
                            else:
                                print(f"{key}: {value}")
            print()
        
        # Look for posts with different types of content
        print("\nAnalyzing post types:")
        instagram_posts = 0
        facebook_posts = 0
        other_posts = 0
        
        for post in posts:
            attachments = post.get('attachments', [])
            for att in attachments:
                data = att.get('data', [])
                for item in data:
                    external_context = item.get('external_context', {})
                    url = external_context.get('url', '')
                    if 'instagram.com' in url:
                        instagram_posts += 1
                    elif 'facebook.com' in url or 'fb.me' in url:
                        facebook_posts += 1
                    else:
                        other_posts += 1
        
        print(f"Instagram cross-posts: {instagram_posts}")
        print(f"Facebook posts: {facebook_posts}")
        print(f"Other posts: {other_posts}")
        
    except Exception as e:
        print(f"Error analyzing posts: {e}")

if __name__ == "__main__":
    json_file = r"C:\Limor Shaked Products\HTML_Products\Facebook posts\facebook-limorshakked-11_09_2025-TgTG1qGz\this_profile's_activity_across_facebook\posts\profile_posts_1.json"
    analyze_facebook_posts(json_file)

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Facebook Posts Decoder and Analyzer - Final Version
Properly decodes Hebrew text from Facebook posts JSON export
"""

import json
import urllib.parse
from datetime import datetime
import codecs
import re

def decode_hebrew_text(encoded_text):
    """Decode Hebrew text from various encodings"""
    try:
        # The text appears to be UTF-8 bytes represented as Unicode escape sequences
        if '\\u' in encoded_text:
            # First decode Unicode escape sequences
            try:
                decoded = codecs.decode(encoded_text, 'unicode_escape')
            except:
                decoded = encoded_text
        else:
            decoded = encoded_text
        
        # Try to decode as UTF-8 if it looks like bytes
        try:
            if isinstance(decoded, str):
                # Check if it's actually UTF-8 bytes represented as a string
                decoded_bytes = decoded.encode('latin-1')
                decoded = decoded_bytes.decode('utf-8')
        except:
            pass
        
        # Try URL decoding
        try:
            decoded = urllib.parse.unquote(decoded)
        except:
            pass
        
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
        
        # Show a few examples with different decoding attempts
        print("Sample posts with different decoding attempts:")
        for i, post in enumerate(posts[:5]):
            print(f"--- Post {i+1} ---")
            
            timestamp = post.get('timestamp', 0)
            if timestamp:
                date_str = datetime.fromtimestamp(timestamp).strftime('%Y-%m-%d %H:%M:%S')
                print(f"Date: {date_str}")
            
            title = post.get('title', '')
            if title:
                print(f"Original title: {title}")
                decoded_title = decode_hebrew_text(title)
                print(f"Decoded title: {decoded_title}")
                
                # Try alternative decoding
                try:
                    # The text might be UTF-8 bytes encoded as Latin-1
                    alt_decoded = title.encode('latin-1').decode('utf-8')
                    print(f"Alternative decode: {alt_decoded}")
                except:
                    pass
            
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
        
        # Look for posts with actual content
        content_posts = []
        for post in posts:
            data = post.get('data', [])
            for item in data:
                if isinstance(item, dict) and any(key for key in item.keys() if key not in ['update_timestamp']):
                    content_posts.append(post)
                    break
        
        print(f"\nPosts with actual content: {len(content_posts)}")
        
        # Analyze post types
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
        
        print(f"\nPost types:")
        print(f"Instagram cross-posts: {instagram_posts}")
        print(f"Facebook posts: {facebook_posts}")
        print(f"Other posts: {other_posts}")
        
        # Look for posts with different content types
        print(f"\nAnalyzing content types...")
        text_posts = 0
        link_posts = 0
        media_posts = 0
        
        for post in posts:
            data = post.get('data', [])
            has_text = False
            has_links = False
            has_media = False
            
            for item in data:
                if isinstance(item, dict):
                    for key, value in item.items():
                        if key != 'update_timestamp' and value:
                            if 'post' in key.lower() or 'text' in key.lower():
                                has_text = True
                            if 'http' in str(value):
                                has_links = True
                            if 'media' in key.lower() or 'image' in key.lower():
                                has_media = True
            
            if has_text:
                text_posts += 1
            if has_links:
                link_posts += 1
            if has_media:
                media_posts += 1
        
        print(f"Text posts: {text_posts}")
        print(f"Link posts: {link_posts}")
        print(f"Media posts: {media_posts}")
        
    except Exception as e:
        print(f"Error analyzing posts: {e}")

if __name__ == "__main__":
    json_file = r"C:\Limor Shaked Products\HTML_Products\Facebook posts\facebook-limorshakked-11_09_2025-TgTG1qGz\this_profile's_activity_across_facebook\posts\profile_posts_1.json"
    analyze_facebook_posts(json_file)

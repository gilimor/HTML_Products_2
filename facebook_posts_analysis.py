#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Facebook Posts Comprehensive Analysis
Analyzes Limor Shaked's Facebook posts data for content marketing insights
"""

import json
import urllib.parse
from datetime import datetime
import codecs
import re
from collections import Counter

def decode_hebrew_text(encoded_text):
    """Decode Hebrew text from various encodings"""
    try:
        if '\\u' in encoded_text:
            try:
                decoded = codecs.decode(encoded_text, 'unicode_escape')
            except:
                decoded = encoded_text
        else:
            decoded = encoded_text
        
        try:
            if isinstance(decoded, str):
                decoded_bytes = decoded.encode('latin-1')
                decoded = decoded_bytes.decode('utf-8')
        except:
            pass
        
        try:
            decoded = urllib.parse.unquote(decoded)
        except:
            pass
        
        return decoded
    except Exception as e:
        return encoded_text

def analyze_facebook_posts_comprehensive(json_file_path):
    """Comprehensive analysis of Facebook posts"""
    print("=" * 80)
    print("FACEBOOK POSTS COMPREHENSIVE ANALYSIS")
    print("=" * 80)
    
    try:
        with open(json_file_path, 'r', encoding='utf-8') as f:
            posts = json.load(f)
        
        print(f"📊 Total posts analyzed: {len(posts):,}")
        print()
        
        # Basic statistics
        print("📈 POSTING FREQUENCY BY YEAR:")
        print("-" * 40)
        year_counts = {}
        for post in posts:
            timestamp = post.get('timestamp', 0)
            if timestamp:
                year = datetime.fromtimestamp(timestamp).year
                year_counts[year] = year_counts.get(year, 0) + 1
        
        for year in sorted(year_counts.keys()):
            posts_count = year_counts[year]
            bar = "█" * (posts_count // 10)  # Visual bar
            print(f"{year}: {posts_count:4d} posts {bar}")
        
        print()
        
        # Post types analysis
        print("🔗 POST TYPES ANALYSIS:")
        print("-" * 40)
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
        
        total_posts = len(posts)
        print(f"Instagram cross-posts: {instagram_posts:,} ({instagram_posts/total_posts*100:.1f}%)")
        print(f"Facebook posts: {facebook_posts:,} ({facebook_posts/total_posts*100:.1f}%)")
        print(f"Other posts: {other_posts:,} ({other_posts/total_posts*100:.1f}%)")
        print()
        
        # Content analysis
        print("📝 CONTENT ANALYSIS:")
        print("-" * 40)
        content_posts = []
        text_posts = 0
        link_posts = 0
        
        for post in posts:
            data = post.get('data', [])
            has_content = False
            has_text = False
            has_links = False
            
            for item in data:
                if isinstance(item, dict):
                    for key, value in item.items():
                        if key != 'update_timestamp' and value:
                            has_content = True
                            if 'post' in key.lower() or 'text' in key.lower():
                                has_text = True
                            if 'http' in str(value):
                                has_links = True
            
            if has_content:
                content_posts.append(post)
            if has_text:
                text_posts += 1
            if has_links:
                link_posts += 1
        
        print(f"Posts with actual content: {len(content_posts):,} ({len(content_posts)/total_posts*100:.1f}%)")
        print(f"Text posts: {text_posts:,} ({text_posts/total_posts*100:.1f}%)")
        print(f"Link posts: {link_posts:,} ({link_posts/total_posts*100:.1f}%)")
        print()
        
        # Sample content posts with proper Hebrew decoding
        print("📋 SAMPLE CONTENT POSTS:")
        print("-" * 40)
        for i, post in enumerate(content_posts[:10]):
            timestamp = post.get('timestamp', 0)
            if timestamp:
                date_str = datetime.fromtimestamp(timestamp).strftime('%Y-%m-%d %H:%M:%S')
                print(f"\n{i+1}. Date: {date_str}")
            
            title = post.get('title', '')
            if title:
                decoded_title = decode_hebrew_text(title)
                print(f"   Title: {decoded_title}")
            
            data = post.get('data', [])
            for item in data:
                if isinstance(item, dict):
                    for key, value in item.items():
                        if key != 'update_timestamp' and value:
                            if isinstance(value, str) and ('\\u' in value or '%' in value):
                                decoded_value = decode_hebrew_text(value)
                                print(f"   {key}: {decoded_value}")
                            else:
                                print(f"   {key}: {value}")
        
        print()
        
        # Recent activity analysis
        print("📅 RECENT ACTIVITY (Last 30 posts):")
        print("-" * 40)
        recent_posts = sorted(posts, key=lambda x: x.get('timestamp', 0), reverse=True)[:30]
        
        for i, post in enumerate(recent_posts[:10]):
            timestamp = post.get('timestamp', 0)
            if timestamp:
                date_str = datetime.fromtimestamp(timestamp).strftime('%Y-%m-%d %H:%M:%S')
                print(f"{i+1:2d}. {date_str}")
                
                title = post.get('title', '')
                if title:
                    decoded_title = decode_hebrew_text(title)
                    print(f"     {decoded_title}")
        
        print()
        
        # Content themes analysis
        print("🎯 CONTENT THEMES ANALYSIS:")
        print("-" * 40)
        
        # Look for common Hebrew words in titles
        hebrew_words = []
        for post in posts:
            title = post.get('title', '')
            if title:
                decoded_title = decode_hebrew_text(title)
                # Extract Hebrew words (basic approach)
                words = re.findall(r'[\u0590-\u05FF]+', decoded_title)
                hebrew_words.extend(words)
        
        word_counts = Counter(hebrew_words)
        print("Most common Hebrew words in titles:")
        for word, count in word_counts.most_common(10):
            if len(word) > 2:  # Filter out very short words
                print(f"  {word}: {count}")
        
        print()
        
        # Engagement analysis (if available)
        print("📊 ENGAGEMENT ANALYSIS:")
        print("-" * 40)
        print("Note: This Facebook export format doesn't include engagement metrics")
        print("For engagement analysis, you would need to use Facebook's API or")
        print("export data that includes likes, comments, and shares.")
        
        print()
        print("=" * 80)
        print("ANALYSIS COMPLETE")
        print("=" * 80)
        
    except Exception as e:
        print(f"Error analyzing posts: {e}")

if __name__ == "__main__":
    json_file = r"C:\Limor Shaked Products\HTML_Products\Facebook posts\facebook-limorshakked-11_09_2025-TgTG1qGz\this_profile's_activity_across_facebook\posts\profile_posts_1.json"
    analyze_facebook_posts_comprehensive(json_file)

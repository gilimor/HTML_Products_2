#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Facebook Posts to CSV Database Converter
Converts Facebook posts JSON to detailed CSV database with all post information
"""

import json
import urllib.parse
from datetime import datetime
import codecs
import re
import csv
import os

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

def extract_post_data(post, post_index):
    """Extract all relevant data from a single post"""
    data = {
        'post_id': post_index + 1,
        'timestamp': post.get('timestamp', ''),
        'date': '',
        'time': '',
        'title': '',
        'title_decoded': '',
        'post_text': '',
        'post_text_decoded': '',
        'post_url': '',
        'media_type': '',
        'media_url_1': '',
        'media_url_2': '',
        'media_url_3': '',
        'media_url_4': '',
        'media_url_5': '',
        'external_url': '',
        'external_platform': '',
        'group_name': '',
        'post_type': '',
        'has_video': False,
        'has_image': False,
        'has_link': False,
        'word_count': 0,
        'hebrew_words': 0,
        'english_words': 0,
        'hashtags': '',
        'mentions': '',
        'raw_data': json.dumps(post, ensure_ascii=False)
    }
    
    # Decode timestamp to date and time
    timestamp = post.get('timestamp', 0)
    if timestamp:
        dt = datetime.fromtimestamp(timestamp)
        data['date'] = dt.strftime('%Y-%m-%d')
        data['time'] = dt.strftime('%H:%M:%S')
    
    # Decode title
    title = post.get('title', '')
    if title:
        data['title'] = title
        data['title_decoded'] = decode_hebrew_text(title)
    
    # Extract post content from data array
    post_data = post.get('data', [])
    for item in post_data:
        if isinstance(item, dict):
            for key, value in item.items():
                if key != 'update_timestamp' and value:
                    if 'post' in key.lower():
                        data['post_text'] = str(value)
                        data['post_text_decoded'] = decode_hebrew_text(str(value))
                        
                        # Count words
                        words = str(value).split()
                        data['word_count'] = len(words)
                        
                        # Count Hebrew and English words
                        hebrew_count = len(re.findall(r'[\u0590-\u05FF]+', str(value)))
                        english_count = len(re.findall(r'[a-zA-Z]+', str(value)))
                        data['hebrew_words'] = hebrew_count
                        data['english_words'] = english_count
                        
                        # Extract hashtags
                        hashtags = re.findall(r'#[\u0590-\u05FFa-zA-Z0-9_]+', str(value))
                        data['hashtags'] = ', '.join(hashtags)
                        
                        # Extract mentions
                        mentions = re.findall(r'@[\u0590-\u05FFa-zA-Z0-9_]+', str(value))
                        data['mentions'] = ', '.join(mentions)
    
    # Extract attachments and media
    attachments = post.get('attachments', [])
    media_urls = []
    
    for att in attachments:
        data_items = att.get('data', [])
        for item in data_items:
            # External context (links)
            external_context = item.get('external_context', {})
            url = external_context.get('url', '')
            if url:
                data['external_url'] = url
                if 'instagram.com' in url:
                    data['external_platform'] = 'Instagram'
                elif 'facebook.com' in url or 'fb.me' in url:
                    data['external_platform'] = 'Facebook'
                else:
                    data['external_platform'] = 'Other'
                data['has_link'] = True
            
            # Media data
            media_data = item.get('media', {})
            if media_data:
                media_uri = media_data.get('uri', '')
                if media_uri:
                    media_urls.append(media_uri)
            
            # Video data
            video_data = item.get('video', {})
            if video_data:
                video_uri = video_data.get('uri', '')
                if video_uri:
                    media_urls.append(video_uri)
                    data['has_video'] = True
                    data['media_type'] = 'Video'
            
            # Image data
            image_data = item.get('image', {})
            if image_data:
                image_uri = image_data.get('uri', '')
                if image_uri:
                    media_urls.append(image_uri)
                    data['has_image'] = True
                    if not data['media_type']:
                        data['media_type'] = 'Image'
    
    # Store media URLs in separate columns
    for i, url in enumerate(media_urls[:5]):  # Max 5 media items
        data[f'media_url_{i+1}'] = url
    
    # Determine post type based on content
    if data['has_video']:
        data['post_type'] = 'Video'
    elif data['has_image']:
        data['post_type'] = 'Image'
    elif data['has_link']:
        data['post_type'] = 'Link'
    elif data['post_text']:
        data['post_type'] = 'Text'
    else:
        data['post_type'] = 'Unknown'
    
    # Extract group name from title if present
    if 'בקבוצה:' in data['title_decoded']:
        group_match = re.search(r'בקבוצה:\s*([^.]*)', data['title_decoded'])
        if group_match:
            data['group_name'] = group_match.group(1).strip()
    
    return data

def convert_facebook_to_csv(json_file_path, output_csv_path):
    """Convert Facebook posts JSON to CSV database"""
    print("🔄 Converting Facebook posts to CSV database...")
    print(f"📁 Input file: {json_file_path}")
    print(f"📁 Output file: {output_csv_path}")
    print("=" * 60)
    
    try:
        # Load JSON data
        with open(json_file_path, 'r', encoding='utf-8') as f:
            posts = json.load(f)
        
        print(f"📊 Found {len(posts):,} posts to process")
        
        # Define CSV columns
        fieldnames = [
            'post_id', 'timestamp', 'date', 'time', 'title', 'title_decoded',
            'post_text', 'post_text_decoded', 'post_url', 'media_type',
            'media_url_1', 'media_url_2', 'media_url_3', 'media_url_4', 'media_url_5',
            'external_url', 'external_platform', 'group_name', 'post_type',
            'has_video', 'has_image', 'has_link', 'word_count',
            'hebrew_words', 'english_words', 'hashtags', 'mentions', 'raw_data'
        ]
        
        # Process posts and write to CSV
        with open(output_csv_path, 'w', newline='', encoding='utf-8-sig') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            
            processed = 0
            for i, post in enumerate(posts):
                post_data = extract_post_data(post, i)
                writer.writerow(post_data)
                
                processed += 1
                if processed % 500 == 0:
                    print(f"✅ Processed {processed:,} posts...")
        
        print(f"✅ Successfully converted {processed:,} posts to CSV")
        print(f"📁 Output saved to: {output_csv_path}")
        
        # Generate summary statistics
        print("\n📊 DATABASE SUMMARY:")
        print("-" * 40)
        
        # Count post types
        post_types = {}
        media_types = {}
        platforms = {}
        
        with open(output_csv_path, 'r', encoding='utf-8-sig') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                post_type = row['post_type']
                media_type = row['media_type']
                platform = row['external_platform']
                
                post_types[post_type] = post_types.get(post_type, 0) + 1
                if media_type:
                    media_types[media_type] = media_types.get(media_type, 0) + 1
                if platform:
                    platforms[platform] = platforms.get(platform, 0) + 1
        
        print("Post Types:")
        for ptype, count in sorted(post_types.items()):
            print(f"  {ptype}: {count:,}")
        
        print("\nMedia Types:")
        for mtype, count in sorted(media_types.items()):
            print(f"  {mtype}: {count:,}")
        
        print("\nExternal Platforms:")
        for platform, count in sorted(platforms.items()):
            print(f"  {platform}: {count:,}")
        
        print(f"\n📁 CSV file size: {os.path.getsize(output_csv_path):,} bytes")
        print("✅ Conversion completed successfully!")
        
    except Exception as e:
        print(f"❌ Error converting posts: {e}")

if __name__ == "__main__":
    # Input and output file paths
    json_file = r"C:\Limor Shaked Products\HTML_Products\Facebook posts\facebook-limorshakked-11_09_2025-TgTG1qGz\this_profile's_activity_across_facebook\posts\profile_posts_1.json"
    output_csv = r"C:\Limor Shaked Products\HTML_Products\facebook_posts_database.csv"
    
    convert_facebook_to_csv(json_file, output_csv)

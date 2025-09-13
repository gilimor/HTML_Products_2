#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Facebook Posts Search and Filter Tool
Search and filter posts from the CSV database
"""

import csv
import re
from datetime import datetime, timedelta
import os

def load_posts(csv_file_path):
    """Load posts from CSV file"""
    posts = []
    try:
        with open(csv_file_path, 'r', encoding='utf-8-sig') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                posts.append(row)
        print(f"✅ Loaded {len(posts):,} posts from database")
        return posts
    except Exception as e:
        print(f"❌ Error loading posts: {e}")
        return []

def search_posts(posts, search_term="", post_type="", date_from="", date_to="", 
                has_media=False, has_hashtags=False, group_name="", limit=50):
    """Search and filter posts based on criteria"""
    
    filtered_posts = []
    
    for post in posts:
        # Text search
        if search_term:
            search_lower = search_term.lower()
            title_match = search_lower in (post.get('title_decoded', '') or '').lower()
            content_match = search_lower in (post.get('post_text_decoded', '') or '').lower()
            if not (title_match or content_match):
                continue
        
        # Post type filter
        if post_type and post.get('post_type', '') != post_type:
            continue
        
        # Date range filter
        if date_from:
            try:
                post_date = datetime.strptime(post.get('date', ''), '%Y-%m-%d')
                from_date = datetime.strptime(date_from, '%Y-%m-%d')
                if post_date < from_date:
                    continue
            except:
                pass
        
        if date_to:
            try:
                post_date = datetime.strptime(post.get('date', ''), '%Y-%m-%d')
                to_date = datetime.strptime(date_to, '%Y-%m-%d')
                if post_date > to_date:
                    continue
            except:
                pass
        
        # Media filter
        if has_media and not (post.get('media_type') or post.get('has_video') == 'True' or post.get('has_image') == 'True'):
            continue
        
        # Hashtags filter
        if has_hashtags and not post.get('hashtags'):
            continue
        
        # Group filter
        if group_name and group_name.lower() not in (post.get('group_name', '') or '').lower():
            continue
        
        filtered_posts.append(post)
        
        if len(filtered_posts) >= limit:
            break
    
    return filtered_posts

def display_posts(posts, show_details=False):
    """Display posts in a formatted way"""
    if not posts:
        print("No posts found matching the criteria.")
        return
    
    print(f"\n📋 Found {len(posts)} posts:")
    print("=" * 80)
    
    for i, post in enumerate(posts, 1):
        print(f"\n{i}. Post ID: {post.get('post_id', 'N/A')}")
        print(f"   Date: {post.get('date', 'N/A')} {post.get('time', 'N/A')}")
        print(f"   Type: {post.get('post_type', 'N/A')}")
        
        title = post.get('title_decoded', '') or post.get('title', '')
        if title:
            print(f"   Title: {title[:100]}{'...' if len(title) > 100 else ''}")
        
        if show_details:
            content = post.get('post_text_decoded', '') or post.get('post_text', '')
            if content:
                print(f"   Content: {content[:200]}{'...' if len(content) > 200 else ''}")
            
            if post.get('hashtags'):
                print(f"   Hashtags: {post.get('hashtags')}")
            
            if post.get('group_name'):
                print(f"   Group: {post.get('group_name')}")
            
            if post.get('external_url'):
                print(f"   External URL: {post.get('external_url')}")
            
            if post.get('media_type'):
                print(f"   Media Type: {post.get('media_type')}")
            
            word_count = post.get('word_count', '0')
            if word_count.isdigit() and int(word_count) > 0:
                print(f"   Word Count: {word_count}")

def interactive_search(posts):
    """Interactive search interface"""
    print("\n🔍 INTERACTIVE POST SEARCH")
    print("=" * 40)
    print("Enter search criteria (press Enter to skip):")
    
    search_term = input("Search term (in title or content): ").strip()
    post_type = input("Post type (Text/Link/Unknown): ").strip()
    date_from = input("From date (YYYY-MM-DD): ").strip()
    date_to = input("To date (YYYY-MM-DD): ").strip()
    
    has_media = input("Has media? (y/n): ").strip().lower() == 'y'
    has_hashtags = input("Has hashtags? (y/n): ").strip().lower() == 'y'
    group_name = input("Group name (partial match): ").strip()
    
    limit = input("Max results (default 50): ").strip()
    limit = int(limit) if limit.isdigit() else 50
    
    show_details = input("Show detailed info? (y/n): ").strip().lower() == 'y'
    
    # Search posts
    results = search_posts(
        posts, 
        search_term=search_term,
        post_type=post_type if post_type else None,
        date_from=date_from if date_from else None,
        date_to=date_to if date_to else None,
        has_media=has_media,
        has_hashtags=has_hashtags,
        group_name=group_name if group_name else None,
        limit=limit
    )
    
    display_posts(results, show_details)

def quick_searches(posts):
    """Perform some quick predefined searches"""
    print("\n🚀 QUICK SEARCHES")
    print("=" * 40)
    
    # Recent posts
    print("\n1. Recent posts (last 30 days):")
    recent_date = (datetime.now() - timedelta(days=30)).strftime('%Y-%m-%d')
    recent_posts = search_posts(posts, date_from=recent_date, limit=10)
    display_posts(recent_posts)
    
    # Video posts
    print("\n2. Video posts:")
    video_posts = search_posts(posts, post_type="Unknown", limit=10)
    display_posts(video_posts)
    
    # Posts with hashtags
    print("\n3. Posts with hashtags:")
    hashtag_posts = search_posts(posts, has_hashtags=True, limit=10)
    display_posts(hashtag_posts)
    
    # Group posts
    print("\n4. Group posts:")
    group_posts = search_posts(posts, group_name="", limit=10)
    display_posts(group_posts)

def export_filtered_posts(posts, filename="filtered_posts.csv"):
    """Export filtered posts to a new CSV file"""
    if not posts:
        print("No posts to export.")
        return
    
    try:
        with open(filename, 'w', newline='', encoding='utf-8-sig') as csvfile:
            if posts:
                fieldnames = posts[0].keys()
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(posts)
        
        print(f"✅ Exported {len(posts)} posts to {filename}")
    except Exception as e:
        print(f"❌ Error exporting posts: {e}")

def main():
    """Main function"""
    csv_file = r"C:\Limor Shaked Products\HTML_Products\facebook_posts_database.csv"
    
    print("🔍 FACEBOOK POSTS SEARCH TOOL")
    print("=" * 50)
    
    # Load posts
    posts = load_posts(csv_file)
    if not posts:
        return
    
    while True:
        print("\n📋 MENU:")
        print("1. Interactive search")
        print("2. Quick searches")
        print("3. Search by specific criteria")
        print("4. Export all posts")
        print("5. Exit")
        
        choice = input("\nSelect option (1-5): ").strip()
        
        if choice == '1':
            interactive_search(posts)
        elif choice == '2':
            quick_searches(posts)
        elif choice == '3':
            # Custom search
            search_term = input("Enter search term: ").strip()
            results = search_posts(posts, search_term=search_term, limit=20)
            display_posts(results, show_details=True)
        elif choice == '4':
            export_filtered_posts(posts)
        elif choice == '5':
            print("👋 Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()

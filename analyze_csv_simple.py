#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Simple CSV Database Analyzer
Analyzes the Facebook posts CSV database without external dependencies
"""

import csv
from datetime import datetime
from collections import Counter, defaultdict
import os
import re

def load_and_analyze_database(csv_file_path):
    """Load and analyze the CSV database"""
    print("📊 Loading and analyzing CSV database...")
    print("=" * 60)
    
    try:
        posts = []
        
        # Load CSV data
        with open(csv_file_path, 'r', encoding='utf-8-sig') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                posts.append(row)
        
        print(f"✅ Loaded {len(posts):,} posts from database")
        print(f"📁 Database size: {os.path.getsize(csv_file_path):,} bytes")
        print()
        
        # Basic statistics
        print("📈 BASIC STATISTICS:")
        print("-" * 40)
        print(f"Total posts: {len(posts):,}")
        
        # Count posts with content
        content_posts = [p for p in posts if p['post_text'] and p['post_text'].strip()]
        print(f"Posts with content: {len(content_posts):,}")
        
        # Count posts with media
        media_posts = [p for p in posts if p['media_type'] and p['media_type'].strip()]
        print(f"Posts with media: {len(media_posts):,}")
        
        # Date range
        dates = [p['date'] for p in posts if p['date']]
        if dates:
            print(f"Date range: {min(dates)} to {max(dates)}")
        print()
        
        # Post types analysis
        print("📝 POST TYPES ANALYSIS:")
        print("-" * 40)
        post_types = Counter(p['post_type'] for p in posts)
        for ptype, count in post_types.most_common():
            percentage = (count / len(posts)) * 100
            print(f"{ptype}: {count:,} ({percentage:.1f}%)")
        print()
        
        # Media analysis
        print("🎬 MEDIA ANALYSIS:")
        print("-" * 40)
        media_types = Counter(p['media_type'] for p in posts if p['media_type'])
        if media_types:
            for mtype, count in media_types.most_common():
                percentage = (count / len(posts)) * 100
                print(f"{mtype}: {count:,} ({percentage:.1f}%)")
        else:
            print("No media types found in the data")
        print()
        
        # Platform analysis
        print("🌐 EXTERNAL PLATFORMS:")
        print("-" * 40)
        platforms = Counter(p['external_platform'] for p in posts if p['external_platform'])
        for platform, count in platforms.most_common():
            percentage = (count / len(posts)) * 100
            print(f"{platform}: {count:,} ({percentage:.1f}%)")
        print()
        
        # Time analysis
        print("📅 POSTING PATTERNS:")
        print("-" * 40)
        
        # Yearly posting
        years = Counter()
        months = Counter()
        days_of_week = Counter()
        hours = Counter()
        
        for post in posts:
            if post['date']:
                try:
                    date_obj = datetime.strptime(post['date'], '%Y-%m-%d')
                    years[date_obj.year] += 1
                    months[f"{date_obj.year}-{date_obj.month:02d}"] += 1
                    days_of_week[date_obj.strftime('%A')] += 1
                except:
                    pass
            
            if post['time']:
                try:
                    time_obj = datetime.strptime(post['time'], '%H:%M:%S')
                    hours[time_obj.hour] += 1
                except:
                    pass
        
        print("Posts by year:")
        for year in sorted(years.keys()):
            print(f"  {year}: {years[year]:,}")
        
        # Monthly posting (last 2 years)
        recent_months = {k: v for k, v in months.items() if int(k.split('-')[0]) >= 2023}
        if recent_months:
            print(f"\nMonthly posting (2023-2025):")
            for month, count in sorted(recent_months.items()):
                print(f"  {month}: {count:,}")
        
        # Day of week analysis
        print(f"\nPosts by day of week:")
        for day, count in days_of_week.most_common():
            print(f"  {day}: {count:,}")
        
        # Hour analysis
        print(f"\nPosts by hour:")
        for hour in sorted(hours.keys()):
            print(f"  {hour:02d}:00: {hours[hour]:,}")
        print()
        
        # Content analysis
        print("📝 CONTENT ANALYSIS:")
        print("-" * 40)
        
        # Word count analysis
        word_counts = []
        hebrew_counts = []
        english_counts = []
        
        for post in posts:
            if post['word_count'] and post['word_count'].isdigit():
                word_counts.append(int(post['word_count']))
            if post['hebrew_words'] and post['hebrew_words'].isdigit():
                hebrew_counts.append(int(post['hebrew_words']))
            if post['english_words'] and post['english_words'].isdigit():
                english_counts.append(int(post['english_words']))
        
        if word_counts:
            print(f"Posts with text content: {len(word_counts):,}")
            print(f"Average word count: {sum(word_counts)/len(word_counts):.1f}")
            print(f"Max word count: {max(word_counts)}")
            print(f"Min word count: {min(word_counts)}")
        
        # Hebrew vs English content
        hebrew_posts = len([p for p in posts if p['hebrew_words'] and int(p['hebrew_words']) > 0])
        english_posts = len([p for p in posts if p['english_words'] and int(p['english_words']) > 0])
        print(f"\nHebrew content posts: {hebrew_posts:,}")
        print(f"English content posts: {english_posts:,}")
        
        # Hashtag analysis
        hashtag_posts = [p for p in posts if p['hashtags'] and p['hashtags'].strip()]
        print(f"Posts with hashtags: {len(hashtag_posts):,}")
        
        if hashtag_posts:
            all_hashtags = []
            for post in hashtag_posts:
                if post['hashtags']:
                    all_hashtags.extend(post['hashtags'].split(', '))
            
            hashtag_counts = Counter(all_hashtags)
            print(f"Most common hashtags:")
            for hashtag, count in hashtag_counts.most_common(10):
                print(f"  {hashtag}: {count}")
        
        # Group analysis
        group_posts = [p for p in posts if p['group_name'] and p['group_name'].strip()]
        print(f"\nPosts in groups: {len(group_posts):,}")
        
        if group_posts:
            group_counts = Counter(p['group_name'] for p in group_posts)
            print(f"Most active groups:")
            for group, count in group_counts.most_common(10):
                print(f"  {group}: {count}")
        
        print()
        
        # Recent activity
        print("🕒 RECENT ACTIVITY (Last 10 posts):")
        print("-" * 40)
        
        # Sort by timestamp (convert to int for sorting)
        recent_posts = []
        for post in posts:
            if post['timestamp'] and post['timestamp'].isdigit():
                recent_posts.append((int(post['timestamp']), post))
        
        recent_posts.sort(key=lambda x: x[0], reverse=True)
        
        for i, (timestamp, post) in enumerate(recent_posts[:10]):
            date_str = post['date'] if post['date'] else 'Unknown'
            time_str = post['time'] if post['time'] else 'Unknown'
            title = post['title_decoded'] if post['title_decoded'] else 'No title'
            post_type = post['post_type']
            print(f"{i+1:2d}. {date_str} {time_str} - {post_type}: {title[:50]}...")
        
        print()
        print("✅ Analysis completed successfully!")
        
        return posts
        
    except Exception as e:
        print(f"❌ Error analyzing database: {e}")
        return None

def create_detailed_reports(posts, output_dir="reports"):
    """Create detailed reports from the database"""
    if not posts:
        return
    
    print(f"📊 Creating detailed reports in {output_dir}/...")
    
    # Create output directory
    os.makedirs(output_dir, exist_ok=True)
    
    try:
        # 1. Posts by year report
        years = Counter()
        for post in posts:
            if post['date']:
                try:
                    year = datetime.strptime(post['date'], '%Y-%m-%d').year
                    years[year] += 1
                except:
                    pass
        
        with open(f"{output_dir}/posts_by_year.csv", 'w', newline='', encoding='utf-8-sig') as f:
            writer = csv.writer(f)
            writer.writerow(['year', 'post_count'])
            for year in sorted(years.keys()):
                writer.writerow([year, years[year]])
        
        # 2. Posts by month report (last 2 years)
        months = Counter()
        for post in posts:
            if post['date']:
                try:
                    date_obj = datetime.strptime(post['date'], '%Y-%m-%d')
                    if date_obj.year >= 2023:
                        month_key = f"{date_obj.year}-{date_obj.month:02d}"
                        months[month_key] += 1
                except:
                    pass
        
        with open(f"{output_dir}/posts_by_month.csv", 'w', newline='', encoding='utf-8-sig') as f:
            writer = csv.writer(f)
            writer.writerow(['year_month', 'post_count'])
            for month in sorted(months.keys()):
                writer.writerow([month, months[month]])
        
        # 3. Post types report
        post_types = Counter(p['post_type'] for p in posts)
        with open(f"{output_dir}/post_types.csv", 'w', newline='', encoding='utf-8-sig') as f:
            writer = csv.writer(f)
            writer.writerow(['post_type', 'count'])
            for ptype, count in post_types.most_common():
                writer.writerow([ptype, count])
        
        # 4. Media analysis report
        media_types = Counter(p['media_type'] for p in posts if p['media_type'])
        with open(f"{output_dir}/media_analysis.csv", 'w', newline='', encoding='utf-8-sig') as f:
            writer = csv.writer(f)
            writer.writerow(['media_type', 'count'])
            for mtype, count in media_types.most_common():
                writer.writerow([mtype, count])
        
        # 5. Platform analysis report
        platforms = Counter(p['external_platform'] for p in posts if p['external_platform'])
        with open(f"{output_dir}/platform_analysis.csv", 'w', newline='', encoding='utf-8-sig') as f:
            writer = csv.writer(f)
            writer.writerow(['platform', 'count'])
            for platform, count in platforms.most_common():
                writer.writerow([platform, count])
        
        # 6. Group activity report
        groups = Counter(p['group_name'] for p in posts if p['group_name'] and p['group_name'].strip())
        with open(f"{output_dir}/group_activity.csv", 'w', newline='', encoding='utf-8-sig') as f:
            writer = csv.writer(f)
            writer.writerow(['group_name', 'post_count'])
            for group, count in groups.most_common():
                writer.writerow([group, count])
        
        print(f"✅ Created reports in {output_dir}/ directory")
        
    except Exception as e:
        print(f"❌ Error creating reports: {e}")

if __name__ == "__main__":
    csv_file = r"C:\Limor Shaked Products\HTML_Products\facebook_posts_database.csv"
    
    # Analyze the database
    posts = load_and_analyze_database(csv_file)
    
    # Create detailed reports
    if posts:
        create_detailed_reports(posts)

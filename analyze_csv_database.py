#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CSV Database Analyzer
Analyzes the Facebook posts CSV database and creates detailed reports
"""

import pandas as pd
import numpy as np
from datetime import datetime
import matplotlib.pyplot as plt
import seaborn as sns
import re
from collections import Counter
import os

def load_and_analyze_database(csv_file_path):
    """Load and analyze the CSV database"""
    print("📊 Loading and analyzing CSV database...")
    print("=" * 60)
    
    try:
        # Load CSV with proper encoding
        df = pd.read_csv(csv_file_path, encoding='utf-8-sig')
        print(f"✅ Loaded {len(df):,} posts from database")
        print(f"📁 Database size: {os.path.getsize(csv_file_path):,} bytes")
        print()
        
        # Basic statistics
        print("📈 BASIC STATISTICS:")
        print("-" * 40)
        print(f"Total posts: {len(df):,}")
        print(f"Date range: {df['date'].min()} to {df['date'].max()}")
        print(f"Posts with content: {len(df[df['post_text'].notna()]):,}")
        print(f"Posts with media: {len(df[df['media_type'].notna()]):,}")
        print()
        
        # Post types analysis
        print("📝 POST TYPES ANALYSIS:")
        print("-" * 40)
        post_type_counts = df['post_type'].value_counts()
        for ptype, count in post_type_counts.items():
            percentage = (count / len(df)) * 100
            print(f"{ptype}: {count:,} ({percentage:.1f}%)")
        print()
        
        # Media analysis
        print("🎬 MEDIA ANALYSIS:")
        print("-" * 40)
        media_counts = df['media_type'].value_counts()
        if len(media_counts) > 0:
            for mtype, count in media_counts.items():
                percentage = (count / len(df)) * 100
                print(f"{mtype}: {count:,} ({percentage:.1f}%)")
        else:
            print("No media types found in the data")
        print()
        
        # Platform analysis
        print("🌐 EXTERNAL PLATFORMS:")
        print("-" * 40)
        platform_counts = df['external_platform'].value_counts()
        for platform, count in platform_counts.items():
            percentage = (count / len(df)) * 100
            print(f"{platform}: {count:,} ({percentage:.1f}%)")
        print()
        
        # Time analysis
        print("📅 POSTING PATTERNS:")
        print("-" * 40)
        
        # Convert date column to datetime
        df['date'] = pd.to_datetime(df['date'])
        df['year'] = df['date'].dt.year
        df['month'] = df['date'].dt.month
        df['day_of_week'] = df['date'].dt.day_name()
        df['hour'] = pd.to_datetime(df['time'], format='%H:%M:%S').dt.hour
        
        # Yearly posting
        yearly_posts = df['year'].value_counts().sort_index()
        print("Posts by year:")
        for year, count in yearly_posts.items():
            print(f"  {year}: {count:,}")
        
        # Monthly posting (last 2 years)
        recent_df = df[df['year'] >= 2023]
        if len(recent_df) > 0:
            monthly_posts = recent_df.groupby(['year', 'month']).size()
            print(f"\nMonthly posting (2023-2025):")
            for (year, month), count in monthly_posts.items():
                month_name = datetime(year, month, 1).strftime('%B')
                print(f"  {year}-{month:02d} ({month_name}): {count:,}")
        
        # Day of week analysis
        dow_posts = df['day_of_week'].value_counts()
        print(f"\nPosts by day of week:")
        for day, count in dow_posts.items():
            print(f"  {day}: {count:,}")
        
        # Hour analysis
        hour_posts = df['hour'].value_counts().sort_index()
        print(f"\nPosts by hour:")
        for hour, count in hour_posts.items():
            print(f"  {hour:02d}:00: {count:,}")
        print()
        
        # Content analysis
        print("📝 CONTENT ANALYSIS:")
        print("-" * 40)
        
        # Word count analysis
        text_posts = df[df['word_count'] > 0]
        if len(text_posts) > 0:
            print(f"Posts with text content: {len(text_posts):,}")
            print(f"Average word count: {text_posts['word_count'].mean():.1f}")
            print(f"Median word count: {text_posts['word_count'].median():.1f}")
            print(f"Max word count: {text_posts['word_count'].max()}")
            print(f"Min word count: {text_posts['word_count'].min()}")
        
        # Hebrew vs English content
        hebrew_posts = df[df['hebrew_words'] > 0]
        english_posts = df[df['english_words'] > 0]
        print(f"\nHebrew content posts: {len(hebrew_posts):,}")
        print(f"English content posts: {len(english_posts):,}")
        
        # Hashtag analysis
        hashtag_posts = df[df['hashtags'].notna() & (df['hashtags'] != '')]
        print(f"Posts with hashtags: {len(hashtag_posts):,}")
        
        if len(hashtag_posts) > 0:
            all_hashtags = []
            for hashtags in hashtag_posts['hashtags']:
                if pd.notna(hashtags) and hashtags:
                    all_hashtags.extend(hashtags.split(', '))
            
            hashtag_counts = Counter(all_hashtags)
            print(f"Most common hashtags:")
            for hashtag, count in hashtag_counts.most_common(10):
                print(f"  {hashtag}: {count}")
        
        # Group analysis
        group_posts = df[df['group_name'].notna() & (df['group_name'] != '')]
        print(f"\nPosts in groups: {len(group_posts):,}")
        
        if len(group_posts) > 0:
            group_counts = group_posts['group_name'].value_counts()
            print(f"Most active groups:")
            for group, count in group_counts.head(10).items():
                print(f"  {group}: {count}")
        
        print()
        
        # Recent activity
        print("🕒 RECENT ACTIVITY (Last 10 posts):")
        print("-" * 40)
        recent_posts = df.sort_values('timestamp', ascending=False).head(10)
        for _, post in recent_posts.iterrows():
            date_str = post['date'].strftime('%Y-%m-%d')
            time_str = post['time']
            title = post['title_decoded'] if pd.notna(post['title_decoded']) else 'No title'
            post_type = post['post_type']
            print(f"{date_str} {time_str} - {post_type}: {title[:50]}...")
        
        print()
        print("✅ Analysis completed successfully!")
        
        return df
        
    except Exception as e:
        print(f"❌ Error analyzing database: {e}")
        return None

def create_detailed_reports(df, output_dir="reports"):
    """Create detailed reports from the database"""
    if df is None:
        return
    
    print(f"📊 Creating detailed reports in {output_dir}/...")
    
    # Create output directory
    os.makedirs(output_dir, exist_ok=True)
    
    try:
        # 1. Posts by year report
        yearly_report = df.groupby('year').size().reset_index(name='post_count')
        yearly_report.to_csv(f"{output_dir}/posts_by_year.csv", index=False)
        
        # 2. Posts by month report (last 2 years)
        recent_df = df[df['year'] >= 2023]
        if len(recent_df) > 0:
            monthly_report = recent_df.groupby(['year', 'month']).size().reset_index(name='post_count')
            monthly_report.to_csv(f"{output_dir}/posts_by_month.csv", index=False)
        
        # 3. Content analysis report
        content_report = df[df['word_count'] > 0].groupby('post_type').agg({
            'word_count': ['count', 'mean', 'median', 'max'],
            'hebrew_words': 'mean',
            'english_words': 'mean'
        }).round(2)
        content_report.to_csv(f"{output_dir}/content_analysis.csv")
        
        # 4. Media analysis report
        media_report = df[df['media_type'].notna()].groupby('media_type').size().reset_index(name='count')
        media_report.to_csv(f"{output_dir}/media_analysis.csv", index=False)
        
        # 5. Platform analysis report
        platform_report = df[df['external_platform'].notna()].groupby('external_platform').size().reset_index(name='count')
        platform_report.to_csv(f"{output_dir}/platform_analysis.csv", index=False)
        
        # 6. Group activity report
        group_report = df[df['group_name'].notna() & (df['group_name'] != '')].groupby('group_name').size().reset_index(name='post_count')
        group_report = group_report.sort_values('post_count', ascending=False)
        group_report.to_csv(f"{output_dir}/group_activity.csv", index=False)
        
        print(f"✅ Created reports in {output_dir}/ directory")
        
    except Exception as e:
        print(f"❌ Error creating reports: {e}")

if __name__ == "__main__":
    csv_file = r"C:\Limor Shaked Products\HTML_Products\facebook_posts_database.csv"
    
    # Analyze the database
    df = load_and_analyze_database(csv_file)
    
    # Create detailed reports
    if df is not None:
        create_detailed_reports(df)

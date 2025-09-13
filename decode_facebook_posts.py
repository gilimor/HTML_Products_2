#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import json
import html
import os
import re

def decode_unicode_string(text):
    """המרת הקידוד מ-unicode escape sequences"""
    if not text:
        return ""
    
    # המרת unicode escape sequences
    try:
        decoded = text.encode().decode('unicode_escape')
        # המרת HTML entities
        decoded = html.unescape(decoded)
        return decoded
    except:
        return text

def extract_posts_from_json(file_path):
    """חילוץ פוסטים מקובץ JSON"""
    posts = []
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            
        for item in data:
            if isinstance(item, dict) and 'post' in item:
                post_text = item['post']
                if post_text and len(post_text) > 20:  # רק פוסטים עם תוכן
                    decoded_post = decode_unicode_string(post_text)
                    if decoded_post and len(decoded_post) > 20:
                        posts.append({
                            'timestamp': item.get('timestamp', 0),
                            'text': decoded_post,
                            'length': len(decoded_post)
                        })
                        
    except Exception as e:
        print(f"שגיאה בקובץ {file_path}: {e}")
    
    return posts

def analyze_facebook_posts():
    """ניתוח הפוסטים מהפייסבוק של לימור"""
    
    base_path = "Facebook posts"
    all_posts = []
    
    # חיפוש קבצי JSON עם פוסטים
    for root, dirs, files in os.walk(base_path):
        for file in files:
            if file.endswith('.json') and 'posts' in file:
                file_path = os.path.join(root, file)
                print(f"מעבד קובץ: {file_path}")
                posts = extract_posts_from_json(file_path)
                all_posts.extend(posts)
    
    # מיון לפי זמן
    all_posts.sort(key=lambda x: x['timestamp'], reverse=True)
    
    print(f"\n🎉 נמצאו {len(all_posts)} פוסטים!")
    
    # הצגת דוגמאות
    print("\n📝 דוגמאות פוסטים ויראליים:")
    print("=" * 80)
    
    for i, post in enumerate(all_posts[:20]):  # 20 הפוסטים הראשונים
        print(f"\n--- פוסט {i+1} ---")
        print(f"תאריך: {post['timestamp']}")
        print(f"אורך: {post['length']} תווים")
        print("תוכן:")
        print(post['text'][:300] + "..." if len(post['text']) > 300 else post['text'])
        print("-" * 50)
    
    return all_posts

def identify_viral_patterns(posts):
    """זיהוי דפוסים ויראליים בפוסטים"""
    
    viral_patterns = {
        'hooks': [],
        'questions': [],
        'emotions': [],
        'professional_tips': [],
        'before_after': [],
        'price_mentions': [],
        'scientific_facts': []
    }
    
    for post in posts:
        text = post['text']
        
        # זיהוי שאלות
        if '?' in text or 'איך' in text or 'מה' in text or 'למה' in text:
            viral_patterns['questions'].append(text[:100])
        
        # זיהוי רגשות חזקים
        emotional_words = ['מטורף', 'נדהם', 'מדהים', 'לא תאמינו', 'הלם', 'מפתיע']
        if any(word in text for word in emotional_words):
            viral_patterns['emotions'].append(text[:100])
        
        # זיהוי מחירים
        if '₪' in text or 'שקל' in text or 'מחיר' in text:
            viral_patterns['price_mentions'].append(text[:100])
        
        # זיהוי טיפים מקצועיים
        if 'טיפ' in text or 'סוד' in text or 'טכניקה' in text:
            viral_patterns['professional_tips'].append(text[:100])
    
    return viral_patterns

if __name__ == "__main__":
    posts = analyze_facebook_posts()
    patterns = identify_viral_patterns(posts)
    
    print("\n🎯 דפוסים ויראליים שנמצאו:")
    for pattern_type, examples in patterns.items():
        if examples:
            print(f"\n{pattern_type}: {len(examples)} דוגמאות")
            for example in examples[:3]:  # 3 דוגמאות לכל טיפוס
                print(f"  • {example}")



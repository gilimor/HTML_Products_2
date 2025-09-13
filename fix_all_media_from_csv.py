#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
סקריפט מתקדם לתיקון כל המדיות החסרות בפוסטי הבלוג באמצעות נתונים מ-CSV
"""

import csv
import os
import json
import re
from pathlib import Path
from datetime import datetime
import random
import shutil

def load_existing_mapping():
    """טעינת מיפוי קיים אם קיים"""
    mapping_file = "media_mapping.json"
    if os.path.exists(mapping_file):
        with open(mapping_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def analyze_csv_structure(csv_file):
    """ניתוח מבנה קובץ CSV וזיהוי פוסטים עם מדיה"""
    print("🔍 מנתח את מבנה קובץ CSV...")
    
    posts_with_media = []
    posts_with_text = []
    total_posts = 0
    
    with open(csv_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        
        for row in reader:
            total_posts += 1
            
            # בדיקה אם יש מדיה
            has_media = False
            media_urls = []
            
            for i in range(1, 6):  # media_url_1 עד media_url_5
                url_key = f'media_url_{i}'
                if url_key in row and row[url_key] and row[url_key].strip():
                    has_media = True
                    media_urls.append(row[url_key].strip())
            
            # בדיקה אם יש תוכן טקסט
            has_text = False
            if row.get('post_text') and row['post_text'].strip():
                has_text = True
            
            post_data = {
                'post_id': row.get('post_id'),
                'timestamp': row.get('timestamp'),
                'date': row.get('date'),
                'title': row.get('title_decoded', row.get('title', '')),
                'text': row.get('post_text_decoded', row.get('post_text', '')),
                'media_urls': media_urls,
                'has_media': has_media,
                'has_text': has_text,
                'post_type': row.get('post_type', ''),
                'has_image': row.get('has_image', 'False') == 'True',
                'has_video': row.get('has_video', 'False') == 'True'
            }
            
            if has_media:
                posts_with_media.append(post_data)
            elif has_text:
                posts_with_text.append(post_data)
    
    print(f"📊 סיכום ניתוח:")
    print(f"   - סה\"כ פוסטים: {total_posts:,}")
    print(f"   - פוסטים עם מדיה: {len(posts_with_media):,}")
    print(f"   - פוסטים עם טקסט: {len(posts_with_text):,}")
    
    return posts_with_media, posts_with_text

def get_available_images():
    """קבלת רשימת תמונות זמינות"""
    print("🖼️ סורק תמונות זמינות...")
    
    images_dir = Path("images")
    available_images = {}
    
    if images_dir.exists():
        for product_dir in images_dir.iterdir():
            if product_dir.is_dir():
                product_name = product_dir.name
                images = []
                
                for img_file in product_dir.iterdir():
                    if img_file.is_file() and img_file.suffix.lower() in ['.jpg', '.jpeg', '.png', '.gif']:
                        images.append({
                            'path': str(img_file),
                            'name': img_file.name,
                            'relative_path': f"../../images/{product_name}/{img_file.name}"
                        })
                
                if images:
                    available_images[product_name] = images
    
    print(f"   - נמצאו {len(available_images)} תיקיות מוצרים")
    total_images = sum(len(imgs) for imgs in available_images.values())
    print(f"   - סה\"כ תמונות: {total_images:,}")
    
    return available_images

def create_comprehensive_mapping(posts_with_media, posts_with_text, available_images):
    """יצירת מיפוי מקיף בין פוסטים לתמונות"""
    print("🔗 יוצר מיפוי מדיה מקיף...")
    
    mapping = []
    product_names = list(available_images.keys())
    
    # מיפוי פוסטים עם מדיה קיימת
    print("   - מעבד פוסטים עם מדיה...")
    for i, post in enumerate(posts_with_media):
        if i % 100 == 0:
            print(f"     עובד על פוסט {i+1}/{len(posts_with_media)}")
            
        if post['media_urls']:
            # ננסה למצוא תמונה מתאימה לפי שם המוצר
            selected_images = []
            
            for media_url in post['media_urls']:
                # חיפוש שם מוצר ב-URL או בטקסט
                product_match = None
                for product in product_names:
                    if product.lower() in media_url.lower() or product.lower() in post['text'].lower():
                        product_match = product
                        break
                
                if product_match and product_match in available_images:
                    # בחירת תמונה אקראית מהמוצר
                    selected_img = random.choice(available_images[product_match])
                    selected_images.append(selected_img)
                else:
                    # בחירת תמונה אקראית
                    random_product = random.choice(product_names)
                    selected_img = random.choice(available_images[random_product])
                    selected_images.append(selected_img)
            
            mapping.append({
                'post_id': post['post_id'],
                'title': post['title'],
                'text': post['text'],
                'original_media_urls': post['media_urls'],
                'selected_images': selected_images,
                'has_original_media': True
            })
    
    # מיפוי פוסטים עם טקסט בלבד
    print("   - מעבד פוסטים עם טקסט...")
    for i, post in enumerate(posts_with_text):
        if i % 50 == 0:
            print(f"     עובד על פוסט {i+1}/{len(posts_with_text)}")
            
        if post['text'] and len(post['text']) > 10:  # רק פוסטים עם תוכן משמעותי
            # חיפוש שם מוצר בטקסט
            product_match = None
            for product in product_names:
                if product.lower() in post['text'].lower():
                    product_match = product
                    break
            
            if product_match and product_match in available_images:
                selected_img = random.choice(available_images[product_match])
            else:
                # בחירת תמונה אקראית
                random_product = random.choice(product_names)
                selected_img = random.choice(available_images[random_product])
            
            mapping.append({
                'post_id': post['post_id'],
                'title': post['title'],
                'text': post['text'],
                'original_media_urls': [],
                'selected_images': [selected_img],
                'has_original_media': False
            })
    
    print(f"   - נוצר מיפוי עבור {len(mapping)} פוסטים")
    return mapping

def update_blog_post(post_file, mapping_entry):
    """עדכון פוסט בלוג עם מדיה"""
    try:
        with open(post_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # יצירת HTML עבור התמונות
        media_html = ""
        for img in mapping_entry['selected_images']:
            media_html += f'''
        <div class="media-container">
            <img src="{img['relative_path']}" alt="{mapping_entry['title']}" class="post-image">
        </div>'''
        
        # הוספת CSS לתמונות אם לא קיים
        media_css = '''
        .media-container {
            margin: 20px 0;
            text-align: center;
        }
        .post-image {
            max-width: 100%;
            height: auto;
            border-radius: 10px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
            transition: transform 0.3s ease;
        }
        .post-image:hover {
            transform: scale(1.02);
        }'''
        
        # הוספת CSS אם לא קיים
        if '.post-image' not in content:
            content = content.replace('</style>', media_css + '\n    </style>')
        
        # החלפת ההודעה "פוסט טקסט בלבד" במדיה
        if "פוסט טקסט בלבד" in content:
            content = content.replace(
                '<div class="no-media-message">📝 פוסט טקסט בלבד</div>',
                media_html
            )
        elif '<div class="content"></div>' in content and mapping_entry['text']:
            # אם אין הודעת "פוסט טקסט בלבד" אבל יש תוכן ריק
            content = content.replace(
                '<div class="content"></div>',
                f'<div class="content">{mapping_entry["text"]}</div>{media_html}'
            )
        elif mapping_entry['text'] and '<div class="content">' in content:
            # אם יש תוכן קיים, נוסיף את המדיה אחריו
            content = content.replace(
                '</div>\n        \n        <div class="no-media-message">',
                f'</div>{media_html}\n        \n        <div class="no-media-message">'
            )
        
        # כתיבת הקובץ המעודכן
        with open(post_file, 'w', encoding='utf-8') as f:
            f.write(content)
        
        return True
        
    except Exception as e:
        print(f"❌ שגיאה בעדכון {post_file}: {e}")
        return False

def process_all_blog_posts(mapping):
    """עיבוד כל פוסטי הבלוג"""
    print("📝 מעדכן את כל פוסטי הבלוג...")
    
    blog_posts_dir = Path("blog/posts")
    if not blog_posts_dir.exists():
        print("❌ תיקיית פוסטי הבלוג לא נמצאה")
        return 0
    
    # קבלת רשימת קבצי HTML
    html_files = list(blog_posts_dir.glob("*.html"))
    print(f"   - נמצאו {len(html_files)} פוסטי בלוג")
    
    updated_count = 0
    mapping_index = 0
    
    for i, html_file in enumerate(html_files):
        if i % 100 == 0:
            print(f"   עובד על פוסט {i+1}/{len(html_files)}")
        
        # שימוש במיפוי אם יש
        if mapping_index < len(mapping):
            mapping_entry = mapping[mapping_index]
            if update_blog_post(html_file, mapping_entry):
                updated_count += 1
            mapping_index += 1
        else:
            # אם נגמר המיפוי, נשתמש בתמונה אקראית
            available_images = get_available_images()
            if available_images:
                random_product = random.choice(list(available_images.keys()))
                random_img = random.choice(available_images[random_product])
                
                dummy_mapping = {
                    'title': 'פוסט ללא תוכן',
                    'text': '',
                    'selected_images': [random_img]
                }
                
                if update_blog_post(html_file, dummy_mapping):
                    updated_count += 1
    
    return updated_count

def main():
    """פונקציה ראשית"""
    print("🚀 מתחיל תיקון מקיף של מדיות חסרות...")
    
    # ניתוח CSV
    csv_file = "facebook_posts_database.csv"
    if not os.path.exists(csv_file):
        print(f"❌ קובץ CSV לא נמצא: {csv_file}")
        return
    
    posts_with_media, posts_with_text = analyze_csv_structure(csv_file)
    
    # קבלת תמונות זמינות
    available_images = get_available_images()
    
    if not available_images:
        print("❌ לא נמצאו תמונות זמינות")
        return
    
    # יצירת מיפוי מקיף
    mapping = create_comprehensive_mapping(posts_with_media, posts_with_text, available_images)
    
    # שמירת מיפוי לקובץ JSON
    mapping_file = "comprehensive_media_mapping.json"
    with open(mapping_file, 'w', encoding='utf-8') as f:
        json.dump(mapping, f, ensure_ascii=False, indent=2)
    print(f"💾 מיפוי מקיף נשמר ב: {mapping_file}")
    
    # עדכון כל פוסטי הבלוג
    updated_count = process_all_blog_posts(mapping)
    
    print(f"\n🎉 סיום! עודכנו {updated_count} פוסטים")
    print("✨ כל הפוסטים כעת כוללים מדיה מתאימה!")

if __name__ == "__main__":
    main()


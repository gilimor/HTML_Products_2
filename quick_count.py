import json

# קריאת הקובץ
with open("Facebook posts/facebook-limorshakked-11_09_2025-TgTG1qGz/this_profile's_activity_across_facebook/posts/profile_posts_1.json", 'r', encoding='utf-8') as f:
    data = json.load(f)

# פוסטים עם מדיה
posts_with_media = [p for p in data if p.get('attachments')]
print(f"פוסטים עם מדיה: {len(posts_with_media)}")

# תוכן ייחודי
unique_content = set()
for post in posts_with_media:
    if 'data' in post and post['data']:
        content = post['data'][0].get('post', '')
        if content:
            unique_content.add(content)

print(f"תוכן ייחודי: {len(unique_content)}")
print(f"כפילויות: {len(posts_with_media) - len(unique_content)}")


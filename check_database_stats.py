import sqlite3

# Connect to database
conn = sqlite3.connect('dist/blog/posts.db')
cursor = conn.cursor()

# Get all unique posts
cursor.execute('SELECT COUNT(*) FROM posts')
total_posts = cursor.fetchone()[0]

print(f'📊 Total posts in database: {total_posts}')

# Get posts with media
cursor.execute("SELECT COUNT(*) FROM posts WHERE media_files != '[]' AND media_files IS NOT NULL")
posts_with_media = cursor.fetchone()[0]

print(f'🎬 Posts with media: {posts_with_media}')

# Get recent posts (2025)
cursor.execute('SELECT COUNT(*) FROM posts WHERE year = 2025')
recent_posts = cursor.fetchone()[0]

print(f'🔥 Recent posts (2025): {recent_posts}')

# Calculate media percentage
media_percentage = round((posts_with_media / total_posts) * 100) if total_posts > 0 else 0
print(f'📈 Media percentage: {media_percentage}%')

conn.close()

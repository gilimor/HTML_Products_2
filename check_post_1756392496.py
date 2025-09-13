#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sqlite3

def check_post():
    conn = sqlite3.connect('dist/blog/posts.db')
    cursor = conn.cursor()
    
    cursor.execute("SELECT post_id, content FROM posts WHERE post_id LIKE '%1756392496%'")
    results = cursor.fetchall()
    
    print('פוסטים עם 1756392496:')
    for row in results:
        print(f'ID: {row[0]}, Content: {row[1][:100]}...')
    
    conn.close()

if __name__ == "__main__":
    check_post()



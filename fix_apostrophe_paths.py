import os
import re
from pathlib import Path

def fix_media_paths_apostrophe():
    posts_dir = Path("blog/posts")
    fixed_count = 0
    
    for html_file in posts_dir.glob("*.html"):
        with open(html_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Check if it contains the problematic apostrophe path
        if "this_profile\\'s_activity_across_facebook" in content:
            # Replace with properly escaped apostrophe for URLs
            new_content = content.replace(
                "this_profile\\'s_activity_across_facebook",
                "this_profile%27s_activity_across_facebook"
            )
            
            if new_content != content:
                with open(html_file, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                fixed_count += 1
                print(f"Fixed: {html_file.name}")
    
    print(f"\nFixed {fixed_count} posts with apostrophe encoding")

if __name__ == "__main__":
    fix_media_paths_apostrophe()

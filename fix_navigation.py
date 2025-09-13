#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import glob

def fix_navigation_in_file(file_path):
    """Fix navigation JavaScript in a single file"""
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Replace the problematic JavaScript section
    old_js = '''    // Smooth scrolling for navigation
    document.querySelectorAll('.nav-item').forEach(item => {
      item.addEventListener('click', function(e) {
        e.preventDefault();
        const targetId = this.getAttribute('href').substring(1);
        const targetElement = document.getElementById(targetId);
        if (targetElement) {
          targetElement.scrollIntoView({
            behavior: 'smooth',
            block: 'start'
          });
          // Close navigation after clicking
          document.getElementById('navigation').classList.remove('show');
        }
      });
    });'''
    
    new_js = '''    // Navigation for week links
    document.querySelectorAll('.nav-item').forEach(item => {
      item.addEventListener('click', function(e) {
        const href = this.getAttribute('href');
        // If it's a week link, navigate to the page
        if (href && href.startsWith('week-')) {
          e.preventDefault();
          window.location.href = href;
        }
        // If it's a back link, navigate to main page
        else if (href && href.includes('marketing-posts-detailed.html')) {
          e.preventDefault();
          window.location.href = href;
        }
        // Close navigation after clicking
        document.getElementById('navigation').classList.remove('show');
      });
    });'''
    
    if old_js in content:
        content = content.replace(old_js, new_js)
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Fixed navigation in {file_path}")
        return True
    else:
        print(f"No navigation fix needed in {file_path}")
        return False

def main():
    """Fix navigation in all week files"""
    week_files = glob.glob('dist/he/marketing-weeks/week-*.html')
    
    fixed_count = 0
    for file_path in week_files:
        if fix_navigation_in_file(file_path):
            fixed_count += 1
    
    print(f"\nFixed navigation in {fixed_count} files out of {len(week_files)} total files")

if __name__ == "__main__":
    main()



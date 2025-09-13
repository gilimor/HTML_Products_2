"""
Blog Module
===========

Blog management, Facebook integration, and HTML generation.
"""

# Import modules only when needed to avoid circular imports
def get_facebook_importer():
    from .facebook_importer import FacebookImporter
    return FacebookImporter

def get_post_manager():
    from .post_manager import PostManager
    return PostManager

def get_html_generator():
    from .html_generator import HTMLGenerator
    return HTMLGenerator

__all__ = ['get_facebook_importer', 'get_post_manager', 'get_html_generator']

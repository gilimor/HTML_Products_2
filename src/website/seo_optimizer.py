#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SEO Optimizer Module
====================

Optimize website content for search engines.
"""

import re
from typing import Dict, List, Optional, Any, Tuple
from pathlib import Path
from core.config import ConfigManager
from utils.logger import Logger
from utils.helpers import Helpers


class SEOOptimizer:
    """Optimize website content for search engines"""
    
    def __init__(self, config_manager: Optional[ConfigManager] = None):
        self.config = config_manager or ConfigManager()
        self.logger = Logger.get_logger(__name__)
        self.helpers = Helpers()
        
        # SEO configuration
        self.meta_description_length = self.config.get('seo.meta_description_length', 160)
        self.meta_title_length = self.config.get('seo.meta_title_length', 60)
        self.sitemap_enabled = self.config.get('seo.sitemap_enabled', True)
    
    def optimize_title(self, title: str, max_length: Optional[int] = None) -> str:
        """
        Optimize page title for SEO
        
        Args:
            title: Original title
            max_length: Maximum title length
            
        Returns:
            Optimized title
        """
        max_length = max_length or self.meta_title_length
        
        if len(title) <= max_length:
            return title
        
        # Truncate at word boundary
        truncated = title[:max_length]
        last_space = truncated.rfind(' ')
        
        if last_space > max_length * 0.8:  # If we can keep at least 80% of the title
            return truncated[:last_space] + '...'
        
        return truncated + '...'
    
    def optimize_description(self, description: str, max_length: Optional[int] = None) -> str:
        """
        Optimize meta description for SEO
        
        Args:
            description: Original description
            max_length: Maximum description length
            
        Returns:
            Optimized description
        """
        max_length = max_length or self.meta_description_length
        
        if len(description) <= max_length:
            return description
        
        # Truncate at word boundary
        truncated = description[:max_length]
        last_space = truncated.rfind(' ')
        
        if last_space > max_length * 0.8:  # If we can keep at least 80% of the description
            return truncated[:last_space] + '...'
        
        return truncated + '...'
    
    def generate_meta_tags(self, page_data: Dict[str, Any]) -> Dict[str, str]:
        """
        Generate optimized meta tags for a page
        
        Args:
            page_data: Page data dictionary
            
        Returns:
            Dictionary of meta tags
        """
        # Extract and optimize basic data
        title = page_data.get('title', '')
        description = page_data.get('description', '')
        keywords = page_data.get('keywords', [])
        language = page_data.get('language', 'he')
        
        optimized_title = self.optimize_title(title)
        optimized_description = self.optimize_description(description)
        keywords_str = ', '.join(keywords) if keywords else ''
        
        # Build meta tags
        meta_tags = self._build_basic_meta_tags(optimized_title, optimized_description, keywords_str, language)
        meta_tags.update(self._build_open_graph_tags(optimized_title, optimized_description, language))
        meta_tags.update(self._build_twitter_card_tags(optimized_title, optimized_description))
        
        return meta_tags
    
    def _build_basic_meta_tags(self, title: str, description: str, keywords: str, language: str) -> Dict[str, str]:
        """Build basic meta tags"""
        return {
            'title': title,
            'description': description,
            'keywords': keywords,
            'language': language,
            'robots': 'index, follow',
            'viewport': 'width=device-width, initial-scale=1.0',
            'charset': 'UTF-8'
        }
    
    def _build_open_graph_tags(self, title: str, description: str, language: str) -> Dict[str, str]:
        """Build Open Graph meta tags"""
        return {
            'og:title': title,
            'og:description': description,
            'og:type': 'website',
            'og:locale': 'he_IL' if language == 'he' else 'en_US'
        }
    
    def _build_twitter_card_tags(self, title: str, description: str) -> Dict[str, str]:
        """Build Twitter Card meta tags"""
        return {
            'twitter:card': 'summary_large_image',
            'twitter:title': title,
            'twitter:description': description
        }
    
    def generate_structured_data(self, page_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate structured data (JSON-LD) for a page
        
        Args:
            page_data: Page data dictionary
            
        Returns:
            Structured data dictionary
        """
        page_type = page_data.get('type', 'WebPage')
        
        if page_type == 'WebPage':
            return self._generate_webpage_structured_data(page_data)
        elif page_type == 'Product':
            return self._generate_product_structured_data(page_data)
        elif page_type == 'BlogPosting':
            return self._generate_blogpost_structured_data(page_data)
        else:
            return self._generate_webpage_structured_data(page_data)
    
    def _generate_webpage_structured_data(self, page_data: Dict[str, Any]) -> Dict[str, Any]:
        """Generate structured data for a webpage"""
        return {
            "@context": "https://schema.org",
            "@type": "WebPage",
            "name": page_data.get('title', ''),
            "description": page_data.get('description', ''),
            "url": page_data.get('url', ''),
            "inLanguage": page_data.get('language', 'he'),
            "isPartOf": {
                "@type": "WebSite",
                "name": "לימור שקד - קוסמטיקה מתקדמת",
                "url": "https://limorshaked.com"
            }
        }
    
    def _generate_product_structured_data(self, page_data: Dict[str, Any]) -> Dict[str, Any]:
        """Generate structured data for a product"""
        return {
            "@context": "https://schema.org",
            "@type": "Product",
            "name": page_data.get('title', ''),
            "description": page_data.get('description', ''),
            "image": page_data.get('image', ''),
            "brand": {
                "@type": "Brand",
                "name": "לימור שקד"
            },
            "offers": {
                "@type": "Offer",
                "price": page_data.get('price', ''),
                "priceCurrency": "ILS",
                "availability": "https://schema.org/InStock"
            }
        }
    
    def _generate_blogpost_structured_data(self, page_data: Dict[str, Any]) -> Dict[str, Any]:
        """Generate structured data for a blog post"""
        return {
            "@context": "https://schema.org",
            "@type": "BlogPosting",
            "headline": page_data.get('title', ''),
            "description": page_data.get('description', ''),
            "datePublished": page_data.get('date_published', ''),
            "dateModified": page_data.get('date_modified', ''),
            "author": {
                "@type": "Person",
                "name": "לימור שקד"
            },
            "publisher": {
                "@type": "Organization",
                "name": "לימור שקד - קוסמטיקה מתקדמת",
                "logo": {
                    "@type": "ImageObject",
                    "url": "https://limorshaked.com/logo.png"
                }
            }
        }
    
    def generate_sitemap(self, pages: List[Dict[str, Any]]) -> str:
        """
        Generate XML sitemap
        
        Args:
            pages: List of page data dictionaries
            
        Returns:
            XML sitemap string
        """
        sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n'
        sitemap += '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        
        for page in pages:
            url = page.get('url', '')
            lastmod = page.get('last_modified', '')
            changefreq = page.get('change_frequency', 'monthly')
            priority = page.get('priority', '0.5')
            
            sitemap += '  <url>\n'
            sitemap += f'    <loc>{url}</loc>\n'
            if lastmod:
                sitemap += f'    <lastmod>{lastmod}</lastmod>\n'
            sitemap += f'    <changefreq>{changefreq}</changefreq>\n'
            sitemap += f'    <priority>{priority}</priority>\n'
            sitemap += '  </url>\n'
        
        sitemap += '</urlset>'
        return sitemap
    
    def generate_robots_txt(self, base_url: str = 'https://limorshaked.com') -> str:
        """
        Generate robots.txt file
        
        Args:
            base_url: Base URL of the website
            
        Returns:
            robots.txt content
        """
        return f"""User-agent: *
Allow: /

Sitemap: {base_url}/sitemap.xml

# Disallow admin and private areas
Disallow: /admin/
Disallow: /private/
Disallow: /api/
"""
    
    def analyze_keywords(self, text: str, min_length: int = 3) -> List[Tuple[str, int]]:
        """
        Analyze text and extract keyword frequency
        
        Args:
            text: Text to analyze
            min_length: Minimum keyword length
            
        Returns:
            List of (keyword, frequency) tuples
        """
        # Clean text
        text = re.sub(r'[^\w\s]', ' ', text.lower())
        words = text.split()
        
        # Filter words by length and common stop words
        stop_words = {'את', 'של', 'על', 'ב', 'ל', 'ה', 'ו', 'או', 'כי', 'אם', 'כאשר', 'the', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by'}
        
        filtered_words = [word for word in words if len(word) >= min_length and word not in stop_words]
        
        # Count frequency
        word_count = {}
        for word in filtered_words:
            word_count[word] = word_count.get(word, 0) + 1
        
        # Sort by frequency
        return sorted(word_count.items(), key=lambda x: x[1], reverse=True)
    
    def suggest_keywords(self, content: str, title: str = '', description: str = '') -> List[str]:
        """
        Suggest keywords based on content analysis
        
        Args:
            content: Main content text
            title: Page title
            description: Page description
            
        Returns:
            List of suggested keywords
        """
        # Combine all text
        full_text = f"{title} {description} {content}"
        
        # Analyze keywords
        keywords = self.analyze_keywords(full_text)
        
        # Return top keywords
        return [keyword for keyword, freq in keywords[:10]]
    
    def check_seo_score(self, page_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Check SEO score for a page
        
        Args:
            page_data: Page data dictionary
            
        Returns:
            SEO score and recommendations
        """
        score = 0
        max_score = 100
        recommendations = []
        
        # Check basic elements
        title_score, title_recs = self._check_title_seo(page_data.get('title', ''))
        score += title_score
        recommendations.extend(title_recs)
        
        desc_score, desc_recs = self._check_description_seo(page_data.get('description', ''))
        score += desc_score
        recommendations.extend(desc_recs)
        
        keywords_score, keywords_recs = self._check_keywords_seo(page_data.get('keywords', []))
        score += keywords_score
        recommendations.extend(keywords_recs)
        
        # Check content elements
        content = page_data.get('content', '')
        content_score, content_recs = self._check_content_seo(content)
        score += content_score
        recommendations.extend(content_recs)
        
        return {
            'score': score,
            'max_score': max_score,
            'percentage': round((score / max_score) * 100, 1),
            'recommendations': recommendations
        }
    
    def _check_title_seo(self, title: str) -> Tuple[int, List[str]]:
        """Check title SEO score"""
        if not title:
            return 0, ["Missing title"]
        
        if 30 <= len(title) <= 60:
            return 20, []
        else:
            return 0, ["Title should be between 30-60 characters"]
    
    def _check_description_seo(self, description: str) -> Tuple[int, List[str]]:
        """Check description SEO score"""
        if not description:
            return 0, ["Missing description"]
        
        if 120 <= len(description) <= 160:
            return 20, []
        else:
            return 0, ["Description should be between 120-160 characters"]
    
    def _check_keywords_seo(self, keywords: List[str]) -> Tuple[int, List[str]]:
        """Check keywords SEO score"""
        if keywords:
            return 15, []
        else:
            return 0, ["Missing keywords"]
    
    def _check_content_seo(self, content: str) -> Tuple[int, List[str]]:
        """Check content SEO score"""
        score = 0
        recommendations = []
        
        # Check content length
        if len(content) >= 300:
            score += 15
        else:
            recommendations.append("Content should be at least 300 characters")
        
        # Check headings
        if '<h1>' in content or '<h2>' in content:
            score += 10
        else:
            recommendations.append("Add headings (H1, H2) to content")
        
        # Check images
        if '<img' in content:
            score += 10
        else:
            recommendations.append("Add images to content")
        
        # Check internal links
        if '<a href=' in content:
            score += 10
        else:
            recommendations.append("Add internal links")
        
        return score, recommendations
    
    def save_sitemap(self, pages: List[Dict[str, Any]], file_path: str) -> bool:
        """
        Save sitemap to file
        
        Args:
            pages: List of page data
            file_path: Path to save sitemap
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            sitemap_content = self.generate_sitemap(pages)
            
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(sitemap_content)
            
            self.logger.info(f"Saved sitemap to {file_path}")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to save sitemap: {e}")
            return False
    
    def save_robots_txt(self, file_path: str, base_url: str = 'https://limorshaked.com') -> bool:
        """
        Save robots.txt to file
        
        Args:
            file_path: Path to save robots.txt
            base_url: Base URL of the website
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            robots_content = self.generate_robots_txt(base_url)
            
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(robots_content)
            
            self.logger.info(f"Saved robots.txt to {file_path}")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to save robots.txt: {e}")
            return False


def main():
    """Test SEO optimizer"""
    optimizer = SEOOptimizer()
    
    # Test title optimization
    title = "לימור שקד - קוסמטיקה מתקדמת וטיפוח עור הפנים והגוף"
    optimized_title = optimizer.optimize_title(title)
    print(f"Original title: {title}")
    print(f"Optimized title: {optimized_title}")
    
    # Test description optimization
    description = "לימור שקד מביאה לכם את המוצרים הטובים ביותר לטיפוח העור והפנים. מוצרי קוסמטיקה איכותיים וטבעיים עם המלצות מקצועיות"
    optimized_description = optimizer.optimize_description(description)
    print(f"\nOriginal description: {description}")
    print(f"Optimized description: {optimized_description}")
    
    # Test meta tags generation
    page_data = {
        'title': title,
        'description': description,
        'keywords': ['קוסמטיקה', 'יופי', 'טיפוח', 'עור'],
        'language': 'he'
    }
    
    meta_tags = optimizer.generate_meta_tags(page_data)
    print(f"\nMeta tags: {meta_tags}")
    
    # Test SEO score
    seo_score = optimizer.check_seo_score(page_data)
    print(f"\nSEO Score: {seo_score['percentage']}%")
    print(f"Recommendations: {seo_score['recommendations']}")


if __name__ == "__main__":
    main()

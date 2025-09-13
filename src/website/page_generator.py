#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Page Generator Module
=====================

Generate HTML pages for the website.
"""

import os
from pathlib import Path
from typing import Dict, List, Optional, Any
from datetime import datetime
from core.config import ConfigManager
from utils.logger import Logger
from utils.helpers import Helpers


class PageGenerator:
    """Generate HTML pages for the website"""
    
    def __init__(self, config_manager: Optional[ConfigManager] = None):
        self.config = config_manager or ConfigManager()
        self.logger = Logger.get_logger(__name__)
        self.helpers = Helpers()
        
        # Set up paths
        self.base_dir = Path(self.config.get('website.base_dir', '.'))
        self.dist_dir = self.base_dir / "dist"
        self.he_dir = self.dist_dir / "he"
        self.en_dir = self.dist_dir / "en"
        
        # Ensure directories exist
        self.he_dir.mkdir(parents=True, exist_ok=True)
        self.en_dir.mkdir(parents=True, exist_ok=True)
    
    def generate_home_page(self, language: str = 'he') -> str:
        """
        Generate home page HTML
        
        Args:
            language: Language code ('he' or 'en')
            
        Returns:
            HTML content string
        """
        if language == 'he':
            return self._generate_hebrew_home_page()
        else:
            return self._generate_english_home_page()
    
    def _generate_hebrew_home_page(self) -> str:
        """Generate Hebrew home page"""
        return f"""<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>לימור שקד - קוסמטיקה מתקדמת</title>
    <meta name="description" content="לימור שקד - מומחית לקוסמטיקה מתקדמת וטיפוח עור. מוצרים איכותיים וטיפים מקצועיים">
    <meta name="keywords" content="קוסמטיקה, יופי, טיפוח, עור, לימור שקד, מוצרים">
    <style>
        {self._get_hebrew_styles()}
    </style>
</head>
<body>
    <div class="container">
        <header class="main-header">
            <nav class="main-nav">
                <div class="nav-brand">
                    <h1>לימור שקד</h1>
                    <p>קוסמטיקה מתקדמת</p>
                </div>
                <ul class="nav-menu">
                    <li><a href="#home" class="nav-link active">בית</a></li>
                    <li><a href="#products" class="nav-link">מוצרים</a></li>
                    <li><a href="#blog" class="nav-link">בלוג</a></li>
                    <li><a href="#about" class="nav-link">אודות</a></li>
                    <li><a href="#contact" class="nav-link">צור קשר</a></li>
                </ul>
            </nav>
        </header>
        
        <main class="main-content">
            <section id="home" class="hero-section">
                <div class="hero-content">
                    <h2>ברוכים הבאים לעולם הקוסמטיקה המתקדמת</h2>
                    <p>לימור שקד מביאה לכם את המוצרים הטובים ביותר לטיפוח העור והפנים</p>
                    <div class="hero-buttons">
                        <a href="#products" class="btn btn-primary">גלה מוצרים</a>
                        <a href="#blog" class="btn btn-secondary">קרא בלוג</a>
                    </div>
                </div>
                <div class="hero-image">
                    <img src="images/hero-image.jpg" alt="לימור שקד - קוסמטיקה מתקדמת">
                </div>
            </section>
            
            <section id="products" class="products-section">
                <div class="section-header">
                    <h2>המוצרים שלנו</h2>
                    <p>מוצרי קוסמטיקה איכותיים וטבעיים</p>
                </div>
                <div class="products-grid" id="products-grid">
                    <!-- Products will be loaded dynamically -->
                </div>
            </section>
            
            <section id="blog" class="blog-section">
                <div class="section-header">
                    <h2>הבלוג שלנו</h2>
                    <p>טיפים מקצועיים ומידע עדכני</p>
                </div>
                <div class="blog-preview">
                    <div class="blog-card">
                        <img src="images/blog-1.jpg" alt="טיפים לעור בריא">
                        <div class="blog-content">
                            <h3>טיפים לעור בריא</h3>
                            <p>כיצד לשמור על עור בריא ויפה כל השנה</p>
                            <a href="../blog/index.html" class="read-more">קרא עוד</a>
                        </div>
                    </div>
                    <div class="blog-card">
                        <img src="images/blog-2.jpg" alt="מוצרי קוסמטיקה">
                        <div class="blog-content">
                            <h3>מוצרי קוסמטיקה מומלצים</h3>
                            <p>המוצרים הטובים ביותר לטיפוח העור</p>
                            <a href="../blog/index.html" class="read-more">קרא עוד</a>
                        </div>
                    </div>
                </div>
            </section>
            
            <section id="about" class="about-section">
                <div class="about-content">
                    <div class="about-text">
                        <h2>אודות לימור שקד</h2>
                        <p>לימור שקד היא מומחית לקוסמטיקה מתקדמת עם ניסיון של למעלה מ-15 שנה בתחום. היא מתמחה בטיפוח עור הפנים והגוף, ומביאה לכם את המוצרים הטובים ביותר מהשוק.</p>
                        <p>המוצרים שלנו נבחרים בקפידה ומבוססים על מחקרים מדעיים עדכניים, תוך התמקדות באיכות, בטיחות ויעילות.</p>
                    </div>
                    <div class="about-image">
                        <img src="images/about-image.jpg" alt="לימור שקד">
                    </div>
                </div>
            </section>
            
            <section id="contact" class="contact-section">
                <div class="section-header">
                    <h2>צור קשר</h2>
                    <p>נשמח לשמוע ממך</p>
                </div>
                <div class="contact-content">
                    <div class="contact-info">
                        <div class="contact-item">
                            <h3>טלפון</h3>
                            <p>050-123-4567</p>
                        </div>
                        <div class="contact-item">
                            <h3>אימייל</h3>
                            <p>info@limorshaked.com</p>
                        </div>
                        <div class="contact-item">
                            <h3>כתובת</h3>
                            <p>רחוב הרצל 123, תל אביב</p>
                        </div>
                    </div>
                    <div class="contact-form">
                        <form>
                            <input type="text" placeholder="שם מלא" required>
                            <input type="email" placeholder="אימייל" required>
                            <textarea placeholder="הודעה" rows="5" required></textarea>
                            <button type="submit" class="btn btn-primary">שלח הודעה</button>
                        </form>
                    </div>
                </div>
            </section>
        </main>
        
        <footer class="main-footer">
            <div class="footer-content">
                <div class="footer-section">
                    <h3>לימור שקד</h3>
                    <p>קוסמטיקה מתקדמת וטיפוח עור</p>
                </div>
                <div class="footer-section">
                    <h3>קישורים מהירים</h3>
                    <ul>
                        <li><a href="#products">מוצרים</a></li>
                        <li><a href="#blog">בלוג</a></li>
                        <li><a href="#about">אודות</a></li>
                        <li><a href="#contact">צור קשר</a></li>
                    </ul>
                </div>
                <div class="footer-section">
                    <h3>עקבו אחרינו</h3>
                    <div class="social-links">
                        <a href="#" class="social-link">פייסבוק</a>
                        <a href="#" class="social-link">אינסטגרם</a>
                        <a href="#" class="social-link">יוטיוב</a>
                    </div>
                </div>
            </div>
            <div class="footer-bottom">
                <p>&copy; 2025 לימור שקד. כל הזכויות שמורות.</p>
            </div>
        </footer>
    </div>
    
    <script>
        {self._get_hebrew_scripts()}
    </script>
</body>
</html>"""
    
    def _generate_english_home_page(self) -> str:
        """Generate English home page"""
        return f"""<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Limor Shaked - Advanced Cosmetics</title>
    <meta name="description" content="Limor Shaked - Expert in advanced cosmetics and skin care. Quality products and professional tips">
    <meta name="keywords" content="cosmetics, beauty, skin care, Limor Shaked, products">
    <style>
        {self._get_english_styles()}
    </style>
</head>
<body>
    <div class="container">
        <header class="main-header">
            <nav class="main-nav">
                <div class="nav-brand">
                    <h1>Limor Shaked</h1>
                    <p>Advanced Cosmetics</p>
                </div>
                <ul class="nav-menu">
                    <li><a href="#home" class="nav-link active">Home</a></li>
                    <li><a href="#products" class="nav-link">Products</a></li>
                    <li><a href="#blog" class="nav-link">Blog</a></li>
                    <li><a href="#about" class="nav-link">About</a></li>
                    <li><a href="#contact" class="nav-link">Contact</a></li>
                </ul>
            </nav>
        </header>
        
        <main class="main-content">
            <section id="home" class="hero-section">
                <div class="hero-content">
                    <h2>Welcome to Advanced Cosmetics</h2>
                    <p>Limor Shaked brings you the best products for skin and face care</p>
                    <div class="hero-buttons">
                        <a href="#products" class="btn btn-primary">Discover Products</a>
                        <a href="#blog" class="btn btn-secondary">Read Blog</a>
                    </div>
                </div>
                <div class="hero-image">
                    <img src="images/hero-image.jpg" alt="Limor Shaked - Advanced Cosmetics">
                </div>
            </section>
            
            <section id="products" class="products-section">
                <div class="section-header">
                    <h2>Our Products</h2>
                    <p>Quality and natural cosmetic products</p>
                </div>
                <div class="products-grid" id="products-grid">
                    <!-- Products will be loaded dynamically -->
                </div>
            </section>
            
            <section id="blog" class="blog-section">
                <div class="section-header">
                    <h2>Our Blog</h2>
                    <p>Professional tips and up-to-date information</p>
                </div>
                <div class="blog-preview">
                    <div class="blog-card">
                        <img src="images/blog-1.jpg" alt="Healthy skin tips">
                        <div class="blog-content">
                            <h3>Healthy Skin Tips</h3>
                            <p>How to maintain healthy and beautiful skin all year round</p>
                            <a href="../blog/index.html" class="read-more">Read More</a>
                        </div>
                    </div>
                    <div class="blog-card">
                        <img src="images/blog-2.jpg" alt="Recommended cosmetics">
                        <div class="blog-content">
                            <h3>Recommended Cosmetics</h3>
                            <p>The best products for skin care</p>
                            <a href="../blog/index.html" class="read-more">Read More</a>
                        </div>
                    </div>
                </div>
            </section>
            
            <section id="about" class="about-section">
                <div class="about-content">
                    <div class="about-text">
                        <h2>About Limor Shaked</h2>
                        <p>Limor Shaked is an expert in advanced cosmetics with over 15 years of experience in the field. She specializes in facial and body skin care, bringing you the best products from the market.</p>
                        <p>Our products are carefully selected and based on current scientific research, focusing on quality, safety and effectiveness.</p>
                    </div>
                    <div class="about-image">
                        <img src="images/about-image.jpg" alt="Limor Shaked">
                    </div>
                </div>
            </section>
            
            <section id="contact" class="contact-section">
                <div class="section-header">
                    <h2>Contact Us</h2>
                    <p>We'd love to hear from you</p>
                </div>
                <div class="contact-content">
                    <div class="contact-info">
                        <div class="contact-item">
                            <h3>Phone</h3>
                            <p>050-123-4567</p>
                        </div>
                        <div class="contact-item">
                            <h3>Email</h3>
                            <p>info@limorshaked.com</p>
                        </div>
                        <div class="contact-item">
                            <h3>Address</h3>
                            <p>Herzl Street 123, Tel Aviv</p>
                        </div>
                    </div>
                    <div class="contact-form">
                        <form>
                            <input type="text" placeholder="Full Name" required>
                            <input type="email" placeholder="Email" required>
                            <textarea placeholder="Message" rows="5" required></textarea>
                            <button type="submit" class="btn btn-primary">Send Message</button>
                        </form>
                    </div>
                </div>
            </section>
        </main>
        
        <footer class="main-footer">
            <div class="footer-content">
                <div class="footer-section">
                    <h3>Limor Shaked</h3>
                    <p>Advanced cosmetics and skin care</p>
                </div>
                <div class="footer-section">
                    <h3>Quick Links</h3>
                    <ul>
                        <li><a href="#products">Products</a></li>
                        <li><a href="#blog">Blog</a></li>
                        <li><a href="#about">About</a></li>
                        <li><a href="#contact">Contact</a></li>
                    </ul>
                </div>
                <div class="footer-section">
                    <h3>Follow Us</h3>
                    <div class="social-links">
                        <a href="#" class="social-link">Facebook</a>
                        <a href="#" class="social-link">Instagram</a>
                        <a href="#" class="social-link">YouTube</a>
                    </div>
                </div>
            </div>
            <div class="footer-bottom">
                <p>&copy; 2025 Limor Shaked. All rights reserved.</p>
            </div>
        </footer>
    </div>
    
    <script>
        {self._get_english_scripts()}
    </script>
</body>
</html>"""
    
    def _get_hebrew_styles(self) -> str:
        """Get CSS styles for Hebrew pages"""
        return """
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: #333;
            direction: rtl;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
            padding: 0 20px;
        }
        
        .main-header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 1rem 0;
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            z-index: 1000;
        }
        
        .main-nav {
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        
        .nav-brand h1 {
            font-size: 2rem;
            font-weight: 300;
        }
        
        .nav-brand p {
            font-size: 0.9rem;
            opacity: 0.8;
        }
        
        .nav-menu {
            display: flex;
            list-style: none;
            gap: 2rem;
        }
        
        .nav-link {
            color: white;
            text-decoration: none;
            padding: 0.5rem 1rem;
            border-radius: 5px;
            transition: background-color 0.3s;
        }
        
        .nav-link:hover,
        .nav-link.active {
            background-color: rgba(255, 255, 255, 0.2);
        }
        
        .main-content {
            margin-top: 80px;
        }
        
        .hero-section {
            display: flex;
            align-items: center;
            min-height: 80vh;
            padding: 4rem 0;
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        }
        
        .hero-content {
            flex: 1;
            padding: 2rem;
        }
        
        .hero-content h2 {
            font-size: 3rem;
            margin-bottom: 1rem;
            color: #333;
        }
        
        .hero-content p {
            font-size: 1.2rem;
            margin-bottom: 2rem;
            color: #666;
        }
        
        .hero-buttons {
            display: flex;
            gap: 1rem;
        }
        
        .btn {
            padding: 1rem 2rem;
            border: none;
            border-radius: 5px;
            text-decoration: none;
            font-size: 1rem;
            cursor: pointer;
            transition: all 0.3s;
        }
        
        .btn-primary {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
        }
        
        .btn-primary:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(0,0,0,0.2);
        }
        
        .btn-secondary {
            background: transparent;
            color: #667eea;
            border: 2px solid #667eea;
        }
        
        .btn-secondary:hover {
            background: #667eea;
            color: white;
        }
        
        .hero-image {
            flex: 1;
            text-align: center;
        }
        
        .hero-image img {
            max-width: 100%;
            height: auto;
            border-radius: 10px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
        }
        
        .section-header {
            text-align: center;
            margin-bottom: 3rem;
        }
        
        .section-header h2 {
            font-size: 2.5rem;
            margin-bottom: 1rem;
            color: #333;
        }
        
        .section-header p {
            font-size: 1.1rem;
            color: #666;
        }
        
        .products-section,
        .blog-section,
        .about-section,
        .contact-section {
            padding: 4rem 0;
        }
        
        .products-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 2rem;
        }
        
        .blog-preview {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
            gap: 2rem;
        }
        
        .blog-card {
            background: white;
            border-radius: 10px;
            overflow: hidden;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
            transition: transform 0.3s;
        }
        
        .blog-card:hover {
            transform: translateY(-5px);
        }
        
        .blog-card img {
            width: 100%;
            height: 200px;
            object-fit: cover;
        }
        
        .blog-content {
            padding: 1.5rem;
        }
        
        .blog-content h3 {
            font-size: 1.5rem;
            margin-bottom: 1rem;
            color: #333;
        }
        
        .blog-content p {
            color: #666;
            margin-bottom: 1rem;
        }
        
        .read-more {
            color: #667eea;
            text-decoration: none;
            font-weight: 500;
        }
        
        .read-more:hover {
            text-decoration: underline;
        }
        
        .about-content {
            display: flex;
            align-items: center;
            gap: 3rem;
        }
        
        .about-text {
            flex: 1;
        }
        
        .about-text h2 {
            font-size: 2.5rem;
            margin-bottom: 1.5rem;
            color: #333;
        }
        
        .about-text p {
            font-size: 1.1rem;
            margin-bottom: 1rem;
            color: #666;
        }
        
        .about-image {
            flex: 1;
            text-align: center;
        }
        
        .about-image img {
            max-width: 100%;
            height: auto;
            border-radius: 10px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
        }
        
        .contact-content {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 3rem;
        }
        
        .contact-info {
            display: flex;
            flex-direction: column;
            gap: 2rem;
        }
        
        .contact-item h3 {
            font-size: 1.5rem;
            margin-bottom: 0.5rem;
            color: #333;
        }
        
        .contact-item p {
            font-size: 1.1rem;
            color: #666;
        }
        
        .contact-form {
            background: white;
            padding: 2rem;
            border-radius: 10px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }
        
        .contact-form input,
        .contact-form textarea {
            width: 100%;
            padding: 1rem;
            margin-bottom: 1rem;
            border: 1px solid #ddd;
            border-radius: 5px;
            font-size: 1rem;
        }
        
        .contact-form textarea {
            resize: vertical;
        }
        
        .main-footer {
            background: #333;
            color: white;
            padding: 3rem 0 1rem;
        }
        
        .footer-content {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 2rem;
            margin-bottom: 2rem;
        }
        
        .footer-section h3 {
            font-size: 1.5rem;
            margin-bottom: 1rem;
        }
        
        .footer-section ul {
            list-style: none;
        }
        
        .footer-section ul li {
            margin-bottom: 0.5rem;
        }
        
        .footer-section ul li a {
            color: #ccc;
            text-decoration: none;
        }
        
        .footer-section ul li a:hover {
            color: white;
        }
        
        .social-links {
            display: flex;
            gap: 1rem;
        }
        
        .social-link {
            color: #ccc;
            text-decoration: none;
            padding: 0.5rem 1rem;
            border: 1px solid #ccc;
            border-radius: 5px;
            transition: all 0.3s;
        }
        
        .social-link:hover {
            background: #667eea;
            border-color: #667eea;
            color: white;
        }
        
        .footer-bottom {
            text-align: center;
            padding-top: 2rem;
            border-top: 1px solid #555;
            color: #ccc;
        }
        
        @media (max-width: 768px) {
            .nav-menu {
                display: none;
            }
            
            .hero-section {
                flex-direction: column;
                text-align: center;
            }
            
            .about-content {
                flex-direction: column;
            }
            
            .contact-content {
                grid-template-columns: 1fr;
            }
        }
        """
    
    def _get_english_styles(self) -> str:
        """Get CSS styles for English pages"""
        return self._get_hebrew_styles().replace('direction: rtl;', 'direction: ltr;')
    
    def _get_hebrew_scripts(self) -> str:
        """Get JavaScript for Hebrew pages"""
        return """
        // Smooth scrolling for navigation links
        document.querySelectorAll('a[href^="#"]').forEach(anchor => {
            anchor.addEventListener('click', function (e) {
                e.preventDefault();
                const target = document.querySelector(this.getAttribute('href'));
                if (target) {
                    target.scrollIntoView({
                        behavior: 'smooth',
                        block: 'start'
                    });
                }
            });
        });
        
        // Load products dynamically
        function loadProducts() {
            // This would typically load from an API or JSON file
            const productsGrid = document.getElementById('products-grid');
            if (productsGrid) {
                productsGrid.innerHTML = '<p>טוען מוצרים...</p>';
                // Add actual product loading logic here
            }
        }
        
        // Initialize page
        document.addEventListener('DOMContentLoaded', function() {
            loadProducts();
        });
        """
    
    def _get_english_scripts(self) -> str:
        """Get JavaScript for English pages"""
        return """
        // Smooth scrolling for navigation links
        document.querySelectorAll('a[href^="#"]').forEach(anchor => {
            anchor.addEventListener('click', function (e) {
                e.preventDefault();
                const target = document.querySelector(this.getAttribute('href'));
                if (target) {
                    target.scrollIntoView({
                        behavior: 'smooth',
                        block: 'start'
                    });
                }
            });
        });
        
        // Load products dynamically
        function loadProducts() {
            // This would typically load from an API or JSON file
            const productsGrid = document.getElementById('products-grid');
            if (productsGrid) {
                productsGrid.innerHTML = '<p>Loading products...</p>';
                // Add actual product loading logic here
            }
        }
        
        // Initialize page
        document.addEventListener('DOMContentLoaded', function() {
            loadProducts();
        });
        """
    
    def save_home_page(self, language: str = 'he') -> bool:
        """
        Save home page HTML to file
        
        Args:
            language: Language code ('he' or 'en')
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            html_content = self.generate_home_page(language)
            
            if language == 'he':
                file_path = self.he_dir / "index.html"
            else:
                file_path = self.en_dir / "index.html"
            
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(html_content)
            
            self.logger.info(f"Saved {language} home page: {file_path}")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to save {language} home page: {e}")
            return False
    
    def generate_products_page(self, products: List[Dict[str, Any]], language: str = 'he') -> str:
        """
        Generate products page HTML
        
        Args:
            products: List of product data
            language: Language code ('he' or 'en')
            
        Returns:
            HTML content string
        """
        # This would generate a dedicated products page
        # For now, return a simple placeholder
        return f"<h1>Products Page - {language}</h1><p>Products will be displayed here</p>"
    
    def generate_about_page(self, language: str = 'he') -> str:
        """
        Generate about page HTML
        
        Args:
            language: Language code ('he' or 'en')
            
        Returns:
            HTML content string
        """
        # This would generate a dedicated about page
        # For now, return a simple placeholder
        return f"<h1>About Page - {language}</h1><p>About information will be displayed here</p>"


def main():
    """Test page generator"""
    generator = PageGenerator()
    
    # Test generating Hebrew home page
    he_html = generator.generate_home_page('he')
    print(f"Generated Hebrew home page: {len(he_html)} characters")
    
    # Test generating English home page
    en_html = generator.generate_home_page('en')
    print(f"Generated English home page: {len(en_html)} characters")
    
    # Test saving pages
    he_saved = generator.save_home_page('he')
    en_saved = generator.save_home_page('en')
    print(f"Hebrew page saved: {he_saved}")
    print(f"English page saved: {en_saved}")


if __name__ == "__main__":
    main()

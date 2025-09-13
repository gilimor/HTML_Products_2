#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import json
from datetime import datetime, timedelta

# Base template for week pages
WEEK_TEMPLATE = '''<!doctype html>
<html lang="he" dir="rtl">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width,initial-scale=1" />
  <meta name="theme-color" content="#ffffff" />
  <title>שבוע {week_num} - 180 פוסטים יומיים | לימור שקד</title>
  <meta name="description" content="שבוע {week_num} - 7 פוסטים יומיים מפורטים עם טקסטים, המלצות וידיאו, האשטאגים ותזמון אופטימלי למדיות החברתיות." />
  <style>
    .version-selector {{
      position: fixed !important; 
      top: 10px !important; 
      left: 10px !important; 
      z-index: 9999 !important;
      background: white !important; 
      padding: 0.5rem !important; 
      border-radius: 8px !important; 
      box-shadow: 0 2px 8px rgba(0,0,0,0.3) !important;
      border: 2px solid #007bff !important;
    }}
    .version-selector select {{
      border: 1px solid #ddd !important; 
      padding: 0.5rem !important; 
      border-radius: 4px !important;
      background: white !important;
    }}
    .version-selector label {{
      font-weight: bold !important;
      color: #333 !important;
    }}
    .post-detail {{
      background: #f8f9fa;
      border-radius: 12px;
      padding: 1.5rem;
      margin-bottom: 1.5rem;
      border-right: 4px solid #007bff;
    }}
    .post-header {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 1rem;
    }}
    .post-day {{
      background: #007bff;
      color: white;
      padding: 0.5rem 1rem;
      border-radius: 20px;
      font-weight: bold;
    }}
    .post-type {{
      background: #28a745;
      color: white;
      padding: 0.3rem 0.8rem;
      border-radius: 15px;
      font-size: 0.9rem;
    }}
    .post-content {{
      margin-bottom: 1rem;
    }}
    .post-text {{
      background: white;
      padding: 1rem;
      border-radius: 8px;
      border: 1px solid #e9ecef;
      font-family: 'Courier New', monospace;
      white-space: pre-line;
      margin-bottom: 1rem;
    }}
    .post-details {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
      gap: 1rem;
    }}
    .detail-item {{
      background: white;
      padding: 1rem;
      border-radius: 8px;
      border: 1px solid #e9ecef;
    }}
    .detail-label {{
      font-weight: bold;
      color: #007bff;
      margin-bottom: 0.5rem;
    }}
    .hashtags {{
      display: flex;
      flex-wrap: wrap;
      gap: 0.5rem;
    }}
    .hashtag {{
      background: #e9ecef;
      color: #495057;
      padding: 0.2rem 0.5rem;
      border-radius: 12px;
      font-size: 0.8rem;
    }}
    .week-header {{
      background: linear-gradient(135deg, #007bff, #0056b3);
      color: white;
      padding: 1rem;
      border-radius: 12px;
      margin: 2rem 0 1rem 0;
      text-align: center;
    }}
    .navigation {{
      position: fixed;
      top: 50%;
      right: 20px;
      transform: translateY(-50%);
      background: white;
      border-radius: 12px;
      padding: 1rem;
      box-shadow: 0 4px 12px rgba(0,0,0,0.15);
      z-index: 1000;
      max-height: 80vh;
      overflow-y: auto;
      width: 200px;
      display: none;
    }}
    
    .navigation.show {{
      display: block;
    }}
    
    .nav-toggle {{
      position: fixed;
      top: 20px;
      right: 20px;
      background: #007bff;
      color: white;
      border: none;
      padding: 10px 15px;
      border-radius: 8px;
      cursor: pointer;
      z-index: 1001;
      font-size: 14px;
    }}
    
    .container {{
      margin-right: 0;
      padding-right: 20px;
    }}
    .nav-item {{
      display: block;
      padding: 0.5rem 1rem;
      margin: 0.25rem 0;
      background: #f8f9fa;
      border-radius: 8px;
      text-decoration: none;
      color: #495057;
      font-size: 0.9rem;
      transition: all 0.3s ease;
    }}
    .nav-item:hover {{
      background: #007bff;
      color: white;
    }}
    .nav-section {{
      font-weight: bold;
      color: #007bff;
      margin: 1rem 0 0.5rem 0;
      padding: 0.5rem;
      background: #e9ecef;
      border-radius: 8px;
    }}
    .progress-bar {{
      position: fixed;
      top: 0;
      left: 0;
      width: 100%;
      height: 4px;
      background: #e9ecef;
      z-index: 10000;
    }}
    .progress-fill {{
      height: 100%;
      background: linear-gradient(90deg, #007bff, #28a745);
      transition: width 0.3s ease;
    }}
    .week-nav {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin: 2rem 0;
      padding: 1rem;
      background: #f8f9fa;
      border-radius: 12px;
    }}
    .week-nav a {{
      background: #007bff;
      color: white;
      padding: 0.5rem 1rem;
      border-radius: 8px;
      text-decoration: none;
      transition: all 0.3s ease;
    }}
    .week-nav a:hover {{
      background: #0056b3;
    }}
    .week-nav a.disabled {{
      background: #6c757d;
      cursor: not-allowed;
    }}
  </style>
  <link rel="stylesheet" href="../../assets/style.css" />
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Assistant:wght@200;300;400;500;600&display=swap" rel="stylesheet">
</head>
<body class="he">

  <!-- Progress Bar -->
  <div class="progress-bar">
    <div class="progress-fill" id="progress-fill"></div>
  </div>

  <!-- Navigation Toggle -->
  <button class="nav-toggle" onclick="toggleNavigation()">📋 תפריט שבועות</button>

  <!-- Navigation -->
  <div class="navigation" id="navigation">
    <div class="nav-section">שבועות 1-4</div>
    <a href="week-1.html" class="nav-item">שבוע 1 (1-7)</a>
    <a href="week-2.html" class="nav-item">שבוע 2 (8-14)</a>
    <a href="week-3.html" class="nav-item">שבוע 3 (15-21)</a>
    <a href="week-4.html" class="nav-item">שבוע 4 (22-28)</a>
    
    <div class="nav-section">שבועות 5-8</div>
    <a href="week-5.html" class="nav-item">שבוע 5 (29-35)</a>
    <a href="week-6.html" class="nav-item">שבוע 6 (36-42)</a>
    <a href="week-7.html" class="nav-item">שבוע 7 (43-49)</a>
    <a href="week-8.html" class="nav-item">שבוע 8 (50-56)</a>
    
    <div class="nav-section">שבועות 9-12</div>
    <a href="week-9.html" class="nav-item">שבוע 9 (57-63)</a>
    <a href="week-10.html" class="nav-item">שבוע 10 (64-70)</a>
    <a href="week-11.html" class="nav-item">שבוע 11 (71-77)</a>
    <a href="week-12.html" class="nav-item">שבוע 12 (78-84)</a>
    
    <div class="nav-section">שבועות 13-16</div>
    <a href="week-13.html" class="nav-item">שבוע 13 (85-91)</a>
    <a href="week-14.html" class="nav-item">שבוע 14 (92-98)</a>
    <a href="week-15.html" class="nav-item">שבוע 15 (99-105)</a>
    <a href="week-16.html" class="nav-item">שבוע 16 (106-112)</a>
    
    <div class="nav-section">שבועות 17-20</div>
    <a href="week-17.html" class="nav-item">שבוע 17 (113-119)</a>
    <a href="week-18.html" class="nav-item">שבוע 18 (120-126)</a>
    <a href="week-19.html" class="nav-item">שבוע 19 (127-133)</a>
    <a href="week-20.html" class="nav-item">שבוע 20 (134-140)</a>
    
    <div class="nav-section">שבועות 21-24</div>
    <a href="week-21.html" class="nav-item">שבוע 21 (141-147)</a>
    <a href="week-22.html" class="nav-item">שבוע 22 (148-154)</a>
    <a href="week-23.html" class="nav-item">שבוע 23 (155-161)</a>
    <a href="week-24.html" class="nav-item">שבוע 24 (162-168)</a>
    
    <div class="nav-section">שבועות 25-26</div>
    <a href="week-25.html" class="nav-item">שבוע 25 (169-175)</a>
    <a href="week-26.html" class="nav-item">שבוע 26 (176-180)</a>
    
    <a href="../marketing-posts-detailed.html" class="nav-item">← חזרה לדף הראשי</a>
  </div>

  <header class="header">
    <div class="header-content">
      <a href="../index.html" class="logo">לימור שקד</a>
      <nav class="nav">
        <a href="../index.html" class="nav-link">קטלוג</a>
        <a href="../about-limor.html" class="nav-link">מי זאת לימור</a>
        <a href="../brand-story.html" class="nav-link">סיפור המותג</a>
        <a href="../science.html" class="nav-link">המדע שלנו</a>
        <a href="../marketing-plan.html" class="nav-link active">תוכנית שיווק</a>
        <a href="../../en/marketing-posts-detailed.html" class="nav-link">EN</a>
      </nav>
    </div>
  </header>

  <main class="main">
    <section class="hero">
      <div class="hero-content">
        <h1 class="hero-title">שבוע {week_num} - 7 פוסטים יומיים</h1>
        <p class="hero-subtitle">{week_theme}</p>
        <p class="hero-description">
          כל פוסט כולל טקסט מלא לפרסום, המלצת וידיאו מפורטת, האשטאגים מותאמים ותזמון אופטימלי.
          מוכן לשימוש מיידי במדיות החברתיות.
        </p>
      </div>
    </section>

    <div class="container">
      <!-- Week Navigation -->
      <div class="week-nav">
        {prev_week_link}
        <span><strong>שבוע {week_num} (ימים {start_day}-{end_day})</strong></span>
        {next_week_link}
      </div>

      <div class="week-header">
        <h2>שבוע {week_num} (ימים {start_day}-{end_day})</h2>
        <p>{week_theme}</p>
      </div>

      {posts_content}

      <!-- Week Navigation Bottom -->
      <div class="week-nav">
        {prev_week_link}
        <span><strong>שבוע {week_num} (ימים {start_day}-{end_day})</strong></span>
        {next_week_link}
      </div>
    </div>
  </main>

  <footer class="footer">
    <div class="container">
      <p>&copy; 2025 לימור שקד - קולקציית טיפוח מתקדמת</p>
      <!-- Version Selector -->
      <div class="version-selector" style="position: relative; top: auto; left: auto; margin-top: 2rem; text-align: center;">
        <label for="version-select">גרסה:</label>
        <select id="version-select" onchange="switchVersion(this.value)">
          <option value="v2">גרסה 2 - פתרונות חיוביים</option>
          <option value="v1" selected>גרסה 1 - מדעי ומקצועי (הנוכחית)</option>
        </select>
      </div>
    </div>
  </footer>

  <script>
    function switchVersion(version) {{
      if (version === 'v1') {{
        window.location.href = '../marketing-posts-detailed.html';
      }} else if (version === 'v2') {{
        window.location.href = '../v2/marketing-posts-detailed.html';
      }}
    }}

    function toggleNavigation() {{
      const nav = document.getElementById('navigation');
      nav.classList.toggle('show');
    }}

    // Progress bar
    window.addEventListener('scroll', function() {{
      const scrollTop = window.pageYOffset || document.documentElement.scrollTop;
      const scrollHeight = document.documentElement.scrollHeight - window.innerHeight;
      const scrollPercent = (scrollTop / scrollHeight) * 100;
      document.getElementById('progress-fill').style.width = scrollPercent + '%';
    }});

    // Smooth scrolling for navigation
    document.querySelectorAll('.nav-item').forEach(item => {{
      item.addEventListener('click', function(e) {{
        e.preventDefault();
        const targetId = this.getAttribute('href').substring(1);
        const targetElement = document.getElementById(targetId);
        if (targetElement) {{
          targetElement.scrollIntoView({{
            behavior: 'smooth',
            block: 'start'
          }});
          // Close navigation after clicking
          document.getElementById('navigation').classList.remove('show');
        }}
      }});
    }});

    // Close navigation when clicking outside
    document.addEventListener('click', function(e) {{
      const nav = document.getElementById('navigation');
      const toggle = document.querySelector('.nav-toggle');
      if (!nav.contains(e.target) && !toggle.contains(e.target)) {{
        nav.classList.remove('show');
      }}
    }});
  </script>
</body>
</html>'''

# Post templates
POST_TEMPLATES = {
    'product': {
        'text': '''{emoji} {product_name} - {product_description}! {emoji}

{product_benefits}

{product_promise} 💫

{hashtags}''',
        'video': 'סרטון {duration} שניות - {video_description}',
        'timing': '{time}',
        'hashtags': ['#{product_hashtag}', '#{category}', '#{benefit}', '#{target}', '#{brand}']
    },
    'tip': {
        'text': '''💡 טיפ היום: {tip_title}! 💡

{tip_content}

{tip_question} 👇

{hashtags}''',
        'video': 'סרטון {duration} שניות - {video_description}',
        'timing': '{time}',
        'hashtags': ['#{category}', '#{benefit}', '#{target}', '#{brand}', '#טיפים']
    },
    'interactive': {
        'text': '''{emoji} {question_title} {emoji}

{question_options}

{question_call_to_action} 💫

{hashtags}''',
        'video': 'סרטון {duration} שניות - {video_description}',
        'timing': '{time}',
        'hashtags': ['#{category}', '#{interaction_type}', '#{target}', '#{brand}', '#אינטראקטיבי']
    },
    'promotion': {
        'text': '''🎉 {promotion_title}! 🎉

{promotion_offer}

{promotion_details}

{promotion_urgency} ⏰

{hashtags}''',
        'video': 'סרטון {duration} שניות - {video_description}',
        'timing': '{time}',
        'hashtags': ['#מבצע', '#הנחה', '#חיסכון', '#{target}', '#טיפוח', '#מוגבל']
    },
    'personal': {
        'text': '''💫 {personal_title} 💫

{personal_content}

{personal_message} ✨

{hashtags}''',
        'video': 'סרטון {duration} שניות - {video_description}',
        'timing': '{time}',
        'hashtags': ['#{category}', '#{brand}', '#{theme}', '#{emotion}', '#{target}']
    }
}

# Products data
PRODUCTS = [
    {'name': 'בנגקוק רינייו', 'hashtag': 'בנגקוקרינייו', 'description': 'קרם לילה מתחדש', 'benefits': '94% שיפור בזוהר תוך 14 ימים\n✨ 87% הפחתה בקמטים תוך 4 שבועות\n✨ 92% שיפור במרקם תוך 6 שבועות', 'promise': 'תמציות תאילנדיות עתיקות + מדע מתקדם = עור מחודש כל בוקר!'},
    {'name': 'פאי', 'hashtag': 'פאי', 'description': 'קרם צוואר מחזק', 'benefits': 'מיצוק מיידי ונראה\n✨ הפחתת קמטים וקפלים\n✨ עור חלק וצעיר\n✨ ביטחון עצמי חדש', 'promise': 'אל תזניחי את הצוואר - הוא מספר את הסיפור האמיתי!'},
    {'name': 'צ\'אנג מאי', 'hashtag': 'צאנגמאי', 'description': 'הגנת שמש טבעית', 'benefits': 'הגנה רחבה ללא תחושה כבדה\n✨ גימור טבעי שנראה כמו עור מושלם\n✨ מתאים לכל סוג עור\n✨ לא משאיר סימנים לבנים', 'promise': 'הגנה מקסימלית + מראה טבעי = השילוב המושלם!'},
    {'name': 'צ\'אנג ראי', 'hashtag': 'צאנגראי', 'description': 'ניקוי מאוזן', 'benefits': 'ניקוי עמוק יומיומי לכל סוגי העור\n✨ רעננות שמתחילה בניקוי מושלם\n✨ לא מייבש ולא מגרה\n✨ מרגיש נקי וטהור', 'promise': 'ניקוי נכון = עור מושלם!'},
    {'name': 'תאי גלואו', 'hashtag': 'תאיגלואו', 'description': 'סרום זוהר', 'benefits': 'זוהר טבעי עם ויטמין C מתקדם\n✨ זוהר מיידי שמושך מבטים\n✨ עור חלק וזוהר\n✨ תוצאות תוך שבוע', 'promise': 'זוהר = ביטחון עצמי!'},
    {'name': 'קראבי', 'hashtag': 'קראבי', 'description': 'הבהרה מתקדמת', 'benefits': 'הבהרה מתקדמת לעור מושלם\n✨ עור אחיד וזוהר ללא כתמים\n✨ תוצאות תוך 4 שבועות\n✨ מתאים לכל סוג עור', 'promise': 'אל תקבלי כתמים - תתמודדי איתם!'},
    {'name': 'קאו סוק רילקס', 'hashtag': 'קאוסוקרילקס', 'description': 'רוגע יומיומי', 'benefits': 'רוגע וטיפוח יומיומי לעור רגיש\n✨ שלווה ורכות בכל יום\n✨ מרכיבים מרגיעים מהטבע\n✨ ללא גירוי או אלרגיות', 'promise': 'עור רגיש = טיפוח עדין!'},
    {'name': 'קופנגן הידרייט', 'hashtag': 'קופנגנהידרייט', 'description': 'לחות עמוקה', 'benefits': 'לחות עמוקה וזוהר טבעי לעור\n✨ עור רטוב ומזין כל היום\n✨ מרקם קליל שלא דביק\n✨ מתאים לכל סוג עור', 'promise': 'לחות = זוהר טבעי!'},
    {'name': 'קו צ\'אנג', 'hashtag': 'קוצאנג', 'description': 'חידוש מתקדם', 'benefits': 'חידוש מתקדם עם חומצות פעילות\n✨ התחדשות שנראית ומורגשת\n✨ עור חלק וצעיר\n✨ תוצאות תוך שבועיים', 'promise': 'חומצות = עור חדש!'},
    {'name': 'קוסמוי סקין טייט', 'hashtag': 'קוסמוסקינטייט', 'description': 'מיצוק מתקדם', 'benefits': 'מתח מתקדם לעור מתוח וצעיר\n✨ גמישות ומתיחות צעירה\n✨ תוצאות תוך 3 שבועות\n✨ מרקם קליל ונעים', 'promise': 'מיצוק = עור צעיר!'},
    {'name': 'קו פי פי קליר', 'hashtag': 'קופיפיקליר', 'description': 'ניקוי מתקדם', 'benefits': 'ניקוי מתקדם וחידוש העור\n✨ עור נקי וזוהר מהעומק\n✨ מתאים לכל סוג עור\n✨ מרגיש נקי וטהור', 'promise': 'ניקוי עמוק = עור מושלם!'}
]

# Week themes
WEEK_THEMES = [
    "התחלה חזקה עם הצגת המותג והמוצרים המובילים",
    "המשך עם מוצרים נוספים ותוכן חינוכי",
    "העמקה במוצרים ותוכן אינטראקטיבי",
    "שילוב תוכן אישי ומבצעים",
    "התמקדות במוצרי לחות וטיפוח",
    "תוכן חינוכי על רכיבים פעילים",
    "מוצרי אנטי-אייג'ינג ומיצוק",
    "תוכן אינטראקטיבי וסקרים",
    "הבהרה וטיפול בכתמים",
    "טיפוח לעור רגיש",
    "תוכן מדעי ומחקרים",
    "מבצעים והנחות מיוחדות",
    "סיפורי הצלחה של לקוחות",
    "טיפים לתזונה ובריאות העור",
    "מוצרי הגנה וטיפוח יומי",
    "תוכן עונתי ומותאם",
    "הדרכות שימוש מפורטות",
    "השוואות בין מוצרים",
    "תוכן וידיאו ואינטראקטיבי",
    "מבצעי סוף עונה",
    "תוכן חגיגי ומיוחד",
    "טיפים למניעת הזדקנות",
    "תוכן מקצועי למטפלים",
    "סיכומי תוצאות ומדדים",
    "תוכן חגיגי לסיום התוכנית",
    "סיכום כולל והמלצות לעתיד"
]

def generate_post(day, week, post_type, product=None):
    """Generate a single post based on type and day"""
    if post_type == 'product' and product:
        return {
            'day': day,
            'type': 'הצגת מוצר',
            'title': f'{product["name"]} - {product["description"]}',
            'text': POST_TEMPLATES['product']['text'].format(
                emoji='✨' if 'זוהר' in product['description'] else '🌙' if 'לילה' in product['description'] else '💧' if 'לחות' in product['description'] else '🧼' if 'ניקוי' in product['description'] else '☀️' if 'הגנה' in product['description'] else '👑',
                product_name=product['name'],
                product_description=product['description'],
                product_benefits=product['benefits'],
                product_promise=product['promise'],
                hashtags=f"#{product['hashtag']} #{product['hashtag']} #{product['hashtag']} #{product['hashtag']} #{product['hashtag']}"
            ),
            'video': POST_TEMPLATES['product']['video'].format(
                duration='30-45',
                video_description=f'הדגמת השימוש ב{product["name"]}, תמונות לפני/אחרי'
            ),
            'timing': '19:00-20:00',
            'hashtags': [f"#{product['hashtag']}", '#יופי', '#טיפוח', '#עור', '#תאילנד']
        }
    elif post_type == 'tip':
        tips = [
            {'title': 'שתיית מים', 'content': '8 כוסות מים ביום = עור לח, זוהר ובריא!\n\nמים עוזרים ל:\n✨ ניקוי רעלים מהעור\n✨ שמירה על לחות טבעית\n✨ הפחתת נפיחות\n✨ זוהר טבעי', 'question': 'כמה כוסות אתם שותים ביום?'},
            {'title': 'שינה', 'content': '7-8 שעות שינה = עור זוהר ובריא!\n\nשינה עוזרת ל:\n✨ התחדשות תאי העור\n✨ ייצור קולגן טבעי\n✨ הפחתת נפיחות וקמטים\n✨ זוהר טבעי', 'question': 'כמה שעות אתם ישנים בלילה?'},
            {'title': 'תזונה', 'content': 'מה לאכול לעור מושלם:\n✨ ירקות ירוקים - ויטמינים\n✨ דגים - אומגה 3\n✨ אגוזים - ויטמין E\n✨ פירות - אנטיאוקסידנטים', 'question': 'מה אתם אוכלים לעור בריא?'},
            {'title': 'סדר השימוש', 'content': 'הסדר הנכון:\n1️⃣ ניקוי (צ\'אנג ראי)\n2️⃣ סרום (תאי גלואו)\n3️⃣ קרם לחות (קופנגן הידרייט)\n4️⃣ הגנת שמש (צ\'אנג מאי)', 'question': 'איך אתם מסדרים את השגרה שלכם?'}
        ]
        tip = tips[day % len(tips)]
        return {
            'day': day,
            'type': 'טיפ חינוכי',
            'title': f'טיפ יומי - {tip["title"]}',
            'text': POST_TEMPLATES['tip']['text'].format(
                tip_title=tip['title'],
                tip_content=tip['content'],
                tip_question=tip['question'],
                hashtags='#טיפוחעור #שגרתטיפוח #יופי #עורבריא #טיפים'
            ),
            'video': POST_TEMPLATES['tip']['video'].format(
                duration='25-30',
                video_description=f'הדגמת {tip["title"]}, אנימציה של השפעה על העור'
            ),
            'timing': '18:30-19:00',
            'hashtags': ['#טיפוחעור', '#שגרתטיפוח', '#יופי', '#עורבריא', '#טיפים']
        }
    elif post_type == 'interactive':
        questions = [
            {'title': 'איזה מוצר מעניין', 'options': '1️⃣ בנגקוק רינייו - קרם לילה\n2️⃣ פאי - קרם צוואר\n3️⃣ צ\'אנג מאי - הגנת שמש\n4️⃣ צ\'אנג ראי - ניקוי\n5️⃣ תאי גלואו - סרום', 'call_to_action': 'הצביעו בתגובות! המוצר הכי פופולרי יקבל פוסט מיוחד מחר!'},
            {'title': 'בעיות עור', 'options': '1️⃣ קמטים וקפלים\n2️⃣ כתמים ופיגמנטציה\n3️⃣ עור יבש וחסר לחות\n4️⃣ עור שמן ובעיות נקבוביות\n5️⃣ עור רגיש ומוגרה', 'call_to_action': 'שתפו בתגובות - נעזור לכם למצוא את הפתרון!'},
            {'title': 'גיל', 'options': '1️⃣ 20-25\n2️⃣ 25-30\n3️⃣ 30-35\n4️⃣ 35-40\n5️⃣ 40+', 'call_to_action': 'הגיל הכרונולוגי לא חשוב - מה שחשוב זה איך אתם מרגישים!'},
            {'title': 'סוג עור', 'options': '1️⃣ עור יבש\n2️⃣ עור שמן\n3️⃣ עור מעורב\n4️⃣ עור רגיש\n5️⃣ עור נורמלי', 'call_to_action': 'הצביעו בתגובות! נכין לכם המלצות מותאמות אישית!'}
        ]
        question = questions[day % len(questions)]
        return {
            'day': day,
            'type': 'תוכן אינטראקטיבי',
            'title': f'שאלה - {question["title"]}',
            'text': POST_TEMPLATES['interactive']['text'].format(
                emoji='🤔',
                question_title=question['title'],
                question_options=question['options'],
                question_call_to_action=question['call_to_action'],
                hashtags='#שאלה #עור #בעיות #פתרונות #יופי #טיפוח'
            ),
            'video': POST_TEMPLATES['interactive']['video'].format(
                duration='20-25',
                video_description=f'הצגת {question["title"]} עם אנימציה'
            ),
            'timing': '19:30-20:30',
            'hashtags': ['#שאלה', '#עור', '#בעיות', '#פתרונות', '#יופי', '#טיפוח']
        }
    elif post_type == 'promotion':
        promotions = [
            {'title': 'מבצע סוף השבוע', 'offer': 'קנו 2 מוצרים וקבלו את השלישי במתנה! 🎁', 'details': 'המבצע תקף עד יום ראשון:\n✨ בחרו 2 מוצרים מהקולקציה\n✨ קבלו את השלישי במתנה\n✨ חיסכון של עד 300 ש"ח!\n✨ משלוח חינם', 'urgency': 'אל תפספסו! המבצע מוגבל בזמן!'},
            {'title': 'מבצע חבילת יוקרה', 'offer': 'חבילת 3 מוצרים במחיר של 2! 💰', 'details': 'החבילה כוללת:\n✨ בנגקוק רינייו (קרם לילה)\n✨ פאי (קרם צוואר)\n✨ צ\'אנג מאי (הגנת שמש)', 'urgency': 'מבצע מוגבל - רק 50 חבילות!'},
            {'title': 'מבצע סוף חודש', 'offer': '20% הנחה על כל המוצרים! 💰', 'details': 'המבצע תקף עד סוף החודש:\n✨ כל המוצרים במחיר מופחת\n✨ משלוח חינם\n✨ מתנה מיוחדת בכל הזמנה\n✨ אחריות 30 יום', 'urgency': 'אל תפספסו! המבצע מוגבל!'}
        ]
        promotion = promotions[day % len(promotions)]
        return {
            'day': day,
            'type': 'תוכן מכירתי',
            'title': promotion['title'],
            'text': POST_TEMPLATES['promotion']['text'].format(
                promotion_title=promotion['title'],
                promotion_offer=promotion['offer'],
                promotion_details=promotion['details'],
                promotion_urgency=promotion['urgency'],
                hashtags='#מבצע #הנחה #חיסכון #יופי #טיפוח #מוגבל'
            ),
            'video': POST_TEMPLATES['promotion']['video'].format(
                duration='30-45',
                video_description=f'הצגת {promotion["title"]}, אנימציה של חיסכון'
            ),
            'timing': '21:00',
            'hashtags': ['#מבצע', '#הנחה', '#חיסכון', '#יופי', '#טיפוח', '#מוגבל']
        }
    elif post_type == 'personal':
        personal_stories = [
            {'title': 'איך הכל התחיל', 'content': 'הכל התחיל ברחוב קטן בבנגקוק, בחנות תבלינים עתיקה...\n\nבעל החנות בן ה-70 נראה כמו בן 40! הוא סיפר לי על המתכון המשפחתי העתיק.\n\n"רינייו" בתאילנדית = "להתחדש"\n\n5 שנים לקח לי לפתח נוסחה שמשלבת חוכמה תאילנדית עם מדע מתקדם.', 'message': 'עכשיו אני מביאה את הקסם הזה אליכם!'},
            {'title': 'החודש הראשון שלנו', 'content': 'תודה לכם על האמון והאהבה! ❤️\n\nבחודש האחרון:\n✨ 1000+ לקוחות מרוצים\n✨ אלפי הודעות תודה\n✨ סיפורי הצלחה מרגשים\n✨ קהילה מדהימה', 'message': 'אתם הופכים את החלום שלי למציאות!'},
            {'title': 'המדע מאחורי הקסם', 'content': 'מה מיוחד בתמציות שלנו?\n✨ נקטפות בג\'ונגל התאילנדי\n✨ מעובדות בשיטות מסורתיות\n✨ אנטיאוקסידנטים חזקים\n✨ תכונות מרגיעות לעור רגיש', 'message': 'טבע + מדע = קסם אמיתי!'}
        ]
        story = personal_stories[day % len(personal_stories)]
        return {
            'day': day,
            'type': 'תוכן אישי',
            'title': story['title'],
            'text': POST_TEMPLATES['personal']['text'].format(
                personal_title=story['title'],
                personal_content=story['content'],
                personal_message=story['message'],
                hashtags='#סיפור #לימורשקד #תאילנד #חלום #יופי'
            ),
            'video': POST_TEMPLATES['personal']['video'].format(
                duration='60-90',
                video_description=f'{story["title"]} עם תמונות ותהליכים'
            ),
            'timing': '19:00-21:00',
            'hashtags': ['#סיפור', '#לימורשקד', '#תאילנד', '#חלום', '#יופי']
        }
    
    return None

def generate_week_content(week_num):
    """Generate content for a specific week"""
    start_day = (week_num - 1) * 7 + 1
    end_day = week_num * 7
    
    posts_content = ""
    
    # Define post types for the week (7 posts per week)
    post_types = ['product', 'tip', 'product', 'interactive', 'product', 'tip', 'personal']
    
    for i in range(7):
        day = start_day + i
        post_type = post_types[i]
        
        # Select product for product posts
        product = None
        if post_type == 'product':
            product = PRODUCTS[day % len(PRODUCTS)]
        
        post = generate_post(day, week_num, post_type, product)
        
        if post:
            posts_content += f'''
      <!-- Day {day} -->
      <div class="post-detail">
        <div class="post-header">
          <div class="post-day">יום {day}</div>
          <div class="post-type">{post['type']}</div>
        </div>
        <div class="post-content">
          <h3>{post['title']}</h3>
          <p><strong>תאריך:</strong> {day} בינואר 2025 | <strong>פלטפורמות:</strong> פייסבוק, אינסטגרם, טיקטוק</p>
        </div>
        <div class="post-text">{post['text']}</div>
        <div class="post-details">
          <div class="detail-item">
            <div class="detail-label">המלצת וידיאו:</div>
            <p>{post['video']}</p>
          </div>
          <div class="detail-item">
            <div class="detail-label">תזמון מומלץ:</div>
            <p>{post['timing']}</p>
          </div>
          <div class="detail-item">
            <div class="detail-label">שטאגים:</div>
            <div class="hashtags">
              {''.join([f'<span class="hashtag">{tag}</span>' for tag in post['hashtags']])}
            </div>
          </div>
        </div>
      </div>'''
    
    return posts_content

def generate_week_links(week_num):
    """Generate previous and next week links"""
    prev_week = f'<a href="week-{week_num-1}.html">← שבוע קודם</a>' if week_num > 1 else '<a href="#" class="disabled">← שבוע קודם</a>'
    next_week = f'<a href="week-{week_num+1}.html">שבוע הבא →</a>' if week_num < 26 else '<a href="#" class="disabled">שבוע הבא →</a>'
    return prev_week, next_week

def generate_week_page(week_num):
    """Generate a complete week page"""
    start_day = (week_num - 1) * 7 + 1
    end_day = week_num * 7
    week_theme = WEEK_THEMES[week_num - 1]
    posts_content = generate_week_content(week_num)
    prev_week_link, next_week_link = generate_week_links(week_num)
    
    return WEEK_TEMPLATE.format(
        week_num=week_num,
        start_day=start_day,
        end_day=end_day,
        week_theme=week_theme,
        posts_content=posts_content,
        prev_week_link=prev_week_link,
        next_week_link=next_week_link
    )

def main():
    """Generate all week pages"""
    # Create directory if it doesn't exist
    os.makedirs('dist/he/marketing-weeks', exist_ok=True)
    
    # Generate all 26 weeks
    for week in range(1, 27):
        print(f"Generating week {week}...")
        content = generate_week_page(week)
        
        filename = f'dist/he/marketing-weeks/week-{week}.html'
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(content)
    
    print("All 26 weeks generated successfully!")
    print("Files created in: dist/he/marketing-weeks/")

if __name__ == "__main__":
    main()



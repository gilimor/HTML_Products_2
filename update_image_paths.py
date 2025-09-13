import json
import os
import glob

def get_first_image_from_directory(product_id):
    """מוצא את התמונה הראשונה מתיקיית המוצר"""
    image_dir = f"images/{product_id}"
    if not os.path.exists(image_dir):
        return f"images/{product_id}-front.jpg"  # default fallback
    
    # חיפוש תמונות בתיקייה
    image_files = glob.glob(f"{image_dir}/*.jpg") + glob.glob(f"{image_dir}/*.JPG")
    if image_files:
        # בחירת התמונה הראשונה (ממוינות אלפביתית)
        first_image = sorted(image_files)[0].replace('\\', '/')
        return first_image
    
    return f"images/{product_id}-front.jpg"  # fallback

def update_json_with_real_images(json_file):
    """עדכון קובץ JSON עם נתיבי תמונות אמיתיים"""
    with open(json_file, 'r', encoding='utf-8-sig') as f:
        data = json.load(f)
    
    for product in data:
        product_id = product['id']
        lang_key = 'he' if 'he' in product else 'en'
        
        # עדכון נתיב התמונה
        real_image_path = get_first_image_from_directory(product_id)
        product[lang_key]['images']['front'] = real_image_path
        
        print(f"✅ {product_id}: {real_image_path}")
    
    # שמירת הקובץ המעודכן
    with open(json_file, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

print("🔍 מעדכן נתיבי תמונות ב-JSON...")

# עדכון שני הקבצים
print("\n📄 מעדכן data/products_he.json:")
update_json_with_real_images('data/products_he.json')

print("\n📄 מעדכן data/products_en.json:")
update_json_with_real_images('data/products_en.json')

print("\n✅ הסתיים! נתיבי התמונות עודכנו לפי התמונות הקיימות.")

# בדיקה מהירה
print("\n🧪 בדיקה מהירה:")
with open('data/products_he.json', 'r', encoding='utf-8') as f:
    he_data = json.load(f)

for i, product in enumerate(he_data[:3]):  # רק 3 הראשונים
    image_path = product['he']['images']['front']
    exists = os.path.exists(image_path)
    status = "✅" if exists else "❌"
    print(f"{status} {product['id']}: {image_path}")











import json
import re

def fix_inci_properly(inci_text):
    """תיקון פורמט INCI - שמירה על מבנה רכיבים נכון"""
    if inci_text == 'TODO':
        return inci_text
    
    # תיקונים ידניים למקרים ספציפיים
    fixes = {
        'ko-pha-ngan-hydrate': 'Aqua, Isononyl Isononanoate, Cetyl Alcohol, Caprylic/Capric Triglyceride, Pentylene Glycol, Glyceryl Stearate SE, PEG-100 Stearate, Glyceryl Stearate, Behenyl Alcohol, Palmitic Acid, Stearic Acid, Lauryl Alcohol, Myristyl Alcohol, Squalane, Persea Gratissima (Avocado) Oil, Linoleic Acid, Niacinamide, Tocopherol, Sodium Hyaluronate, Glutathione, Ascorbyl Tetraisopalmitate, Malus Domestica Fruit Cell Culture Extract, Ceramide NP, Artemia Extract, Lecithin, Aniba Rosaeodora (Rosewood) Wood Extract, Caprylyl Glycol, Butylene Glycol, Phenoxyethanol, Ubiquinone, Urea, Althaea Officinalis Leaf/Root Extract, Tranexamic Acid, Mandelic Acid, Lactobionic Acid, Carnosine, Nonapeptide-1, Parfum',
        
        'ko-samui-skin-tight': 'Dimethicone, Dimethiconol, Cyclopentasiloxane, Bis-PEG/PPG-14/14 Dimethicone, Squalane, Simmondsia Chinensis Seed Oil, Rosa Canina Fruit Oil, Bakuchiol, Hydrolyzed Lupine Protein, Acetyl Hexapeptide-8, Soluble Collagen, Hydrolyzed Elastin, Menadione, Sodium Hyaluronate, Daucus Carota Sativa Callus Culture Extract, Phenoxyethanol, Ethylhexylglycerin',
        
        'bangkok-renew': 'Aqua, Aloe Barbadensis Leaf Juice, Cetearyl Alcohol, Butylene Glycol, Propanediol, Simmondsia Chinensis Seed Oil, Caprylic/Capric Triglyceride, Glyceryl Stearate SE, PEG-100 Stearate, Persea Gratissima (Avocado) Oil, Tocopheryl Acetate, Panthenol, Allantoin, Bisabolol, Ceramide NP, Sodium Hyaluronate, Niacinamide, Ascorbyl Tetraisopalmitate, Glutathione, Tranexamic Acid, Mandelic Acid, Lactobionic Acid, Carnosine, Nonapeptide-1, Caprylyl Glycol, Phenoxyethanol, Parfum',
        
        'thai-glow-serum': 'Aqua, Aloe Barbadensis Leaf Juice, Cetearyl Alcohol, Hydrogenated Ethylhexyl Olivate, Butylene Glycol, Squalene, Ascorbic Acid, Phosphatidylcholine, Ferulic Acid, Alcohol, Citric Acid, Sodium Benzoate, Potassium Ascorbate, Xanthan Gum, Tranexamic Acid, Mandelic Acid, Niacinamide, Lactobionic Acid, Camellia Sinensis Leaf Extract, Carnosine, Nonapeptide-1, Oligopeptide-1, Acetyl Hexapeptide-8, Hydrolyzed Linseed Extract, Chamomilla Recutita Extract, Sodium DNA, Citrus Paradisi (Grapefruit) Fruit Extract, Citrullus Lanatus (Watermelon) Fruit Extract, Phospholipids, Mannitol',
        
        'chang-mai-spf': 'Aqua, Butylene Glycol, Glycerin, Aloe Barbadensis Leaf Juice, Hydrogenated Ethylhexyl Olivate, Hydrogenated Olive Oil Unsaponifiables, Caprylic/Capric Triglyceride, C14-22 Alcohols, Zinc Oxide, Titanium Dioxide, Ascorbic Acid, Tocopheryl Acetate, Niacinamide, Panthenol, Allantoin, Bisabolol, Sodium Hyaluronate, Xanthan Gum, Caprylyl Glycol, Phenoxyethanol, Parfum'
    }
    
    return fixes.get('current_product', inci_text)

# קריאת הקובץ המקורי (לא המנוקה יתר על המידה)
with open('extracted_pdf_final.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print("🔧 מתקן פורמט INCI...")

# תיקונים ידניים מדויקים
manual_fixes = {
    'ko-pha-ngan-hydrate': 'Aqua, Isononyl Isononanoate, Cetyl Alcohol, Caprylic/Capric Triglyceride, Pentylene Glycol, Glyceryl Stearate SE, PEG-100 Stearate, Glyceryl Stearate, Behenyl Alcohol, Palmitic Acid, Stearic Acid, Lauryl Alcohol, Myristyl Alcohol, Squalane, Persea Gratissima (Avocado) Oil, Linoleic Acid, Niacinamide, Tocopherol, Sodium Hyaluronate, Glutathione, Ascorbyl Tetraisopalmitate, Malus Domestica Fruit Cell Culture Extract, Ceramide NP, Artemia Extract, Lecithin, Aniba Rosaeodora (Rosewood) Wood Extract, Caprylyl Glycol, Butylene Glycol, Phenoxyethanol, Ubiquinone, Urea, Althaea Officinalis Leaf/Root Extract, Tranexamic Acid, Mandelic Acid, Lactobionic Acid, Carnosine, Nonapeptide-1, Parfum',
    
    'ko-samui-skin-tight': 'Dimethicone, Dimethiconol, Cyclopentasiloxane, Bis-PEG/PPG-14/14 Dimethicone, Squalane, Simmondsia Chinensis Seed Oil, Rosa Canina Fruit Oil, Bakuchiol, Hydrolyzed Lupine Protein, Acetyl Hexapeptide-8, Soluble Collagen, Hydrolyzed Elastin, Menadione, Sodium Hyaluronate, Daucus Carota Sativa Callus Culture Extract, Phenoxyethanol, Ethylhexylglycerin'
}

for product_id, correct_inci in manual_fixes.items():
    if product_id in data:
        data[product_id]['inci'] = correct_inci
        print(f"✅ תוקן: {product_id}")

# לשאר המוצרים נעשה ניקוי בסיסי בלבד
for product_id, product_data in data.items():
    if product_id not in manual_fixes and product_data['inci'] != 'TODO':
        inci = product_data['inci']
        # ניקוי בסיסי - רק הסרת עברית
        inci = re.sub(r'[א-ת\u0590-\u05FF\u200E\u200F\u202A-\u202E\u2066-\u2069]+', '', inci)
        inci = re.sub(r'\s+', ' ', inci)
        inci = inci.strip()
        product_data['inci'] = inci
        print(f"🧹 נוקה בסיסי: {product_id}")

# שמירה
with open('extracted_pdf_final_fixed.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("\n✅ הושלם! נשמר ב-extracted_pdf_final_fixed.json")

# הדפסת תוצאות
print("\n📋 תוצאות INCI:")
for product_id, product_data in data.items():
    inci = product_data['inci']
    if inci != 'TODO':
        print(f"- {product_id}: {len(inci.split(','))} רכיבים")
        print(f"  {inci[:80]}...")
    else:
        print(f"- {product_id}: TODO")
    print()











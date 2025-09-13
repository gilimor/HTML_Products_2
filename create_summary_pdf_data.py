import json

def create_summary():
    """יצירת סיכום נתוני PDF מחולצים"""
    
    # נתונים שמחולצים היטב מה-PDFs
    extracted_data = {
        "ko-pha-ngan-hydrate": {
            "inci": "Aqua, Isononyl Isononanoate, Cetyl Alcohol, Caprylic/Capric Triglyceride, Pentylene Glycol, Glyceryl Stearate SE, PEG-100 Stearate, Glyceryl Stearate, Behenyl Alcohol, Palmitic Acid, Stearic Acid, Lauryl Alcohol, Myristyl Alcohol, Squalane, Persea Gratissima (Avocado) Oil, Linoleic Acid, Niacinamide, Tocopherol, Sodium Hyaluronate, Glutathione, Ascorbyl Tetraisopalmitate, Malus Domestica Fruit Cell Culture Extract, Ceramide NP, Artemia Extract, Lecithin, Aniba Rosaeodora (Rosewood) Wood Extract, Caprylyl Glycol, Butylene Glycol, Phenoxyethanol, Ubiquinone, Urea, Althaea Officinalis Leaf/Root Extract, Tranexamic Acid, Mandelic Acid, Lactobionic Acid, Carnosine, Nonapeptide-1, Parfum",
            "volume": "50 ML / 1.69 FL.OZ",
            "directions": "יש למרוח את הקרם על עור פנים נקי ויבש, בוקר ו/או ערב, לפי הצורך. לעסות בתנועות סיבוביות ועדינות עד לספיגה מלאה. מומלץ לשלב עם סרום טיפולי מתאים לשיפור התוצאות.",
            "warnings": "יש להשתמש בתמרוק רק למטרה שלשמה הוא נועד ובהתאם להוראות השימוש. אין לבלוע. יש להימנע ממגע בעיניים. להרחיק מילדים. אין להשתמש במוצר אם ידועה רגישות לאחד מהמרכיבים.",
            "key_actives": "Ceramide Complex, Vitamin E, Avocado Oil, Chamomile Extract, GP4G™ Marine Plankton Extract, Linoleic Acid, Plant-sourced Squalane, Hyaluronic Acid, Active Peptides, Plant Stem Cells, Exosomes"
        },
        
        "ko-samui-skin-tight": {
            "inci": "Dimethicone, Dimethiconol, Cyclopentasiloxane, Bis-PEG/PPG-14/14 Dimethicone, Squalane, Simmondsia Chinensis Seed Oil, Rosa Canina Fruit Oil, Bakuchiol, Hydrolyzed Lupine Protein, Acetyl Hexapeptide-8, Soluble Collagen, Hydrolyzed Elastin, Menadione, Sodium Hyaluronate, Daucus Carota Sativa Callus Culture Extract, Phenoxyethanol, Ethylhexylglycerin",
            "volume": "30 ML / 1.0 FL.OZ",
            "directions": "יש למרוח מספר טיפות מהסרום על עור פנים נקי ויבש, בוקר ו/או ערב. לעסות בתנועות עדינות כלפי מעלה עד לספיגה מלאה. מומלץ לשלב לאחר מכן קרם לחות מתאים לשיפור אפקט ההרמה והמיצוק.",
            "warnings": "NEEDS_MANUAL_EXTRACTION",
            "key_actives": "Bakuchiol, Liftyl™, Argireline® Amplified Peptide, Marine Collagen, Elastin, Plant Stem Cells"
        }
    }
    
    # נתוני נפח שמחולצים בהצלחה
    volumes = {
        "bangkok-renew": "50 ML / 1.69 FL.OZ",
        "thai-glow-serum": "30 ML / 1.0 FL.OZ", 
        "chang-mai-spf": "50 ML / 1.69 FL.OZ",
        "ko-chang-acurenew": "30 ML / 1.0 FL.OZ",
        "pai-neck": "50 ML / 1.69 FL.OZ",
        "krabi-fade": "50 ML / 1.69 FL.OZ", 
        "khao-sok-relax": "50 ML / 1.69 FL.OZ",
        "chang-rai-foam": "200 ML / 6.76 FL.OZ",  # Cleanser
        "koh-phi-phi-clear": "120 ML / 4.01 FL.OZ"  # Cleanser
    }
    
    # השלמה של נתונים חסרים
    for product_id, volume in volumes.items():
        if product_id not in extracted_data:
            extracted_data[product_id] = {
                "inci": "NEEDS_MANUAL_EXTRACTION",
                "volume": volume,
                "directions": "NEEDS_MANUAL_EXTRACTION", 
                "warnings": "NEEDS_MANUAL_EXTRACTION",
                "key_actives": "NEEDS_MANUAL_EXTRACTION"
            }
    
    return extracted_data

# יצירת הנתונים
print("📊 יוצר סיכום נתוני PDF...")
summary_data = create_summary()

# שמירה
with open('pdf_data_summary.json', 'w', encoding='utf-8') as f:
    json.dump(summary_data, f, ensure_ascii=False, indent=2)

print("✅ נשמר ב-pdf_data_summary.json")

# סטטיסטיקות
total_products = len(summary_data)
complete_inci = len([p for p in summary_data.values() if p['inci'] != 'NEEDS_MANUAL_EXTRACTION'])
complete_directions = len([p for p in summary_data.values() if p['directions'] != 'NEEDS_MANUAL_EXTRACTION'])
complete_warnings = len([p for p in summary_data.values() if p['warnings'] != 'NEEDS_MANUAL_EXTRACTION'])

print(f"\n📈 סטטיסטיקות:")
print(f"סה\"כ מוצרים: {total_products}")
print(f"INCI מושלם: {complete_inci}/{total_products}")
print(f"הוראות שימוש מושלמות: {complete_directions}/{total_products}")
print(f"אזהרות מושלמות: {complete_warnings}/{total_products}")
print(f"נפחים: {total_products}/{total_products} ✅")

print(f"\n🎯 סיכום התקדמות:")
print(f"✅ מושלם: נפחים לכל המוצרים")
print(f"✅ מושלם: INCI ל-{complete_inci} מוצרים")
print(f"🔶 חלקי: הוראות שימוש ל-{complete_directions} מוצרים")
print(f"🔶 חלקי: אזהרות ל-{complete_warnings} מוצרים")
print(f"\n💡 המלצה: לעדכן ידנית את הנתונים החסרים מה-PDFs המקוריים")











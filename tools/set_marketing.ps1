param(
  [string]$HeJson = 'data/products_he.json',
  [string]$EnJson = 'data/products_en.json'
)
$ErrorActionPreference = 'Stop'

function Load-Json([string]$path){ (Get-Content -Raw -Encoding UTF8 $path) | ConvertFrom-Json }
function Save-Json($obj,[string]$path){ $obj | ConvertTo-Json -Depth 10 | Set-Content -Encoding UTF8 $path }

$he = Load-Json $HeJson
$en = Load-Json $EnJson

$heM = @{
  'bangkok-renew' = @{
    marketing_long = 'קרם לילה במרקם נעים לחוויית חידוש מבוקרת. תומך בהחלקת המרקם ובהופעת עור רענן עם תחושת נוחות עדינה בכל בוקר.'
    benefits = @('מסייע בליטוש מראה המרקם','מעודד תחושת רעננות בבוקר','תומך במראה אחיד וזוהר','נספג בנוחות ללא כבדות','מתאים לשגרת ערב מאוזנת')
  }
  'pai-neck' = @{
    marketing_long = 'קרם ייעודי לצוואר ולמחשוף בשפה קלינית‑נעימה. מעניק תחושת עיטוף יומיומית ותמיכה במראה מטופח ואחיד.'
    benefits = @('מסייע במראה מוצקות עדינה','משפר תחושת לחות ורכות','מעודד החלקת קמטוטים עדינים','מתאים לשימוש בוקר וערב','נספג היטב ללא תחושת כבדות')
  }
  'chang-mai-spf' = @{
    marketing_long = 'קרם הגנה יומי עם גוון עדין למראה אחיד ומטופח. מרגיש נוח על העור ומתאים כבסיס מאוזן לשגרת הבוקר.'
    benefits = @('מסייע בהגנה יומיומית נוחה','תורם למראה אחיד וזוהר','מרגיש קליל ומתאים לאיפור','נוח ליישום וחידוש במהלך היום','תומך בשגרת בוקר יעילה')
  }
  'chang-rai-foam' = @{
    marketing_long = 'תכשיר ניקוי מוקצף לניקוי עדין ויעיל. משאיר תחושת רעננות ונוחות ומכין את העור להמשך השגרה.'
    benefits = @('מסייע בהסרת לכלוך בעדינות','משאיר תחושת רעננות וניקיון','נשטף בקלות ללא תחושת יובש','מתאים לשימוש יומיומי','מכין את העור לטיפוח המשך')
  }
  'krabi-fade' = @{
    marketing_long = 'קרם תמיכה במראה אחיד ובהיר יותר בגישה קלינית‑נעימה. מותאם לשימוש עקבי כחלק משגרת טיפוח מודעת.'
    benefits = @('מסייע בשיפור מראה האחידות','מעודד תחושת זוהר עדינה','תומך בשגרה יומיומית מדורגת','מרקם נוח לשימוש נקודתי','נספג בנוחות ללא כבדות')
  }
  'khao-sok-relax' = @{
    marketing_long = 'קרם יום מאוזן לתחושת קירור קלה ונוחות מתמשכת. מתאים לעור שמן/מעורב ותומך באיזון שומני העור.'
    benefits = @('מסייע באיזון תחושת השומן','מעניק רעננות יומיומית נעימה','מרגיש קליל ומתאים לבוקר','נוח לשילוב בשגרה קיימת','תומך במראה נקי ומטופח')
  }
  'ko-pha-ngan-hydrate' = @{
    marketing_long = 'קרם לחות יומי להענקת תחושת זוהר טבעית. מרקם נעים ותומך ברכות העור לאורך היום.'
    benefits = @('תומך בלחות מאוזנת לאורך היום','משפר תחושת רכות ונוחות','מעודד מראה חי ורענן','נספג במהירות בלי תחושת כבדות','משלים שגרת טיפוח יומית')
  }
  'ko-chang-acurenew' = @{
    marketing_long = 'סרום חידוש ממוקד בשפה קלינית‑נעימה. מותאם לשגרה מדורגת לתחושת רעננות ומראה אחיד.'
    benefits = @('מסייע בתחושת חידוש מדודה','מעודד מראה חלק ואחיד','מתאים לשימוש ערב מדורג','מרקם קליל לנוחות יומית','משלים שגרת טיפוח מקצועית')
  }
  'ko-samui-skin-tight' = @{
    marketing_long = 'סרום קליל לתחושת מיצוק עדינה ומראה מטופח. מתאים לשימוש עקבי בבוקר ובערב.'
    benefits = @('מסייע בתחושת מיצוק עדינה','משפר תחושת רכות וגמישות','נספג במהירות ללא דביקות','מתאים לשימוש יומי קבוע','תומך במראה מוגדר ומטופח')
  }
  'thai-glow-serum' = @{
    marketing_long = 'סרום לחות וזוהר בניחוח קליני‑נעים. תומך בתחושת רעננות ובהופעת עור קורן כחלק משגרה יומיומית.'
    benefits = @('מעודד מראה זוהר ורענן','תומך בלחות נעימה ומתמשכת','מרקם קליל ונוח לשכבות','מתאים לפני לחות/הגנה','משלים טיפוח ביתי מודע')
  }
  'koh-phi-phi-clear' = @{
    marketing_long = 'תכשיר ג׳ל לניקוי עדין המותיר תחושת רעננות. מתאים לשימוש יומיומי ומכין את העור להמשך הטיפוח.'
    benefits = @('מסייע בניקוי עדין ומאוזן','משאיר תחושת רעננות נעימה','נשטף בקלות ללא תחושת יובש','מתאים לבוקר ולערב','מכין את העור לשכבות הבאות')
  }
}

$enM = @{
  'bangkok-renew' = @{
    marketing_long = 'A comforting night cream for controlled renewal. Supports smoother-looking texture and a fresh morning feel.'
    benefits = @('Helps refine the look of texture','Encourages a fresh morning feel','Promotes an even, radiant look','Comfortable, lightweight absorption','Fits a balanced PM routine')
  }
  'pai-neck' = @{
    marketing_long = 'A dedicated neck & décolleté cream with a gentle clinical touch. Provides daily comfort and a well-groomed appearance.'
    benefits = @('Helps support subtle firmness','Improves soft, comfortable feel','Encourages smoother-looking lines','Works AM and PM','Absorbs well without heaviness')
  }
  'chang-mai-spf' = @{
    marketing_long = 'A daily tinted shield for an even, groomed look. Feels light on skin and doubles as a balanced makeup base.'
    benefits = @('Helps provide comfortable daily protection','Contributes to an even, radiant finish','Light feel; suitable under makeup','Easy to reapply during the day','Supports an efficient AM routine')
  }
  'chang-rai-foam' = @{
    marketing_long = 'A gentle foaming cleanser that leaves skin feeling fresh and comfortable, ready for the next steps.'
    benefits = @('Helps remove impurities gently','Leaves a fresh, clean sensation','Rinses easily without dryness','Suitable for daily use','Preps skin for follow-up care')
  }
  'krabi-fade' = @{
    marketing_long = 'A supportive corrective cream with a balanced clinical tone. Designed for consistent use within a mindful routine.'
    benefits = @('Helps improve the look of evenness','Encourages a subtle brightened look','Fits a steady daily regimen','Comfortable for targeted use','Absorbs without heaviness')
  }
  'khao-sok-relax' = @{
    marketing_long = 'A balanced day cream for a light cooling feel and lasting comfort. Suitable for oily/combination skin.'
    benefits = @('Helps balance excess sebum feel','Provides a daily fresh sensation','Lightweight comfort for mornings','Easy to pair with routine care','Supports a clean, groomed look')
  }
  'ko-pha-ngan-hydrate' = @{
    marketing_long = 'A daily moisturizer for a naturally radiant feel. Comforting texture that supports soft, hydrated skin.'
    benefits = @('Supports balanced all‑day hydration','Improves soft, comfortable feel','Encourages a lively, fresh look','Absorbs quickly without heaviness','Complements daily skincare')
  }
  'ko-chang-acurenew' = @{
    marketing_long = 'A focused renewal serum with a friendly clinical tone. Fits a gradual PM routine for a fresher, more even look.'
    benefits = @('Supports measured renewal feel','Promotes a smoother-looking finish','Works in a gradual evening plan','Light texture for daily comfort','Complements professional‑minded care')
  }
  'ko-samui-skin-tight' = @{
    marketing_long = 'A lightweight firming serum for a confident, groomed appearance. Suitable for consistent AM/PM use.'
    benefits = @('Helps a subtle firming sensation','Improves soft, supple feel','Absorbs quickly without stickiness','Fits daily AM/PM routines','Supports a defined, polished look')
  }
  'thai-glow-serum' = @{
    marketing_long = 'A hydrating glow serum with a calm clinical touch. Supports a fresh, radiant look as part of a daily routine.'
    benefits = @('Promotes a fresh, glowing look','Supports lasting comfortable hydration','Light texture; layers well','Suitable before moisturizer/SPF','Complements mindful at‑home care')
  }
  'koh-phi-phi-clear' = @{
    marketing_long = 'A gentle gel cleanser that leaves skin feeling refreshed. Works morning and night to prepare skin for care.'
    benefits = @('Helps gentle, balanced cleansing','Leaves a comfortable fresh feel','Rinses clean without tightness','Suitable AM/PM','Preps skin for next steps')
  }
}

foreach($item in $he){ $id = $item.id; if ($heM.ContainsKey($id)){ $item.he.marketing_long = $heM[$id].marketing_long; $item.he.benefits = $heM[$id].benefits } }
foreach($item in $en){ $id = $item.id; if ($enM.ContainsKey($id)){ $item.en.marketing_long = $enM[$id].marketing_long; $item.en.benefits = $enM[$id].benefits } }

Save-Json $he $HeJson
Save-Json $en $EnJson
Write-Host 'Marketing text and benefits updated for HE/EN (no actives added).'


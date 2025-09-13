param(
  [string]$HeJson = 'data/products_he.json',
  [string]$EnJson = 'data/products_en.json'
)
$ErrorActionPreference = 'Stop'

function Load-Json([string]$path){ (Get-Content -Raw -Encoding UTF8 $path) | ConvertFrom-Json }
function Save-Json($obj,[string]$path){ $obj | ConvertTo-Json -Depth 10 | Set-Content -Encoding UTF8 $path }

$he = Load-Json $HeJson
$en = Load-Json $EnJson

function Set-He($id, [string]$long, [string[]]$benefits){ $it = $he | Where-Object { $_.id -eq $id }; if($it){ $it.he.marketing_long = $long; $it.he.benefits = $benefits } }
function Set-En($id, [string]$long, [string[]]$benefits){ $it = $en | Where-Object { $_.id -eq $id }; if($it){ $it.en.marketing_long = $long; $it.en.benefits = $benefits } }

# HE here-strings
Set-He 'bangkok-renew' @'
קרם לילה במרקם נעים לחוויית חידוש מבוקרת. תומך בהחלקת המרקם ובהופעת עור רענן עם תחושת נוחות עדינה בכל בוקר.
'@ @('מסייע בליטוש מראה המרקם','מעודד תחושת רעננות בבוקר','תומך במראה אחיד וזוהר','נספג בנוחות ללא כבדות','מתאים לשגרת ערב מאוזנת')
Set-He 'pai-neck' @'
קרם ייעודי לצוואר ולמחשוף בשפה קלינית‑נעימה. מעניק תחושת עיטוף יומיומית ותמיכה במראה מטופח ואחיד.
'@ @('מסייע במראה מוצקות עדינה','משפר תחושת לחות ורכות','מעודד החלקת קמטוטים עדינים','מתאים לשימוש בוקר וערב','נספג היטב ללא תחושת כבדות')
Set-He 'chang-mai-spf' @'
קרם הגנה יומי עם גוון עדין למראה אחיד ומטופח. מרגיש נוח על העור ומתאים כבסיס מאוזן לשגרת הבוקר.
'@ @('מסייע בהגנה יומיומית נוחה','תורם למראה אחיד וזוהר','מרגיש קליל ומתאים לאיפור','נוח ליישום וחידוש במהלך היום','תומך בשגרת בוקר יעילה')
Set-He 'chang-rai-foam' @'
תכשיר ניקוי מוקצף לניקוי עדין ויעיל. משאיר תחושת רעננות ונוחות ומכין את העור להמשך השגרה.
'@ @('מסייע בהסרת לכלוך בעדינות','משאיר תחושת רעננות וניקיון','נשטף בקלות ללא תחושת יובש','מתאים לשימוש יומיומי','מכין את העור לטיפוח המשך')
Set-He 'krabi-fade' @'
קרם תמיכה במראה אחיד ובהיר יותר בגישה קלינית‑נעימה. מותאם לשימוש עקבי כחלק משגרת טיפוח מודעת.
'@ @('מסייע בשיפור מראה האחידות','מעודד תחושת זוהר עדינה','תומך בשגרה יומיומית מדורגת','מרקם נוח לשימוש נקודתי','נספג בנוחות ללא כבדות')
Set-He 'khao-sok-relax' @'
קרם יום מאוזן לתחושת קירור קלה ונוחות מתמשכת. מתאים לעור שמן/מעורב ותומך באיזון שומני העור.
'@ @('מסייע באיזון תחושת השומן','מעניק רעננות יומיומית נעימה','מרגיש קליל ומתאים לבוקר','נוח לשילוב בשגרה קיימת','תומך במראה נקי ומטופח')
Set-He 'ko-pha-ngan-hydrate' @'
קרם לחות יומי להענקת תחושת זוהר טבעית. מרקם נעים ותומך ברכות העור לאורך היום.
'@ @('תומך בלחות מאוזנת לאורך היום','משפר תחושת רכות ונוחות','מעודד מראה חי ורענן','נספג במהירות בלי תחושת כבדות','משלים שגרת טיפוח יומית')
Set-He 'ko-chang-acurenew' @'
סרום חידוש ממוקד בשפה קלינית‑נעימה. מותאם לשגרה מדורגת לתחושת רעננות ומראה אחיד.
'@ @('מסייע בתחושת חידוש מדודה','מעודד מראה חלק ואחיד','מתאים לשימוש ערב מדורג','מרקם קליל לנוחות יומית','משלים שגרת טיפוח מקצועית')
Set-He 'ko-samui-skin-tight' @'
סרום קליל לתחושת מיצוק עדינה ומראה מטופח. מתאים לשימוש עקבי בבוקר ובערב.
'@ @('מסייע בתחושת מיצוק עדינה','משפר תחושת רכות וגמישות','נספג במהירות ללא דביקות','מתאים לשימוש יומי קבוע','תומך במראה מוגדר ומטופח')
Set-He 'thai-glow-serum' @'
סרום לחות וזוהר בניחוח קליני‑נעים. תומך בתחושת רעננות ובהופעת עור קורן כחלק משגרה יומיומית.
'@ @('מעודד מראה זוהר ורענן','תומך בלחות נעימה ומתמשכת','מרקם קליל ונוח לשכבות','מתאים לפני לחות/הגנה','משלים טיפוח ביתי מודע')
Set-He 'koh-phi-phi-clear' @'
תכשיר ג׳ל לניקוי עדין המותיר תחושת רעננות. מתאים לשימוש יומיומי ומכין את העור להמשך הטיפוח.
'@ @('מסייע בניקוי עדין ומאוזן','משאיר תחושת רעננות נעימה','נשטף בקלות ללא תחושת יובש','מתאים לבוקר ולערב','מכין את העור לשכבות הבאות')

# EN
Set-En 'bangkok-renew' @'
A comforting night cream for controlled renewal. Supports smoother-looking texture and a fresh morning feel.
'@ @('Helps refine the look of texture','Encourages a fresh morning feel','Promotes an even, radiant look','Comfortable, lightweight absorption','Fits a balanced PM routine')
Set-En 'pai-neck' @'
A dedicated neck & décolleté cream with a gentle clinical touch. Provides daily comfort and a well-groomed appearance.
'@ @('Helps support subtle firmness','Improves soft, comfortable feel','Encourages smoother-looking lines','Works AM and PM','Absorbs well without heaviness')
Set-En 'chang-mai-spf' @'
A daily tinted shield for an even, groomed look. Feels light on skin and doubles as a balanced makeup base.
'@ @('Helps provide comfortable daily protection','Contributes to an even, radiant finish','Light feel; suitable under makeup','Easy to reapply during the day','Supports an efficient AM routine')
Set-En 'chang-rai-foam' @'
A gentle foaming cleanser that leaves skin feeling fresh and comfortable, ready for the next steps.
'@ @('Helps remove impurities gently','Leaves a fresh, clean sensation','Rinses easily without dryness','Suitable for daily use','Preps skin for follow-up care')
Set-En 'krabi-fade' @'
A supportive corrective cream with a balanced clinical tone. Designed for consistent use within a mindful routine.
'@ @('Helps improve the look of evenness','Encourages a subtle brightened look','Fits a steady daily regimen','Comfortable for targeted use','Absorbs without heaviness')
Set-En 'khao-sok-relax' @'
A balanced day cream for a light cooling feel and lasting comfort. Suitable for oily/combination skin.
'@ @('Helps balance excess sebum feel','Provides a daily fresh sensation','Lightweight comfort for mornings','Easy to pair with routine care','Supports a clean, groomed look')
Set-En 'ko-pha-ngan-hydrate' @'
A daily moisturizer for a naturally radiant feel. Comforting texture that supports soft, hydrated skin.
'@ @('Supports balanced all‑day hydration','Improves soft, comfortable feel','Encourages a lively, fresh look','Absorbs quickly without heaviness','Complements daily skincare')
Set-En 'ko-chang-acurenew' @'
A focused renewal serum with a friendly clinical tone. Fits a gradual PM routine for a fresher, more even look.
'@ @('Supports measured renewal feel','Promotes a smoother-looking finish','Works in a gradual evening plan','Light texture for daily comfort','Complements professional‑minded care')
Set-En 'ko-samui-skin-tight' @'
A lightweight firming serum for a confident, groomed appearance. Suitable for consistent AM/PM use.
'@ @('Helps a subtle firming sensation','Improves soft, supple feel','Absorbs quickly without stickiness','Fits daily AM/PM routines','Supports a defined, polished look')
Set-En 'thai-glow-serum' @'
A hydrating glow serum with a calm clinical touch. Supports a fresh, radiant look as part of a daily routine.
'@ @('Promotes a fresh, glowing look','Supports lasting comfortable hydration','Light texture; layers well','Suitable before moisturizer/SPF','Complements mindful at‑home care')
Set-En 'koh-phi-phi-clear' @'
A gentle gel cleanser that leaves skin feeling refreshed. Works morning and night to prepare skin for care.
'@ @('Helps gentle, balanced cleansing','Leaves a comfortable fresh feel','Rinses clean without tightness','Suitable AM/PM','Preps skin for next steps')

Save-Json $he $HeJson
Save-Json $en $EnJson
Write-Host 'Marketing text and benefits updated for HE/EN.'


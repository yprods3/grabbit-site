"""Writes privacy/index.html, Grabbit's privacy policy in English and Hebrew. Run: python build.py"""
import pathlib
MAIL = 'office@colordev.art'
EN = [('In short', ['This policy covers the Grabbit app for Android (earlier name: Scan2Contact) by ColorDev.', 'Scanning happens on your phone. Grabbit has no account, no ads and no server of its own, and it does not upload what you scan. The Google software inside it that reads text and codes sends Google technical data, described below.']),
('What the app reads', [('The camera picture while a scan screen is open. The camera is not used in the background.', 'Photos and documents you choose, and text you paste or type', 'Text and codes are read on the phone')]),
('What is kept on your phone', [('Scan history: names, phone numbers, email addresses, street addresses, websites and the date', 'Favorites', 'Message templates you write', 'Your settings'), 'You can delete single scans or the whole history in the app. Uninstalling the app deletes everything it keeps.']),
('Contacts', ['Contacts access is optional. It is used to look for a contact with the same details and to save the contact you approve. Your address book is not sent to us. If you save to an account such as Google, that account syncs the contact like any other.']),
('What can leave the phone', ['Technical data from Google ML Kit, the software that reads text and codes: phone model and system version, app name and version, an installation identifier, performance figures, usage events and error codes. Google uses it for diagnostics and usage analytics and encrypts it on the way. It does not include your pictures or the text in them. AI help and the document scanner may also use a device or other identifier for this. See <a href="https://developers.google.com/ml-kit/terms">Google’s ML Kit terms</a>.', 'Details you choose to use. When you tap Call, WhatsApp, SMS, Email, Share, Save contact or a map, that app opens with the details you selected, and its own privacy policy applies.']),
('AI help on some phones', ['On phones that have it, Google’s Gemini Nano model can help find names and companies in the scanned text. It runs on the phone, and the text is not sent to a server.']),
('Permissions', [('Camera: scanning and taking a photo', 'Contacts: checking for and saving a contact', 'Photos and files: only on older Android versions, to open and save pictures', 'Fingerprint or screen lock: to open protected items. The app does not see your fingerprint or code.', 'Internet: used by Google’s software described above, and to check the license with Google Play')]),
('Sharing', ['We do not sell your data or share it with advertisers.']),
('Children', ['The app is not directed at children.']),
('This page and email', ['This page sets no cookies. It is hosted by GitHub, which may record visitors’ internet addresses for security. If you email us, we use your address and message only to answer you.']),
('Changes', ['Changes to this policy are published on this page with a new date.'])]
HE = [('בקצרה', ['המדיניות הזאת חלה על אפליקציית Grabbit לאנדרואיד (שם קודם: Scan2Contact) של ColorDev.', 'הסריקה מתבצעת בטלפון. ב־Grabbit אין חשבון, אין פרסומות ואין שרת משלה, והיא לא מעלה את מה שסרקת. התוכנה של Google שקוראת בתוכה טקסט וקודים שולחת ל־Google מידע טכני, כמו שמוסבר בהמשך.']),
('מה האפליקציה קוראת', [('את תמונת המצלמה כשמסך סריקה פתוח. המצלמה לא פועלת ברקע.', 'תמונות ומסמכים שבחרת, וטקסט שהדבקת או הקלדת', 'הטקסט והקודים נקראים בטלפון')]),
('מה נשמר בטלפון', [('היסטוריית סריקות: שמות, מספרי טלפון, כתובות מייל, כתובות רחוב, אתרים והתאריך', 'מועדפים', 'תבניות הודעה שכתבת', 'ההגדרות שלך'), 'אפשר למחוק באפליקציה סריקה אחת או את כל ההיסטוריה. הסרת האפליקציה מוחקת את כל מה שהיא שמרה.']),
('אנשי קשר', ['הגישה לאנשי הקשר היא אפשרות בלבד. היא משמשת לחיפוש איש קשר עם אותם פרטים ולשמירת איש הקשר שאישרת. ספר הכתובות לא נשלח אלינו. אם שומרים לחשבון כמו Google, החשבון מסנכרן את איש הקשר כמו כל איש קשר אחר.']),
('מה יכול לצאת מהטלפון', ['מידע טכני מ־Google ML Kit, התוכנה שקוראת טקסט וקודים: דגם הטלפון וגרסת המערכת, שם האפליקציה והגרסה, מזהה התקנה, נתוני ביצועים, אירועי שימוש וקודי שגיאה. Google משתמשת בו לאבחון ולניתוח שימוש ומצפינה אותו בדרך. הוא לא כולל את התמונות שלך או את הטקסט שבהן. עזרת ה־AI וסורק המסמכים עשויים להשתמש לשם כך גם במזהה מכשיר או במזהה אחר. פרטים <a href="https://developers.google.com/ml-kit/terms">בתנאי ML Kit של Google</a>.', 'פרטים שבחרת להשתמש בהם. לחיצה על שיחה, WhatsApp, SMS, מייל, שיתוף, שמירת איש קשר או מפה פותחת את האפליקציה המתאימה עם הפרטים שבחרת, ומדיניות הפרטיות שלה חלה.']),
('עזרת AI בחלק מהטלפונים', ['בטלפונים שיש בהם Gemini Nano של Google, המודל יכול לעזור למצוא שמות וחברות בטקסט שנסרק. הוא רץ בטלפון, והטקסט לא נשלח לשרת.']),
('הרשאות', [('מצלמה: סריקה וצילום תמונה', 'אנשי קשר: בדיקה ושמירה של איש קשר', 'תמונות וקבצים: רק בגרסאות ישנות של אנדרואיד, לפתיחה ולשמירה של תמונות', 'טביעת אצבע או נעילת מסך: לפתיחת פריטים מוגנים. האפליקציה לא רואה את טביעת האצבע או את הקוד.', 'אינטרנט: לתוכנה של Google שתוארה למעלה, ולבדיקת הרישיון מול Google Play')]),
('שיתוף', ['אנחנו לא מוכרים את המידע שלך ולא משתפים אותו עם מפרסמים.']),
('ילדים', ['האפליקציה לא מיועדת לילדים.']),
('הדף הזה ומייל', ['אין בדף הזה עוגיות. הוא מאוחסן ב־GitHub, שעשויה לרשום כתובות אינטרנט של מבקרים לצורכי אבטחה. אם כתבת לנו מייל, נשתמש בכתובת ובתוכן רק כדי לענות לך.']),
('שינויים', ['שינויים במדיניות יפורסמו בדף הזה עם תאריך חדש.'])]
def part(h, xs): return f'<h2>{h}</h2>' + ''.join('<ul>' + ''.join(f'<li>{i}</li>' for i in x) + '</ul>' if isinstance(x, tuple) else f'<p>{x}</p>' for x in xs)
def art(k, d, title, date, ask, xs): return f'<article id="{k}" lang="{k}" dir="{d}"><h1>{title}</h1><p class="s">{date}</p>{"".join(part(*x) for x in xs)}<h2>{ask}</h2><p>ColorDev, <a href="mailto:{MAIL}">{MAIL}</a></p></article>'
html = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Grabbit privacy policy</title>
<style>*{{box-sizing:border-box}}body{{margin:0 auto;max-width:720px;padding:20px;font:17px/1.6 system-ui,sans-serif;color:#14211f;background:#fff;overflow-wrap:break-word}}nav{{display:flex;gap:20px}}nav a{{padding:10px 0}}a{{color:#0b6b62}}h1{{font-size:36px;line-height:1.15;margin:28px 0 6px}}h2{{font-size:21px;margin:32px 0 8px}}.s{{color:#55625f}}li{{margin:6px 0}}ul{{padding-inline-start:22px}}article+article{{border-top:1px solid #d8e0de;margin-top:56px;padding-top:12px}}</style></head>
<body><nav><a href="#en">English</a><a href="#he" lang="he">עברית</a></nav><main>
{art('en', 'ltr', 'Grabbit privacy policy', 'In effect from 23 December 2026', 'Contact', EN)}
{art('he', 'rtl', 'מדיניות הפרטיות של Grabbit', 'בתוקף מ־23 בדצמבר 2026', 'יצירת קשר', HE)}
</main></body></html>
'''
(pathlib.Path(__file__).parent / 'privacy/index.html').write_text(html, 'utf8', newline='\n')

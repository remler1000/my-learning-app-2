import streamlit as st
import pandas as pd
import sqlite3
import requests  # לקריאה ל-API
from fuzzywuzzy import process

GROK_API_KEY = "xai-uwxAMyLqwUiJAt6Z2SIpVpNRo88J35dHCePfKIi4rF9ROBx2MzUmy4vjQZkMj4Zt474Ks2gdcFYrsxDC"  # המפתח החדש שלך

# חיבור למאגר SQLite (נוצר אוטומטית)
conn = sqlite3.connect('db.sqlite', check_same_thread=False)
c = conn.cursor()
c.execute('''CREATE TABLE IF NOT EXISTS knowledge (id INTEGER PRIMARY KEY, content TEXT)''')
c.execute('''CREATE TABLE IF NOT EXISTS stars (user TEXT PRIMARY KEY, count INTEGER)''')
conn.commit()

# כותרת ואווטאר
st.title("אפליקציית מאגר ידע כיתתי - פיילוט תנ\"ך")
st.image("https://via.placeholder.com/100?text=מורה", caption="אווטאר מורה (זמני)")

# תקציר שבועי
st.header("תקציר שבועי מעורר סקרנות")
level = st.selectbox("בחר רמה:", ["רמה א' (כיתה ו')", "רמה ב' (כיתה ד')"])

if level == "רמה א' (כיתה ו')":
    teaser = "האם סוד גנוב יכול להפוך ניצחון להפסד? השבוע נחקור סיפור מקראי מותח מיהושע פרק ז', נגלה מסרים על ציות ועונש, ונדון איך זה קשור לחיים שלנו. מוכנים לחידה ראשונה? ענו נכון וקבלו כוכב!"
else:
    teaser = "דמיינו קרב בעיר ישנה, אבל סוד מקלקל הכל! השבוע נשמע סיפור פשוט מיהושע פרק ז' על חבר שלא ציית, ונראה מה קרה. נשחק חידה ונדבר על ציות. בואו נתחיל!"

st.write(teaser)

# יצירת מערך שיעור
if st.button("צור מערך שיעור אוטומטי"):
    if level == "רמה א' (כיתה ו')":
        data = {
            'שעה': ['10:00', '10:05', '10:20', '10:35', '11:05', '11:25'],
            'משך זמן': ['5 דק\'', '15 דק\'', '15 דק\'', '30 דק\'', '20 דק\'', '5 דק\''],
            'חלק השיעור': ['פתיחת שיעור', 'קריאה בספר תנ"ך', 'הצגת מדיה', 'פעילויות', 'דיון וחידון', 'סיכום שיעור'],
            'מהלך השיעור': [
                'תקציר מושך + חידון: "נחשו מה קלקל את הקרב – כוכב למנצחים!"',
                'קריאת שרשרת פרק ז\' (1-15), ציר עלילתי: גניבת עכן, כישלון בעי. לפי הסיפור המקראי.',
                'תמונות עיר עתיקה (AI), מפת קרב, סרטון קצר על "אי ציות בהיסטוריה".',
                'כתיבה אישית: "כתבו על מקרה אי ציות – מה ההשלכות?" דיון: מידתיות עונש. קבוצתית: דנו בסיבות כישלון, כתבו מסקנה.',
                'דיון: "איך אי ציות משפיע על קבוצה?" חידון 3 שאלות בצ\'אט, כוכבים.',
                'חזרה על ציר, מסרים. עדכון מאגר (אישור מורה).'
            ],
            'הערות/הארות': [
                'עורר סקרנות, כוכבים דרך צ\'אט.',
                'דלג על פסוקים ארוכים.',
                'AI יוצר תמונות/מפות.',
                'חיבור יומיומי, כוכבים על השתתפות.',
                'בוט מציע שאלות ממאגר.',
                ''
            ]
        }
        df = pd.DataFrame(data)
        st.subheader("מערך שיעור - רמה א'")
        st.dataframe(df)
    else:
        data_b = {
            'שעה': ['10:00', '10:05', '10:15', '10:25', '10:45', '11:00'],
            'משך זמן': ['5 דק\'', '10 דק\'', '10 דק\'', '20 דק\'', '15 דק\'', '5 דק\''],
            'חלק השיעור': ['פתיחת שיעור', 'קריאה בספר תנ"ך', 'הצגת מדיה', 'פעילויות', 'דיון וחידון', 'סיכום שיעור'],
            'מהלך השיעור': [
                'תקציר פשוט + חידה: "מי לא ציית? כוכב למנצח!"',
                'קריאה קצרה (פסוקים 1-5, 10-12), סיפור פשוט: עכן גנב, קרב נכשל.',
                'תמונה אחת של עיר, מפה פשוטה, סרטון קצרצר על "ציות לחברים".',
                'כתיבה קצרה: "ציירו מה עכן עשה." דיון: "למה צריך לציית?" קבוצתית: דברו על חוק במשחק.',
                'שיחה קצרה: "מה קרה לעכן?" חידון 2 שאלות בצ\'אט.',
                'חזרה קצרה, עדכון מאגר.'
            ],
            'הערות/הארות': [
                'התמקד בסיפור בסיסי.',
                'שפה פשוטה.',
                'AI יוצר תמונה פשוטה.',
                'מסר יומיומי, כוכבים קלים.',
                'בוט משיב בפשטות.',
                ''
            ]
        }
        df_b = pd.DataFrame(data_b)
        st.subheader("מערך שיעור - רמה ב'")
        st.dataframe(df_b)

# צ'אט בוט רב-תורני עם היסטוריה
st.header("צ'אט בוט דמה")

# אתחול היסטוריה אם לא קיימת
if 'messages' not in st.session_state:
    st.session_state.messages = []

# הצג היסטוריה
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# קלט משתמש חדש
prompt = st.chat_input("שאל שאלה על השיעור:")
if prompt:
    # הוסף הודעת משתמש
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # חיפוש במאגר עם fuzzywuzzy לחיפוש חכם
    c.execute("SELECT content FROM knowledge")
    all_content = [row[0] for row in c.fetchall()]
    if all_content:
        best_match = process.extractOne(prompt, all_content)
        if best_match[1] > 60:  # סף התאמה
            full_content = best_match[0]
            short_content = full_content[:80] + "..." if len(full_content) > 80 else full_content
            response = "וואו, מצאתי במאגר: " + short_content + " מגניב, נכון? 🌟"
        else:
            response = "לא מצאתי התאמה בדיוק, אבל בוא נדבר על זה! הסיפור על ציות. בוא נגלה עוד."
    else:
        response = "המאגר ריק, אבל בוא נלמד יחד! מה דעתך על הסיפור?"
    # התאמה לגיל והצעה לשאלת המשך
    response += " שאלה הבאה: מה היית עושה במקום עכן?"
    # הוסף הודעת בוט
    st.session_state.messages.append({"role": "assistant", "content": response})
    with st.chat_message("assistant"):
        st.markdown(response)

# דשבורד כוכבים (שמורים במאגר)
st.header("דשבורד כוכבים")
user = "תלמיד_דמה"  # לשלב זה, משתמש דמה
c.execute("SELECT count FROM stars WHERE user = ?", (user,))
row = c.fetchone()
if row is None:
    c.execute("INSERT INTO stars (user, count) VALUES (?, 0)", (user,))
    conn.commit()
    stars = 0
else:
    stars = row[0]
st.write(f"כוכבים צברת: {stars}")
if st.button("הוסף כוכב (מדמה חידון)"):
    new_stars = stars + 1
    c.execute("UPDATE stars SET count = ? WHERE user = ?", (new_stars, user))
    conn.commit()
    st.rerun()

# מאגר ידע עם הזנה אוטומטית
st.header("מאגר ידע")

# הזנה אוטומטית בהרצה ראשונה (נתונים דמה)
c.execute("SELECT COUNT(*) FROM knowledge")
if c.fetchone()[0] == 0:
    initial_data = [
        "סיכום פרק ז' מיהושע: עכן גנב מהחרם, הקרב בעי נכשל, יהושע גילה והעונש היה חמור. מסר: ציות חשוב בקבוצה.",
        "מסר יומיומי: כמו לא לציית למורה – יכול להשפיע על הכיתה כולה.",
        "חידה: מה שמו של העמק לאחר האירוע? (עכור)."
    ]
    for item in initial_data:
        c.execute("INSERT INTO knowledge (content) VALUES (?)", (item,))
    conn.commit()
    st.success("מאגר הוזן אוטומטית עם נתונים דמה – בדוק בצ'אט!")

new_content = st.text_input("הוסף תוכן חדש למאגר (מדמה העלאה של תלמיד):")
if st.button("הוסף למאגר"):
    if new_content:
        c.execute("INSERT INTO knowledge (content) VALUES (?)", (new_content,))
        conn.commit()
        st.success("תוכן נוסף למאגר!")

# הצג מאגר
c.execute("SELECT * FROM knowledge")
rows = c.fetchall()
if rows:
    st.write("תכנים במאגר:")
    for row in rows:
        st.write(row[1])

# אישור מורה
if st.button("אשר ופרסם כמורה"):
    st.success("מערך אושר! נשלח לתלמידים.")
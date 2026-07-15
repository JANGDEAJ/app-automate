import pandas as pd
df = pd.read_csv('intern_b.csv', encoding='utf-8')
unp = df[df['TrackingNo'].isna() | (df['TrackingNo'].astype(str).str.strip() == '')]
row = unp.iloc[0]
with open('next_person.txt', 'w', encoding='utf-8') as f:
    f.write(f"Name: {row['ชื่อผู้รับ']} {row['นามสกุลผู้รับ']}, Postcode: {row['รหัสไปรษณีย์ ผู้รับ']}")

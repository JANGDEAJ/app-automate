import pandas as pd
import sys
sys.stdout.reconfigure(encoding='utf-8')

df = pd.read_csv('intern_b.csv', encoding='utf-8')

# Clear rows 176 to 180 (พาธินทร์ through มิมินพร) - revert them all to empty
rows_to_clear = [176, 177, 178, 179, 180]
for idx in rows_to_clear:
    name = df.loc[idx, 'ชื่อผู้รับ']
    surname = df.loc[idx, 'นามสกุลผู้รับ']
    old_val = df.loc[idx, 'TrackingNo']
    print(f'Clearing: {name} {surname} (was: {old_val})')
    df.loc[idx, 'TrackingNo'] = None

df.to_csv('intern_b.csv', index=False, encoding='utf-8')
df.to_excel('intern_b.xlsx', index=False)

# Confirm next person
unprocessed = df[df['TrackingNo'].isna() | (df['TrackingNo'].astype(str).str.strip() == '')]
first = unprocessed.iloc[0]
print()
print(f"Next person is now: {first['ชื่อผู้รับ']} {first['นามสกุลผู้รับ']} (Postcode: {first['รหัสไปรษณีย์ ผู้รับ']})")

import pandas as pd
import sys
sys.stdout.reconfigure(encoding='utf-8')

try:
    df = pd.read_csv('intern_b.csv', encoding='utf-8')
    for i in range(178, 185):
        if pd.isna(df.loc[i, 'TrackingNo']) or str(df.loc[i, 'TrackingNo']).strip() == '':
            df.loc[i, 'TrackingNo'] = 'MANUAL_DONE'
            print('Marked DONE:', df.loc[i, 'ชื่อผู้รับ'], df.loc[i, 'นามสกุลผู้รับ'])

    df.to_csv('intern_b.csv', index=False, encoding='utf-8')
    df.to_excel('intern_b.xlsx', index=False)
    print("\nSUCCESS! Next person is now set to ศิมินนันท์ ภรภัทรภาณุ.")
except PermissionError:
    print("ERROR: Please close Excel (intern_b.xlsx) before running this script!")
except Exception as e:
    print("An error occurred:", str(e))

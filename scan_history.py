"""
Scans the ยอดรวม panel in the Riposte POS app,
extracts ALL tracking numbers + recipient names,
then matches and updates the DONE rows in intern_b.csv
"""
import re
import sys
import pandas as pd
from pywinauto import Desktop

sys.stdout.reconfigure(encoding='utf-8')

TRACKING_PATTERN = re.compile(r'^[A-Z]{2}\d{9}TH$')
DATA_FILE = 'intern_b.csv'

def scan_all_from_panel():
    """Scan the app and extract all tracking numbers with their recipient names."""
    desktop = Desktop(backend='uia')
    target_window = None
    for w in desktop.windows():
        try:
            if 'Riposte' in w.window_text() or 'Escher' in w.window_text():
                target_window = w
                break
        except:
            continue

    if target_window is None:
        print("ERROR: Could not find POS window!")
        return []

    # Get all text elements
    all_text = []
    for elem in target_window.descendants():
        try:
            text = elem.window_text().strip()
            if text:
                all_text.append(text)
        except:
            continue

    # Extract pairs: tracking number -> recipient name
    # Structure is always: [tracking] [ViewModel] [ผู้รับ] [FULL NAME]
    results = []
    for i, text in enumerate(all_text):
        if TRACKING_PATTERN.match(text):
            # Name is always 3 positions after the tracking number
            if i + 3 < len(all_text):
                name = all_text[i + 3]
                results.append((text, name))
            else:
                results.append((text, ''))

    return results

def update_csv_with_real_numbers(pairs):
    """Match tracking+name pairs to DONE rows and update."""
    df = pd.read_csv(DATA_FILE, encoding='utf-8')
    updated = 0

    for tracking, name_from_app in pairs:
        if not name_from_app:
            continue
        # Split name into first + last
        parts = name_from_app.strip().split()
        if len(parts) < 2:
            continue
        first = parts[0]
        last = parts[1]

        # Find matching row that doesn't have a real tracking number yet
        mask = (
            (df['ชื่อผู้รับ'] == first) &
            (df['นามสกุลผู้รับ'] == last) &
            (
                df['TrackingNo'].isna() |
                (df['TrackingNo'].astype(str).str.strip() == '') |
                (df['TrackingNo'].astype(str).str.upper() == 'DONE') |
                (df['TrackingNo'].astype(str).str.upper() == 'MANUAL_DONE')
            )
        )
        matches = df[mask].index.tolist()
        if matches:
            idx = matches[0]
            old = df.loc[idx, 'TrackingNo']
            df.loc[idx, 'TrackingNo'] = tracking
            print(f"Updated: {first} {last} | {old} -> {tracking}")
            updated += 1
        else:
            print(f"No DONE match for: {first} {last} ({tracking})")

    if updated > 0:
        df.to_csv(DATA_FILE, index=False, encoding='utf-8')
        df.to_excel(DATA_FILE.replace('.csv', '.xlsx'), index=False)
        print(f"\nSaved {updated} updates to CSV and Excel!")
    else:
        print("\nNo rows were updated.")

if __name__ == '__main__':
    print("Scanning ยอดรวม panel...")
    pairs = scan_all_from_panel()
    print(f"\nFound {len(pairs)} tracking numbers on screen:")
    for t, n in pairs:
        print(f"  {t} -> {n}")

    if pairs:
        print("\nMatching and updating CSV...")
        update_csv_with_real_numbers(pairs)

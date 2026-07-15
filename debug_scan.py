"""Debug: dump all text from the POS window to find name format"""
import re, sys
sys.stdout.reconfigure(encoding='utf-8')
from pywinauto import Desktop

TRACKING_PATTERN = re.compile(r'^[A-Z]{2}\d{9}TH$')

desktop = Desktop(backend='uia')
target_window = None
for w in desktop.windows():
    try:
        if 'Riposte' in w.window_text() or 'Escher' in w.window_text():
            target_window = w
            break
    except:
        continue

all_text = []
for elem in target_window.descendants():
    try:
        text = elem.window_text().strip()
        if text:
            all_text.append(text)
    except:
        continue

# Print everything around tracking numbers
for i, text in enumerate(all_text):
    if TRACKING_PATTERN.match(text):
        print(f"\n--- Found tracking at index {i}: {text} ---")
        # Print surrounding context
        for j in range(max(0,i-3), min(len(all_text), i+8)):
            print(f"  [{j}] '{all_text[j]}'")

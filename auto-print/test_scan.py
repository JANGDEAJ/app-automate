"""
Test script to find the tracking number from the EssentialCP app window
using pywinauto UI scanning - no coordinates needed!
"""
import re
import sys
sys.stdout.reconfigure(encoding='utf-8')

from pywinauto import Desktop

TRACKING_PATTERN = re.compile(r'^[A-Z]{2}\d{9}TH$')

def find_tracking_number():
    print("Scanning EssentialCP app for tracking number...")
    try:
        desktop = Desktop(backend='uia')
        windows = desktop.windows()
        
        print("All open windows:")
        for w in windows:
            try:
                print(f"  -> '{w.window_text()}' | class: {w.class_name()}")
            except:
                pass
        
        target_window = None
        for w in windows:
            try:
                title = w.window_text()
                cls = w.class_name()
                if 'Riposte' in title or 'Escher' in title or 'EGDesktop' in title:
                    target_window = w
                    print(f"\nUsing window: '{title}' (class: {cls})")
                    break
            except:
                continue
        
        if target_window is None:
            print("ERROR: Could not find EssentialCP window!")
            return None
        
        # Scan all text descendants for the tracking number pattern
        all_elements = target_window.descendants()
        for elem in all_elements:
            try:
                text = elem.window_text()
                if TRACKING_PATTERN.match(text):
                    print(f"Found Tracking Number: {text}")
                    return text
            except:
                continue
        
        print("No tracking number found matching pattern XX000000000TH")
        return None
        
    except Exception as e:
        print(f"Error: {e}")
        return None

if __name__ == "__main__":
    result = find_tracking_number()
    if result:
        print(f"\nSUCCESS: {result}")
    else:
        print("\nFAILED: No tracking number found.")

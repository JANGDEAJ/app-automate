import pyautogui
import time
import keyboard

print("=== Coordinate Calibration Helper ===")
print("Hover over a field and press 'm' to record the coordinate.")
print("Press 'q' or Ctrl+C to quit.")
print("-" * 50)

recorded = []

try:
    while True:
        if keyboard.is_pressed('m'):
            x, y = pyautogui.position()
            print(f"Recorded! X: {str(x).rjust(4)}, Y: {str(y).rjust(4)}")
            recorded.append((x, y))
            time.sleep(0.5) # Anti-bounce delay
        elif keyboard.is_pressed('q'):
            break
        time.sleep(0.05)
except KeyboardInterrupt:
    pass

print("\n--- Final Recorded Coordinates ---")
for idx, (x, y) in enumerate(recorded):
    print(f"Point {idx+1}: ({x}, {y})")

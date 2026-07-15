import os
import time
import pandas as pd
import pyautogui
import pyperclip
import keyboard

# ==================== CONFIGURATION ====================
COORDINATES = {
    "app_icon": (1389, 834),
    "unfreeze_click": (960, 540),
    "initial_app_click": (1014, 605),
    "login_user_field": (628, 408),
    "login_pass_field": (618, 511),
    "login_button": (1083, 642),
    "post_login_cashier": (946, 472),
    "post_login_etc": (952, 618),
    "post_login_extra": (948, 707),
    "post_code_field": (100, 200),
    "name_field": (100, 250),
    "surname_field": (100, 300),
    "generate_button": (150, 400),
    "serial_number_field": (200, 500)
}

DELAYS = {
    "action_wait": 0.3,
    "generation_wait": 2.0,
    "clipboard_wait": 0.2,
    "screen_transition": 0.5,
    "agreement_transition": 1.0,
    "login_wait": 14.0
}

EXCEL_FILE = "data.xlsx"
CREDS_FILE = "TWWMNG1_01.txt"
# ========================================================

pyautogui.FAILSAFE = True

# Emergency stop hotkey: Pressing F11 anywhere terminates the script instantly
keyboard.add_hotkey('f11', lambda: os._exit(0))

def get_credentials():
    """Reads username and password from the text file."""
    if not os.path.exists(CREDS_FILE):
        raise FileNotFoundError(f"Credentials file {CREDS_FILE} not found!")
    with open(CREDS_FILE, "r") as f:
        lines = [line.strip() for line in f.readlines()]
    if len(lines) < 2:
        raise ValueError("Credentials file must contain at least 2 lines (Username and Password).")
    return lines[0], lines[1]

def move_and_click(coordinate):
    """Moves the mouse smoothly to the coordinate and clicks."""
    pyautogui.moveTo(coordinate[0], coordinate[1], duration=0.2)
    pyautogui.click()
    time.sleep(DELAYS["action_wait"])

def paste_value(coordinate, text):
    """Moves to a field, clicks on it, clears it, and pastes the text."""
    move_and_click(coordinate)
    pyautogui.hotkey('ctrl', 'a')
    pyautogui.press('delete')
    time.sleep(DELAYS["action_wait"])
    pyperclip.copy(str(text))
    time.sleep(DELAYS["clipboard_wait"])
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(DELAYS["action_wait"])

# --- SETUP PHASE ACTIONS ---
def test_app_launch():
    print("Opening the application from desktop...")
    pyautogui.moveTo(COORDINATES["app_icon"][0], COORDINATES["app_icon"][1], duration=0.2)
    pyautogui.doubleClick()
    print("Waiting 8 seconds for the app to open...")
    time.sleep(8)

def test_unfreeze_click():
    print("Clicking neutral area to unfreeze/focus app...")
    move_and_click(COORDINATES["unfreeze_click"])
    time.sleep(1.0)

def test_agreement_click():
    print("Clicking initial app coordinate (agreement)...")
    move_and_click(COORDINATES["initial_app_click"])
    print(f"Waiting {DELAYS['agreement_transition']}s for login screen...")
    time.sleep(DELAYS["agreement_transition"])

def test_login():
    print("Reading credentials...")
    username, password = get_credentials()
    print("Filling username...")
    paste_value(COORDINATES["login_user_field"], username)
    print("Filling password...")
    paste_value(COORDINATES["login_pass_field"], password)
    print("Clicking login button...")
    move_and_click(COORDINATES["login_button"])
    print(f"Waiting {DELAYS['login_wait']}s for dashboard to load...")
    time.sleep(DELAYS["login_wait"])

def test_cashier_click():
    print("Clicking post-login Cashier...")
    move_and_click(COORDINATES["post_login_cashier"])
    print("Waiting 0.5s...")
    time.sleep(0.5)

def test_etc_click():
    print("Clicking post-login ETC...")
    move_and_click(COORDINATES["post_login_etc"])
    print("Waiting 0.5s...")
    time.sleep(0.5)

def test_extra_click():
    print("Clicking post-login Extra step...")
    move_and_click(COORDINATES["post_login_extra"])
    print("Waiting 0.5s...")
    time.sleep(0.5)

def run_full_setup():
    """Runs the entire Setup sequence."""
    test_app_launch()
    test_unfreeze_click()
    test_agreement_click()
    test_login()
    test_cashier_click()
    test_etc_click()
    test_extra_click()

# --- TRIAL PHASE ACTIONS ---
def get_first_row_data():
    if not os.path.exists(EXCEL_FILE):
        raise FileNotFoundError(f"{EXCEL_FILE} not found.")
    df = pd.read_excel(EXCEL_FILE)
    if len(df) == 0:
        raise ValueError("Excel file is empty.")
    return df.iloc[0]

def test_fill_post_code(val=None):
    if val is None:
        val = get_first_row_data()["post_code"]
    print(f"Filling Post Code: {val}")
    paste_value(COORDINATES["post_code_field"], val)

def test_fill_name(val=None):
    if val is None:
        val = get_first_row_data()["name"]
    print(f"Filling Name: {val}")
    paste_value(COORDINATES["name_field"], val)

def test_fill_surname(val=None):
    if val is None:
        val = get_first_row_data()["surname"]
    print(f"Filling Surname: {val}")
    paste_value(COORDINATES["surname_field"], val)

def test_generate_button():
    print("Clicking Generate Button...")
    move_and_click(COORDINATES["generate_button"])
    time.sleep(DELAYS["generation_wait"])

def test_copy_serial():
    print("Copying Serial Number...")
    move_and_click(COORDINATES["serial_number_field"])
    pyautogui.hotkey('ctrl', 'a')
    time.sleep(DELAYS["action_wait"])
    pyautogui.hotkey('ctrl', 'c')
    time.sleep(DELAYS["clipboard_wait"])
    serial = pyperclip.paste().strip()
    print(f"Captured Serial: {serial}")
    return serial

def run_first_trial():
    """Runs a single trial on the first row of data and saves it."""
    row = get_first_row_data()
    test_fill_post_code(row["post_code"])
    test_fill_name(row["name"])
    test_fill_surname(row["surname"])
    test_generate_button()
    serial = test_copy_serial()
    
    # Save back to excel
    df = pd.read_excel(EXCEL_FILE)
    df.at[0, "serial_number"] = serial
    df.to_excel(EXCEL_FILE, index=False)
    print("Saved trial serial number back to Excel.")

# --- LOOP PHASE ACTIONS ---
def run_loop_automation():
    """Runs loop over all remaining unprocessed rows."""
    if not os.path.exists(EXCEL_FILE):
        print(f"Error: {EXCEL_FILE} not found.")
        return

    print("Loading Excel data...")
    df = pd.read_excel(EXCEL_FILE)
    
    required_cols = ["post_code", "name", "surname", "serial_number"]
    for col in required_cols:
        if col not in df.columns:
            df[col] = ""

    print(f"Loaded {len(df)} rows to process.")
    for index, row in df.iterrows():
        if pd.notna(row["serial_number"]) and str(row["serial_number"]).strip() != "":
            print(f"Row {index + 1}: Already has serial '{row['serial_number']}'. Skipping.")
            continue
            
        print(f"\nProcessing row {index + 1}/{len(df)}: {row['name']} {row['surname']}")
        paste_value(COORDINATES["post_code_field"], row["post_code"])
        paste_value(COORDINATES["name_field"], row["name"])
        paste_value(COORDINATES["surname_field"], row["surname"])
        
        move_and_click(COORDINATES["generate_button"])
        time.sleep(DELAYS["generation_wait"])
        
        move_and_click(COORDINATES["serial_number_field"])
        pyautogui.hotkey('ctrl', 'a')
        time.sleep(DELAYS["action_wait"])
        pyautogui.hotkey('ctrl', 'c')
        time.sleep(DELAYS["clipboard_wait"])
        
        serial_number = pyperclip.paste().strip()
        print(f"  Captured Serial Number: {serial_number}")
        df.at[index, "serial_number"] = serial_number
        df.to_excel(EXCEL_FILE, index=False)
        time.sleep(DELAYS["action_wait"])

    print("\nProcessing complete! Excel file data.xlsx updated successfully.")

def main():
    print("Running Full Automation...")
    run_full_setup()
    run_loop_automation()

if __name__ == "__main__":
    main()

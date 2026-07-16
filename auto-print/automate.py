import os
import sys
import re
import time
import pandas as pd
import pyautogui
import pyperclip
import keyboard
from pywinauto import Desktop

# ---- Abortable Sleep Override ----
SLOW_MODE = '--slow' in sys.argv

if not hasattr(time, '_original_sleep'):
    time._original_sleep = time.sleep

def abortable_sleep(duration):
    if SLOW_MODE:
        duration += 1.0
    start = time.time()
    while time.time() - start < duration:
        if keyboard.is_pressed('q'):
            print("\n[!] 'q' pressed: Aborting current run and returning to menu...")
            # Release all modifier keys to prevent them from getting stuck
            keyboard.release('ctrl')
            keyboard.release('shift')
            keyboard.release('alt')
            raise Exception("Run aborted by user ('q' pressed)")
        time._original_sleep(0.1)
    remaining = duration - (time.time() - start)
    if remaining > 0:
        time._original_sleep(remaining)

time.sleep = abortable_sleep


# ==================== CONFIGURATION ====================
COORDINATES = {
    "sl2_01": (199, 166),
    "sl2_02": (480, 243),
    "sl2_03": (1494, 1043),
    "sl2_04": (892, 719),
    "sl2_06": (1494, 1043),
    "sl2_08": (1494, 1043),
    "sl2_09": (1028, 699),
    "sl2_10": (1494, 1043),
    "sl2_11": (234, 343),
    "sl2_12": (1494, 1043),
    "sl2_13": (1494, 1043),
    "sl2_14": (1494, 1043),
    "sl2_15": (103, 320),
    "sl2_16": (1494, 1043),
    "sl2_17": (197, 235),
    "sl2_18": (414, 317),
    "sl2_19": (1149, 324),
    "sl2_20": (122, 822),
    "sl2_21": (1494, 1043),
    "fl2_01": (147, 134),
    "fl2_02": (900, 1045),
    "fl2_03": (135, 823),
    "fl2_04": (1494, 1043),
    "fl2_05": (738, 250),
    "fl2_06": (1494, 1043),
    "fl2_07": (895, 722),
    "fl2_09": (1494, 1043),
    "fl2_11": (1028, 699),
    "fl2_12": (188, 280),
    "fl2_13": (1494, 1043),
    "fl2_14": (1494, 1043),
    "fl2_15": (1494, 1043),
    "fl2_16": (103, 320),
    "fl2_17": (1494, 1043),
    "fl2_18": (197, 235),
    "fl2_19": (414, 317),
    "fl2_20": (1149, 324),
    "fl2_21": (122, 822),
    "app_icon": (1389, 834),
    "unfreeze_click": (960, 540),
    "initial_app_click": (1014, 605),
    "login_user_field": (628, 408),
    "login_pass_field": (618, 511),
    "login_button": (1083, 642),
    "post_login_1": (952, 618),
    "post_login_2": (946, 472),
    "post_login_3": (948, 707),
    "post_code_field": (100, 200),
    "name_field": (100, 250),
    "surname_field": (100, 300),
    "fl_01": (147, 134),
    "fl_02": (900, 1045),
    "fl_03": (135, 823),
    "fl_04": (1494, 1043),
    "fl_05": (738, 250),
    "fl_06": (1494, 1043),
    "fl_07": (895, 722),
    "fl_09": (1494, 1043),
    "fl_11": (1494, 1043),
    "fl_12": (188, 280),
    "fl_13": (1494, 1043),
    "fl_14": (1494, 1043),
    "fl_15": (1494, 1043),
    "fl_16": (103, 320),
    "fl_17": (1494, 1043),
    "fl_18": (197, 235),
    "fl_19": (414, 317),
    "fl_20": (1149, 324),
    "fl_21": (122, 822),
    "fl_22": (1494, 1043),
    "al_01": (1497, 877),
    "al_02": (1494, 1043),
    "al_03": (1494, 1043),
    "al_04": (1494, 1043),
    "al_06": (1494, 1043),
    "al_07": (1494, 1043),
    "al_08": (1494, 1043),
    "al_09": (1494, 1043),
    "al_10": (762, 317),
    "al_11": (1490, 323),
    "al_12": (1494, 1043),
    "al_13": (1026, 704),
    "al2_01": (1497, 877),
    "al2_02": (1494, 1043),
    "al2_03": (1494, 1043),
    "al2_04": (1494, 1043),
    "al2_06": (1494, 1043),
    "al2_07": (1028, 699),
    "al2_08": (1494, 1043),
    "al2_09": (1494, 1043),
    "al2_10": (1494, 1043),
    "al2_11": (762, 317),
    "al2_12": (1490, 323),
    "al2_13": (1494, 1043),
    "al2_14": (1026, 704),
    "sl_01": (199, 166),
    "sl_02": (480, 243),
    "sl_03": (1494, 1043),
    "sl_04": (892, 719),
    "sl_06": (1494, 1043),
    "sl_08": (1494, 1043),
    "sl_09": (234, 343),
    "sl_10": (1494, 1043),
    "sl_11": (1494, 1043),
    "sl_12": (1494, 1043),
    "sl_13": (103, 320),
    "sl_14": (1494, 1043),
    "sl_15": (197, 235),
    "sl_16": (414, 317),
    "sl_17": (1149, 324),
    "sl_18": (122, 822),
    "sl_19": (1494, 1043)
}

DELAYS = {
    "action_wait": 0.9,
    "generation_wait": 2.8,
    "clipboard_wait": 0.8,
    "screen_transition": 1.1,
    "agreement_transition": 1.6,
    "login_wait": 14.8
}

DATA_FILE = "intern_b.csv"
ENCODING = "utf-8"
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
    pyautogui.moveTo(coordinate[0], coordinate[1], duration=0.25)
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

def paste_fast(coordinate, text):
    """Fast paste that takes exactly 1.35s real-time total."""
    pyautogui.moveTo(coordinate[0], coordinate[1], duration=0.25)
    pyautogui.click()
    pyautogui.hotkey('ctrl', 'a')
    pyautogui.press('delete')
    time.sleep(0.2)
    pyperclip.copy(str(text))
    time.sleep(0.4)
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(0.5)

def paste_fast_15(coordinate, text):
    """Fast paste that takes exactly 1.5s real-time total."""
    pyautogui.moveTo(coordinate[0], coordinate[1], duration=0.25)
    pyautogui.click()
    pyautogui.hotkey('ctrl', 'a')
    pyautogui.press('delete')
    time.sleep(0.2)
    pyperclip.copy(str(text))
    time.sleep(0.4)
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(0.65)

# --- SETUP PHASE ACTIONS ---
def test_app_launch():
    print("Opening the application from desktop...")
    pyautogui.moveTo(COORDINATES["app_icon"][0], COORDINATES["app_icon"][1], duration=0.25)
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

def test_post_login_1():
    print("Clicking post-login step 1...")
    move_and_click(COORDINATES["post_login_1"])
    print("Waiting 0.5s...")
    time.sleep(0.5)

def test_post_login_2():
    print("Clicking post-login step 2...")
    move_and_click(COORDINATES["post_login_2"])
    print("Waiting 0.5s...")
    time.sleep(0.5)

def test_post_login_3():
    print("Clicking post-login step 3...")
    move_and_click(COORDINATES["post_login_3"])
    print("Waiting 0.5s...")
    time.sleep(0.5)

def run_full_setup():
    """Runs the entire Setup sequence."""
    test_app_launch()
    test_unfreeze_click()
    test_agreement_click()
    test_login()
    test_post_login_1()
    test_post_login_2()
    test_post_login_3()

# --- TRIAL PHASE ACTIONS ---
TRACKING_PATTERN = re.compile(r'^[A-Z]{2}\d{9}TH$')

def scan_for_tracking_number():
    """Scans the Riposte POS Application window for a tracking number."""
    try:
        desktop = Desktop(backend='uia')
        windows = desktop.windows()
        target_window = None
        for w in windows:
            try:
                if 'Riposte' in w.window_text() or 'Escher' in w.window_text():
                    target_window = w
                    break
            except:
                continue
        if target_window is None:
            print("WARNING: Could not find POS window for scanning.")
            return None
        all_elements = target_window.descendants()
        found_trackings = []
        for elem in all_elements:
            try:
                text = elem.window_text()
                if TRACKING_PATTERN.match(text):
                    found_trackings.append(text)
            except:
                continue
        if found_trackings:
            # The newest tracking number is at the bottom of the list (last element)
            return found_trackings[-1]
            
        print("WARNING: No tracking number found in POS window.")
        return None
    except Exception as e:
        print(f"WARNING: Scan error: {e}")
        return None

def save_result_to_files(df_index, tracking_number, df=None):
    """Saves the tracking number to both CSV and Excel files."""
    if df is None:
        df = pd.read_csv(DATA_FILE, encoding=ENCODING)
    value = tracking_number if tracking_number else 'DONE'
    df.loc[df_index, 'TrackingNo'] = value
    df.to_csv(DATA_FILE, index=False, encoding=ENCODING)
    excel_file = DATA_FILE.replace('.csv', '.xlsx')
    df.to_excel(excel_file, index=False)
    print(f"Saved '{value}' to CSV and Excel ({excel_file}).")

def get_first_row_data():
    if not os.path.exists(DATA_FILE):
        raise FileNotFoundError(f"{DATA_FILE} not found.")
    df = pd.read_csv(DATA_FILE, encoding=ENCODING)
    unprocessed = df[df['TrackingNo'].isna() | (df['TrackingNo'].astype(str).str.strip() == '')]
    if len(unprocessed) == 0:
        raise ValueError("No unprocessed rows found in the CSV.")
    first_row = unprocessed.iloc[0]
    return first_row

def mark_first_unprocessed_as_done(tracking_number=None):
    """Helper to mark the very first unprocessed row as DONE (or with a tracking number)."""
    if not os.path.exists(DATA_FILE):
        raise FileNotFoundError(f"{DATA_FILE} not found.")
    df = pd.read_csv(DATA_FILE, encoding=ENCODING)
    unprocessed_mask = df['TrackingNo'].isna() | (df['TrackingNo'].astype(str).str.strip() == '')
    unprocessed_indices = df[unprocessed_mask].index.tolist()
    if not unprocessed_indices:
        print("No unprocessed rows found to mark as done.")
        return
    first_target = unprocessed_indices[0]
    save_result_to_files(first_target, tracking_number, df)

def test_fill_post_code(val=None):
    if val is None:
        val = get_first_row_data()["รหัสไปรษณีย์ ผู้รับ"]
    print(f"Filling Post Code: {val}")
    paste_value(COORDINATES["post_code_field"], val)

def test_fill_name(val=None):
    if val is None:
        val = get_first_row_data()["ชื่อผู้รับ"]
    print(f"Filling Name: {val}")
    paste_value(COORDINATES["name_field"], val)

def test_fill_surname(val=None):
    if val is None:
        val = get_first_row_data()["นามสกุลผู้รับ"]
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

def test_fl_01(): 
    move_and_click(COORDINATES["fl_01"])
    time.sleep(2.1)
def test_fl_02(): 
    move_and_click(COORDINATES["fl_02"])
    time.sleep(2.1)
def test_fl_03(phone): paste_fast_15(COORDINATES["fl_03"], phone)
def test_fl_04():
    move_and_click(COORDINATES["fl_04"])
    time.sleep(0.6)
def test_fl_05():
    move_and_click(COORDINATES["fl_05"])
    time.sleep(0.6)
def test_fl_06():
    move_and_click(COORDINATES["fl_06"])
    time.sleep(0.6)
def test_fl_07():
    move_and_click(COORDINATES["fl_07"])
    time.sleep(0.6)
def test_fl_08_weight():
    pyperclip.copy("50")
    time.sleep(DELAYS["clipboard_wait"])
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(DELAYS["action_wait"])
def test_fl_09():
    move_and_click(COORDINATES["fl_09"])
    time.sleep(0.6)
def test_fl_10_postcode(postcode):
    pyperclip.copy(str(postcode))
    time.sleep(DELAYS["clipboard_wait"])
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(DELAYS["action_wait"])
def test_fl_11(): 
    move_and_click(COORDINATES["fl_11"])
    time.sleep(6.85)
def test_fl_12(): 
    move_and_click(COORDINATES["fl_12"])
    time.sleep(2.1)
def test_fl_13():
    move_and_click(COORDINATES["fl_13"])
    time.sleep(0.6)
def test_fl_14():
    move_and_click(COORDINATES["fl_14"])
    time.sleep(0.6)
def test_fl_15():
    move_and_click(COORDINATES["fl_15"])
    time.sleep(0.6)
def test_fl_16():
    paste_fast_15(COORDINATES["fl_16"], "1")
def test_fl_17(): 
    move_and_click(COORDINATES["fl_17"])
    time.sleep(2.1)
def test_fl_18():
    move_and_click(COORDINATES["fl_18"])
    time.sleep(2.1)
def test_fl_19(name): paste_fast_15(COORDINATES["fl_19"], name)
def test_fl_20(surname): paste_fast_15(COORDINATES["fl_20"], surname)
def test_fl_21(phone): paste_fast_15(COORDINATES["fl_21"], phone)
def test_fl_22():
    move_and_click(COORDINATES["fl_22"])
    time.sleep(0.6)
def test_fl_23():
    move_and_click((1026, 704))
    time.sleep(1.1)
def test_fl2_01():
    move_and_click(COORDINATES["fl2_01"])
    time.sleep(2.1)
def test_fl2_02():
    move_and_click(COORDINATES["fl2_02"])
    time.sleep(2.1)
def test_fl2_03(phone): paste_fast_15(COORDINATES["fl2_03"], phone)
def test_fl2_04():
    move_and_click(COORDINATES["fl2_04"])
    time.sleep(0.6)
def test_fl2_05():
    move_and_click(COORDINATES["fl2_05"])
    time.sleep(0.6)
def test_fl2_06():
    move_and_click(COORDINATES["fl2_06"])
    time.sleep(0.6)
def test_fl2_07():
    move_and_click(COORDINATES["fl2_07"])
    time.sleep(0.6)
def test_fl2_08_weight():
    pyperclip.copy("50")
    time.sleep(DELAYS["clipboard_wait"])
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(DELAYS["action_wait"])
def test_fl2_09():
    move_and_click(COORDINATES["fl2_09"])
    time.sleep(0.6)
def test_fl2_10_postcode(postcode):
    pyperclip.copy(str(postcode))
    time.sleep(DELAYS["clipboard_wait"])
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(DELAYS["action_wait"])
def test_fl2_10b():
    move_and_click(COORDINATES["fl2_09"])
    time.sleep(0.6)
def test_fl2_11():
    move_and_click(COORDINATES["fl2_11"])
    time.sleep(6.85)
def test_fl2_12():
    move_and_click(COORDINATES["fl2_12"])
    time.sleep(2.1)
def test_fl2_13():
    move_and_click(COORDINATES["fl2_13"])
    time.sleep(0.6)
def test_fl2_14():
    move_and_click(COORDINATES["fl2_14"])
    time.sleep(0.6)
def test_fl2_15():
    move_and_click(COORDINATES["fl2_15"])
    time.sleep(0.6)
def test_fl2_16():
    paste_fast_15(COORDINATES["fl2_16"], "1")
def test_fl2_17():
    move_and_click(COORDINATES["fl2_17"])
    time.sleep(0.6)
def test_fl2_18(name): paste_fast_15(COORDINATES["fl2_18"], name)
def test_fl2_19(surname): paste_fast_15(COORDINATES["fl2_19"], surname)
def test_fl2_20(phone): paste_fast_15(COORDINATES["fl2_20"], phone)
def test_fl2_21():
    move_and_click(COORDINATES["fl2_21"])
    time.sleep(0.6)
def test_fl2_22():
    move_and_click((1026, 704))
    time.sleep(1.1)
def run_first_trial_2():
    """Runs the alternative First Loop 2."""
    row = get_first_row_data()
    name = row.get('ชื่อผู้รับ', row.get('name', ''))
    surname = row.get('นามสกุลผู้รับ', row.get('surname', ''))
    raw_postcode = row.get('รหัสไปรษณีย์ ผู้รับ', row.get('post_code', ''))
    postcode = str(raw_postcode).replace('.0', '') if pd.notna(raw_postcode) else ''
    phone = str(row.get('เบอร์โทรศัพท์ผู้รับ', row.get('tel', ''))).replace('.0', '')
    if not phone or phone.lower() == 'nan':
        phone = "0987654321"

    print("=" * 40)
    print(f"Currently Processing (First Loop 2):")
    print(f"Name: {name}")
    print(f"Post Code: {postcode}")
    print("=" * 40)

    test_fl2_01()
    test_fl2_02()
    test_fl2_03(phone)
    test_fl2_04()
    test_fl2_05()
    test_fl2_06()
    test_fl2_07()
    test_fl2_08_weight()
    test_fl2_09()
    test_fl2_10_postcode(postcode)
    test_fl2_10b()
    test_fl2_11()
    test_fl2_12()
    test_fl2_13()
    test_fl2_14()
    test_fl2_15()
    test_fl2_16()
    test_fl2_17()
    test_fl2_18(name)
    test_fl2_19(surname)
    test_fl2_20("0987654321")
    test_fl2_21()
    test_fl2_22()

def run_first_trial(row=None):
    """Runs the first loop starting from Click 2."""
    if row is None:
        row = get_first_row_data()
        
    name = row.get('ชื่อผู้รับ', row.get('name', ''))
    surname = row.get('นามสกุลผู้รับ', row.get('surname', ''))
    postcode = row.get('รหัสไปรษณีย์ ผู้รับ', row.get('post_code', ''))
        
    print("=" * 40)
    print(f"Currently Processing:")
    print(f"Name: {name}")
    print(f"Post Code: {postcode}")
    print("=" * 40)
    
    print("Running First Loop (New Sequence)...")
    
    test_fl_01()
    test_fl_02()
    # Assuming standard phone for step 03 if the CSV doesn't have it, but they provided 0987654321
    test_fl_03("0987654321")
    test_fl_04()
    test_fl_05()
    test_fl_06()
    test_fl_07()
    test_fl_08_weight()
    test_fl_09()
    test_fl_10_postcode(postcode)
    test_fl_11()
    test_fl_12()
    test_fl_13()
    test_fl_14()
    test_fl_15()
    test_fl_16()
    test_fl_17()
    test_fl_18()
    test_fl_19(name)
    test_fl_20(surname)
    test_fl_21("0987654321")
    test_fl_22()
    test_fl_23()

def test_sl_01(): 
    move_and_click(COORDINATES["sl_01"])
    time.sleep(0.4)
def test_sl_02():
    move_and_click(COORDINATES["sl_02"])
    time.sleep(0.4)
def test_sl_03():
    move_and_click(COORDINATES["sl_03"])
    time.sleep(0.4)
def test_sl_04():
    move_and_click(COORDINATES["sl_04"])
    time.sleep(0.4)
def test_sl_05_weight():
    pyperclip.copy("50")
    time.sleep(DELAYS["clipboard_wait"])
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(DELAYS["action_wait"])
def test_sl_06():
    move_and_click(COORDINATES["sl_06"])
    time.sleep(0.4)
def test_sl_07_postcode(postcode):
    pyperclip.copy(str(postcode))
    time.sleep(DELAYS["clipboard_wait"])
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(DELAYS["action_wait"])
def test_sl_08(): 
    move_and_click(COORDINATES["sl_08"])
    time.sleep(6.85)
def test_sl_09(): 
    move_and_click(COORDINATES["sl_09"])
    time.sleep(2.1)
def test_sl_10(): 
    move_and_click(COORDINATES["sl_10"])
    time.sleep(0.5)
def test_sl_11(): 
    move_and_click(COORDINATES["sl_11"])
    time.sleep(0.5)
def test_sl_12(): 
    move_and_click(COORDINATES["sl_12"])
    time.sleep(0.5)
def test_sl_13():
    paste_value(COORDINATES["sl_13"], "1")
    time.sleep(0.2)
def test_sl_14(): 
    move_and_click(COORDINATES["sl_14"])
    time.sleep(2.1)
def test_sl_15():
    move_and_click(COORDINATES["sl_15"])
    time.sleep(0.4)
def test_sl_16(name): paste_fast_15(COORDINATES["sl_16"], name)
def test_sl_17(surname): paste_fast_15(COORDINATES["sl_17"], surname)
def test_sl_18(phone): paste_fast_15(COORDINATES["sl_18"], phone)
def test_sl_19():
    move_and_click(COORDINATES["sl_19"])
    time.sleep(0.4)
def test_sl_20():
    move_and_click((1026, 704))
    time.sleep(1.1)
def test_sl2_01():
    move_and_click(COORDINATES["sl2_01"])
    time.sleep(0.4)
def test_sl2_02():
    move_and_click(COORDINATES["sl2_02"])
    time.sleep(0.4)
def test_sl2_03():
    move_and_click(COORDINATES["sl2_03"])
    time.sleep(0.4)
def test_sl2_04():
    move_and_click(COORDINATES["sl2_04"])
    time.sleep(0.4)
def test_sl2_05_weight():
    pyperclip.copy("50")
    time.sleep(DELAYS["clipboard_wait"])
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(DELAYS["action_wait"])
def test_sl2_06():
    move_and_click(COORDINATES["sl2_06"])
    time.sleep(0.4)
def test_sl2_07_postcode(postcode):
    pyperclip.copy(str(postcode))
    time.sleep(1.0)
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(1.0)
def test_sl2_08():
    move_and_click(COORDINATES["sl2_08"])
    time.sleep(0.4)
def test_sl2_09():
    move_and_click(COORDINATES["sl2_09"])
    time.sleep(6.85)
def test_sl2_10():
    move_and_click(COORDINATES["sl2_10"])
    time.sleep(0.4)
def test_sl2_11():
    move_and_click(COORDINATES["sl2_11"])
    time.sleep(2.1)
def test_sl2_12():
    move_and_click(COORDINATES["sl2_12"])
    time.sleep(0.5)
def test_sl2_13():
    move_and_click(COORDINATES["sl2_13"])
    time.sleep(0.5)
def test_sl2_14():
    move_and_click(COORDINATES["sl2_14"])
    time.sleep(0.5)
def test_sl2_15():
    paste_fast_15(COORDINATES["sl2_15"], "1")
    time.sleep(1.5)
def test_sl2_16():
    move_and_click(COORDINATES["sl2_16"])
    time.sleep(2.0)
def test_sl2_17():
    move_and_click(COORDINATES["sl2_17"])
    time.sleep(2.0)
def test_sl2_18(name): paste_fast_15(COORDINATES["sl2_18"], name)
def test_sl2_19(surname): paste_fast_15(COORDINATES["sl2_19"], surname)
def test_sl2_20(phone): paste_fast_15(COORDINATES["sl2_20"], phone)
def test_sl2_21():
    move_and_click(COORDINATES["sl2_21"])
    time.sleep(0.4)
def test_sl2_22():
    move_and_click((1026, 704))
    time.sleep(1.1)
def run_second_loop_2(row=None):
    """Runs the alternative Second Loop 2 (Postcode changed)."""
    if row is None:
        row = get_first_row_data()

    name = row.get('ชื่อผู้รับ', row.get('name', ''))
    surname = row.get('นามสกุลผู้รับ', row.get('surname', ''))
    raw_postcode = row.get('รหัสไปรษณีย์ ผู้รับ', row.get('post_code', ''))
    postcode = str(raw_postcode).replace('.0', '') if pd.notna(raw_postcode) else ''
    phone = str(row.get('เบอร์โทรศัพท์ผู้รับ', row.get('tel', ''))).replace('.0', '')
    if not phone or phone.lower() == 'nan':
        phone = "0987654321"

    print("=" * 40)
    print(f"Currently Processing (Second Loop 2):")
    print(f"Name: {name}")
    print(f"Post Code: {postcode}")
    print("=" * 40)
    print("Running Second Loop 2 Sequence...")
    
    test_sl2_01()
    test_sl2_02()
    test_sl2_03()
    test_sl2_04()
    test_sl2_05_weight()
    test_sl2_06()
    test_sl2_07_postcode(postcode)
    test_sl2_08()
    test_sl2_09()
    test_sl2_11()
    test_sl2_12()
    test_sl2_13()
    test_sl2_14()
    test_sl2_15()
    test_sl2_16()
    test_sl2_17()
    test_sl2_18(name)
    test_sl2_19(surname)
    test_sl2_20(phone)
    test_sl2_21()
    test_sl2_22()


def run_second_loop(row=None):
    """Runs the Second Loop."""
    if row is None:
        row = get_first_row_data()
        
    name = row.get('ชื่อผู้รับ', row.get('name', ''))
    surname = row.get('นามสกุลผู้รับ', row.get('surname', ''))
    postcode = row.get('รหัสไปรษณีย์ ผู้รับ', row.get('post_code', ''))
        
    print("=" * 40)
    print(f"Currently Processing (Second Loop):")
    print(f"Name: {name}")
    print(f"Post Code: {postcode}")
    print("=" * 40)
    
    print("Running Second Loop Sequence...")
    test_sl_01()
    test_sl_02()
    test_sl_03()
    test_sl_04()
    test_sl_05_weight()
    test_sl_06()
    test_sl_07_postcode(postcode)
    test_sl_08()
    test_sl_09()
    test_sl_10()
    test_sl_11()
    test_sl_12()
    test_sl_13()
    test_sl_14()
    test_sl_15()
    test_sl_16(name)
    test_sl_17(surname)
    test_sl_18("0987654321")
    test_sl_19()
    test_sl_20()

def test_al_01():
    move_and_click(COORDINATES["al_01"])
    time.sleep(0.4)
def test_al_02():
    move_and_click(COORDINATES["al_02"])
    time.sleep(0.4)
def test_al_03():
    move_and_click(COORDINATES["al_03"])
    time.sleep(0.4)
def test_al_04():
    move_and_click(COORDINATES["al_04"])
    time.sleep(0.4)
def test_al_05_postcode(postcode):
    pyperclip.copy(str(postcode))
    time.sleep(DELAYS["clipboard_wait"])
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(DELAYS["action_wait"])
def test_al_06():
    move_and_click(COORDINATES["al_06"])
    time.sleep(6.85)
def test_al_07():
    move_and_click(COORDINATES["al_07"])
    time.sleep(2.0)
def test_al_08():
    move_and_click(COORDINATES["al_08"])
    time.sleep(0.4)
def test_al_09():
    move_and_click(COORDINATES["al_09"])
    time.sleep(2.1)
def test_al_10(name): paste_fast_15(COORDINATES["al_10"], name)
def test_al_11(surname): paste_fast_15(COORDINATES["al_11"], surname)
def test_al_12(): 
    move_and_click(COORDINATES["al_12"])
    time.sleep(1.1)
def test_al_13():
    move_and_click(COORDINATES["al_13"])
    time.sleep(1.1)
def test_al2_01():
    move_and_click(COORDINATES["al2_01"])
    time.sleep(0.4)
def test_al2_02():
    move_and_click(COORDINATES["al2_02"])
    time.sleep(0.4)
def test_al2_03():
    move_and_click(COORDINATES["al2_03"])
    time.sleep(0.4)
def test_al2_04():
    move_and_click(COORDINATES["al2_04"])
    time.sleep(0.4)
def test_al2_05_postcode(postcode):
    pyperclip.copy(str(postcode))
    time.sleep(1.0)
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(1.0)
def test_al2_06():
    move_and_click(COORDINATES["al2_06"])
    time.sleep(0.4)
def test_al2_07():
    move_and_click(COORDINATES["al2_07"])
    time.sleep(6.85)
def test_al2_08():
    move_and_click(COORDINATES["al2_08"])
    time.sleep(1.35)
def test_al2_09():
    move_and_click(COORDINATES["al2_09"])
    time.sleep(0.4)
def test_al2_10():
    move_and_click(COORDINATES["al2_10"])
    time.sleep(2.1)
def test_al2_11(name): paste_fast_15(COORDINATES["al2_11"], name)
def test_al2_12(surname): paste_fast_15(COORDINATES["al2_12"], surname)
def test_al2_13():
    move_and_click(COORDINATES["al2_13"])
    time.sleep(1.1)
def test_al2_14():
    move_and_click(COORDINATES["al2_14"])
    time.sleep(1.1)

def run_auto_loop_2(row):
    """Runs the alternative Auto Loop 2."""
    name = row.get('ชื่อผู้รับ', row.get('name', ''))
    surname = row.get('นามสกุลผู้รับ', row.get('surname', ''))
    raw_postcode = row.get('รหัสไปรษณีย์ ผู้รับ', row.get('post_code', ''))
    postcode = str(raw_postcode).replace('.0', '') if pd.notna(raw_postcode) else ''

    print("=" * 40)
    print(f"Currently Processing (Auto Loop 2):")
    print(f"Name: {name}")
    print(f"Post Code: {postcode}")
    print("=" * 40)

    print("Running Auto Loop 2 Sequence...")
    test_al2_01()
    test_al2_02()
    test_al2_03()
    test_al2_04()
    test_al2_05_postcode(postcode)
    test_al2_06()
    test_al2_07()
    test_al2_08()
    test_al2_09()
    test_al2_10()
    test_al2_11(name)
    test_al2_12(surname)
    test_al2_13()
    test_al2_14()

def run_auto_loop(row):
    """Runs the shorter Auto Loop for when the postcode stays the same."""
    name = row.get('ชื่อผู้รับ', row.get('name', ''))
    surname = row.get('นามสกุลผู้รับ', row.get('surname', ''))
    postcode = row.get('รหัสไปรษณีย์ ผู้รับ', row.get('post_code', ''))
    
    print("=" * 40)
    print(f"Currently Processing (Auto Loop):")
    print(f"Name: {name}")
    print(f"Post Code: {postcode}")
    print("=" * 40)
    
    print("Running Auto Loop Sequence...")
    test_al_01()
    time.sleep(0.2)
    test_al_02()
    time.sleep(0.2)
    test_al_03()
    time.sleep(0.2)
    test_al_04()
    time.sleep(0.2)
    test_al_05_postcode(postcode)
    time.sleep(0.2)
    test_al_06()
    time.sleep(0.2)
    test_al_07()
    time.sleep(0.2)
    test_al_08()
    time.sleep(0.2)
    test_al_09()
    time.sleep(0.2)
    test_al_10(name)
    time.sleep(0.2)
    test_al_11(surname)
    time.sleep(0.2)
    test_al_12()
    time.sleep(0.2)
    test_al_13()
    time.sleep(0.2)

# --- LOOP PHASE ACTIONS ---
def run_master_run(batch_size):
    """Runs the automation, intelligently deciding between a Setup Loop or a Batch of Auto Loops."""
    df = pd.read_csv(DATA_FILE, encoding=ENCODING)
    
    # Identify unprocessed rows
    unprocessed_mask = df['TrackingNo'].isna() | (df['TrackingNo'].astype(str).str.strip() == '')
    unprocessed_indices = df[unprocessed_mask].index.tolist()
    
    if not unprocessed_indices:
        print("No unprocessed rows found.")
        return
        
    # Always look at the very next person in line
    first_target = unprocessed_indices[0]
    first_row = df.loc[first_target]
    current_postcode = first_row['รหัสไปรษณีย์ ผู้รับ']
    
    if first_target > 0:
        last_postcode = df.loc[first_target - 1, 'รหัสไปรษณีย์ ผู้รับ']
    else:
        last_postcode = None
        
    # SCENARIO A: Postcode Changed -> Setup Loop (First or Second)
    if last_postcode is None or str(current_postcode) != str(last_postcode):
        print("=" * 40)
        print(f"POSTCODE CHANGED! (From {last_postcode} to {current_postcode})")
        print("A Setup Loop is required for this new postcode region.")
        print("Note: The script will only process this ONE person, regardless of your batch size.")
        print("=" * 40)
        
        while True:
            loop_choice = input("Do you want to run (1) First Loop or (2) Second Loop? ")
            if loop_choice == '1':
                print("Running FIRST LOOP...")
                run_first_trial(first_row)
                break
            elif loop_choice == '2':
                print("Running SECOND LOOP...")
                run_second_loop(first_row)
                break
            else:
                print("Invalid choice. Please enter 1 or 2.")
                
        print("=" * 40)
        choice = input("Successfully finished? (y/n): ")
        if choice.lower() == 'y':
            print("Scanning for tracking number...")
            tracking = scan_for_tracking_number()
            if tracking:
                print(f"Found: {tracking}")
            else:
                print("No tracking number found, saving as DONE.")
            save_result_to_files(first_target, tracking, df)
            print("Saved to CSV and Excel. You may now start a new batch for Auto Loops.")
        else:
            print("Did not update CSV. You can try again.")
        return # Always stop after a setup loop
        
    # SCENARIO B: Postcode is the Same -> Auto Loop Batch
    print("=" * 40)
    print(f"Postcode remains {current_postcode}. Running AUTO LOOP Batch.")
    batch_indices = unprocessed_indices[:batch_size]
    
    saved_indices = []
    
    for i in batch_indices:
        row = df.loc[i]
        # Just in case the postcode changes mid-batch
        if str(row['รหัสไปรษณีย์ ผู้รับ']) != str(current_postcode):
            print(f"\nWARNING: Postcode changed mid-batch at row {i}! Stopping batch early.")
            break
            
        run_auto_loop(row)
        
        # Scan for the tracking number immediately after each person
        print("Scanning for tracking number...")
        tracking = scan_for_tracking_number()
        if tracking:
            print(f"Found: {tracking}")
        else:
            print("WARNING: No tracking number found for this person.")
            
        saved_indices.append((i, tracking))
        
    if not saved_indices:
        print("No people were processed.")
        return
        
    print("=" * 40)
    print(f"Finished processing {len(saved_indices)} Auto Loops.")
    print("Summary of what was captured:")
    for i, (idx, t) in enumerate(saved_indices, 1):
        name = df.loc[idx, df.columns[0]] if len(df.columns) > 0 else 'Unknown'
        print(f"  {i}. {name}: {t if t else 'NOT FOUND (will save as DONE)'}")

    print("=" * 40)
    choice = input(f"\nSuccessfully finished all {len(saved_indices)} Auto Loops? (y/n): ")
    
    failed_indices_list = []
    if choice.lower() == 'n':
        print("\nWhich ones failed? Enter the numbers separated by commas (e.g. 3, 26).")
        print("Or just press Enter if the entire batch is broken.")
        fail_input = input("Failed numbers (or Enter to discard all): ").strip()
        
        if not fail_input:
            print("No numbers provided. Discarding the entire batch. It will be retried next time.")
            return
            
        parts = [p.strip() for p in fail_input.split(',')]
        for p in parts:
            if p.isdigit():
                num = int(p)
                if 1 <= num <= len(saved_indices):
                    failed_indices_list.append(num)
        
        if failed_indices_list:
            print(f"Understood. Will discard numbers: {failed_indices_list}")

    df = pd.read_csv(DATA_FILE, encoding=ENCODING)  # Re-read fresh
    
    saved_count = 0
    for i, (idx, tracking) in enumerate(saved_indices, 1):
        if i in failed_indices_list:
            continue # Skip saving this one!
            
        df.loc[idx, 'TrackingNo'] = tracking if tracking else 'DONE'
        saved_count += 1
        
    df.to_csv(DATA_FILE, index=False, encoding=ENCODING)
    excel_file = DATA_FILE.replace('.csv', '.xlsx')
    try:
        df.to_excel(excel_file, index=False)
        if failed_indices_list:
            print(f"Saved {saved_count} successful tracking numbers to CSV and Excel.")
            print(f"The {len(failed_indices_list)} failed people are still unmarked and will be first in queue next time!")
        else:
            print(f"Saved all {saved_count} tracking numbers to CSV and Excel ({excel_file}).")
    except PermissionError:
        print(f"Saved to CSV, but COULD NOT save to {excel_file} because it is currently OPEN in Excel. Please close it.")

def run_loop_automation_2(batch_size):
    """STRICT AUTO LOOP 2 BATCH (Ignores postcode changes). Forced Auto Loop 2."""
    df = pd.read_csv(DATA_FILE, encoding=ENCODING)
    unprocessed_mask = df['TrackingNo'].isna() | (df['TrackingNo'].astype(str).str.strip() == '')
    unprocessed_indices = df[unprocessed_mask].index.tolist()

    if not unprocessed_indices:
        print("No unprocessed rows found.")
        return

    print("=" * 40)
    print(f"Running STRICT AUTO LOOP 2 Batch for {batch_size} people.")
    batch_indices = unprocessed_indices[:batch_size]
    
    saved_indices = []
    
    for idx in batch_indices:
        row = df.loc[idx]
        run_auto_loop_2(row)
        
        # Scan for the tracking number immediately after each person
        print("Scanning for tracking number...")
        tracking = scan_for_tracking_number()
        if tracking:
            print(f"Found: {tracking}")
        else:
            print("WARNING: No tracking number found for this person.")
            
        saved_indices.append((idx, tracking))
        
    if not saved_indices:
        print("No people were processed.")
        return
        
    print("=" * 40)
    print(f"Finished processing {len(saved_indices)} Auto Loops (Version 2).")
    print("Summary of what was captured:")
    for idx, t in saved_indices:
        name = df.loc[idx, 'ชื่อผู้รับ']
        print(f"  -> {name}: {t if t else 'NOT FOUND (will save as DONE)'}")
        
    choice = input(f"\nSuccessfully finished all {len(saved_indices)} Auto Loops? (y/n): ")
    if choice.lower() == 'y':
        df = pd.read_csv(DATA_FILE, encoding=ENCODING)  # Re-read fresh
        for idx, tracking in saved_indices:
            df.loc[idx, 'TrackingNo'] = tracking if tracking else 'DONE'
        df.to_csv(DATA_FILE, index=False, encoding=ENCODING)
        excel_file = DATA_FILE.replace('.csv', '.xlsx')
        try:
            df.to_excel(excel_file, index=False)
            print(f"Saved all tracking numbers to CSV and Excel ({excel_file}).")
        except PermissionError:
            print(f"Saved to CSV, but COULD NOT save to {excel_file} because it is currently OPEN in Excel. Please close it.")
    else:
        print("Did not update CSV. The batch will be retried next time.")

def run_loop_automation(batch_size):
    """STRICT AUTO LOOP BATCH (Ignores postcode changes). Forced Auto Loop."""
    df = pd.read_csv(DATA_FILE, encoding=ENCODING)
    unprocessed_mask = df['TrackingNo'].isna() | (df['TrackingNo'].astype(str).str.strip() == '')
    unprocessed_indices = df[unprocessed_mask].index.tolist()

    if not unprocessed_indices:
        print("No unprocessed rows found.")
        return

    print("=" * 40)
    print(f"Running STRICT AUTO LOOP Batch for {batch_size} people.")
    batch_indices = unprocessed_indices[:batch_size]
    
    saved_indices = []
    
    for i in batch_indices:
        row = df.loc[i]
        run_auto_loop(row)
        
        # Scan for the tracking number immediately after each person
        print("Scanning for tracking number...")
        tracking = scan_for_tracking_number()
        if tracking:
            print(f"Found: {tracking}")
        else:
            print("WARNING: No tracking number found for this person.")
            
        saved_indices.append((i, tracking))
        
    if not saved_indices:
        print("No people were processed.")
        return
        
    print("=" * 40)
    print(f"Finished processing {len(saved_indices)} Auto Loops.")
    print("Summary of what was captured:")
    for i, (idx, t) in enumerate(saved_indices, 1):
        name = df.loc[idx, df.columns[0]] if len(df.columns) > 0 else 'Unknown'
        print(f"  {i}. {name}: {t if t else 'NOT FOUND (will save as DONE)'}")

    print("=" * 40)
    choice = input(f"\nSuccessfully finished all {len(saved_indices)} Auto Loops? (y/n): ")
    
    failed_indices_list = []
    if choice.lower() == 'n':
        print("\nWhich ones failed? Enter the numbers separated by commas (e.g. 3, 26).")
        print("Or just press Enter if the entire batch is broken.")
        fail_input = input("Failed numbers (or Enter to discard all): ").strip()
        
        if not fail_input:
            print("No numbers provided. Discarding the entire batch. It will be retried next time.")
            return
            
        parts = [p.strip() for p in fail_input.split(',')]
        for p in parts:
            if p.isdigit():
                num = int(p)
                if 1 <= num <= len(saved_indices):
                    failed_indices_list.append(num)
        
        if failed_indices_list:
            print(f"Understood. Will discard numbers: {failed_indices_list}")

    df = pd.read_csv(DATA_FILE, encoding=ENCODING)  # Re-read fresh
    
    saved_count = 0
    for i, (idx, tracking) in enumerate(saved_indices, 1):
        if i in failed_indices_list:
            continue # Skip saving this one!
            
        df.loc[idx, 'TrackingNo'] = tracking if tracking else 'DONE'
        saved_count += 1
        
    df.to_csv(DATA_FILE, index=False, encoding=ENCODING)
    excel_file = DATA_FILE.replace('.csv', '.xlsx')
    try:
        df.to_excel(excel_file, index=False)
        if failed_indices_list:
            print(f"Saved {saved_count} successful tracking numbers to CSV and Excel.")
            print(f"The {len(failed_indices_list)} failed people are still unmarked and will be first in queue next time!")
        else:
            print(f"Saved all {saved_count} tracking numbers to CSV and Excel ({excel_file}).")
    except PermissionError:
        print(f"Saved to CSV, but COULD NOT save to {excel_file} because it is currently OPEN in Excel. Please close it.")

def main():
    print("Running Full Automation...")
    run_full_setup()
    # If run as standalone, just process 1
    run_loop_automation(1)

if __name__ == "__main__":
    main()

def show_upcoming_postcode_groups():
    try:
        import pandas as pd
        df = pd.read_csv(DATA_FILE, encoding=ENCODING)
        
        # Find unprocessed rows
        unprocessed = df[df['TrackingNo'].isna() | (df['TrackingNo'].astype(str).str.strip() == '') | (df['TrackingNo'].astype(str) == 'nan')]
        
        if len(unprocessed) == 0:
            print("\n=== NO UNPROCESSED PEOPLE REMAIN ===")
            return
            
        groups = []
        current_postcode = None
        current_count = 0
        
        for _, row in unprocessed.iterrows():
            # Postcode is usually in column index 2
            pc = str(row.iloc[2]).replace('.0', '').strip()
            if current_postcode is None:
                current_postcode = pc
                current_count = 1
            elif pc == current_postcode:
                current_count += 1
            else:
                groups.append({'postcode': current_postcode, 'count': current_count})
                current_postcode = pc
                current_count = 1
                if len(groups) == 3:
                    break
                    
        if len(groups) < 3 and current_postcode is not None:
            groups.append({'postcode': current_postcode, 'count': current_count})
            
        print("\n" + "=" * 40)
        print(" UPCOMING POSTCODE GROUPS ")
        print("=" * 40)
        for i, g in enumerate(groups):
            if i == 0:
                print(f"Current Postcode ({g['postcode']}) has {g['count']} people remaining.")
            else:
                print(f"Next Postcode ({g['postcode']}) will have {g['count']} people.")
        print("=" * 40)
        
    except Exception as e:
        print(f"Error reading CSV for upcoming groups: {e}")

def find_real_next_person():
    try:
        import pandas as pd
        df = pd.read_csv(DATA_FILE, encoding=ENCODING)
        
        # Unprocessed criteria
        is_unprocessed = df['TrackingNo'].isna() | (df['TrackingNo'].astype(str).str.strip() == '') | (df['TrackingNo'].astype(str) == 'nan')
        unprocessed = df[is_unprocessed]
        
        if len(unprocessed) == 0:
            print("\n=== NO UNPROCESSED PEOPLE REMAIN ===")
            return
            
        first_blank = unprocessed.index[0]
        
        # Processed criteria (excluding MANUAL_DONE and isolated randoms)
        # We find the highest index that has a TrackingNo that isn't 'MANUAL_DONE'
        is_processed = ~is_unprocessed & (df['TrackingNo'].astype(str) != 'MANUAL_DONE')
        processed = df[is_processed]
        
        if len(processed) == 0:
            print("\nNo one has been processed yet.")
            return
            
        # To find the real end of the contiguous block, we start from the first_blank and look backwards?
        # Or we can just look at the last contiguous block. 
        # Actually, let's find the absolute last processed row that isn't isolated.
        # Simple algorithm: Find the last row in processed. If there are massive gaps (> 100) before it, it's isolated.
        # But even simpler: Just ask the user!
        
        last_processed = processed.index[-1]
        
        # Let's try to find a contiguous block by walking backwards from last_processed
        # Actually, let's just show them the stats and ask.
        print("\n" + "=" * 50)
        print(" QUEUE FIXER ")
        print("=" * 50)
        print(f"First blank person found at: Row {first_blank}")
        if last_processed > first_blank:
            print(f"However, there are processed people AFTER that, going up to Row {last_processed}!")
            real_next = last_processed + 1
            print(f"The REAL next person after the main block is likely Row {real_next}.")
        else:
            print("The queue looks normal. No major gaps detected.")
            real_next = first_blank
            
        print("\nWhere do you want to start?")
        print(f"1. Start at Row {first_blank} (Normal)")
        if last_processed > first_blank:
            print(f"2. Start at Row {real_next} (Mark all gaps before {real_next} as ERROR_SKIPPED)")
        print("3. Custom Row (Type the exact row number you want to start at)")
        print("0. Cancel")
        
        choice = input("\nEnter choice: ")
        
        target_row = -1
        if choice == '1':
            target_row = first_blank
        elif choice == '2' and last_processed > first_blank:
            target_row = real_next
        elif choice == '3':
            try:
                target_row = int(input("Enter the exact row number to start at: "))
            except:
                print("Invalid number.")
                return
        elif choice == '0':
            print("Cancelled.")
            return
        else:
            print("Invalid choice.")
            return
            
        if target_row > first_blank:
            print(f"\nMarking all blank rows before Row {target_row} as ERROR_SKIPPED...")
            count = 0
            for i in range(target_row):
                if is_unprocessed[i]:
                    df.loc[i, 'TrackingNo'] = 'ERROR_SKIPPED'
                    count += 1
            
            df.to_csv(DATA_FILE, index=False, encoding=ENCODING)
            try:
                excel_file = DATA_FILE.replace('.csv', '.xlsx')
                df.to_excel(excel_file, index=False)
            except:
                pass
            print(f"Success! Marked {count} ghost rows as ERROR_SKIPPED.")
            print(f"Your next batch will now perfectly start at Row {target_row}!")
        else:
            print(f"\nQueue untouched. Your next batch will start at Row {first_blank}.")
            
    except Exception as e:
        print(f"Error in queue fixer: {e}")

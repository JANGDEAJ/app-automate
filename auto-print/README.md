# Desktop UI Automation - Detailed Handover & Hand-off Guide

This guide is prepared for another agent or user to continue development, configuration, and testing of the UI automation project.

---

## File Structure

- **`run.bat`**: Double-click this file to open the interactive command-line menu.
- **`menu.py`**: Handles the direct, interactive console menu. Reloads `automate.py` dynamically on each choice so changes take effect without restarting the terminal.
- **`automate.py`**: The core automation script containing coordinates, delay settings, credentials-loading, and automation functions.
- **`calibrate.py`**: Coordinate helper tool. Hover mouse over a location and press **`m`** to print the coordinates. Press **`q`** to quit.
- **`data.xlsx`**: Excel file containing columns: `post_code`, `name`, `surname`, `serial_number`.
- **`TWWMNG1_01.txt`**: Credentials file. Line 1 is Username, Line 2 is Password.

---

## Emergency Stop
- Press **`F11`** at any point on the keyboard to instantly terminate the running script.

---

## Interactive Menu Structure

The script is launched via `run.bat` and offers 5 main options:

1. **Option 1: Run Calibration (Find Coordinates)**
   Runs the mouse coordinate recorder. Hover mouse and press `m`.
2. **Option 2: [SETUP] Section (Interactive steps)**
   Leads to a sub-menu to test setup steps individually or run them in full sequence:
   - **Step 1: Open App**: Double-clicks desktop icon at `(1389, 834)` and waits 8.0 seconds.
   - **Step 2: Focus App (Unfreeze)**: Clicks center of screen at `(960, 540)` and waits 1.0 second.
   - **Step 3: Click Agreement**: Clicks Agreement button at `(1014, 605)` and waits 1.0 second.
   - **Step 4: Login**: Pastes username at `(628, 408)`, password at `(618, 511)` (loaded from `TWWMNG1_01.txt`), clicks login button at `(1083, 642)` and waits 14.0 seconds.
   - **Step 5: Click Cashier**: Clicks Cashier button at `(946, 472)` and waits 0.5 seconds.
   - **Step 6: Click ETC**: Clicks ETC button at `(952, 618)` and waits 0.5 seconds.
   - **Step 7: Click Extra Step**: Clicks Extra Step button at `(948, 707)` and waits 0.5 seconds.
3. **Option 3: Run First Trial**
   Fills the first row of data from Excel (`data.xlsx`) to test coordinates and copy behavior.
4. **Option 5: Run Loop Automation**
   Iterates through all remaining blank rows in `data.xlsx` and saves progress row-by-row.
5. **Option 5: Exit**

---

## Calibration Status (Coordinates)

Below is the status of the coordinates configured in `automate.py`:

| Coordinate Identifier | Target Action | Status | Current Value | Wait Time after click |
| :--- | :--- | :--- | :--- | :--- |
| `app_icon` | Desktop shortcut to open app | **Calibrated** | `(1389, 834)` | 8.0s (Launch wait) |
| `unfreeze_click` | Bypassing launch freeze / focusing app | **Calibrated** | `(960, 540)` | 1.0s |
| `initial_app_click` | Bypassing Agreement screen | **Calibrated** | `(1014, 605)` | 1.0s |
| `login_user_field` | Username input field | **Calibrated** | `(628, 408)` | 0.3s (Action wait) |
| `login_pass_field` | Password input field | **Calibrated** | `(618, 511)` | 0.3s (Action wait) |
| `login_button` | Login Submit button | **Calibrated** | `(1083, 642)` | 14.0s (Login wait) |
| `post_login_cashier` | Cashier button click | **Calibrated** | `(946, 472)` | 0.5s |
| `post_login_etc` | ETC button click | **Calibrated** | `(952, 618)` | 0.5s |
| `post_login_extra` | Extra setup click | **Calibrated** | `(948, 707)` | 0.5s |
| `post_code_field` | Post code form field | *Pending Calibration* | Default: `(100, 200)` | 0.3s (Action wait) |
| `name_field` | First name form field | *Pending Calibration* | Default: `(100, 250)` | 0.3s (Action wait) |
| `surname_field` | Surname form field | *Pending Calibration* | Default: `(100, 300)` | 0.3s (Action wait) |
| `generate_button` | Form generate button | *Pending Calibration* | Default: `(150, 400)` | 2.0s (Generation wait) |
| `serial_number_field` | Serial number output field | *Pending Calibration* | Default: `(200, 500)` | 0.3s (Action wait) |

---

## Next Steps for Continuing Development

1. Open the app using **Option 2** (Setup -> Run Full Setup) to get to the main form screen.
2. Run `calibrate.py` to find the coordinates for: `post_code_field`, `name_field`, `surname_field`, `generate_button`, `serial_number_field`.
3. Update `COORDINATES` in `automate.py` with these values.
4. Test inputting using **Option 3** (First Trial).
5. Run the full loop using **Option 4** (Loop Automation) once testing succeeds.

import os
import sys
import time
import importlib

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def get_automate():
    import automate
    importlib.reload(automate)
    return automate

def setup_step_by_step_menu():
    while True:
        clear_screen()
        print("=== INDIVIDUAL SETUP (SETUP) ===")
        print("1. Step 1: Open App (Double click desktop)")
        print("2. Step 2: Focus App (Unfreeze click)")
        print("3. Step 3: Click Agreement")
        print("4. Step 4: Login (TWWMNG1_01)")
        print("5. Step 5: Post-login 1 (X: 952, Y: 618)")
        print("6. Step 6: Post-login 2 (X: 946, Y: 472)")
        print("7. Step 7: Post-login 3 (X: 948, Y: 707)")
        print("8. Back to Main Menu")
        print("================================")
        
        choice = input("Enter choice (1-8): ")
        auto = get_automate()
        
        if choice == '1':
            auto.test_app_launch()
            input("\nPress Enter to return...")
        elif choice == '2':
            auto.test_unfreeze_click()
            input("\nPress Enter to return...")
        elif choice == '3':
            auto.test_agreement_click()
            input("\nPress Enter to return...")
        elif choice == '4':
            try:
                auto.test_login()
            except Exception as e:
                print(f"Error during login: {e}")
            input("\nPress Enter to return...")
        elif choice == '5':
            try:
                auto.test_post_login_1()
            except Exception as e:
                print(f"Error during Step 5: {e}")
            input("\nPress Enter to return...")
        elif choice == '6':
            try:
                auto.test_post_login_2()
            except Exception as e:
                print(f"Error during Step 6: {e}")
            input("\nPress Enter to return...")
        elif choice == '7':
            try:
                auto.test_post_login_3()
            except Exception as e:
                print(f"Error during Step 7: {e}")
            input("\nPress Enter to return...")
        elif choice == '8':
            break

def first_loop_step_by_step_menu():
    while True:
        clear_screen()
        print("=== INDIVIDUAL SETUP (FIRST LOOP) ===")
        print("1. Click 147, 134")
        print("2. Click 900, 1045 [wait 2s]")
        print("3. Fill Tel (135, 823)")
        print("4. Click 1494, 1043")
        print("5. Click 738, 250")
        print("6. Click 1494, 1043")
        print("7. Click 895, 722")
        print("8. Fill Weight (50)")
        print("9. Click 1494, 1043")
        print("10. Paste Postcode")
        print("11. Click 1494, 1043 [wait 8s]")
        print("12. Click 234, 343 [wait 2s]")
        print("13. Click 1494, 1043")
        print("14. Click 1494, 1043")
        print("15. Click 1494, 1043")
        print("16. Fill Location 1 (103, 320)")
        print("17. Click 1494, 1043 [wait 1.5s]")
        print("18. Click 197, 235")
        print("19. Fill Name (414, 317)")
        print("20. Fill Surname (1149, 324)")
        print("21. Fill Tel (122, 822)")
        print("22. Click 1494, 1043")
        print("23. Back to Main Menu")
        print("=====================================")
        
        choice = input("Enter choice (1-23): ")
        auto = get_automate()
        
        if choice == '1': auto.test_fl_01(); input("\nPress Enter...")
        elif choice == '2': auto.test_fl_02(); input("\nPress Enter...")
        elif choice == '3': auto.test_fl_03("0987654321"); input("\nPress Enter...")
        elif choice == '4': auto.test_fl_04(); input("\nPress Enter...")
        elif choice == '5': auto.test_fl_05(); input("\nPress Enter...")
        elif choice == '6': auto.test_fl_06(); input("\nPress Enter...")
        elif choice == '7': auto.test_fl_07(); input("\nPress Enter...")
        elif choice == '8': auto.test_fl_08_weight(); input("\nPress Enter...")
        elif choice == '9': auto.test_fl_09(); input("\nPress Enter...")
        elif choice == '10': auto.test_fl_10_postcode(auto.get_first_row_data()['post_code']); input("\nPress Enter...")
        elif choice == '11': auto.test_fl_11(); input("\nPress Enter...")
        elif choice == '12': auto.test_fl_12(); input("\nPress Enter...")
        elif choice == '13': auto.test_fl_13(); input("\nPress Enter...")
        elif choice == '14': auto.test_fl_14(); input("\nPress Enter...")
        elif choice == '15': auto.test_fl_15(); input("\nPress Enter...")
        elif choice == '16': auto.test_fl_16(); input("\nPress Enter...")
        elif choice == '17': auto.test_fl_17(); input("\nPress Enter...")
        elif choice == '18': auto.test_fl_18(); input("\nPress Enter...")
        elif choice == '19': auto.test_fl_19(auto.get_first_row_data()['name']); input("\nPress Enter...")
        elif choice == '20': auto.test_fl_20(auto.get_first_row_data()['surname']); input("\nPress Enter...")
        elif choice == '21': auto.test_fl_21("0987654321"); input("\nPress Enter...")
        elif choice == '22': auto.test_fl_22(); input("\nPress Enter...")
        elif choice == '23': break

def auto_loop_step_by_step_menu():
    while True:
        clear_screen()
        print("=== INDIVIDUAL SETUP (AUTO LOOP) ===")
        print("1. Click 1497, 877")
        print("2. Click 1494, 1043")
        print("3. Click 1494, 1043")
        print("4. Click 1494, 1043")
        print("5. Click 1494, 1043 [wait 8s]")
        print("6. Click 1494, 1043")
        print("7. Click 1494, 1043")
        print("8. Click 1494, 1043")
        print("9. Fill Name (762, 317)")
        print("10. Fill Surname (1490, 323)")
        print("11. Click 1494, 1043 [wait 1.5s]")
        print("12. Click 1026, 704")
        print("13. Back to Main Menu")
        print("====================================")
        
        choice = input("Enter choice (1-13): ")
        auto = get_automate()
        
        if choice == '1': auto.test_al_01(); input("\nPress Enter...")
        elif choice == '2': auto.test_al_02(); input("\nPress Enter...")
        elif choice == '3': auto.test_al_03(); input("\nPress Enter...")
        elif choice == '4': auto.test_al_04(); input("\nPress Enter...")
        elif choice == '5': auto.test_al_05_postcode(auto.get_first_row_data()['รหัสไปรษณีย์ ผู้รับ']); input("\nPress Enter...")
        elif choice == '6': auto.test_al_06(); input("\nPress Enter...")
        elif choice == '7': auto.test_al_07(); input("\nPress Enter...")
        elif choice == '8': auto.test_al_08(); input("\nPress Enter...")
        elif choice == '9': auto.test_al_09(); input("\nPress Enter...")
        elif choice == '10': auto.test_al_10(auto.get_first_row_data()['ชื่อผู้รับ']); input("\nPress Enter...")
        elif choice == '11': auto.test_al_11(auto.get_first_row_data()['นามสกุลผู้รับ']); input("\nPress Enter...")
        elif choice == '12': auto.test_al_12(); input("\nPress Enter...")
        elif choice == '13': break

def second_loop_step_by_step_menu():
    while True:
        clear_screen()
        print("=== INDIVIDUAL SETUP (SECOND LOOP) ===")
        print("1. Click 199, 166")
        print("2. Click 480, 243")
        print("3. Click 1494, 1043")
        print("4. Click 892, 719")
        print("5. Fill Weight (50)")
        print("6. Click 1494, 1043")
        print("7. Paste Postcode")
        print("8. Click 1494, 1043 [wait 8s]")
        print("9. Click 234, 343 [wait 2s]")
        print("10. Click 1494, 1043")
        print("11. Click 1494, 1043")
        print("12. Click 1494, 1043")
        print("13. Fill Location 1 (103, 320)")
        print("14. Click 1494, 1043 [wait 1.5s]")
        print("15. Click 197, 235")
        print("16. Paste Name from CSV (414, 317)")
        print("17. Paste Surname from CSV (1149, 324)")
        print("18. Fill Tel (122, 822)")
        print("19. Click 1494, 1043")
        print("20. Back to Main Menu")
        print("======================================")
        
        choice = input("Enter choice (1-20): ")
        auto = get_automate()
        
        if choice == '1': auto.test_sl_01(); input("\nPress Enter...")
        elif choice == '2': auto.test_sl_02(); input("\nPress Enter...")
        elif choice == '3': auto.test_sl_03(); input("\nPress Enter...")
        elif choice == '4': auto.test_sl_04(); input("\nPress Enter...")
        elif choice == '5': auto.test_sl_05_weight(); input("\nPress Enter...")
        elif choice == '6': auto.test_sl_06(); input("\nPress Enter...")
        elif choice == '7': auto.test_sl_07_postcode(auto.get_first_row_data()['post_code']); input("\nPress Enter...")
        elif choice == '8': auto.test_sl_08(); input("\nPress Enter...")
        elif choice == '9': auto.test_sl_09(); input("\nPress Enter...")
        elif choice == '10': auto.test_sl_10(); input("\nPress Enter...")
        elif choice == '11': auto.test_sl_11(); input("\nPress Enter...")
        elif choice == '12': auto.test_sl_12(); input("\nPress Enter...")
        elif choice == '13': auto.test_sl_13(); input("\nPress Enter...")
        elif choice == '14': auto.test_sl_14(); input("\nPress Enter...")
        elif choice == '15': auto.test_sl_15(); input("\nPress Enter...")
        elif choice == '16': auto.test_sl_16(auto.get_first_row_data()['name']); input("\nPress Enter...")
        elif choice == '17': auto.test_sl_17(auto.get_first_row_data()['surname']); input("\nPress Enter...")
        elif choice == '18': auto.test_sl_18("0987654321"); input("\nPress Enter...")
        elif choice == '19': auto.test_sl_19(); input("\nPress Enter...")
        elif choice == '20': break

def main():
    while True:
        print("\n" + "=" * 40)
        print(" THAILAND POST AUTO-PRINT MENU ")
        print("=" * 40)
        
        # --- NEW FEATURE: Show who we are on right now ---
        try:
            import pandas as pd
            df = pd.read_csv('intern_b.csv', encoding='utf-8')
            unprocessed = df[df['TrackingNo'].isna() | (df['TrackingNo'].astype(str).str.strip() == '')]
            if len(unprocessed) > 0:
                nxt = unprocessed.iloc[0]
                idx = unprocessed.index[0]
                print(f" NEXT IN QUEUE : Row {idx} -> {nxt['ชื่อผู้รับ']} {nxt['นามสกุลผู้รับ']}")
                print(f" POSTCODE      : {nxt['รหัสไปรษณีย์ ผู้รับ']}")
            else:
                print(" NEXT IN QUEUE : ALL DONE!")
        except:
            print(" NEXT IN QUEUE : (Could not read CSV)")
        print("=" * 40)
        # --------------------------------------------------
        
        print("1. FULL SETUP")
        print("2. RUN FIRST LOOP")
        print("3. RUN FIRST LOOP 2")
        print("4. RUN SECOND LOOP")
        print("5. RUN SECOND LOOP 2")
        print("6. RUN AUTO LOOP BATCH")
        print("7. RUN AUTO LOOP 2 BATCH")
        print("8. PLAN 1: First Loop + Auto Loop")
        print("9. PLAN 2: First Loop 2 + Auto Loop 2")
        print("10. PLAN 3: Second Loop + Auto Loop")
        print("11. PLAN 4: Second Loop 2 + Auto Loop 2")
        print("12. MASTER RUN")
        print("13. RUN CALIBRATION")
        print("14. MANUAL SCAN")
        print("15. SHOW UPCOMING POSTCODE GROUPS")
        print("16. FIND REAL NEXT PERSON (Fix Queue Gaps)")
        print("=" * 40)
        print("q. Quit")
        print("=" * 40)
        
        choice = input("Enter your choice (1-16 or q): ")
        if choice.lower() == 'q':
            print("Exiting...")
            sys.exit(0)
            
        elif choice == '1':
            print("\nRunning Setup...")
            auto = get_automate()
            try:
                auto.run_full_setup()
            except Exception as e:
                print(f"Error during setup: {e}")
            input("\nPress Enter to return to main menu...")
            
        elif choice == '2':
            print("\nRunning First Loop (Skipping First Click)...")
            auto = get_automate()
            try:
                auto.run_first_trial()
                print("=" * 40)
                ans = input("Successfully finished? (y/n): ")
                if ans.lower() == 'y':
                    print("Scanning for tracking number...")
                    tracking = auto.scan_for_tracking_number()
                    if tracking:
                        print(f"Found: {tracking}")
                    else:
                        print("No tracking number found, saving as DONE.")
                    auto.mark_first_unprocessed_as_done(tracking)
                else:
                    print("Did not update CSV.")
            except Exception as e:
                print(f"Error during first loop: {e}")
            input("\nPress Enter to return to main menu...")
            
        elif choice == '3':
            print("\nRunning First Loop 2...")
            auto = get_automate()
            try:
                auto.run_first_trial_2()
                print("=" * 40)
                ans = input("Successfully finished? (y/n): ")
                if ans.lower() == 'y':
                    print("Scanning for tracking number...")
                    tracking = auto.scan_for_tracking_number()
                    if tracking:
                        print(f"Found: {tracking}")
                    else:
                        print("No tracking number found, saving as DONE.")
                    auto.mark_first_unprocessed_as_done(tracking)
                else:
                    print("Did not update CSV.")
            except Exception as e:
                print(f"Error during first loop 2: {e}")
            input("\nPress Enter to return to main menu...")
            
        elif choice == '4':
            print("\nRunning Second Loop...")
            auto = get_automate()
            try:
                auto.run_second_loop()
                print("=" * 40)
                ans = input("Successfully finished? (y/n): ")
                if ans.lower() == 'y':
                    print("Scanning for tracking number...")
                    tracking = auto.scan_for_tracking_number()
                    if tracking:
                        print(f"Found: {tracking}")
                    else:
                        print("No tracking number found, saving as DONE.")
                    auto.mark_first_unprocessed_as_done(tracking)
                else:
                    print("Did not update CSV.")
            except Exception as e:
                print(f"Error during second loop: {e}")
            input("\nPress Enter to return to main menu...")
            
        elif choice == '5':
            print("\nRunning Second Loop 2...")
            auto = get_automate()
            try:
                auto.run_second_loop_2()
                print("=" * 40)
                ans = input("Successfully finished? (y/n): ")
                if ans.lower() == 'y':
                    print("Scanning for tracking number...")
                    tracking = auto.scan_for_tracking_number()
                    if tracking:
                        print(f"Found: {tracking}")
                    else:
                        print("No tracking number found, saving as DONE.")
                    auto.mark_first_unprocessed_as_done(tracking)
                else:
                    print("Did not update CSV.")
            except Exception as e:
                print(f"Error during second loop 2: {e}")
            input("\nPress Enter to return to main menu...")
            
        elif choice == '6':
            print("\nRunning Auto Loop Batch...")
            try:
                batch_size = int(input("How many Auto Loops do you want to run? "))
                auto = get_automate()
                auto.run_loop_automation(batch_size)
            except ValueError:
                print("Invalid number.")
            except Exception as e:
                print(f"Error during auto loop: {e}")
            input("\nPress Enter to return to main menu...")
            
        elif choice == '7':
            print("\nRunning Auto Loop 2 Batch...")
            try:
                batch_size = int(input("How many Auto Loop 2s do you want to run? "))
                auto = get_automate()
                auto.run_loop_automation_2(batch_size)
            except ValueError:
                print("Invalid number.")
            except Exception as e:
                print(f"Error during auto loop 2: {e}")
            input("\nPress Enter to return to main menu...")
            
        elif choice == '8':
            print("\nRunning PLAN 1: First Loop + Auto Loop...")
            try:
                batch_size = int(input("How many additional Auto Loops to run after? "))
                auto = get_automate()
                print("Starting in 2 seconds... Get ready!")
                time.sleep(2)
                auto.run_first_trial()
                print("=" * 40)
                print("Scanning for first loop tracking number...")
                tracking = auto.scan_for_tracking_number()
                auto.mark_first_unprocessed_as_done(tracking)
                if batch_size > 0:
                    auto.run_loop_automation(batch_size)

            except ValueError:
                print("Invalid number.")
            except Exception as e:
                print(f"Error during PLAN 1: {e}")
            input("\nPress Enter to return to main menu...")
            
        elif choice == '9':
            print("\nRunning PLAN 2: First Loop 2 + Auto Loop 2...")
            try:
                batch_size = int(input("How many additional Auto Loop 2s to run after? "))
                auto = get_automate()
                print("Starting in 2 seconds... Get ready!")
                time.sleep(2)
                auto.run_first_trial_2()
                print("=" * 40)
                print("Scanning for first loop 2 tracking number...")
                tracking = auto.scan_for_tracking_number()
                auto.mark_first_unprocessed_as_done(tracking)
                if batch_size > 0:
                    auto.run_loop_automation_2(batch_size)

            except ValueError:
                print("Invalid number.")
            except Exception as e:
                print(f"Error during PLAN 2: {e}")
            input("\nPress Enter to return to main menu...")
            
        elif choice == '10':
            print("\nRunning PLAN 3: Second Loop + Auto Loop...")
            try:
                batch_size = int(input("How many additional Auto Loops to run after? "))
                auto = get_automate()
                print("Starting in 2 seconds... Get ready!")
                time.sleep(2)
                auto.run_second_loop()
                print("=" * 40)
                print("Scanning for second loop tracking number...")
                tracking = auto.scan_for_tracking_number()
                auto.mark_first_unprocessed_as_done(tracking)
                if batch_size > 0:
                    auto.run_loop_automation(batch_size)

            except ValueError:
                print("Invalid number.")
            except Exception as e:
                print(f"Error during PLAN 3: {e}")
            input("\nPress Enter to return to main menu...")
            
        elif choice == '11':
            print("\nRunning PLAN 4: Second Loop 2 + Auto Loop 2...")
            try:
                batch_size = int(input("How many additional Auto Loop 2s to run after? "))
                auto = get_automate()
                print("Starting in 2 seconds... Get ready!")
                time.sleep(2)
                auto.run_second_loop_2()
                print("=" * 40)
                print("Scanning for second loop 2 tracking number...")
                tracking = auto.scan_for_tracking_number()
                auto.mark_first_unprocessed_as_done(tracking)
                if batch_size > 0:
                    auto.run_loop_automation_2(batch_size)

            except ValueError:
                print("Invalid number.")
            except Exception as e:
                print(f"Error during PLAN 4: {e}")
            input("\nPress Enter to return to main menu...")
            
        elif choice == '12':
            print("\nRunning Master Run (Auto-detecting postcode changes)...")
            try:
                batch_size = int(input("How many people do you want to process? "))
                auto = get_automate()
                auto.run_master_run(batch_size)
            except ValueError:
                print("Please enter a valid number.")
            except Exception as e:
                print(f"Error during Master Run: {e}")
            input("\nPress Enter to return to main menu...")
            
        elif choice == '13':
            clear_screen()
            print("Starting Calibration (Press 'm' to save, 'q' to quit)...")
            os.system('python calibrate.py')
            input("\nPress Enter to return to main menu...")
            
        elif choice == '14':
            print("\nScanning screen for missing serial numbers...")
            try:
                import scan_history
                import imp
                imp.reload(scan_history)
                pairs = scan_history.scan_all_from_panel()
                print(f"Found {len(pairs)} tracking numbers on screen.")
                if pairs:
                    scan_history.update_csv_with_real_numbers(pairs)
            except Exception as e:
                print(f"Error during scan: {e}")
            input("\nPress Enter to return to main menu...")
            

        elif choice == '15':
            print("\nCalculating upcoming postcode groups...")
            auto = get_automate()
            auto.show_upcoming_postcode_groups()
            input("\nPress Enter to return to main menu...")
            

        elif choice == '16':
            print("\nLaunching Queue Fixer...")
            auto = get_automate()
            auto.find_real_next_person()
            input("\nPress Enter to return to main menu...")
            
        else:
            print("Invalid choice. Try again.")
            time.sleep(1)

if __name__ == "__main__":
    main()

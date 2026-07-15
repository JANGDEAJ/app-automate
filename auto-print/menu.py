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

def setup_menu():
    while True:
        clear_screen()
        print("=== SETUP SECTION ===")
        print("1. Run Full Setup (Steps 1-7)")
        print("2. Step 1: Open App (Double click desktop)")
        print("3. Step 2: Focus App (Unfreeze click)")
        print("4. Step 3: Click Agreement")
        print("5. Step 4: Login (TWWMNG1_01)")
        print("6. Step 5: Click Cashier")
        print("7. Step 6: Click ETC")
        print("8. Step 7: Click Extra Step")
        print("9. Back to Main Menu")
        print("=====================")
        
        choice = input("Enter choice (1-9): ")
        auto = get_automate()
        
        if choice == '1':
            print("\nRunning Full Setup Sequence...")
            try:
                auto.run_full_setup()
            except Exception as e:
                print(f"Error: {e}")
            input("\nPress Enter to return...")
        elif choice == '2':
            auto.test_app_launch()
            input("\nPress Enter to return...")
        elif choice == '3':
            auto.test_unfreeze_click()
            input("\nPress Enter to return...")
        elif choice == '4':
            auto.test_agreement_click()
            input("\nPress Enter to return...")
        elif choice == '5':
            try:
                auto.test_login()
            except Exception as e:
                print(f"Error: {e}")
            input("\nPress Enter to return...")
        elif choice == '6':
            try:
                auto.test_cashier_click()
            except Exception as e:
                print(f"Error: {e}")
            input("\nPress Enter to return...")
        elif choice == '7':
            try:
                auto.test_etc_click()
            except Exception as e:
                print(f"Error: {e}")
            input("\nPress Enter to return...")
        elif choice == '8':
            try:
                auto.test_extra_click()
            except Exception as e:
                print(f"Error: {e}")
            input("\nPress Enter to return...")
        elif choice == '9':
            break

def main():
    while True:
        clear_screen()
        print("=== Desktop UI Automation ===")
        print("1. Run Calibration (Find Coordinates)")
        print("2. [SETUP] Section (Interactive steps)")
        print("3. Run First Trial (Process 1 Row)")
        print("4. Run Loop Automation (Process Remaining Rows)")
        print("5. Exit")
        print("=============================")
        
        choice = input("Enter your choice (1-5): ")
        
        if choice == '1':
            clear_screen()
            print("Starting Calibration (Press 'm' to save, 'q' to quit)...")
            os.system('python calibrate.py')
            input("\nPress Enter to return to main menu...")
        elif choice == '2':
            setup_menu()
        elif choice == '3':
            print("\nRunning First Trial (1 Row)...")
            auto = get_automate()
            try:
                auto.run_first_trial()
            except Exception as e:
                print(f"Error during trial: {e}")
            input("\nPress Enter to return to main menu...")
        elif choice == '4':
            print("\nStarting Loop Automation...")
            auto = get_automate()
            try:
                auto.run_loop_automation()
            except Exception as e:
                print(f"Error during loop: {e}")
            input("\nPress Enter to return to main menu...")
        elif choice == '5':
            print("Exiting...")
            sys.exit(0)
        else:
            print("Invalid choice. Try again.")
            time.sleep(1)

if __name__ == "__main__":
    main()

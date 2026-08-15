from monitoring_module import log_activity

from attack_module import (
    unauthorized_login,
    hidden_file_access,
    malware_activity,
    brute_force_attack
)

from detection_module import detect_threats

from dashboard_module import show_dashboard

from utils import (
    banner,
    clear_screen,
    loading_animation,
    GREEN,
    YELLOW,
    RESET
)


def normal_activity():

    print("\n[NORMAL USER ACTIVITY]")

    log_activity("User logged into system normally")
    log_activity("User opened browser")
    log_activity("User accessed files safely")


def login_system():

    print("\n=== LOGIN SYSTEM ===")

    username = input("Enter username: ")
    password = input("Enter password: ")

    if username == "admin" and password == "admin123":

        print(GREEN + "\nLogin Successful" + RESET)
        log_activity("Authorized admin login")

    else:

        print(YELLOW + "\nInvalid Credentials" + RESET)
        log_activity("Failed login attempt")


def view_logs():

    print("\n========= SYSTEM LOGS =========\n")

    try:

        with open("logs.txt", "r") as file:
            print(file.read())

    except:
        print("No logs available.")


def view_alerts():

    print("\n========= ALERTS =========\n")

    try:

        with open("alerts.txt", "r") as file:
            print(file.read())

    except:
        print("No alerts available.")


def menu():

    print("\n1. Simulate Normal Activity")
    print("2. Simulate Unauthorized Login")
    print("3. Simulate Hidden File Access")
    print("4. Simulate Malware Activity")
    print("5. Simulate Brute Force Attack")
    print("6. Run Threat Detection")
    print("7. User Authentication System")
    print("8. View Logs")
    print("9. View Alerts")
    print("10. System Dashboard")
    print("11. Exit")


clear_screen()
banner()
loading_animation("Initializing Security Modules")

while True:

    menu()

    choice = input("\nEnter choice: ")

    if choice == "1":
        normal_activity()

    elif choice == "2":
        unauthorized_login()

    elif choice == "3":
        hidden_file_access()

    elif choice == "4":
        malware_activity()

    elif choice == "5":
        brute_force_attack()

    elif choice == "6":
        detect_threats()

    elif choice == "7":
        login_system()

    elif choice == "8":
        view_logs()

    elif choice == "9":
        view_alerts()

    elif choice == "10":
        show_dashboard()

    elif choice == "11":

        print("\nExiting Security Framework...")
        break

    else:
        print("Invalid Choice")

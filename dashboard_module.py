from utils import CYAN, RESET


def show_dashboard():

    print(CYAN)
    print("\n========== SYSTEM DASHBOARD ==========")
    print(RESET)

    try:

        with open("logs.txt", "r") as file:
            logs = file.readlines()

        print(f"Total Logged Activities: {len(logs)}")

    except:
        print("No logs available.")

    try:

        with open("alerts.txt", "r") as file:
            alerts = file.readlines()

        print(f"Total Alerts Generated: {len(alerts)}")

    except:
        print("No alerts generated.")

    try:

        with open("attack_history.txt", "r") as file:
            attacks = file.readlines()

        print(f"Total Simulated Attacks: {len(attacks)}")

    except:
        print("No attacks executed.")

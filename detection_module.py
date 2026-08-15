from utils import RED, GREEN, RESET


def detect_threats():

    suspicious_keywords = [
        "Unauthorized",
        "Hidden",
        "malware",
        "Suspicious",
        "brute force",
        "Failed login"
    ]

    print("\n[DETECTION ENGINE RUNNING...]\n")

    try:

        with open("logs.txt", "r") as file:
            logs = file.readlines()

    except FileNotFoundError:

        print("No logs found.")
        return

    threat_found = False

    for line in logs:

        for keyword in suspicious_keywords:

            if keyword.lower() in line.lower():

                threat_found = True

                alert_message = f"ALERT: Threat Detected -> {line}"

                print(RED + alert_message + RESET)

                with open("alerts.txt", "a") as alert_file:
                    alert_file.write(alert_message)

    if not threat_found:

        print(GREEN + "SYSTEM SAFE: No threats detected." + RESET)

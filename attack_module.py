from monitoring_module import log_activity


def unauthorized_login():

    print("\n[SIMULATING] Unauthorized Login Attempt")

    log_activity("Unauthorized login attempt detected")

    with open("attack_history.txt", "a") as file:
        file.write("Unauthorized Login Attack Executed\n")


def hidden_file_access():

    print("\n[SIMULATING] Hidden File Access")

    log_activity("Hidden sensitive file access detected")

    with open("attack_history.txt", "a") as file:
        file.write("Hidden File Access Attack Executed\n")


def malware_activity():

    print("\n[SIMULATING] Malware Activity")

    log_activity("Suspicious malware activity detected")

    with open("attack_history.txt", "a") as file:
        file.write("Malware Activity Attack Executed\n")


def brute_force_attack():

    print("\n[SIMULATING] Brute Force Login Attack")

    for i in range(1, 6):
        log_activity(f"Failed login attempt #{i}")

    log_activity("Possible brute force attack detected")

    with open("attack_history.txt", "a") as file:
        file.write("Brute Force Attack Executed\n")

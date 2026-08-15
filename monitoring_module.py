import time

def log_activity(activity):

    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")

    log_entry = f"[{timestamp}] {activity}\n"

    with open("logs.txt", "a") as file:
        file.write(log_entry)

    print(f"[LOGGED] {activity}")

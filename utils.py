import os
import time

# Terminal Colors
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
CYAN = "\033[96m"
RESET = "\033[0m"


def clear_screen():
    os.system("clear")


def banner():

    print(CYAN)
    print("=" * 60)
    print("      COVERT THREAT SIMULATION FRAMEWORK")
    print("=" * 60)
    print(RESET)


def loading_animation(text):

    print(text, end="", flush=True)

    for _ in range(3):
        time.sleep(0.5)
        print(".", end="", flush=True)

    print("\n")

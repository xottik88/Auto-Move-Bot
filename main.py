# Requirements
import time
import os
import random
import pyautogui

# Colors
RED = "\033[91m"
BLUE = "\033[94m"
LIGHT_GRAY = "\033[90m"
GREEN = "\033[92m"
RESET = "\033[0m"

def choice_random_move():
    randomm = random.randint(1, 7)
    sleep_time = random.randint(1, 10)
    print(f"{LIGHT_GRAY}The event is coming in {sleep_time} sec.{RESET}")
    for i in range(sleep_time, 0, -1):
        print(f"{LIGHT_GRAY}{i} second(s) left...{RESET}")
        time.sleep(1)
    # All moves
    moves = {
        1: (["left"], "player moved to left"),
        2: (["down"], "player moved to down"),
        3: (["up"], "player moved to up"),
        4: (["right"], "player moved to right"),
        5: (["right", "up"], "player do a combo : right and up"),
        6: (["left", "up"], "player do a combo : left and up"),
        7: (["right", "up", "left", "down"], "player do a cube")
    }
    keys, message = moves[randomm]
    for key in keys:
        pyautogui.press(key)
    print(f"{RED}----{message}----{RESET}")
    print(f"{LIGHT_GRAY}Waiting for next move...{RESET}")
    print(f"{BLUE}" + "." * 120 + f"{RESET}")
def start():
    os.system("cls" if os.name == "nt" else "clear")
    choice = input(f"{GREEN}How many moves do you want to make ? (type 'infinite') : {RESET}")
    print(f"{GREEN}Starting in 2 seconds...{RESET}")
    time.sleep(2)
    if choice.lower() == "infinite":
        while True:
            choice_random_move()
    else:
        try:
            moves = int(choice)
            for _ in range(moves):
                choice_random_move()
        except ValueError:
            print(f"{RED}Invalid number!{RESET}")
            return start()

    restart = input(f"{GREEN}Type 0 to quit or 1 to restart : {RESET}")
    if restart == "1":
        start()
    else:
        os.system("cls" if os.name == "nt" else "clear")
        print(f"{GREEN}Thank you for using our program.. bye! :){RESET}")

if __name__ == "__main__":
    start()
import random as rand
import time
import os

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

clear()

while True:
    max_num = rand.randint(2, 100)

    try:
        user_answer = int(input(f"Pick a number between 1 and {max_num}: "))
    except ValueError:
        print("That's not a valid input you idiot!")
        time.sleep(2)
        clear()
        continue

    if user_answer < 1 or user_answer > max_num:
        print(f"I said between 1 and {max_num} you idiot!")
        time.sleep(2)
        clear()
        continue

    cpu_answer = rand.randint(1, max_num)
    print(f"I choose {cpu_answer}!")
    time.sleep(1)

    if user_answer == cpu_answer:
        print("You win, congrats!")
    else:
        print("I win, you lose! Haha!")

    while True:
        play_again = input("Wanna play again? (y/n): ").strip().lower()
        if play_again in ("y", "n"):
            break
        print("That's not a valid input.")

    clear()
    if play_again == "n":
        break

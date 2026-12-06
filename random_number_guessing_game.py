import random as rand
import time
import os
os.system('cls' if os.name == 'nt' else 'clear')


max_num = rand.randint(2, 100)

while True:
    try:
        user_answer = int(input(f"Pick a number between 1 and {max_num}: "))

        if user_answer > max_num:
            print(f"I said between 1 and {max_num} you idiot!")
            time.sleep(2)
            os.system('cls' if os.name == 'nt' else 'clear')
            continue

        cpu_answer = rand.randint(1, max_num)
        print(f"I choose {cpu_answer}!")
        time.sleep(1)
        if user_answer == cpu_answer:
            print("You win, congrats!")
        else:
            print("I win, you lose! Haha!")
        break

    except ValueError:
        print("That's not a number you idiot!")
        time.sleep(2)
        os.system('cls' if os.name == 'nt' else 'clear')

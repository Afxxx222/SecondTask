import random
def roll():
    return random.randint(1, 6) + random.randint(1, 6)
while True:
    start1 = input("Welomce to CRAPS'! To start the game type (start), to stop type (stop): ")

    if start1 == "stop":
        print("Program stopped.")
        break
    elif start1 != "start":
        print("Wrong input.")
        continue

    while True:
        start2 = input("To roll the dice type (roll). To stop the game type (stop): ")

        if start2 == "stop":
            print("Program stopped.")
            quit()
        elif start2 != "roll":
            print("Wrong input.")
            continue

        first = roll()
        print("First roll:", first)

        if first in (7, 11):
            print("You win!")
            continue   
        elif first in (2, 3, 12):
            print("You lose.")
            continue   
        else:
            point = first
            print("Your goal number is:", point)

            while True:
                new_roll = roll()
                print("Rolled:", new_roll)

                if new_roll == point:
                    print("You win!")
                    break   
                elif new_roll == 7:
                    print("You lose.")
                    break
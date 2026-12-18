mi = ["Cheese Toes", "Kaka Cola", "Take-is", "Lie", "Dodori"]
p = [5, 3, 6, 4, 12]
print(f"Vending machine items and price: {dict(zip(mi, p))}")
i = input("Item: ").lower()
if i == "cheese toes":
    i = int(input("Insert $5: "))
    if i >= 5:
        i = input("The packet got stuck while falling down. What do you do?: ").lower()
        if i == "kick":
            print("You kicked it and broke your foot. Sad, right?")
        elif i == "punch":
            print("You punched it and broke your hand. Heartbreaking.")
        elif i == "shake":
            print("It shaked.")
            i = input("Shake again? (yes/no): ").lower()
            if i == "yes":
                print("It budged a bit!")
                i = input("Shake once more? (yes/no): ").lower()
                if i == "yes":
                    print("You shaked it a bit too hard and crushed you. Really did that over a $5 chips packet?")
                elif i == "no":
                    print("Aww man, you didn't get the chips.")
            elif i == "no":
                print("Aww man, you didn't get the chips.")
        elif i == "leave":
            print("You wasted $5 on a chips packet which didn't come out. So sad and heartbreaking...")
    else:
        print("You didn't pay the price, bruh.")
elif i == "kaka cola":
    i = int(input("Insert $3: "))
    if i >= 3:
        i = input("The coke's dangling by 1 nanometer. What do you do?: ").lower()
        if i == "kick":
            print("You kicked it and broke your foot. Sad, right?")
        elif i == "punch":
            print("You punched it and broke your hand. Heartbreaking.")
        elif i == "shake":
            print("It shaked.")
            i = input("Shake again? (yes/no): ").lower()
            if i == "yes":
                print("It budged a bit!")
                i = input("Shake once more? (yes/no): ").lower()
                if i == "yes":
                    print("You shaked it a bit too hard and crushed you. Really did that over $3 coke?")
                elif i == "no":
                    print("Aww man, you didn't get the coke.")
            elif i == "no":
                print("Aww man, you didn't get the coke.")
        elif i == "leave":
            print("You wasted $3 on coke which didn't come out. So sad and heartbreaking...")
    else:
        print("You didn't pay the price, bruh.")
elif i == "take is" or i == "take-is":
    i = int(input("Insert $6: "))
    if i >= 6:
        i = input("The packet couldn't fall out of the shelf. What do you do?: ").lower()
        if i == "kick":
            print("You kicked it and broke your foot. Sad, right?")
        elif i == "punch":
            print("You punched it and broke your hand. Heartbreaking.")
        elif i == "shake":
            print("It shaked.")
            i = input("Shake again? (yes/no): ").lower()
            if i == "yes":
                print("It budged a bit!")
                i = input("Shake once more? (yes/no): ").lower()
                if i == "yes":
                    print("You shaked it a bit too hard and crushed you. Really did that over a $6 chips packet?")
                elif i == "no":
                    print("Aww man, you didn't get the chips.")
            elif i == "no":
                print("Aww man, you didn't get the chips.")
        elif i == "leave":
            print("You wasted $6 on a chips packet which didn't come out. So sad and heartbreaking...")
    else:
        print("You didn't pay the price, bruh.")
elif i == "lie":
    i = int(input("Insert $4: "))
    if i >= 4:
        i = input("The packet doesn't want to come out. What do you do?: ").lower()
        if i == "kick":
            print("You kicked it and broke your foot. Sad, right?")
        elif i == "punch":
            print("You punched it and broke your hand. Heartbreaking.")
        elif i == "shake":
            print("It shaked.")
            i = input("Shake again? (yes/no): ").lower()
            if i == "yes":
                print("It budged a bit!")
                i = input("Shake once more? (yes/no): ").lower()
                if i == "yes":
                    print("You shaked it a bit too hard and crushed you. Really did that over a $4 chips packet?")
                elif i == "no":
                    print("Aww man, you didn't get the chips.")
            elif i == "no":
                print("Aww man, you didn't get the chips.")
        elif i == "leave":
            print("You wasted $4 on a chips packet which didn't come out. So sad and heartbreaking...")
    else:
        print("You didn't pay the price, bruh.")
elif i == "dodori":
    i = int(input("Insert $12: "))
    if i >= 12:
        i = input("The packet got crushed while falling. What do you do?: ").lower()
        if i == "kick":
            print("You kicked it and broke your foot. Sad, right?")
        elif i == "punch":
            print("You punched it and broke your hand. Heartbreaking.")
        elif i == "shake":
            print("It shaked.")
            i = input("Shake again? (yes/no): ").lower()
            if i == "yes":
                print("It budged a bit!")
                i = input("Shake once more? (yes/no): ").lower()
                if i == "yes":
                    print("You shaked it a bit too hard and crushed you. Really did that over a $12 chips packet?")
                elif i == "no":
                    print("Aww man, you didn't get the chips.")
            elif i == "no":
                print("Aww man, you didn't get the chips.")
        elif i == "leave":
            print("You wasted $12 on a chips packet which didn't come out. So sad and heartbreaking...")
    else:
        print("You didn't pay the price, bruh.")
else:
    print("Brother, we don't sell that.")
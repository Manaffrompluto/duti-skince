import random as r

rn = 1
f = 0
print("Pass the hot potato in time.")

while True:
    hp = input("Pass it fast or slow?: ").lower()
    if hp == "fast":
        ran = r.randint(1, 3)
        if ran <= 2:
            rn = 1
            f += r.uniform(0.50, 1)
            print("You accidentally dropped it and lost.")
        else:
            f += r.uniform(0.50, 1)
            if f >= 5:
                rn = 1
                f = r.randint(2, 3)
                print("Something ignited and you lost. You could always blame the wind.")
            else:
                rn += 1
                print("You passed it in time and won!")
                if rn == 6:
                    print("You won all the rounds!")
                    break
    else:
        ran = r.randint(1, 2)
        if ran == 1:
            rn = 1
            f += 1
            print("You passed it too late and lost.")
        else:
            f += 1
            if f >= 5:
                rn = 1
                f = 2
                print("Something ignited and you lost. Sad, right?")
            else:
                rn += 1
                print("You passed it slowly and won!")
                if rn == 6:
                    print("You won all the rounds.")
                    break
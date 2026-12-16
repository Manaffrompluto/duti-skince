import random as r
wi = 0
while True and wi < 4:
    t = input("Pull the rope hard or steady?: ").lower()
    if t == "hard":
        if wi == 4:
            wi -= 8
        p = r.randint(1, 2)
        if p == 1:
            r1 = r.randint(1, 3)
            if r1 < 3:
                wi -= 3
                print(f"You slipped and lost. Points: {wi}")
            else:
                wi += 2
                print(f"You pulled hard and won! Points: {wi}")
        else:
            wi -= 2
            print(f"You slipped and lost. Points: {wi}")
    else:
        if wi == 4:
            wi -= 8
        p = r.randint(1, 2)
        if p == 1:
            r1 = r.randint(1, 3)
            if r1 < 3:
                wi -= 2
                print(f"You held steadily but got yanked. Points: {wi}")
            else:
                wi += 2
                print(f"You pulled steadily and won! Points: {wi}")
        else:
            wi -= 2
            print(f"You held steadily but got yanked. Points: {wi}")
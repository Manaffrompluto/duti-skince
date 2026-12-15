import random as r

sc = [str(r.randint(0,9)) for i in range(4)]
play = True
t = 1
print("Guess the 4 digit code within 10 turns.")

while play:
    print(f"Turn {t}")
    g = list(input("Enter code: "))
    lv = len(g)
    if lv > 4:
        print("Code not valid (more than 4 digits).")
        t += 1
        if t >= 10:
            print("You used all your turns, you shan't proceed.")
            break
    elif lv < 4:
        print("Code not valid (less than 4 digits).")
        t += 1
        if t >= 10:
            print("You used all your turns, you shan't proceed.")
            break
    elif g == sc:
        print(f"Correct. It's {g}. Turns: {t}")
        break
    elif not g == sc:
        h = 0
        for i in range(4):
            if g[i] == sc[i]:  
                h += 1
        print(f"Wrong. Digit matches: {h}.")
        t += 1
        if t >= 10:
            print("You used all your turns, you shan't proceed.")
            break

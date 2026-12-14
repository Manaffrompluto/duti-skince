import random as r

sc = [str(r.randint(0,9)) for i in range(4)]
play = True
t = 1
print("Guess the secret code within 10 turns.")

while play:
    g = list(input("Enter a four digit number: "))
    lv = len(g)
    if lv > 4:
        print("Code not valid (more than 4 digits).")
        t += 1
        if t >= 10:
            print("You had 10 turns, you used them all. It's all over now.")
            break
    elif lv < 4:
        print("Code not valid (less than 4 digits).")
        t += 1
        if t >= 10:
            print("You had 10 turns, you used them all. It's all over now.")
            break
    elif g == sc:
        print(f"Correct. It's {g}. Turns: {t}")
        break
    elif not g == sc:
        h = 0
        for i in range(4):
            if g[i] == sc[i]:  
                h += 1
        print(f"Number of digit matches: {h}. Keep trying.")
        t += 1
        if t >= 10:
            print("You had 10 turns, you used them all. It's all over now.")
            break
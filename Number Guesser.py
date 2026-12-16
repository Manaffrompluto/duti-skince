import random as r

n = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
while True:
    c = r.choice(n)
    inp = int(input("Guess the number between 1 and 10: "))
    if inp == c:
        n.remove(c)
        if inp > c:
            print("The number's lower.")
            c = r.choice(n)
        else:
            print("The number's higher.")
            c = r.choice(n)
    elif inp > c:
        print("The number's lower.")
        c = r.choice(n)
    else:
        print("The number's higher.")
        c = r.choice(n)

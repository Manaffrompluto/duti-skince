import random as r

cf = ["heads", "tails"]
while True:
    hmm = r.randint(1, 2)
    c = r.choice(cf)
    i = input("Heads or tails?: ").lower()
    if i == c:
        if hmm == 1:
            print("Ok. Cool.")
            break
        else:
            if i == "heads":
                c = "tails"
            else:
                c = "heads"
            print("Wrong. If you can't guess this, then how did you know how to drink water?")
    else:
        print("Wrong. Is education banned in your country?")
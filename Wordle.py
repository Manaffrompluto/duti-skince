import random as r

w = ["ennui", "guile", "inert", "pious", "stoic", "usurp","acrid", "dogma", "lucid", "nadir", "terse", "vexed", "abate", "banal", "caulk", "deign", "ephod", "fetid", "glean", "hovel", "inane", "junta", "knave", "lithe", "mirth", "opine", "pithy", "quell", "rebus", "tacit"]
sw = str(r.choice(w))
pee = True
win = 0
a = 0
print("Guess 10 words correctly. Each correct guess rewards you a win and a wrong one deducts one.")

while pee and win < 10:
    g = input("Enter word: ").lower()
    l = len(g)

    if l < 5:
        print("Less than 5 letters.")
    elif l > 5:
        print("More than five letters.")
    elif g == sw:
        win += 1
        if win < 10:
            print(f"Correct. Correct words: {win}")
            w.remove(sw)
            sw = str(r.choice(w))
        else:
            print(f"Complete. Attempts: {a}")
    else:
        a += 1
        m = 0
        print("Incorrect.")
        for i in range(5):
            if g[i] == sw[i]:
                m += 1
        print(f"Letter matches: {m}")
        if win > 0:
            win -= 1
        else:
            win = 0

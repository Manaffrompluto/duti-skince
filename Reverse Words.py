import random as r
import time  as t

rw = ["subdermatoglyphic", "unquestionably", "acknowledgement", "ambidextrous", "mischievous", "chrysanthemum", "rhythmical", "labyrinthine", "kaleidoscope", "camouflaged", "phlegmatic", "juxtaposition", "zygodactylous", "otorhinolaryngological", "sphygmomanometer"]
print("Type 7 words reversed, each within 3 seconds.")
str = 0
s = True

while s and str < 7:
    l = 3
    s = t.time()
    w = r.choice(rw)
    i = input(f"Enter {w} backwards: ").lower()
    if t.time() - s > l:
        print("You're slow as hell. No proceeding.")
        str = 0
    elif i == w[::-1]:
        if str < 7:
            print("Correct.")
            str += 1
        else:
            print("Complete.")
            break
    else:
        print("Wrong.")
        str = 0
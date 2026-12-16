import time as t
import random as r
p = 0

while True and p < 3:
    sec = r.randint(10, 15)
    s1 = sec + r.uniform(0.15, 0.25)
    s = t.time()
    i = input(f"Press enter exactly after {sec} seconds: ") 
    e = t.time()
    rsl = e - s
    if rsl >= sec and rsl < s1:
        p += 1
        if p == 3:
            print("You passed the entire test!")
            break
        else:
            print(f"Passed! Passes: {p}")
    else:
        p -= 1
        print(f"You didn't press it within time. Passes: {p}")
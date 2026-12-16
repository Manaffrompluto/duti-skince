import time as t
import random as r

print("A special secret treasure chest is waiting, wait for the loading bar to finish.")
while True:
    t.sleep(r.randint(2, 3))
    print("10%.")
    t.sleep(r.randint(4, 7))
    print("25%.")
    t.sleep(r.randint(6, 10))
    print("33%. Keep waiting.")
    t.sleep(r.randint(1, 6))
    print("61%.")
    t.sleep(r.randint(2, 5))
    print("75%. Near the end.")
    t.sleep(r.randint(6, 7))
    print("89%.")
    t.sleep(r.randint(1, 3))
    print("92%. Almost.")
    t.sleep(r.randint(4, 5))
    print("99%.")
    t.sleep(r.randint(10, 15))
    print("10%")
    s = t.time()
    input("Press enter within 2 seconds to save your progress!: ")
    e = t.time()
    f = e - s
    if f > 2:
        print("Progress has been reset to 0%.")
    else:
        print("Now, please wait just a bit more!")
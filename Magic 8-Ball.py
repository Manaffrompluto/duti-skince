import random
import time

q = 0
hmq = random.randint(50, 100)

while True:
    r = random.randint(1, 3)
    print("Oh, I am the almighty magic 8-ball.")
    i = input("Ask me anything: ")
    if r == 1:
        q += 1
        print("The answer is 1+1.")
        print(f"Answer {hmq} questions to leave.")
        if q == hmq:
            st = time.time()
            input(f"You have reached {hmq} questions. Press enter within 3 seconds to leave: ")
            en = time.time()
            sten = en - st
            if sten > 3:
                q = 0
            else:
                break
    elif r == 2:
        q += 1
        print("Why are you asking me? Can't you go and find your question out yourself? If you want to dream longer for example, sleep longer.")
        if q == hmq:
            st = time.time()
            input(f"You have reached {hmq} questions. Press enter within 3 seconds to leave: ")
            en = time.time()
            sten = en - st
            if sten > 3:
                q = 0
            else:
                break
    else:
        q += 1
        print("If your life is bad, here is a tip: make it good or be useless like you always are and forever will be.")
        if q == hmq:
            st = time.time()
            input(f"You have reached {hmq} questions. Press enter within 3 seconds to leave: ")
            en = time.time()
            sten = en - st
            if sten > 3:
                q = 0
            else:
                break